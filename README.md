# OrbitTip

Memo-tagged micro-tips on Stellar testnet. OrbitTip creates two testnet
accounts, funds them with Friendbot, and sends a 1 XLM tip carrying a text
memo, printing the transaction hash so anyone can verify it on-chain.

Built for Stellar Hacks: Full Orbit (2026).

## Who it is for
Creators and community bots that want the smallest possible working example
of a Stellar payment with an attached message, before wiring in a real wallet.

## Run it
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python app.py
```
No environment variables or secrets needed; testnet keys are generated fresh
each run and funded by Friendbot.

## Verified testnet run
- Sender: `GBOU6Y6X74MKYDLTV254I2XTOIHSLBYAMZCW7GVHFXQ5BEH6DUYQDBYL`
- Receiver: `GAKFBB5OIG53YS2BFYDT422ILD7GTX4VNZXU5L4NLUS3ZZ465RC65CQ5`
- Transaction hash: `3e36347687ba3053e669d7a5106cd5fecc057a6d26deb14afd55d6d544de343b`
- Explorer: https://stellar.expert/explorer/testnet/tx/3e36347687ba3053e669d7a5106cd5fecc057a6d26deb14afd55d6d544de343b

## Honest scope
This is a minimal working demo: account creation, Friendbot funding, a memo
payment, and hash verification. No UI, no mainnet keys, no persistence yet.
