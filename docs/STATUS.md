# Development status

[Repository home](../README.md) · [Current downloads](https://github.com/claytonralph/Eva-Galaxy/releases/tag/v1.0.1) · [Historical v1.0.0](../Releases/v1.0.0/)

**Current distribution:** GUARDIAN v1.0.1 Experimental, expanded to macOS and Android on 10 December 2026. The historical v1.0.0 desktop evidence and white paper remain unchanged. The desktop rows below retain the scope of the earlier native acceptance; see the current release notes for the added platforms.

| Area | Recorded state |
| --- | --- |
| FK-1 channel | Native v0.3.0 maintenance B; refined LOCK-S profiles, mandatory hybrid renewal, initial application-data embargo. |
| Windows x64 portable | Native laboratory acceptance passed. |
| Windows x64 installer | OMEGA v1.0.0 compilation, installation, 1,035 payload hashes, installed runtime, four launch modes, uninstallation and independent artifact inspection passed. |
| Linux x86-64 portable | Compatible rebuild; 438 payload hashes, original full bundled self-test and four launch modes passed. |
| Linux ABI | 53 ELF checks; maximum observed glibc requirement 2.38. Ubuntu and Debian graphical launches observed. |
| Messaging and files | Both profiles passed exact 8 MiB transfer and incomplete-transfer disposal. Acknowledgements are not human read receipts. |
| Identity | Separate passphrase-file workflow, independently verified public pins and offline migration. |
| Network | Controlled local/isolated LAN and managed-network acceptance; physical cross-platform and live WAN acceptance open. |
| Source | Pinned source packet published, with separate browsable views. Linux source-only desktop assembly using verified native binaries tested. |
| Security assurance | Conditional mathematical arguments; no independent audit or checked whole-protocol proof. |
| macOS Apple Silicon and Intel | Native hosted GUI acceptance; exact 8 MiB attachments tested; not notarised. |
| Android x86-64 | API 35 consumer Activity emulator to Linux acceptance: four positive sessions and two profile mismatch refusals, exact 131,073-byte attachments both directions, actual system-picker cancellation. |
| Android ARM64 | Consumer APK compiled; physical-device execution and acceptance remain outstanding. |
| Distribution | Eleven uploaded assets in the v1.0.1 release. New platform ZIPs include identified third-party notices; no exhaustive rights audit or production signing claim. |

The historical 128 KiB prototype limit was superseded by the current 8 MiB attachment cap. New secret creation is permission-checked; selected existing files are not automatically certified safe. Identity migration retains the old identity and is not revocation or compromise recovery.

## Remaining milestones

Physical ARM64 Android acceptance and physical cross-platform full-size attachment tests; authorised live VPN acceptance; wider reliability and device evaluation; independent cryptographic and implementation review; remaining legal and corresponding-source assessment; publisher signing and macOS notarisation. No built-in public internet discovery or relay service. The compatible AppImage remains unqualified.

See the [current release notes](../Releases/v1.0.1/RELEASE-NOTES.md) and the historical [acceptance summary](../src/v1.0.0/ACCEPTANCE.md), [release notes](../Releases/v1.0.0/RELEASE-NOTES.md) and [research overview](RESEARCH.md). The historical research evidence remains unchanged.
