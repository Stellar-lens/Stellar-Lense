# Contributor backlog

Check [GitHub Issues](https://github.com/Stellar-lens/Stellar-Lense/issues) before starting. Link the task in your PR.

## Replace the Next.js starter guide with dashboard setup instructions

Good first issue · `apps/web/README.md`

Document Node 22, pnpm 9, API startup and NEXT_PUBLIC_API_URL. Include the dashboard URL and how to distinguish an offline API from an empty ranking.

**Verification** — Follow the guide from a clean checkout and record the health and dashboard responses.

## Make alert ordering deterministic for tied risk scores

Good first issue · `apps/api/api/storage.py recent_alerts`

Sort equal scores by pair and then wallet before applying the limit. Preserve descending score priority.

**Verification** — Exercise tied wallets in opposite input orders and check identical results at the limit boundary.

## Explain the Benford sample threshold beside wallet details

Good first issue · `apps/web/src`

Use sufficient_sample to distinguish insufficient evidence from a conforming result. Show the observed trade count and explain the 30-trade threshold.

**Verification** — Show the detail view for samples of 29 and 30 trades and check the text without relying on color.

## Document issuer-qualified pair URLs with a runnable API example

Good first issue · `apps/api`

Add a shell walkthrough that gets an actual pair from risk-ranking and queries its scores and history. Explain why a code alone is ambiguous.

**Verification** — Run the example against the seeded API and include expected field names and an unknown-pair example.

## Report the source and time range of API data

Enhancement · `apps/api/api/main.py and storage.py`

Add a read-only metadata endpoint for source type, trade count and oldest and newest ledger close times. Derive values from the store and describe synthetic data explicitly.

**Verification** — Test seeded and empty stores with FastAPI TestClient and document the response schema.

## Replace synthetic market columns with observed trade statistics

Enhancement · `apps/web/src/lib/placeholder-market.ts and apps/api`

Define a trailing 24-hour window relative to a stated snapshot time. Derive last price, change and base volume from that window and show missing values explicitly.

**Verification** — Cover missing prior prices, partial windows and a known price change. Verify the ranking view no longer calls the seeded placeholder generator.

## Persist Horizon cursors for resumable pair ingestion

Enhancement · `packages/core/ingestion/historical_loader.py`

Add an opt-in checkpoint per network and issuer-qualified pair. Advance only after a page has been successfully written and make restarts idempotent.

**Verification** — Simulate a failed second page, restart and assert no lost or duplicated trade IDs.

## Provide a validated local snapshot input for the API

Enhancement · `apps/api/api/storage.py`

Allow an explicit local Horizon JSON snapshot at startup through the core parser. Preserve the synthetic default, keep datasets separate and reject an invalid configured file clearly.

**Verification** — Test an issuer collision, an unreadable file and a valid snapshot with no network requests.

## Handle liquidity pool participants consistently in API aggregates

Enhancement · `apps/api/api/storage.py`

Exclude missing wallet values and pool identifiers from wallet counts and history. Preserve scoring for the actual account on either side of an AMM trade.

**Verification** — Test base-side and counter-side pool fixtures across ranking, history and alerts.

## Expose heuristic point contributions for each score

Enhancement · `packages/core/detection/scoring.py and apps/api/api/schemas.py`

Return per-signal points computed from the same weights used for scoring, including the capped Benford term. Keep ML results distinct.

**Verification** — Check rounding, the cap and insufficient samples. Verify the documented sum matches the displayed heuristic score.

## Add rolling time windows to pair history

Enhancement · `apps/api/api/storage.py pair_score_history`

Provide an optional bounded time window while preserving the current cumulative default. Define cutoff inclusivity in UTC and avoid look-ahead.

**Verification** — Cover boundary trades, empty periods and unchanged default output with a fixed timeline.

## Build a labelled evaluation harness for the heuristic scorer

Enhancement · `packages/core/scripts`

Accept an offline labelled dataset with wallet, pair, time range and provenance. Report precision, recall and confusion counts at a chosen threshold. Keep simulated results clearly identified.

**Verification** — Use a tiny synthetic fixture with hand-checked counts and cover the no-positive-predictions case.

## Add an accessible text alternative for score history charts

Enhancement · `apps/web/src`

Provide a keyboard-accessible table with UTC timestamps, average and maximum scores using the same points as the chart. Include empty and loading states.

**Verification** — Demonstrate keyboard navigation and compare the displayed values against a fixed history response.

## Add a read-only Soroban score lookup example

Enhancement · `contracts/soroban/examples`

Use the current registry interface to query a testnet score by contract ID and supported key. Document missing entries and distinguish them from zero scores.

**Verification** — Verify against a local contract fixture with both absent and populated entries. No signing secret should be required for a read.

## Add an opt-in testnet deployment smoke check

Enhancement · `contracts/soroban/scripts`

Accept a contract ID, verify the testnet network passphrase and check deployed code and initialized registry state via RPC. Provide clear failures for expired or missing contracts.

**Verification** — Test with mocked RPC responses for wrong network, absent contract and healthy deployment. Keep normal CI offline.
