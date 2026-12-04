# Research and mathematical foundations

[Repository home](../README.md) · [White paper](../publications/EVA-GALAXY-White-Paper-v1.0.pdf)

## Research question

Can a continuously renewed secure channel combine fresh hybrid key establishment and authenticated agreement in a useful application-acceptance contract, while retaining a defensible mathematical model and practical implementation cost?

FK-1 separates these responsibilities rather than assigning all security properties to changing record keys. Deterministic evolution cannot increase the conditional entropy of a finite secret for fixed public context. Fresh shared contributions are therefore necessary for the proposed recovery property. Distinct algorithms or contributions do not automatically establish independent failure probabilities.

## Mathematical programme

| Research component | Scientific position |
| --- | --- |
| TRAJECTORY | Pseudorandom directional chain model; record-level historical protection depends on erasure. |
| Nested extraction | Ordinary pseudorandom function reasoning for secret chaining keys and dual-PRF reasoning for known chaining keys with uniform secret messages. |
| MEK-C | Unchecked written classical multi-epoch composition argument, conditional on freshness and component assumptions. |
| Q-B | Published dual-PRF results apply under specified full-hash quantum random oracle assumptions, subject to the research mapping. |
| QB-Q′ | Project-developed, unchecked proof candidate in a distinct compression-function quantum random oracle model; supersedes the earlier argument with a repaired proof step. |
| MEK-Q | Conditional quantum multi-epoch argument; not a whole-protocol theorem. |
| T6-SIG | Conditional authenticated-agreement argument for LOCK-S with intact identity material and signer authorisation. |

The full mathematical framework, equation numbering and bibliography are presented in the [technical white paper](../publications/EVA-GALAXY-White-Paper-v1.0.pdf), especially sections 3 through 7. The full-hash and compression-function oracle models are distinct. No numerical bit-security level is inferred from the proposed bounds.

## Security properties and exclusions

Forward secrecy is conditional on appropriate erasure. Post-compromise recovery requires a clean authenticated dual-KEM renewal and the relevant fresh contributions; exposed epochs are not retroactively repaired. Quantum authentication relies on stated signature assumptions, including the base assumption in the cited ML-DSA reduction. The hybrid TLS exporter question is not settled by excluding application data from epoch zero.

Additional protocol processing can reduce availability. Identity-signed transcripts can reduce deniability, even when optional receipt evidence is disabled. The research rejects universal non-degradation relative to TLS alone. No protection against persistent endpoint compromise, arbitrary side channels or traffic analysis is established.

## Research development

The programme progressed from the foundational TITANIUM work through the original FK-1 design, ASCENSION, THEOREM, HARDEN, AXIOM, ORACLE and ECHO. NEMESIS and AXIOM II refined the threat model and preserved negative results. SERAPHIM selected LOCK-S; EMPYREAN established the refined freshness model and initial application-data embargo; OMEGA and its addendum advanced the conditional mathematical analysis.

The research tracks 28 proof obligations. None is recorded as closed by a checked proof in the publication baseline. Bounded tests, successful native builds and archive-integrity checks do not change the status of a mathematical obligation.

## Prior art and independent review

TLS Extended Key Update, Exported Authenticators, MLS and ratcheting research, including Signal's post-quantum continuous key-agreement mechanisms, are important comparators. The proposed contribution is FK-1's particular composition and release semantics. The project has not established worldwide scientific novelty or superiority through an exhaustive comparison.

Independent assessment is invited on the mathematical arguments, model-to-code correspondence, performance trade-offs, protected signing assumptions and acceptance contract. See the [references](REFERENCES.md) and [contribution guide](../CONTRIBUTING.md).
