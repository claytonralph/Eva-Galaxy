# SPDX-License-Identifier: Apache-2.0
"""Disposable identity migration and protected creation acceptance."""
import hashlib,os,tempfile,time,tkinter as tk
from pathlib import Path
from unittest.mock import patch
from engine import Session
from private_secret import create_secret_file,verify_new_file
from migration import Migration,migrate
import native_process

def check_migration(directory):
    with tempfile.TemporaryDirectory(prefix="eva-migration-") as temp:
        p=Path(temp);src=p/"legacy";dest=p/"new";secret=p/"new.pass"
        session=Session(directory)
        native_process.run([session.app,"keygen","-dir",str(src),"-signer",session.signer],capture_output=True,timeout=40,check=True)
        assert (src/"storage.key").is_file()
        original={n:hashlib.sha256((src/n).read_bytes()).hexdigest() for n in ("identity.key","identity.pub","storage.key")}
        create_secret_file(dest,secret);verify_new_file(secret)
        before=secret.read_bytes()
        try:create_secret_file(dest,secret);raise AssertionError("overwrite accepted")
        except FileExistsError:pass
        assert secret.read_bytes()==before and len(before)==64
        try:create_secret_file(dest,dest/"inside.pass");raise AssertionError("inside file accepted")
        except ValueError:pass
        try:migrate(directory,src,src/"nested",secret);raise AssertionError("nested migration accepted")
        except ValueError:pass
        # Drive the actual migration controls in the bundled graphical runtime.
        root=tk.Tk();ui=Migration(root,str(directory))
        try:
            for name,value in (("source",src),("destination",dest),("secret",secret)):ui.vars[name].set(str(value))
            with patch("migration.messagebox.askokcancel",return_value=True):ui.run_button.invoke()
            deadline=time.monotonic()+50
            while ui.busy and time.monotonic()<deadline:root.update();time.sleep(.025)
            assert not ui.busy and ui.status.get().startswith("Verified new copy"),ui.status.get()
        finally:root.destroy()
        assert not (dest/"storage.key").exists()
        assert hashlib.sha256((dest/"identity.pub").read_bytes()).hexdigest()==original["identity.pub"]
        assert all(hashlib.sha256((src/n).read_bytes()).hexdigest()==h for n,h in original.items())
        session.operation("identity-check",dest,str(secret))
        try:migrate(directory,src,dest,secret);raise AssertionError("existing destination accepted")
        except FileExistsError:pass
