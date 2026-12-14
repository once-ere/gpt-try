"""Local algebra tests keyed by Lord section 4. No copy of the source is needed.
A point test can refute an identity. Passing examples are not universal proofs.
Run using Python 3 without -O and SymPy. All coefficients here are exact.
"""
import sympy as s
from itertools import product, combinations
from model import I, E, eye, M, diag, kron, gamma as y, p
from functools import lru_cache
if not __debug__: raise RuntimeError("assertions required")
D=range(4)
eta=diag(1,-1,-1,-1)
sign=[eta[i,i] for i in D]
g=[sign[i]*y[i] for i in D]
def com(a,b): return a*b-b*a
def J(a,b): return com(y[a],y[b])/2
def low(a,b): return com(g[a],g[b])/2
def total(terms,n=4): return sum(terms,s.zeros(n))
def record(ids,info): print('L'+ids,info)
# Lift, moving Clifford basis, and inverse-transpose identity.
B=M([[2,1+I],[0,s.Rational(1,2)]])
A=B.H.inv()
S=diag(A,B)
assert S.det()==1 and S.H*y[0]*S==y[0]
L=M(4,4,lambda i,j:(p[i]*B*p[j]*B.H).trace().expand()/2)
assert L.T*eta*L==eta and L.det()==1
for a in D:
    P=A*p[a]*A.H
    assert (-E*P.T*E-A.H.inv()*p[a].adjugate()*A.inv()).expand()==s.zeros(2)
    assert (S*y[a]*S.inv()).expand()==s.zeros(2).row_join(P).col_join((-E*P.T*E).row_join(s.zeros(2))).expand()
    assert (S.inv()*y[a]*S).expand()==total(L[a,b]*y[b] for b in D)
    assert (A*(sum((L[a,b]*p[b] for b in D),s.zeros(2)))*A.H-p[a]).expand()==s.zeros(2)
for a,b in product(D,repeat=2):
    assert y[a]*y[b]+y[b]*y[a]==2*eta[a,b]*eye(4)
    assert J(a,b)[:2,:2]/2==(p[a]*p[b].adjugate()-p[b]*p[a].adjugate())/4
assert (2*y[0])**2==4*eye(4)
record("01-05,08-10,22","unimodular example, adjugate, generator and lift tests; doubling the time basis gives 4I")
# Three noncommuting differential operators written in coordinates.
u,v,w=s.symbols("u v w",positive=True)
x=(u,v,w)
frame=diag(1,u,u*v)
def d(a,f): return frame[a,a]*s.diff(f,x[a])
def X(a,b,c): return (d(a,frame[b,c])-d(b,frame[a,c]))/frame[c,c]
def cyc(a,b,c): return [(a,b,c),(b,c,a),(c,a,b)]
f=u**2*v*w
for a,b in product(range(3),repeat=2):
    assert d(a,1)==0 and (d(a,f*v)-d(a,f)*v-f*d(a,v)).expand()==0
    assert s.simplify(d(a,d(b,f))-d(b,d(a,f))-sum(X(a,b,c)*d(c,f) for c in range(3)))==0
for i in range(3):
    assert s.simplify(sum(d(a,X(b,c,i))+sum(X(b,c,h)*X(a,h,i) for h in range(3)) for a,b,c in cyc(0,1,2)))==0
record("06-07a","Leibniz, brackets and cyclic coefficients on (du,u dv,uv dw)")
# Test the local derivative law at a point. S=1 there, dS=K.
# For 4.14 take a moving spin frame R, so L(x)=R S R^-1
# with R(0)=1 and R'(0)=K. Pick a rotation mixed with a boost.
K=J(0,1)/2
Z=J(1,2)
dS=com(K,S)
assert dS!=s.zeros(4)
for N in (1,2):
    transform=S if N==1 else kron(S,S)
    dt=dS if N==1 else kron(dS,S)+kron(S,dS)
    act=lambda F: F if N==1 else kron(F,eye(4))+kron(eye(4),F)
    new=(S*Z+dS)*S.inv()
    assert (dt-act(new)*transform+transform*act(Z)).expand()==s.zeros(4**N)
    assert (dt-act((S*Z-dS)*S.inv())*transform+transform*act(Z)-2*dt).expand()==s.zeros(4**N)
assert (y[0]*dS).expand()!=s.zeros(4)
assert (y[0]*(-I))**2==-eye(4)
assert (I*y[0]*(-I))**2==eye(4)
assert S*diag(-1,-1,1,1)==diag(-1,-1,1,1)*S
assert (S*y[0]*S.inv()-y[0]).expand()!=s.zeros(4)
assert (K-(Z+K)+Z)==s.zeros(4) and (K-(Z-K)+Z)==2*K
record("11-14,30-31","rest plane wave, moving lift, one and two slots; wrong-sign defect 2 dS at identity")
# Expand on all six bivectors. Full ordered sums and ordinary Dirac trace.
def coeff(F): return M(4,4,lambda b,c:-(low(b,c)*F).trace()/4)
def lift(U): return total(U[b,c]*J(b,c)/2 for b,c in product(D,repeat=2))
def project(F): return M(4,4,lambda b,c:(F[b]*y[c]).trace()/4).expand()
def Cmat(F,H): return project([com(H-F,g[b]) for b in D])
for a,h in combinations(D,2):
    F=J(a,h)
    assert lift(coeff(F))==F
    assert Cmat(F,s.zeros(4))==2*coeff(F)*eta
    for H in (K,Z,F):
        C=Cmat(F,H)
        assert C*eta+eta*C.T==s.zeros(4)
        assert Cmat(F+K,H+K)==C
        for b in D:
            assert com(H-F,g[b]).expand()==total(C[b,c]*g[c] for c in D)
        # Test both vector signs via cancellation in a contraction.
        V=M([2,3,5,7]); W=M([11,13,17,19])
        assert (-C*V).dot(W)+V.dot(C.T*W)==0
        # The printed trace in (4.20) and single coefficient give a
        # different result already with H=0 or F=0.
        assert Cmat(F,s.zeros(4))!=coeff(F)*eta
        assert Cmat(s.zeros(4),F)!=2*Cmat(s.zeros(4),F)
        assert coeff(K)!=-M(4,4,lambda i,j:(low(i,j)*(-K)).trace())
# Eq. 4.23: differentiate the moving lower gamma, using dL L^-1.
Krot=(dS*S.inv()).expand()
raw=[com(K,g[b]) for b in D]
tensor=[total(L.inv()[h,b]*S*raw[h]*S.inv() for h in D).expand() for b in D]
extra=[com(Krot,g[b]) for b in D]
assert all((raw[b]-tensor[b]-extra[b]).expand()==s.zeros(4) for b in D)
assert (project(extra)-M(4,4,lambda b,c:(low(b,c)*Krot).trace()*sign[c]/2)).expand()==s.zeros(4)
assert project(extra)!=s.zeros(4)
# 4.25: full four-form for an arbitrary skew generator (one test per basis).
eps=lru_cache(None)(s.LeviCivita)
for a,b in combinations(D,2):
    C=Cmat(J(a,b),K)
    for ix in product(D,repeat=4):
        assert sum(C[ix[k],h]*eps(*ix[:k],h,*ix[k+1:]) for k,h in product(D,repeat=2))==0
record("15-21,23-25,32","six bivectors, differentiated moving lift, contractions, volume and inverse projection")
# 4.26-28: independent first derivatives of the five complex coordinates
# of a symmetric chiral rank-four spinor. Build both maps, compare row spaces.
two=range(2)
charge=diag(E,-E)
P={(a,b):(charge*low(a,b))[:2,:2] for a,b in product(D,repeat=2)}
@lru_cache(None)
def tensor4(a,b,c,d):
    ans=[0]*5
    for i,j,k,l in product(two,repeat=4):
        ans[i+j+k+l]+=P[a,b][i,j]*P[c,d][k,l]
    return M([ans])
def slot(a,q):
    return s.zeros(1,5*a).row_join(q).row_join(s.zeros(1,15-5*a))
bw=M.vstack(*(sum((slot(a,y[a][i,:2].row_join(s.zeros(1,3)) if r==0 else
    s.zeros(1,r).row_join(y[a][i,:2]).row_join(s.zeros(1,3-r))) for a in D),s.zeros(1,20))
    for i,r in product((2,3),D)))
div=M.vstack(*(sum((sign[a]*slot(a,tensor4(a,b,c,d)) for a in D),s.zeros(1,20)) for b,c,d in product(D,repeat=3)))
curl=M.vstack(*(sum((slot(i,tensor4(j,k,c,d)) for i,j,k in cyc(a,b,h)),s.zeros(1,20)) for a,b,h in combinations(D,3) for c,d in product(D,repeat=2)))
assert bw.rank()==div.rank()==curl.rank()==M.vstack(bw,div,curl).rank()==8
def realpart(Q): return Q.applyfunc(s.re).row_join(-Q.applyfunc(s.im))
both=M.vstack(realpart(bw),realpart(-I*bw))
assert both.rank()==realpart(div).rank()==realpart(curl).rank()==M.vstack(both,realpart(div),realpart(curl)).rank()==16
# 4.29: exterior derivative of a closed example, and an arbitrary
# nonclosed 2-form; closure is a field equation.
assert s.diff(u*v,u)-s.diff(u**2/2,v)!=0
potential=(v*w,u**2*v,w*v**2)
def field(a,b): return s.diff(potential[b],x[a])-s.diff(potential[a],x[b])
assert sum(s.diff(field(b,c),x[a]) for a,b,c in cyc(0,1,2))==0
record("26-29","spin-2 ranks 8 complex, 16 real including stacked maps; exact and nonclosed two-forms")
# 4.33-42: inverse frame h[mu,a]; vector components are columns.
h=diag(1,u,u*v,1)
metric=(h*eta*h.T).inv()
assert h.T*metric*h==eta
V=M([u,v,u*v,w])
assert h.T*metric*V==eta*h.inv()*V
C=eta*coeff(K)
aff=(h*C-h.diff(u))*h.inv()
assert h.diff(u)-h*C+aff*h==s.zeros(4)
assert ((h*V).diff(u)+aff*h*V-h*(V.diff(u)+C*V)).applyfunc(s.expand)==s.zeros(4,1)
# Coordinate basis reassembled from the frame gives zero bracket.
for a,b,k in product(range(3),repeat=3):
    assert s.simplify(X(a,b,k)*h[k,k]/(h[a,a]*h[b,b])+
        (s.diff(1/h[b,b],x[a])*int(b==k)-s.diff(1/h[a,a],x[b])*int(a==k))*h[k,k])==0
Y=M([u,v+u**2,w,2*s.Symbol('z')])
xx=M([u,v,w,s.Symbol('z')])
G=Y.jacobian(xx)
assert G.det()==2 and all(G[i,j].diff(xx[k])==G[i,k].diff(xx[j]) for i,j,k in product(D,repeat=3))
assert M([u,v+u**2,w,xx[3]]).jacobian(xx).det()==1
Q=diag(1,u,1/u,1)
assert Q.det()==1 and Q[1,1].diff(u)!=Q[1,0].diff(v)
for k in D:
    change=lambda z: total((G.inv()[i,k]*z.diff(xx[i]) for i in D),4) if z.cols==4 else sum((G.inv()[i,k]*z.diff(xx[i]) for i in D),s.zeros(4,1))
    Ap=G*(G.inv()[0,k]*aff*G.inv()+change(G.inv()))
    assert (change(G*V)+Ap*G*V-G*(change(V)+G.inv()[0,k]*aff*V)).applyfunc(s.simplify)==s.zeros(4,1)
record("33-42","projection, frame commutator and affine product rule; Jacobian det 2 and nonintegrable det 1")




