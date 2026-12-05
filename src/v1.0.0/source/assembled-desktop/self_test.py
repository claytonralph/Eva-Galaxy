# SPDX-License-Identifier: Apache-2.0
"""Bundled runtime acceptance. Disposable local fixtures only."""
import tempfile
import gc
import faulthandler
import sys
import queue
import time
import tkinter as tk
from unittest.mock import patch
from pathlib import Path
from engine import Session,create_secret_file
from chat_adapter import Chat,file_message,save_file,MAX_FILE,CHUNK
from contacts import Contacts
from ascendant_ui import Ascendant,export_public_identity
from migration_test import check_migration

def callback_failure(exc_type,exc,tb):
    print("SELF_TEST_CALLBACK_FAILED",exc_type.__name__,flush=True)
    raise RuntimeError("Unexpected Tk callback failure") from exc

def _check(directory):
    print("SELF_TEST_STAGE migration",flush=True)
    check_migration(directory)
    gc.collect()
    print("SELF_TEST_STAGE migration accepted",flush=True)
    with tempfile.TemporaryDirectory(prefix="eva-ascendant-") as d:
        p=Path(d);a=p/"alice";b=p/"bob"
        sa=create_secret_file(a,p/"alice.pass");sb=create_secret_file(b,p/"bob.pass")
        print("SELF_TEST_STAGE disposable identities",flush=True)
        key=Session(directory);key.operation("keygen",a,sa);key.operation("keygen",b,sb)
        assert not (a/"storage.key").exists() and not (b/"storage.key").exists()
        contacts=Contacts();c=contacts.add("Bob",b/"identity.pub");assert contacts.select("Bob")==c
        print("SELF_TEST_STAGE guided controls",flush=True)
        root=tk.Tk();root.report_callback_exception=callback_failure
        print("SELF_TEST_STAGE contact root created",flush=True)
        ui=Ascendant(root,str(directory));print("SELF_TEST_STAGE contact UI constructed",flush=True);errors=[]
        book=p/"contacts.json"
        try:
            with patch("ascendant_ui.simpledialog.askstring",return_value="Bob"),patch("ascendant_ui.messagebox.askokcancel",return_value=True),patch("ascendant_ui.messagebox.showerror",side_effect=lambda *args,**kwargs:errors.append(args)):
                ui.vars["peer"].set(str(b/"identity.pub"));ui.add_button.invoke()
                print("SELF_TEST_STAGE contact added",flush=True)
                assert ui.contacts.select("Bob").digest==c.digest
                with patch("ascendant_ui.filedialog.asksaveasfilename",return_value=str(book)):ui.save_book_button.invoke()
                assert book.is_file()
                print("SELF_TEST_STAGE contact book saved",flush=True)
                ui.remove_button.invoke();assert not ui.contacts.items
                print("SELF_TEST_STAGE contact removed",flush=True)
                with patch("ascendant_ui.filedialog.askopenfilename",return_value=str(book)):ui.load_book_button.invoke()
                assert ui.val("peer")=="" and ui.selected_contact is None
                print("SELF_TEST_STAGE contact book loaded",flush=True)
                ui.chosen.set("Bob")
                print("SELF_TEST_STAGE contact label selected",flush=True)
                ui.choose_contact()
                assert ui.selected_contact.digest==c.digest and c.digest in ui.fingerprint.get()
                print("SELF_TEST_STAGE contact fingerprint accepted; draining events",flush=True)
                root.update();assert not errors,errors
                print("SELF_TEST_STAGE contact events drained",flush=True)
                print("SELF_TEST_STAGE contact selection accepted",flush=True)
                assert ui.actions["Create identity"].cget("text")=="Create profile"
                assert ui.actions["Listen"].cget("text")=="Wait for connection"
                assert ui.actions["Connect"].cget("text")=="Join chat"
                assert ui.display_status.get()=="Not connected yet"
                assert not ui.settings_panel.winfo_manager()
                ui.settings_button.invoke();root.update();assert ui.settings_panel.winfo_manager()=="grid"
                print("SELF_TEST_STAGE settings shown",flush=True)
                ui.settings_button.invoke();root.update();assert not ui.settings_panel.winfo_manager()
                print("SELF_TEST_STAGE settings hidden",flush=True)
                assert ui.val("profile")=="lock-s"
                ui.profile.current(1);ui.profile.event_generate("<<ComboboxSelected>>");root.update()
                print("SELF_TEST_STAGE profile selection accepted",flush=True)
                assert ui.val("profile")=="lock-s-apex"
                ui.vars["profile"].set("lock-s");assert ui.mode_display.get()=="Standard (LOCK-S)"
                ui.lan.set(True);assert ui.network_hint.get().startswith("Private LAN or managed VPN")
                ui.lan.set(False);assert ui.network_hint.get().startswith("This computer only")
                assert ui.send_button.instate(("disabled",))
                ui.vars["identity"].set(str(a))
                exported=p/"alice-public.pub"
                with patch("ascendant_ui.filedialog.asksaveasfilename",return_value=str(exported)):
                    ui.share_button.invoke()
                print("SELF_TEST_STAGE public identity dialog returned",flush=True)
                assert exported.read_bytes()==(a/"identity.pub").read_bytes()
                assert not errors,errors
                for source,dest,expected in ((a,exported,None),(a,p/"wrong.pub","0"*64),(p/"absent",p/"absent.pub",None)):
                    try:export_public_identity(str(source),str(dest),expected)
                    except (OSError,ValueError):pass
                    else:raise AssertionError("Unsafe public identity export accepted")
                assert not (p/"wrong.pub").exists() and not (p/"absent.pub").exists()
                print("Public identity sharing accepted",flush=True)
                print("Guided desktop layout accepted",flush=True)
        finally:
            ui.destroy_ui()
        print("SELF_TEST_STAGE contact UI destroyed",flush=True)
        print("ASCENDANT IV contact UI accepted",flush=True)
        print("SELF_TEST_STAGE contact UI accepted",flush=True)
        # Actual GUI controls, fresh local sessions and no automatic resend.
        root=tk.Tk();root.report_callback_exception=callback_failure;other=tk.Toplevel(root)
        left=Ascendant(root,str(directory));right=Ascendant(other,str(directory))
        errors=[]
        def wait(pred,stage="GUI operation"):
            end=time.monotonic()+90
            while time.monotonic()<end:
                root.update()
                assert not errors,errors
                if pred():
                    print("GUI_ACCEPTED",stage,flush=True)
                    return
                time.sleep(.025)
            detail=[{"status":x.status.get(),"transfer":x.transfer_state.get(),
                     "pending":x.chat.pending if x.chat else False,
                     "acknowledged":x.chat.progress() if x.chat else x.file_acknowledged,
                     "terminal":x.chat.final if x.chat else None}
                    for x in (left,right)]
            raise RuntimeError(f"GUI acceptance deadline: {stage}: {detail}")
        try:
            with patch("ascendant_ui.messagebox.askokcancel",return_value=True),patch("ascendant_ui.messagebox.showerror",side_effect=lambda *args,**kwargs:errors.append(args)),patch("chat_desktop.messagebox.askokcancel",return_value=True),patch("chat_desktop.messagebox.showerror",side_effect=lambda *args,**kwargs:errors.append(args)):
                for ui,own,peer,secret in ((left,a,b,sa),(right,b,a,sb)):
                    ui.vars['secret'].set(secret)
                    ui.vars["identity"].set(str(own))
                    ui.vars["peer"].set(str(peer/"identity.pub"))
                    ui.vars["profile"].set("lock-s-apex")
                right.vars["address"].set("127.0.0.1:0");right.actions["Listen"].invoke()
                wait(lambda:right.status.get().startswith("Listening: "),"listen")
                addr=right.status.get().split()[1]
                left.vars["address"].set(addr);left.actions["Connect"].invoke()
                wait(lambda:all(not x.send_button.instate(("disabled",)) for x in (left,right)),"authenticated connection")
                left.vars["message"].set("GUI status sample");left.send_button.invoke()
                assert left.awaiting_ack and left.progress_running
                wait(lambda:"Peer bridge acknowledged" in left.transfer_state.get(),"text ACK")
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
                wait(lambda:left.file_acknowledged==131072 and right.file is not None,"128 KiB transfer")
                assert float(left.progress["value"])==131072
                assert right.file==(fixture.name,fixture.read_bytes())
                saved=p/"gui-saved.bin"
                with patch("chat_desktop.filedialog.asksaveasfilename",return_value=str(saved)):
                    right.save_button.invoke()
                assert saved.read_bytes()==fixture.read_bytes() and right.file is None
                large=p/"gui-large.bin";large.write_bytes(bytes(range(256))*4097)
                with patch("ascendant_ui.filedialog.askopenfilename",return_value=str(large)):
                    left.file_button.invoke()
                wait(lambda:not left.awaiting_ack and right.file is not None,"1 MiB multi-record transfer")
                assert left.file_acknowledged==large.stat().st_size
                assert right.file==(large.name,large.read_bytes())
                right.discard_button.invoke()
                left.disconnect.invoke();wait(lambda:left.chat is None and right.chat is None,"session closure")
                right.vars["address"].set(addr);right.actions["Listen"].invoke()
                wait(lambda:right.status.get().startswith("Listening: "),"listen")
                left.reconnect_button.invoke()
                wait(lambda:all(not x.send_button.instate(("disabled",)) for x in (left,right)),"authenticated connection")
                assert not left.chat.pending and not left.awaiting_ack
                assert left.file_total==0 and left.file_acknowledged==0
                left.vars["message"].set("GUI cancellation sample");left.send_button.invoke()
                left.cancel_button.invoke()
                wait(lambda:left.chat is None and right.chat is None,"session closure")
                assert not left.progress_running
        finally:
            for ui in (left,right):
                if ui.chat:
                    ui.chat.stop()
                    ui.chat.terminal.wait(10)
            # The Toplevel owns a separate callback registration.
            right.destroy_ui()
            left.destroy_ui()
        print("ASCENDANT IV GUI lifecycle accepted",flush=True)
        print("SELF_TEST_STAGE live GUI sessions accepted",flush=True)
        for profile in ("lock-s","lock-s-apex"):
            print("NATIVE_PROFILE",profile,flush=True)
            server=Chat(directory);client=Chat(directory)
            def get(session,kind):
                # Preserve events arriving in the other order during full duplex.
                if not hasattr(session,"stash"):session.stash=[]
                for i,e in enumerate(session.stash):
                    if e["event"]==kind:return session.stash.pop(i)
                until=time.monotonic()+120
                while time.monotonic()<until:
                    try:e=session.events.get(timeout=min(.25,max(.1,until-time.monotonic())))
                    except queue.Empty:
                        if session.terminal.is_set():
                            raise RuntimeError(f"Session ended awaiting {kind}: {session.final}, acknowledged={session.progress()}")
                        continue
                    if e["event"]==kind:return e
                    if e["event"] in ("exit","error"):raise RuntimeError(str(e))
                    session.stash.append(e)
                raise RuntimeError(f"Event deadline: {kind}; acknowledged={session.progress()}, pending={session.pending}")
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
                large=p/"native-large.bin";large.write_bytes(bytes(range(256))*4097)
                client.send(file_message(large));server.send(file_message(large))
                assert get(server,"file")["data"]==large.read_bytes()
                assert get(client,"file")["data"]==large.read_bytes()
                get(client,"ack");get(server,"ack")
                assert client.progress()==server.progress()==large.stat().st_size
                boundary=p/"native-cap.bin";boundary.write_bytes(bytes(range(256))*(MAX_FILE//256))
                # A confirmed record is not a raw socket write. Keep the
                # per-record production timeout and observe actual progress.
                began=time.monotonic()
                client.send(file_message(boundary))
                last=0;advanced=began;reported=-1
                deadline=began+480
                while True:
                    now=time.monotonic()
                    progress=client.progress()
                    if progress!=last:
                        last=progress;advanced=now
                    band=progress//(512*1024)
                    if band!=reported:
                        reported=band
                        print("CAP_PROGRESS",profile,progress,MAX_FILE,round(now-began,2),flush=True)
                    if client.terminal.is_set() or server.terminal.is_set():
                        raise RuntimeError(f"Cap session ended: sender={client.final} receiver={server.final} acknowledged={progress}")
                    if now>deadline or now-advanced>45:
                        raise RuntimeError(f"Cap deadline: profile={profile} acknowledged={progress}/{MAX_FILE} elapsed={now-began:.1f}s")
                    try:e=server.events.get(timeout=.25)
                    except queue.Empty:continue
                    if e["event"]=="file":
                        assert e["data"]==boundary.read_bytes()
                        break
                    if e["event"] in ("exit","error"):raise RuntimeError(str(e))
                get(client,"ack");assert client.progress()==MAX_FILE
                print("ASCENDANT IV exact cap accepted",profile,MAX_FILE,"seconds",round(time.monotonic()-began,2),flush=True)
                client.stop();assert client.terminal.wait(30) and server.terminal.wait(30)
                assert client.final==(0,False) and server.final==(0,False)
            finally:client.stop();server.stop()
            # Deterministic cancellation after a real acknowledged chunk.
            server=Chat(directory);client=Chat(directory)
            try:
                server.start("server",profile,b,a/"identity.pub","127.0.0.1:0",sb)
                client.start("client",profile,a,b/"identity.pub",get(server,"listen")["text"],sa)
                get(server,"ready");get(client,"ready")
                original=client._queue_next
                def pause_after_first_chunk():
                    if client.acknowledged_bytes>=CHUNK:return True
                    return original()
                with patch.object(client,"_queue_next",side_effect=pause_after_first_chunk):
                    client.send(file_message(large))
                    until=time.monotonic()+30
                    while client.progress()<CHUNK and time.monotonic()<until:
                        time.sleep(.01)
                    assert client.progress()==CHUNK and client.pending
                    client.stop()
                    assert client.terminal.wait(30) and server.terminal.wait(30)
                assert client.final[1] and server.final[1]
                assert client.frames is None and server.incoming.data is None
                assert not any(e["event"]=="file" for e in server.stash)
                while not server.events.empty():
                    assert server.events.get_nowait()["event"]!="file"
                print("ASCENDANT IV incomplete transfer discarded",profile,flush=True)
            finally:client.stop();server.stop()

def check(directory):
    # Capture a Python stack in the existing test log if a GUI call stalls.
    # Keep the original assertions; watchdog diagnostics do not imply success.
    if sys.stderr is not None:
        faulthandler.dump_traceback_later(60,repeat=True,file=sys.stderr)
    try:
        return _check(directory)
    finally:
        faulthandler.cancel_dump_traceback_later()

