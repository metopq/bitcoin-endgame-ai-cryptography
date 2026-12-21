# BIP39 Seed Phrase Compromise Methods & Architectural Distinctions

**Repository:** `metopq/bitcoin-endgame-ai-cryptography`  
**Maintainer:** Rashid (`@metopq`)

This document examines the full attack surface targeting BIP39 recovery phrases (`12`-word and `24`-word), their PBKDF2-HMAC-SHA512 seed derivation, and downstream wallet storage.

---

## 1. Critical Architectural Distinction: Mnemonic vs. Derived Seed vs. Wallet Keys

Compromising different layers of the BIP39/BIP32 stack has sharply different blast radii:

| Compromised Layer | What an Attacker Obtains | Blast Radius | Can the Attacker Recover Upstream? |
| --- | --- | --- | --- |
| **1. Original BIP39 Mnemonic (+ optional passphrase)** | Exact entropy `ENT` (128 or 256 bits) + optional passphrase string. | **Total.** Can derive every BIP32/BIP44/BIP84/BIP86 account, every chain, and every future address indefinitely. | Already at the root. |
| **2. Derived 512-bit BIP39 Seed** | Output of `PBKDF2-HMAC-SHA512(mnemonic, "mnemonic" + passphrase, 2048)`. | **Total for that passphrase.** Can compute BIP32 master key `(m, c)` and every derived private key under that seed. | **No.** Inverting `PBKDF2-HMAC-SHA512` to recover the original words or passphrase is computationally infeasible. |
| **3. Wallet Storing Derived Keys (`xprv` or child `d_i`)** | Either an account-level `xprv` or individual child private key(s) `d_i`. | **Scoped** to the leaked child key(s) or account subtree — **unless** an attacker holds *both* a non-hardened child private key `d_i` and the parent `xpub`/chain code, which algebraically recovers the parent private key (BIP32 non-hardened key-recovery property). | Cannot recover the BIP39 mnemonic or other hardened accounts (`m/84'/0'/1'`). |

---

## 2. Cryptographic & Generation Weaknesses

1. **12-Word vs. 24-Word Entropy Boundaries:** Properly generated 12-word (`128`-bit, $2^{128} \approx 3.40 \times 10^{38}$) and 24-word (`256`-bit, $2^{256} \approx 1.16 \times 10^{77}$) phrases are both classically unbreakable by brute force. The 24-word option adds margin against theoretical Grover quadratic speedup ($2^{128}$ vs. $2^{64}$ quantum oracle queries) and multi-target attacks, at the cost of higher human backup transcription errors.
2. **Checksum Misconceptions (`CS = ENT / 32`):** The `4`-bit (12-word) or `8`-bit (24-word) SHA-256 checksum validates word integrity; it adds **zero** secret entropy. Conversely, an attacker guessing random word combinations only needs to test the $1/16$ (or $1/256$) subset that passes checksum validation — which still leaves $2^{128}$ or $2^{256}$ valid phrases.
3. **Entropy Weaknesses & Predictable Mnemonic Generation:** If a wallet derives `ENT` from a 32-bit PRNG (`MT19937`, `Math.random()`, system timestamps) or human-chosen "favorite words," the entire BIP39 wordlist collapses to a trivially searchable space (historically demonstrated in `Milk Sad` `CVE-2023-39910` and Trust Wallet `CVE-2023-31290`).
4. **Weak Wallet Generation / Backdoored Seed Generators:** Malicious online "seed phrase generators" or tampered wallet binaries select mnemonics from an attacker-controlled seed pool or pre-generated list.
5. **Weak Passphrase Protection (25th Word):** An optional BIP39 passphrase only defends against physical mnemonic theft if it has high entropy. Short dictionary words or personal dates are crackable offline at millions of PBKDF2-HMAC-SHA512 hashes per second on GPU clusters (e.g., `hashcat` mode `28501`/`12100`).
6. **PBKDF2-HMAC-SHA512 Security Assumptions:** BIP39 uses `2,048` iterations of `PBKDF2-HMAC-SHA512`, which is **not** memory-hard (unlike Argon2id or scrypt). While `2,048` rounds cannot be inverted on a 128-bit random mnemonic, it offers modest brute-force resistance for weak user-chosen passphrases when the 12/24 words are already known.

---

## 3. Host, Operational & Supply-Chain Compromise Vectors

7. **Direct Seed Phrase Exposure:** Photographing seed cards, storing them in plaintext notes, or pasting them into websites.
8. **Clipboard Leakage & Clipboard-Hijacking Malware:** Copying a mnemonic or address exposes it to background processes monitoring the OS clipboard buffer.
9. **Malware & Infostealers:** Commodity info-stealers scan browsers, desktop wallets, `.txt`/`.pdf` files, and extension storage for 12/24-word English BIP39 patterns.
10. **Keyloggers & Screen-Capture Spyware:** Capturing keystrokes or screenshots while a user enters or restores a mnemonic on a networked computer or phone.
11. **Phishing (Fake Wallet Sites & Support Scams):** Tricking users into typing their 12/24-word recovery phrase into a counterfeit web form or fake wallet update prompt.
12. **Social Engineering & Coercion:** Impersonation, SIM-swapping combined with cloud recovery, or physical coercion ("$5 wrench" threat model).
13. **Physical Theft of Seed Backups:** Burglary, photographic capture of paper/metal backups, or tamper-evident seal bypass.
14. **Cloud Backup Exposure:** Auto-syncing screenshots or wallet backup files to iCloud, Google Drive, or Dropbox accounts later breached via credential stuffing or session hijacking.
15. **Insecure Local Storage:** Unencrypted wallet files, world-readable directories, or weak local PIN/password encryption on mobile/desktop apps.
16. **Memory Extraction:** Dumping mnemonic words or derived seeds from RAM of an unlocked software wallet.
17. **Wallet Implementation Vulnerabilities:** Bugs in BIP39 NFKD Unicode normalization, improper entropy truncation, or leaked derivation paths/xprvs in wallet software.
18. **Supply-Chain Compromises:** Malicious dependency updates (npm/PyPI package hijacking), compromised build pipelines, or pre-initialized hardware wallets shipped with scratch-off fake seed cards.

---

## Summary Takeaway

For a properly CSPRNG-generated 12- or 24-word BIP39 phrase, **operational, malware, phishing, and implementation attacks account for virtually 100% of real-world compromises**, while direct mathematical recovery of the mnemonic remains computationally infeasible.
