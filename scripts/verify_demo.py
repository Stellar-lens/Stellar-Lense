# /// script
# requires-python = ">=3.12"
# dependencies = ["stellar-sdk==17.1.0"]
# ///
"""Read a public testnet example with no private key or transaction submission."""

from stellar_sdk import Network, SorobanServer, TransactionBuilder, scval, xdr

CONTRACT = "CB4JVT6KPYTGZWOFIVBBL3DCLTOSFVUW54MQZ2L7E2EJ2C7SMFYVARG2"
PUBLISHER = "GCJKTAVABJONUOYDBQOCGV6CQKMA77J2MMS35DKPNGLAEYR3TX5KQTUT"


def main():
    server = SorobanServer("https://soroban-testnet.stellar.org")
    network = Network.TESTNET_NETWORK_PASSPHRASE
    if server.get_network().passphrase != network:
        raise SystemExit("Unexpected RPC network")
    tx = (
        TransactionBuilder(server.load_account(PUBLISHER), network, 100)
        .append_invoke_contract_function_op(CONTRACT, "read", [scval.to_address(PUBLISHER)])
        .set_timeout(60)
        .build()
    )
    response = server.simulate_transaction(tx)
    if response.error or not response.results:
        raise SystemExit(response.error or "Missing simulation result")
    value = scval.to_native(xdr.SCVal.from_xdr(response.results[0].xdr))
    if value != 56:
        raise SystemExit(f"Expected 56, received {value!r}. Check testnet expiry.")
    print(f"Verified synthetic example on testnet: {value}/100")


if __name__ == "__main__":
    main()
