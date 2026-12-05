# Desktop v1.0.0 experimental acceptance

| Gate | Result |
| --- | --- |
| Windows portable native CI | Passed |
| Windows v1.0 installer compile/install/uninstall | Passed |
| Windows installed payload hashes | 1,035/1,035 |
| Windows installed full self-test | Exit 0 |
| Windows installed graphical launch modes | 4/4 |
| Linux compatible portable payload hashes | 438/438 |
| Linux full bundled self-test | Exit 0 |
| Exact 8 MiB attachments and interrupted-transfer disposal under LOCK-S and LOCK-S-APEX | Passed on both platforms |
| Independent installer artifact inspection | Passed |
| Linux source-based desktop compilation with accepted native binaries | Passed |

The Windows installer SHA-256 before wrapping in a ZIP is `c9f1775845e14f789f659dd0b10eb82f834898c51120953ca1ccf39dbc06bd70`. The public manifest covers the outer installer ZIP. The original OMEGA campaign is recorded as run 47508349633, Windows job 145637684756 and independent artifact-inspection job 145641135441 in the engineering repository. These identifiers are provenance references, not a promise of public access to private CI logs.

Testing used controlled laboratory fixtures. This is not a cryptographic audit, formal proof, publisher signature, production certification, physical interoperability test or evidence of live public internet operation. Third-party redistribution clearance remains outstanding. The compatible AppImage is deferred.
