# 07 — Primary Source Database (Five Official Repositories & Standards)

Every constant, algorithm, and specification in this project was audited directly against the five mandatory official primary sources as of **December 2026**.

---

## 1. Bitcoin Improvement Proposals (`bitcoin/bips`)
- **Repository:** [`https://github.com/bitcoin/bips`](https://github.com/bitcoin/bips)
- **Audited Specifications:**

| File Path | Assigned | Status | Verified Technical Content |
| :--- | :--- | :--- | :--- |
| [`bip-0032.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki) | 2012-02-11 | Deployed | HD wallets; `HMAC-SHA512("Bitcoin seed", seed)`; hardened (`i >= 2^31`) vs non-hardened CKD. |
| [`bip-0039.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki) | 2013-09-10 | Deployed | Entropy `{128,160,192,224,256}` bits; `CS = ENT/32`; `2048`-word NFKD list; `PBKDF2-HMAC-SHA512` (2,048 rounds). |
| [`bip-0044.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0044.mediawiki) | 2014-04-24 | Deployed | Multi-account hierarchy `m / 44' / coin_type' / account' / change / address_index`. |
| [`bip-0141.mediawiki`](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0141.mediawiki) | 2015-12-21 | Deployed | SegWit v0 (`P2WPKH` 20 B, `P2WSH` 32 B); 4M weight units; active block 481,824 (2017-08-24). |
| [`bip-0340.mediawiki`](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0340.mediawiki) | 2020-01-19 | Deployed | Schnorr signatures on `secp256k1`; 32 B x-only pubkeys; 64 B `(r, s)` sigs; tagged hashes. |
| [`bip-0341.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki) | 2020-01-19 | Deployed | Taproot (`P2TR`, SegWit v1); `TapTweak`, `TapLeaf`, `TapBranch`; active block 709,632 (2021-11-14). |
| [`bip-0342.mediawiki`](https://raw.githubusercontent.com/bitcoin/bips/master/bip-0342.mediawiki) | 2020-01-19 | Deployed | Tapscript validation rules and signature message construction. |
| [`bip-0360.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki) | 2024-12-18 (v0.13.0 Dec 2026) | Draft | Pay-to-Merkle-Root (`P2MR`), SegWit v2 `bc1z…`; removes Taproot key path to block long-exposure quantum attacks. |
| [`bip-0361.mediawiki`](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki) | 2026-02-11 | Draft | Post-Quantum Migration & Legacy Signature Sunset (Phase A disallow new vulnerable outputs; Phase B legacy freeze). |

---

## 2. Bitcoin Core (`bitcoin/bitcoin`)
- **Repository:** [`https://github.com/bitcoin/bitcoin`](https://github.com/bitcoin/bitcoin)
- **Audited Source Files:**
  - [`src/crypto/sha256.cpp`](https://raw.githubusercontent.com/bitcoin/bitcoin/master/src/crypto/sha256.cpp): `CSHA256` with FIPS 180-4 IVs (`0x6a09e667ul`..`0x5be0cd19ul`), 64 round constants (`0x428a2f98ul`..`0xc67178f2ul`), hardware acceleration (`USE_SSE4`, `USE_AVX2`, `USE_SHANI`).
  - [`src/crypto/ripemd160.cpp`](https://raw.githubusercontent.com/bitcoin/bitcoin/master/src/crypto/ripemd160.cpp): `CRIPEMD160` dual-line compression (`f1`–`f5`, `R11`–`R51`, `R12`–`R52`), IV starting `0x67452301ul`.
  - [`src/pubkey.cpp`](https://raw.githubusercontent.com/bitcoin/bitcoin/master/src/pubkey.cpp): `CPubKey` (`Verify`, `RecoverCompact`, `Derive`, `CheckLowS`) and `XOnlyPubKey` (`NUMS_H`, `VerifySchnorr`, `ComputeTapTweakHash`, `CheckTapTweak`, `CreateTapTweak`).
  - *Audit Note:* `src/script/interpreter.cpp` exceeded single-chunk sandbox read limits (`IncompleteRead` at 49,152 bytes) and is logged in [`../docs/post-quantum-bitcoin.md`](../docs/post-quantum-bitcoin.md) for local full-file inspection in follow-on analysis.

---

## 3. `libsecp256k1` (`bitcoin-core/secp256k1`)
- **Repository:** [`https://github.com/bitcoin-core/secp256k1`](https://github.com/bitcoin-core/secp256k1) (Verified release tag `v0.7.1`)
- **Audited Source Files:**
  - `src/group_impl.h`: `SECP256K1_B = 7`, generator `SECP256K1_G` (`Gx = 0x79be667e...16f81798`, `Gy = 0x483ada77...fb10d4b8`), prime-order cofactor $h=1$.
  - `src/scalar_4x64_impl.h`: Group order `SECP256K1_N` (`0xFFFFFFFF...D0364141`) and low-$S$ threshold `SECP256K1_N_H` (`0x7FFFFFFF...681B20A0`).
  - `src/scalar_impl.h`: GLV endomorphism `secp256k1_const_lambda` (`0x5363AD4C...1B23BD72`), Eisenstein factorization $n = a^2 + ab + b^2$.
  - `src/secp256k1.c`: Default deterministic ECDSA nonce via `nonce_function_rfc6979_impl`.
  - `src/modules/schnorrsig/main_impl.h`: `secp256k1_schnorrsig_sign32`, `secp256k1_schnorrsig_verify`, precomputed tagged SHA-256 midstates for `"BIP0340/aux"`, `"BIP0340/nonce"`, `"BIP0340/challenge"`.
  - `src/ecmult_gen_impl.h`: Constant-time signed-comb scalar multiplication (`secp256k1_ge_storage_cmov`, `secp256k1_fe_cmov`, `secp256k1_scalar_cmov`) and runtime scalar blinding (`secp256k1_ecmult_gen_blind`).

---

## 4. Trezor Python Mnemonic (`trezor/python-mnemonic`)
- **Repository:** [`https://github.com/trezor/python-mnemonic`](https://github.com/trezor/python-mnemonic)
- **Audited Source File:** [`src/mnemonic/mnemonic.py`](https://github.com/trezor/python-mnemonic/blob/master/src/mnemonic/mnemonic.py)
- **Verified Implementation Details:**
  - `PBKDF2_ROUNDS = 2048`, `self.radix = 2048`.
  - `strength` validated against `[128, 160, 192, 224, 256]` bits; uses `secrets.token_bytes(strength // 8)`.
  - Checksum length `concatLenBits // 33` (4 bits for 128-bit entropy, 8 bits for 256-bit entropy) extracted from `hashlib.sha256(entropy).digest()`.
  - Unicode normalization via `unicodedata.normalize("NFKD", ...)` before `hashlib.pbkdf2_hmac("sha512", ..., 2048)`.
  - Master key derivation helper uses `hmac.new(b"Bitcoin seed", seed, digestmod=hashlib.sha512).digest()`.
  - *Minor Docstring Bug Observed:* Method docstring states "Number of bytes used as entropy" whereas the implementation expects bits (`strength // 8`).

---

## 5. NIST Post-Quantum Cryptography Project (`csrc.nist.gov`)
- **Portal:** [`https://csrc.nist.gov/projects/post-quantum-cryptography`](https://csrc.nist.gov/projects/post-quantum-cryptography)
- **Audited Standards & Milestones:**
  - **FIPS 203 (`ML-KEM`):** Finalized Aug 13, 2024 ([PDF](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.203.pdf)).
  - **FIPS 204 (`ML-DSA`):** Finalized Aug 13, 2024 ([PDF](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.204.pdf)) — signature sizes 2,420 / 3,309 / 4,627 bytes.
  - **FIPS 205 (`SLH-DSA`):** Finalized Aug 13, 2024 ([PDF](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.205.pdf)) — signature sizes 7,856 / 17,088 / 49,856 bytes.
  - **NIST IR 8545 (`HQC`):** Selected Mar 11, 2025 as backup code-based KEM ([NIST News](https://csrc.nist.gov/news/2025/hqc-announced-as-a-4th-round-selection)).
  - **FIPS 206 (`FN-DSA` / FALCON):** Draft as of Dec 2026 (Sep 2026 fixed-point arithmetic proposal; 666 / 1,280 byte sigs).
  - **NIST IR 8547 (Oct 2026):** Deprecates RSA/ECDSA/EdDSA after **2030**; disallows after **2035**.
