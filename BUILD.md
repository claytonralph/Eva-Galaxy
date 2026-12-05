# Build and reproducibility guide | v1.0.0

[Home](README.md) · [Source views](src/v1.0.0/) · [Release notes](Releases/v1.0.0/RELEASE-NOTES.md)

The desktop version 1.0.0 uses the FK-1 v0.3.0 maintenance B native tools and ASCENDANT IV application protocol 2 bridge. The published executables are frozen. Do not assemble a replacement release from unverified source or swap individual binaries.

## 1. Obtain the exact inputs

Download the [source-review ZIP](Releases/v1.0.0/EVA-GALAXY-v1.0.0-SOURCE-REVIEW.zip) and verify it against [SHA256SUMS.txt](Releases/v1.0.0/SHA256SUMS.txt). Extract it into a separate build workspace and follow its own README. The filtered source views are not standalone build trees. Historical CI files in the nested archives are inactive evidence; do not activate them accidentally.

| Input | Purpose |
| --- | --- |
| Canonical v0.3 source (513 files) | Frozen baseline used by the application bridge |
| Maintenance B source (514 files) | Separate native engine, signer and receipt reviewer revision |
| Qualified desktop source (24 files) | Exact desktop build snapshot |
| Assembled desktop (22 files) | Python desktop inputs and provenance records |
| Engineering tools | Verification, build drivers and ABI checks |
| Third-party inventory | Source-package identities, copyright records and remaining review gates |

## 2. Native preflight and rebuild

From the extracted source-review packet root, use the bundled driver:

```bash
python engineering/native_source_rebuild.py preflight source-review
python engineering/native_source_rebuild.py build source-review --out native-rebuild
```

The full native route needs pinned Go 1.27.3. It enforces the accepted executable hashes. This new combined rebuild driver has not been run with that compiler in the local environment. Earlier native build acceptance and bridge reproducibility records exist, but these do not establish an independently reproduced whole distribution. Alternatively extract the accepted portable package and use its verified `EVA-GALAXY/bin` directory for the desktop assembly.

## 3. Assemble the desktop

Linux tested environment: Ubuntu 24.04 x86-64, Python 3.12.3, glibc 2.39, Tcl/Tk 8.6.14, pinned PyInstaller 6.22.3 wheels, `readelf` and `xvfb`. Follow the packet's hashed requirements in an isolated Python environment. Obtain wheels and exact source dependencies from trusted sources; the build driver does not download them. For Windows the driver expects Python 3.12 and the recorded PyInstaller dependencies; the new source-only Windows path is not yet executed.

```bash
python engineering/build_desktop_from_source.py --source source-review --native /path/to/verified/bin --out new-desktop-build
```

Replace `/path/to/verified/bin` with the actual local directory. On Windows use the appropriate Windows path. Run in a new output directory.

The Linux source-based assembly passed 21 application unit tests, all four launch modes and 53 ELF checks. The launcher was byte-identical to the accepted launcher; 369 of 370 runtime files were byte-identical, and the remaining standard-library ZIP had the same 155 member contents in a different order. This is bounded reproduction evidence, not a byte-identical full distribution claim.

## 4. Installer and release review

The source packet includes the v1.0.0 Inno Setup recipe. The original OMEGA campaign compiled it on Windows from the verified 1,035-file payload, tested installation and uninstallation and ran the full installed self-test. A newly built installer or desktop bundle is a new candidate and must repeat applicable acceptance and integrity checks. No signing key is included.

Before redistribution, review the exact third-party source identities and licences in the packet, particularly Windows runtime redistribution terms and any corresponding-source obligations. The inventory is not proof of permission. See [SECURITY.md](SECURITY.md) and [release notes](Releases/v1.0.0/RELEASE-NOTES.md).
