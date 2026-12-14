"""Test the last nine equations of section 4 with nonzero torsion.
Coordinates are inertial for the metric. Connection matrices are skew
with respect to eta but independent of the Levi-Civita connection.
Index order A[direction,output,input], T[input,direction,output].
"""
import numpy as np
import sympy as s
from itertools import product
from model import gamma,eye
if not __debug__: raise RuntimeError("assertions required")
D=range(4)
eta=np.diag([1,-1,-1,-1])
rng=np.random.default_rng(1971)
def skew(shape):
    q=rng.integers(-3,4,shape+(4,4))
    return eta@(q-q.swapaxes(-2,-1))
A=skew((4,))
dA=skew((4,4))
T=A.transpose(2,0,1)-A.transpose(0,2,1)
tl=T@eta
for i,j,k in product(D,repeat=3):
    assert (A[i,:,j]+A[j,:,i])@eta[:,k]==tl[j,k,i]+tl[i,k,j]
assert np.any(T) and np.array_equal(T,-T.swapaxes(0,1))
# Curvature of the vector connection and its action on covectors.
def bracket(x,y): return x@y-y@x
F=np.array([[dA[i,j]-dA[j,i]+bracket(A[i],A[j]) for j in D] for i in D])
R=-F.swapaxes(2,3)
V=np.array([1,-1,2,7])
dV=rng.integers(-5,6,(4,4))
DV=np.array([dV[i]-A[i].T@V for i in D])
def hess(i,j): return -dA[i,j].T@V-A[j].T@dV[i]-A[i].T@DV[j]-A[i,:,j]@DV
def lift(a):
    w=eta@a
    return sum((int(w[i,j])*gamma[i]*gamma[j]/4 for i,j in product(D,repeat=2)),s.zeros(4))
def comm(a,b): return a*b-b*a
spin=[lift(a) for a in A]
psi=s.Matrix(V)
dpsi=[s.Matrix(q) for q in dV]
Dpsi=[dpsi[i]+spin[i]*psi for i in D]
def hs(i,j):
    return lift(dA[i,j])*psi+spin[j]*dpsi[i]+spin[i]*Dpsi[j]-sum((int(A[i,k,j])*Dpsi[k] for k in D),s.zeros(4,1))
for i,j in product(D,repeat=2):
    assert np.array_equal(hess(i,j)-hess(j,i),R[i,j]@V+T[i,j]@DV)
    assert np.array_equal(R[i,j]@eta,eta@F[i,j])
    curv=lift(dA[i,j]-dA[j,i])+comm(spin[i],spin[j])
    assert curv.expand()==lift(F[i,j]).expand()
    assert (hs(i,j)-hs(j,i)-curv*psi-sum((int(T[i,j,k])*Dpsi[k] for k in D),s.zeros(4,1))).expand()==s.zeros(4,1)
assert lift(F[0,1])!=2*lift(F[0,1])
print("L43-48 metric reconstruction and both Hessians, ordered-sum lift 1/4; half-sum excess entry",lift(F[0,1])[0,0])
# Cyclic derivatives at a point. Take A affine, so second partials vanish.
def cyc(i,j,k): return [(i,j,k),(j,k,i),(k,i,j)]
def dt(i,j,k):
    return dA[i,k,:,j]-dA[i,j,:,k]+A[i]@T[j,k]-A[i,:,j]@T[:,k]-A[i,:,k]@T[j]
def dr(i,j,k):
    return (-bracket(dA[i,j],A[k])-bracket(A[j],dA[i,k])-bracket(A[i],F[j,k])+
        sum(A[i,r,j]*F[r,k]+A[i,r,k]*F[j,r] for r in D)).T
def cross(i,j,k): return sum(T[i,j,r]*T[k,r] for r in D)
def crossR(i,j,k): return sum(T[i,j,r]*R[k,r] for r in D)
errors=[]
for triple in product(D,repeat=3):
    loop=cyc(*triple)
    assert not sum(bracket(A[i],bracket(A[j],A[k])) for i,j,k in loop).any()
    assert not sum(dr(i,j,k)+crossR(i,j,k) for i,j,k in loop).any()
    lhs=sum(R[i,j,k] for i,j,k in loop)
    rhs=sum(dt(i,j,k)+cross(i,j,k) for i,j,k in loop)
    assert np.array_equal(lhs,rhs)
    errors.append(max(abs(lhs+rhs)))
assert max(errors)>0
print("L49-51 Jacobi, differential Bianchi correct; printed algebraic Bianchi max error",max(errors))
# Check the trace reversal of the source and its inverse for arbitrary
# symmetric components. Standard Ricci is minus Lord's contracted Ricci.
z=s.symbols('z:16')
j=s.Matrix(4,4,z); j=j+j.T
m=s.diag(1,-1,-1,-1)
q=s.Symbol('q')
tr=lambda B:(m*B).trace()
ric=-q**2*(j+m*tr(j)/2)
assert (ric-m*tr(ric)/2+q**2*(j-m*tr(j))).expand()==s.zeros(4)
# Contract the entire four-index source adjustment in (5.21).
cor=s.Matrix(4,4,lambda b,c:sum(m[a,a]*(m[a,c]*j[b,a]-m[b,c]*j[a,a]+m[b,a]*j[a,c]-m[a,a]*j[b,c]) for a in D))
assert (cor+2*j+m*tr(j)).expand()==s.zeros(4)
# Scaling h=1+q f fixes the derivative and metric perturbation.
f=s.Matrix(4,4,z)
dh=(eye(4)+q*f).diff(q)
assert dh==f and dh!=f/2
assert -m*(f*m+m*f.T)*m==-m*f-f.T*m
print("L5 source trace and reversal, fixed-frame scaling checked")

