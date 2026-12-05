# SPDX-License-Identifier: Apache-2.0
"""GENESIS I desktop demonstrator. Python/Tk, no network UI service."""
import argparse
import queue
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from engine import Session, PROFILES, create_secret_file, separate_secret

class Desktop:
    def __init__(self,root,engine_dir=""):
        self.root=root;self.session=None;self.busy=False;self.exiting=False
        self.results=queue.Queue()
        self.closing=False
        self.authenticated=False
        root.title("EVA-GALAXY | GENESIS I · Experimental")
        root.geometry("870x690");root.minsize(720,580)
        self.values={key:tk.StringVar(value=value) for key,value in [
            ("engine",engine_dir),("identity",""),("peer",""),("secret",""),
            ("address","127.0.0.1:7443"),("profile","lock-s"),("ledger",""),("message","")]}
        self.consent=tk.BooleanVar(value=False)
        self.lan=tk.BooleanVar(value=False)
        self.status=tk.StringVar(value="Idle · select verified engine binaries")
        self.fields=[];self.actions=[]
        body=ttk.Frame(root,padding=18);body.pack(fill="both",expand=True)
        body.columnconfigure(1,weight=1);body.rowconfigure(11,weight=1)
        ttk.Label(body,text="EVA-GALAXY",font=("TkDefaultFont",22,"bold")).grid(row=0,column=0,columnspan=3,sticky="w")
        ttk.Label(body,text="GENESIS I · Graphical echo demonstrator · synthetic data only").grid(row=1,column=0,columnspan=3,sticky="w",pady=(0,12))
        for row,(key,label,kind) in enumerate([
            ("engine","Engine directory","dir"),("identity","Identity directory","dir"),
            ("peer","Authenticated peer public key","file"),("secret","Separate passphrase file","file"),
            ("ledger","New receipt directory","dir")],start=2):
            ttk.Label(body,text=label).grid(row=row,column=0,sticky="w",pady=4)
            entry=ttk.Entry(body,textvariable=self.values[key]);entry.grid(row=row,column=1,sticky="ew",padx=8)
            btn=ttk.Button(body,text="Browse",command=lambda k=key,t=kind:self.browse(k,t));btn.grid(row=row,column=2)
            self.fields.extend([entry,btn])
        opts=ttk.Frame(body);opts.grid(row=7,column=0,columnspan=3,sticky="ew",pady=8)
        ttk.Label(opts,text="Profile").pack(side="left")
        combo=ttk.Combobox(opts,values=PROFILES,textvariable=self.values["profile"],state="readonly",width=15)
        combo.pack(side="left",padx=8);self.combo=combo
        ttk.Label(opts,text="IPv4 address").pack(side="left")
        addr=ttk.Entry(opts,textvariable=self.values["address"],width=22);addr.pack(side="left",padx=8);self.fields.append(addr)
        ck=ttk.Checkbutton(body,text="Explicit ECHO-R consent (both endpoints must agree)",variable=self.consent)
        ck.grid(row=8,column=0,columnspan=2,sticky="w");self.fields.append(ck)
        lan=ttk.Checkbutton(body,text="Private LAN (opt-in)",variable=self.lan)
        lan.grid(row=8,column=2,sticky="w");self.fields.append(lan)
        bar=ttk.Frame(body);bar.grid(row=9,column=0,columnspan=3,sticky="ew",pady=10)
        for label,callback in [("Create identity",lambda:self.identity("keygen")),("Check identity",lambda:self.identity("identity-check")),("Listen",lambda:self.start("server")),("Connect",lambda:self.start("client"))]:
            b=ttk.Button(bar,text=label,command=callback);b.pack(side="left",padx=(0,6));self.actions.append(b)
        self.stop_button=ttk.Button(bar,text="Disconnect",command=self.stop,state="disabled");self.stop_button.pack(side="left")
        ttk.Label(body,textvariable=self.status,wraplength=800).grid(row=10,column=0,columnspan=3,sticky="w")
        self.log=tk.Text(body,height=10,wrap="word",state="disabled",font=("TkFixedFont",10))
        self.log.grid(row=11,column=0,columnspan=3,sticky="nsew",pady=8)
        self.input=ttk.Entry(body,textvariable=self.values["message"],state="disabled")
        self.input.grid(row=12,column=0,columnspan=2,sticky="ew",padx=(0,8));self.input.bind("<Return>",lambda _:self.send())
        self.send_button=ttk.Button(body,text="Send test message",state="disabled",command=self.send);self.send_button.grid(row=12,column=2)
        ttk.Label(body,text="Echo confirmation is not remote human delivery. Same-account signer isolation is unverified.",wraplength=800).grid(row=13,column=0,columnspan=3,sticky="w",pady=8)
        new=ttk.Button(body,text="New separate passphrase file",command=self.new_secret)
        new.grid(row=14,column=0,columnspan=3,sticky="w",pady=5);self.fields.append(new)
        root.protocol("WM_DELETE_WINDOW",self.close)
        root.after(60,self.poll)

    def browse(self,key,kind):
        if kind=="file":value=filedialog.askopenfilename()
        else:value=filedialog.askdirectory(mustexist=False)
        if value:self.values[key].set(value)
    def get(self,key):return self.values[key].get().strip()
    def append(self,value):
        self.log.configure(state="normal");self.log.insert("end",value+"\n")
        if int(self.log.index("end-1c").split(".")[0])>300:self.log.delete("1.0","50.0")
        self.log.see("end");self.log.configure(state="disabled")
    def state(self,busy):
        self.busy=busy
        for w in self.fields+self.actions:w.configure(state="disabled" if busy else "normal")
        self.combo.configure(state="disabled" if busy else "readonly")
        self.stop_button.configure(state="normal" if self.session and not self.closing else "disabled")
    def can_send(self,enabled):
        self.input.configure(state="normal" if enabled else "disabled")
        self.send_button.configure(state="normal" if enabled else "disabled")
    def new_secret(self):
        p=filedialog.asksaveasfilename(title="New passphrase file outside identity directory")
        if not p:return
        try:
            self.values["secret"].set(create_secret_file(self.get("identity"),p))
            self.append("Separate passphrase file created. Keep it separately protected; Windows ACLs require user configuration.")
        except (ValueError,OSError) as exc:messagebox.showerror("Passphrase file",str(exc))
    def secret_ok(self):
        try:separate_secret(self.get("identity"),self.get("secret"));return True
        except (ValueError,OSError) as exc:messagebox.showerror("Identity protection",str(exc));return False
    def identity(self,op):
        if self.busy:return
        args=(self.get("engine"),op,self.get("identity"),self.get("secret"))
        if not args[0] or not args[2]:messagebox.showerror("Identity","Select engine and identity directories");return
        if not self.secret_ok():return
        self.state(True);self.status.set("Identity operation running")
        def worker():
            try:self.results.put(("identity",Session(args[0]).operation(*args[1:])))
            except Exception as e:self.results.put(("error",str(e)))
        threading.Thread(target=worker,daemon=True).start()
    def start(self,role):
        if self.busy:return
        if not self.get("engine") or not self.get("identity") or not self.get("peer"):
            messagebox.showerror("Connection","Select engine, identity and authenticated peer file");return
        if not self.secret_ok():return
        if not messagebox.askokcancel("Peer authentication","Have you independently authenticated the selected peer public keys? Use disposable identities and synthetic data only."):return
        if self.lan.get() and not messagebox.askokcancel("Private network","Use only computers and networks you are authorised to test. The listener binds the selected address, not every interface. Use synthetic data and independently verified peer pins. Continue?"):return
        try:
            self.closing=False;self.authenticated=False
            self.session=Session(self.get("engine"))
            self.session.start(role,self.get("profile"),self.get("identity"),self.get("peer"),self.get("address"),self.get("secret"),self.consent.get(),self.get("ledger"),self.lan.get())
            self.state(True);self.status.set("Starting engine; authentication not yet established")
            self.can_send(role=="client")
        except Exception as e:
            self.session=None;self.state(False);messagebox.showerror("Start failed",str(e))
    def send(self):
        if not self.session or self.closing or self.exiting or self.send_button.instate(('disabled',)):return
        try:
            value=self.session.send(self.values["message"].get())
            self.values["message"].set("");self.can_send(False)
            self.append("PENDING: "+value);self.status.set("Awaiting authenticated echo")
        except Exception as e:messagebox.showerror("Send failed",str(e))
    def stop(self):
        if not self.session or self.closing:return
        self.closing=True
        self.can_send(False);self.stop_button.configure(state="disabled");self.status.set("Closing; completion not yet confirmed")
        session=self.session
        def worker():
            try:session.stop()
            except Exception:self.results.put(("stop-error","Engine stop failed"))
        threading.Thread(target=worker,daemon=True).start()
    def close(self):
        if self.session:
            self.exiting=True;self.stop()
        elif self.busy:
            self.exiting=True
        else:self.root.destroy()
    def finish_session(self,result):
        code,unresolved=result
        self.session=None;self.closing=False;self.state(False);self.can_send(False)
        self.status.set('Engine closed' if code==0 and not unresolved else 'Session ended; review unresolved input')
    def poll(self):
        try:
            while True:
                kind,value=self.results.get_nowait()
                self.append(value)
                if kind=="stop-error":
                    self.status.set("Stop failed; engine state uncertain")
                    self.closing=False
                    self.stop_button.configure(state='normal')
                else:
                    self.status.set("Identity operation complete" if kind=="identity" else "Identity operation failed")
                    self.state(False)
        except queue.Empty:pass
        s=self.session
        if s:
            try:
                while True:
                    kind,value=s.events.get_nowait()
                    if kind=="listen":self.status.set("Listening: "+value+" · no authenticated peer yet")
                    elif kind=="peer-pins":
                        self.append('Selected peer pins (not yet a connection proof): Ed25519 '+value[0]+'; ML-DSA '+value[1])
                    elif kind=="confirmed":
                        self.authenticated=True
                        self.append(f"CONFIRMED ECHO · epoch {value[0]}: {value[1]}")
                        self.status.set("Authenticated echo received")
                        if not self.exiting and not self.closing:self.can_send(True)
                    elif kind=="error":self.append(value);self.can_send(False)
                    elif kind=="exit":
                        code,unresolved=value
                        self.append(f"Engine exited ({code}); unresolved input: {unresolved}")
                        self.status.set("Engine closed" if code==0 and not unresolved else "Session ended; review unresolved input")
                        self.finish_session(value);break
            except queue.Empty:pass
        if self.session and self.session.terminal.is_set():
            self.finish_session(self.session.final)
        if self.exiting and not self.busy and self.session is None:self.root.destroy();return
        self.root.after(60,self.poll)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--engine-dir",default="")
    parser.add_argument("--smoke-test",action="store_true")
    args=parser.parse_args()
    root=tk.Tk();Desktop(root,args.engine_dir)
    if args.smoke_test:root.after(200,root.destroy)
    root.mainloop()
if __name__=="__main__":main()
