# EVA-GALAXY GUARDIAN v1.0.1 Experimental

**Platform expansion: 10 December 2026**  
Dr. Ralph Clayton | VTM Labs

The existing Windows and Linux release is expanded to include macOS and Android, with the retained source candidate, SDK and documentation. The original accepted application binaries are unchanged by the packaging of third-party notices.

[GitHub release](https://github.com/claytonralph/Eva-Galaxy/releases/tag/v1.0.1) · [SHA-256 checksums](SHA256SUMS.txt) · [Repository home](../../README.md)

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

## Recorded acceptance and limitations

The Android consumer application supports protected identity provisioning, independently verified peer identities, direct private-network messaging and encrypted attachments using LOCK-S and LOCK-S-APEX. Android x86-64 emulator to Linux desktop qualification recorded four successful sessions (both profiles and roles), exact 131,073-byte attachments in both directions, two profile mismatch refusals, and real Android document-picker cancellation. The ARM64 APK uses the retained native engine but has not completed physical-device acceptance. Android consumer maximum-size transfers across physical devices are not established. Both Mac architectures passed hosted native GUI acceptance, including 8 MiB transfers. Fresh Linux GUI/native regressions also passed 8 MiB transfers and incomplete-transfer rejection for both profiles. All four new distribution ZIPs include the applicable identified third-party notices alongside the unchanged accepted binaries. This is technical notice reconciliation, not formal legal clearance or an exhaustive rights audit.

The original desktop application supports protected local identities, private-network peer connections, encrypted text and attachments from 1 byte to 8 MiB, and explicit connection lifecycle controls. Both endpoints must select the same profile and independently verify the peer identity. The Android emulator evidence is limited to the stated test scope and does not establish full-size physical-device interoperability.

## Installation and integrity

Download the appropriate package, verify its SHA-256 and retain the included notices. Extract all files before using the relevant DMG or APK. Android APKs are debug-signed; macOS applications are not notarised; Windows binaries are unsigned. Do not disable operating-system security protections. GitHub's asset digests provide integrity information, not publisher authentication. The manifest in this directory records all eleven uploaded asset digests; GitHub-generated tag source archives are not included.

## Licence and experimental scope

Original EVA-GALAXY material is licensed under Apache 2.0 as identified by the applicable source notices. Third-party terms remain separate. The white paper and consolidated research records retain their distinct publication licences. The new platform archives address identified attribution gaps, but no formal legal certification, complete offline dependency mirror, independent security audit or production security guarantee is claimed.

Use for controlled evaluation with synthetic, non-sensitive data. Physical Android ARM64 and mixed-platform acceptance, wider reliability testing, live WAN qualification, production signing and independent assurance remain open. The public GitHub release retains the Experimental pre-release designation.
