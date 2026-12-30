# Reporting security problems

Use [GitHub private vulnerability reporting](https://github.com/Stellar-lens/Stellar-Lense/security/advisories/new)
when enabled. If unavailable, request a private contact in an issue without
disclosing the vulnerability. Include affected versions and a safe reproduction
in the private report. Never post credentials, private data or signing keys.

Use separate testnet identities. The API and dashboard need no signing keys.
The testnet contract stores publisher claims. Consumers should inspect sample
size, method and timestamp before acting. The contracts have no production
audit or mainnet deployment approval.
