# 03 — Artificial Intelligence Threat Assessment

**Date:** December 2026  
**Epistemic Tags:** `[PROVEN]` | `[DEMONSTRATED]` | `[THEORETICAL]` | `[SPECULATIVE]`

---

## 1. Executive Synthesis: The Two-Front AI Reality

Artificial intelligence affects Bitcoin security across two sharply divergent fronts:

1. **Mathematical Cryptanalysis of Primitives (`[DEMONSTRATED]` reduced-round only; `[PROVEN ABSENCE]` on Bitcoin):** AI models have improved attacks on reduced-round lightweight ciphers, sparse-secret LWE lattices, and a non-deployed NIST candidate (`HAWK-256`), but have achieved **zero** breaks or meaningful round-margin reductions against full-round `SHA-256` (64 rounds) or `secp256k1` ECDLP.
2. **Automated Software Vulnerability Discovery & Side-Channel Exploitation (`[PROVEN]` Active Threat):** Between late 2024 and December 2026, agentic AI systems from Google DeepMind / Project Zero, OpenAI, Anthropic, and DARPA AIxCC transitioned from benchmark toys to production-grade 0-day finders across C/C++ cryptographic and systems libraries. **This—not breaking SHA-256—is the immediate AI threat to Bitcoin.**

---

## 2. Neural Cryptanalysis & Agentic Primitive Attacks

### 2.1 Verified Milestones (2019–2026)

| System / Study | Date | Status | Verified Result | Full-Round / Bitcoin Impact | Primary Source |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Aron Gohr** (CRYPTO 2019) | 2019 | `[DEMONSTRATED]` | Neural differential distinguishers improved cryptanalysis on **11-round Speck32/64**, exploiting ciphertext-pair features beyond classical differential tables. | Reduced-round lightweight cipher only. | [CRYPTO 2019](https://www.researchgate.net/publication/335074340_Improving_Attacks_on_Round-Reduced_Speck3264_Using_Deep_Learning) |
| **Benamira et al.** (EUROCRYPT 2021) | 2021 | `[PROVEN]` | Proved Gohr's neural distinguishers approximate classical differential/ciphertext-distribution properties rather than learning algebraic inversion. | Clarified structural limits of black-box neural cryptanalysis. | [EUROCRYPT 2021](https://www.researchgate.net/publication/352423195_A_Deeper_Look_at_Machine_Learning-Based_Cryptanalysis) |
| **Gohr, Leander, Neumann** | 2022 | `[PROVEN]` | Audited multi-ciphertext-pair neural distinguishers (`ePrint 2022/1521`); showed claimed gains over [Goh19] baselines are frequently marginal or non-existent. | Tempered overstated ML-cryptanalysis claims. | [ePrint 2022/1521](https://eprint.iacr.org/2022/1521) |
| **Meta AI SALSA → PICANTE → VERDE** | 2022–2023 | `[DEMONSTRATED]` | Transformers trained on noisy inner products ($b = a\cdot s + e \bmod q$) recovered small/sparse binary, ternary, and narrow-Gaussian LWE secrets up to $n=512$ (`VERDE`, NeurIPS 2023). | Affects only sparse/small-secret LWE; NIST `ML-KEM`/`ML-DSA` parameters unaffected. | [SALSA arXiv:2207.04785](https://arxiv.org/html/2207.04785v2); [VERDE NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/file/a75db7d2ee1e4bee8fb819979b0a6cad-Paper-Conference.pdf) |
| **Weighted Neural Distinguishers (SIMECK)** | 2024 | `[DEMONSTRATED]` | Improved related-key neural accuracy on 15-round SIMECK32/64 (`0.547→0.568`), 19-round SIMECK48/96 (`0.516→0.523`), and 22-round SIMECK64/128 (`0.519→0.526`). | Reduced-round lightweight ciphers only. | [PMC11623040 (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11623040/) |
| **Anthropic Claude Mythos Preview — HAWK-256** | Jul 28, 2026 | `[DEMONSTRATED]` | Semi-autonomous agentic loop (~60 hrs, ~\$100K API cost) discovered a **nontrivial lattice automorphism** in Module-LIP candidate `HAWK` (NIST Round-3 additional signature call), reducing key-recovery cost from **$2^{64}$ to $2^{38}$**. | **Exponential attack** on a non-deployed, withdrawn candidate. `ML-KEM`, `ML-DSA`, `FN-DSA`, and `secp256k1` **unaffected**. | [Anthropic Research (Jul 28, 2026)](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) |
| **Anthropic Claude Mythos Preview — 7-Round AES-128** | Jul 28, 2026 | `[DEMONSTRATED]` / `[THEORETICAL]` | Autonomous scaffold (~1B output tokens, ~\$100K) invented the **"Möbius Bridge"** transform, giving a **200–800× speedup** on meet-in-the-middle attacks against 7-of-10-round AES-128 (still requires ~**$2^{105}$ chosen plaintexts**). | Impractical; **full 10-round AES unaffected**. | [Anthropic Research](https://www.anthropic.com/research/discovering-cryptographic-weaknesses); [Möbius Bridge CoT PDF](https://www.anthropic.com/document/aes_mobius_bridge_cot.pdf) |
| **Anthropic Mythos — LEA / Serpent / SHA-1** | Jul 28, 2026 | `[DEMONSTRATED]` | Practical key recovery on **13-round LEA** (<$2^{30}$ plaintexts, <1 hr on desktop; full cipher is 24 rounds), **6-round Serpent-128** (full: 32 rounds), and <10× gains on Salsa20, Poseidon, and SHA-1. | Reduced-round or marginal improvements; full-round primitives intact. | [Anthropic Research (Jul 28, 2026)](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) |

### 2.2 Why Deep Learning Fails on Full-Round `SHA-256` and `secp256k1` ECDLP
- **Cryptographic Avalanche vs. Smooth Gradients (`[PROVEN]`):** Gradient descent requires local smoothness—small input perturbations must correlate with predictable changes in loss. In 64-round `SHA-256`, flipping 1 input bit flips ~50% of output bits independently. Similarly, on `secp256k1`, $d \mapsto (dG)_x$ behaves as a pseudorandom permutation over a $2^{256}$-element group; $d$ and $d+1$ share zero geometric locality in $\mathbb{F}_p$.
- **Lookup-Table Memorization:** Claims of neural networks "reversing SHA-256" in non-peer-reviewed preprints reflect overfitting/memorization over tiny training sets rather than algebraic generalization ([Fact-check, 2026](https://www.trickyworld.in/artificial-intelligence-machine-learning/natural-language-processing-nlp/can-ai-reverse-sha-256-and-steal-bitcoin-a-2026-fact-check-of-the-neural-network-paper/)).

---

## 3. AI Mathematical Discovery & Automated Theorem Proving

| System | Organization & Date | Mechanism | Verified Breakthrough | Cryptographic Relevance |
| :--- | :--- | :--- | :--- | :--- |
| **FunSearch** | Google DeepMind (*Nature*, Dec 14, 2023) | LLM-guided evolutionary program search + fast automated scorer | Improved cap set lower bound for $n=8$ from **496 to 512** (largest gain in 20 years) ([Blog](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)). | Requires a human algorithmic skeleton and cheap numeric fitness signal—unavailable for ECDLP. |
| **AlphaProof** | Google DeepMind (IMO Jul 2024 / *Nature* Nov 2025) | 3B transformer + AlphaZero RL over **Lean** formal proof assistant | Scored **28/42** (silver medal; solved IMO P6, solved by only 5/609 humans) with zero hallucinated proofs ([Blog](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/); [Paper summary](https://www.julian.ac/blog/2025/11/13/alphaproof-paper/)). | Highly valuable for **formally verifying** cryptographic implementations (`libsecp256k1`, PQC), not yet capable of inventing sub-exponential number-theoretic breakthroughs. |
| **AlphaEvolve** | Google DeepMind (May 2025 / May 2026) | Gemini-powered evolutionary coding agent | Found **48-multiplication** $4\times 4$ complex matrix algorithm (beating Strassen 1969 after 56 years); recovered **0.7%** of Google Borg compute; **23%** Gemini matmul speedup; **32.5%** FlashAttention speedup ([Blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/); [Impact 2026](https://deepmind.google/blog/alphaevolve-impact/)). | Can optimize **constant factors** in cryptographic circuits, lattice sieving, or quantum gate compilation—cannot convert exponential complexity to polynomial without a new mathematical structure. |

---

## 4. AI-Assisted Vulnerability Discovery, Code Auditing & ML Side-Channels

This is the **highest-impact near-term AI risk** to the Bitcoin ecosystem (`[PROVEN]`):

1. **Google DeepMind / Project Zero "Big Sleep" (Nov 2024 – Jul 2025):** Discovered **CVE-2025-6965** (SQLite memory corruption, CVSS 7.2, versions `< 3.50.2`) in July 2025 before in-the-wild exploitation—the first documented case of an AI agent pre-empting an active 0-day ([Incident Log](https://futureskills.academy/lab/incidents/google-big-sleep-sqlite-zeroday-foiled/)).
2. **DARPA AIxCC Final Results (Aug 8, 2025):** Autonomous cyber-reasoning systems discovered **86%** of synthetic vulnerabilities (54/63), patched **68%** (43/63), and found **18 real non-synthetic OSS vulnerabilities** (6 in C, 12 in Java; 11 patched) in an average of 45 minutes (~$152/task) ([MLQ.ai summary](https://mlq.ai/academy/ai-and-cybersecurity/ai-for-vulnerability-discovery-and-defense/)).
3. **OpenAI Aardvark → Codex Security (Oct 30, 2025; Mar 6, 2026):** GPT-5-powered autonomous security researcher achieving **92%** recall on golden vulnerability benchmarks and real OSS CVEs ([OpenAI Blog](https://openai.com/index/introducing-aardvark/)).
4. **Anthropic Claude Opus 4.6 / Mythos Preview (Feb–Nov 2026):** Autonomously uncovered a **16-year-old FFmpeg H.264 vulnerability**, **112 Firefox bugs** (ASan-confirmed), and flaws in **OpenSSL** and **wolfSSL**. Public tracking reported **5,087 disclosed vulnerabilities across 680 OSS projects** by Nov 2, 2026—with only **629 patched**, proving that **human maintainer triage is now the bottleneck** ([Mythos Preview, Apr 7, 2026](https://www.anthropic.com/research/mythos-preview)).
5. **ML-Assisted Side-Channel Attacks (`[DEMONSTRATED]`):** Deep learning eliminates manual trace alignment and feature engineering on noisy power/electromagnetic side channels. **EM-X-DL** (Danial et al., [arXiv:2011.06139](https://arxiv.org/abs/2011.06139)) demonstrated cross-device deep-learning EM key recovery using **< 20 averaged EM traces**. Applied to non-hardened hardware wallets, ML-SCA lowers the physical-access bar for private-key extraction.

---

## 5. Strategic Implications for Bitcoin

- **Offensive Asymmetry on Ecosystem Code:** Bitcoin Core and `libsecp256k1` are among the most audited C/C++ codebases on Earth, but the wider wallet ecosystem (hardware firmware, browser extensions, mobile wallets, Lightning implementations, PSBT libraries) contains vastly larger unverified attack surfaces.
- **Defensive Opportunity:** The exact same agentic auditors (Big Sleep, Codex Security, Claude Mythos) and formal-verification tools (AlphaProof / Lean 4) can continuously fuzz and formally verify Bitcoin signing libraries, BIP-360/PQC opcode implementations, and wallet PRNGs before deployment.
