# EVA-GALAXY FK-1 v1.0.0 Experimental

**Published experimental desktop distribution (5 December 2026).** The four ZIP archives retain their accepted RC filenames. The Windows installer is wrapped in a ZIP; the manifest covers that outer ZIP. Redistribution and source-disclosure review and the unsigned-binary policy remain outstanding.

The first desktop release of EVA-GALAXY provides an experimental encrypted communications application for Windows x86-64 and Linux x86-64. The release version identifies the desktop distribution, not a new cryptographic protocol version. It retains the v0.3.0 FK-1 engine with canonical maintenance B, the qualified ASCENDANT IV application protocol version 2 bridge, LOCK-S and LOCK-S-APEX.

## Features

- Protected local identity creation, offline migration and explicit public identity exchange.
- Independently verified peer public fingerprints and authenticated session readiness.
- Bidirectional encrypted messages and attachments up to 8 MiB, with authenticated epoch observations and whole-file integrity checking.
- Explicitly authorised private IPv4 LAN or separately managed VPN operation, with no public listener, automatic discovery or built-in relay.
- Manual session closure and reconnection; no automatic retransmission.
- Optional ECHO-R receipt tooling, separate from ordinary messaging.

## Platform support

The Windows portable application has passed the native Windows build and acceptance workflow. The compatible Linux desktop has been rebuilt on Ubuntu 24.04 with glibc 2.39 and has an observed bundled ELF requirement no higher than glibc 2.38. It has passed Ubuntu and Debian 13 graphical launch checks. The full original bundled self-test exited successfully: 8 MiB attachments and interrupted-transfer disposal passed under both LOCK-S and LOCK-S-APEX. The release candidates preserve all original executable bytes. These observations are not a guarantee of compatibility with all Linux distributions.

The v1.0.0 Windows installer has passed installed runtime acceptance and independent artifact inspection. It remains unsigned; owner review of redistribution and signing policy is required. A compatible AppImage is deferred unless separately qualified; the historical AppImage requires glibc 2.42.

## Experimental status and safety boundary

This application is for controlled evaluation with consenting peers and synthetic, non-sensitive data. It has not received independent cryptographic certification or a complete formal proof. Physical interoperability and live internet operation remain separate verification gates. The private network must already be administered and authorised by the operators. Peer identity verification must not be bypassed. Native acknowledgements are not human read receipts or proof of saving. No claim of guaranteed post-compromise recovery, secure memory erasure, anonymity or production readiness is made.

Read START-HERE.md in each package. Obtain checksums through a trusted channel and verify the actual downloaded assets. The final package inventory and third-party notices must accompany redistribution; checksums alone do not authenticate the publisher.

[User guide](../../USER-GUIDE.md) · [Build guide](../../BUILD.md) · [Source views](../../src/v1.0.0/) · [SHA-256 checksums](SHA256SUMS.txt)
