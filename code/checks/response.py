"""Certificates and figures for the frozen source, scalar normal modes,
gauge stress, spin projection and the neutral global lattice ansatz.
All distances are in lattice spacings and energies in E0 unless noted.
"""
from pathlib import Path
from math import comb
import sympy as s
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
if not __debug__:raise RuntimeError("assertions required")
Q=s.Rational
half=Q(1,2)
def sector(b,r,j):
    k=list(range(r,5-b-r))
    h=s.diag(*[z+half*b-(z-r)*(5-b-r-z) for z in k])
    for i,z in enumerate(k[:-1]):
        h[i,i+1]=h[i+1,i]=-j*s.sqrt((4-b-r-z)*(z+1-r))
    copies=2**b*comb(4,b)*(comb(4-b,r)-(comb(4-b,r-1) if r else 0))
    return h,copies
# Two exact eigenvectors in the reflection-symmetric, fully active block.
H=sector(0,0,half)[0]
lo=-(5+s.sqrt(33))/2
hi=-(3+s.sqrt(13))/2
vg=s.Matrix([1,-lo,s.sqrt(6)*lo/(4+lo),-lo,1])
ve=s.Matrix([1,-hi,0,hi,-1])
for vec,en in [(vg,lo),(ve,hi)]:
    assert (H*vec-vec*en).applyfunc(s.simplify)==s.zeros(5,1)
assert s.expand(vg.dot(ve))==0
# Exact isolation using an integer interval-counting polynomial.
z=s.Symbol("z")
blocks=[sector(b,r,half) for b in range(5) for r in range((4-b)//2+1)]
assert sum(len(h.diagonal())*m for h,m in blocks)==256
for i,(h,m) in enumerate(blocks):
    p=h.charpoly(z).as_poly()
    assert p.count_roots(-s.oo,-3)==(2 if i==0 else 0)
    if not i:assert m==1
assert lo<hi and hi<-3
print("A1 exact ordered eigenpairs",lo,hi,"gap",float(hi-lo))
# Test the common stationary equations from the three different variables.
x,j,g,xi,n,k=s.symbols("x j G xi n k",positive=True)
e=s.sqrt(x*x+xi*xi)
hs=(x-j)**2/g+xi-e
cjt=xi-e+2*(x-j)*k-g*k*k
ks=xi*n-g*k*k-2*j*k
rel={n:1-xi/e,k:x/(2*e),j:x-g*x/(2*e)}
for expr in (hs.diff(x),cjt.diff(k),cjt.diff(x),hs-cjt,ks-hs,4*k*k-n*(2-n)):
    assert s.simplify(expr.subs(rel,simultaneous=True))==0
f=s.sqrt(n*(2-n))/2
assert s.simplify(ks.subs(k,f).diff(n).subs({n:1-xi/e,j:x-g*x/(2*e)}))==0
assert s.simplify(ks.subs(k,f).diff(n,2)-g/2-j/(2*(n*(2-n))**Q(3,2))*2)==0
print("A2 frozen source stationarity, equality, positive density curvature")
# Restricted propagator families must be differentiated along k(x).
k_of_x=x/(2*e)
kp=k_of_x.diff(x)
assert s.simplify(kp-xi**2/(2*e**3))==0
assert s.simplify(cjt.subs(k,k_of_x).diff(x)-2*kp*(x-j-g*k_of_x))==0
assert s.simplify(hs.diff(x)-2*(x-j-g*k_of_x)/g)==0
print("A7 derivative along the CJT propagator family and HS gradient agree at the root")
# Expand only degree two using one scale variable. This includes the
# determinant term and keeps the symmetric tensor norm canonical.
v=s.symbols("v:10",real=True)
a,b,c,d,u,t,r,o,l,m=v
p=s.Symbol("p",real=True)
h=s.Matrix([a+s.I*b,1+c+s.I*d])/s.sqrt(2)
D=s.Matrix([[(u+s.I*t)/s.sqrt(2),(r+s.I*o)/2],[(r+s.I*o)/2,(1+l+s.I*m)/s.sqrt(2)]])
diff=D-s.sqrt(2)*h*h.T
V=((h.H*h)[0]-half)**2+s.trace(diff.H*diff)+D.det()*D.det().conjugate()
series=V.subs({y:p*y for y in v}).expand()
assert series.coeff(p,0)==series.coeff(p,1)==0
K=s.hessian(series.coeff(p,2),v)
assert K.eigenvals()=={0:3,3:2,5:1,Q(3,2):2,(7-s.sqrt(41))/2:1,(7+s.sqrt(41))/2:1}
assert K.extract([2,8],[2,8])==s.Matrix([[6,-2],[-2,1]])
print("A3 canonical Hessian",K.eigenvals())
# Direct variation with respect to every independent inverse metric entry.
eta=s.diag(1,-1,-1,-1)
F=s.zeros(4)
for i in range(4):
    for h in range(i):F[i,h]=s.Symbol(f"F{i}{h}");F[h,i]=-F[i,h]
def norm(y):return -s.trace(y*F*y*F)
stress=-F*eta*F.T+eta*norm(eta)/4
for i in range(4):
    for h in range(i+1):
        Z=s.zeros(4);Z[i,h]=Z[h,i]=1
        y=eta+p*Z
        deriv=2*s.diff(-norm(y)/(4*s.sqrt(-y.det())),p).subs(p,0)
        assert s.expand(deriv-s.trace(stress*Z))==0
assert s.expand(s.trace(eta*stress))==0
print("A4 ten independent inverse metric variations of vector action")
# Cubic lattice pair transport. Local term absorbs the six endpoints.
q,m,L=s.symbols("q m L",real=True)
hop=Q(1,4)
B=-2*hop*f*f.subs(n,m)*s.cos(q)
cost=hop*((f-f.subs(n,m))**2+2*f*f.subs(n,m)*(1-s.cos(q)))
assert s.simplify(B-cost+hop*(f**2+f.subs(n,m)**2))==0
at={m:Q(3,4),n:Q(3,4),q:0}
rho=B.diff(q,2).subs(at)
fn=f.diff(n).subs(at)
assert rho==Q(15,128) and fn**2==Q(1,60)
assert Q(5,2)+6*hop==4
kn=2+2*hop*fn**2*L
M=s.Matrix([[0,2*rho*L],[-2*kn,0]])
w2=4*kn*rho*L
assert (M*M+w2*s.eye(2)).expand()==s.zeros(2)
assert w2.subs(L,0)==0 and w2.subs(L,2)==Q(121,64)
assert s.limit(w2.subs(L,4*s.sin(q/2)**2)/q**2,q,0)==Q(15,16)
# Product on distinct sites factors, with diagonal c^dag c probabilities.
prob=Q(3,8)
assert prob*(1-prob)==f.subs(at)**2 and f.subs(at)**2==Q(15,64)
print("A5 bond stiffness",rho,"density coefficient",kn,"slope^2 15/16")
# Compute full sectors for every source on the plotted interval.
def gap(source):
    levels=[]
    for b in range(5):
        for r in range((4-b)//2+1):
            h,copies=sector(b,r,source)
            levels+=list(np.linalg.eigvalsh(np.array(h,dtype=float)))*copies
    levels.sort()
    assert len(levels)==256
    return levels[1]-levels[0]
plt.rcParams.update({"font.size":9,"axes.spines.top":False,"axes.spines.right":False,
                     "legend.frameon":False,"pdf.fonttype":42,"axes.axisbelow":True})
blue,red="#006894","#AD4300"
def axes(x,y):
    fig,ax=plt.subplots(figsize=(3.33,2.52),layout='constrained')
    ax.set(xlabel=x,ylabel=y)
    ax.grid(axis="y",color=".87",lw=.6)
    return ax
def save(ax,stem):
    ax.legend(fontsize=8)
    for ext in ["png","pdf"]:
        ax.figure.savefig(Path("figures",stem+"."+ext),dpi=220,metadata={"CreationDate":None} if ext=="pdf" else None)
    plt.close(ax.figure)
    print("A6",stem)
ax=axes(r"Pair source $j/E_0$",r"Excitation energy $/E_0$")
sources=np.linspace(0,1,101)
gs=np.array([gap(y) for y in sources])
assert np.isclose(gs[0],1) and np.isclose(gs[50],float(hi-lo))
def pole(j):
    low,high=1.5,4.
    for _ in range(60):
        v=(low+high)/2
        if v-j-2*v/np.hypot(.5,v)>0:high=v
        else:low=v
    return np.hypot(.5,v)
ax.plot(sources,gs,color=blue,label="Finite spectral gap")
ax.plot(sources,[pole(y) for y in sources],"--",color=red,label="Stationary pole")
save(ax,"source")
ax=axes(r"Wave number $k a/\pi$",r"Frequency $\omega/E_0$")
xv=np.linspace(0,1,240)
ell=4*np.sin(xv*np.pi/2)**2
ax.plot(xv,np.sqrt(4*(2+ell/120)*15*ell/128),color=blue,label="Lattice wave")
ax.plot(xv,np.sqrt(15)*xv*np.pi/4,"--",color=red,label="Long wavelength")
save(ax,"phase")
ax=axes("Ordered scalar mode",r"Squared mass $/v^2$")
vals=sorted(float(q) for q,t in K.eigenvals().items() for _ in range(t))
ax.scatter(range(1,4),vals[:3],marker="o",facecolors="none",edgecolors=red,label="Gauge tangents")
ax.scatter(range(4,11),vals[3:],marker="s",color=blue,label="Positive curvature")
ax.set_xticks(range(1,11))
ax.set_ylim(-.38,7.3)
save(ax,"scalar")
ax=axes(r"Axial component $s^0/(\kappa_{\rm E} j_5^0)$",r"$\delta\mathcal{L}/[\kappa_{\rm E}(j_5^0)^2]$")
a=np.linspace(-.1,.6,110)
ax.plot(a,-3*a*a+1.5*a,color=blue,label="Temporal slice")
ax.plot(.25,3/16,"o",color=red,label="Stationary point")
save(ax,"torsion")
