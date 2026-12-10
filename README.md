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

[Download GUARDIAN v1.0.1 Experimental](https://github.com/claytonralph/Eva-Galaxy/releases/tag/v1.0.1) · [Historical v1.0.0](Releases/v1.0.0/) · [User guide](USER-GUIDE.md) · [Source code](src/v1.0.0/) · [Developer SDK](https://github.com/claytonralph/Eva-Galaxy-FK01) · [Python on PyPI](https://pypi.org/project/eva-fk1/) · [Build guide](BUILD.md) · [Security](SECURITY.md) · [Research](docs/RESEARCH.md)

![EVA-GALAXY v1.0.0 desktop, captured from the published Linux executable](screenshots/linux-v1.0.0.png)

*Actual experimental Linux application, captured in a clean graphical session. No private identities or communications are displayed.*

## Download EVA-GALAXY GUARDIAN v1.0.1 Experimental

**10 December 2026 platform expansion:** GUARDIAN is now publicly available for Windows, Linux, macOS and Android. The new macOS and Android packages join the existing Windows/Linux RC6 release; no change to the accepted FK-1 cryptographic engine is claimed.

[Open the GitHub release](https://github.com/claytonralph/Eva-Galaxy/releases/tag/v1.0.1) · [Current SHA-256 asset manifest](Releases/v1.0.1/SHA256SUMS.txt) · [Current release notes](Releases/v1.0.1/RELEASE-NOTES.md)

| Platform | Download | Qualification |
| --- | --- | --- |
| Windows x64 | [Installer EXE](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-v1.0.1-GUARDIAN-RC6-Setup.exe) · [Portable ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-v1.0.1-GUARDIAN-Windows-x64-RC6.zip) | Desktop laboratory acceptance |
| Linux x86-64 | [Portable ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-v1.0.1-GUARDIAN-Linux-x64-RC6-B57-HOLD.zip) | Desktop laboratory acceptance; original filename and distribution conditions retained |
| macOS Apple Silicon | [DMG + notices ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-macOS-Apple-Silicon-Experimental.zip) | Native hosted GUI acceptance; not notarised |
| macOS Intel | [DMG + notices ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-macOS-Intel-Experimental.zip) | Native hosted GUI acceptance; not notarised |
| Android ARM64 | [APK + notices ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-Android-ARM64-Experimental.zip) | Compiled; physical-device acceptance pending |
| Android x86-64 | [APK + notices ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-Android-x86_64-Experimental.zip) | Android API 35 emulator consumer acceptance |
| Cross-platform source | [Source candidate ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-1.0-PUBLIC-SOURCE-CANDIDATE.zip) | Retained platform build inputs and instructions; not a complete offline toolchain |
| Original RC6 source | [RC6 source ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-1.0.1-current-source-RC6.zip) | Pinned original baseline |
| Go SDK | [Go SDK ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-1.0.1-Go-SDK-RC6.zip) | Separate developer distribution |
| Documentation | [Documentation and dependencies ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-Documentation-Dependencies.zip) | Original RC6 documentation |

The Android consumer application supports protected identity provisioning, independently verified peer identities, direct private-network messaging and encrypted attachments using LOCK-S and LOCK-S-APEX. Android x86-64 emulator to Linux desktop qualification recorded four successful sessions (both profiles and roles), exact 131,073-byte attachments in both directions, two profile mismatch refusals, and real Android document-picker cancellation. The ARM64 APK uses the retained native engine but has not completed physical-device acceptance. Android consumer maximum-size transfers across physical devices are not established. Both Mac architectures passed hosted native GUI acceptance, including 8 MiB transfers. Fresh Linux GUI/native regressions also passed 8 MiB transfers and incomplete-transfer rejection for both profiles. All four new distribution ZIPs include the applicable identified third-party notices alongside the unchanged accepted binaries. This is technical notice reconciliation, not formal legal clearance or an exhaustive rights audit.

Extract each platform ZIP and retain its licence and notice directory. macOS users should select their processor architecture; Android users should select ARM64 for compatible physical devices or x86-64 for a compatible emulator. The Android APKs are debug-signed, Mac applications are not notarised, and Windows builds are unsigned. Do not disable OS security controls to run them. Verify downloaded assets against the current checksum manifest; hashes identify bytes, not publisher authenticity.

**Experimental software for controlled evaluation with synthetic, non-sensitive data.** Independent security auditing, full physical interoperability, live WAN qualification and production signing remain outstanding. No warranty or production security guarantee is provided. Original software licences and third-party terms remain applicable.

The earlier [v1.0.0 release archive](Releases/v1.0.0/) and its [checksums](Releases/v1.0.0/SHA256SUMS.txt) remain available for historical reference. The [desktop v1.0.0 user guide](USER-GUIDE.md) describes the earlier desktop workflow.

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

The Python adapter is published separately on [PyPI](https://pypi.org/project/eva-fk1/). It does not contain the native cryptographic engine. Download the verified Windows or Linux AMD64 executables from the [Master SDK v0.1.1 release](https://github.com/claytonralph/Eva-Galaxy-FK01/releases/tag/v0.1.1) and follow the developer documentation. Do not bypass executable verification. Go library v0.1.2, Python adapter v0.1.2, Master SDK v0.1.1 and GUARDIAN v1.0.1 are separately versioned distributions.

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

Please cite the technical white paper using [CITATION.cff](CITATION.cff). Original repository documentation is under [Apache 2.0](LICENSE), subject to the separate publication rights and third-party notices. The author identifies the Zenodo white paper deposit as Apache 2.0 and the consolidated research deposit as CC BY 4.0. See [publication rights](publications/RIGHTS.md) for the distinction between those records and the locally archived PDF. Software and bundled third-party components have their own applicable notices. Identified third-party notice gaps for the four new macOS and Android packages have been addressed; this is not an exhaustive rights audit or a blanket licence grant.

**EVA-GALAXY · Flying Key (FK-1) · VTM Labs**
