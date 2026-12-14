(* Independent differentiation of the product-state bond and number energy.
   Energies are divided by E0. The lattice spacing is the length unit. *)
ok[tag_,t_]:=If[TrueQ[FullSimplify[t]],Print[tag," PASS"],Print[tag," FAILED"];Exit[2]];
f[n_]:=Sqrt[n (2-n)]/2;
hop=1/4; on=5/2; coupling=on+6 hop;
bond=-2 hop f[m] f[n] Cos[q];
cost=hop ((f[m]-f[n])^2+2 f[m] f[n](1-Cos[q]));
ok["S1",bond==cost-hop (f[m]^2+f[n]^2) && coupling==4];
pot=n/2-coupling f[n]^2;
rule={n->3/4,m->3/4,q->0};
rho=D[bond,q,q]/.rule;
stiff=-D[bond,m,n]/.rule;
ok["S2",rho==15/128 && stiff==1/120 && (D[pot,n]/.rule)==0 && D[pot,n,n]==2];
kn=2+stiff ell;
evol={{0,2 rho ell},{-2 kn,0}};
ok["S3",evol.evol==-4 kn rho ell IdentityMatrix[2] && (evol.evol/.ell->0)==ConstantArray[0,{2,2}]];
w2=4 kn rho ell/.ell->4 Sin[p/2]^2;
ok["S4",Limit[w2/p^2,p->0]==15/16 && (w2/.p->Pi/2)==121/64];
(* Count the commuting generators on a single complex Dirac column. *)
pa=PauliMatrix/@Range[3]; z=Array[mat,{4,4}];
gens=Flatten[Table[KroneckerProduct[DiagonalMatrix[{1,s}],a],{s,{-1,1}},{a,pa}],1];
co=CoefficientArrays[Flatten[Table[g.z-z.g,{g,gens}]],Flatten[z]][[2]];
ok["S5",MatrixRank[co]==14 && And@@Table[g.DiagonalMatrix[{u,u,v,v}]==DiagonalMatrix[{u,u,v,v}].g,{g,gens}]];
(* Real two-level eigenvectors reflected around the two-pair state. *)
ham=DiagonalMatrix[{0,-3,-4,-3,0}]+DiagonalMatrix[{-1,-Sqrt[3/2],-Sqrt[3/2],-1},1]+DiagonalMatrix[{-1,-Sqrt[3/2],-Sqrt[3/2],-1},-1];
lo=-(5+Sqrt[33])/2; hi=-(3+Sqrt[13])/2;
gnd={1,-lo,2 Sqrt[3/2] lo/(4+lo),-lo,1};
exc={1,-hi,0,hi,-1};
ok["S6",ham.gnd==lo gnd && ham.exc==hi exc && gnd.exc==0];
Exit[0];
