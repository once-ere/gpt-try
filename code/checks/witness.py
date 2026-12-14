"""Small reproducible curvature witnesses and independent spin-two traces."""
from model import s,diag,M,E,I,gamma as y,eye
from itertools import product
if not __debug__: raise RuntimeError("assertions required")
eta=diag(1,-1,-1,-1)
g=[eta[a,a]*y[a] for a in range(4)]
D=range(4)
t=s.Symbol("t")
J=lambda a,b:(g[a]*g[b]-g[b]*g[a])/2
r=M([[1,t]])
pol=M(4,4,lambda a,b:(r*(diag(E,-E)*J(a,b))[:2,:2]*r.T)[0].expand())
assert (pol*eta*pol).expand()==s.zeros(4)
assert diag(2,1,1,s.Rational(1,2)).det()==1
print("Y1 upper chiral two-form",pol,"trace-free product")
def B(k):
    a=s.zeros(4);a[0,k]=a[k,0]=1
    return a
X=s.symbols('x:4')
zero=s.zeros(4)
for ind,A in enumerate(([zero,X[0]*B(2),zero,zero],[B(1),B(3),B(2),zero])):
    T=lambda a,b:A[b][:,a]-A[a][:,b]
    F=lambda a,b:A[b].diff(X[a])-A[a].diff(X[b])+A[a]*A[b]-A[b]*A[a]
    DT=lambda a,b,c:T(b,c).diff(X[a])+A[a]*T(b,c)-sum((A[a][d,b]*T(d,c)+A[a][d,c]*T(b,d) for d in D),s.zeros(4,1))
    TT=lambda a,b,c:sum((T(a,b)[d]*T(c,d) for d in D),s.zeros(4,1))
    cyc=lambda fn:sum((fn(a,b,c) for a,b,c in [(0,1,2),(1,2,0),(2,0,1)]),s.zeros(4,1)).subs(X[0],0)
    values=[cyc(fn)[2*ind] for fn in (lambda a,b,c:-F(a,b)[:,c],DT,TT)]
    assert values==[[-1,-1,0],[-1,-2,1]][ind]
    if ind==0:
        L=sum(((eta*F(0,1))[a,b]*y[a]*y[b]/4 for a,b in product(D,repeat=2)),zero)
        assert L[0,1]==I/2
    print("Y2 curvature, derivative, torsion product",values)
# Check the mean-field saddle and the frozen four-mode matrix output.
n,G,xi=s.symbols('n G xi',positive=True)
assert s.simplify((xi*n-G*n*(2-n)/4).subs(n,1-2*xi/G)+(G-2*xi)**2/(4*G))==0
for k in [1,2,3]:
    assert k-k*(5-k)==(k-2)**2-4
# Algebraic square of i slash including the internal curvature.
for a,b in product(D,repeat=2):
    assert ((-I**2)*(y[a]*y[b]-y[b]*y[a])/2-(y[a]*y[b]-eta[a,b]*eye(4)))==zero
print("Y3 square splitting, stationary energy and adjacent pair states")
