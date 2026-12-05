# SPDX-License-Identifier: Apache-2.0
"""Verify and copy this portable package to a new user-selected directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import re
import shutil

def verify(root):
    root=Path(root).resolve(strict=True)
    rows={}
    for line in (root/"SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        h,n=line.split("  ",1);p=PurePosixPath(n)
        if not re.fullmatch("[0-9a-f]{64}",h) or p.is_absolute() or ".." in p.parts or "\\" in n or n in rows or p.as_posix()!=n:
            raise ValueError("Invalid package manifest")
        target=root/n
        if any(q.is_symlink() for q in [target,*target.parents] if q!=root.parent and q.is_relative_to(root)) or not target.is_file():
            raise ValueError("Invalid package path")
        if hashlib.sha256(target.read_bytes()).hexdigest()!=h:raise ValueError("Package hash mismatch: "+n)
        rows[n]=h
    expected=set(rows)|{"SHA256SUMS.txt"}
    actual={p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    if actual!=expected:raise ValueError("Unexpected or missing package files")
    record=json.loads((root/"BUILD-RECORD.json").read_text())
    if record["platform"]!=("windows" if os.name=="nt" else "linux"):raise ValueError("Wrong platform package")
    return rows
def install(root,dest):
    rows=verify(root);dest=Path(dest).absolute()
    dest.mkdir(mode=0o700,parents=False,exist_ok=False)
    try:
        for n in sorted(set(rows)|{"SHA256SUMS.txt"}):
            target=dest/n;target.parent.mkdir(parents=True,exist_ok=True)
            with (Path(root)/n).open("rb") as a,target.open("xb") as b:shutil.copyfileobj(a,b)
            if n.startswith("bin/") and not n.endswith(".txt"):target.chmod(0o755)
        verify(dest)
    except Exception:
        # Retain partial directory for inspection, never remove user paths.
        raise RuntimeError("Installation incomplete; inspect new destination before retrying")
    return dest
def main():
    p=argparse.ArgumentParser();p.add_argument("--dest",required=True);a=p.parse_args()
    print("Installed verified portable package:",install(Path(__file__).resolve().parent,a.dest))
if __name__=="__main__":main()
