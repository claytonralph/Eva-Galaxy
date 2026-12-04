# Development status

[Repository home](../README.md)

**Publication baseline:** 4 December 2026, ASCENDANT 2.0.0-alpha2. This is a fixed historical snapshot, not a live tracker.

## Experimental prototype

| Area | Recorded state |
| --- | --- |
| FK-1 channel | Implemented refined LOCK-S profiles, mandatory dual-KEM renewal and initial application-data embargo. |
| Windows | Native standalone application and Setup installation, launch and uninstall acceptance passed. |
| Linux | Native standalone application and AppImage extract-and-run acceptance passed. |
| Communications | Authenticated bidirectional messaging and bounded file transfer; bridge acknowledgement is not proof of human receipt. |
| Identity management | Separate passphrase-file workflow, protected new secret-file creation, and non-destructive offline migration tested. |
| Optional evidence | ECHO-R demonstration and offline receipt review included. |
| Mathematical assurance | Conditional arguments and open obligations; no checked whole-protocol proof. |
| Public software | Not distributed in this documentation snapshot. |

The tested desktop distributions are amd64/x86_64. The recorded bridge file-transfer limit at the baseline is 128 KiB. The Linux AppImage tests do not establish native FUSE behaviour across distributions. Windows code signing and independent physical-machine acceptance remain outstanding.

New Windows passphrase files were tested with a protected current-user access-control list; new Linux files were tested with mode 0600. Existing selected files are not automatically certified by those checks. Migration creates a new encrypted copy retaining the same public identity; it does not revoke the original identity or repair prior exposure.

## Recorded evidence

The publication describes the accepted native maintenance and alpha2 workflow results, including separate Windows and Linux jobs, a Linux race-detector suite, Windows native tests and adapted local communication regressions. The evidence identifies scoped behaviours under tested environments. It is not an independent audit or a guarantee for all hardware and operating-system configurations.

## Remaining product milestones

1. Extend bounded file transfers and meaningful progress reporting without weakening authenticated acceptance.
2. Refine cancellation, reconnect behaviour and unresolved-delivery semantics.
3. Evaluate Internet connectivity beyond private-network testing as a separate design problem.
4. Complete physical two-machine testing, wider platform checks and ordinary-device performance measurements.
5. Obtain independent scientific and implementation review and finalise source provenance, release packaging and distribution rights.

No new public release date is announced. See [release information](RELEASES.md) and the [white paper](../publications/EVA-GALAXY-White-Paper-v1.0.pdf) for the publication's exact evidence and limitations.
