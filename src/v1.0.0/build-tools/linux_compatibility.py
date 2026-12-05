# SPDX-License-Identifier: Apache-2.0
"""Read-only ELF glibc symbol floor gate. Not a complete runtime compatibility test."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

VERSION=re.compile(r'[0-9]+(?:\.[0-9]+)+\Z')

def version(text):
    if not VERSION.fullmatch(text):raise ValueError('Invalid numeric glibc version')
    return tuple(int(part) for part in text.split('.'))

def required_versions(text):
    active=False;numeric=set();other=set()
    for line in text.splitlines():
        if line.startswith('Version needs section '):active=True;continue
        if line.startswith('Version ') and ' section ' in line:active=False
        if not active:continue
        for name in re.findall(r'\bName:\s+(GLIBC_[^\s]+)',line):
            value=name[len('GLIBC_'):]
            if VERSION.fullmatch(value):numeric.add(value)
            else:other.add(name)
    return sorted(numeric,key=version),sorted(other)

def check(root,target):
    root=Path(root)
    if not root.is_dir() or root.is_symlink():raise ValueError('Invalid payload root')
    limit=version(target);records=[]
    for path in sorted(root.rglob('*')):
        if path.is_symlink():raise ValueError('Unexpected payload symlink')
        if not path.is_file():continue
        with path.open('rb') as f:
            if f.read(4)!=b'\x7fELF':continue
        run=subprocess.run(['readelf','--version-info',str(path)],capture_output=True,text=True,
                           encoding='utf-8',errors='strict',timeout=15,check=True,
                           env={**os.environ,'LC_ALL':'C'})
        numeric,other=required_versions(run.stdout)
        floor=numeric[-1] if numeric else None
        exceeds=bool(floor and version(floor)>limit)
        records.append({'path':path.relative_to(root).as_posix(),'glibc_versions':numeric,
                        'glibc_floor':floor,'non_numeric_glibc_requirements':other,
                        'passes_target':not exceeds and not other})
    if not records:raise ValueError('No ELF binaries found')
    floors=[r['glibc_floor'] for r in records if r['glibc_floor']]
    return {'target_glibc':target,'elf_count':len(records),'maximum_numeric_glibc_requirement':max(floors,key=version) if floors else None,
            'blocking_binaries':[r['path'] for r in records if not r['passes_target']],
            'passes_numeric_and_named_glibc_gate':all(r['passes_target'] for r in records),
            'binaries':records,'scope':'Static glibc symbol requirements only; does not establish other ABI, dependency, loader, display or distro compatibility.'}

def main():
    p=argparse.ArgumentParser();p.add_argument('root');p.add_argument('--target',required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    result=check(a.root,a.target)
    with a.output.open('x',encoding='utf-8') as f:json.dump(result,f,indent=2,sort_keys=True);f.write('\n')
    print('ELF count',result['elf_count'],'maximum glibc requirement',result['maximum_numeric_glibc_requirement'],'blocking binaries',len(result['blocking_binaries']))
    sys.exit(0 if result['passes_numeric_and_named_glibc_gate'] else 2)
if __name__=='__main__':main()
