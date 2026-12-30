"""Read-only, single-page SDEX scoring demo. No signing keys required."""

import argparse
import json
from collections import defaultdict

import httpx

from detection.scoring import MIN_BENFORD_SAMPLE, score_wallet, trades_to_frame
from ingestion.trade_parser import parse_trade

URL = "https://horizon.stellar.org/trades?order=desc&limit=200"


def summarize(records):
    """Score the most active wallet/pair by count, without publishing its address."""
    groups = defaultdict(list)
    seen = set()
    skipped = 0
    # Horizon returns newest first. Preserve ledger order within each close.
    for record in reversed(records):
        if record.get("trade_type") != "orderbook" or record.get("id") in seen:
            continue
        try:
            trade = parse_trade(record)
        except (ValueError, ZeroDivisionError, KeyError, TypeError):
            skipped += 1
            continue
        seen.add(trade.id)
        for account in {trade.base_account, trade.counter_account}:
            if account:
                groups[trade.asset_pair, account].append(trade)
    if not groups:
        raise ValueError("No order-book trades in this page")
    pair, wallet = min(groups, key=lambda key: (-len(groups[key]), key))
    trades = groups[pair, wallet]
    result = score_wallet(trades_to_frame(trades), wallet)
    return {
        "pair": pair,
        "through": trades[-1].ledger_close_time.isoformat(),
        "orderbook_records": len(seen),
        "invalid_records_skipped": skipped,
        "wallet_trades": len(trades),
        "benford_used": len(trades) >= MIN_BENFORD_SAMPLE,
        "method": result["method"],
        "score": result["score"],
        "features": result["features"],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Read one public Horizon page")
    args = parser.parse_args()
    if args.live:
        try:
            response = httpx.get(URL, timeout=15)
            response.raise_for_status()
            records = response.json()["_embedded"]["records"]
            report = summarize(records)
        except (httpx.HTTPError, KeyError, ValueError, ZeroDivisionError, TypeError) as exc:
            parser.error(f"Horizon sample unavailable: {exc}")
        source = URL
    else:
        source = "Synthetic alternating trades"
        report = summarize(
            [
                dict(
                    id=str(i),
                    ledger_close_time=f"2026-06-01T12:00:{i:02d}Z",
                    trade_type="orderbook",
                    base_account="A",
                    counter_account="B",
                    counter_asset_code="USD",
                    counter_asset_issuer="DEMO",
                    base_is_seller=bool(i % 2),
                    base_amount="50",
                    counter_amount="5",
                    price={"n": 1, "d": 10},
                )
                for i in reversed(range(6))
            ]
        )
    print(json.dumps({"source": source, **report}, indent=2))
    print("Exploratory sample only. A high score does not establish misconduct.")


if __name__ == "__main__":
    main()
