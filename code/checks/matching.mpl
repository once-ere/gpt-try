# Independently solve the Gaussian elimination and evaluate the slopes
# of supporting lines on the finite ensemble in units of E0.
restart:
with(LinearAlgebra):
V := m^2*(d-c)*(u-h)+(y*u*p+z*q*d)/2:
sol := solve({diff(V,d)=0,diff(V,u)=0},{d,u}):
if simplify(subs(sol,V)-(y*h*p+z*q*c)/2+y*z*p*q/(4*m^2))<>0 then error "elimination" fi:
R := Matrix([[1,0],[0,1],[1,0],[0,1]])/sqrt(2):
epsilon := Matrix([[0,1],[-1,0]]):
if Norm(simplify(Transpose(R).(-DiagonalMatrix([epsilon,epsilon])).R+epsilon),infinity)<>0 then error "projection" fi:
# Evaluate every dual supporting-line inequality, including odd sectors.
for j from 0 to 3 do
  slope := j-3/2:
  for b from 0 to 4 do
    for k from 0 to 4-b do
      n := b+2*k:
      z0 := n/2-k*(5-b-k)-j*(j-4)-slope*(n-2*j):
      if z0<0 then error "support" fi:
      if b=0 and (k=j or k=j+1) and z0<>0 then error "contact" fi:
    od:
  od:
od:
printf("P5 Gaussian matching and spin projection, four supporting lines PASS\n"):
quit:
