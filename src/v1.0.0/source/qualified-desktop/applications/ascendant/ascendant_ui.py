# SPDX-License-Identifier: Apache-2.0
import base64
import tkinter as tk
from tkinter import ttk,simpledialog,messagebox,filedialog
from contacts import Contacts,pin_file_digest
from chat_desktop import Desktop
from chat_adapter import file_message

BG="#111827"
PANEL="#192438"
FIELD="#24324a"
FG="#e5eaf3"
MUTED="#a6b5cc"
ACCENT="#73d6db"

def apply_theme(root):
    root.configure(background=BG)
    style=ttk.Style(root);style.theme_use("clam")
    style.configure(".",background=BG,foreground=FG,font=("TkDefaultFont",10))
    style.configure("TFrame",background=BG)
    style.configure("TLabel",background=BG,foreground=FG)
    style.configure("TButton",background=PANEL,foreground=FG,padding=(10,7),bordercolor=FIELD)
    style.map("TButton",background=[("active",FIELD),("disabled",BG)],foreground=[("disabled","#768397")])
    style.configure("TEntry",fieldbackground=FIELD,foreground=FG,insertcolor=FG,padding=5)
    style.map("TEntry",fieldbackground=[("disabled",PANEL)],foreground=[("disabled",MUTED)])
    style.configure("TCombobox",fieldbackground=FIELD,background=PANEL,foreground=FG,arrowcolor=ACCENT,padding=5)
    style.map("TCombobox",fieldbackground=[("readonly",FIELD),("disabled",PANEL)],foreground=[("disabled",MUTED)])
    style.configure("TCheckbutton",background=BG,foreground=FG)
    root.option_add("*TCombobox*Listbox.background",FIELD)
    root.option_add("*TCombobox*Listbox.foreground",FG)

class Ascendant(Desktop):
    def __init__(self,root,engine_dir):
        apply_theme(root)
        super().__init__(root,engine_dir)
        self.contacts=Contacts()
        self.chosen=tk.StringVar(value="")
        self.selected_contact=None
        self.last_role=None
        self.last_connection=None
        self.awaiting_ack=False
        self.progress_running=False
        self.file_total=0
        self.file_acknowledged=0
        root.title("EVA-GALAXY | ASCENDANT · Experimental")
        root.geometry("990x800");root.minsize(850,690)
        self.log.configure(background=PANEL,foreground=FG,insertbackground=ACCENT,selectbackground="#365679",relief="flat",padx=12,pady=10)
        self.log.tag_configure("incoming",foreground=ACCENT)
        self.log.tag_configure("ack",foreground="#9fd0a9")
        self.log.tag_configure("submitted",foreground="#edc589")
        self.log.tag_configure("notice",foreground=MUTED)
        body=self.log.master
        bar=ttk.Frame(body);bar.grid(row=14,column=0,columnspan=3,sticky="ew",pady=10)
        ttk.Label(bar,text="Public contacts").pack(side="left")
        self.contact_box=ttk.Combobox(bar,textvariable=self.chosen,state="readonly",width=20)
        self.contact_box.pack(side="left",padx=8)
        self.contact_box.bind("<<ComboboxSelected>>",lambda _:self.choose_contact())
        self.add_button=ttk.Button(bar,text="Add current pin",command=self.add_contact);self.add_button.pack(side="left",padx=4)
        self.remove_button=ttk.Button(bar,text="Remove",command=self.remove_contact);self.remove_button.pack(side="left",padx=4)
        self.save_book_button=ttk.Button(bar,text="Save book",command=self.save_book);self.save_book_button.pack(side="left",padx=4)
        self.load_book_button=ttk.Button(bar,text="Load book",command=self.load_book);self.load_book_button.pack(side="left",padx=4)
        self.fingerprint=tk.StringVar(value="Public contact file fingerprint: not selected")
        ttk.Label(body,textvariable=self.fingerprint,wraplength=900).grid(row=15,column=0,columnspan=3,sticky="w")
        self.vars["peer"].trace_add("write",lambda *_:self.update_pin())
        self.update_pin()
        transfers=ttk.Frame(body);transfers.grid(row=16,column=0,columnspan=3,sticky="ew",pady=(6,0))
        self.transfer_state=tk.StringVar(value="No outgoing record pending")
        ttk.Label(transfers,textvariable=self.transfer_state).pack(side="left",padx=(0,10))
        self.progress=ttk.Progressbar(transfers,mode="indeterminate",length=100);self.progress.pack(side="left",padx=4)
        self.cancel_button=ttk.Button(transfers,text="Cancel session",command=self.cancel_pending,state="disabled");self.cancel_button.pack(side="right",padx=4)
        self.reconnect_button=ttk.Button(transfers,text="Reconnect",command=self.reconnect,state="disabled");self.reconnect_button.pack(side="right",padx=4)
        ttk.Label(body,text="File progress counts bytes in records acknowledged by the peer bridge, not live socket bytes or a human save. Cancellation cannot recall data.",wraplength=900).grid(row=17,column=0,columnspan=3,sticky="w")
    def append(self,s):
        tag="incoming" if s.startswith("RECEIVED") else "ack" if s.startswith("PEER BRIDGE ACK") else "submitted" if s.startswith("SUBMITTED") else "notice"
        self.log.configure(state="normal");self.log.insert("end",s+"\n",tag)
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
        self.contact_box.configure(state="disabled" if self.busy else "readonly")
        for w in (self.add_button,self.remove_button,self.save_book_button,self.load_book_button):w.configure(state="disabled" if self.busy else "normal")
        if not hasattr(self,"progress"):return
        live=self.chat is not None and not self.chat.terminal.is_set()
        pending=live and (self.chat.pending or self.awaiting_ack)
        if not live and self.awaiting_ack:
            self.awaiting_ack=False;self.transfer_state.set("Session ended; acknowledgement unresolved")
        # The adapter can clear pending before Tk consumes the matching ACK.
        # Do not let a second send replace the first record's UI state.
        if self.awaiting_ack or (self.chat is not None and not live):
            for widget in (self.input,self.send_button,self.file_button):
                widget.configure(state="disabled")
        if self.chat is not None and not live:
            self.disconnect.configure(state="disabled")
        animate=pending and not self.file_total
        if not animate and self.progress_running:
            self.progress.stop();self.progress_running=False
        if self.file_total:
            self.progress.configure(mode="determinate",maximum=self.file_total,value=self.file_acknowledged)
        elif animate:
            if not self.progress_running:
                self.progress.configure(mode="indeterminate",maximum=100,value=0)
                self.progress.start(80);self.progress_running=True
        else:
            self.progress.configure(mode="determinate",maximum=100,value=0)
        self.cancel_button.configure(state="normal" if pending and not self.closing and not self.exiting else "disabled")
        self.reconnect_button.configure(state="normal" if not self.busy and self.last_role and self.file is None and not self.exiting else "disabled")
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
            total=len(base64.b64decode(frame["data"],validate=True))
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
            messagebox.showerror("Reconnect","Connection settings changed. Use Listen or Connect to start a new session.");return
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
            self.fingerprint.set("Public contact file fingerprint: not selected");return
        try:
            _,h=pin_file_digest(self.val("peer"))
            self.fingerprint.set("Public file SHA-256 (not a trust decision): "+h)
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
