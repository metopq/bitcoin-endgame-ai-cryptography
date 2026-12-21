# 05 — Satoshi Nakamoto & Early Wallet Security Assessment

**Scope:** Strictly analytical and defensive study of public blockchain structures and cryptographic exposure. This project never targets, scans, or attempts recovery on real Bitcoin wallets.  
**Epistemic Tags:** `[PROVEN]` | `[DEMONSTRATED]` | `[THEORETICAL]` | `[SPECULATIVE]`

---

## 1. Early Bitcoin Wallet Architecture (2009–2010)

In Bitcoin v0.1 (released January 2009), block coinbase rewards did not use hashed addresses (`1…` `P2PKH`). Instead, the mining software generated a fresh `secp256k1` keypair for each mined block and locked the 50 BTC reward with a **Pay-to-Public-Key (`P2PK`)** output script:

```text
<65-byte uncompressed secp256k1 pubkey: 0x04 || X (32 bytes) || Y (32 bytes)> OP_CHECKSIG
```

- **Key Compression History (`[PROVEN]`):** Early wallets emitted 65-byte uncompressed public keys; Bitcoin Core 0.6.0 (March 30, 2012) switched to 33-byte compressed keys (`0x02`/`0x03 || X`) by default. Both uncompressed and compressed keys encode the exact same mathematical point $Q = dG$ and offer identical classical and quantum security.
- **No HD Seed Tree (`[PROVEN]`):** BIP-32 (2012) and BIP-39 (2013) did not exist in 2009. Early wallets (`wallet.dat` Berkeley DB keypools) stored independent random `secp256k1` private keys—meaning early P2PK coins have **no underlying BIP-39 mnemonic** that could later be proven via a zero-knowledge recovery scheme.

---

## 2. The Patoshi Pattern & Attribution Boundaries

- **Sergio Demian Lerner's Analysis (`[DEMONSTRATED]` statistical clustering, `[SPECULATIVE]` identity proof):**
  - In [*The Well Deserved Fortune of Satoshi Nakamoto* (Apr 17, 2013)](https://bitslog.com/2013/04/17/the-well-deserved-fortune-of-satoshi-nakamoto/) and subsequent [Bitslog refinements](https://bitslog.com/tag/patoshi/), Lerner examined blocks `0` through `36,288` (1,814,400 BTC awarded; 1,148,800 BTC / 63% unspent).
  - He identified a single dominant early miner ("Patoshi") via two non-cryptographic software fingerprints:
    1. Coinbase `extraNonce` values incrementing along constant-slope lines that reset on node restart.
    2. Block header `nonce` least-significant bytes restricted to the ranges `0–9` and `19–58`.
  - Refined estimates place Patoshi's unspent holdings at **~1.0M to ~1.1M BTC** across ~22,000 distinct P2PK coinbase outputs.
- **Critical Epistemic Distinction:** The Patoshi pattern is a **statistical metadata cluster**, not cryptographic proof of private-key ownership. Every Patoshi block was mined to a distinct freshly generated public key, so compromising one key would **not** algebraically compromise the other ~21,999 keys.

---

## 3. Quantifying Exposed Public Keys Across the Bitcoin UTXO Set

*(Note: Estimates below use different UTXO snapshot dates and methodologies and are **not additive**.)*

| Dataset / Analyst | Snapshot Date | Category | Exposed Supply | Share of Supply | Source |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Mark Erhardt (Dune)** via Chaincode Labs | 2023 UTXO set | `P2PK` outputs | **~1.72M BTC** | ~8.7% (~0.025% of UTXOs) | [QEN202602](https://www.quantecon.ai/qen/202602); [HRF](https://hrf.org/latest/the-quantum-threat-to-bitcoin/) |
| **Mark Erhardt (Dune)** via Chaincode Labs | 2023 UTXO set | `P2TR` (Taproot) outputs | **~146,715 BTC** | ~0.74% (~32.5% of UTXOs) | [QEN202602](https://www.quantecon.ai/qen/202602) |
| **Deloitte Risk Advisory** | 2020-era analysis | `P2PK` + reused `P2PKH` | **~4.0M BTC** | ~25% of then-supply | [Deloitte](https://www.deloitte.com/nl/en/services/risk-advisory/perspectives/quantum-computers-and-the-bitcoin-blockchain.html) |
| **Project Eleven** via Chaincode Labs | Jan 17, 2025 | All exposed pubkeys | **~6.26M BTC** | ~30% of supply | [QEN202602](https://www.quantecon.ai/qen/202602) |
| **BIP-361 Specification** | Mar 1, 2026 | Revealed pubkeys total | **> 34% of supply** | >34% | [BIP-361](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki); [QEN202602](https://www.quantecon.ai/qen/202602) |

---

## 4. What Is Public On-Chain vs. Cryptographically Protected

| Exposure Class | Output Types | Publicly Visible On-Chain | Cryptographically Protected | Quantum Attack Window |
| :--- | :--- | :--- | :--- | :--- |
| **Long-Exposure** | `P2PK`, bare multisig (`P2MS`), `P2TR` (Taproot), reused `P2PKH`/`P2WPKH` | Exact `secp256k1` public key $Q = dG$ (or tweaked x-only key $Q$) | Private scalar $d$ (protected only by ECDLP) | **Unbounded offline window** (days, weeks, or months) |
| **Short-Exposure** | Unspent, never-reused `P2PKH`, `P2WPKH`, `P2SH`, `P2WSH`, proposed `P2MR` (`BIP-360`) | Only `HASH160(Q)` or `SHA256(script)` | Both $Q$ (behind hash preimage) and $d$ (behind ECDLP) | **Mempool confirmation window** (~10 minutes once broadcast) |

---

## 5. Quantum Vulnerability & The "Satoshi Coins" Governance Dilemma

1. **Why Early P2PK Coins Are Uniquely Exposed (`[PROVEN]` structure / `[THEORETICAL]` attack):**
   - Unlike modern unspent `P2WPKH` coins, Satoshi-era `P2PK` coins sit in the **long-exposure** bucket. A fault-tolerant quantum computer running Shor's algorithm does not need a 10-minute mempool speed—even a slow machine taking 24 hours per key (Webber et al.: 13M physical qubits; Babbush et al. 2026: <500k physical qubits in minutes) could systematically derive keys for high-value P2PK outputs.
   - Note that **Block 0 (Genesis Block, 50 BTC)** is unspendable by consensus rule (omitted from Bitcoin Core's UTXO set), so its coinbase cannot be moved even if its key were broken.
2. **The Governance Dilemma (`[PROVEN]` policy tension):**
   - If early P2PK keys are permanently lost or their owners remain silent, those coins **cannot voluntarily migrate** to BIP-360 / post-quantum outputs.
   - Leaving them spendable forever creates a **~1.72M BTC quantum bounty** that would fund the first adversary to build a CRQC and shock Bitcoin's monetary supply.
   - Conversely, freezing legacy outputs (**BIP-361 Phase B**) or rate-limiting P2PK spends (**Hourglass V2**, 1 BTC/block) challenges Bitcoin's historical norm of absolute property immutability—making Satoshi's early wallets the defining philosophical and engineering governance question of Bitcoin's post-quantum transition.
