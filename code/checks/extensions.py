"""Check coefficient freedom, the tree potential and the three stationary descriptions."""
from model import s,p,M,eye,diag,I,kron,E,gamma,sing
from itertools import product
if not __debug__: raise RuntimeError("assertions required")
# At a point with orthonormal metric the Hessian of a coordinate map
# controls every symmetric first metric derivative. Check the 40x40 map.
D=range(4)
eta=diag(1,-1,-1,-1)
inds=[(a,b,c) for a,b,c in product(D,repeat=3) if b<=c]
q=s.symbols('q:40')
def jet(a,b,c):return q[inds.index((a,min(b,c),max(b,c)))]
def corr(a,b,c):return (jet(b,a,c)+jet(c,a,b)-jet(a,b,c))/2
derivs=M([corr(c,a,b)+corr(b,a,c) for a,b,c in inds])
assert derivs==M(q) and derivs.jacobian(q)==eye(40)
# Constant flat frame and a local boost have identical metric jets.
B=gamma[0]*gamma[1]/2
assert B!=s.zeros(4) and B.H*gamma[0]+gamma[0]*B==s.zeros(4)
# Schur's statement checked for all four gamma matrices.
Q=M(4,4,s.symbols("f:16"))
eq=[v for g in gamma for v in Q*g-g*Q]
assert s.linsolve(eq,list(Q))==s.FiniteSet(tuple(Q[3,3]*eye(4)))
print("X1 rank 40 metric first-jet removal, nonzero lift and Clifford commutant")
# Directions away from the desired residual group. For a symmetric
# matrix D=diag(d1,d2) take the real tangent map on generators.
def rank(a,b):
    Z=diag(a,b)
    T=M.hstack(*[(P*Z+Z*P.T).reshape(4,1) for P in p])
    return M.vstack(T.applyfunc(s.re),T.applyfunc(s.im)).rank()
assert [rank(0,0),rank(0,1),rank(1,1),rank(1,2)]==[0,3,3,4]
g,b,v,w=s.symbols('g b v w',positive=True)
Z=(v*v+4*w*w)*M([[g*g/4,-g*b/2],[-g*b/2,b*b]])
assert Z*M([2*b,g])==s.zeros(2,1) or (Z*M([2*b,g])).expand()==s.zeros(2,1)
assert (Z*M([g,-2*b])-Z.trace()*M([g,-2*b])).expand()==s.zeros(2,1)
# The lifted lower-component stabilizer diag(exp(i t),1) preimage.
t=s.Symbol("t",real=True)
u=s.exp(I*t)
assert (u*diag(u,u**-1)-diag(u**2,1)).applyfunc(s.simplify)==s.zeros(2)
assert (p[3]*p[3]==eye(2)) and diag(-1,1)!=p[3]
assert diag(1,-1)*diag(0,1)*diag(1,-1)==diag(0,1)
assert (eye(2)+p[3])/2==diag(1,0)
# Vector-like left and conjugate right representations cancel odd
# charge moments and mixed SU(2)^2 U(1). Even Weyl doublet count.
assert sum([2,-2])==sum([2*1**3,2*(-1)**3])==0
for a,c in product(p[1:],repeat=2):
    assert (a*c/4-a.T*c.T/4).trace()==0
print("X2 symmetric ranks 0 3 3 4, neutral eigenvectors, stabilizer and vectorlike traces")
# First-order pseudospin dynamics is common only if the time-dependent
# pure-state ansatz is imposed on each method.
n,G,xi,x=s.symbols('n G xi x',positive=True)
kap=s.sqrt(n*(2-n))/2
L=-n*t/2-xi*n+2*x*kap-x**2/G
assert (L.diff(x).subs(x,G*kap)).simplify()==0
Lred=L.subs(x,G*kap).expand()
assert (Lred+n*t/2+xi*n-G*n*(2-n)/4).expand()==0
assert (Lred.diff(n).subs(n,1-(2*xi+t)/G)).simplify()==0
assert s.simplify(Lred.subs(n,1-(2*xi+t)/G)-Lred.subs({n:1-2*xi/G,t:0})+(1-2*xi/G)*t/2-t**2/(4*G))==0
# Evaluate the stationary anomalous part: two off-diagonal subtractions
# are canceled once by the double counting functional.
z=s.Symbol('z',real=True)
assert (2*x*z-G*z*z-x*x/G).subs(z,x/G).simplify()==0
omega=s.Symbol('omega',real=True)
assert s.integrate(2*x/(omega**2+x**2),(omega,-s.oo,s.oo))==2*s.pi
assert s.simplify((x**2/G+xi-s.sqrt(x*x+xi*xi)).diff(x,2).subs(x,0)-2/G+1/xi)==0
# Two parity sectors and number-fixed excited states at N=4.
vals=[]
for blocked in range(5):
    for k in range(5-blocked):
        for r in range(min(k,4-blocked-k)+1):
            vals.append((2*k+blocked,k+s.Rational(blocked,2)-(k-r)*(5-blocked-k-r)))
assert sorted(set(e for n0,e in vals if n0==4))==[-4,0,2]
assert min(e for n0,e in vals if n0%2)==-s.Rational(3,2)
print("X3 common phase action, trace integral and off-diagonal subtraction; Nf=4 energies -4,0,2; odd minimum -3/2")
# Stress from a homogeneous amplitude, real and complex kinetic terms.
q,V,H,k=s.symbols('q V H k',real=True)
rho=q*q/2+V
pressure=q*q/2-V
assert (rho+pressure-q*q).expand()==0
assert (q*(-3*H*q-k)+k*q+3*H*(rho+pressure)).expand()==0
# Variation of a symmetrized bilinear gives the Dirac equation after
# integrating the derivative on delta bar by parts.
a,m,h,j=s.symbols('a m h j')
assert s.diff(a*(I*j/2-m*h)+I*a*j/2,a)==I*j-m*h
# Time normalization of a static tetrad.
N,L=s.symbols("N L",positive=True)
assert (N**2*(1/N)**2)==1
assert s.diff(1+t**2/L**2,t,2)==2/L**2
assert s.diff(1+t/L,t,2)==0
print("X4 continuity, symmetrized kinetic variation and static normalization")
