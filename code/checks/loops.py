"""Cayley-Dickson checks over the complex numbers by polarization.
The tuples (sign,index) encode signed octonion basis products.
"""
from model import p,s,I,E,M,diag,eye
from itertools import product
if not __debug__: raise RuntimeError("assertions required")
def quat(a,b):
    if not a or not b: return 1,a+b
    if a==b: return -1,0
    return (1 if (b-a)%3==1 else -1),6-a-b
def mult(a,b):
    if a<4 and b<4:return quat(a,b)
    if a<4:
        z,h=quat(b-4,a); return z,h+4
    if b<4:
        z,h=quat(a-4,b);return (-z if b else z),h+4
    z,h=quat(b-4,a-4);return (z if b>4 else -z),h
def mul(x,y):
    t,i=mult(x[1],y[1])
    return t*x[0]*y[0],i
U=[(1,i) for i in range(8)]
def testzero(*terms):
    out=[0]*8
    for c,i in terms: out[i]+=c
    assert out==[0]*8
def neg(x):return -x[0],x[1]
def bar(x):return neg(x) if x[1] else x
def dot(x,y):return x[0]*y[0]*int(x[1]==y[1])
for a,b,c,d in product(U,repeat=4):
    # Polarize (xy)(zx)=x((yz)x) in x, and N(xy)=N(x)N(y) in x,y.
    testzero(mul(mul(a,b),mul(c,d)),mul(mul(d,b),mul(c,a)),
             neg(mul(a,mul(mul(b,c),d))),neg(mul(d,mul(mul(b,c),a))))
    assert dot(mul(a,b),mul(c,d))+dot(mul(a,d),mul(c,b))==2*dot(a,c)*dot(b,d)
for a,b,c in product(U,repeat=3):
    testzero(mul(bar(a),mul(b,c)),mul(bar(b),mul(a,c)),(-2*dot(a,b),c[1]))
    testzero(mul(mul(c,b),bar(a)),mul(mul(c,a),bar(b)),(-2*dot(a,b),c[1]))
assert mul(mul(U[1],U[2]),U[4])==(1,7) and mul(U[1],mul(U[2],U[4]))==(-1,7)
print('O1 polarized Moufang, norm and inverse laws, associator 2 e7')
q=[eye(2)]+[-I*r for r in p[1:]]
for a,b in product(range(4),repeat=2):
    sign,k=quat(a,b)
    assert q[a]*q[b]==sign*q[k]
X=s.symbols("x:4")
assert sum((x*r for x,r in zip(X,q)),s.zeros(2)).det().expand()==sum(x*x for x in X)
assert sum((x*r for x,r in zip(X,p)),s.zeros(2)).det().expand()==X[0]**2-sum(x*x for x in X[1:])
# The polarized laws imply division for norm one. Test automorphism,
# composition on charges and the E-intertwiner on a dense SL2 chart.
r,b,c=s.symbols("r b c",nonzero=True)
B=M([[r,b],[c,(1+b*c)/r]])
V=I*p[2]
assert B.det()==1 and V.H*V==eye(2)
def phi(z):
    a,h=z
    return B*a*B.inv(),V*h*B.inv()
def cd(x,z):
    a,h=x
    k,d=z
    return a*k-d.adjugate()*h,d*a+h*k.adjugate()
for h in q:
    assert (E.inv()*(V*h*B.inv()).T-B*E.inv()*h.T*V.T).applyfunc(s.cancel)==s.zeros(2)
for i,j in product(range(8),repeat=2):
    basis=[(h,s.zeros(2)) for h in q]+[(s.zeros(2),h) for h in q]
    lhs=phi(cd(basis[i],basis[j]))
    rhs=cd(phi(basis[i]),phi(basis[j]))
    for a,h in zip(lhs,rhs):assert (a-h).applyfunc(s.cancel)==s.zeros(2)
assert E.inv()==-E
print('O2 quaternion basis products, both determinants, dense-chart automorphism for V=i tau2, charge intertwiner')
# Single-particle dispersion, derivatives of local potentials, selected
# gauge-invariant Yukawa channel and finite-level normalization.
from model import gamma as y,sing,kron
m=s.Symbol("m",real=True)
slash=sum((x*g for x,g in zip(X,y)),s.zeros(4))
assert ((slash-m*eye(4))*(slash+m*eye(4))).expand()==(X[0]**2-sum(x*x for x in X[1:])-m**2)*eye(4)
assert (y[0]*M([1,0,1,0])==M([1,0,1,0]))
assert (diag(*[-1,-1,1,1])==I*y[0]*y[1]*y[2]*y[3])
rho,lam,v,w,f,t=s.symbols("rho lam v w f t",positive=True)
P=lam*(rho-v**2/2)**2
assert P.diff(rho).subs(rho,v**2/2)==0 and P.diff(rho,2)==2*lam
assert s.diff(P.subs(rho,(v+t)**2/2),t,2).subs(t,0)==2*lam*v**2
U=s.exp(I*t)*V
Z=M([[1,I],[I,2]])
assert (U.H*U-eye(2)).applyfunc(s.simplify)==s.zeros(2)
assert (U.T*(U*Z*U.T).conjugate()*U-Z.conjugate()).applyfunc(s.simplify)==s.zeros(2)
F=kron(sing,diag(0,1))
assert F.T==-F and F.rank()==4
assert (s.exp(I*t)*s.exp(-I*t)).simplify()==1
print("O3 rest spinor and dispersion; potential derivatives, symmetric Yukawa and lower-component rank")
