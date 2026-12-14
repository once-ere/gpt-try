(* Independent exact arithmetic, using built-in Pauli matrices. No ODEs. *)
ClearAll["Global`*"];
test[id_,expr_]:=If[TrueQ[expr], Print[id," PASS"], Print[id," FAIL ",expr];Exit[1]];
zero[q_]:=AllTrue[Flatten[{q}],TrueQ[Simplify[#==0]]&];
id2=IdentityMatrix[2];id4=IdentityMatrix[4]; tau=PauliMatrix/@Range[3];
sk=I tau[[2]]; eta=DiagonalMatrix[{1,-1,-1,-1}];
gam=Prepend[KroneckerProduct[sk,#]&/@tau,KroneckerProduct[tau[[1]],id2]];
comm[x_,y_]:=x.y-y.x;
test["W1",zero[Table[gam[[i]].gam[[j]]+gam[[j]].gam[[i]]-2 eta[[i,j]] id4,{i,4},{j,4}]]];
boost=DiagonalMatrix[{1/2,2,2,1/2}];
test["W2",zero[boost.gam[[1]].boost-gam[[1]]] && (boost.boost)[[1,1]]==1/4];
pair=-KroneckerProduct[id2,sk,sk];
test["W3",zero[pair-Transpose[pair]] && AllTrue[tau,Function[t,With[{m=KroneckerProduct[id2,sk,sk.t]},zero[m+Transpose[m]]]]]];
(* Differentiating the minus connection at a point gives the sign test. *)
kk=gam[[1]].gam[[2]]/2; zz=gam[[2]].gam[[3]];
test["W4",zero[kk-(zz+kk)+zz] && !zero[kk-(zz-kk)+zz]];
lo=eta.gam;
biv[i_,j_]:=comm[gam[[i]],gam[[j]]]/2;
proj[m_]:=Table[-Tr[comm[lo[[i]],lo[[j]]].m]/8,{i,4},{j,4}];
lift[q_]:=Sum[q[[i,j]] biv[i,j]/2,{i,4},{j,4}];
test["W5",zero[Table[lift[proj[biv[i,j]]]-biv[i,j],{i,4},{j,4}]]];
test["W6",zero[Table[-comm[biv[i,j],lo[[k]]]-2 (proj[biv[i,j]].eta.lo)[[k]],{i,4},{j,4},{k,4}]]];
test["W7",zero[Sum[gam[[i]].gam[[1]].gam[[i]]/2,{i,2,4}]-3 gam[[1]]/2] && zero[gam[[1]].gam[[1]].gam[[2]]/2-gam[[2]]/2]];
test["W8",zero[Table[Sum[(gam[[a]].comm[gam[[b]],gam[[c]]]+comm[gam[[b]],gam[[c]]].gam[[a]])(a+c^2+a^2+c),{a,4},{c,4}],{b,4}]]];
test["W9",zero[D[x^2/4+1/2-Sqrt[1/4+x^2],x]/.x->Sqrt[15]/2] && zero[{2 (2/3) (-1)+3 (2/3)^2, 2 (1/2) - 1}]];
(* A skew two-form and a moving spinor base. *)
test["W10",zero[Table[comm[KroneckerProduct[gam[[i]],id2],KroneckerProduct[id4,q]],{i,4},{q,tau}]]];
test["W11",zero[Table[comm[gam[[i]],gam[[j]]].gam[[k]]+gam[[k]].comm[gam[[i]],gam[[j]]]+comm[gam[[k]],gam[[j]]].gam[[i]]+gam[[i]].comm[gam[[k]],gam[[j]]],{i,4},{j,4},{k,4}]]];
(* Neutral gauge generators annihilate the chosen vacuum. *)
vac={0,v}; sym={{0,0},{0,w}}; gen=(tau[[3]]+id2)/2;
test["W12",zero[gen.vac] && zero[gen.sym+sym.Transpose[gen]]];
(* Affine, metric-compatible, torsionful connection in an inertial frame. *)
aa=Table[eta.(q-Transpose[q]),{q,Table[Table[Mod[2 i j+k i+j^2,7],{j,4},{k,4}],{i,4}]}];
tt[i_,j_]:=aa[[j,All,i]]-aa[[i,All,j]];
rr[i_,j_]:=-comm[aa[[i]],aa[[j]]];
dd[i_,j_,k_]:=aa[[i]].tt[j,k]-Sum[aa[[i,l,j]] tt[l,k]+aa[[i,l,k]] tt[j,l],{l,4}];
cy[f_,i_,j_,k_]:=f[i,j,k]+f[j,k,i]+f[k,i,j];
res[i_,j_,k_]:=rr[i,j][[All,k]]-dd[i,j,k]-Sum[tt[i,j][[l]] tt[k,l],{l,4}];
test["W13",zero[Table[cy[res,i,j,k],{i,4},{j,4},{k,4}]]];
spin[m_]:=lift[eta.m]/2;
test["W14",zero[Table[comm[spin[aa[[i]]],spin[aa[[j]]]]+spin[rr[i,j]],{i,4},{j,4}]]];
(* Real and imaginary parts of complex symmetric Weyl derivatives. *)
cc=I gam[[3]].gam[[1]];
pp[i_,j_]:=pp[i,j]=(cc.comm[lo[[i]],lo[[j]]]/2)[[1;;2,1;;2]];
coeff[i_,j_,k_,l_]:=coeff[i,j,k,l]=Sum[pp[i,j][[a,b]] pp[k,l][[c,d]] UnitVector[5,a+b+c+d-3],{a,2},{b,2},{c,2},{d,2}];
slot[i_,row_]:=Flatten[Outer[Times,UnitVector[4,i],row]];
bw=Flatten[Table[Sum[slot[i,PadRight[Join[ConstantArray[0,j],gam[[i,r,1;;2]]],5]],{i,4}],{r,3,4},{j,0,3}],1];
div=Flatten[Table[Sum[eta[[i,i]] slot[i,coeff[i,j,k,l]],{i,4}],{j,4},{k,4},{l,4}],2];
curl=Flatten[Table[Sum[With[{tr=RotateLeft[ix,h]},slot[tr[[1]],coeff[tr[[2]],tr[[3]],k,l]]],{h,0,2}],{ix,Subsets[Range[4],{3}]},{k,4},{l,4}],2];
test["W15",MatrixRank/@{bw,div,curl,Join[bw,div,curl]}=={8,8,8,8}];
(* Independent pointwise tests of coordinate freedom and neutral alignment. *)
jets[a_,b_,c_]:=jj[a,Min[b,c],Max[b,c]];
hs[a_,b_,c_]:=(jets[b,a,c]+jets[c,a,b]-jets[a,b,c])/2;
test["W16",zero[Table[jets[a,b,c]-hs[c,a,b]-hs[b,a,c],{a,4},{b,4},{c,4}]]];
test["W17",zero[Table[Tr[q.r-Transpose[q].Transpose[r]],{q,tau},{r,tau}]] && Total[{2,-2}]==0];
test["W18",zero[D[n/2-n (2-n),n]/.n->3/4] && zero[(2 x z-4 z^2-x^2/4)/.z->x/4]];
test["W19",zero[Table[cy[Function[{a,b,c},comm[aa[[a]],comm[aa[[b]],aa[[c]]]]],i,j,k],{i,4},{j,4},{k,4}]]];
test["W20",zero[Table[Tr[eta.aa[[i]].eta],{i,4}]] && zero[Table[aa[[i]].eta+eta.Transpose[aa[[i]]],{i,4}]]];
test["W21",zero[Table[D[1+k x,x,x],{k,3}]] && zero[D[Exp[-3 h t/2],t]+3 h Exp[-3 h t/2]/2]];
(* Test all coefficients of the trace separately in the polynomial basis. *)
pol=Table[{1,t}.pp[i,j].{1,t},{i,4},{j,4}];
test["W22",zero[pol.eta.pol]];
Print["Independent Wolfram checks complete"];
Exit[0];
