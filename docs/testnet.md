# Verify the synthetic score on Stellar testnet

The [score-demo contract](../contracts/soroban/contracts/score-demo/src/lib.rs)
stores one self-reported integer from 0 to 100 per authenticated publisher.
It rejects overwrites. The publisher computed the example off chain. Anyone
can compare the stored value with the deterministic Python output.

```sh
uv run --locked --package stellar-lense-core python -m detection.demo
uv run scripts/verify_demo.py
```

Both should report 56. The verifier checks the network and simulates a read
without signing. Testnet resets and ledger expiry can make this record unavailable.

| Item | Evidence |
| --- | --- |
| Network | Stellar testnet |
| Contract | [CDIBRLJ5T4CJF7P6VFN6F57WLITMKWZESTF2BNVUEMDHTCYRNZUCV6OS](https://stellar.expert/explorer/testnet/contract/CDIBRLJ5T4CJF7P6VFN6F57WLITMKWZESTF2BNVUEMDHTCYRNZUCV6OS) |
| Publisher | `GBUOOA35TSBD4ABBICGRZKUOJWJLJQIKIOCDECAJZOFOK3TCIEEYSWXK` |
| Transactions | [Upload](https://stellar.expert/explorer/testnet/tx/80923b356a41b3070b1e609b9d09ad88eba4f6ebd326d0b717f8e0a15dd97ec6) · [Create](https://stellar.expert/explorer/testnet/tx/cfe561c92f7aee48afeda96c00a0e8cb82b74b8286e77c9a8a1f555aa90a0d7b) · [Publish](https://stellar.expert/explorer/testnet/tx/e9708bba2dbc031d04aa1559424ab17ed1f19587dfe445d2813caa40027ba707) |
| WASM SHA-256 | `cfa3140992bf6c7aa0d9c7447d8e031f997952181ae83c9cf09eacdaccf93923` |

To reproduce the 1,989-byte artifact with the pinned Rust toolchain, run

```sh
cd contracts/soroban
cargo build --locked --release --target wasm32-unknown-unknown -p score-demo
sha256sum target/wasm32-unknown-unknown/release/score_demo.wasm
cargo test -p score-demo
```

## Deployment limits

The experimental `stellar-lense-score` remains undeployed. The smaller [v2 registry](../deployments/testnet.json) is a separate testnet deployment. Its optimized
500,517-byte artifact exceeded the testnet RPC request body limit during
upload simulation. It needs a smaller contract design and independent review.
The demo has no production registry privileges, wallet attribution, score
validation beyond the numeric range, or connection to the dashboard.
