# EVA-GALAXY | Flying Key (FK-1)

<p align="center">
  <img src="docs/media/eva-galaxy-banner.svg" alt="EVA-GALAXY Flying Key FK-1. Continuous hybrid key renewal and authenticated application agreement." width="100%">
</p>

<p align="center">
  <a href="https://github.com/claytonralph/Eva-Galaxy/releases/tag/v1.0.1"><img src="https://img.shields.io/badge/GUARDIAN-v1.0.1%20Experimental-167d92?style=flat-square" alt="GUARDIAN v1.0.1 Experimental"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Documentation-Apache%202.0-314e70?style=flat-square" alt="Documentation Apache 2.0"></a>
  <a href="https://pypi.org/project/eva-fk1/"><img src="https://img.shields.io/pypi/v/eva-fk1?style=flat-square" alt="Python SDK on PyPI"></a>
  <a href="https://pkg.go.dev/github.com/claytonralph/Eva-Galaxy-FK01/fk1"><img src="https://pkg.go.dev/badge/github.com/claytonralph/Eva-Galaxy-FK01/fk1.svg" alt="Go reference: FK-1"></a>
  <a href="publications/EVA-GALAXY-White-Paper-v1.0.pdf"><img src="https://img.shields.io/badge/White%20paper-PDF-167d92?style=flat-square" alt="White paper PDF"></a>
</p>

<p align="center">
  <a href="#downloads">Downloads</a> · <a href="#guardian">GUARDIAN</a> · <a href="#flying-key-architecture">Technology</a> · <a href="#developer-sdk">SDK</a> · <a href="#scientific-publications">Research</a> · <a href="#eva-galaxy-ecosystem">Ecosystem</a> · <a href="#support-vtm-labs">Support</a>
</p>

**EVA-GALAXY is an experimental post-quantum cryptographic research architecture for continuously renewed hybrid secure channels and authenticated application agreement.** Its GUARDIAN application brings the Flying Key (FK-1) design to private peer-to-peer communications, with a native Go library and Python developer adapter.

Original architecture, invention and development: **Dr. Ralph Clayton | [VTM Labs](https://vtmlabs.top/)**.

## Downloads

**GUARDIAN v1.0.1 Experimental** · Platform expansion: 10 December 2026

<p align="center">
  <a href="https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-v1.0.1-GUARDIAN-RC6-Setup.exe"><img src="https://img.shields.io/badge/Download-Windows%20x64-167d92?style=for-the-badge" alt="Download Windows x64"></a>
  <a href="https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-v1.0.1-GUARDIAN-Linux-x64-RC6-B57-HOLD.zip"><img src="https://img.shields.io/badge/Download-Linux%20x64-314e70?style=for-the-badge" alt="Download Linux x64"></a>
  <a href="https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-macOS-Apple-Silicon-Experimental.zip"><img src="https://img.shields.io/badge/Download-macOS%20ARM64-167d92?style=for-the-badge" alt="Download macOS ARM64"></a>
  <a href="https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-Android-ARM64-Experimental.zip"><img src="https://img.shields.io/badge/Download-Android%20ARM64-314e70?style=for-the-badge" alt="Download Android ARM64"></a>
</p>

| Platform | Package | Recorded acceptance |
| --- | --- | --- |
| Windows x64 | [Installer](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-v1.0.1-GUARDIAN-RC6-Setup.exe) · [Portable ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-v1.0.1-GUARDIAN-Windows-x64-RC6.zip) | Desktop laboratory |
| Linux x86-64 | [Portable ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-v1.0.1-GUARDIAN-Linux-x64-RC6-B57-HOLD.zip) | Desktop laboratory |
| macOS Apple Silicon | [DMG + notices ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-macOS-Apple-Silicon-Experimental.zip) | Hosted native GUI |
| macOS Intel | [DMG + notices ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-macOS-Intel-Experimental.zip) | Hosted native GUI |
| Android ARM64 | [APK + notices ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-Android-ARM64-Experimental.zip) | Compiled; physical acceptance pending |
| Android x86-64 | [APK + notices ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-Android-x86_64-Experimental.zip) | API 35 emulator consumer acceptance |

[All release assets](https://github.com/claytonralph/Eva-Galaxy/releases/tag/v1.0.1) · [SHA-256 checksums](Releases/v1.0.1/SHA256SUMS.txt) · [Release notes](Releases/v1.0.1/RELEASE-NOTES.md)

Extract the complete platform package and keep its licence and notice files. Verify the checksums. Windows builds are unsigned, Android APKs are debug-signed and macOS applications are not notarised; do not disable operating-system security protections.

## GUARDIAN

<p align="center">
  <a href="screenshots/linux-v1.0.0.png"><img src="screenshots/linux-v1.0.0.png" alt="Actual EVA-GALAXY v1.0.0 Linux desktop application" width="100%"></a>
</p>

<p align="center"><em>Actual v1.0.0 Linux desktop capture. GUARDIAN v1.0.1 expands the distribution to macOS and Android.</em></p>

| Capability | Description |
| --- | --- |
| Protected identities | Local identity provisioning, separate passphrase files and independently verified peer public pins |
| Private communications | Authenticated messaging and encrypted attachments over authorised LAN or managed VPN |
| Security profiles | LOCK-S and LOCK-S-APEX |
| Desktop file transfers | 1 byte to 8 MiB; exact transfer and incomplete-transfer rejection tested |
| ECHO-R | Optional consent-gated checkpoint evidence and offline review |
| Identity migration | Non-destructive local identity migration |

GUARDIAN uses direct peer connections with manual addressing; it has no built-in public relay or automatic discovery. Both peers select the same profile and independently verify identities.

[Desktop user guide (v1.0.0)](USER-GUIDE.md) · [Current platform notes](Releases/v1.0.1/RELEASE-NOTES.md)

## Flying Key architecture

<p align="center">
  <img src="docs/media/eva-galaxy-architecture.svg" alt="Conceptual FK-1 channel lifecycle: hybrid TLS opening, initial authenticated TURN, TRAJECTORY, TURN, LOCK-S, application acceptance or rejection." width="100%">
</p>

FK-1 separates existing secret-state evolution, fresh shared key establishment and authenticated agreement. It operates within hybrid TLS 1.3 and introduces a proposed protocol-level composition, rather than a new block cipher or lattice primitive.

| Pillar | Responsibility |
| --- | --- |
| **TRAJECTORY** | Continuous directional record-key evolution and authenticated encryption |
| **TURN** | Recurring bilateral ML-KEM-768 contributions and classical X25519 contribution |
| **LOCK-S** | Key confirmation and identity-signed transcript agreement before application acceptance |

APEX selects experimental ML-DSA-65 TLS opening authentication; both refined inner profiles use composite Ed25519 and ML-DSA-65 signatures. A separate identity-operation process supports protected signing. ECHO-R provides optional evidence, not an additional cryptographic pillar.

### Cryptographic foundations

| Primitive | Function |
| --- | --- |
| ML-KEM-768 | Post-quantum key encapsulation |
| ML-DSA-65 | Post-quantum identity signatures |
| X25519 · Ed25519 | Classical agreement and signatures |
| HMAC-SHA-256 | Nested extraction, expansion and confirmation |
| cSHAKE256 | Directional chain evolution |
| AES-256-GCM | Authenticated record encryption |
| Hybrid TLS 1.3 | Outer transport and initial session establishment |

[Architecture overview](docs/ARCHITECTURE.md) · [Mathematical research](docs/RESEARCH.md) · [References](docs/REFERENCES.md)

## Developer SDK

The separate FK-1 developer distribution provides a Go library, Python adapter and Master SDK. Version numbers are independent of GUARDIAN.

| Distribution | Version | Resource |
| --- | --- | --- |
| Go library | v0.1.2 | [Source release](https://github.com/claytonralph/Eva-Galaxy-FK01/releases/tag/v0.1.2) |
| Python adapter | v0.1.2 | [PyPI](https://pypi.org/project/eva-fk1/0.1.2/) |
| Master SDK | v0.1.1 | [Go and Python sources, verified native executables](https://github.com/claytonralph/Eva-Galaxy-FK01/releases/tag/v0.1.1) |

### Go

[FK-1 core reference](https://pkg.go.dev/github.com/claytonralph/Eva-Galaxy-FK01@v0.1.2/fk1) · [Transport reference](https://pkg.go.dev/github.com/claytonralph/Eva-Galaxy-FK01@v0.1.2/evagalaxy)

```sh
go get github.com/claytonralph/Eva-Galaxy-FK01@v0.1.2
```

The v0.1.2 source maintenance release corrects API comments without executable Go changes. Public proxy installation and indexing of this exact version have not been independently confirmed.

### Python

Python 3.12 or newer:

```sh
python -m pip install eva-fk1==0.1.2
python -c "import eva_fk1; print(eva_fk1.__version__)"
```

The Python adapter requires verified native Windows or Linux AMD64 executables from the Master SDK; it does not embed the cryptographic engine.

[Developer repository](https://github.com/claytonralph/Eva-Galaxy-FK01) · [Developer API](https://github.com/claytonralph/Eva-Galaxy-FK01/blob/main/docs/DEVELOPER-API.md) · [Master SDK downloads](https://github.com/claytonralph/Eva-Galaxy-FK01/releases/tag/v0.1.1)

## Scientific publications

**EVA-GALAXY: Flying Key (FK-1)**  
*A post-quantum cryptographic architecture for continuous hybrid key renewal and authenticated application agreement*  
Dr. Ralph Clayton, VTM Labs · Technical White Paper v1.0 · 4 December 2026

| Publication | Access |
| --- | --- |
| Technical white paper | [PDF](publications/EVA-GALAXY-White-Paper-v1.0.pdf) · [Zenodo record](https://zenodo.org/records/24844622) |
| Consolidated scientific research | [Zenodo record](https://zenodo.org/records/24853925) |
| Bibliography and publication information | [References](docs/REFERENCES.md) · [Publication details](publications/README.md) |

The paper presents the mathematical construction, conditional classical and quantum arguments, experimental evidence and research boundaries. The original FK-1 design is attributed to Dr. Ralph Clayton; its public software implementation was released on 5 December 2026. Scientific novelty relative to prior research and whole-protocol assurance remain open to independent assessment.

**Suggested citation:** Clayton, R. (2026). *EVA-GALAXY: Flying Key (FK-1): A post-quantum cryptographic architecture for continuous hybrid key renewal and authenticated application agreement.* VTM Labs. [Citation metadata](CITATION.cff).

## Engineering evidence

<p align="center">
  <img src="docs/media/eva-galaxy-platforms.svg" alt="GUARDIAN platform evidence: Windows and Linux laboratory acceptance; macOS hosted native GUI acceptance; Android x86-64 emulator acceptance; ARM64 compiled." width="100%">
</p>

Both Mac architectures passed hosted native GUI acceptance, including exact 8 MiB attachments. Fresh Linux regressions passed 8 MiB transfers and incomplete-transfer rejection. Android API 35 x86-64 emulator to Linux testing recorded four successful sessions, exact 131,073-byte attachments in both directions, two profile mismatch refusals and system-picker cancellation.

The release contains eleven uploaded assets. The new platform distributions include identified third-party notices. Further physical interoperability, live WAN testing and independent cryptographic assessment are research priorities.

[Development status](docs/STATUS.md) · [Current release evidence](Releases/v1.0.1/RELEASE-NOTES.md) · [Historical acceptance summary](src/v1.0.0/ACCEPTANCE.md)

## Source and development

| Resource | Location |
| --- | --- |
| Cross-platform source | [Current source candidate](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-1.0-PUBLIC-SOURCE-CANDIDATE.zip) |
| Original RC6 source | [Pinned source ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-1.0.1-current-source-RC6.zip) |
| GUARDIAN Go SDK | [RC6 SDK ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-1.0.1-Go-SDK-RC6.zip) |
| Documentation and dependencies | [RC6 documentation ZIP](https://github.com/claytonralph/Eva-Galaxy/releases/download/v1.0.1/EVA-GALAXY-GUARDIAN-v1.0.1-Documentation-Dependencies.zip) |
| Historical v1.0.0 | [Release archive](Releases/v1.0.0/) · [Checksums](Releases/v1.0.0/SHA256SUMS.txt) · [Browsable source](src/v1.0.0/) · [Pinned build-input packet](Releases/v1.0.0/EVA-GALAXY-v1.0.0-SOURCE-REVIEW.zip) |

GUARDIAN's distribution version is distinct from the retained FK-1 native engine v0.3.0 maintenance B and application protocol 2. Browsable source views are not complete standalone build trees; the source candidate retains platform build inputs and instructions, not an entire offline toolchain.

[Build guide](BUILD.md) · [FAQ](FAQ.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

### Security and research scope

Version 1.0.1 Experimental is for controlled evaluation with consenting peers and synthetic, non-sensitive data. Whole-protocol proof and independent production security review remain outstanding; the research does not establish universal superiority to TLS. See [security policy](SECURITY.md), [research overview](docs/RESEARCH.md) and [release notes](Releases/v1.0.1/RELEASE-NOTES.md) for the full scope and responsible reporting.

## EVA-GALAXY ecosystem

<p align="center">
  <img src="docs/media/eva-galaxy-ecosystem.svg" alt="VTM Labs research programme: GUARDIAN, FK-1 SDK, KEYFORGE, VAULT and FK1-Hyper public repository, with scientific publications." width="100%">
</p>

| Project | Focus |
| --- | --- |
| [EVA-GALAXY GUARDIAN](https://github.com/claytonralph/Eva-Galaxy/releases/tag/v1.0.1) | FK-1 communications application |
| [FK-1 Developer SDK](https://github.com/claytonralph/Eva-Galaxy-FK01) | Native Go library and Python integration |
| [EVA-GALAXY KEYFORGE 1.0](https://github.com/claytonralph/Eva-Galaxy-KEYFORGE) | Cryptographic randomness, mathematical extraction and entropy engineering |
| [KEYFORGE scientific white paper](https://github.com/claytonralph/Eva-Galaxy-KEYFORGE/blob/main/docs/EVA-GALAXY-KEYFORGE-1.0-White-Paper%20FINAL.pdf) | Scientific architecture and engineering evidence |
| [EVA-GALAXY VAULT 1.0](https://github.com/claytonralph/EVA-Galaxy--VAULT) | Offline encrypted archives and authenticated archive exchange · [Downloads](https://github.com/claytonralph/EVA-Galaxy--VAULT/releases/tag/v1.0.0-experimental) · [Go SDK](https://pkg.go.dev/github.com/claytonralph/EVA-Galaxy--VAULT/sdk/go@v0.1.0-experimental) · [Python SDK](https://pypi.org/project/eva-vault/0.1.0rc1/) |
| [EVA-GALAXY FK1-Hyper](https://github.com/claytonralph/Eva-Galaxy-FK1-Hyper) | Related public project repository |

## Licence and citation

Original repository documentation is licensed under [Apache 2.0](LICENSE), subject to separate publication rights and third-party notices. The author identifies the Zenodo technical white paper deposit as Apache 2.0 and the consolidated research deposit as CC BY 4.0. See [publication rights](publications/RIGHTS.md), [NOTICE](NOTICE) and [CITATION.cff](CITATION.cff) for the distinctions. Applicable software and third-party terms remain separate.

## Support VTM Labs

Support independent scientific research, open-source development and laboratory hardware acquisition.

| Cryptocurrency | Donation address |
| --- | --- |
| Zcash (ZEC) | `t1g4FKjmc4jxvVKZVRYesgHjzryFJx7SwPE` |
| Bitcoin (BTC) | `bc1qtwyqjs53ea3hfhnwer49zag5w6wnqezf3rljxp` |
| Litecoin (LTC) | `ltc1qhsjqh3lt6uvg6h7upx959rkml070yk7ul99f9m` |

Use the corresponding native cryptocurrency network and verify the address before sending. Contributions are voluntary.

<p align="center">
  <a href="https://vtmlabs.top/"><b>VTM Labs</b></a> · <a href="https://github.com/claytonralph/Eva-Galaxy">EVA-GALAXY</a> · <a href="https://github.com/claytonralph/Eva-Galaxy/releases/tag/v1.0.1">GUARDIAN</a> · <a href="https://github.com/claytonralph/Eva-Galaxy-KEYFORGE">KEYFORGE</a><br>
  © 2026 Ralph Clayton
</p>
