"""Command line for the ingest -> score pipeline.

    python -m pipeline ingest        # pull recent trades + market data from Horizon
    python -m pipeline score         # score wallets from stored trades
    python -m pipeline run           # ingest, score (and publish, if configured), once
    python -m pipeline run --every 900   # ... and repeat every 15 minutes
    python -m pipeline publish       # push the latest score run to the Soroban registry
    python -m pipeline healthcheck   # exit 0 once a completed score run exists

Configuration (environment variables):

    DB_PATH           SQLite file shared with apps/api (default ./data/stellar_lense.db)
    PAIRS_FILE        pair list JSON (default pipeline/pairs.mainnet.json)
    LOOKBACK_HOURS    how far back the first ingest reaches (default 24)
    MAX_TRADES_PER_PAIR  cap per pair per ingest run (default 20000)
    SCORE_WINDOW_HOURS   trades considered when scoring (default 24)
    MIN_TRADES        wallets with fewer trades in the window aren't scored (default 5)
    MODEL_PATH        optional ML bundle from scripts/train_model.py; heuristic if absent

On-chain publishing (all optional; `run` skips publishing unless both of
the first two are set):

    REGISTRY_CONTRACT_ID  stellar-lense-registry contract (C...)
    PUBLISHER_SECRET      secret key (S...) of an account the registry lists as signer
    SOROBAN_RPC_URL       default https://soroban-testnet.stellar.org
    PUBLISH_TOP_K         wallets per pair to publish (default 10)
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import logging
import os
import sys
import time

from pipeline.jobs import DEFAULT_PAIRS_FILE, ingest, load_pairs, score
from pipeline.store import Store


def _env_float(name: str, default: float) -> float:
    return float(os.environ.get(name, default))


def _load_model():
    path = os.environ.get("MODEL_PATH")
    if not path:
        return None
    from detection.model import load_bundle

    bundle = load_bundle(path)
    if bundle is None:
        logging.warning("MODEL_PATH=%s not found; scoring with the heuristic", path)
    return bundle


def _publisher_configured() -> bool:
    return bool(os.environ.get("REGISTRY_CONTRACT_ID") and os.environ.get("PUBLISHER_SECRET"))


def _publisher_key(raw: str, expected: str | None = None):
    from stellar_sdk import Keypair

    value = raw.strip()
    if len(value) >= 2 and value[0] in ("'", '"') and value[-1] == value[0]:
        value = value[1:-1].strip()
    try:
        signer = Keypair.from_secret(value)
    except ValueError:
        raise ValueError("PUBLISHER_SECRET must contain only the 56-character publisher seed") from None
    if expected and signer.public_key != expected:
        raise ValueError("Publisher does not match the testnet deployment signer")
    return signer


def _publish(store: Store) -> bool:
    if not _publisher_configured():
        raise SystemExit("set REGISTRY_CONTRACT_ID and PUBLISHER_SECRET to publish")
    from pipeline.publish import publish
    from pipeline.soroban import TESTNET_RPC, RegistryClient

    client = RegistryClient(
        os.environ["REGISTRY_CONTRACT_ID"], rpc_url=os.environ.get("SOROBAN_RPC_URL", TESTNET_RPC)
    )
    try:
        signer = _publisher_key(os.environ["PUBLISHER_SECRET"], os.getenv("EXPECTED_PUBLISHER"))
    except ValueError as exc:
        logging.error("%s", exc)
        return False
    try:
        result = publish(
            store,
            client,
            signer,
            top_k=int(_env_float("PUBLISH_TOP_K", 10)),
        )
        logging.info("publish: %s", result)
        return result["status"] in {"published", "already_published"}
    except Exception as exc:
        logging.error("publish failed (%s)", type(exc).__name__)
        return False


def healthy(store, config):
    run = store.latest_score_run()
    coverage = store.coverage()
    cutoff = datetime.now(timezone.utc) - timedelta(hours=_env_float("MAX_AGE_HOURS", 24))
    return bool(run and run["data_as_of"] and run["data_as_of"] >= cutoff and
                run["finished_at"] >= cutoff and all(
                    coverage.get(p.id, {}).get("status") == "ok" and
                    coverage[p.id]["newest_trade_time"] and
                    datetime.fromisoformat(coverage[p.id]["newest_trade_time"]) >= cutoff
                    for p in config.pairs))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m pipeline")
    parser.add_argument("command", choices=["ingest", "score", "publish", "run", "healthcheck"])
    parser.add_argument("--every", type=float, default=0, help="repeat every N seconds")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)

    db_path = os.environ.get("DB_PATH", "./data/stellar_lense.db")
    config = load_pairs(os.environ.get("PAIRS_FILE", DEFAULT_PAIRS_FILE))
    if args.command == "healthcheck":
        if not os.path.exists(db_path):
            return 1
        return 0 if healthy(Store(db_path, readonly=True), config) else 1

    store = Store(db_path)
    model = _load_model() if args.command in ("score", "run") else None

    while True:
        ok = True
        if args.command in ("ingest", "run"):
            summary = ingest(
                store,
                config,
                lookback_hours=_env_float("LOOKBACK_HOURS", 24),
                max_trades_per_pair=int(_env_float("MAX_TRADES_PER_PAIR", 100_000)),
            )
            ok = all("error" not in item and not item.get("partial") for item in summary.values())
            if not ok:
                logging.warning("Incomplete ingestion. Retaining previous snapshot.")
        if args.command == "score":
            coverage = store.coverage()
            ok = all(coverage.get(p.id, {}).get("status") == "ok" for p in config.pairs)
        if ok and args.command in ("score", "run"):
            result = score(
                store,
                config,
                window_hours=_env_float("SCORE_WINDOW_HOURS", 24),
                min_trades=int(_env_float("MIN_TRADES", 5)),
                model_bundle=model,
            )
            logging.info("score run %s complete; data as of %s", result["run_id"], result["data_as_of"])
            ok = result["usable"]
        if ok and (args.command == "publish" or (args.command == "run" and _publisher_configured())):
            ok = healthy(store, config) and _publish(store)
        if not args.every:
            return 0 if ok else 1
        time.sleep(args.every)


if __name__ == "__main__":
    sys.exit(main())
