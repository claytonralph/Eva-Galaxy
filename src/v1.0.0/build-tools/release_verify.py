# SPDX-License-Identifier: Apache-2.0
"""Offline verification of the exact v1.0 desktop RCs. No release authorization."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import zipfile

ROOT = 'EVA-GALAXY/'
PINS = {
    'windows': ('EVA-GALAXY-v1.0.0-RC-Windows-x64.zip', '12ec1c65cd281623e291e3e8a49a556bdbf83489ae2c6d236e6da610a5b2b23d', 1035),
    'linux': ('EVA-GALAXY-v1.0.0-RC-Linux-x64.zip', '4a923cf5a1e245b408ceedeaaf7231d2454c6f23100a94226d83b0319f738aa7', 438),
}
NATIVE = {
    'windows': {'evagalaxy-v03.exe':'3f7621558f5de410a69fe75d974cee9cc9a05ed70fd4d77f62418613f9fa03ab','eva-signerd.exe':'95f5853b6daf1391b85f3356aae6b4e14063d2fd49157ba1af213b1220afa5e6','echo-receipt-review.exe':'c498169ba6c5215af6380a57937e99bde46c65275a08ee9eb59438a4e37f6998','genesis-chat.exe':'838ed85889dfa83d0f5113bcace415313018c1fccd1904ffaf7538547b35f224'},
    'linux': {'evagalaxy-v03':'6bf110f69ac8442642143a026158254975592b4f2b917fed4c8ec5b02c2562bb','eva-signerd':'9f2714af9c91247d5409671c002f78dbd6e50da92a42a3aac9c471ff0d274e2d','echo-receipt-review':'5b11116fc85f16da267fb572d9738a94c5a9558d605b75b86d9e81391495ff03','genesis-chat':'433171a226bf07a900777595558763471321e79565947a076999e670505cf543'},
}
LAUNCHER = {'windows':('EVA-GALAXY.exe','79ca623524251c4d286467b20eabb057c66fd3c3f6c072a85d5e3410eb62af08'), 'linux':('EVA-GALAXY','1734c28b7804c3428500b212b963d162fa97b19e87fab45538c5a7c3454f6a53')}
SOURCE = {
 'canonical-v03-source.zip':('b60590717fa125f3f17bb52dfaf2c00e2c9d21bbe30c4a3911aea0a0d167eba2','1bcc2b0635a690fa1b1e8719d17cea3bfe6006faf0141ced01575f5c5a7067b1',513),
 'canonical-maintenance-B-source.zip':('e43fadaf27e97918bb5b0bfe58ea509d860b6519967967e32eeb3814a945ba8b','b36a87f02d72381d50bd31a91a6c6742e2025f49def34b0c3724412776ebab0e',514),
}
MAX_TOTAL=512*1024**2

def require(ok,msg):
    if not ok: raise ValueError(msg)

def sha(data): return hashlib.sha256(data).hexdigest()
def digest(path):
    with Path(path).open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()

def safe_name(n, windows=False):
    p=PurePosixPath(n)
    require(n and not p.is_absolute() and p.as_posix()==n and '..' not in p.parts and '\\' not in n and ':' not in n and not any(ord(c)<32 or ord(c)==127 for c in n),'Unsafe member path')
    if windows:
        for part in p.parts:
            require(not part.endswith(('.', ' ')) and not re.search(r'[<>"|?*]',part) and not re.fullmatch(r'(?i)(CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])',part.split('.')[0]),'Windows-unsafe member path')
    return n

def manifest(raw,windows=False):
    require(len(raw)<=4*1024**2,'Oversized manifest')
    rows={}; seen=set()
    for line in raw.decode('utf-8').splitlines():
        m=re.fullmatch(r'([a-f0-9]{64})  (.+)',line)
        require(m is not None,'Malformed manifest')
        h,n=m.groups();safe_name(n,windows)
        key=n.casefold() if windows else n
        require(key not in seen,'Duplicate manifest path')
        seen.add(key);rows[n]=h
    require(bool(rows),'Empty manifest')
    return rows

def members(z,windows=False):
    out={}; seen=set();total=0
    for x in z.infolist():
        n=safe_name(x.filename,windows)
        key=n.casefold() if windows else n
        require(key not in seen,'Duplicate ZIP member')
        seen.add(key)
        mode=x.external_attr>>16
        require(not x.is_dir() and stat.S_IFMT(mode) in (0,stat.S_IFREG) and not x.flag_bits&1,'Nonregular or encrypted ZIP member')
        total+=x.file_size;require(total<=MAX_TOTAL,'ZIP payload limit exceeded')
        out[n]=x
    return out

def verify_archive(path,pin,count,manifest_name,prefix='',windows=False,manifest_pin=None):
    require(digest(path)==pin,'Archive pin mismatch: '+Path(path).name)
    with zipfile.ZipFile(path) as z:
        all_members=members(z,windows)
        name=prefix+manifest_name
        require(name in all_members and all_members[name].file_size<=4*1024**2,'Missing or oversized manifest')
        raw=z.read(name)
        if manifest_pin: require(sha(raw)==manifest_pin,'Manifest pin mismatch')
        rows=manifest(raw,windows)
        require(len(rows)==count,'Wrong payload count')
        require(set(all_members)=={prefix+n for n in rows}|{name},'ZIP and manifest membership differ')
        for n,h in rows.items():
            with z.open(prefix+n) as f: actual=hashlib.file_digest(f,'sha256').hexdigest()
            require(actual==h,'Payload hash mismatch: '+n)
    return rows

def verify_portable(assets,platform):
    name,pin,count=PINS[platform];path=Path(assets)/name
    rows=verify_archive(path,pin,count,'SHA256SUMS.txt',ROOT,platform=='windows')
    exe,h=LAUNCHER[platform];require(rows.get(exe)==h,'Desktop launcher pin mismatch')
    for n,h in NATIVE[platform].items(): require(rows.get('bin/'+n)==h,'Native tool pin mismatch')
    with zipfile.ZipFile(path) as z:
        if platform=='linux':
            for n in [exe]+['bin/'+n for n in NATIVE[platform]]:
                require(z.getinfo(ROOT+n).external_attr>>16 & 0o111,'Linux executable permission missing')
        require('RELEASE-STATUS.md' in rows and 'VERSION.txt' in rows,'Release metadata missing')
    return {'platform':platform,'archive_sha256':pin,'payload_files':count,'native_pins':len(NATIVE[platform]),'launcher_pin':True}

def verify_sources(source):
    result=[]
    for name,(pin,mp,count) in SOURCE.items():
        verify_archive(Path(source)/name,pin,count,'CANONICAL-SHA256SUMS.txt',manifest_pin=mp)
        result.append({'name':name,'sha256':pin,'source_files':count})
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('release_root',type=Path);a=p.parse_args()
    root=a.release_root
    result={'portable':[verify_portable(root/'assets',x) for x in PINS], 'source':verify_sources(root/'source-review'), 'scope':'Pinned bytes and manifest verification only. Not a signature, legal clearance, native execution or public release authorization.'}
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
