# SPDX-License-Identifier: Apache-2.0
import hashlib,json,os,sys,zipfile
from pathlib import Path
out=Path(sys.argv[1]).resolve();bundle=out/"dist/EVA-GALAXY"
platform="windows" if os.name=="nt" else "linux"
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
files=sorted(p for p in bundle.rglob("*") if p.is_file())
assert all(not p.is_symlink() for p in bundle.rglob("*"))
manifest=bundle/"SHA256SUMS.txt"
assert not manifest.exists()
manifest.write_bytes("".join(sha(p)+"  "+p.relative_to(bundle).as_posix()+"\n" for p in files).encode())
archive=out/("EVA-GALAXY-ASCENDANT-"+platform+"-amd64.zip")
with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in sorted(files+[manifest]):
        info=zipfile.ZipInfo("EVA-GALAXY/"+p.relative_to(bundle).as_posix(),date_time=(2026,12,4,0,0,0))
        info.create_system=3;info.external_attr=(p.stat().st_mode&0xffff)<<16
        info.compress_type=zipfile.ZIP_DEFLATED
        z.writestr(info,p.read_bytes())
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and len(z.namelist())==len(files)+1
    for l in manifest.read_text().splitlines():
        h,n=l.split("  ",1);assert hashlib.sha256(z.read("EVA-GALAXY/"+n)).hexdigest()==h
(out/"PACKAGE-SHA256.txt").write_text(sha(archive)+"  "+archive.name+"\n",encoding="ascii")
print("ASCENDANT PACKAGE "+json.dumps({"name":archive.name,"sha256":sha(archive),"bytes":archive.stat().st_size,"files":len(files)}),flush=True)
