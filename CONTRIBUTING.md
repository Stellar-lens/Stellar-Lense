# Contributing to Stellar Lense

We welcome bug reports, reproducible datasets with clear reuse rights, tests,
documentation and code. Start with the [backlog](docs/backlog.md) or
[open issues](https://github.com/Stellar-lens/Stellar-Lense/issues).
Search before opening a new issue. Describe the proposed change and how you
will test it so other contributors can coordinate. You can contribute without
participating in a funding program.

## Local development

Fork the repository, clone your fork and create a topic branch from the latest
`Stellar-lens/Stellar-Lense` main. Run commands from the repository root.
Install only the tools needed for your change.

| Area | Tools | Checks |
| --- | --- | --- |
| Scoring and API | Python 3.12 and uv | `make lint-py test-py` |
| Dashboard | Node 22 and pnpm 9 | `pnpm install --frozen-lockfile`, then `make lint-js` |
| Soroban | rustup with the pinned toolchain in contracts/soroban | `make lint-rust test-rust` |

If your shell already sets NETWORK for another application, run Python checks
with `NETWORK=testnet make lint-py test-py`. Tests must work offline once
dependencies are installed. Use mocked Horizon pages and synthetic wallets.
Keep issuer addresses with asset codes. Explain any change to scoring weights,
sample thresholds or handling of missing counterparties with before/after
fixtures. Never attach secrets, private reports or unverified accusations.

## Pull requests

Target `Stellar-lens/Stellar-Lense:main`. Link the issue, explain the user
impact and include commands and actual results. Add a regression test for
bug fixes and screenshots for visual changes. List any checks you could
not run. CI runs `make lint-all` and `make test-all`. Respond to review
comments on the same branch. Keep unrelated formatting changes separate.

By submitting a contribution you agree to license it under the project's
[MIT license](LICENSE). Only submit material you have permission to share.
