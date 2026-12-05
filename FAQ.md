# Frequently asked questions

[Home](README.md) · [User guide](USER-GUIDE.md) · [Architecture](docs/ARCHITECTURE.md)

## Is EVA-GALAXY production-ready?
No. v1.0.0 is a published experimental desktop distribution. Successful functional acceptance is not an independent cryptographic audit, checked whole-protocol proof or guarantee against endpoint compromise. Use synthetic, non-sensitive data only.

## What does FK-1 mean?
Flying Key is the project's proposed composition of TRAJECTORY (directional state evolution), TURN (recurring hybrid secret renewal) and LOCK-S (authenticated transcript agreement). APEX is an opening profile; ECHO-R is optional evidence tooling, not a fourth pillar.

## Standard or APEX?
Both profiles use refined inner authentication. Standard opens TLS with Ed25519; APEX uses ML-DSA-65 for the TLS opening. Both peers must select the same profile. No automatic downgrade is provided. Neither option implies unconditional quantum security.

## Can I chat across the internet?
Only via an already authorised private network or separately managed VPN that connects the peers. There is no built-in public relay, public discovery or NAT traversal. Isolated network tests passed; actual physical WAN acceptance remains open. Do not open the listener to the public internet.

## Why are there two private identity inputs?
The profile and separately protected passphrase file belong to you. Keep them private and separate. Share only the exported public identity, verifying the fingerprint independently with your intended peer.

## Are messages anonymous, or are acknowledgements read receipts?
Neither. No anonymity or traffic-analysis resistance is established. An acknowledgement indicates peer application processing under the tested contract, not human reading or saving.

## What platforms and file sizes are supported?
The published packages target Windows x64 and Linux x86-64. The attachment limit is 8 MiB. macOS, Android and a compatible AppImage are not part of this release.

## Why do archive names contain RC?
The exact tested release candidate archives were published without changing their qualified executable bytes. The desktop distribution is version 1.0.0; the native engine retains v0.3.0 maintenance B and the application protocol is version 2.

## Can I inspect or rebuild the software?
Yes. The [source views](src/v1.0.0/) are for reading, and the [pinned source archive](Releases/v1.0.0/EVA-GALAXY-v1.0.0-SOURCE-REVIEW.zip) contains the exact rebuild inputs. Follow [BUILD.md](BUILD.md). Review applicable licences and notices before redistributing any output.

## How do I report a finding?
Follow [SECURITY.md](SECURITY.md). Use authorised systems and disposable synthetic data only. Never publish private keys, real communications or sensitive finding details in a public issue.
