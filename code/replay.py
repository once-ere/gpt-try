"""Run only the pinned, locally authored Windows x64 release in isolation.

All members are hashed before any executable starts. This program is for
testing this specific archived build, not for running arbitrary ZIP files.
"""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from tempfile import TemporaryDirectory
import json,subprocess
import build,native
release=Path("code/releases/QuantumGravity-Windows-x64.zip")
digest="cbd9b9eee5b313d3dcb26cbe6ab8731ce86c723a1383e40d195e09b3f3f59d8d"
records=json.loads(Path("claims.json").read_text(encoding="utf8"))
build.gate(records,list(records))
blob=release.read_bytes()
if sha256(blob).hexdigest()!=digest:raise ValueError("unexpected release")
print("Release SHA256",digest,flush=True)

def run(*args):
    proc=subprocess.run(list(map(str,args)),cwd=root,timeout=300,capture_output=True)
    text=proc.stdout.decode("utf8","replace").strip().replace("\r\n","\n")
    if proc.returncode or "::" in text:
        raise ValueError((proc.returncode,text[-1000:],proc.stderr[-500:]))
    return text

Path("code/build").mkdir(exist_ok=True)
with TemporaryDirectory(dir="code/build") as directory:
    root=Path(directory).resolve()
    import io
    with ZipFile(io.BytesIO(blob)) as z:
        z.extractall(root)
    for line in (root/"SHA256SUMS").read_text().splitlines():
        expected,name=line.split("  ")
        if sha256((root/name).read_bytes()).hexdigest()!=expected:raise ValueError(name)
    for app in native.apps:
        result=run(root/"c"/(app+".exe"))
        lines=(root/"results/c-release.log").read_text(encoding="utf8").splitlines()
        if not result or any(not any(row.endswith(msg) for row in lines) for msg in result.splitlines()):
            raise ValueError(app)
        print("Released C executable matches archived output:",app,flush=True)
    result=run(root/"rust/dark-pair-check.exe")
    if result!=(root/"results/rust-release.log").read_text(encoding="utf8").strip():
        raise ValueError("Rust output mismatch")
    print("Released Rust executable matches archived output",flush=True)
    # Test the dump before any package source is read. The second command
    # uses another kernel, so the notebook has to load its own package.
    image=run(native.WS,"-code",'Get["wolfram/QuantumGravity.mx"]; If[TrueQ[QuantumGravity'+"`"+'VerifyBuild[]],Print["MX PASS"],Exit[5]]')
    if "MX PASS" not in image:raise ValueError(image)
    print("Released Wolfram native image passed",flush=True)
    report=run(native.WS,"-file",Path("code/wolfram/replay.wls").resolve())
    if "six inputs evaluated" not in report:raise ValueError(report)
    print(report.splitlines()[-1])
