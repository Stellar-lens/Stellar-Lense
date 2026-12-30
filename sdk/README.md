# Local HTTP clients

Use the source files directly. These clients have no signing capability and
are not published packages. Start the [API](../apps/api/README.md) first.
Use the exact pair identifier from the API, including both asset issuers.

From this directory with Python 3.12 or later

```python
from stellar_lense import StellarLense
api = StellarLense()
print(api.meta())
pair = api.rankings()[0]["asset_pair"]
sample = api.scores(pair)[0]
print(api.wallet(sample["wallet"]))
```

From TypeScript with fetch support

```ts
import { StellarLense } from "./stellar-lense";
const api = new StellarLense();
console.log(await api.meta());
const [pair] = await api.rankings();
const [sample] = await api.scores(pair.asset_pair);
console.log(await api.wallet(sample.wallet));
```

Check for empty lists before indexing in production. Inspect the mode,
notice and timestamp. A missing wallet observation is not a zero score.
For direct contract access see the [Soroban client](../packages/core/pipeline/soroban.py)
and [example AMM](../contracts/soroban/contracts/mock-amm/src/lib.rs).
