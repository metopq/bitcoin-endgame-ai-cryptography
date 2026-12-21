# Historical Bitcoin Wallet Vulnerabilities — Documented Incidents

**Repository:** `metopq/bitcoin-endgame-ai-cryptography`  
**Maintainer:** Rashid (`@metopq`)

This document catalogs verified, publicly documented historical vulnerabilities affecting specific Bitcoin wallet implementations, libraries, and hardware devices (2011–2024). Each entry explicitly scopes the affected software — **no historical vulnerability below affected all Bitcoin wallets**, and no unverified speculation regarding early dormant addresses is included.

---

## 1. Weak Random-Number Generation & Predictable Seeds

| Incident | Date / Window | Affected Software | Technical Root Cause | Credible Reference |
| --- | --- | --- | --- | --- |
| **Android `SecureRandom` (`CVE-2013-7372`)** | Aug 2013 | Android-based Bitcoin wallets using Java `SecureRandom` | Android's OpenSSL PRNG failed to properly seed `SecureRandom` on affected OS builds, producing repeated ECDSA nonces `k` across transactions and enabling direct algebraic private-key recovery. | Bitcoin.org Security Alert (Aug 2013); `CVE-2013-7372` |
| **Blockchain.info `CVE-2014-9294`** | Dec 2014 | Blockchain.info web wallet (brief deployment window) | A software update replaced cryptographically secure random nonce generation with a weak/fixed value in signing logic, causing ECDSA nonce reuse on affected transactions before rapid rollback. | `CVE-2014-9294`; Blockchain.info incident disclosure |
| **Randstorm** | 2011–2015 (disclosed Nov 2023) | Older `BitcoinJS` browser-based wallets (e.g., Brainwallet.org, BitAddress forks on pre-2015 browsers) | `SecureRandom()` in `BitcoinJS` fell back to `Math.random()` (seeded from 32-bit timestamps/weak browser PRNGs) when `window.crypto.getRandomValues()` was unavailable, collapsing key entropy on affected browser builds. | Unciphered Randstorm Disclosure (2023) |
| **Libbitcoin Explorer `Milk Sad` (`CVE-2023-39910`)** | 2011–2023 (disclosed Aug 2023) | Libbitcoin Explorer (`bx seed` v3.x) | `bx seed` seeded `mt19937` (Mersenne Twister) with a 32-bit system clock timestamp, shrinking BIP39 entropy from $2^{128}$/$2^{256}$ to $2^{32}$ ($\sim 4.29 \times 10^9$) enumerable seeds. | `CVE-2023-39910`; Milk Sad Research Disclosure (2023) |
| **Trust Wallet Browser Extension (`CVE-2023-31290`)** | Nov 2022 (disclosed Apr 2023) | Trust Wallet browser extension v0.0.172–v0.0.182 | Extension used `MT19937` seeded with a 32-bit Unix timestamp for new wallet generation, allowing brute-force enumeration of mnemonics created during the vulnerable window. | `CVE-2023-31290`; Ledger Donjon / Trust Wallet Post-Mortem (2023) |

---

## 2. Reused & Biased ECDSA Nonces

- **Early Multi-Wallet Nonce Collisions (2013–2015):** Academic blockchain scans (Bos et al., 2014; Breitner & Heninger, 2019 — *"Biased Nonce Sense"*) identified hundreds of distinct Bitcoin public keys whose transactions reused identical ECDSA `r` values or leaked leading nonce bits due to faulty custom signing code.
- **Minerva (`CVE-2019-1547`) & TPM-Fail (`CVE-2019-11090` / `CVE-2019-16863`):** Demonstrated that timing leakage of just a few leading zero bits in ECDSA nonces on affected smartcards and cryptographic libraries allows lattice-based private-key recovery (Hidden Number Problem). Modern Bitcoin Core and `libsecp256k1` mitigate this via constant-time arithmetic and deterministic RFC 6979 nonces.

---

## 3. Browser, Mobile & Supply-Chain Wallet Compromises

- **Electrum Phishing Update Attack (2018–2020):** Malicious Electrum servers returned counterfeit error messages containing phishing links to trojanized Electrum binaries, tricking affected users into entering seeds or 2FA codes. Fixed by disabling rich-text/HTML server error messages in Electrum 3.3.3+.
- **Event-Stream / Copay `flatmap-stream` Supply-Chain Attack (Nov 2018):** A compromised npm dependency injected into BitPay's Copay wallet targeted hot-wallet private keys on affected versions (`5.0.2`–`5.1.0`) when balances exceeded a threshold.
- **Ledger Connect Kit Supply-Chain Compromise (Dec 2023):** Phished npm credentials allowed an attacker to publish malicious versions of `@ledgerhq/connect-kit` injecting a wallet drainer into web dApps (hardware device private keys themselves were not extracted; users were tricked into signing malicious transactions).

---

## 4. Hardware Wallet Physical & Side-Channel Disclosures

- **Trezor One / Model T Voltage Glitching (Kraken Security Labs, 2020):** Demonstrated that physical possession of an older STM32-based hardware wallet without a secure element allowed voltage-glitching RDP bypass to dump encrypted flash memory and brute-force short PINs offline. Mitigated by BIP39 passphrases (never stored on device) and later secure-element hardware revisions.
- **KeepKey & Early Microcontroller Power/Fault Disclosures (2019–2020):** Confirmed that general-purpose MCUs without hardened secure elements are vulnerable to physical fault/side-channel attacks when an attacker captures the physical device.

---

## Key Takeaway

Across every documented incident in Bitcoin's 15+ year history, **zero compromises broke `secp256k1` or `SHA-256` mathematically**. Every loss resulted from specific software RNG flaws, ECDSA nonce defects, supply-chain compromises, phishing, or physical hardware-layer flaws in targeted implementations.
