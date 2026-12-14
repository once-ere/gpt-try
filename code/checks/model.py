"""Exact tests of the local field content and a separate reduced pairing model.
Run with ordinary (non-optimized) Python. E denotes the two-dimensional skew form.
"""
import sys
from itertools import product
from collections import Counter
import sympy as s

if not __debug__:
    sys.exit("Run without -O: these certificates require assertions")
I, eye, M, diag, kron = s.I, s.eye, s.Matrix, s.diag, s.kronecker_product
p = [eye(2), M([[0,1],[1,0]]), M([[0,-I],[I,0]]), diag(1,-1)]
E = I*p[2]
gamma = [kron(p[1],eye(2))]+[kron(E,P) for P in p[1:]]
sing = -diag(E,E)
vec = lambda A: A.reshape(len(A),1)
def run():
    # A boost of rapidity ln(4) along the third axis and the commutant
    # of all rotations and boosts on one complex Dirac column.
    B = diag(s.Rational(1,2),2,2,s.Rational(1,2))
    assert B.H*gamma[0]*B == gamma[0]
    assert (B.H*B)[0,0] == s.Rational(1,4)
    A = M(4,4,s.symbols('a:16'))
    gens = [diag(j*P,P) for P in p[1:] for j in (1,-1)]
    equations = [z for L in gens for z in A*L-L*A]
    solutions = s.linsolve(equations,list(A))
    assert A.subs(dict(zip(A,next(iter(solutions))))) == diag(A[1,1],A[1,1],A[3,3],A[3,3])
    d = s.solve(2*s.Symbol('d')+1-4)[0]
    assert (d,4-2*d,4-4*d)==(s.Rational(3,2),1,-2)
    print("M1 boost density 1/4, scalar invariant, complex commutant",solutions,"dimensions",d,4-2*d,4-4*d)
    # All local s-wave spin-zero tensors in the stated isospin basis.
    for F in (sing,diag(E,-E)):
        for L in gens:
            # For rotations a missing common factor -i/2 is immaterial.
            assert L.T*F+F*L==s.zeros(4)
        Y = kron(F,E)
        assert Y-Y.T == s.zeros(8)
        trip = [kron(F,E*P) for P in p[1:]]
        assert M.hstack(*map(vec,trip)).rank()==3
        for Y in trip:
            assert Y.T == -Y
        for i,j in product(range(3),repeat=2):
            t=kron(eye(4),p[i+1]/2)
            assert t.T*trip[j]+trip[j]*t == sum(
                (-I*s.LeviCivita(i,j,k)*trip[k] for k in range(3)),s.zeros(8))
    print("M2 local singlet antisymmetric projection zero, triplet rank 3, all generator tests passed")
    # A symmetric tensor transforms as U D U^T. A doublet H has charge
    # one and D charge two. Work in the neutral lower-component alignment.
    g,b,v,w,h,r,mu,lam,beta = s.symbols('g b v w h r mu lam beta', positive=True)
    T = [g*P/2 for P in p[1:]]+[b*eye(2)]
    H = M([0,v])/s.sqrt(2)
    D = diag(0,w)/s.sqrt(2)
    tangent = [vec(t*D+D*t.T).col_join(t*H) for t in T]
    mass = M(4,4,lambda i,j: 2*s.re(tangent[i].dot(tangent[j],hermitian=True))).applyfunc(s.simplify)
    z = v**2+4*w**2
    assert (mass - diag(g**2*(v**2+2*w**2)/4,g**2*(v**2+2*w**2)/4,z*M([[g*g/4,-g*b/2],[-g*b/2,b*b]]))).applyfunc(s.expand)==s.zeros(4)
    assert (mass*M([0,0,2*b,g])).applyfunc(s.expand)==s.zeros(4,1)
    assert mass.rank()==3 and mass.subs(v,0).rank()==3
    assert (p[3]*D*p[3]==D and p[3]*H==-H)
    # Positive sum of squares with D proportional to H H^T. Pure
    # triplet uses det D; aligned rank-one D minimizes it for beta>0.
    R,U,K=s.symbols('R U K',real=True)
    P=lam*(R-v**2/2)**2+mu**2*U**2+beta*K**2
    assert s.hessian(P,(R,U,K))==diag(2*lam,2*mu**2,2*beta)
    assert (D-s.sqrt(2)*w*H*H.T/v**2)==s.zeros(2)
    assert D.det()==0 and (D.H*D).trace()==w**2/2
    print("M3 neutral alignment, residual sign and gauge mass matrix",mass)
    # One collective channel, G/N times pair hopping including diagonal.
    # Compare the HS saddle, anomalous 2PI stationarity and KS functional.
    xi,G,x,t,phi,n,u = s.symbols('xi G x t phi n u',positive=True)
    En = s.sqrt(xi**2+x**2)
    bdg=M([[xi,-x],[-x,-xi]])
    assert bdg**2==En**2*eye(2)
    assert s.expand((I*t*eye(2)-bdg).det()+t**2+En**2)==0
    # Complex Gaussian with sources: completing the square.
    y,k,l=s.symbols('y k l')
    assert s.expand(x*y/G-x*l-y*k-((x-G*k)*(y-G*l)/G-G*k*l))==0
    V=x**2/G+xi-En
    assert s.simplify(V.diff(x)-2*(x/G-x/(2*En)))==0
    # Trace variation for arbitrary invertible 2x2 Green function at one frequency.
    S=M(2,2,s.symbols('a:4'))
    S0=I*t*eye(2)-xi*p[3]
    F=-s.log(S.det())+(S0*S).trace()-G*S[0,1]*S[1,0]
    grad=M(2,2,lambda i,j:F.diff(S[j,i]))
    assert (grad+S.inv()-S0+G*M([[0,S[0,1]],[S[1,0],0]])).applyfunc(s.simplify)==s.zeros(2)
    assert s.simplify((I*t*eye(2)-bdg).inv()[0,1]-x/(t*t+En**2))==0
    assert s.integrate(x/(t*t+En**2),(t,0,s.oo)).simplify()==s.pi*x/(2*En)
    # KS constrained pure-state density n counts both modes. Berry one-form
    # and expectation from the normalized even trial vector.
    state=M([s.cos(u),s.exp(I*phi)*s.sin(u)])
    assert s.simplify((I*state.H*state.diff(phi))[0]+s.sin(u)**2)==0
    assert s.trigsimp((state.H*M([[0,-x],[-x,2*xi]])*state)[0].subs(phi,0)-2*xi*s.sin(u)**2+2*x*s.sin(u)*s.cos(u))==0
    dens=xi*n-G*n*(2-n)/4
    ns=1-2*xi/G
    xs=s.sqrt(G**2/4-xi**2)
    assert dens.diff(n).subs(n,ns).simplify()==0 and dens.diff(n,2)==G/2
    assert (V.subs(x,xs)-dens.subs(n,ns)).simplify()==0
    assert (V.diff(x,2).subs(x,xs)-8*xs**2/G**3).simplify()==0
    pars={xi:s.Rational(1,2),G:4}
    assert [a.subs(pars) for a in (ns,xs,dens.subs(n,ns).simplify(),En.subs(x,xs))]==[s.Rational(3,4),s.sqrt(15)/2,-s.Rational(9,16),2]
    print("M4 determinant, square completion, 2PI variation and integral, density and Berry phase; n=3/4 gap parameter=sqrt(15)/2 energy/site=-9/16 pole=2")
    # Independent finite Fock-space solution on 8 modes. Each elementary
    # annihilation crosses the occupied lower modes, hence the parity sign.
    def annihilate(j):
        return s.MutableSparseMatrix(256,256,{(a^(1<<j),a):(-1)**((a% (1<<j)).bit_count()) for a in range(256) if a&(1<<j)})
    ops=[annihilate(j) for j in range(8)]
    for i,j in product(range(8),repeat=2):
        assert ops[i]*ops[j].T+ops[j].T*ops[i]==int(i==j)*s.SparseMatrix.eye(256)
        assert (ops[i]*ops[j]+ops[j]*ops[i]).is_zero_matrix
    A4=sum((ops[j+1]*ops[j] for j in range(0,8,2)),s.SparseMatrix.zeros(256))
    H4=s.SparseMatrix.diag(*[s.Rational(a.bit_count(),2) for a in range(256)])-A4.T*A4
    energies=Counter()
    for block in H4.connected_components():
        energies.update(H4.extract(block,block).eigenvals())
    gs=A4.T**2*s.SparseMatrix.eye(256)[:,0]
    assert gs.dot(gs)==24 and H4*gs==-4*gs
    assert sorted(energies.items())[:2]==[(-4,1),(-3,2)]
    print("M5 exact finite spectrum (energy, multiplicity)",sorted(energies.items()))
if __name__=="__main__":
    run()

