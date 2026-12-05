# SPDX-License-Identifier: Apache-2.0
"""Reconstruct the native v1 desktop tools from their verified source archives.
Preflight requires only Python. Actual builds need native Go 1.27.3 and must
match every qualified output hash. No fetching or toolchain auto-downloads.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import subprocess
import zipfile
from release_verify import digest, require, safe_name, verify_sources, NATIVE

PINS=json.loads(Path(__file__).with_name('desktop-source-pins.json').read_text(encoding='utf-8'))
BRIDGE='applications/ascendant-iv/bridge/'

def git_blob(raw):
    return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()

def desktop_sources(path):
    result={};seen=set()
    with zipfile.ZipFile(path) as z:
        require(len(z.infolist())<=100,'Unexpected source archive size')
        for info in z.infolist():
            name=info.filename.rstrip('/') if info.is_dir() else info.filename
            safe_name(name,True)
            require(name.casefold() not in seen,'Duplicate source entry');seen.add(name.casefold())
            mode=info.external_attr>>16
            if info.is_dir():
                require(any(p.startswith(name+'/') for p in PINS) and stat.S_IFMT(mode) in (0,stat.S_IFDIR),'Unexpected source directory')
                continue
            require(stat.S_IFMT(mode) in (0,stat.S_IFREG) and not info.flag_bits&1,'Invalid source file')
            require(name in PINS and info.file_size<=2*1024**2,'Unexpected source file')
            raw=z.read(info);require(git_blob(raw)==PINS[name],'Source blob mismatch: '+name)
            result[name]=raw
    require(set(result)==set(PINS),'Incomplete qualified desktop source')
    return result

def native_environment():
    env=os.environ.copy()
    for key in ('GOFLAGS','GOEXPERIMENT','GOROOT','GOWORK','GOENV','GOPATH','GOOS','GOARCH','GOAMD64','GOTOOLCHAIN','CGO_ENABLED','GOPROXY','GOSUMDB'):
        env.pop(key,None)
    env.update(GOTOOLCHAIN='local',GOPROXY='off',GOSUMDB='off',CGO_ENABLED='0',GOAMD64='v1',GOWORK='off',GOENV='off')
    return env

def preflight(source):
    records=verify_sources(source)
    desktop=desktop_sources(Path(source)/'qualified-desktop-source.zip')
    host='windows' if os.name=='nt' else 'linux' if platform.system()=='Linux' else None
    go=shutil.which('go');gofmt=str(Path(go).with_name('gofmt.exe' if os.name=='nt' else 'gofmt')) if go else None
    version=subprocess.check_output([go,'version'],env=native_environment(),text=True,timeout=10).strip() if go else None
    blockers=[]
    if host not in NATIVE or platform.machine().lower() not in ('x86_64','amd64'):blockers.append('Native Windows or Linux x86-64 build host required')
    if not version or not re.fullmatch(r'go version go1\.27\.3 '+str(host)+r'/amd64',version):blockers.append('Exact native Go 1.27.3 required')
    if not gofmt or not Path(gofmt).is_file():blockers.append('Matching gofmt missing')
    return {'sources':records,'desktop_source_blobs':len(desktop),'host':host,'go_version':version,'blockers':blockers,'scope':'Source verification and local toolchain readiness only.'}

def unpack(path,dest):
    # Inputs have already passed outer and internal hashes, paths, and file type checks.
    dest.mkdir(exist_ok=False)
    with zipfile.ZipFile(path) as z:
        for info in z.infolist():
            safe_name(info.filename);p=dest/info.filename
            p.parent.mkdir(parents=True,exist_ok=True)
            with p.open('xb') as f:f.write(z.read(info))

def build(source,out):
    source=Path(source).resolve(strict=True);out=Path(out).resolve()
    report=preflight(source);require(not report['blockers'],'; '.join(report['blockers']))
    require(not out.exists(),'Output directory already exists')
    host=report['host'];ext='.exe' if host=='windows' else ''
    go=shutil.which('go');gofmt=str(Path(go).with_name('gofmt'+ext))
    out.mkdir();outbin=out/'bin';outbin.mkdir()
    core=out/'maintenance-B';canonical=out/'canonical-v03'
    unpack(source/'canonical-maintenance-B-source.zip',core)
    unpack(source/'canonical-v03-source.zip',canonical)
    cmd=canonical/'cmd/ascendant-iv';cmd.mkdir(exist_ok=False)
    for n,raw in desktop_sources(source/'qualified-desktop-source.zip').items():
        if n.startswith(BRIDGE):(cmd/Path(n).name).write_bytes(raw.replace(b'\r\n',b'\n'))
    require(len(list(cmd.glob('*.go')))==4,'Bridge source incomplete')
    env=native_environment();env['GOCACHE']=str(out/'cache');env['GOMODCACHE']=str(out/'modcache')
    def run(argv,cwd):subprocess.run(argv,cwd=cwd,env=env,check=True,timeout=420)
    for name in ('evagalaxy-v03','eva-signerd','echo-receipt-review'):
        run([go,'build','-trimpath','-buildvcs=false','-o',str(outbin/(name+ext)),'./cmd/'+name],core)
    run([gofmt,'-w',*map(str,sorted(cmd.glob('*.go')))],canonical)
    run([go,'build','-trimpath','-buildvcs=false','-o',str(outbin/('genesis-chat'+ext)),'./cmd/ascendant-iv'],canonical)
    hashes={p.name:digest(p) for p in outbin.iterdir()}
    require(hashes==NATIVE[host],'Rebuilt native outputs do not match qualified binaries')
    # Confirm the original pinned source archives are intact after the build.
    verify_sources(source);desktop_sources(source/'qualified-desktop-source.zip')
    report.update(native_hashes=hashes,scope='Rebuilt native outputs match exact accepted hashes; no new native functional acceptance claimed.')
    with (out/'RESULT.json').open('x',encoding='utf-8') as f:json.dump(report,f,indent=2);f.write('\n')
    return report

def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=('preflight','build'));p.add_argument('source',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.mode=='build':
        if a.out is None:p.error('--out required for build')
        result=build(a.source,a.out)
    else:result=preflight(a.source)
    print(json.dumps(result,indent=2));return 2 if result['blockers'] else 0

if __name__=='__main__':raise SystemExit(main())
