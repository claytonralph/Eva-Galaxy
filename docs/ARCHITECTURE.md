# Flying Key (FK-1): architecture overview

[Repository home](../README.md) · [White paper](../publications/EVA-GALAXY-White-Paper-v1.0.pdf)

## Design objectives

Flying Key is a two-party experimental secure-channel construction. The design separates existing secret-state evolution, fresh key establishment and authentication of agreement. The research seeks conditional recovery after a clean authenticated renewal and an explicit application-acceptance property. It does not assume that changing a key creates entropy.

## Logical channel

```mermaid
flowchart TD
    A[Explicit peer pins and profile] --> B[Hybrid TLS 1.3 opening]
    B --> C[Bootstrap state: epoch zero]
    C --> D[Initial authenticated TURN]
    D --> E[TRAJECTORY: protected records]
    E --> F[Pending application data]
    F --> G[LOCK-S: authenticated agreement]
    G -->|Accepted| H[Application delivery]
    H --> I[Continued hybrid renewal]
    I --> E
    G -->|Unsuccessful confirmation| J[Reject pending data]
    H -. Optional consent .-> K[ECHO-R checkpoint evidence]
```

This is a conceptual lifecycle, not a wire-format diagram or complete state machine. The protocol and transport have separate responsibilities. E-C1 prevents application traffic in the initial epoch; E-C2 retains mandatory dual-KEM TURN in the refined architecture.

## TRAJECTORY

TRAJECTORY advances a directional chain and derives fresh per-record key and nonce material for authenticated encryption using AES-256-GCM. It uses cSHAKE256-based evolution with distinct directional state. Sequence consistency, key/nonce uniqueness and resource bounds are necessary implementation invariants. Historical-state protection depends on appropriate cryptographic assumptions and actual erasure.

## TURN

TURN replenishes shared secret material through two ML-KEM-768 contributions and a classical X25519 contribution. Its nested HMAC-SHA-256 schedule combines the preceding root with these contributions and derives the successor root, directional chain material and confirmation key with labelled context. Authentication binds the exchange to the session and transcript. Recovery is conditional on adequate fresh secret information and a trustworthy authenticated exchange.

## LOCK-S

LOCK-S refines the original symmetric LOCK confirmation with identity signatures. Its intended acceptance contract requires record integrity, key confirmation, peer identity authentication and transcript agreement before data is released. Neither successful decryption nor possession of a confirmation tag alone is equivalent to that contract.

Application acceptance is not proof of human receipt, processing, mutual knowledge or guaranteed delivery. Pending data must not be treated as accepted after an unsuccessful confirmation.

## Opening profiles and supporting components

| Component | Role |
| --- | --- |
| `lock-s` | Classical Ed25519 TLS opening; refined inner channel uses composite Ed25519 and ML-DSA-65 signatures. |
| `lock-s-apex` | ML-DSA-65 TLS opening; refined inner channel uses composite Ed25519 and ML-DSA-65 signatures. |
| Protected signer | Separate identity-operation process and protected stored identities; full OS-enforced isolation is not established. |
| ECHO-R | Optional consent-gated checkpoint evidence with externally trusted public pins. |

Both refined inner profiles require both signature components to verify. The classical opening profile should not be interpreted as establishing unconditional active-quantum authentication. The experimental opening profiles are not a claim of compatibility with arbitrary TLS peers.

## Evidence boundary

The white paper, sections 2 through 7, explains the mathematical construction, initial embargo and acceptance model. The [research overview](RESEARCH.md) records the assurance limitations. This public overview deliberately omits implementation-specific encodings and does not substitute for a future versioned interoperability specification.
