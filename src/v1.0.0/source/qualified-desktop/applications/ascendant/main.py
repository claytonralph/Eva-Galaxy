# SPDX-License-Identifier: Apache-2.0
"""Bundled entry point. No system Python subprocess is required."""
import argparse
import os
from pathlib import Path
import sys
import tkinter as tk
from ascendant_ui import Ascendant,apply_theme
from desktop import Desktop as Echo
from receipt_desktop import Reviewer
from migration import Migration
from engine import verified_engine
from chat_adapter import bridge_path

def main():
    p=argparse.ArgumentParser()
    modes=p.add_mutually_exclusive_group()
    modes.add_argument("--echo",action="store_true")
    modes.add_argument("--review",action="store_true")
    modes.add_argument("--migrate",action="store_true")
    p.add_argument("--smoke-test",action="store_true")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if not getattr(sys,"frozen",False):raise RuntimeError("Launch the bundled executable")
    directory=Path(sys.executable).resolve().parent/"bin"
    verified_engine(directory);bridge_path(directory)
    if a.self_test:
        from self_test import check
        check(directory);return 0
    root=tk.Tk();apply_theme(root)
    if a.migrate:Migration(root,str(directory))
    elif a.review:Reviewer(root,str(directory))
    elif a.echo:Echo(root,str(directory))
    else:Ascendant(root,str(directory))
    if a.smoke_test:root.after(250,root.destroy)
    root.mainloop()
    return 0
if __name__=="__main__":raise SystemExit(main())
