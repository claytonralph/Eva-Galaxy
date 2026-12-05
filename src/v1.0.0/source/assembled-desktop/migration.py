# SPDX-License-Identifier: Apache-2.0
"""Offline, non-destructive migration of an explicitly selected legacy identity."""
import os
from pathlib import Path
import queue
import threading
import tkinter as tk
from tkinter import ttk,filedialog,messagebox
from engine import Session,separate_secret
from contacts import pin_file_digest
from private_secret import create_secret_file
import native_process

def _nested(a,b):
    try:return os.path.commonpath([os.path.normcase(str(a)),os.path.normcase(str(b))])==os.path.normcase(str(a))
    except ValueError:return False

def migrate(engine_dir,source,destination,new_secret):
    if not all((source,destination,new_secret)):raise ValueError("Select source, new directory and separate secret")
    src=Path(source).resolve(strict=True)
    dest=Path(destination).resolve(strict=False)
    if not src.is_dir():raise ValueError("Select the old identity directory")
    if dest.exists():raise FileExistsError("Choose a new destination directory")
    if not dest.parent.is_dir() or _nested(src,dest) or _nested(dest,src):
        raise ValueError("Destination must be distinct from the original identity tree")
    for n in ("identity.key","identity.pub","storage.key"):
        p=src/n
        if p.is_symlink() or not p.is_file():raise ValueError("Expected a legacy co-located identity with regular files")
    secret=separate_secret(dest,new_secret)
    separate_secret(src,secret)
    _,old_pin=pin_file_digest(src/"identity.pub")
    session=Session(engine_dir)
    result=native_process.run([session.app,"rewrap","-dir",str(src),"-out",str(dest),"-new-passphrase-file",str(secret),"-signer",session.signer],stdin=native_process.subprocess.DEVNULL,capture_output=True,timeout=40)
    if result.returncode:raise RuntimeError("Native migration refused. Original retained; inspect any newly created destination.")
    _,new_pin=pin_file_digest(dest/"identity.pub")
    if old_pin!=new_pin or (dest/"storage.key").exists():
        raise RuntimeError("Destination verification failed; do not use this copy")
    session.operation("identity-check",dest,str(secret))
    return new_pin

class Migration:
    def __init__(self,root,engine_dir):
        self.root=root;self.directory=engine_dir;self.busy=False;self.results=queue.Queue()
        root.title("EVA-GALAXY | Legacy identity migration");root.geometry("820x460")
        frame=ttk.Frame(root,padding=18);frame.pack(fill="both",expand=True);frame.columnconfigure(1,weight=1)
        ttk.Label(frame,text="Migrate legacy identity",font=("TkDefaultFont",18,"bold")).grid(row=0,column=0,columnspan=3,sticky="w")
        ttk.Label(frame,text="Stop all sessions first. Create a new encrypted copy with the same public identity. The old copy is retained.",wraplength=760).grid(row=1,column=0,columnspan=3,sticky="w",pady=10)
        self.vars={k:tk.StringVar() for k in ("source","destination","secret")}
        self.controls=[]
        for row,(k,label) in enumerate((("source","Old identity directory"),("destination","New identity directory"),("secret","Separate passphrase file")),2):
            ttk.Label(frame,text=label).grid(row=row,column=0,sticky="w")
            e=ttk.Entry(frame,textvariable=self.vars[k]);e.grid(row=row,column=1,sticky="ew",padx=8,pady=6)
            b=ttk.Button(frame,text="Browse",command=lambda key=k:self.browse(key));b.grid(row=row,column=2)
            self.controls.extend([e,b])
        b=ttk.Button(frame,text="Create new separate passphrase file",command=self.new_secret);b.grid(row=5,column=0,columnspan=3,sticky="w",pady=6);self.controls.append(b)
        self.run_button=ttk.Button(frame,text="Create verified encrypted copy",command=self.start);self.run_button.grid(row=6,column=0,columnspan=3,pady=12);self.controls.append(self.run_button)
        self.status=tk.StringVar(value="No migration performed")
        ttk.Label(frame,textvariable=self.status,wraplength=760).grid(row=7,column=0,columnspan=3,sticky="w")
        ttk.Label(frame,text="This does not revoke the old key or repair prior compromise. Protect the original and its backups. If exposure is suspected, create a fresh identity and independently exchange new public pins.",wraplength=760).grid(row=8,column=0,columnspan=3,sticky="w",pady=10)
        root.protocol("WM_DELETE_WINDOW",self.close);root.after(80,self.poll)
    def browse(self,k):
        p=filedialog.askopenfilename() if k=="secret" else filedialog.askdirectory(mustexist=k=="source")
        if p:self.vars[k].set(p)
    def new_secret(self):
        p=filedialog.asksaveasfilename(title="New passphrase file outside both identity directories")
        if not p:return
        try:
            separate_secret(self.vars["source"].get(),p,new=True)
            value=create_secret_file(self.vars["destination"].get(),p)
            self.vars["secret"].set(value)
        except (ValueError,OSError) as exc:messagebox.showerror("Secret file",str(exc))
    def start(self):
        if self.busy:return
        if not messagebox.askokcancel("Confirm offline migration","Have you stopped all sessions using this identity? The old encrypted copy and old unlock key will remain. This is not key rotation."):return
        values=tuple(self.vars[k].get() for k in ("source","destination","secret"))
        self.busy=True
        for w in self.controls:w.configure(state="disabled")
        self.status.set("Creating and verifying new encrypted copy")
        def worker():
            try:self.results.put((True,migrate(self.directory,*values)))
            except Exception as exc:self.results.put((False,str(exc)))
        threading.Thread(target=worker,daemon=True).start()
    def close(self):
        if self.busy:
            messagebox.showinfo("Migration","Wait for the local operation to finish before closing this window.")
        else:self.root.destroy()
    def poll(self):
        try:
            ok,value=self.results.get_nowait();self.busy=False
            self.status.set(("Verified new copy. Public file SHA-256: "+value) if ok else ("Migration refused: "+value))
            for w in self.controls:w.configure(state="normal")
        except queue.Empty:pass
        self.root.after(80,self.poll)
