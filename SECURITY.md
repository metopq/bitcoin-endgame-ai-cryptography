# Security Policy

## Scope & Ethical Boundaries

`bitcoin-endgame-ai-cryptography` is a **strictly defensive, educational, and analytical cryptographic research project**.

- All private keys, mnemonics, transactions, and curves used in `endgame_lab/` and `experiments/` are **synthetic educational test vectors** (e.g., all-zero official BIP-39 test vector or tiny toy primes $p=17, 97$).
- This repository contains **zero** live wallet scanners, address monitors, or unauthorized key-recovery tools.
- Never use any educational demonstration code in this repository to secure real funds. Production Bitcoin applications should use audited implementations such as [`bitcoin/bitcoin`](https://github.com/bitcoin/bitcoin) and [`bitcoin-core/secp256k1`](https://github.com/bitcoin-core/secp256k1).

## Reporting Issues

If you discover a mathematical inaccuracy, broken primary-source link, or bug in the verification suite, please open an issue on [`metopq/bitcoin-endgame-ai-cryptography`](https://github.com/metopq/bitcoin-endgame-ai-cryptography/issues).

For vulnerabilities affecting live Bitcoin software (Bitcoin Core, `libsecp256k1`, or hardware wallets), report directly to the respective upstream security teams via their official disclosure channels.
