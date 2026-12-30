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
| Contract | [CB4JVT6KPYTGZWOFIVBBL3DCLTOSFVUW54MQZ2L7E2EJ2C7SMFYVARG2](https://stellar.expert/explorer/testnet/contract/CB4JVT6KPYTGZWOFIVBBL3DCLTOSFVUW54MQZ2L7E2EJ2C7SMFYVARG2) |
| Publisher | `GCJKTAVABJONUOYDBQOCGV6CQKMA77J2MMS35DKPNGLAEYR3TX5KQTUT` |
| Transactions | [Upload](https://stellar.expert/explorer/testnet/tx/a05535f7a90f81d9a94ad280ec45375ea75ef52e1e879309a61e9bc225e11714) · [Create](https://stellar.expert/explorer/testnet/tx/b37b3cb6e5bb87180f5992287ef81fc2c3633eba9e62c951f1d370d0c9888a2d) · [Publish](https://stellar.expert/explorer/testnet/tx/46dcea17890e8de55b162f63ca6f686e331396f4a5e8745606a88dbda469221a) |
| WASM SHA-256 | `cfa3140992bf6c7aa0d9c7447d8e031f997952181ae83c9cf09eacdaccf93923` |

To reproduce the 1,989-byte artifact with the pinned Rust toolchain, run

```sh
cd contracts/soroban
cargo build --locked --release --target wasm32-unknown-unknown -p score-demo
sha256sum target/wasm32-unknown-unknown/release/score_demo.wasm
cargo test -p score-demo
```

## Deployment limits

The experimental `stellar-lense-score` remains undeployed. Its optimized
500,517-byte artifact exceeded the testnet RPC request body limit during
upload simulation. It needs a smaller contract design and independent review.
The [v2 registry](../deployments/testnet.json) is deployed separately. The same testnet signer published the demo value and the market aggregates. The demo contract only checks the numeric range and publisher authorization.
