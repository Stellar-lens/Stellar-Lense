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

## Expose per-pair sample coverage in the API

Enhancement · `apps/api/api/schemas.py`

Expose trade count, distinct wallets and share of wallets meeting the Benford minimum per pair. Keep the denominator explicit and reuse the scoring threshold.

**Verification** — Test an empty pair and a mix of wallets above and below the threshold. Include a response example.

## Warn when ranking comparisons use very different sample sizes

Enhancement · `apps/web/src/app/app`

Show total_wallets and flagged_wallets beside averages, and add a user-controlled minimum-wallet filter with an unfiltered default. Keep the selected threshold visible.

**Verification** — Check the inclusive boundary, reset action and empty results using fixed responses.

## Add a replay fixture for Horizon page boundaries

Enhancement · `packages/core/ingestion/historical_loader.py`

Simulate a repeated record across pages and two distinct trades at the same ledger close time. Verify traversal preserves both trades without double counting. Fix any discrepancy found.

**Verification** — Use mocked HTTP only and assert the exact IDs and page requests, including the final empty page.

## Compare scoring windows for a wallet in an offline report

Enhancement · `packages/core/detection/scoring.py`

Add a CLI report for a local Horizon snapshot that compares two adjacent UTC windows for one issuer-qualified pair and wallet. Show score and feature deltas with sample sizes.

**Verification** — Cover a boundary timestamp, an empty window and a change of issuer. Keep the command offline.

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

## Measure sensitivity to the heuristic score weights

Enhancement · `packages/core/detection/scoring.py`

Build an offline analysis that varies one weight at a time on fixed simulated trading scenarios. Report changes in rank and threshold crossings. Preserve the production defaults.

**Verification** — Include a reproducible seed, a zero-change baseline and a near-threshold example. Distinguish sensitivity from measured detection accuracy.

## Add an accessible text alternative for score history charts

Enhancement · `apps/web/src`

Provide a keyboard-accessible table with UTC timestamps, average and maximum scores using the same points as the chart. Include empty and loading states.

**Verification** — Demonstrate keyboard navigation and compare the displayed values against a fixed history response.

## Document how to distinguish the Soroban contracts across branches

Enhancement · `contracts/soroban/README.md`

Compare the original score contract, the registry on feat/live-data and the synthetic score-demo example. Explain who publishes each value, its key, and its intended consumer. Link to source and deployment records where available.

**Verification** — Verify each named method against its source and clearly separate historical testnet deployments from current network availability.

## Track WASM size changes before attempting testnet deployment

Enhancement · `contracts/soroban/scripts`

Add a local size reporting command for release WASM artifacts. Report raw bytes, optimized bytes when available and a configurable maximum. Fail clearly when an explicitly supplied budget is exceeded.

**Verification** — Exercise missing files, equality and oversized fixtures. Document how to measure a build without signing or uploading anything.
