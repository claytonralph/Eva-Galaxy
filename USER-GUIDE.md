# EVA-GALAXY v1.0.0 | User guide

[Home](README.md) · [Downloads](Releases/v1.0.0/) · [FAQ](FAQ.md)

For controlled experiments with consenting peers and synthetic, non-sensitive data only. This is unsigned experimental software, not an independently audited messenger.

## 1. Download and verify

Choose Windows Setup ZIP, Windows portable ZIP or Linux portable ZIP from the [release folder](Releases/v1.0.0/). Obtain the expected checksum through a trusted channel; compare it before extracting. The checksum list covers the four downloadable ZIP archives, not the inner EXE.

Windows PowerShell, in the download directory:

```powershell
Get-FileHash -Algorithm SHA256 .\EVA-GALAXY-v1.0.0-RC-Setup-Windows-x64.zip
```

Linux, with the archives and manifest in the same directory:

```bash
sha256sum -c SHA256SUMS.txt
```

If you downloaded only one asset, compare its hash to its corresponding line instead. A matching checksum is not a signature. Stop on any mismatch. Do not disable operating-system protections or bypass warnings simply to run the application.

## 2. Launch

| Package | Steps |
| --- | --- |
| Windows installer | Extract the Setup ZIP. After verification and review of its unsigned status, run the included Setup.exe. The installer operates per user. |
| Windows portable | Extract the entire ZIP. Open the EVA-GALAXY directory and launch EVA-GALAXY.exe. |
| Linux portable | Extract the entire ZIP in a compatible graphical environment. Run `./EVA-GALAXY` from the extracted EVA-GALAXY directory. Preserve the executable permissions. |

Keep the runtime and native binaries together. Read the included `START-HERE.md`. Keep private profiles, passphrase files, contacts and received files outside the installation directory. The Linux build was tested with Ubuntu 24.04 and Debian 13 graphical launch; its bundled ELF requirement is at most glibc 2.38. This does not guarantee every distribution works. A compatible AppImage is not part of this release.

![Initial application screen](screenshots/linux-v1.0.0.png)

## 3. Create two independent profiles

Each participant creates their own profile and distinct protected passphrase file outside the profile folder. In **Set up your profile**, choose the profile folder and use **Create passphrase file** if needed, then select that file and click **Create profile**. Keep the two secrets separate and private. Use **Check profile** to inspect an existing profile. New secret creation is permission-checked; imported files are not automatically certified safe.

Click **Share my public identity** to export only the public identity. Exchange public files with your intended contact, verify the displayed fingerprint independently through an authenticated channel, then select the verified **Contact identity file** or add it to saved contacts. Do not exchange the private profile or passphrase. Contact lists are unencrypted public names, paths and hashes, not secret backups.

## 4. Connect

Both peers must choose the same security mode (Standard LOCK-S or APEX LOCK-S-APEX). One waits for a connection and the other joins. Loopback is the default for local testing. For two consenting computers on an administered private LAN or managed VPN, explicitly enable **Allow private LAN / VPN**, use the agreed private IPv4 address and port, and ensure the network administrator permits the connection. Do not expose a public listener, disable firewall controls, or assume VPN membership replaces identity verification.

Click **Wait for connection** on the listener and **Join chat** on the other endpoint. Wait for authenticated readiness before sending. If fingerprint verification or authentication fails, stop and investigate rather than weakening checks. Actual physical cross-platform and live WAN qualification remain outstanding.

## 5. Messages, attachments and reconnect

Send synthetic text after readiness. Files may be 1 byte to 8 MiB, with portable ASCII names of at most 80 characters. Larger files use acknowledged chunks. The receiver can retain one unsaved attachment; explicitly save or discard it before accepting another. Saving does not overwrite existing files.

An acknowledgement is from the peer application, not proof a person read or saved anything. **End chat** closes normally. **Cancel chat** can leave unresolved delivery and cannot recall previously received data. **Reconnect** starts a new authenticated session; the app does not automatically retransmit. Confirm unresolved delivery with the contact before resending.

## 6. Optional tools and security incidents

ECHO-R (`--echo`), offline receipt review (`--review`) and identity migration (`--migrate`) are separate modes. ECHO-R is optional and not a fourth pillar. Migration retains the old identity and does not revoke keys. Stop all sessions before migration. If you suspect compromise, stop using that identity, establish independently verified replacement pins and consult [SECURITY.md](SECURITY.md). No guaranteed secure deletion, anonymity, automatic recovery or production security is claimed.
