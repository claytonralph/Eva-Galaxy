# SPDX-License-Identifier: Apache-2.0
import hashlib
import os
from pathlib import Path
import tkinter as tk
from tkinter import ttk,simpledialog,messagebox,filedialog
from contacts import Contacts,pin_file_digest,local_path
from chat_desktop import Desktop,configure_changed
from chat_adapter import file_message

BG="#09182e"
PANEL="#112847"
FIELD="#1c3a60"
FG="#e5eaf3"
MUTED="#a6b5cc"
ACCENT="#6cbaff"

def install_rounded_elements(root,style):
    # Nine-slice images preserve rounded outlines across variable widget sizes.
    # Native ttk still supplies keyboard focus, commands, text and disabled state.
    owner=root._root()
    if hasattr(owner,"_eva_rounded_images"):return
    images=[]
    def surface(top,bottom,edge,r=7):
        size=20
        im=tk.PhotoImage(master=owner,width=size,height=size)
        def rgb(s):return tuple(int(s[i:i+2],16) for i in (1,3,5))
        a,b=rgb(top),rgb(bottom)
        for y in range(size):
            for x in range(size):
                cx=min(max(x,r),size-1-r);cy=min(max(y,r),size-1-r)
                distance=((x-cx)**2+(y-cy)**2)**.5
                if distance>r:continue
                boundary=distance>=r-1 or x==0 or x==size-1 or y==0 or y==size-1
                shade=edge if boundary else "#"+"".join(f"{round(v+(w-v)*y/(size-1)):02x}" for v,w in zip(a,b))
                im.put(shade,to=(x,y))
        images.append(im);return im
    for name,palette in (("EvaOutline",("#203c60","#152d4c","#7d9dbf")),("EvaPrimary",("#248dff","#0d56ce","#79bcff"))):
        normal=surface(*palette)
        hover=surface("#31577e","#1c416a","#a6d0ff") if name=="EvaOutline" else surface("#45a4ff","#1d70e4","#b5e2ff")
        pressed=surface("#123058","#122948","#78b0ea")
        disabled=surface("#1c314e","#172b45","#4b6583")
        element=name+".border"
        style.element_create(element,"image",normal,("disabled",disabled),("pressed",pressed),("active",hover),border=7,sticky="nsew")
        layout=[(element,{"sticky":"nsew","children":[("Button.padding",{"sticky":"nsew","children":[("Button.focus",{"sticky":"nsew","children":[("Button.label",{"sticky":"nsew"})]})]})]})]
        style.layout("TButton" if name=="EvaOutline" else "Primary.TButton",layout)
    owner._eva_rounded_images=images

def apply_theme(root):
    root.configure(background=BG)
    style=ttk.Style(root);style.theme_use("clam")
    style.configure(".",background=BG,foreground=FG,font=("TkDefaultFont",10))
    style.configure("TFrame",background=BG)
    style.configure("TLabel",background=BG,foreground=FG)
    style.configure("TButton",background=PANEL,foreground=FG,padding=(6,1),width=0,bordercolor=FIELD)
    style.map("TButton",background=[("active",FIELD),("disabled",BG)],foreground=[("disabled","#768397")])
    style.configure("TEntry",fieldbackground=FIELD,foreground=FG,insertcolor=FG,padding=3)
    style.map("TEntry",fieldbackground=[("disabled",PANEL)],foreground=[("disabled",MUTED)])
    style.configure("TCombobox",fieldbackground=FIELD,background=PANEL,foreground=FG,arrowcolor=ACCENT,padding=3)
    style.map("TCombobox",fieldbackground=[("readonly",FIELD),("disabled",PANEL)],foreground=[("disabled",MUTED)])
    style.configure("TCheckbutton",background=BG,foreground=FG)
    style.configure("Panel.TFrame",background=PANEL)
    style.configure("Panel.TLabel",background=PANEL,foreground=FG)
    style.configure("PanelMuted.TLabel",background=PANEL,foreground=MUTED,font=("TkDefaultFont",9))
    style.configure("Muted.TLabel",foreground=MUTED)
    style.configure("Section.TLabel",background=PANEL,foreground=FG,font=("TkDefaultFont",12,"bold"))
    style.configure("Header.TLabel",background=BG,foreground=FG,font=("TkDefaultFont",11))
    style.configure("Rail.TLabel",background=PANEL,foreground=FG,font=("TkDefaultFont",10))
    style.configure("Status.TLabel",background=FIELD,foreground=FG,padding=(6,2))
    style.configure("Panel.TCheckbutton",background=PANEL,foreground=FG)
    style.map("Panel.TCheckbutton",background=[("active",PANEL)])
    style.configure("Primary.TButton",background="#1769cf",foreground="#ffffff",bordercolor="#4499ff")
    style.map("Primary.TButton",background=[("disabled",PANEL),("active","#227ee6")],foreground=[("disabled","#8495ad")])
    style.configure("Horizontal.TProgressbar",background="#338ff4",troughcolor=FIELD,bordercolor=PANEL)
    style.configure("Chat.Vertical.TScrollbar",background="#385577",troughcolor="#0b203d",bordercolor="#0b203d",arrowcolor="#9bb6d8",width=13)
    install_rounded_elements(root,style)
    root.option_add("*TCombobox*Listbox.background",FIELD)
    root.option_add("*TCombobox*Listbox.foreground",FG)

def export_public_identity(identity,destination,expected_digest=None):
    """Copy the validated public identity bytes only; never overwrite a file."""
    folder=local_path(identity)
    source=folder/"identity.pub"
    if source.is_symlink():raise ValueError("Choose a profile with a regular public identity file")
    path,digest=pin_file_digest(source)
    if expected_digest is not None and digest!=expected_digest:raise ValueError("Public identity changed; start again")
    with path.open("rb") as f:data=f.read(8193)
    if len(data)>8192 or hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError("Public identity changed; check your profile and try again")
    dest=local_path(destination)
    fd=os.open(dest,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"wb") as f:
        f.write(data);f.flush();os.fsync(f.fileno())
    return digest

class Ascendant(Desktop):
    def __init__(self,root,engine_dir):
        apply_theme(root)
        super().__init__(root,engine_dir)
        self.contacts=Contacts()
        self.chosen=tk.StringVar(master=root,value="")
        self.selected_contact=None
        self.last_role=None
        self.last_connection=None
        self.awaiting_ack=False
        self.progress_running=False
        self.file_total=0
        self.file_acknowledged=0
        self.file_button.configure(text="Send file")
        self.share_button=ttk.Button(self.profile_tools,text="Share my public identity",command=self.share_identity)
        self.share_button.pack(side="left",padx=6);self.fields.append(self.share_button)
        root.title("EVA-GALAXY | ASCENDANT · Guided C2 · Experimental")
        root.minsize(940,740)
        root.geometry(f"{min(1120,max(940,root.winfo_screenwidth()-24))}x{min(860,max(740,root.winfo_screenheight()-64))}")
        self.log.configure(background="#0b203d",foreground=FG,insertbackground=ACCENT,selectbackground="#365679",relief="flat",padx=8,pady=4)
        self.log.tag_configure("incoming",foreground=ACCENT)
        self.log.tag_configure("ack",foreground="#9fd0a9")
        self.log.tag_configure("submitted",foreground="#edc589")
        self.log.tag_configure("notice",foreground=MUTED)
        body=self.contacts_panel
        bar=ttk.Frame(body,style="Panel.TFrame");bar.grid(row=1,column=0,columnspan=3,sticky="ew")
        self.contact_box=ttk.Combobox(bar,textvariable=self.chosen,state="readonly",width=14)
        self.contact_box.pack(side="left",padx=(0,6))
        self.contact_box.bind("<<ComboboxSelected>>",lambda _:self.choose_contact())
        self.add_button=ttk.Button(bar,text="Add contact",command=self.add_contact);self.add_button.pack(side="left",padx=3)
        self.remove_button=ttk.Button(bar,text="Remove",command=self.remove_contact);self.remove_button.pack(side="left",padx=3)
        self.save_book_button=ttk.Button(bar,text="Save list",command=self.save_book);self.save_book_button.pack(side="left",padx=3)
        self.load_book_button=ttk.Button(bar,text="Load list",command=self.load_book);self.load_book_button.pack(side="left",padx=3)
        self.fingerprint=tk.StringVar(master=root,value="Contact fingerprint: not selected")
        ttk.Label(body,textvariable=self.fingerprint,style="PanelMuted.TLabel",wraplength=550).grid(row=2,column=0,columnspan=3,sticky="w",pady=(3,0))
        self.vars["peer"].trace_add("write",lambda *_:self.update_pin())
        self.update_pin()
        transfers=ttk.Frame(self.chat_panel,style="Panel.TFrame");transfers.grid(row=5,column=0,columnspan=3,sticky="ew",pady=(2,0))
        self.transfer_state=tk.StringVar(master=root,value="No outgoing record pending")
        self.transfer_display=tk.StringVar(master=root,value="Ready when connected")
        self.transfer_state.trace_add("write",lambda *_:self.refresh_transfer())
        ttk.Label(transfers,textvariable=self.transfer_display,style="PanelMuted.TLabel",wraplength=200).pack(side="left",padx=(0,8))
        self.progress=ttk.Progressbar(transfers,mode="determinate",length=76);self.progress.pack(side="left",padx=4)
        self.cancel_button=ttk.Button(transfers,text="Cancel chat",command=self.cancel_pending,state="disabled");self.cancel_button.pack(side="right",padx=3)
        self.reconnect_button=ttk.Button(transfers,text="Reconnect",command=self.reconnect,state="disabled");self.reconnect_button.pack(side="right",padx=3)
    def share_identity(self):
        if self.busy or self.exiting:return
        identity=self.val("identity")
        try:
            _,digest=pin_file_digest(Path(identity)/"identity.pub")
        except (OSError,ValueError):
            messagebox.showerror("Share public identity","Create or select an existing profile first.",parent=self.root);return
        if not messagebox.askokcancel("Share public identity","Save a copy of your public identity file to give to your contact. Never share your passphrase file or private profile. Verify this fingerprint with your contact independently:\n\n"+digest,parent=self.root):return
        dest=filedialog.asksaveasfilename(parent=self.root,initialfile="EVA-GALAXY-public-identity.pub",defaultextension=".pub",filetypes=[("Public identity","*.pub")])
        if not dest or self.busy or self.exiting or self.val("identity")!=identity:return
        try:
            if pin_file_digest(Path(identity)/"identity.pub")[1]!=digest:raise ValueError("Public identity changed; start again")
            export_public_identity(identity,dest,digest)
            self.append("Public identity exported. Verify its fingerprint with your contact independently.")
        except (OSError,ValueError) as exc:messagebox.showerror("Share public identity",str(exc),parent=self.root)
    def refresh_transfer(self):
        s=self.transfer_state.get()
        if s.startswith("Peer bridge acknowledged"):
            label=s.replace("Peer bridge acknowledged","Received by other app",1)
        elif s=="Awaiting peer bridge acknowledgement":label="Sending | Waiting for confirmation"
        elif s=="No outgoing record pending":label="Ready when connected"
        else:label=s
        self.transfer_display.set(label)
    def friendly_log(self,s):
        if s.startswith("SUBMITTED FILE: "):return "Sending file: "+s.split(": ",1)[1]
        if s.startswith("SUBMITTED: "):return "You: "+s.split(": ",1)[1]
        if s.startswith("RECEIVED FILE"):return "Received file (not saved): "+s.split(": ",1)[1]
        if s.startswith("RECEIVED"):return "Contact: "+s.split(": ",1)[1]
        if s.startswith("PEER BRIDGE ACK"):return "Received by other application (not a read or save receipt)"
        if s.startswith("NEW SESSION"):return "Starting a new chat"
        return s
    def append(self,s):
        tag="incoming" if s.startswith("RECEIVED") else "ack" if s.startswith("PEER BRIDGE ACK") else "submitted" if s.startswith("SUBMITTED") else "notice"
        self.log.configure(state="normal");self.log.insert("end",self.friendly_log(s)+"\n",tag)
        if int(self.log.index("end-1c").split(".")[0])>300:self.log.delete("1.0","50.0")
        self.log.see("end");self.log.configure(state="disabled")
        if hasattr(self,"transfer_state"):
            if s.startswith("SUBMITTED"):
                self.awaiting_ack=True
                if not s.startswith("SUBMITTED FILE:"):
                    self.file_total=0
                    self.file_acknowledged=0
                if self.file_total:
                    self.transfer_state.set(f"Peer bridge acknowledged 0 / {self.file_total:,} bytes")
                else:
                    self.transfer_state.set("Awaiting peer bridge acknowledgement")
            elif s.startswith("PEER BRIDGE ACK"):
                self.awaiting_ack=False
                if self.file_total:
                    self.file_acknowledged=self.file_total
                    self.transfer_state.set(f"Peer bridge acknowledged {self.file_acknowledged:,} / {self.file_total:,} bytes")
                else:
                    self.transfer_state.set("Peer bridge acknowledged")
            elif s.startswith("NEW SESSION"):
                self.awaiting_ack=False
                self.file_total=0
                self.file_acknowledged=0
                self.transfer_state.set("New session; no record pending")
    def controls(self):
        super().controls()
        if not hasattr(self,"contact_box"):return
        configure_changed(self.contact_box,state="disabled" if self.busy else "readonly")
        for w in (self.add_button,self.remove_button,self.save_book_button,self.load_book_button):configure_changed(w,state="disabled" if self.busy else "normal")
        if not hasattr(self,"progress"):return
        live=self.chat is not None and not self.chat.terminal.is_set()
        pending=live and (self.chat.pending or self.awaiting_ack)
        if not live and self.awaiting_ack:
            self.awaiting_ack=False
            self.transfer_state.set("Session ended; transfer or acknowledgement unresolved")
        # Base controls already honour outstanding UI ACKs and terminal state,
        # avoiding enable/disable oscillation on every scheduled poll.
        animate=pending and not self.file_total
        if not animate and self.progress_running:
            self.progress.stop();self.progress_running=False
        if self.file_total:
            if live and self.awaiting_ack and self.file_total>128*1024 and not self.closing:
                self.file_acknowledged=self.chat.progress()
                label=f"Peer bridge acknowledged {self.file_acknowledged:,} / {self.file_total:,} bytes"
                if self.file_acknowledged==self.file_total:label+="; final verification pending"
                if self.transfer_state.get()!=label:self.transfer_state.set(label)
            configure_changed(self.progress,mode="determinate",maximum=self.file_total,value=self.file_acknowledged)
        elif animate:
            if not self.progress_running:
                configure_changed(self.progress,mode="indeterminate",maximum=100,value=0)
                self.progress.start(80);self.progress_running=True
        else:
            configure_changed(self.progress,mode="determinate",maximum=100,value=0)
        configure_changed(self.cancel_button,state="normal" if pending and not self.closing and not self.exiting else "disabled")
        configure_changed(self.reconnect_button,state="normal" if not self.busy and self.last_role and self.file is None and not self.exiting else "disabled")
    def send_file(self):
        if self.file_button.instate(("disabled",)) or self.awaiting_ack or self.exiting:
            return
        session=self.chat
        path=filedialog.askopenfilename()
        if not path:return
        # Tk's modal chooser can dispatch session-close events.
        if session is None or self.chat is not session or self.closing or self.exiting or session.terminal.is_set():
            return
        try:
            frame=file_message(path)
            total=len(frame["data"])
            session.send(frame)
            self.file_total=total
            self.file_acknowledged=0
            self.append("SUBMITTED FILE: "+frame["name"])
            self.controls()
        except Exception as exc:
            messagebox.showerror("File failed",str(exc))
    def connection_tuple(self):
        # Session-local settings only; no credential content or message replay.
        return tuple(self.val(k) for k in ("engine","identity","peer","secret","address","profile"))+(self.lan.get(),)
    def reconnect(self):
        if self.busy or self.exiting or not self.last_role or self.file is not None:return
        if self.connection_tuple()!=self.last_connection:
            messagebox.showerror("Reconnect","Connection settings changed. Use Wait for connection or Join chat to start a new session.");return
        if not messagebox.askokcancel("Reconnect","Start a new session with the same selected settings? No previous message or file is automatically resent."):return
        if not self.busy and not self.exiting and self.file is None and self.connection_tuple()==self.last_connection:
            self.start(self.last_role)
    def cancel_pending(self):
        session=self.chat
        if not session or self.closing or self.exiting or not (session.pending or self.awaiting_ack):return
        if not messagebox.askokcancel("Cancel session","End the entire session? The peer might already have received the record. This cannot recall data."):return
        if self.chat is not session or session.terminal.is_set() or self.closing or self.exiting:return
        if not (session.pending or self.awaiting_ack):return
        self.transfer_state.set("Cancelling session; receipt may be unresolved")
        self.stop()
    def update_pin(self):
        if self.selected_contact and self.val("peer")!=str(self.selected_contact.path):
            self.selected_contact=None;self.chosen.set("")
        if not self.val("peer"):
            self.fingerprint.set("Contact fingerprint: not selected");return
        try:
            _,h=pin_file_digest(self.val("peer"))
            self.fingerprint.set("Contact fingerprint (verify independently): "+h)
        except (OSError,ValueError):
            self.fingerprint.set("Public contact file unavailable or invalid")
    def add_contact(self):
        if self.busy:return
        label=simpledialog.askstring("Add contact","Local contact label",parent=self.root)
        if label is None:return
        try:
            c=self.contacts.add(label,self.val("peer"))
            self.contact_box.configure(values=tuple(self.contacts.items))
            self.chosen.set(c.label);self.choose_contact()
        except (OSError,ValueError) as e:messagebox.showerror("Contact",str(e))
    def choose_contact(self):
        if self.busy or not self.chosen.get():return
        try:
            c=self.contacts.select(self.chosen.get())
            self.selected_contact=c;self.vars["peer"].set(str(c.path))
            self.update_pin()
        except (OSError,ValueError,KeyError) as e:
            self.selected_contact=None;self.chosen.set("");self.vars["peer"].set("")
            messagebox.showerror("Contact",str(e))
    def remove_contact(self):
        if self.busy or not self.chosen.get():return
        self.contacts.remove(self.chosen.get());self.selected_contact=None;self.chosen.set("")
        self.contact_box.configure(values=tuple(self.contacts.items));self.vars["peer"].set("")
    def save_book(self):
        if self.busy:return
        if not messagebox.askokcancel("Save public contacts","The local JSON file contains contact names, public-file paths and hashes. It is not encrypted. Save to a private location?"):return
        p=filedialog.asksaveasfilename(defaultextension=".json",filetypes=[("Contact book","*.json")])
        if not p:return
        try:self.contacts.save_new(p);self.append("Contact book saved to a new file")
        except (ValueError,OSError) as e:messagebox.showerror("Save contact book",str(e))
    def load_book(self):
        if self.busy:return
        p=filedialog.askopenfilename(filetypes=[("Contact book","*.json")])
        if not p:return
        if not messagebox.askokcancel("Load public contacts","Replace this session's contact list? Imported entries are not authenticated, and no peer will be selected."):return
        try:
            book=Contacts.load(p)
            self.contacts=book;self.selected_contact=None;self.chosen.set("");self.vars["peer"].set("")
            self.contact_box.configure(values=tuple(book.items))
            self.append("Contact book loaded; independently authenticate any selected peer")
        except (ValueError,OSError,TypeError) as e:messagebox.showerror("Load contact book",str(e))
    def start(self,role):
        if self.busy:return
        try:
            if self.selected_contact:self.contacts.select(self.selected_contact.label)
            if self.val("peer"):
                _,h=pin_file_digest(self.val("peer"))
                if not messagebox.askokcancel("Confirm public file fingerprint","Compare this file hash through your independent trusted channel.\n\nSHA-256: "+h+"\n\nContinue only if you have authenticated the peer identity."):return
        except (ValueError,OSError,KeyError) as e:messagebox.showerror("Contact",str(e));return
        super().start(role)
        if self.chat is not None:
            self.last_role=role
            self.last_connection=self.connection_tuple()
            self.controls()
