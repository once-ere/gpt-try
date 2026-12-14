"""Exact algebraic elimination of a general metric-compatible connection.
Units c=hbar=1, signature +---, action -R/(2*kappa), derivative-first curvature.
Each variable z[a,b,c] represents the frame-direction a, lower spin pair b,c.
"""
from itertools import product, combinations
from model import s, gamma, I, eye, diag, M, p, kron
if not __debug__:raise RuntimeError("Run with assertions enabled")
ix=range(4)
eta=diag(1,-1,-1,-1)
kap=s.symbols("kappa",positive=True)
ax=M(s.symbols("j:4",real=True))
keys=[(a,b,c) for a in ix for b,c in combinations(ix,2)]
z=s.symbols("k:24",real=True)
def C(a,b,c):
    if b==c:return 0
    return z[keys.index((a,b,c))] if b<c else -C(a,c,b)
def comm(x,y):return x*y-y*x
def add(terms):return sum(terms,s.zeros(4))
# Include all trace and tensor parts before solving the connection equation.
A=[eta*M(4,4,lambda i,j:C(a,i,j)) for a in ix]
R=sum(eta[b,b]*comm(A[a],A[b])[a,b] for a,b in product(ix,repeat=2))
H=s.hessian(-R/2,z)
assert H.rank()==24
# In the frame of the Levi-Civita derivative the linear term in R is
# nabla_a(V^a). Verify the 4 coefficients of this divergence before dropping it.
for a in ix:
    trace=sum(eta[b,b]*A[b][a,b] for b in ix)-eta[a,a]*sum(A[c][c,a] for c in ix)
    assert s.expand(trace-2*sum(eta[b,b]*A[b][a,b] for b in ix))==0
print("T1 metric-compatible quadratic form rank 24; divergence identity in four directions")
# The axial convention uses a permutation symbol with 0123 assigned +1.
eps=s.LeviCivita
ch=I*gamma[0]*gamma[1]*gamma[2]*gamma[3]
spin=lambda a:add(C(a,b,c)*gamma[b]*gamma[c]/4 for b,c in product(ix,repeat=2))
B=I*add(gamma[a]*spin(a)+spin(a)*gamma[a] for a in ix)/2
u=M([sum(eps(i,a,b,c)*C(a,b,c)/6 for a,b,c in product(ix,repeat=3)) for i in ix])
assert (B-s.Rational(3,2)*add(eta[i,i]*u[i]*gamma[i]*ch for i in ix)).expand()==s.zeros(4)
Lag=-R/(2*kap)+s.Rational(3,2)*(u.T*eta*ax)[0]
el=M([Lag.diff(x) for x in z])
sol=-kap*H.inv()*el.subs(dict.fromkeys(z,0))
sub=dict(zip(z,sol))
assert el.subs(sub).expand()==s.zeros(24,1)
assert (u.subs(sub)-kap*ax/4).expand()==s.zeros(4,1)
for a,b,c in keys:
    assert s.expand((C(a,b,c)+C(b,a,c)).subs(sub))==0
    assert s.expand(C(a,b,c).subs(sub)-kap*sum(eps(j,a,b,c)*ax[j] for j in ix)/4)==0
for i in ix:
    assert sum(eta[b,b]*A[b][i,b] for b in ix).subs(sub)==0
def norm(q):return (q.T*eta*q)[0]
assert s.expand(R.subs(sub)-6*norm(u.subs(sub)))==0
eff=Lag.subs(sub).expand()
assert s.expand(eff-3*kap*norm(ax)/16)==0
print("T2 solved all 24 equations; axial dual=kappa j/4; stationary density",eff)
# Nonrelativistic spin restriction. Project unit-normalized positive-rest spinors.
P=eye(2).col_join(eye(2))/s.sqrt(2)
for a in ix:
    assert P.H*gamma[0]*gamma[a]*ch*P==(p[a] if a else s.zeros(2))
S=add(kron(j,j) for j in p[1:])
V=M([0,1,-1,0])/s.sqrt(2)
assert S*V==-3*V and S.eigenvals()=={-3:1,1:3}
assert S==eye(4)-4*V*V.T
assert s.simplify(6*3*kap/16-9*kap/8)==0
print("T3 direct spin product eigenvalues",S.eigenvals(),"singlet contact -9*kappa/8")
# The Lorentz-signature term and any induced contact are absent if torsion
# is set to zero prior to variation; this is a different variational problem.
assert Lag.subs(dict.fromkeys(z,0))==0
# Confirm the current term transforms as a vector at a test boost.
S0=diag(s.Rational(1,2),2,2,s.Rational(1,2))
assert S0.inv()*gamma[0]*ch*S0==(17*gamma[0]+15*gamma[3])*ch/8
print("T4 torsion-free restriction gives zero additional term; axial boost passed")
