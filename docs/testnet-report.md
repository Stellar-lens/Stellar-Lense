# Stellar testnet publication · 2026-12-30

[Registry v2](https://stellar.expert/explorer/testnet/contract/CC4TQFSYC6WP4TVNR33QTG6NBA4SOOHAQ3Y6A766YCQQKIYQVDVW5PZG) · [Mock AMM](https://stellar.expert/explorer/testnet/contract/CAQ2CRV4FN2OUFNQ3IZP3NS4R5YWFIHYM26KV22PDUI62PFPBPZLGOMP) · [Deployment transactions and source revision](../deployments/testnet.json)

The worker read public Stellar mainnet trades from Horizon and wrote only pair aggregates to testnet. The 24-hour scoring window ended at 2026-12-30 12:05:59.729640+00:00. The import stored 76,667 trade rows and skipped 113 records it could not parse. With a minimum of 5 trades per wallet per market, the worker produced 877 wallet/pair observations. The same wallet can appear in several markets.

Each transaction links to a signed aggregate. The mean is rounded to an integer. Flagged counts scores of 50 or higher, a review signal that does not establish misconduct. The mock AMM uses a separate wallet threshold of 70 and a 48-hour age limit. This aggregate publication supplies no individual wallet scores to the AMM.

| Market and issuer | Mean | Max | Flagged | Observations | Latest trade (UTC) | Transaction |
|---|---:|---:|---:|---:|---|---|
| AQUA:GBNZILSTVQZ4R7IKQDGHYGY2QXL5QOFJYQMXPKWRRM5PAV7Y4M67AQUA/USDC:GA5ZSEJYB37JRC5AVCIA5MOP4RHTM335X2KGX3IHOJAPP5RE34K4KZVN | 28 | 43 | 0 | 26 | 12-30 12:04:52 | [c37b5b9e0e](https://stellar.expert/explorer/testnet/tx/c37b5b9e0e2a20653f7bc7cafc9220d1b3cabc12b62e7022467403a1502515db) |
| BTC:GDPJALI4AZKUU2W426U5WKMAT6CN3AJRPIIRYR2YM54TL2GDWO5O2MZM/USDC:GA5ZSEJYB37JRC5AVCIA5MOP4RHTM335X2KGX3IHOJAPP5RE34K4KZVN | 35 | 47 | 0 | 23 | 12-30 12:01:37 | [727482a246](https://stellar.expert/explorer/testnet/tx/727482a246490689eca26686df752e0a4b855ff36ed838c3307d8f3b51c619b7) |
| ETH:GBFXOHVAS43OIWNIO7XLRJAHT3BICFEIKOJLZVXNT572MISM4CMGSOCC/USDC:GA5ZSEJYB37JRC5AVCIA5MOP4RHTM335X2KGX3IHOJAPP5RE34K4KZVN | 36 | 46 | 0 | 12 | 12-30 12:03:52 | [c27c627612](https://stellar.expert/explorer/testnet/tx/c27c6276125e8d02e47a7e5c17c41277a3b760022fe35c4e66ad1cd45b529376) |
| XLM/AQUA:GBNZILSTVQZ4R7IKQDGHYGY2QXL5QOFJYQMXPKWRRM5PAV7Y4M67AQUA | 28 | 42 | 0 | 80 | 12-30 12:05:27 | [f6b1c46508](https://stellar.expert/explorer/testnet/tx/f6b1c465085c06862118e5f213a37dd84d4484060f9e3207ca1f8b696684988c) |
| XLM/ETH:GBFXOHVAS43OIWNIO7XLRJAHT3BICFEIKOJLZVXNT572MISM4CMGSOCC | 37 | 52 | 1 | 28 | 12-30 12:05:27 | [409cd48bd6](https://stellar.expert/explorer/testnet/tx/409cd48bd685c14620f5494f0c02f3b56704d9c60302dc9641d11bf7c2ee6676) |
| XLM/LSP:GAB7STHVD5BDH3EEYXPI3OM7PCS4V443PYB5FNT6CFGJVPDLMKDM24WK | 26 | 42 | 0 | 17 | 12-30 10:45:36 | [6bc9fe3301](https://stellar.expert/explorer/testnet/tx/6bc9fe330180422fe9d985dba1ad6579eafac6f0ef91aa062246b2c82045789a) |
| XLM/SHX:GDSTRSHXHGJ7ZIVRBXEYE5Q74XUVCUSEKEBR7UCHEUUEK72N7I7KJ6JH | 27 | 57 | 1 | 113 | 12-30 12:05:27 | [827b5261ec](https://stellar.expert/explorer/testnet/tx/827b5261ecd7119d18ae6ab7f37b73c642962bedc231b8a3dc46dfe052d0ee16) |
| XLM/SSLX:GBHFGY3ZNEJWLNO4LBUKLYOCEK4V7ENEBJGPRHHX7JU47GWHBREH37UR | 29 | 49 | 0 | 38 | 12-30 12:05:47 | [4d32f5cd61](https://stellar.expert/explorer/testnet/tx/4d32f5cd61639e46102b752006083c44bb4cd70cb97bcd60324388f843d9ee40) |
| XLM/USDC:GA5ZSEJYB37JRC5AVCIA5MOP4RHTM335X2KGX3IHOJAPP5RE34K4KZVN | 23 | 47 | 0 | 234 | 12-30 12:04:47 | [398c92e709](https://stellar.expert/explorer/testnet/tx/398c92e70907690404b4fec2ab06943cfdda2547beea23c0df962cf19952584b) |
| XLM/USDT:GCQTGZQQ5G4PTM2GL7CDIFKUBIPEC52BROAQIAPW53XBRJVN6ZJVTG6V | 34 | 42 | 0 | 5 | 12-30 06:44:04 | [d56e6704ab](https://stellar.expert/explorer/testnet/tx/d56e6704ab9bdbe9d7576cbce9949d3df6d9bbf9037d1ee459a22b8049d883d9) |
| XLM/VELO:GDM4RQUQQUVSKQA7S6EM7XBZP3FCGH4Q7CL6TABQ7B2BEJ5ERARM2M5M | 30 | 57 | 3 | 106 | 12-30 12:05:32 | [1a46ffe1b8](https://stellar.expert/explorer/testnet/tx/1a46ffe1b81f9602ecc923cf2240c6b66a2dc6fb97f441df8b8744d8be0ee072) |
| XLM/yUSDC:GDGTVWSM4MGS4T7Z6W4RPWOCHE2I6RDFCIFZGS3DOA63LWQTRNZNTTFF | 28 | 47 | 0 | 21 | 12-30 12:04:57 | [6faf89032d](https://stellar.expert/explorer/testnet/tx/6faf89032d73d36deb96d220762a448c083de1df055222cbf110d279e793c448) |
| XLM/yXLM:GARDNV3Q7YGT4AKSDF25LT32YSCCW4EV22Y2TV3I2PU2MMXJTEDL5T55 | 29 | 51 | 1 | 85 | 12-30 12:05:12 | [8871a290ef](https://stellar.expert/explorer/testnet/tx/8871a290ef3e4949df12dbb22fcd3b5bfc3ddb3617295806e3040d5aa279af10) |
| yUSDC:GDGTVWSM4MGS4T7Z6W4RPWOCHE2I6RDFCIFZGS3DOA63LWQTRNZNTTFF/USDC:GA5ZSEJYB37JRC5AVCIA5MOP4RHTM335X2KGX3IHOJAPP5RE34K4KZVN | 27 | 51 | 1 | 89 | 12-30 12:05:12 | [227f5b86f6](https://stellar.expert/explorer/testnet/tx/227f5b86f6ecdc4b6a88507870626192b3ef24516657321cfa54c6283d1137f4) |

## Verify the current registry

The initial read-back matched all five aggregate fields for every market. Later refreshes may replace these values. From the repository root, run the read-only check with no secret key.

```sh
uv run --locked --package stellar-lense-core --extra chain python contracts/soroban/deploy/check_testnet.py
```

The check reads the registry version, checks each configured market for data within 48 hours and reads the mock AMM configuration. Testnet resets or expired entries can make past transactions unavailable. The [synthetic score example](testnet.md) is a separate contract.

A read-only mock AMM preview for the publisher address on AQUA/USDC returned `no_score`. This confirms that the AMM consulted the registry and distinguished the market aggregate from an individual wallet score. No swap was submitted.
