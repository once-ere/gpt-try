"""Build and exercise independent Windows x64 research programs from the root.

Usage: python code/native.py [all|c|rust|wolfram]
An all build also compares every ordered eigenvalue, writes a SHA-256
inventory of the deliverables and archives just those files. No external data.
"""
from pathlib import Path
import argparse, csv, hashlib, io, json, math, os, subprocess, zipfile
import build

ROOT=Path(__file__).resolve().parent.parent
WS=r"C:\Program Files\Wolfram Research\WolframScript\wolframscript.exe"
C=Path("code/build/c-release")
R=Path("code/rust/target/release/dark-pair-check.exe")
W=Path("code/build/wolfram")
apps=["pair_checks","gravity_checks","geometry_checks"]

def run(*args, export=False):
    cmd=list(map(str,args))
    print("Running",cmd[0].split("\\")[-1],*cmd[1:],flush=True)
    env=os.environ.copy()
    if str(args[0])=="cargo":
        # Keep local Rust installation and user directory names out of the executables.
        env["RUSTFLAGS"]=env.get("RUSTFLAGS","")+" --remap-path-prefix="+str(Path.home())+"=/home --remap-path-prefix="+str(ROOT)+"=/project"
    if export: env["QG_EXPORT"]="1"
    else: env.pop("QG_EXPORT",None)
    result=subprocess.run(cmd,capture_output=True,timeout=300,env=env)
    out=result.stdout.decode("utf8","replace").replace("\r\n","\n")
    err=result.stderr.decode("utf8","replace").strip()
    if result.returncode:
        raise SystemExit((out+"\n"+err)[-3000:])
    if err:print(err[-450:])
    return out.replace(str(ROOT)+"\\",".\\").replace(ROOT.as_posix()+"/","./")

def record(name,out):
    Path("results",name+".log").write_text(out.strip()+"\n",encoding="utf8")

def rows(out,key):
    # Require all indices in their exact order. Do not drop repeated states.
    spectra=[[],[]]
    messages=[]
    for line in out.splitlines():
        if not line.startswith("LEVEL "):
            messages.append(line)
            continue
        _,h,k,z=line.split()
        row=spectra[["0.0","0.5"].index(h)]
        if int(k)!=len(row): raise ValueError("level index "+line)
        row.append(float(z))
    record(key,"\n".join(messages))
    return spectra

def c_program():
    run("cmake","-S","code/c","-B",C,"-G","Visual Studio 17 2022","-A","x64")
    run("cmake","--build",C,"--config","Release")
    report=run("ctest","--test-dir",C,"-C","Release","--verbose","--no-tests=error")
    if "3 tests" not in report and "out of 3" not in report:raise ValueError(report[-300:])
    record("c-release",report)
    return rows(run(C/"Release/gravity_checks.exe",export=True),"c-levels")

def rust_program():
    options=["--locked","--offline","--release","--manifest-path","code/rust/Cargo.toml"]
    run("cargo","build",*options)
    record("rust-tests",run("cargo","test",*options,"--","--test-threads=1"))
    return rows(run(R,export=True),"rust-release")

def wolfram_program():
    for job in ["independent","extension","spatial","build","verify"]:
        report=run(WS,"-file","code/wolfram/"+job+".wls")
        if "FAILED" in report or "::" in report:raise ValueError(report[-900:])
        record("wolfram-"+job,report)
    return [[float(x) for x in row] for row in csv.reader((W/"levels.csv").read_text(encoding="utf-8-sig").splitlines())]

def compare(*results):
    if any(len(r)!=2 or any(len(a)!=256 or not all(map(math.isfinite,a))
            or a!=sorted(a) for a in r) for r in results):raise ValueError("invalid spectrum")
    data=io.StringIO()
    writer=csv.writer(data,lineterminator="\n")
    writer.writerow(["source_E0","index","C_E0","Rust_E0","Wolfram_E0","spread_E0"])
    report=[]
    for h in [0,1]:
        distance=0.
        for i,t in enumerate(zip(*(r[h] for r in results))):
            delta=max(t)-min(t)
            if delta>1e-10:raise ArithmeticError((h,i,t))
            writer.writerow([h/2,i,*t,delta])
            distance=max(distance,delta)
        report.append(f"N1 h={h/2} 256 ordered levels matched. Maximum spread {distance:.4g} E0")
    Path("results/spectra.csv").write_text(data.getvalue(),encoding="ascii")
    print(*report,sep="\n")
    record("cross-language","\n".join(report))

def archive():
    # Explicit paths exclude all private notebooks, scans and toolchain caches.
    items=[(C/"Release"/(app+".exe"),"c/"+app+".exe") for app in apps]
    items+=[(R,"rust/"+R.name),(W/"QuantumGravity.mx","wolfram/QuantumGravity.mx")]
    for p in sorted(Path("code/wolfram").glob("QuantumGravity.*")):
        if p.suffix in (".nb",".wl"):items.append((p,"wolfram/"+p.name))
    for name in ["spectra.csv","cross-language.log","rust-release.log","rust-tests.log","c-release.log","wolfram-verify.log"]:
        items.append((Path("results",name),"results/"+name))
    archive=Path("code/build/QuantumGravity-Windows-x64.zip")
    hashes=[]
    with zipfile.ZipFile(archive,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for src,dest in items:
            data=src.read_bytes()
            if not data:raise ValueError(src)
            hashes.append(hashlib.sha256(data).hexdigest()+"  "+dest)
            z.writestr(dest,data)
        z.writestr("SHA256SUMS","\n".join(hashes)+"\n")
    with zipfile.ZipFile(archive) as z:
        if z.testzip():raise ValueError("archive CRC")
        for line in hashes:
            digest,path=line.split("  ")
            if hashlib.sha256(z.read(path)).hexdigest()!=digest:raise ValueError(path)
    print(archive,hashlib.sha256(archive.read_bytes()).hexdigest())

if __name__=="__main__":
    os.chdir(ROOT)
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target",nargs="?",choices=("all","c","rust","wolfram"),default="all")
    target=parser.parse_args().target
    data=json.loads(Path("claims.json").read_text(encoding="utf8"))
    build.gate(data,list(data))
    results=[fn() for name,fn in [("c",c_program),("rust",rust_program),("wolfram",wolfram_program)]
             if target in ("all",name)]
    if target=="all":
        compare(*results)
        archive()
