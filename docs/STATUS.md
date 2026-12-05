# Development status

[Repository home](../README.md) · [Downloads](../Releases/v1.0.0/)

**Current distribution:** v1.0.0 Experimental, published 5 December 2026. This supersedes the historical ASCENDANT 2.0.0-alpha2 desktop status without changing the historical white paper.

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
| Distribution | Four ZIP assets published in the repository folder; unsigned, rights review outstanding. |

The historical 128 KiB prototype limit was superseded by the current 8 MiB attachment cap. New secret creation is permission-checked; selected existing files are not automatically certified safe. Identity migration retains the old identity and is not revocation or compromise recovery.

## Remaining milestones

Physical two-device interoperability; authorised live VPN acceptance; wider device and platform evaluation; independent cryptographic and implementation review; dependency and corresponding-source clearance; publisher signing; compatible AppImage if separately qualified. No public internet discovery, relay service, Android or macOS build is included in this release.

See the [acceptance summary](../src/v1.0.0/ACCEPTANCE.md), [release notes](../Releases/v1.0.0/RELEASE-NOTES.md) and [research overview](RESEARCH.md). The historical research evidence remains unchanged.
