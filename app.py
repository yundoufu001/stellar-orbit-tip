"""OrbitTip: memo-tagged micro-tips on Stellar testnet.
Creates two testnet accounts, funds them via Friendbot, sends a 1 XLM
tip with a text memo, and prints the transaction hash for verification.
"""
import requests
from stellar_sdk import Keypair, Network, Server, TransactionBuilder, Asset

HORIZON = "https://horizon-testnet.stellar.org"
FRIENDBOT = "https://friendbot.stellar.org"

def fund(pubkey):
    r = requests.get(FRIENDBOT, params={"addr": pubkey}, timeout=30)
    r.raise_for_status()

def main():
    server = Server(HORIZON)
    sender, receiver = Keypair.random(), Keypair.random()
    fund(sender.public_key); fund(receiver.public_key)
    account = server.load_account(sender.public_key)
    tx = (TransactionBuilder(account, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
          .append_payment_op(receiver.public_key, Asset.native(), "1")
          .add_text_memo("OrbitTip: thanks!")
          .set_timeout(300).build())
    tx.sign(sender)
    resp = server.submit_transaction(tx)
    print("sender:", sender.public_key)
    print("receiver:", receiver.public_key)
    print("tx_hash:", resp["hash"])
    print("explorer: https://stellar.expert/explorer/testnet/tx/" + resp["hash"])

if __name__ == "__main__":
    main()
