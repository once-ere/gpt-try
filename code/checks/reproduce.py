"""Run all Python certificates and the local Maple worksheets from the project root.
Record the exact test group associated with each numbered Section 4 entry.
The columns map labels to executed groups. A group can have several assertions.
"""
from pathlib import Path
import sys,subprocess,csv,os
if not __debug__:raise RuntimeError("assertions required")
os.chdir(Path(__file__).resolve().parents[2])
cmaple=r"C:\Program Files\Maple 2025\bin.X86_64_WINDOWS\cmaple.exe"
reports={}
for name in ("lord","curvature","model","gravity","loops","extensions","witness",
             "matching","torsion","figures","response","pair.mpl","matching.mpl"):
    maple=name.endswith(".mpl")
    cmd=[cmaple,"-q","code/checks/"+name] if maple else [sys.executable,"code/checks/"+name+".py"]
    result=subprocess.run(cmd,check=True,timeout=300,capture_output=True)
    text=result.stdout.decode("utf-8","replace").strip().replace("\r\n","\n")
    if not text or result.stderr or ("PASS" not in text or "Error" in text) and maple:
        raise RuntimeError((name,text,result.stderr))
    reports[name]=text
    dest={"pair.mpl":"maple","matching.mpl":"matching-maple"}.get(name,name)
    Path("results",dest+".log").write_text(text+"\n",encoding="utf8")
    print(name,"PASS",flush=True)

# '07a' is separate from (4.7). Require an actual completed check group
# for each identifier. This mapping is deliberately independent of the prose.
checks={}
for name in ["lord","curvature"]:
    for line in reports[name].splitlines():
        group,info=line.split(" ",1)
        if group=="L5":continue  # Section 5, outside this numbering.
        for seq in group[1:].split(","):
            a,_,b=seq.partition("-")
            for i in range(int(a),int((b or a).rstrip("a"))+1):
                assert str(i) not in checks
                checks[str(i)]=(name+".py",group,info)
            if b.endswith("a"):checks[b.lstrip("0")]=(name+".py",group,info)
expected=[str(i) for i in range(1,52)]
expected.insert(7,"7a")
assert set(checks)==set(expected)
with open("results/section-four.csv","w",encoding="utf8",newline="") as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow(["equation","id","program","test_group","observed_result"])
    for i in expected:w.writerow(["(4."+i+")","L"+i,*checks[i]])
print("C.4 mapped all",len(expected),"numbered items including (4.7a)")
