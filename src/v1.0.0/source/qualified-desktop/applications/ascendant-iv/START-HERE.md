# EVA-GALAXY | ASCENDANT IV | Getting started

Experimental Windows and Linux desktop for controlled FK-1 evaluation. Application protocol 2 only. Both participants need compatible ASCENDANT IV builds and independently verified public identity files. Do not use sensitive personal or business data. Native acceptance is not an independent security audit.

## 1. Install or launch

Obtain the correct package and expected SHA-256 through the trusted project channel. Verify the actual installer, AppImage or portable archive before running it. Windows Setup installs per user; the experimental installer is unsigned. For portable packages, extract the entire directory and keep its files together. Linux requires a compatible graphical environment; AppImage extract-and-run is an alternative when FUSE is unavailable. Do not replace individual native binaries or edit their manifest. Keep profiles, separate passphrase files, contact books and received files outside the installation directory.

## 2. Create a profile and establish trust

Choose a local profile folder and a distinct, protected passphrase file outside that folder. Create the passphrase file with the application if needed, then create the profile. New secrets are permission-checked; imported existing files are not certified safe. Keep both private profile and passphrase file private. Back up separately using an appropriate protected storage process. No automatic recovery or secure deletion guarantee.

Use the public identity sharing action to export the public identity only. Exchange public files with your intended contact. Verify their fingerprints independently through an authenticated channel. Add or select the verified public file; never accept a replacement merely because its display name matches. Contact books contain unencrypted names, paths and public-file hashes; they are not private-key backups.

## 3. Connect

Select the same security profile at both endpoints: Standard (LOCK-S) or APEX (LOCK-S-APEX). No automatic profile downgrade. One peer waits and the other joins using the agreed address. On one computer use loopback; on an authorised private network explicitly enable private LAN / VPN operation, select the listener's assigned private IPv4 address and agreed port, and ensure the peer is permitted to reach it. Do not open a public listener, configure internet port forwarding or disable firewall protections. A separately administered private VPN can carry FK-1 sessions across the internet, including approved numeric shared-range addresses (100.64.0.0/10). This range alone does not establish VPN membership or trust. Both operators must verify network membership and public identities independently. No built-in public relay, discovery or NAT traversal is provided. The native endpoint checks remain authoritative.

Wait for authenticated application readiness before sending. A listening or connecting state is not successful authentication. Stop and investigate unexpected identity or connection errors; do not bypass public pin checks. Actual distinct physical-host and WAN acceptance are separate from isolated network-stack tests.

## 4. Exchange messages and files

Send synthetic text or files after readiness. Attachments must contain 1 byte to 8 MiB, with portable ASCII filenames of at most 80 characters. Larger attachments use acknowledged 64 KiB chunks. Acknowledged progress is payload bytes covered by peer bridge acknowledgements, not proof the recipient saved or read the file. Only one outgoing record is pending per direction. The receiver may retain only one unsaved attachment; save or discard it explicitly before expecting another. Saving does not overwrite an existing file.

End chat for normal termination. Cancelling can leave records unresolved and cannot recall previously received content. Reconnect is a manual new authenticated session; no automatic retransmission. If delivery remains unresolved, check with your contact before resending. Memory clearing is best effort, not guaranteed erasure.

## 5. Maintenance and optional tools

Offline identity migration is a separate operation available with --migrate; it creates a new protected copy and retains the old identity. Migration does not revoke keys. Stop all sessions before migration. For suspected key compromise, stop using the old identity and establish independently verified replacement public pins. ECHO-R (--echo) is optional and separate from ordinary chat; offline receipt review (--review) verifies presented assertions under trusted pins, not real-world identity or guaranteed delivery. Neither is enabled automatically in chat.

## 6. Security boundary

The native engine uses the accepted experimental FK-1 profiles. Exact native package records and SHA256SUMS.txt accompany the distribution. No absolute-security, guaranteed post-compromise recovery, independent certification, hardware-backed signer isolation or production-use claim. Keep the application and platform updated and do not trust a package solely because it contains a matching self-supplied manifest. Independent audit, formal proof obligations, physical device testing and distribution rights remain open.
