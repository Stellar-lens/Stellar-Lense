# Release notes

## 0.2.0

- Integrated Horizon ingestion, SQLite score history, market snapshots and the
  Soroban v2 registry. Preserved the original contract in the experimental workspace.
- Added per-pair coverage reporting, resumable imports and failure handling.
- Added versioned API routes, wallet lookup, signal contributions and a
  production dashboard smoke test. The uncalibrated API confidence field is
  now null. Use trade_count and benford.sufficient_sample.
- Added scheduled aggregate reporting, testnet verification and contributor guides.
- Restored historical LedgerLens notices. See [credits](ATTRIBUTION.md).
