(* Exact independent check. Construct quadratic and linear parts directly
   as matrices on the 24 antisymmetric connection coordinates. No ODEs. *)
ClearAll["Global`*"];
ok[key_,cond_]:=If[TrueQ[cond],Print[key," PASS"],Print[key," FAIL"];Exit[1]];
zero[q_]:=And@@(TrueQ[Simplify[#==0]]&/@Flatten[{q}]);
sg={1,-1,-1,-1}; met=DiagonalMatrix[sg]; id=IdentityMatrix[2];
pa=PauliMatrix/@Range[3];
gm=Prepend[KroneckerProduct[I pa[[2]],#]&/@pa,KroneckerProduct[pa[[1]],id]];
ch=I Dot@@gm;
keys=Flatten[Table[Prepend[bc,a],{a,4},{bc,Subsets[Range[4],{2}]}],1];
(* Levi-Civita symbol uses the order 1,2,3,4 here. *)
cc[a_,b_,c_]:=Which[b==c,0,b<c,x[a,b,c],True,-x[a,c,b]];
vars=x@@@keys;
ac[a_,b_,c_]:=sg[[b]] cc[a,b,c];
r=Sum[sg[[b]](ac[a,a,d]ac[b,d,b]-ac[b,a,d]ac[a,d,b]),{a,4},{b,4},{d,4}];
ok["U1",MatrixRank[Table[D[r,a,b],{a,vars},{b,vars}]]==24];
ax=Array[j,4];
du=Table[Sum[Signature[{i,a,b,c}]cc[a,b,c]/6,{a,4},{b,4},{c,4}],{i,4}];
spin=I Sum[cc[a,b,c](gm[[a]].gm[[b]].gm[[c]]+gm[[b]].gm[[c]].gm[[a]])/8,{a,4},{b,4},{c,4}];
ok["U2",zero[spin-3 Sum[sg[[i]]du[[i]]gm[[i]].ch,{i,4}]/2]];
lag=-r/(2 k)+3 du.met.ax/2;
rule=Table[x@@key->k Sum[Signature[Prepend[key,i]]ax[[i]],{i,4}]/4,{key,keys}];
ok["U3",zero[Table[D[lag,a],{a,vars}]/.rule] && zero[(lag/.rule)-3 k ax.met.ax/16] && zero[lag/.Thread[vars->0]]];
pr=Join[id,id]/Sqrt[2]; 
ok["U4",zero[Table[Transpose[pr].gm[[1]].gm[[j]].ch.pr,{j,4}]-Prepend[pa,0 id]] && Sort[Eigenvalues[Total[KroneckerProduct[#,#]&/@pa]]]=={-3,1,1,1}];
ok["U5",zero[Table[Sum[sg[[b]]ac[b,a,b]+sg[[a]]ac[b,b,a],{b,4}],{a,4}]]];
Exit[0];
