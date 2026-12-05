# Source layout and rebuild instructions

The files in `source/` are browsable copies of the original project code, not a new protocol revision. Canonical v0.3 is the baseline used for the bridge; maintenance B is the separate revision used for the engine, signer and receipt reviewer. The qualified desktop source and assembled Python application are kept distinct. Original code bytes and project licences are preserved. Historical CI workflows, raw evidence and some examples are excluded from these views. They are not complete standalone build trees.

Obtain the exact [source-review ZIP](../../Releases/v1.0.0/EVA-GALAXY-v1.0.0-SOURCE-REVIEW.zip), verify its published SHA-256, extract it, and follow its README and [BUILD.md](../../BUILD.md). Use the build tools with the complete packet, not the filtered browsing trees. The source-built Linux desktop was tested with previously qualified native binaries; the new native Go rebuild driver requires Go 1.27.3 and has not been executed with that compiler locally. No active workflows are added here.

The source archive contains historical test evidence and inactive workflow files. Review these and applicable third-party source and redistribution obligations. The root repository research publications retain their distinct licence status.
