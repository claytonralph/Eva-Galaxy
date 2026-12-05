# SPDX-License-Identifier: Apache-2.0
"""GENESIS two-way desktop, experimental synthetic-data use only."""
import argparse
import math
import queue
import threading
import tkinter as tk
from tkinter import ttk,filedialog,messagebox
from pathlib import Path
from engine import Session,PROFILES,create_secret_file,separate_secret
from chat_adapter import Chat,file_message,save_file

NAVY="#112847"
OUTLINE="#5179a8"
BACKGROUND="#09182e"

def rounded_panel(parent,fill=NAVY):
    card=tk.Frame(parent,bg=BACKGROUND,bd=0,highlightthickness=0)
    art=tk.Canvas(card,bg=BACKGROUND,bd=0,highlightthickness=0)
    art.place(x=0,y=0,relwidth=1,relheight=1)
    art.tk.call("lower",art._w)
    def paint(event):
        w,h=event.width-1,event.height-1
        art.delete("all")
        r=min(11,w//2,h//2)
        if r<1:return
        art.create_polygon(r,1,w-r,1,w,1,w,r,w,h-r,w,h,w-r,h,r,h,1,h,1,h-r,1,r,1,1,fill=fill,outline=OUTLINE,width=1,smooth=True,splinesteps=18)
    art.bind("<Configure>",paint)
    return card

def glyph(parent,kind,size=25):
    c=tk.Canvas(parent,width=size,height=size,bg=NAVY,highlightthickness=0)
    z=size/26
    def line(*points):
        c.create_line(*(n*z for n in points),fill="#e5efff",width=1.7,capstyle="round",joinstyle="round")
    def oval(a,b,d,e):
        c.create_oval(a*z,b*z,d*z,e*z,outline="#e5efff",width=1.7)
    if kind=="person":
        oval(9,3,17,11);line(4,23,4,20,8,15,18,15,22,20,22,23,4,23)
    elif kind=="link":
        line(11,7,15,3,20,3,23,6,23,10,17,16,13,16)
        line(15,19,11,23,6,23,3,20,3,16,9,10,13,10);line(9,17,17,9)
    elif kind=="chat":
        oval(3,3,23,21);line(9,20,4,24,5,17)
    else:
        c.create_rectangle(6*z,3*z,23*z,23*z,outline="#e5efff",width=1.7)
        oval(11,6,17,12);line(9,18,11,15,17,15,19,18);line(3,7,7,7);line(3,13,7,13);line(3,19,7,19)
    return c

def configure_changed(widget,**options):
    """Avoid repeated native widget updates when the requested value is unchanged."""
    changed={}
    for key,value in options.items():
        current=widget.cget(key)
        if isinstance(value,(int,float)) and not isinstance(value,bool):
            try:equal=float(current)==value
            except (TypeError,ValueError):equal=False
        else:equal=str(current)==str(value)
        if not equal:changed[key]=value
    if changed:widget.configure(**changed)
    return bool(changed)

class Desktop:
    def __init__(self,root,engine_dir):
        self.root=root;self.chat=None;self.busy=False;self.closing=False;self.exiting=False
        self.file=None;self.results=queue.Queue()
        self.save_dialog_active=False
        root.title("EVA-GALAXY | GENESIS · Experimental chat")
        root.geometry("850x700");root.minsize(740,590)
        self.vars={k:tk.StringVar(master=root,value=v) for k,v in (("engine",engine_dir),("identity",""),("peer",""),("secret",""),("address","127.0.0.1:7443"),("profile","lock-s"),("message",""))}
        self.lan=tk.BooleanVar(master=root,value=False)
        self.status=tk.StringVar(master=root,value="Idle")
        self.display_status=tk.StringVar(master=root,value="Not connected yet")
        self.status.trace_add("write",lambda *_:self.refresh_status())
        body=ttk.Frame(root,padding=(10,6));body.pack(fill="both",expand=True)
        body.columnconfigure(0,weight=1);body.rowconfigure(3,weight=1,minsize=220)
        self.body=body
        header=ttk.Frame(body);header.grid(row=0,column=0,sticky="ew",pady=(0,4))
        logo=tk.Canvas(header,width=54,height=38,background="#09162c",highlightthickness=0)
        logo.pack(side="left",padx=(0,7))
        for radius,colour,width in ((24,"#153d86",5),(20,"#2265bd",4),(15,"#4ca8fa",3),(10,"#a0e7ff",2)):
            pts=[]
            for k in range(73):
                a=k*math.pi/36
                x=radius*math.cos(a);y=radius*.39*math.sin(a)
                pts.extend((27+x*.90+y*.43,19-x*.43+y*.90))
            logo.create_line(*pts,fill=colour,width=width,smooth=True)
        logo.create_oval(24,16,30,22,fill="#ffffff",outline="")
        ttk.Label(header,text="EVA-GALAXY",font=("TkDefaultFont",22,"bold")).pack(side="left")
        tk.Frame(header,width=1,height=25,bg="#7891ad").pack(side="left",padx=14)
        ttk.Label(header,text="Private chat and file sharing",style="Header.TLabel").pack(side="left")
        self.settings_button=ttk.Button(header,text="Settings",command=self.toggle_settings);self.settings_button.pack(side="right")
        ttk.Button(header,text="Help",command=self.show_help).pack(side="right",padx=8)
        self.fields=[]
        profile=self.section(body,1,"Set up your profile","Create or open your profile. Keep the passphrase file separate.")
        self.field(profile,1,"identity","Profile folder","Choose your profile folder.")
        self.field(profile,3,"secret","Passphrase file (required)","Keep separately protected.")
        self.field(profile,5,"peer","Contact identity file","Verify with your contact.")
        bar=ttk.Frame(profile,style="Panel.TFrame");bar.grid(row=7,column=0,columnspan=3,sticky="ew",pady=(4,0))
        self.profile_tools=ttk.Frame(profile,style="Panel.TFrame");self.profile_tools.grid(row=8,column=0,columnspan=3,sticky="ew",pady=(3,0))
        self.actions={}
        for key,label,fn in (("Create identity","Create profile",lambda:self.identity("keygen")),("Check identity","Check profile",lambda:self.identity("identity-check"))):
            b=ttk.Button(bar,text=label,command=fn,style="Primary.TButton" if key=="Create identity" else "TButton");b.pack(side="right",padx=(6,0));self.actions[key]=b
        self.new_secret_button=ttk.Button(self.profile_tools,text="Create passphrase file",command=self.new_secret);self.new_secret_button.pack(side="left");self.fields.append(self.new_secret_button)
        connect=self.section(body,2,"Connect with someone","Choose how to connect. Confirm your contact before chatting.")
        self.connection_panel=connect
        opts=ttk.Frame(connect,style="Panel.TFrame");opts.grid(row=1,column=0,columnspan=3,sticky="ew",pady=2)
        ttk.Label(opts,text="Security mode",style="Panel.TLabel").pack(side="left")
        self.mode_display=tk.StringVar(master=root,value="Standard (LOCK-S)")
        self.profile=ttk.Combobox(opts,values=("Standard (LOCK-S)","APEX (LOCK-S-APEX)"),textvariable=self.mode_display,state="readonly",width=19);self.profile.pack(side="left",padx=6)
        self.profile.bind("<<ComboboxSelected>>",lambda _:self.vars["profile"].set("lock-s-apex" if self.mode_display.get().startswith("APEX") else "lock-s"))
        self.vars["profile"].trace_add("write",lambda *_:self.mode_display.set("APEX (LOCK-S-APEX)" if self.val("profile")=="lock-s-apex" else "Standard (LOCK-S)"))
        ttk.Label(opts,text="Address",style="Panel.TLabel").pack(side="left",padx=(5,0))
        e=ttk.Entry(opts,textvariable=self.vars["address"],width=15);e.pack(side="left",padx=6);self.fields.append(e)
        network=ttk.Frame(connect,style="Panel.TFrame");network.grid(row=2,column=0,columnspan=3,sticky="ew")
        check=ttk.Checkbutton(network,text="Allow private LAN / VPN",variable=self.lan,style="Panel.TCheckbutton");check.pack(side="left");self.fields.append(check)
        self.network_hint=tk.StringVar(master=root,value="This computer only. Enable private LAN / VPN for an authorised network.")
        self.lan.trace_add("write",lambda *_:self.network_hint.set("Private LAN or managed VPN allowed. No built-in public relay." if self.lan.get() else "This computer only. Enable private LAN / VPN for an authorised network."))
        ttk.Label(network,textvariable=self.network_hint,style="PanelMuted.TLabel",wraplength=360).pack(side="left",padx=6)
        bar=ttk.Frame(connect,style="Panel.TFrame");bar.grid(row=5,column=0,columnspan=3,sticky="ew",pady=(2,0))
        for key,label,role in (("Listen","Wait for connection","server"),("Connect","Join chat","client")):
            b=ttk.Button(bar,text=label,command=lambda r=role:self.start(r),style="Primary.TButton" if role=="client" else "TButton");b.pack(side="left",padx=(0,6));self.actions[key]=b
        self.disconnect=ttk.Button(bar,text="End chat",command=self.stop,state="disabled");self.disconnect.pack(side="left")
        chat=self.section(body,3,"Chat and share files","Exchange messages and files after your contact is authenticated.")
        chat.rowconfigure(2,weight=1,minsize=64);self.chat_panel=chat
        statusbar=ttk.Frame(chat,style="Panel.TFrame");statusbar.grid(row=1,column=0,columnspan=3,sticky="ew",pady=(0,5))
        ttk.Label(statusbar,textvariable=self.display_status,style="Status.TLabel",wraplength=300).pack(side="left")
        ttk.Label(statusbar,text="Verify your contact before exchanging messages.",style="PanelMuted.TLabel",wraplength=210).pack(side="left",padx=8)
        transcript=tk.Frame(chat,bg="#0b203d",highlightbackground=OUTLINE,highlightcolor=OUTLINE,highlightthickness=1,bd=0);transcript.grid(row=2,column=0,columnspan=3,sticky="nsew")
        transcript.columnconfigure(0,weight=1);transcript.rowconfigure(0,weight=1)
        self.log=tk.Text(transcript,state="disabled",wrap="word",height=4,width=38)
        self.log.grid(row=0,column=0,sticky="nsew")
        scroll=ttk.Scrollbar(transcript,orient="vertical",command=self.log.yview,style="Chat.Vertical.TScrollbar");scroll.grid(row=0,column=1,sticky="ns")
        self.log.configure(yscrollcommand=scroll.set)
        self.input=ttk.Entry(chat,textvariable=self.vars["message"],state="disabled");self.input.grid(row=3,column=0,columnspan=2,sticky="ew",pady=(3,0))
        self.send_button=ttk.Button(chat,text="Send",command=self.send,state="disabled",style="Primary.TButton");self.send_button.grid(row=3,column=2,sticky="ew",padx=(6,0),pady=(3,0))
        self.input.bind("<Return>",lambda _:self.send())
        files=ttk.Frame(chat,style="Panel.TFrame");files.grid(row=4,column=0,columnspan=3,sticky="ew",pady=(3,0))
        self.file_button=ttk.Button(files,text="Send file",command=self.send_file,state="disabled");self.file_button.pack(side="left")
        ttk.Label(files,text="Up to 8 MiB",style="PanelMuted.TLabel").pack(side="left",padx=6)
        self.save_button=ttk.Button(files,text="Save received file",command=self.save,state="disabled");self.save_button.pack(side="left",padx=4)
        self.discard_button=ttk.Button(files,text="Discard received file",command=self.discard,state="disabled");self.discard_button.pack(side="left",padx=4)
        self.contacts_panel=self.section(body,4,"Saved contacts","Public contacts only. List is not encrypted.")
        self.settings_panel=self.section(body,5,"Advanced settings","The installed engine is selected automatically. Change only for authorised testing.")
        self.field(self.settings_panel,1,"engine","Engine folder","The application verifies the selected engine package.")
        self.settings_panel.grid_remove()
        footer=ttk.Frame(body);footer.grid(row=6,column=0,sticky="ew",pady=(2,0))
        ttk.Label(footer,text="Experimental prototype  |  Synthetic data only  |  Guided C2",style="Muted.TLabel").pack(side="left")
        ttk.Button(footer,text="Learn more",command=self.show_help).pack(side="right")
        self.poll_token=None
        self.ui_destroyed=False
        root.protocol("WM_DELETE_WINDOW",self.close)
        self.schedule_poll()
    def section(self,parent,row,title,description):
        if row in (1,2,3,4):
            card=rounded_panel(parent)
            card.grid(row=row,column=0,sticky="nsew",pady=(0,7))
            card.columnconfigure(2,weight=1);card.rowconfigure(0,weight=1)
            rail=tk.Frame(card,bg=NAVY,width=242)
            rail.grid(row=0,column=0,sticky="ns",padx=(11,8),pady=9)
            rail.grid_propagate(False);rail.columnconfigure(2,weight=1)
            if row!=4:
                badge=tk.Canvas(rail,width=28,height=28,bg=NAVY,highlightthickness=0)
                badge.grid(row=0,column=0,sticky="nw",padx=(0,7))
                badge.create_oval(1,1,27,27,fill="#2179e9",outline="")
                badge.create_text(14,14,text=str(row),fill="white",font=("TkDefaultFont",11,"bold"))
            icon=glyph(rail,{1:"person",2:"link",3:"chat",4:"contacts"}[row])
            icon.grid(row=0,column=1,sticky="nw",padx=(0,7))
            title_label=ttk.Label(rail,text=title,style="Section.TLabel",wraplength=172)
            title_label.grid(row=0,column=2,sticky="nw")
            desc_label=ttk.Label(rail,text=description,style="Rail.TLabel",wraplength=216)
            desc_label.grid(row=1,column=1,columnspan=2,sticky="nw",pady=(6,0))
            # Keep the rail width independent of its containing card.
            # A Configure callback that changes requested geometry can
            # feed back into Tk's layout negotiation on some platforms.
            # The existing 242-pixel rail remains; the content column expands.
            tk.Frame(card,width=1,bg="#35577e").grid(row=0,column=1,sticky="ns",pady=10)
            panel=ttk.Frame(card,padding=(7,4),style="Panel.TFrame")
            panel.grid(row=0,column=2,sticky="nsew",padx=(2,9),pady=5)
            panel.columnconfigure(1,weight=1)
            if row!=4:
                if not hasattr(self,"design_cards"):self.design_cards=[]
                self.design_cards.append((card,rail,panel))
            else:
                self.contacts_card=(card,rail,panel)
            return panel
        panel=ttk.Frame(parent,padding=(10,4),style="Panel.TFrame")
        panel.grid(row=row,column=0,sticky="nsew",pady=(0,4))
        panel.columnconfigure(1,weight=1)
        heading=ttk.Frame(panel,style="Panel.TFrame");heading.grid(row=0,column=0,columnspan=3,sticky="ew",pady=(0,2))
        ttk.Label(heading,text=title,style="Section.TLabel").pack(side="left")
        ttk.Label(heading,text=description,style="PanelMuted.TLabel",wraplength=500).pack(side="left",fill="x",expand=True,padx=10)
        return panel
    def field(self,panel,row,key,label,hint):
        label_box=ttk.Frame(panel,style="Panel.TFrame");label_box.grid(row=row,column=0,sticky="w",padx=(0,8),pady=1)
        ttk.Label(label_box,text=label,style="Panel.TLabel").pack(anchor="w")
        ttk.Label(label_box,text=hint,style="PanelMuted.TLabel",wraplength=170).pack(anchor="w")
        entry=ttk.Entry(panel,textvariable=self.vars[key]);entry.grid(row=row,column=1,sticky="ew")
        button=ttk.Button(panel,text="Browse...",command=lambda:self.browse(key));button.grid(row=row,column=2,padx=(6,0),sticky="ew")
        self.fields.extend((entry,button))
    def toggle_settings(self):
        if self.settings_panel.winfo_manager():self.settings_panel.grid_remove()
        else:self.settings_panel.grid()
    def show_help(self):
        messagebox.showinfo("Getting started","1. Choose your profile folder and a separate protected passphrase file. Create a profile or check an existing one.\n\n2. Exchange public identity files and verify fingerprints independently. Enter the connection address and select the same security mode on both computers. One person waits; the other joins. Private LAN or a separately managed VPN is opt-in.\n\n3. Send messages or files after authentication. A delivery acknowledgement means the other application received the record, not that the person read or saved it. Cancelling cannot recall data.\n\nThis experimental build is for synthetic data only. A separately managed private VPN can carry traffic over the internet; no built-in public relay. ECHO-R is separate from chat.",parent=self.root)
    def refresh_status(self):
        s=self.status.get()
        if s=="Idle":label="Not connected yet"
        elif s.startswith("Listening: "):label="Waiting for connection at "+s.split()[1]+" (not authenticated)"
        elif s=="Authenticated application session":label="Connected | Contact authenticated"
        elif s.startswith("Starting"):label="Connecting and checking contact identity..."
        elif s.startswith("Closing"):label="Ending chat | Delivery may be unresolved"
        elif s.startswith("Session ended"):label="Chat ended"+(" | Delivery unresolved" if "unresolved" in s else "")
        elif s=="Identity operation complete":label="Profile operation complete"
        elif s=="Identity operation failed":label="Profile operation failed"
        else:label=s
        self.display_status.set(label)
    def schedule_poll(self):
        if not self.ui_destroyed and self.poll_token is None:
            self.poll_token=self.root.after(50,self.poll)
    def cancel_poll(self):
        # Cancel only our own callback, through the widget that registered it.
        token=self.poll_token
        self.poll_token=None
        if token is not None:self.root.after_cancel(token)
    def destroy_ui(self):
        if self.ui_destroyed:return
        self.ui_destroyed=True
        self.cancel_poll()
        self.root.destroy()
    def val(self,k):return self.vars[k].get().strip()
    def browse(self,k):
        v=filedialog.askdirectory(mustexist=False) if k in ("engine","identity") else filedialog.askopenfilename()
        if v:self.vars[k].set(v)
    def append(self,s):
        self.log.configure(state="normal");self.log.insert("end",s+"\n")
        if int(self.log.index("end-1c").split(".")[0])>300:self.log.delete("1.0","50.0")
        self.log.see("end");self.log.configure(state="disabled")
    def controls(self):
        for w in self.fields+list(self.actions.values()):
            configure_changed(w,state="disabled" if self.busy else "normal")
        configure_changed(self.profile,state="disabled" if self.busy else "readonly")
        active=self.chat is not None and not self.closing and not self.exiting and not self.chat.terminal.is_set()
        configure_changed(self.disconnect,state="normal" if active else "disabled")
        can=active and self.chat.ready and not self.chat.pending and not self.chat.failed and not getattr(self,"awaiting_ack",False)
        for w in (self.input,self.send_button,self.file_button):
            configure_changed(w,state="normal" if can else "disabled")
        for w in (self.save_button,self.discard_button):
            configure_changed(w,state="normal" if self.file is not None and not self.save_dialog_active and not self.exiting else "disabled")
    def new_secret(self):
        p=filedialog.asksaveasfilename(title="New passphrase file outside identity directory")
        if not p:return
        try:
            self.vars["secret"].set(create_secret_file(self.val("identity"),p))
            self.append("Separate passphrase file created. Keep it separately protected; Windows ACLs require user configuration.")
        except (ValueError,OSError) as exc:messagebox.showerror("Passphrase file",str(exc))
    def secret_ok(self):
        try:separate_secret(self.val("identity"),self.val("secret"));return True
        except (ValueError,OSError) as exc:messagebox.showerror("Identity protection",str(exc));return False
    def identity(self,op):
        if self.busy:return
        if not self.val("engine") or not self.val("identity"):messagebox.showerror("Identity","Choose your profile folder");return
        if not self.secret_ok():return
        args=(self.val("engine"),self.val("identity"),self.val("secret"))
        self.busy=True;self.controls()
        def worker():
            try:self.results.put(("identity",Session(args[0]).operation(op,args[1],args[2])))
            except Exception:self.results.put(("error","Identity operation failed"))
        threading.Thread(target=worker,daemon=True).start()
    def start(self,role):
        if self.busy:return
        if self.file is not None:
            messagebox.showerror("Attachment","Save or discard the previous unsaved attachment before starting another session")
            return
        if not all(self.val(k) for k in ("engine","identity","peer")):messagebox.showerror("Connection","Choose your profile folder and the contact identity file");return
        if not self.secret_ok():return
        if not messagebox.askokcancel("Authorised testing","Confirm that you verified this contact independently and that this session is authorised synthetic-data testing."):return
        try:
            c=Chat(self.val("engine"));c.start(role,self.val("profile"),self.val("identity"),self.val("peer"),self.val("address"),self.val("secret"),self.lan.get())
            self.chat=c;self.busy=True;self.closing=False;self.append("NEW SESSION · "+role+" · "+self.val("profile"));self.status.set("Starting; authentication not yet established");self.controls()
        except Exception as e:messagebox.showerror("Start failed",str(e))
    def send(self):
        if self.send_button.instate(("disabled",)):return
        try:
            s=self.vars["message"].get();self.chat.text(s);self.vars["message"].set("");self.append("SUBMITTED: "+s);self.controls()
        except Exception as e:messagebox.showerror("Send failed",str(e))
    def send_file(self):
        if self.file_button.instate(("disabled",)):return
        p=filedialog.askopenfilename()
        if not p:return
        try:
            f=file_message(p);self.chat.send(f);self.append("SUBMITTED FILE: "+f["name"]);self.controls()
        except Exception as e:messagebox.showerror("File failed",str(e))
    def save(self):
        if self.file is None or self.save_dialog_active or self.exiting or self.ui_destroyed:return
        selected=self.file
        name,data=selected
        self.save_dialog_active=True
        self.controls()
        try:
            p=filedialog.asksaveasfilename(initialfile=name,parent=self.root)
            if not p or self.exiting or self.ui_destroyed or self.file is not selected:return
            save_file(p,data)
            self.append("Saved received sample: "+name)
            self.file=None
        except (OSError,ValueError) as e:
            if not self.ui_destroyed and not self.exiting:messagebox.showerror("Save failed",str(e))
        finally:
            self.save_dialog_active=False
            if not self.ui_destroyed:self.controls()
    def discard(self):
        if self.save_dialog_active or self.exiting or self.ui_destroyed:return
        self.file=None;self.controls()
    def stop(self):
        if self.chat is None or self.closing:return
        self.closing=True;self.status.set("Closing; unresolved data may remain");self.controls();c=self.chat
        def worker():
            try:c.stop()
            except Exception:self.results.put(("stop-error","Stop failed"))
        threading.Thread(target=worker,daemon=True).start()
    def close(self):
        self.exiting=True
        if self.chat:self.stop()
        elif not self.busy:self.destroy_ui()
    def poll(self):
        self.poll_token=None
        if self.ui_destroyed:return
        try:
            while True:
                kind,s=self.results.get_nowait();self.append(s)
                if kind=="stop-error":self.closing=False
                else:self.busy=False;self.status.set("Identity operation complete" if kind=="identity" else "Identity operation failed")
        except queue.Empty:pass
        c=self.chat
        if c:
            try:
                while True:
                    e=c.events.get_nowait();kind=e["event"]
                    if kind=="listen":self.status.set("Listening: "+e["text"]+" · not authenticated")
                    elif kind=="ready":self.status.set("Authenticated application session")
                    elif kind=="text":self.append(f"RECEIVED · epoch {e['epoch']}: "+e["text"])
                    elif kind=="file":
                        if self.file is not None:
                            self.append("New file not retained: save or discard the existing attachment first")
                        else:
                            self.file=(e["name"],e["data"]);self.append(f"RECEIVED FILE · epoch {e['epoch']}: {e['name']} ({len(e['data'])} bytes; not saved)")
                    elif kind=="file-not-retained":
                        self.append("New file not retained: another completed attachment was queued")
                    elif kind=="ack":self.append(f"PEER BRIDGE ACK · message {e['id']} · epoch {e['epoch']}")
                    elif kind in ("local-close","peer-closed"):self.append(kind+": "+str(e.get("status",{})))
                    elif kind=="error":self.append(e["text"])
            except queue.Empty:pass
            # Terminal is published after the reader has finished. If its
            # final ACK/file arrived after our drain, handle it next poll.
            if c.terminal.is_set() and c.events.empty():
                code,unresolved=c.final;self.chat=None;self.busy=False;self.closing=False
                self.status.set("Session ended; unresolved input" if unresolved or code else "Session ended")
        self.controls()
        if self.exiting and not self.busy and self.chat is None:self.destroy_ui();return
        self.schedule_poll()

def main():
    p=argparse.ArgumentParser();p.add_argument("--engine-dir",default=str(Path(__file__).resolve().parent/"bin"));p.add_argument("--smoke-test",action="store_true")
    a=p.parse_args();root=tk.Tk();ui=Desktop(root,a.engine_dir)
    if a.smoke_test:root.after(200,ui.close)
    root.mainloop()
if __name__=="__main__":main()
