# 10 — Primary Source Bibliography

All URLs and publication dates below were verified directly during initial research (December 2026).

---

## 1. Mandatory Official Repositories & Standards
1. **Bitcoin Improvement Proposals (`bitcoin/bips`):** `https://github.com/bitcoin/bips`
   - BIP-32 (2012-02-11): `https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki`
   - BIP-39 (2013-09-10): `https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki`
   - BIP-44 (2014-04-24): `https://github.com/bitcoin/bips/blob/master/bip-0044.mediawiki`
   - BIP-141 (2015-12-21): `https://raw.githubusercontent.com/bitcoin/bips/master/bip-0141.mediawiki`
   - BIP-340 (2020-01-19): `https://raw.githubusercontent.com/bitcoin/bips/master/bip-0340.mediawiki`
   - BIP-341 (2020-01-19): `https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki`
   - BIP-342 (2020-01-19): `https://raw.githubusercontent.com/bitcoin/bips/master/bip-0342.mediawiki`
   - BIP-360 (`P2MR`, 2024-12-18 / v0.13.0 Dec 2026): `https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki`
   - BIP-361 (2026-02-11 / Apr 15, 2026): `https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki` & `https://bip361.org/`
2. **Bitcoin Core (`bitcoin/bitcoin`):** `https://github.com/bitcoin/bitcoin`
   - `src/crypto/sha256.cpp`: `https://raw.githubusercontent.com/bitcoin/bitcoin/master/src/crypto/sha256.cpp`
   - `src/crypto/ripemd160.cpp`: `https://raw.githubusercontent.com/bitcoin/bitcoin/master/src/crypto/ripemd160.cpp`
   - `src/pubkey.cpp`: `https://raw.githubusercontent.com/bitcoin/bitcoin/master/src/pubkey.cpp`
3. **`libsecp256k1` (`bitcoin-core/secp256k1`, v0.7.1):** `https://github.com/bitcoin-core/secp256k1/blob/master/README.md`
4. **Trezor Python Mnemonic (`trezor/python-mnemonic`):** `https://github.com/trezor/python-mnemonic/blob/master/src/mnemonic/mnemonic.py`
5. **NIST Post-Quantum Cryptography Project:** `https://csrc.nist.gov/projects/post-quantum-cryptography`
   - FIPS 203 (`ML-KEM`, Aug 13, 2024): `https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.203.pdf`
   - FIPS 204 (`ML-DSA`, Aug 13, 2024): `https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.204.pdf`
   - FIPS 205 (`SLH-DSA`, Aug 13, 2024): `https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.205.pdf`
   - HQC 4th-Round Selection / NIST IR 8545 (Mar 11, 2025): `https://csrc.nist.gov/news/2025/hqc-announced-as-a-4th-round-selection`
   - FIPS 206 (`FN-DSA`) Draft Status (Sep 2026): `https://brandefense.io/pqc/standards/fips-206-fn-dsa/`
   - NIST IR 8547 (Oct 2026) Overview: `https://quantumsecuritydefence.com/insights/fips-204-ml-dsa/`

---

## 2. Quantum Computing & Bitcoin Post-Quantum Migration
- Roetteler, Naehrig, Svore, Lauter (ASIACRYPT 2017), *Quantum Resource Estimates for Computing Elliptic Curve Discrete Logarithms*: `https://arxiv.org/html/1706.06752v3`
- Häner, Jaques, Naehrig, Roetteler, Soeken (PQCrypto 2020), *Improved Quantum Circuits for Elliptic Curve Discrete Logarithms*: `https://arxiv.org/html/2001.09580v1`
- Gidney & Ekerå (*Quantum* 5, 433, Apr 15, 2021), *How to factor 2048 bit RSA integers in 8 hours using 20 million noisy qubits*: `https://quantum-journal.org/papers/q-2021-04-15-433/`
- Webber et al. (*AVS Quantum Sci.* 4, 013801, 2022), *The impact of hardware specifications on reaching quantum advantage in the fault-tolerant regime*: `https://pubs.aip.org/avs/aqs/article-abstract/4/1/013801/2835275`
- Craig Gidney (May 2025), *How to factor 2048 bit RSA integers with less than a million noisy qubits*: `https://arxiv.org/abs/2505.15917`
- Babbush, Zalcman, Gidney et al. (Google Quantum AI, Mar 2026, ePrint 2026/625) Analysis: `https://www.pqbyte.com/insights/post-quantum-risk-digital-assets/`
- Amy, Di Matteo, Gheorghiu, Mosca, Parent, Schanck (SAC 2016), *Estimating the cost of generic quantum pre-image attacks on SHA-2 and SHA-3*: `https://arxiv.org/html/1603.09383`
- Aggarwal, Brennen, Lee, Santha, Tomamichel (*Ledger* Vol. 3, 2018), *Quantum Attacks on Bitcoin, and How to Protect Against Them*: `https://arxiv.org/abs/1710.10377`
- Pont et al. (Oct 2024), *Bitcoin UTXO Post-Quantum Migration Estimates*: `https://arxiv.org/abs/2410.16965`
- Chaincode Labs (May 2025), *Bitcoin and Quantum Computing*: `https://chaincode.com/bitcoin-post-quantum.pdf`
- Bitcoin Optech — Quantum Resistance: `https://bitcoinops.org/en/topics/quantum-resistance/`
- Google Quantum AI (Oct 15, 2026), *Magic State Cultivation on Willow*: `https://blog.google/innovation-and-ai/models-and-research/quantum-computing/magic-state-cultivation-quantum-computing/`
- Quantinuum (Nov 2025 / Nov 2026), *Introducing Helios*: `https://www.quantinuum.com/blog/introducing-helios-the-most-accurate-quantum-computer-in-the-world`
- IBM Quantum (Nov 11, 2026), *Nighthawk r3 Announcement*: `https://newsroom.ibm.com/2026-11-11-ibm-quantum-nighthawk-demonstrates-new-levels-of-speed-and-quality,-with-plans-to-scale-beyond-1,000-qubits-in-2027`
- Caltech (Sep/Nov 2025), *6,100-Qubit Neutral-Atom Array*: `https://www.caltech.edu/about/news/caltech-team-sets-record-with-6100-qubit-array`
- Microsoft Quantum (2026), *Path to Majorana 2*: `https://quantum.microsoft.com/en-us/vision/path-to-majorana-2`

---

## 3. Artificial Intelligence, Cryptanalysis & Vulnerability Discovery
- Aron Gohr (CRYPTO 2019), *Improving Attacks on Round-Reduced Speck32/64 Using Deep Learning*: `https://www.researchgate.net/publication/335074340_Improving_Attacks_on_Round-Reduced_Speck3264_Using_Deep_Learning`
- Benamira, Gerault, Peyrin, Tan (EUROCRYPT 2021), *A Deeper Look at Machine Learning-Based Cryptanalysis*: `https://www.researchgate.net/publication/352423195_A_Deeper_Look_at_Machine_Learning-Based_Cryptanalysis`
- Gohr, Leander, Neumann (2022), *An Assessment of Differential-Neural Distinguishers*: `https://eprint.iacr.org/2022/1521`
- Wenger et al. (Meta AI, 2022), *SALSA: Attacking Lattice Cryptography with Transformers*: `https://arxiv.org/html/2207.04785v2`
- Li et al. (Meta AI, NeurIPS 2023), *SALSA VERDE*: `https://proceedings.neurips.cc/paper_files/paper/2023/file/a75db7d2ee1e4bee8fb819979b0a6cad-Paper-Conference.pdf`
- Weighted Neural Distinguishers on SIMECK (2024): `https://pmc.ncbi.nlm.nih.gov/articles/PMC11623040/`
- Anthropic Research (Jul 28, 2026), *Discovering Cryptographic Weaknesses (Claude Mythos Preview)*: `https://www.anthropic.com/research/discovering-cryptographic-weaknesses`
- Anthropic (Apr 7, 2026), *Mythos Preview Vulnerability Discovery*: `https://www.anthropic.com/research/mythos-preview`
- Google DeepMind (Dec 14, 2023), *FunSearch*: `https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/`
- Google DeepMind (Jul 25, 2024), *AlphaProof & AlphaGeometry 2 IMO 2024*: `https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/`
- Google DeepMind (May 14, 2025 & May 7, 2026), *AlphaEvolve*: `https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/` & `https://deepmind.google/blog/alphaevolve-impact/`
- OpenAI (Oct 30, 2025), *Introducing Aardvark (Codex Security)*: `https://openai.com/index/introducing-aardvark/`
- Google Project Zero / Big Sleep (`CVE-2025-6965`, Jul 2025): `https://futureskills.academy/lab/incidents/google-big-sleep-sqlite-zeroday-foiled/`
- Danial et al. (Nov 2020), *EM-X-DL Cross-Device Deep Learning Side-Channel Attack*: `https://arxiv.org/abs/2011.06139`

---

## 4. Satoshi Nakamoto & Historical Cryptographic Failures
- Sergio Demian Lerner (Apr 17, 2013), *The Well Deserved Fortune of Satoshi Nakamoto*: `https://bitslog.com/2013/04/17/the-well-deserved-fortune-of-satoshi-nakamoto/`
- Deloitte Risk Advisory (2020), *Quantum Computers and the Bitcoin Blockchain*: `https://www.deloitte.com/nl/en/services/risk-advisory/perspectives/quantum-computers-and-the-bitcoin-blockchain.html`
- QuantEcon QEN202602 (2026), *Bitcoin Post-Quantum Analysis & Exposed Supply*: `https://www.quantecon.ai/qen/202602`
- Human Rights Foundation, *The Quantum Threat to Bitcoin*: `https://hrf.org/latest/the-quantum-threat-to-bitcoin/`
- NVD `CVE-2013-7372` (Android `SecureRandom`, Aug 2013): `https://nvd.nist.gov/vuln/detail/cve-2013-7372` & `https://bitcoin.org/en/alert/2013-08-11-android`
- Ryan Castellucci (DEF CON 23, Aug 2015), *Measuring the Use and Abuse of Brain Wallets*: `https://rya.nc/files/measuring_the_use_and_abuse_of_brain_wallets.pdf`
- OpenSSL `CVE-2019-1547` (Sep 2019): `https://www.cve.org/CVERecord?id=CVE-2019-1547`
- Minerva ECDSA Timing Project (2019): `https://minerva.crocs.fi.muni.cz/`
- Moghimi et al. (USENIX Security 2020), *TPM-Fail (`CVE-2019-11090`)*: `https://files.usenix.org/s3fs-public/cdn/sec20-moghimi-tpm.pdf`
- Trust Wallet `CVE-2023-31290` (Apr 2023): `https://nvd.nist.gov/vuln/detail/CVE-2023-31290`
- Libbitcoin Explorer "Milk Sad" `CVE-2023-39910` (Aug 8, 2023): `https://milksad.info/disclosure.html` & `https://nvd.nist.gov/vuln/detail/CVE-2023-39910`
- Randstorm Disclosure Analysis (Kaspersky, Nov 29, 2023): `https://www.kaspersky.com/blog/vulnerability-in-hot-cryptowallets-from-2011-2015/49943/`
- Dark Skippy Hardware Wallet Nonce Exfiltration (Aug 2024): `https://darkskippy.com/`
