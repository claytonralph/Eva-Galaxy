# SPDX-License-Identifier: Apache-2.0
"""Bundle a standalone UI from verified GENESIS native artifacts."""
import hashlib
import importlib.metadata as md
import json
import os
from pathlib import Path,PurePosixPath
import shutil
import subprocess
import sys
import zipfile
repo,previous,out,candidate=map(lambda x:Path(x).resolve(),sys.argv[1:])
platform="windows" if os.name=="nt" else "linux"
ext=".exe" if os.name=="nt" else ""
expected={"windows":"6c0331753e83bb8aa6b6ea5e194a480f25a03ac7c0b1229946cb465668fb3168","linux":"51443aaaa4b698d3eba1e3ed41968a9c77180fd54415e0a663afbbece61328a8"}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
archive=previous/("EVA-GALAXY-GENESIS-"+platform+"-amd64.zip")
assert sha(archive)==expected[platform]
out.mkdir(parents=True,exist_ok=False)
src=out/"input";src.mkdir()
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    rows=dict((p,h) for h,p in (line.split("  ",1) for line in z.read("SHA256SUMS.txt").decode().splitlines()))
    assert len(rows)==20 and len(z.namelist())==21 and set(z.namelist())==set(rows)|{"SHA256SUMS.txt"}
    for n,h in rows.items():
        q=PurePosixPath(n)
        assert not q.is_absolute() and ".." not in q.parts and "\\" not in n and q.as_posix()==n
        data=z.read(n);assert hashlib.sha256(data).hexdigest()==h
        dest=src/n;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
record=json.loads((src/"BUILD-RECORD.json").read_text())
assert record["source_commit"]=="17b457e7e8028034d8af5fd96ebd2e5137ba147e"
assert record["product_commit"]=="af1205ebc0089b520eda753b7ce7417d6352e6af"
assert record["maintenance_B_record"]["revised_manifest_sha256"]=="b36a87f02d72381d50bd31a91a6c6742e2025f49def34b0c3724412776ebab0e"
assert record["active_native_engine_hashes"][0]=={"linux":"6bf110f69ac8442642143a026158254975592b4f2b917fed4c8ec5b02c2562bb","windows":"3f7621558f5de410a69fe75d974cee9cc9a05ed70fd4d77f62418613f9fa03ab"}[platform]
assert record["source_line_endings"]=="LF"
assert record["bridge_source_sha256"]=={"main.go":"6c8be530fe0e0fb6aed5a440096e73c1b19752ae6947bec19f14b900f5020c73","main_test.go":"45068ee9a63c71c76c915ddcb387ffd0a0f5b9b01ee3046f758b1af33868ddb8"}
assert record["bridge_sha256"]=={"linux":"fff4c928fa16ba28a2002abd8b2b3a5ff78f6ced208d5c3563152c3734c70a1e","windows":"c11131dc734d48c3887ede1fb1ae2cd09b0622986715ba9571847fd7e7800fda"}[platform]
assert record["canonical_manifest_sha256"]=="1bcc2b0635a690fa1b1e8719d17cea3bfe6006faf0141ced01575f5c5a7067b1"
for n,h in zip(("evagalaxy-v03","eva-signerd","echo-receipt-review"),record["active_native_engine_hashes"]):assert sha(src/"bin"/(n+ext))==h
assert sha(src/"bin"/("genesis-chat"+ext))==record["bridge_sha256"]
# Check exact public LF, gofmt-formatted Git source against accepted bytes.
for n,h in record["bridge_source_sha256"].items():
    assert sha(src/"bridge-source"/n)==h
    assert sha(repo/"applications/genesis-product/bridge"/n)==h
# Adapt only external-process invocation in the copied, hash-verified UI.
for n in ("engine.py","chat_adapter.py","receipt_desktop.py"):
    file=src/n;assert sha(file)==rows[n]
    code=file.read_text(encoding="utf-8")
    assert "import subprocess" in code
    code=code.replace("import subprocess","import subprocess\nimport native_process",1).replace("subprocess.Popen(","native_process.popen(").replace("subprocess.run(","native_process.run(")
    file.write_text(code,encoding="utf-8")
# Replace only new secret-file creation in the standalone adapter.
engine=src/"engine.py"
code=engine.read_text(encoding="utf-8")
start=code.index("def create_secret_file(directory, secret):")
end=code.index("\ndef identity_args(",start)
code=code[:start]+"""def create_secret_file(directory, secret):
    from private_secret import create_secret_file as create_private
    return create_private(directory, secret)
\n"""+code[end:]
engine.write_text(code,encoding="utf-8")
for n in ("native_process.py","contacts.py","ascendant_ui.py","main.py","self_test.py","test_contacts.py","private_secret.py","migration.py","migration_test.py"):
    shutil.copy2(repo/"applications/ascendant"/n,src/n)
# Overlay candidate application code only after verifying the accepted package.
for name in ("chat_adapter.py","chat_desktop.py","ascendant_ui.py","self_test.py","test_transfer.py","main.py"):
    shutil.copy2(repo/"applications/ascendant-iv"/name,src/name)
newbridge=candidate/("ascendant-chat-v2"+ext)
candidate_record=json.loads((candidate/"BRIDGE-BUILD.json").read_text(encoding="utf-8"))
assert candidate_record["platform"]==platform
assert candidate_record["source_commit"]==os.environ.get("GITHUB_SHA","local")
assert candidate_record["canonical_archive_sha256"]=="b60590717fa125f3f17bb52dfaf2c00e2c9d21bbe30c4a3911aea0a0d167eba2"
assert candidate_record["canonical_manifest_sha256"]==record["canonical_manifest_sha256"]
assert candidate_record["canonical_files"]==513
assert candidate_record["application_protocol"]==2 and candidate_record["attachment_cap"]==8*1024*1024
assert candidate_record["reproducible_bridge"] is True
assert candidate_record["bridge_sha256"]==candidate_record["reproduced_bridge_sha256"]==sha(newbridge)
assert candidate_record["source_sha256_lf"]=={p.name:hashlib.sha256(p.read_bytes().replace(b"\r\n",b"\n")).hexdigest() for p in sorted((repo/"applications/ascendant-iv/bridge").glob("*.go"))}
assert set(candidate_record["compiled_source_sha256"])==set(candidate_record["source_sha256_lf"])
bridge=src/"bin"/("genesis-chat"+ext)
shutil.copy2(newbridge,bridge)
assert sha(bridge)==candidate_record["bridge_sha256"]
(src/"bin"/"BRIDGE-SHA256.txt").write_text(sha(bridge)+"  "+bridge.name+"\n",encoding="ascii")
(src/"ASCENDANT-IV-BRIDGE.json").write_text(json.dumps(candidate_record,indent=2)+"\n",encoding="utf-8")
subprocess.run([sys.executable,"-m","unittest","-v","test_contacts.py","test_transfer.py"],cwd=src,check=True,timeout=30)
subprocess.run([sys.executable,"-m","PyInstaller","--noconfirm","--clean","--onedir","--windowed","--noupx","--name","EVA-GALAXY","--distpath",str(out/"dist"),"--workpath",str(out/"work"),"--specpath",str(out),"--paths",str(src),str(src/"main.py")],cwd=src,check=True,timeout=240)
bundle=out/"dist/EVA-GALAXY"
# Materialise only symlinks whose targets remain inside the bundle. This
# preserves the regular-file manifest and Windows/Linux archive semantics.
for path in list(bundle.rglob("*")):
    if path.is_symlink():
        target=path.resolve(strict=True)
        assert target.is_relative_to(bundle) and target.is_file(),str(path)
        data=target.read_bytes();mode=target.stat().st_mode
        path.unlink();path.write_bytes(data);path.chmod(mode)
shutil.copytree(src/"bin",bundle/"bin")
for n in ("evagalaxy-v03","eva-signerd","echo-receipt-review","genesis-chat"):(bundle/"bin"/(n+ext)).chmod(0o755)
for n in ("LICENSE","NOTICE","BUILD-RECORD.json","ASCENDANT-IV-BRIDGE.json"):shutil.copy2(src/n,bundle/n)
shutil.copy2(repo/"applications/ascendant-iv/START-HERE.md",bundle/"START-HERE.md")
# Record the actual build dependencies and available licence files. This is
# an inventory, not clearance of distribution rights for all native libraries.
lic=bundle/"licenses";lic.mkdir()
inventory=[]
for dist in md.distributions():
    name=dist.metadata.get("Name","unknown");version=dist.version
    inventory.append({"name":name,"version":version,"license_expression":dist.metadata.get("License-Expression"),"license":dist.metadata.get("License")})
    if name.lower() not in ("pyinstaller","pyinstaller-hooks-contrib","altgraph","packaging","pefile","pywin32-ctypes","setuptools"):continue
    for i,file in enumerate(dist.files or []):
        if Path(str(file)).name.lower().startswith(("license","copying","notice")):
            source=dist.locate_file(file)
            if source.is_file():shutil.copy2(source,lic/(name+"-"+str(i)+"-"+source.name))
for i,path in enumerate((Path(sys.base_prefix)/"LICENSE.txt",Path(sys.base_prefix)/"lib/python3.12/LICENSE.txt",Path(sys.base_prefix)/"LICENSE")):
    if path.is_file():shutil.copy2(path,lic/("python-"+str(i)+".txt"))
import tkinter as tk
tcl=tk.Tcl()
inventory_record={"python":sys.version,"tcl":tcl.eval("info patchlevel"),"pyinstaller":md.version("pyinstaller"),"build_environment":sorted(inventory,key=lambda x:x["name"]),"scope":"Build environment and available licence inventory; not complete runtime dependency provenance or redistribution clearance."}
(bundle/"DEPENDENCY-INVENTORY.json").write_text(json.dumps(inventory_record,indent=2)+"\n",encoding="utf-8")
result={"platform":platform,"genesis_package_sha256":expected[platform],"genesis_native_record":record,"product_commit":os.environ.get("GITHUB_SHA","local"),"frozen_executable_sha256":sha(bundle/("EVA-GALAXY"+ext)),"candidate_bridge":candidate_record,"scope":"ASCENDANT IV candidate; verified prior package, separate v2 bridge; original engine, signer and reviewer unchanged; no reproducibility claim for PyInstaller runtime"}
(bundle/"ASCENDANT-BUILD.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print("ASCENDANT BUILD "+json.dumps(result),flush=True)
