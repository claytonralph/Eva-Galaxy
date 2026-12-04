# EVA-GALAXY

### Flying Key (FK-1)

**An experimental post-quantum cryptographic architecture for continuous hybrid key renewal and authenticated application agreement.**

Dr. Ralph Clayton · VTM Labs

[![Zenodo publication](https://img.shields.io/badge/Zenodo-White%20Paper-1682D4)](https://zenodo.org/records/24844622)

[Technical white paper (PDF)](publications/EVA-GALAXY-White-Paper-v1.0.pdf) · [Zenodo publication](https://zenodo.org/records/24844622) · [Architecture](docs/ARCHITECTURE.md) · [Research](docs/RESEARCH.md) · [Development status](docs/STATUS.md) · [Releases](https://github.com/claytonralph/Eva-Galaxy/releases)

## What is EVA-GALAXY?

EVA-GALAXY investigates a secure communications channel whose cryptographic state evolves throughout the lifetime of a connection. Its original proposed architecture, Flying Key (FK-1), combines continuous directional record-key evolution, recurring bilateral hybrid key establishment and identity-authenticated agreement before application data is accepted.

FK-1 operates within hybrid TLS 1.3. It uses established cryptographic primitives, including ML-KEM-768, ML-DSA-65 and AES-256-GCM. The contribution is their protocol-level composition and the authenticated application-acceptance contract, not a replacement block cipher or a new lattice primitive.

## The three pillars of Flying Key

| Mechanism | Responsibility |
| --- | --- |
| **TRAJECTORY** | Continuous directional record-key evolution and authenticated encryption. |
| **TURN** | Replenishment of shared secret material through recurring bilateral ML-KEM-768 and X25519 contributions. |
| **LOCK-S** | Key confirmation and identity-signed transcript agreement before application acceptance. |

The architecture also includes APEX, an experimental ML-DSA-65 TLS opening profile; a protected signer boundary; and optional ECHO-R signed checkpoint evidence. ECHO-R is not a fourth cryptographic pillar.

Read the [architecture overview](docs/ARCHITECTURE.md) for the relationship between these mechanisms and the [research overview](docs/RESEARCH.md) for the mathematical rationale.

## Cryptographic foundations

| Foundation | Role |
| --- | --- |
| ML-KEM-768 | Post-quantum key encapsulation |
| ML-DSA-65 | Post-quantum identity signatures |
| X25519 and Ed25519 | Classical key agreement and signatures |
| HMAC-SHA-256 | Nested key extraction, expansion and confirmation |
| cSHAKE256 | Directional chain evolution |
| AES-256-GCM | Authenticated record encryption |
| Hybrid TLS 1.3 | Outer transport and initial session establishment |

## Technical white paper

**EVA-GALAXY: Flying Key (FK-1)**  
*A post-quantum cryptographic architecture for continuous hybrid key renewal and authenticated application agreement*  
Dr. Ralph Clayton, VTM Labs · Version 1.0 · 4 December 2026

[Read the white paper on Zenodo](https://zenodo.org/records/24844622) or [download the repository PDF](publications/EVA-GALAXY-White-Paper-v1.0.pdf). The paper presents the mathematical construction, conditional classical and quantum arguments, experimental evidence, implementation checkpoint and research limitations. [Publication details and integrity fingerprint](publications/README.md) are available separately.

## Desktop application

A native-tested experimental prototype has been developed for Windows and Linux. The ASCENDANT 2.0.0-alpha2 checkpoint demonstrates authenticated messaging, bounded file transfer, explicit peer pins, protected identity creation, offline identity migration and optional receipt review. The recorded standalone Windows and Linux builds passed their respective native acceptance workflows.

**Public software distribution has not yet begun.** This repository currently publishes documentation and the white paper. Source code, installers, final release checksums and build instructions will be added with a separately prepared experimental software release. No download link on this page represents an already published installer.

See [development status](docs/STATUS.md) and [release information](docs/RELEASES.md).

## Scientific scope

The project distinguishes published component results, conditional mathematical arguments, unchecked written proofs and bounded experimental evidence. FK-1 has not undergone a checked whole-protocol proof or independent production security certification. The quantum arguments are conditional on specified quantum random oracle models and primitive, freshness, identity and erasure assumptions.

EVA-GALAXY is intended for research and experimental evaluation, not sensitive production communications. No claim of unconditional quantum security, universal superiority to TLS or established worldwide scientific priority is made.

## Participate

The project welcomes constructive scientific discussion, mathematical review and documentation feedback. See [contributing](CONTRIBUTING.md) and the [security policy](SECURITY.md). The [bibliography](docs/REFERENCES.md) identifies relevant standards and prior art.

## Citation and licensing

Please cite the white paper using [CITATION.cff](CITATION.cff) or the citation in the [publication record](publications/README.md). The author has deposited the white paper on [Zenodo](https://zenodo.org/records/24844622) (record 24844622). Consult that record for its registered citation and DOI.

The repository's original public documentation (other than the white paper) is licensed under the [Apache License 2.0](LICENSE). Future source distributions will identify their applicable licences and third-party notices. The white paper is separately copyrighted: **© 2026 Dr. Ralph Clayton. All rights reserved.** See [NOTICE](NOTICE) and [publication rights](publications/RIGHTS.md).

---

**EVA-GALAXY · Flying Key (FK-1) · VTM Labs**
