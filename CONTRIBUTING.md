# Contributing to `bitcoin-endgame-ai-cryptography`

Thank you for your interest in contributing to this independent cryptographic research laboratory.

## Scientific & Epistemic Standards

1. **Primary-Source Verification:** Every cryptographic constant, protocol specification, CVE, or resource estimate must cite a verifiable primary source (official BIP, source file, NIST FIPS/IR, or peer-reviewed paper).
2. **Epistemic Tagging:** Tag substantive claims explicitly as `[PROVEN]`, `[DEMONSTRATED]`, `[THEORETICAL]`, or `[SPECULATIVE]`.
3. **Zero Fabricated Metrics:** Never invent benchmark numbers, repository statistics, or unverified attack claims.
4. **Defensive & Educational Scope Only:** Pull requests containing live wallet scanners, real-address brute-forcing tools, or unauthorized private-key recovery utilities will be rejected immediately. All Python experiments must operate strictly on synthetic test data.

## Development Workflow

```bash
# Run full independent verification & test suite (Python 3.10+, zero required deps)
python3 scripts/verify_all.py
python3 -m unittest discover -s tests -v
```

Please ensure all unit tests, integration tests, and reproducibility checks pass before opening a pull request.
