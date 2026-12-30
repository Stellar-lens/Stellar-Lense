# Stellar Lense dashboard

Use Node 22 and pnpm 9 from the repository root. Start the [API](../api/README.md)
and confirm that http://127.0.0.1:8000/v1/health returns the expected mode.

```sh
pnpm install --frozen-lockfile
API_URL=http://127.0.0.1:8000 pnpm --filter @stellar-lense/web dev
```

Open http://localhost:3000/app. Select a pair and search for an exact wallet
address from that pair. A missing score may reflect low trade count. Demo
mode uses synthetic trades. Live mode displays the last observation time.
If the API is offline check API_URL, the API process and its database path.
An empty ranking is a successful response with no eligible scores.

Run `make lint-js test-js` and `pnpm --filter @stellar-lense/web build`.
The optional news configuration is documented in .env.example.
