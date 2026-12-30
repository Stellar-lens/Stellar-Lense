# Origin and contributor credits

Stellar Lense builds on LedgerLens. The consolidated Git history retains the
work of its original contributors. See the [core import](https://github.com/Stellar-lens/Stellar-Lense/commit/3074bb0b)
and [pre-consolidation snapshot](https://github.com/Stellar-lens/Stellar-Lense/tree/archive/pre-consolidation).
The research code established the statistical analysis, ingestion and
Soroban experiments. This repository integrates a shared wallet scorer,
SQLite ingestion and scoring runs, a dashboard, a smaller v2 registry,
monitoring and reproducible examples. These are collective contributions.
Run `git shortlog -sn HEAD` for author credits, including imported history.

The [root MIT license](LICENSE) covers the project. Retain the notices in
[core](packages/core/LICENSE) and [Soroban](contracts/soroban/LICENSE) when
redistributing those components. Third-party dependencies keep their own
licenses. See [evaluation provenance](packages/core/evaluation/data/SOURCE.txt)
before using or redistributing evaluation data.
