# Stellar DEX observation report

## Local 30-minute smoke test

Window from 2026-12-30 11:07:45.540791+00:00 to 2026-12-30 11:37:45.540791+00:00.

Method — heuristic. Minimum trades per wallet — 5.

| Pair | Scored wallets | Mean score | Score ≥ 50 | Last scored trade |
|---|---:|---:|---:|---|
| XLM/USDC:GA5ZSEJYB37JRC5AVCIA5MOP4RHTM335X2KGX3IHOJAPP5RE34K4KZVN | 42 | 24.6 | 0 | 2026-12-30 11:37:37+00:00 |

A score highlights patterns for review. A threshold crossing does not establish misconduct.

## Scheduled workflow verification

[GitHub Actions run 52742803283](https://github.com/Stellar-lens/Stellar-Lense/actions/runs/52742803283)
on 30 December 2026 used the default 24-hour window across the 14 configured
pairs. It processed 76,629 trade rows and produced 875 wallet/pair observations.
One wallet can appear in several pairs. The newest trade timestamp was
11:43:37 UTC. This was an off-chain run. Signing was skipped.

| Market | Trade rows | Wallets scored |
| --- | ---: | ---: |
| XLM/USDC | 31543 | 234 |
| XLM/yXLM | 6488 | 85 |
| yUSDC/USDC | 9367 | 87 |
| XLM/SHX | 7593 | 114 |
| XLM/VELO | 12034 | 104 |
| XLM/AQUA | 2191 | 79 |
| XLM/ETH | 1756 | 28 |
| AQUA/USDC | 657 | 26 |
| XLM/yUSDC | 737 | 21 |
| BTC/USDC | 1306 | 23 |
| XLM/LSP | 470 | 21 |
| ETH/USDC | 530 | 11 |
| XLM/SSLX | 1889 | 37 |
| XLM/USDT | 68 | 5 |
