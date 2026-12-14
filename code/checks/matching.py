"""Connect a heavy scalar truncation to the collective Hamiltonian, then
compute the exact finite ensemble density functional without mean field.
"""
import sympy as s
from model import sing,M,eye,E
if not __debug__:raise RuntimeError("Assertions required")
# P is a commuting composite source at this step. Conjugate coordinates
# are denoted by a second independent symbol before imposing reality.
m,y,yc,d,dc,p,pc,c,cc=s.symbols('M y yc d dc p pc c cc')
potential=m**2*(d-c)*(dc-cc)+(y*dc*p+yc*pc*d)/2
stationary=s.solve([potential.diff(d),potential.diff(dc)],[d,dc],dict=True)[0]
expected=(y*cc*p+yc*c*pc)/2-y*yc*pc*p/(4*m**2)
assert (potential.subs(stationary)-expected).simplify()==0
# Positive-energy spin columns normalized to one, in the rest approximation.
R=eye(2).col_join(eye(2))/s.sqrt(2)
assert R.T*sing*R==-E and R.T*R==eye(2)
A=R.T*sing*R
assert A[1,0]-A[0,1]==2
volume,N,Gc=s.symbols("V N Gc",positive=True)
assert s.solve(s.Eq(s.Symbol("G")/N,volume*Gc*(2/volume)**2),s.Symbol("G"))[0]==4*Gc*N/volume
print("D1 projected coefficient 2, Gc=y yc/(4 M^2), G=4 N Gc/V, source retained if c is nonzero")
# Exact diagonal sectors from the constant-row bound. Take the lower
# convex envelope of (particle count, grand energy), allowing mixtures.
levels={}
for b in range(5):
    for k in range(5-b):
        n=2*k+b
        val=s.Rational(n,2)-k*(5-b-k)
        levels[n]=min(val,levels.get(n,val))
points=[]
def slope(a,b):return (b[1]-a[1])/(b[0]-a[0])
for item in sorted(levels.items()):
    while len(points)>=2 and slope(points[-2],points[-1])>=slope(points[-1],item):
        points.pop()
    points.append(item)
slopes=[slope(a,b) for a,b in zip(points,points[1:])]
assert points==[(0,0),(2,-3),(4,-4),(6,-3),(8,0)]
assert slopes==[s.Rational(j,2) for j in (-3,-1,1,3)]
assert slopes[2]-slopes[1]==1
assert levels[3]-levels[4]==s.Rational(5,2)
print("D2 support points",points,"ensemble slopes",slopes,"jump 1; odd cost 5/2")
# Simple scalar normalizations and stationary pairing-sector Hessian.
v,f,w,m0=s.symbols('v f w m0',positive=True)
a=s.symbols('a',nonnegative=True)
assert s.diff((f*f-v*v)**2/4,f,2).subs(f,v)==2*v*v
assert s.diff(m0**2*(a-w*f*f/v**2)**2/2,a).subs({a:w,f:v})==0
print("D3 lower alignment and doublet radial curvature at fixed effective v")
