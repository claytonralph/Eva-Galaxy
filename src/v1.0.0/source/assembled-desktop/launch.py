# SPDX-License-Identifier: Apache-2.0
import argparse
from pathlib import Path
import subprocess
import sys

def main():
    p=argparse.ArgumentParser()
    modes=p.add_mutually_exclusive_group()
    modes.add_argument("--echo",action="store_true",help="existing ECHO-R demonstrator")
    modes.add_argument("--review",action="store_true",help="offline ECHO-R receipt reviewer")
    p.add_argument("--smoke-test",action="store_true")
    a=p.parse_args()
    root=Path(__file__).resolve().parent
    from install import verify
    verify(root)
    try:
        import tkinter
    except ImportError:
        print("Tk is required; install Python with Tk support or use the standalone ASCENDANT package.",file=sys.stderr)
        return 2
    command=[sys.executable,str(root/("receipt_desktop.py" if a.review else "desktop.py" if a.echo else "chat_desktop.py")),"--engine-dir",str(root/"bin")]
    if a.smoke_test:command.append("--smoke-test")
    return subprocess.call(command)
if __name__=="__main__":raise SystemExit(main())
