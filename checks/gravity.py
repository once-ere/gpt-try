"""Construct two connections directly from the coframe and metric.
Signature +--- and R^r_smn = partial_m Gamma^r_ns - partial_n ... .
Use symbolic scale and lapse, and check the spin-curvature contraction.
"""
from model import s, gamma as y, diag,M,eye,kron,p,I
from itertools import product
if not __debug__: raise RuntimeError('assertions required')
X=s.symbols('t x y z',real=True)
t,x=X[:2]
a=s.Function("a",positive=True)(t)
N=s.Function("N",positive=True)(x)
D=range(4)
eta=diag(1,-1,-1,-1)
def clean(A): return A.applyfunc(s.simplify)
def com(A,B): return A*B-B*A
def add(items):return sum(items,s.zeros(4))
def lift(W): return add(W[i,j]*y[i]*y[j]/4 for i,j in product(D,repeat=2))
for co in (diag(1,a,a,a),diag(N,1,1,1)):
    inv=co.inv()
    g=co.T*eta*co
    gi=g.inv()
    A=[M(4,4,lambda r,j: sum(gi[r,k]*(g[k,j].diff(X[m])+g[m,k].diff(X[j])-g[m,j].diff(X[k]))/2 for k in D)) for m in D]
    W=[clean(eta*co*(inv.diff(X[m])+A[m]*inv)) for m in D]
    assert all(B+B.T==s.zeros(4) for B in W)
    O=[lift(B) for B in W]
    Y=[inv[m,m]*y[m] for m in D]
    for m,n in product(D,repeat=2):
        assert clean(Y[n].diff(X[m])+com(O[m],Y[n])+add(A[m][n,r]*Y[r] for r in D))==s.zeros(4)
    F={(m,n):A[n].diff(X[m])-A[m].diff(X[n])+com(A[m],A[n]) for m,n in product(D,repeat=2)}
    Ric=M(4,4,lambda j,n:sum(F[m,n][m,j] for m in D))
    R=s.simplify((gi*Ric).trace())
    Ein=clean(Ric-g*R/2)
    curv=add(Y[m]*Y[n]*(O[n].diff(X[m])-O[m].diff(X[n])+com(O[m],O[n]))/2 for m,n in product(D,repeat=2))
    assert clean(curv+R*eye(4)/4)==s.zeros(4)
    slash=add(Y[m]*O[m] for m in D)
    if co[0,0]==1:
        H=a.diff(t)/a
        assert clean(slash-3*H*y[0]/2)==s.zeros(4)
        assert s.simplify(R+6*(H.diff(t)+2*H**2))==0
        assert s.simplify(Ein[0,0]-3*H**2)==0
        assert clean(Ein[1:,1:]+a**2*(2*H.diff(t)+3*H**2)*eye(3))==s.zeros(3)
        assert s.simplify((a**(-s.Rational(3,2))).diff(t)+3*H*a**(-s.Rational(3,2))/2)==0
        print("G1 FLRW Ricci scalar",R,"Einstein",Ein.diagonal())
    else:
        assert clean(slash-y[1]*N.diff(x)/(2*N))==s.zeros(4)
        assert s.simplify(R-2*N.diff(x,2)/N)==0
        assert Ein==diag(0,0,N.diff(x,2)/N,N.diff(x,2)/N)
        assert clean(Ein.subs(N,1+x))==s.zeros(4)
        print("G2 static Ricci scalar",R,"Einstein",Ein.diagonal())
# Independent expansion on an algebraic basis of Riemann tensors using
# decomposable wedge squares. The first Bianchi identity removes one of 21.
from itertools import combinations
vecs=[eye(4)[:,j] for j in D]
vecs+= [b+c for b,c in combinations(vecs,2)]
basis=[]
for b,c in combinations(vecs,2):
    W=b*c.T-c*b.T
    basis.append(kron(W,W).reshape(1,256))
    scalar=sum(eta[i,i]*eta[j,j]*W[i,j]**2 for i,j in product(D,repeat=2))
    assert add(W[i,j]*y[i]*y[j]*lift(W)/2 for i,j in product(D,repeat=2)).expand()==-scalar*eye(4)/4
assert M.vstack(*basis).rank()==20
# Gauge transformation law on decomposable internal and spinor factors.
P=s.diag(2,s.Rational(1,2),s.Rational(1,2),2)
U=I*p[1]
F=kron(P,U)
dF=kron(y[0]*y[2]*P,U)+kron(P,I*p[2]*U)
conn=kron(y[1]*y[2],p[0])-I*kron(eye(4),p[3])
new=(F*conn-dF)*F.inv()
assert new*F+dF==F*conn
assert com(kron(y[0]*y[1],eye(2)),kron(eye(4),p[2]))==s.zeros(8)
for m,n in combinations(D,2):
    assert (y[m]*y[n]-y[n]*y[m])/2==y[m]*y[n]
print("G3 rank 20 curvature contraction, internal commutator and product covariance")
# Metric variation. Work at an orthonormal point, vary contravariant
# metric by a symmetric Z and pick the symmetric inverse-frame variation.
Z=M(4,4,s.symbols("s:16")); Z=Z+Z.T
dh=Z*eta/2
assert dh*eta+eta*dh.T==Z
eps=s.Symbol("eps")
assert ((eta+eps*Z).det().diff(eps).subs(eps,0)+(eta*Z).trace()).expand()==0
K=M(4,4,s.symbols("k:16"))
vol=s.Symbol('V')
dot=lambda A,B: sum(A[i,j]*B[i,j] for i,j in product(D,repeat=2))
assert s.expand(2*dot(K,dh)-(eta*Z).trace()*vol-dot(Z,(K*eta+eta*K.T)/2-eta*vol))==0
# A symmetric frame perturbation has spin-variation proportional to
# partial_[b Z_c]a. Contraction with the totally antisymmetric triple is zero.
for b in D:
    assert add(Z[a,c]*(y[a]*com(y[b],y[c])+com(y[b],y[c])*y[a]) for a,c in product(D,repeat=2))==s.zeros(4)
# Homogeneous real amplitude and Einstein equations with positive source.
q,V0,h,kappa,mass,r0=s.symbols('q V0 H kappa mass r0',positive=True)
rho=q**2/2+V0
pressure=q**2/2-V0
assert rho+pressure==q**2 and pressure.subs(q,0)==-rho.subs(q,0)
assert s.simplify(3*s.sqrt(kappa*V0/3)**2-kappa*V0)==0
assert (3*(s.Rational(2,3)/t)**2-4/(3*t**2))==0
assert s.simplify(2*s.diff(2/(3*t),t)+3*(2/(3*t))**2)==0
# Newtonian trial energy of two equal masses with normalized exponential.
r,b,GN=s.symbols('r b G_N',positive=True)
weight=4*r*r*s.exp(-2*r/b)/b**3
assert s.integrate(weight,(r,0,s.oo))==1
energy=s.integrate(weight*(1/(mass*b**2)-GN*mass**2/r),(r,0,s.oo))
assert s.simplify(energy.subs(b,2/(GN*mass**3))+GN**2*mass**5/4)==0
assert energy.diff(b).subs(b,2/(GN*mass**3)).simplify()==0
print("G4 symmetric metric and volume variation, triple cancellation, homogeneous fluid and dust; G5 Newtonian trial",energy)

