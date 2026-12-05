# SPDX-License-Identifier: Apache-2.0
"""Bundled runtime acceptance. Disposable local fixtures only."""
import tempfile
import time
import tkinter as tk
from unittest.mock import patch
from pathlib import Path
from engine import Session,create_secret_file
from chat_adapter import Chat,file_message,save_file
from contacts import Contacts
from ascendant_ui import Ascendant
from migration_test import check_migration

def check(directory):
    check_migration(directory)
    with tempfile.TemporaryDirectory(prefix="eva-ascendant-") as d:
        p=Path(d);a=p/"alice";b=p/"bob"
        sa=create_secret_file(a,p/"alice.pass");sb=create_secret_file(b,p/"bob.pass")
        key=Session(directory);key.operation("keygen",a,sa);key.operation("keygen",b,sb)
        assert not (a/"storage.key").exists() and not (b/"storage.key").exists()
        contacts=Contacts();c=contacts.add("Bob",b/"identity.pub");assert contacts.select("Bob")==c
        root=tk.Tk();ui=Ascendant(root,str(directory));errors=[]
        book=p/"contacts.json"
        try:
            with patch("ascendant_ui.simpledialog.askstring",return_value="Bob"),patch("ascendant_ui.messagebox.askokcancel",return_value=True),patch("ascendant_ui.messagebox.showerror",side_effect=lambda *args:errors.append(args)):
                ui.vars["peer"].set(str(b/"identity.pub"));ui.add_button.invoke()
                assert ui.contacts.select("Bob").digest==c.digest
                with patch("ascendant_ui.filedialog.asksaveasfilename",return_value=str(book)):ui.save_book_button.invoke()
                assert book.is_file()
                ui.remove_button.invoke();assert not ui.contacts.items
                with patch("ascendant_ui.filedialog.askopenfilename",return_value=str(book)):ui.load_book_button.invoke()
                assert ui.val("peer")=="" and ui.selected_contact is None
                ui.chosen.set("Bob");ui.choose_contact()
                assert ui.selected_contact.digest==c.digest and c.digest in ui.fingerprint.get()
                root.update();assert not errors,errors
        finally:root.destroy()
        # Actual GUI controls, fresh local sessions and no automatic resend.
        root=tk.Tk();other=tk.Toplevel(root)
        left=Ascendant(root,str(directory));right=Ascendant(other,str(directory))
        errors=[]
        def wait(pred):
            end=time.monotonic()+45
            while time.monotonic()<end:
                root.update()
                assert not errors,errors
                if pred():return
                time.sleep(.025)
            raise RuntimeError("GUI acceptance deadline")
        try:
            with patch("ascendant_ui.messagebox.askokcancel",return_value=True),patch("ascendant_ui.messagebox.showerror",side_effect=lambda *args:errors.append(args)),patch("chat_desktop.messagebox.askokcancel",return_value=True),patch("chat_desktop.messagebox.showerror",side_effect=lambda *args:errors.append(args)):
                for ui,own,peer,secret in ((left,a,b,sa),(right,b,a,sb)):
                    ui.vars['secret'].set(secret)
                    ui.vars["identity"].set(str(own))
                    ui.vars["peer"].set(str(peer/"identity.pub"))
                    ui.vars["profile"].set("lock-s-apex")
                right.vars["address"].set("127.0.0.1:0");right.actions["Listen"].invoke()
                wait(lambda:right.status.get().startswith("Listening: "))
                addr=right.status.get().split()[1]
                left.vars["address"].set(addr);left.actions["Connect"].invoke()
                wait(lambda:all(not x.send_button.instate(("disabled",)) for x in (left,right)))
                left.vars["message"].set("GUI status sample");left.send_button.invoke()
                assert left.awaiting_ack and left.progress_running
                wait(lambda:"Peer bridge acknowledged" in left.transfer_state.get())
                assert not left.progress_running
                assert "GUI status sample" in right.log.get("1.0","end")
                # Exact existing limit, real local peer bridge ACK, not socket progress.
                fixture=p/"gui-boundary.bin";fixture.write_bytes(bytes(range(256))*512)
                with patch("ascendant_ui.filedialog.askopenfilename",return_value=str(fixture)):
                    left.file_button.invoke()
                assert left.awaiting_ack and not left.progress_running
                assert left.file_total==131072 and left.file_acknowledged==0
                assert str(left.progress["mode"])=="determinate" and float(left.progress["value"])==0
                assert left.send_button.instate(("disabled",)) and left.file_button.instate(("disabled",))
                wait(lambda:left.file_acknowledged==131072 and right.file is not None)
                assert float(left.progress["value"])==131072
                assert right.file==(fixture.name,fixture.read_bytes())
                saved=p/"gui-saved.bin"
                with patch("chat_desktop.filedialog.asksaveasfilename",return_value=str(saved)):
                    right.save_button.invoke()
                assert saved.read_bytes()==fixture.read_bytes() and right.file is None
                left.disconnect.invoke();wait(lambda:left.chat is None and right.chat is None)
                right.vars["address"].set(addr);right.actions["Listen"].invoke()
                wait(lambda:right.status.get().startswith("Listening: "))
                left.reconnect_button.invoke()
                wait(lambda:all(not x.send_button.instate(("disabled",)) for x in (left,right)))
                assert not left.chat.pending and not left.awaiting_ack
                assert left.file_total==0 and left.file_acknowledged==0
                left.vars["message"].set("GUI cancellation sample");left.send_button.invoke()
                left.cancel_button.invoke()
                wait(lambda:left.chat is None and right.chat is None)
                assert not left.progress_running
        finally:
            for ui in (left,right):
                if ui.chat:ui.chat.stop()
            root.destroy()
        for profile in ("lock-s","lock-s-apex"):
            server=Chat(directory);client=Chat(directory)
            def get(session,kind):
                # Preserve events arriving in the other order during full duplex.
                if not hasattr(session,"stash"):session.stash=[]
                for i,e in enumerate(session.stash):
                    if e["event"]==kind:return session.stash.pop(i)
                until=time.monotonic()+45
                while time.monotonic()<until:
                    e=session.events.get(timeout=max(.1,until-time.monotonic()))
                    if e["event"]==kind:return e
                    if e["event"] in ("exit","error"):raise RuntimeError(str(e))
                    session.stash.append(e)
                raise RuntimeError("event deadline")
            try:
                server.start("server",profile,b,a/"identity.pub","127.0.0.1:0",sb)
                client.start("client",profile,a,b/"identity.pub",get(server,"listen")["text"],sa)
                get(server,"ready");get(client,"ready")
                client.text("ASCENDANT synthetic café");server.text("ASCENDANT reply")
                assert get(server,"text")["text"]=="ASCENDANT synthetic café"
                assert get(client,"text")["text"]=="ASCENDANT reply"
                get(client,"ack");get(server,"ack")
                sample=p/"sample.bin";sample.write_bytes(b"synthetic ASCENDANT fixture")
                client.send(file_message(sample));received=get(server,"file");get(client,"ack")
                dst=p/(profile+".bin");save_file(dst,received["data"]);assert dst.read_bytes()==sample.read_bytes()
                client.stop();assert client.terminal.wait(30) and server.terminal.wait(30)
                assert client.final==(0,False) and server.final==(0,False)
            finally:client.stop();server.stop()
