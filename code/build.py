"""Reproducible document builder. Enrollment and verification are separate.
Every paragraph and caption has a frozen ledger entry. Headings, bibliography
and metadata are frozen too. Only 'enroll' may change the claims ledger.
"""
from pathlib import Path
import sys, re, json, subprocess, shutil, hashlib
from source import books
P=Path('documents')
P.mkdir(exist_ok=True)
commits=dict(M='033ae72',C='c2559f9',R='c2559f9',P='c2559f9',L='172a350',
             G='7cffb17',O='b7e946f',F='9e8d0f7',X='d4ddeaa',W='4197f03',Y='4197f03',D='1339293')
ranges=dict(M=5,G=5,L=51,O=3,X=4,W=22,Y=3,D=3)
ids={a+str(i) for a,n in ranges.items() for i in range(1,n+1)}
ids.update(('L7a','L5S','F','C2','C5','P2','P4','P5','R5'))
# The first verifying commit is keyed by check, including extensions to
# existing language namespaces. Rebuilds need not rewrite historical IDs.
added={}
for rev,spans in {
    "42bcfdc":[("T",1,4),("U",1,5)],
    "19ac8c2":[("C",6,8),("R",6,8)],
    "dc6d70e":[("V",1,4)],
    "47072da":[("C",9,11)],
    "05082ef":[("R",9,10)],
    "8c646c6":[("S",1,6),("N",1,1)],
    "8c3a9c9":[("R",11,12)],
    "22ac568":[("A",1,6)],
    "4632164":[("A",7,7)]
}.items():
    for prefix,lo,hi in spans:
        for no in range(lo,hi+1):added[prefix+str(no)]=rev
ids.update(added)
# Non-physics entries carry an explicit editorial or convention assumption.
def parse(name,title,src):
    rows=[]
    for line in src.strip().splitlines():
        if not line.strip(): continue
        key,sep,body=line.strip().partition('|')
        if not sep or not body:raise ValueError(line)
        if key in ['#','##','app','ref','meta','def','assume','code','note']:
            entry={'status':'assumed','role':key,'text':body}
        else:
            mode='text'
            if key.startswith('!'):
                mode,key=key[1:].split(':')
            checks=key.split(',')
            if set(checks)-ids:raise ValueError(line)
            entry={'status':'computed','checks':{v:(added[v] if v in added else '1339293' if v=='P5' else commits[v[0]]) for v in checks},'role':mode,'text':body}
        rows.append(entry)
    return {'title':title,'records':rows}
def register():
    return {k:parse(k,*v) for k,v in books.items()}
def escaped(t):
    parts=re.split(r'(\\\[.*?\\\]|\$[^$]*\$)',t)
    if len(parts)%2==0: raise ValueError(t)
    for k in range(0,len(parts),2):
        parts[k]=re.sub(r'([%#_&])',r'\\\1',parts[k])
    return ''.join(parts)
def render(name,book):
    title=book['title']
    main=name=='Toward-Quantum-Gravity'
    head=(r'\documentclass[aps,prd,twocolumn,superscriptaddress,nofootinbib,floatfix,longbibliography]{revtex4-2}' if main else
          r'\documentclass[11pt]{article}'+'\n'+r'\usepackage[letterpaper,margin=1in]{geometry}')
    tex=[head,r"""\usepackage{amsmath,amssymb,graphicx,xcolor}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[breaklinks=true,colorlinks=true,linkcolor=black,urlcolor=blue,citecolor=black]{hyperref}
\definecolor{ink}{RGB}{28,75,95}
\newcommand{\checkid}[1]{{\normalfont\scriptsize\color{ink}[#1]}}
\setlength{\emergencystretch}{1.8em}
\allowdisplaybreaks
\begin{document}"""]
    if not main:
        tex.extend([r'\setlength{\parindent}{0pt}\setlength{\parskip}{4pt plus 1pt}',
                    r'{\color{ink}\small\bfseries PROJECT QuantumGravity\par}\vspace{3pt}',
                    r'{\raggedright\LARGE\bfseries '+escaped(title)+r'\par}\vspace{5pt}\hrule\vspace{4pt}'])
    else:
        tex.extend([r'\makeatletter',r'\newenvironment{fixedfigure}{\par\addvspace{6pt}\noindent\begin{minipage}{\linewidth}\def\@captype{figure}}{\end{minipage}\par\addvspace{6pt}}',r'\makeatother'])
        tex.extend([r'\title{Toward Quantum Gravity}',r'\author{Patrick Lee Nash, Ph.D.}',r'\affiliation{PROJECT QuantumGravity}'])
    md=['# '+title,'Patrick Lee Nash, Ph.D.\n\nPROJECT QuantumGravity' if main else 'PROJECT QuantumGravity']
    if main or (len(book['records'])>20 and not name.endswith('-provenance')):
        md+=['## Contents','\n'.join('- '+r['text'] for r in book['records'] if r['role']=='#')]
        if not main:tex.append(r'\tableofcontents')
    refs=[]
    for row in book['records']:
        role=row['role']; b=row['text']
        key=', '.join(row.get('checks',{}))
        tag=r' \checkid{'+key+'}' if key else ''
        mtag=' **['+key+']**' if key else ''
        if role in ['#','##']:
            tex.append(('\\section{' if role=='#' else '\\subsection{')+escaped(b)+'}')
            md.append('#'+role+' '+b)
        elif role=='app':
            tex.append(r'\appendix')
            md.append('## Appendices')
        elif role=='ref':
            refs.append(b)
        elif role=='code':
            tex.append('\\begin{verbatim}\n'+b.replace('~','\n')+'\n\\end{verbatim}')
            md.append(''+chr(96)*3+'powershell\n'+b.replace('~','\n')+'\n'+chr(96)*3)
        elif role.startswith('fig-'):
            fig=role[4:]
            env='fixedfigure' if main else 'figure'
            placement='' if main else '[!htbp]'
            tex.append(r'\begin{'+env+'}'+placement+r'\centering\includegraphics[width='+('0.88' if main else '0.58')+r'\linewidth]{../figures/'+fig+r'.pdf}\caption{'+escaped(b)+tag+r'}\end{'+env+'}')
            md.append('!['+fig+'](../figures/'+fig+'.png)\n\n'+b+mtag)
        else:
            label={'def':'Definition. ','assume':'Assumption. ','note':'NOT COMPUTED. '}.get(role,'')
            para=escaped(label+b)
            if role=='abstract':tex.append(r'\begin{abstract}'+para+tag+r'\end{abstract}\maketitle\tableofcontents')
            else:tex.append(para+tag+'\n')
            md.append(label+b.replace(r'\[','\n\n$$').replace(r'\]','$$\n\n')+mtag)
    if refs:
        tex.append(r'\begin{thebibliography}{99}')
        md.append('## References')
        for j,r in enumerate(refs,1):
            tex.append(r'\bibitem{r'+str(j)+'} '+escaped(r))
            md.append(str(j)+'. '+r)
        tex.append(r'\end{thebibliography}')
    tex.append(r'\end{document}')
    return {'.tex':'\n'.join(tex)+'\n','.md':'\n'.join(x.rstrip() for x in '\n\n'.join(md).splitlines())+'\n'}
def gate(data,names):
    if register()!=data:sys.exit("Unregistered source or changed ledger")
    unknown={p.stem for p in P.glob('*.tex')}-set(data)
    if unknown:sys.exit('Unregistered document: '+str(unknown))
    for name in names:
        for ext,expected in render(name,data[name]).items():
            if (P/(name+ext)).read_text(encoding='utf-8')!=expected:sys.exit("Ledger mismatch in "+name+ext)
    print("Ledger exact match",len(names),"documents",flush=True)
def compile_book(data,name):
    out=Path('build')/name
    out.mkdir(parents=True,exist_ok=True)
    for iteration in range(3):
        gate(data,[name])
        cmd=['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory='+str(out.resolve()),name+'.tex']
        run=subprocess.run(cmd,cwd=P,capture_output=True,timeout=340)
        if run.returncode:
            print((run.stdout+run.stderr).decode(errors='replace')[-1800:])
            sys.exit(1)
    log=(out/(name+'.log')).read_text(errors='replace')
    for issue in re.findall(r'Overfull[^\n]+|LaTeX Warning:[^\n]+',log):print(name,issue)
    # A viewer may hold a read lock. Only reuse the viewed copy after
    # verifying identical content, including fonts, page streams and layout.
    dest=P/(name+'.pdf')
    fresh=out/(name+'.pdf')
    def normalized(path):
        data=path.read_bytes()
        data=re.sub(rb'/(CreationDate|ModDate) \(D:\d{14}[^)]*\)',rb'/\1',data)
        return re.sub(rb'/ID\s*\[\s*<[0-9A-Fa-f]+>\s*<[0-9A-Fa-f]+>\s*\]',b'/ID',data)
    if dest.exists() and normalized(dest)==normalized(fresh):
        print("No content change",name,flush=True)
    else:
        shutil.copyfile(fresh,dest)
    print('compiled',name,flush=True)
if __name__=='__main__':
    ledger=Path('claims.json')
    command=sys.argv[1]
    if command=='enroll':
        ledger.write_text(json.dumps(register(),indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        sys.exit()
    data=json.loads(ledger.read_text(encoding='utf-8'))
    names=sys.argv[2:] or list(data)
    if command=='emit':
        if register()!=data:sys.exit("Unregistered text")
        for name in names:
            for ext,t in render(name,data[name]).items():(P/(name+ext)).write_text(t,encoding='utf-8')
    gate(data,names)
    if command=='build':
        for n in names:compile_book(data,n)

