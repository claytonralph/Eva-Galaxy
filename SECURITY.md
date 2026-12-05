# Security policy

## Scope and versions

The public repository distributes EVA-GALAXY desktop v1.0.0 Experimental, with native engine v0.3.0 maintenance B and application protocol 2. No version is designated production-ready or independently audited. Testing is restricted to authorised systems, consenting peers and disposable synthetic data. The installer and portable packages are unsigned; check the published manifest using a trusted source, but do not equate hashes with publisher authentication.

## Reporting concerns

For ordinary documentation errors, open a documentation-feedback issue. For potentially sensitive security findings, use GitHub's private vulnerability reporting feature under the repository Security tab **if enabled**. If it is unavailable, request an appropriate private reporting channel without disclosing the finding itself. Do not post exploit details, private material or real communications in a public issue.

Include the exact desktop version, platform, mode (LOCK-S or LOCK-S-APEX), relevant paper section or source revision, security impact and safe supporting evidence. Do not include personal data, private keys, passphrases, profiles or actual message content. Do not test unrelated systems or peers without authorisation.

## Assurance boundary

The laboratory functional gates passed for the published desktop builds. No independent audit, whole-protocol checked proof, unconditional post-quantum security, secure memory erasure, anonymity, guaranteed post-compromise recovery or production security certification is claimed. Physical interoperability and live WAN acceptance are open. See the [white paper](publications/EVA-GALAXY-White-Paper-v1.0.pdf), [development status](docs/STATUS.md) and [research overview](docs/RESEARCH.md).

If you suspect private identity compromise, stop using the affected identity and establish independently verified replacement pins with consenting contacts. Migration retains the old identity and is not revocation. No promised response time or bounty programme is announced.
