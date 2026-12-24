# ShieldPay — selective-disclosure payment intents

BNB Privacy Hackathon (AnomaPay track) prototype by a logistics student:
pay drivers/warehouses without publishing every amount and recipient,
while an auditor with a viewing key can verify a single payment.

- Salted hash commitments hide payee+amount in the public ledger
- Per-payment viewing key = selective disclosure for audit/tax
- Hash-chained ledger, tamper-evident
- Pure Python stdlib, offline demo: `python3 -m shieldpay`
- Tests: `python3 -m unittest discover -s tests`

**Honest boundary:** hash commitments only — not zero-knowledge proofs,
not deployed on BNB Chain/AnomaPay yet; integration point is replacing
`Ledger.pay` commitment with the track's shielded transfer. AI-assisted
build, disclosed.
