"""Run at checkout root after building. The tamper test uses isolated copies.
Requires Git and Poppler's pdfinfo and pdftoppm. No source file is changed.
"""
from pathlib import Path
import json
import csv
import re
import subprocess
import tempfile
import build

def run(*args):
    return subprocess.check_output(args, text=True, errors="replace")

def expect_refusal(data, name):
    try:
        build.gate(data,[name])
    except SystemExit as error:
        print('Refusal test passed:',error)
        return
    raise RuntimeError('Gate accepted unregistered input')

def main():
    records=json.loads(Path("claims.json").read_text(encoding="utf8"))
    build.gate(records,list(records))
    counted=0
    revisions=set()
    for name,book in records.items():
        for row in book['records']:
            counted+=1
            if row['status']=='computed':
                if not row.get('checks'):raise RuntimeError(name)
                revisions.update(row['checks'].values())
            elif row['status'] not in ['cited','assumed']:raise RuntimeError(name)
    print('Registered records',counted)
    # Check the numbered source audit against the executed group index.
    with open("results/section-four.csv",encoding="utf8") as input_file:
        rows=list(csv.DictReader(input_file))
    expected={"L"+str(i) for i in range(1,52)}|{"L7a"}
    if len(rows)!=52 or {r["id"] for r in rows}!=expected:raise RuntimeError("Section 4 coverage")
    for name in ["Lord-study","Handoff","Task-record"]:
        cited={k for r in records[name]["records"] for k in r.get("checks",{})}
        if expected-cited:raise RuntimeError((name,expected-cited))
    print("52 Section 4 items linked to executed test groups and three records")
    for ext in [".md",".tex",".pdf"]:
        if {p.stem for p in build.P.glob("*"+ext)}!=set(records):
            raise RuntimeError("document inventory mismatch "+ext)
    for name in records:
        if not name.endswith("-provenance") and name+"-provenance" not in records:
            raise RuntimeError("missing provenance for "+name)
        for r in records[name]["records"]:
            if any(old in r["text"] for old in ["code/checks/c ","code/checks/rust/","code/checks/independent.wls"]):
                raise RuntimeError("obsolete check path in "+name)
    article=(build.P/"Toward-Quantum-Gravity.tex").read_text(encoding="utf8")
    figures=re.findall(r'\{[.][.]/figures/([^}]+)\.pdf\}',article)
    if len(set(figures))!=11 or len(figures)!=11:raise RuntimeError("article figure inventory")
    for figure in figures:
        for ext in [".png",".pdf"]:
            if not Path("figures",figure+ext).is_file():raise RuntimeError(figure)
    print("Document trios, companion provenance and 11 figure pairs verified")
    for rev in sorted(revisions):
        run("git","rev-parse","--verify",rev+"^{commit}")
    original=build.P
    Path("build").mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir="build") as tmp:
        try:
            build.P=Path(tmp)
            name='Toward-Quantum-Gravity'
            for ext,content in build.render(name,records[name]).items():
                (build.P/(name+ext)).write_text(content,encoding="utf8")
            build.gate(records,[name])
            with (build.P/(name+".tex")).open('a',encoding="utf8") as f:
                f.write("Unregistered sentence.\n")
            expect_refusal(records,name)
            (build.P/"unregistered.tex").write_text("extra",encoding="utf8")
            expect_refusal(records,name)
        finally:
            build.P=original
    total=0
    view=Path("build")/"review"
    view.mkdir(exist_ok=True)
    for name in records:
        pdf=original/(name+'.pdf')
        info=run("pdfinfo",str(pdf))
        pages=int(next(x for x in info.splitlines() if x.startswith("Pages:")).split()[-1])
        if pages<1:raise RuntimeError(name)
        run("pdftoppm","-scale-to","490","-png",str(pdf),str(view/name))
        total+=pages
        print(name,pages)
    print("Rendered pages",total)
    for path in run("git","ls-files").splitlines():
        if path.startswith('code/'):continue
        if Path(path).suffix.lower() in {".py",".c",".rs",".wls",".m",".mpl",".toml",".ps1",".sh",".lock",".wl",".nb",".zip",".exe",".mx"} or path.endswith('CMakeLists.txt'):
            raise RuntimeError("Misplaced source: "+path)
        if path.lower().endswith('general relativity from gauge invariance.pdf'):
            raise RuntimeError("Source scan must stay outside the repository")
    print("Tracked code placement OK")
if __name__=="__main__":
    main()
