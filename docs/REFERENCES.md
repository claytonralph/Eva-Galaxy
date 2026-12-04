# Selected standards and scientific literature

[Repository home](../README.md) · [Full bibliography in the white paper](../publications/EVA-GALAXY-White-Paper-v1.0.pdf)

This page is a reading guide to references already cited in the white paper. It does not assert that every reference proves the FK-1 construction. The paper records reading-depth and source-version limitations.

## Cryptographic standards

- NIST, [FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard](https://doi.org/10.6028/NIST.FIPS.203).
- NIST, [FIPS 204: Module-Lattice-Based Digital Signature Standard](https://doi.org/10.6028/NIST.FIPS.204).
- NIST, [SP 800-185: SHA-3 Derived Functions](https://doi.org/10.6028/NIST.SP.800-185).
- NIST, [SP 800-38D: Galois/Counter Mode and GMAC](https://doi.org/10.6028/NIST.SP.800-38D).
- IETF, [RFC 7748: Elliptic Curves for Security](https://www.rfc-editor.org/rfc/rfc7748) and [RFC 8032: EdDSA](https://www.rfc-editor.org/rfc/rfc8032).
- IETF, [RFC 5869: HKDF](https://www.rfc-editor.org/rfc/rfc5869).
- IETF, [RFC 8446: TLS 1.3 (historical specification)](https://www.rfc-editor.org/rfc/rfc8446), and [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846), as identified in the publication.
- IETF, [RFC 10024: Post-Quantum Traditional Hybrid Key Agreement Mechanisms for TLS 1.3](https://www.rfc-editor.org/rfc/rfc10024).

## Mathematical research

- Backendal, Bellare, Günther and Scarlata (2023), [When Messages Are Keys: Is HMAC a Dual-PRF?](https://doi.org/10.1007/978-3-031-38548-3_22).
- Zhou, Chen, Jiang, Chen and Zhao (2026), [Tightly Secure and Modular Post-Quantum TLS Handshakes](https://eprint.iacr.org/2026/2864). The white paper identifies the version used by the research.
- Ambainis, Hamburg and Unruh (2019), [Quantum Security Proofs Using Semi-classical Oracles](https://eprint.iacr.org/2018/904).
- Kreuzer (Heidler) and Unruh (2025), [The Oneway to Hiding Theorem](https://www.isa-afp.org/entries/Oneway2Hiding.html). The formalisation is not a machine-checked proof of FK-1.
- Kosuge and Xagawa (2025), [The Security of ML-DSA against Fault-Injection Attacks](https://eprint.iacr.org/2025/904).
- Cohn-Gordon, Cremers and Garratt (2016), [On Post-compromise Security](https://doi.org/10.1109/CSF.2016.19).

## Related architectures

- IETF, [Extended Key Update for TLS 1.3, draft revision 14](https://datatracker.ietf.org/doc/html/draft-ietf-tls-extended-key-update-14), the revision cited by the research.
- IETF, [RFC 9261: Exported Authenticators in TLS](https://www.rfc-editor.org/rfc/rfc9261).
- IETF, [RFC 9420: Messaging Layer Security](https://www.rfc-editor.org/rfc/rfc9420).
- Signal, [ML-KEM Braid](https://signal.org/docs/specifications/mlkembraid/) and [Double Ratchet](https://signal.org/docs/specifications/doubleratchet/), including Sparse Post-Quantum Ratchet.

The complete white paper bibliography remains the publication's reference of record. Standards and upstream work retain their own authorship and licensing.
