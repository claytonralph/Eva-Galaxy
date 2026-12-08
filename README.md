# EVA-GALAXY | Flying Key (FK-1)

**An experimental post-quantum cryptographic architecture for continuously renewed hybrid secure channels and authenticated application agreement.**

Dr. Ralph Clayton · VTM Labs

## Original Architecture, Invention and Authorship

Flying Key (FK-1) is an original experimental post-quantum cryptographic architecture invented, designed and developed by **Dr. Ralph Clayton, VTM Labs**.

FK-1 introduces a proposed protocol-level composition of continuous directional key evolution, recurring hybrid key renewal and authenticated application agreement through its three architectural pillars:

- **TRAJECTORY:** Continuous directional cryptographic key evolution.
- **TURN:** Recurring hybrid key renewal through post-quantum and classical cryptographic contributions.
- **LOCK-S:** Authenticated transcript agreement and application acceptance.

The original FK-1 architecture is documented in the technical white paper published on 4 December 2026.

**EVA-GALAXY is the first known publicly documented software implementation of the Flying Key (FK-1) architecture**, publicly released on 5 December 2026. Its implementation is supported by publicly available source code, scientific publications, a native Go library and a Python SDK.

FK-1 builds upon established cryptographic primitives while introducing its own architectural composition and application-acceptance mechanism.

The originality of the specific FK-1 design is attributed to its creator, Dr. Ralph Clayton. Its scientific novelty relative to all prior research, mathematical security properties and production suitability remain subject to independent review.

### Scientific Publications and Software

- [Technical White Paper](https://zenodo.org/records/24844622)
- [Consolidated Scientific Research](https://zenodo.org/records/24853925)
- [EVA-GALAXY Official Implementation](https://github.com/claytonralph/Eva-Galaxy)
- [FK-1 Developer SDK](https://github.com/claytonralph/Eva-Galaxy-FK01)
- [Python SDK on PyPI](https://pypi.org/project/eva-fk1/)
- [Go Cryptographic Library](https://pkg.go.dev/github.com/claytonralph/Eva-Galaxy-FK01/fk1)

**Original architecture and invention: Dr. Ralph Clayton, VTM Labs.**

[![PyPI version](https://img.shields.io/pypi/v/eva-fk1)](https://pypi.org/project/eva-fk1/) [![Go Reference: FK-1](https://pkg.go.dev/badge/github.com/claytonralph/Eva-Galaxy-FK01/fk1.svg)](https://pkg.go.dev/github.com/claytonralph/Eva-Galaxy-FK01/fk1) [![Go Reference: transport](https://pkg.go.dev/badge/github.com/claytonralph/Eva-Galaxy-FK01/evagalaxy.svg)](https://pkg.go.dev/github.com/claytonralph/Eva-Galaxy-FK01/evagalaxy)

[Download v1.0.0](Releases/v1.0.0/) · [User guide](USER-GUIDE.md) · [Source code](src/v1.0.0/) · [Developer SDK](https://github.com/claytonralph/Eva-Galaxy-FK01) · [Python on PyPI](https://pypi.org/project/eva-fk1/) · [Build guide](BUILD.md) · [Security](SECURITY.md) · [Research](docs/RESEARCH.md)

![EVA-GALAXY v1.0.0 desktop, captured from the published Linux executable](screenshots/linux-v1.0.0.png)

*Actual experimental Linux application, captured in a clean graphical session. No private identities or communications are displayed.*

## Download the desktop application

The v1.0.0 experimental desktop distribution was published on 5 December 2026. All four ZIP archives are available in this repository's [Releases/v1.0.0 directory](Releases/v1.0.0/).

| Distribution | Download | Platform |
| --- | --- | --- |
| Windows installer | [Setup ZIP](https://github.com/claytonralph/Eva-Galaxy/raw/refs/heads/main/Releases/v1.0.0/EVA-GALAXY-v1.0.0-RC-Setup-Windows-x64.zip) | Windows x64, unsigned |
| Windows portable | [Portable ZIP](https://github.com/claytonralph/Eva-Galaxy/raw/refs/heads/main/Releases/v1.0.0/EVA-GALAXY-v1.0.0-RC-Windows-x64.zip) | Windows x64 |
| Linux portable | [Portable ZIP](https://github.com/claytonralph/Eva-Galaxy/raw/refs/heads/main/Releases/v1.0.0/EVA-GALAXY-v1.0.0-RC-Linux-x64.zip) | Linux x86-64, compatible graphical environment |
| Source review | [Source ZIP](https://github.com/claytonralph/Eva-Galaxy/raw/refs/heads/main/Releases/v1.0.0/EVA-GALAXY-v1.0.0-SOURCE-REVIEW.zip) | Pinned build inputs and notices |

[SHA-256 checksums](Releases/v1.0.0/SHA256SUMS.txt) · [Release notes](Releases/v1.0.0/RELEASE-NOTES.md) · [Installation and setup](USER-GUIDE.md)

**Experimental, unsigned software for controlled evaluation with synthetic, non-sensitive data.** Independent cryptographic auditing, physical interoperability, live internet qualification and third-party redistribution review remain open. A hash identifies the expected bytes; it is not publisher authentication. Do not bypass identity or OS security checks. The archives retain their accepted RC filenames.

## What the application does

- Protected local identity creation, separate passphrase files and independently verified peer public identities.
- Authenticated private messaging and files from 1 byte to 8 MiB.
- Standard LOCK-S and LOCK-S-APEX security profiles.
- Explicitly authorised LAN or separately managed VPN connections, with manual address entry and no built-in public relay or automatic discovery.
- Optional ECHO-R receipt tooling, offline receipt review and non-destructive identity migration.

Windows portable, compatible Linux portable and the Windows v1.0.0 installer passed laboratory runtime acceptance. Both security profiles passed exact 8 MiB transfers and interrupted-transfer disposal. See [development status](docs/STATUS.md) and [acceptance summary](src/v1.0.0/ACCEPTANCE.md) for the scope of the evidence.

## The three pillars of Flying Key

EVA-GALAXY investigates a secure communications channel whose cryptographic state evolves throughout a connection. FK-1 operates within hybrid TLS 1.3. Its contribution is a proposed protocol-level composition and authenticated application-acceptance contract, not a new block cipher or lattice primitive.

| Mechanism | Responsibility |
| --- | --- |
| **TRAJECTORY** | Continuous directional record-key evolution and authenticated encryption. |
| **TURN** | Replenishment through recurring bilateral ML-KEM-768 and X25519 contributions. |
| **LOCK-S** | Key confirmation and identity-signed transcript agreement before application acceptance. |

APEX is an experimental ML-DSA-65 TLS opening profile. A separate identity-operation process supports protected signing. Optional ECHO-R is not a fourth cryptographic pillar. See the [architecture overview](docs/ARCHITECTURE.md).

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

## FK-1 Developer SDK

For developers integrating Flying Key (FK-1) into their own software, the separate experimental SDK provides a native Go library, a Python adapter and a combined Master SDK distribution.

| Package or platform | Availability |
| --- | --- |
| Go library | [v0.1.2 source module](https://github.com/claytonralph/Eva-Galaxy-FK01/releases/tag/v0.1.2) |
| Python SDK | [PyPI v0.1.2](https://pypi.org/project/eva-fk1/0.1.2/); requires verified native executables |
| Master SDK | Go and Python sources and native executables |
| Windows AMD64 | Native acceptance passed |
| Linux AMD64 | Native acceptance passed |

[Developer repository](https://github.com/claytonralph/Eva-Galaxy-FK01) · [SDK v0.1.1 downloads](https://github.com/claytonralph/Eva-Galaxy-FK01/releases/tag/v0.1.1) · [Developer API documentation](https://github.com/claytonralph/Eva-Galaxy-FK01/blob/main/docs/DEVELOPER-API.md)

### Go library

[FK-1 core Go reference v0.1.2](https://pkg.go.dev/github.com/claytonralph/Eva-Galaxy-FK01@v0.1.2/fk1) · [EVA-GALAXY transport Go reference v0.1.2](https://pkg.go.dev/github.com/claytonralph/Eva-Galaxy-FK01@v0.1.2/evagalaxy)

The [Go v0.1.2 maintenance release](https://github.com/claytonralph/Eva-Galaxy-FK01/releases/tag/v0.1.2) is published and corrects historical API comments without changing executable Go logic. Both packages were previously indexed at v0.1.1; indexing of v0.1.2 and installation through the public module proxy remain independently unverified. Consult the current SDK security and application-contract documentation before selecting a profile.

```sh
go get github.com/claytonralph/Eva-Galaxy-FK01@v0.1.2
```

### Install the Python adapter

Requires Python 3.12 or newer:

```sh
python -m pip install eva-fk1==0.1.2
python -c "import eva_fk1; print(eva_fk1.__version__)"
```

The Python adapter is published separately on [PyPI](https://pypi.org/project/eva-fk1/). It does not contain the native cryptographic engine. Download the verified Windows or Linux AMD64 executables from the [Master SDK v0.1.1 release](https://github.com/claytonralph/Eva-Galaxy-FK01/releases/tag/v0.1.1) and follow the developer documentation. Do not bypass executable verification. Go library v0.1.2, Python adapter v0.1.2, Master SDK v0.1.1 and desktop application v1.0.0 are separately versioned distributions.

The SDK is distributed under Apache 2.0, subject to applicable notices. The SDK v0.1.1 release is unsigned and provides SHA-256 integrity checksums. Independent security auditing and macOS native runtime qualification remain outstanding. The SDK version is separate from the desktop application version.

## Scientific publications

**EVA-GALAXY: Flying Key (FK-1)**  
*A post-quantum cryptographic architecture for continuous hybrid key renewal and authenticated application agreement*  
Dr. Ralph Clayton, VTM Labs · Technical White Paper v1.0 · 4 December 2026

[Technical white paper PDF](publications/EVA-GALAXY-White-Paper-v1.0.pdf) · [Zenodo white paper record](https://zenodo.org/records/24844622) · [Consolidated scientific research record](https://zenodo.org/records/24853925) · [Publication details](publications/README.md)

The white paper presents the mathematical construction, conditional classical and quantum arguments, experimental evidence and research limitations. FK-1 has no checked whole-protocol proof or independent production security certification. The quantum arguments depend on their specified oracle models and primitive, freshness, identity and erasure assumptions. No unconditional quantum-security, universal superiority to TLS, or established worldwide scientific-priority claim is made.

## Source, development and review

The desktop distribution version is distinct from the native FK-1 v0.3.0 engine (maintenance B) and application protocol 2. The [browsable source views](src/v1.0.0/) retain the original code bytes; the [source archive](Releases/v1.0.0/EVA-GALAXY-v1.0.0-SOURCE-REVIEW.zip) is the authoritative pinned build-input packet. The browsable copies alone are not complete build trees.

[Build guide](BUILD.md) · [FAQ](FAQ.md) · [Contributing](CONTRIBUTING.md) · [Security reporting](SECURITY.md) · [Bibliography](docs/REFERENCES.md) · [Changelog](CHANGELOG.md)

## Support VTM Labs

If you believe in open-source software and equal access to technology for everyone, consider donating to VTM Labs.

Your donation will go directly towards cutting-edge research and the acquisition of laboratory hardware, helping us develop, test and improve open-source technology for the benefit of everyone.

### Cryptocurrency donations

| Cryptocurrency | Donation address |
| --- | --- |
| Zcash (ZEC) | `t1g4FKjmc4jxvVKZVRYesgHjzryFJx7SwPE` |
| Bitcoin (BTC) | `bc1qtwyqjs53ea3hfhnwer49zag5w6wnqezf3rljxp` |
| Litecoin (LTC) | `ltc1qhsjqh3lt6uvg6h7upx959rkml070yk7ul99f9m` |

Please use the corresponding native cryptocurrency network and verify the address before sending. Donations are entirely voluntary.

[Visit VTM Labs](https://vtmlabs.top/)

## Citation and licensing

Please cite the technical white paper using [CITATION.cff](CITATION.cff). Original repository documentation is under [Apache 2.0](LICENSE), subject to the separate publication rights and third-party notices. The author identifies the Zenodo white paper deposit as Apache 2.0 and the consolidated research deposit as CC BY 4.0. See [publication rights](publications/RIGHTS.md) for the distinction between those records and the locally archived PDF. Software and bundled third-party components have their own applicable notices; redistribution review remains outstanding.

**EVA-GALAXY · Flying Key (FK-1) · VTM Labs**
