# Run and verify Stellar Lense

## Local dashboard

Use Python 3.12, uv, Node 22 and pnpm 9. From a clean checkout run
`pnpm install --frozen-lockfile` and `uv sync --locked --all-packages`.
These examples use one terminal per service from the repository root.

1. For synthetic data, start the API with
   `(cd apps/api && DEMO_MODE=1 uv run --locked uvicorn api.main:app)`.
   For live data, run the worker and live API below instead.
2. Start the UI with `API_URL=http://127.0.0.1:8000 pnpm --filter @stellar-lense/web dev`.
3. Visit http://localhost:3000/app and choose an issuer-qualified pair.
   Search with an exact account ID from the wallet table.
4. Run `python scripts/smoke.py` to check the API, rankings and wallet detail.

### Live worker and API

```sh
DB_PATH="$PWD/data/stellar_lense.db" uv run --locked --package stellar-lense-core python -m pipeline run --every 900
```

```sh
(cd apps/api && DB_PATH=../../data/stellar_lense.db uv run --locked uvicorn api.main:app)
```

Alternatively, run `docker compose up --build -d`, then
`docker compose logs -f pipeline`. The published ports bind to loopback.
Use `docker compose down` to stop without deleting the data volume.
A cold start can take several minutes. The API may report 503 while waiting.

## Interpret the result

Horizon reads use the [configured mainnet pairs](../packages/core/pipeline/pairs.mainnet.json).
Use a separate database for each network and coverage configuration.
The worker uses a 24-hour lookback and scores wallets with at least five
trades per pair. Keep LOOKBACK_HOURS at least as large as SCORE_WINDOW_HOURS.
A capped import saves a cursor and resumes on the next invocation. Increase
MAX_TRADES_PER_PAIR if necessary. Invalid records such as zero-amount dust
are logged and skipped. Missing coverage or a failed pair prevents the
combined job from replacing the prior snapshot. Check /v1/meta for per-pair
status and latest trade times. /health checks only the process. /v1/health
reports degraded coverage and snapshots older than 24 hours.

The app flags scores of 50 or higher for human review. The registry's
initial wallet threshold is 70. Aggregates report how many reached the API
threshold. Check the contract's current threshold before consuming wallet
flags. A missing score, a score below threshold and a stale observation have
different meanings. The legacy numeric confidence slot on chain is set to
zero for new uncalibrated observations. See [limitations](scenarios.md).

## Testnet operations

[Deployment record](../deployments/testnet.json) · [contract methods](../contracts/soroban/README.md)
· [market refresh](https://github.com/Stellar-lens/Stellar-Lense/actions/workflows/refresh.yml)

The main-branch workflow starts at 01:31 and 13:31 UTC. It builds a new
SQLite snapshot on an ephemeral runner and reports aggregate scores in the
job summary. This does not update your local database. Signing is optional.
Only an authorized testnet signer matching the deployment should be stored
as the GitHub Actions secret PUBLISHER_SECRET. Never commit or share it.
The default workflow writes pair aggregates only. Run the workflow manually
after configuration. Check the publication step for confirmed transactions
and the verification step for missing or stale pairs. A skipped publication
does not establish freshness. Independently check from the repository root.

```sh
uv run --locked --package stellar-lense-core --extra chain python contracts/soroban/deploy/check_testnet.py
```

The check requires registry version 2 and observations no older than 48 hours
for every configured pair. On failure inspect the affected pairs, source
activity, signer funding and authorization, contract expiration and testnet
resets. Do not advance timestamps without new data. See the separate
[synthetic demo](testnet.md) for a reproducible fixture.
