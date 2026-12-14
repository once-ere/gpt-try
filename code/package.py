"""Make a local author handoff. No network requests or submission actions.

Run from the root after build.py and verify.py. Only the main article, five
reader supplements and their figure assets enter the paper archives. The
letter and author information remain separate. Other private inputs are
never traversed. The independent binary release is checked in place.
"""
from pathlib import Path
from hashlib import sha256
import json
from zipfile import ZipFile, ZIP_DEFLATED
import build
import csv

out=Path("build/submission")
out.mkdir(exist_ok=True,parents=True)
records=json.loads(Path("claims.json").read_text(encoding="utf8"))
build.gate(records,list(records))

def check(test,message):
    if not test:raise RuntimeError(message)

def read_zip(path):
    with ZipFile(path) as z:
        check(z.testzip() is None,"CRC failure")
        check(len(set(z.namelist()))==len(z.namelist()),"duplicate member")
        return {p:z.read(p) for p in z.namelist()}

def make_zip(stem,members):
    path=out/(stem+".zip")
    with ZipFile(path,"w",ZIP_DEFLATED) as arch:
        for name in sorted(members):
            arch.writestr(name,members[name])
    check(read_zip(path)==members,"archive has a different payload")
    print(stem,len(members),"members verified")
    return path

def files(names):
    entries={}
    for name in names:
        for ext in [".tex",".pdf"]:
            p=Path("documents",name+ext)
            check(p.is_file() and p.stat().st_size>100,"missing "+str(p))
            entries[p.as_posix()]=p.read_bytes()
        for row in records[name]["records"]:
            if row["role"].startswith("fig-"):
                p=Path("figures",row["role"][4:]+".pdf")
                entries[p.as_posix()]=p.read_bytes()
    return entries

if __name__=="__main__":
    # Check the shipped native package even when a later build has a new
    # timestamp or a different installation-specific Wolfram image.
    release=Path("code/releases/QuantumGravity-Windows-x64.zip")
    data=read_zip(release)
    sums=data.pop("SHA256SUMS").decode("ascii").splitlines()
    expect={p:h for h,p in (line.split("  ",1) for line in sums)}
    check(expect=={p:sha256(payload).hexdigest() for p,payload in data.items()},"binary inventory mismatch")
    for path,blob in data.items():
        if path.endswith((".wl",".nb")):check(Path("code",path).read_bytes()==blob,path)
        if path.endswith(".exe"):check(blob[:2]==b"MZ",path)
        if path.endswith("spectra.csv"):check(Path(path).read_bytes()==blob,path)
    print("Verified binary release members",len(data))
    with open("results/spectra.csv",newline="") as f:
        levels=list(csv.DictReader(f))
    check(len(levels)==512,"number of energy records")
    for i,entry in enumerate(levels):
        check((float(entry["source_E0"]),int(entry["index"]))==((i//256)/2,i%256),"ordered index")
        values=[float(entry[lang+"_E0"]) for lang in ("C","Rust","Wolfram")]
        check(max(values)-min(values)==float(entry["spread_E0"])<=1e-10,"cross-language error")
    main=files(["Toward-Quantum-Gravity"])
    check(len(main)==13,"expected eleven figure assets")
    supplementary=files(["Lord-study","Spinor-and-gauge-sector","Gravitation","Pairing","Reproduction"])
    paper=make_zip("Article",main)
    extra=make_zip("Supplemental-Material",supplementary)
    author={p.name:p.read_bytes() for p in [paper,extra]}
    for name in ["Cover-letter","Submission-information"]:
        for ext in [".md",".pdf",".tex"]:
            path=Path("documents",name+ext)
            author[path.name]=path.read_bytes()
    author["SHA256SUMS"]="".join(sha256(v).hexdigest()+"  "+k+"\n" for k,v in author.items()).encode("ascii")
    make_zip("Toward-Quantum-Gravity-Author",author)
    print("Release SHA256",sha256(release.read_bytes()).hexdigest())
