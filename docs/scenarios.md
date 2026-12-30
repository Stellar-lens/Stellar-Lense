# Synthetic scoring scenarios

| Illustrative scenario | Trades | Score | Review at 50 |
|---|---:|---:|---|
| Spaced sales to many peers | 40 | 16 | False |
| Rapid two-sided market making | 40 | 51 | True |
| Repeated reversals with one peer | 40 | 74 | True |
| Thin market with only one peer | 6 | 46 | False |
| One-sided batch | 40 | 28 | False |

Reproduce with `uv run --locked --package stellar-lense-core python packages/core/scripts/scenarios.py`.
Each scenario changes trade spacing, counterparty count, direction or amounts.
These are behavioral probes, not verified labels. Even ordinary automated
strategies can trigger the same indicators as repeated self-coordination.
Do not interpret a score as a probability or a measure of trading intent.
See the [proxy-label study](../packages/core/evaluation/REPORT.md).
