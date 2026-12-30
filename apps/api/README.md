# Stellar Lense API

Run from this directory with uv and Python 3.12. For an offline dataset use
`DEMO_MODE=1 uv run --locked uvicorn api.main:app --port 8000`.
For live observations see [operations](../../docs/operations.md). No signer
is required. Inspect [OpenAPI](http://127.0.0.1:8000/docs) locally.

| GET path | Result |
| --- | --- |
| /health | Process liveness |
| /v1/health | Readiness, including stale or failed ingestion |
| /v1/meta | Source, method, coverage and timestamps |
| /v1/market | Horizon prices and trailing volume |
| /v1/assets/risk-ranking | Aggregate scores by pair |
| /v1/assets/{pair}/scores | Wallets and signal points |
| /v1/assets/{pair}/score-history | Recorded aggregate history |
| /v1/score/{wallet} | Wallet observations across pairs |
| /v1/score/{wallet}/{pair} | One wallet on one pair |
| /v1/alerts/recent | Review candidates at 50 or above |

The original unversioned routes remain available. A missing pair returns
404, malformed wallet syntax returns 400 and unavailable live data returns
503. The deprecated confidence field is null. Inspect sample counts and
signal contributions. Resolve issuer-qualified names from the ranking
because multiple issuers can use the same code.

```sh
base=http://127.0.0.1:8000/v1
pair=$(curl -fsS "$base/assets/risk-ranking" | jq -er '.[0].asset_pair | @uri')
curl -fsS "$base/assets/$pair/scores" | jq '.[0] | {score,trade_count,points}'
curl -fsS "$base/assets/$pair/score-history" | jq '.[-1]'
```

For development clients see [SDK examples](../../sdk/README.md).
