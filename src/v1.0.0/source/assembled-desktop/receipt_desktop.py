# SPDX-License-Identifier: Apache-2.0
"""Offline ECHO-R receipt inspection; public inputs only."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import queue
import subprocess
import native_process
import threading
import tkinter as tk
from tkinter import ttk,filedialog,messagebox

def review(directory,client,server,ledger):
    name="echo-receipt-review.exe" if os.name=="nt" else "echo-receipt-review"
    expected="c498169ba6c5215af6380a57937e99bde46c65275a08ee9eb59438a4e37f6998" if os.name=="nt" else "5b11116fc85f16da267fb572d9738a94c5a9558d605b75b86d9e81391495ff03"
    exe=Path(directory).resolve(strict=True)/name
    if exe.is_symlink() or not exe.is_file():raise ValueError("Missing verified reviewer")
    with exe.open("rb") as f:
        if hashlib.file_digest(f,"sha256").hexdigest()!=expected:raise ValueError("Reviewer hash mismatch")
    c,s,l=(Path(x).resolve(strict=True) for x in (client,server,ledger))
    if not c.is_file() or not s.is_file() or not l.is_dir():raise ValueError("Select both public pins and a ledger")
    proc=native_process.run([str(exe),"-ledger-v1","-pub",str(c),str(s),str(l)],stdin=subprocess.DEVNULL,capture_output=True,timeout=30)
    if proc.returncode:raise ValueError("Receipt review refused; inspect authenticated pins and ledger integrity")
    if len(proc.stdout)>1024*1024:raise ValueError("Review exceeds display limit")
    report=json.loads(proc.stdout)
    for k in ("agreement","incomplete","conflict","verified_signatures","verified_predecessor_links"):
        if type(report.get(k)) is not int or report[k]<0:raise ValueError("Invalid review result")
    return report

class Reviewer:
    def __init__(self,root,directory):
        self.root=root;self.directory=directory;self.results=queue.Queue();self.busy=False;self.closed=False
        root.title("EVA-GALAXY | Offline ECHO-R reviewer");root.geometry("760x520")
        frame=ttk.Frame(root,padding=18);frame.pack(fill="both",expand=True);frame.columnconfigure(1,weight=1);frame.rowconfigure(6,weight=1)
        ttk.Label(frame,text="ECHO-R receipt review",font=("TkDefaultFont",19,"bold")).grid(row=0,column=0,columnspan=3,sticky="w")
        ttk.Label(frame,text="Verify presented signed views using independently authenticated public keys.").grid(row=1,column=0,columnspan=3,sticky="w")
        self.values={k:tk.StringVar() for k in ("client","server","ledger")}
        self.fields=[]
        for row,k in enumerate(self.values,2):
            ttk.Label(frame,text=k.title()).grid(row=row,column=0,sticky="w")
            entry=ttk.Entry(frame,textvariable=self.values[k]);entry.grid(row=row,column=1,sticky="ew",padx=8,pady=4)
            button=ttk.Button(frame,text="Browse",command=lambda key=k:self.browse(key));button.grid(row=row,column=2)
            self.fields.extend((entry,button))
        self.button=ttk.Button(frame,text="Verify ledger",command=self.start);self.button.grid(row=5,column=0,columnspan=3,pady=8)
        self.output=tk.Text(frame,state="disabled",wrap="word");self.output.grid(row=6,column=0,columnspan=3,sticky="nsew")
        ttk.Label(frame,text="Agreement does not establish completeness, real-world attribution, fair exchange or remote processing.",wraplength=700).grid(row=7,column=0,columnspan=3,sticky="w")
        root.protocol("WM_DELETE_WINDOW",self.close);root.after(80,self.poll)
    def browse(self,key):
        v=filedialog.askdirectory() if key=="ledger" else filedialog.askopenfilename()
        if v:self.values[key].set(v)
    def start(self):
        if self.busy:return
        vals=[self.values[k].get() for k in ("client","server","ledger")]
        if not all(vals):messagebox.showerror("Review","Select both public pins and a ledger");return
        if not messagebox.askokcancel("Public pins","Confirm these are the independently authenticated client and server public pins."):return
        self.busy=True
        for w in self.fields+[self.button]:w.configure(state="disabled")
        def worker():
            try:self.results.put((True,review(self.directory,*vals)))
            except Exception as e:self.results.put((False,str(e)))
        threading.Thread(target=worker,daemon=True).start()
    def close(self):
        self.closed=True
        if not self.busy:self.root.destroy()
    def poll(self):
        try:
            ok,value=self.results.get_nowait();self.busy=False
            self.output.configure(state="normal");self.output.delete("1.0","end")
            self.output.insert("end",json.dumps(value,indent=2) if ok else value);self.output.configure(state="disabled")
            for w in self.fields+[self.button]:w.configure(state="normal")
        except queue.Empty:pass
        if self.closed and not self.busy:self.root.destroy();return
        self.root.after(80,self.poll)
def main():
    p=argparse.ArgumentParser();p.add_argument("--engine-dir",default=str(Path(__file__).resolve().parent/"bin"));p.add_argument("--smoke-test",action="store_true")
    a=p.parse_args();root=tk.Tk();Reviewer(root,a.engine_dir)
    if a.smoke_test:root.after(200,root.destroy)
    root.mainloop()
if __name__=="__main__":main()
