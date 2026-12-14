# Exact algebra, no ODE solver. X is a real pairing amplitude.
restart:
with(LinearAlgebra):
requireZero := proc(x) if simplify(x) <> 0 then error "residual",x fi end proc:
eng := sqrt(xi^2+X^2):
pot := X^2/G+xi-eng:
requireZero(diff(pot,X)-2*X*(1/G-1/(2*eng))):
requireZero(subs({X=sqrt(15)/2,xi=1/2,G=4},pot)+9/16):
requireZero(subs({X=sqrt(15)/2,xi=1/2,G=4},diff(pot,X, X))-15/32):
# The complex Gaussian is checked before identifying conjugate sources.
requireZero(X*Y/G-X*L-Y*K-(X-G*K)*(Y-G*L)/G+G*K*L):
# E tensor E is symmetric even though its individual factors are skew.
eps2 := Matrix([[0,1],[-1,0]]):
Z := KroneckerProduct(DiagonalMatrix([eps2,eps2]),eps2):
requireZero(Norm(Z-Transpose(Z),infinity)):
printf("P2 P4 exchange, Gaussian, gap stationarity, minimum and curvature PASS\n"):
quit:
