# SPDX-License-Identifier: Apache-2.0
"""Offline source-based desktop packaging. Produces a new engineering candidate."""
import argparse
import importlib.metadata as md
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tkinter as tk
from release_verify import NATIVE, digest, require, verify_sources
from native_source_rebuild import desktop_sources

PINS = json.loads(Path(__file__).with_name('assembled-source-pins.json').read_text())
COMMON = {'pyinstaller':'6.22.3','pyinstaller-hooks-contrib':'2026.10','altgraph':'0.17.5','packaging':'26.4','setuptools':'84.2.1'}

def check_source(source):
    root = Path(source).resolve(strict=True)
    verify_sources(root)
    desktop_sources(root/'qualified-desktop-source.zip')
    assembled = root/'assembled-desktop-source'
    require(assembled.is_dir() and not assembled.is_symlink(), 'Missing assembled source directory')
    entries = list(assembled.rglob('*'))
    require(all(p.is_file() and not p.is_symlink() for p in entries), 'Unexpected source tree entry')
    require({p.relative_to(assembled).as_posix() for p in entries} == set(PINS), 'Assembled source file set differs')
    for name,pin in PINS.items(): require(digest(assembled/name)==pin,'Assembled source hash mismatch: '+name)
    return assembled

def check_native(native,host):
    root = Path(native).resolve(strict=True)
    for name,pin in NATIVE[host].items():
        p=root/name
        require(p.is_file() and not p.is_symlink() and digest(p)==pin,'Native binary mismatch: '+name)
    return root

def host_environment():
    host='windows' if os.name=='nt' else 'linux' if sys.platform.startswith('linux') else None
    require(host in NATIVE and platform.machine().lower() in ('x86_64','amd64'),'Native x86-64 Windows/Linux required')
    require(sys.version_info[:2]==(3,12),'Python 3.12 required')
    required=dict(COMMON)
    if host=='windows': required.update({'pefile':'2024.8.26','pywin32-ctypes':'0.2.3'})
    versions={k:md.version(k) for k in required}
    require(versions==required,'Build dependency versions do not match pins')
    tcl=tk.Tcl().eval('info patchlevel')
    require(tcl.startswith('8.6.'),'Tcl 8.6 required')
    if host=='linux':
        m=re.fullmatch(r'glibc (\d+)\.(\d+)',os.confstr('CS_GNU_LIBC_VERSION') or '')
        require(m and tuple(map(int,m.groups()))<=(2,39),'Linux build host exceeds glibc 2.39 target')
    return host,versions,tcl

def build(source,native,out):
    assembled=check_source(source);host,versions,tcl=host_environment();native=check_native(native,host)
    out=Path(out).resolve();require(not out.exists(),'Output already exists');out.mkdir()
    work=out/'source';shutil.copytree(assembled,work)
    env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1'
    subprocess.run([sys.executable,'-m','unittest','-v','test_contacts.py','test_transfer.py'],cwd=work,env=env,check=True,timeout=60)
    subprocess.run([sys.executable,'-m','PyInstaller','--noconfirm','--clean','--onedir','--windowed','--noupx','--name','EVA-GALAXY','--distpath',str(out/'dist'),'--workpath',str(out/'work'),'--specpath',str(out),'--paths',str(work),str(work/'main.py')],cwd=work,env=env,check=True,timeout=240)
    bundle=out/'dist/EVA-GALAXY'
    for p in list(bundle.rglob('*')):
        if p.is_symlink():
            target=p.resolve(strict=True);require(target.is_relative_to(bundle) and target.is_file(),'Unsafe build symlink')
            raw=target.read_bytes();mode=target.stat().st_mode;p.unlink();p.write_bytes(raw);p.chmod(mode)
    dest=bundle/'bin';dest.mkdir()
    for name,pin in NATIVE[host].items():
        shutil.copy2(native/name,dest/name)
        if host=='linux':(dest/name).chmod(0o755)
        require(digest(dest/name)==pin,'Copied native binary mismatch')
    bridge='genesis-chat.exe' if host=='windows' else 'genesis-chat'
    (dest/'BRIDGE-SHA256.txt').write_text(NATIVE[host][bridge]+'  '+bridge+'\n',encoding='ascii')
    for name in ('LICENSE','NOTICE'):shutil.copy2(assembled/name,bundle/name)
    report={'platform':host,'python':sys.version,'tcl':tcl,'build_dependencies':versions,'native_sha256':NATIVE[host],'assembled_files':len(PINS),'launcher_sha256':digest(bundle/('EVA-GALAXY.exe' if host=='windows' else 'EVA-GALAXY')),'scope':'New source-based engineering build; not the released/qualified binary. Complete functional and licensing checks before redistribution.'}
    (bundle/'SOURCE-BUILD.json').write_text(json.dumps(report,indent=2)+'\n');(out/'RESULT.json').write_text(json.dumps(report,indent=2)+'\n')
    check_source(source);check_native(native,host);print(json.dumps(report,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',type=Path,required=True);p.add_argument('--native',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();build(a.source,a.native,a.out)
