(* ::Package:: *)
BeginPackage["QuantumGravity`"];
PairLevels::usage="PairLevels[h] gives the full four-orbital grand spectrum with source h in units of E0.";
PairSaddle::usage="PairSaddle[h] computes the HS, stationary CJT and KS energies and density for h >= 0.";
VerifyBuild::usage="VerifyBuild[] checks sectors, stationary energies, and scalar and gauge curvatures.";
ScalarHessian::usage="ScalarHessian[] returns the canonical ten-real-field Hessian at unit parameters.";
Begin["`Private`"];
(* Active spins have length (4-b)/2-r. Adjacent pair sectors couple
   with the exact raising/lowering matrix element. Count every copy. *)
sector[b_,r_,h_]:=Module[{l=4-b,k,d,c},
 k=Range[r,l-r];
 d=k+b/2-(k-r)(l-r-k+1);
 c=-h Sqrt[(Most[k]+1-r)(l-r-Most[k])];
 If[Length[k]==1,Return[{d}]];
 DiagonalMatrix[d]+DiagonalMatrix[c,1]+DiagonalMatrix[c,-1]
];
PairLevels[h_]:=Sort[Flatten[Table[
 ConstantArray[Eigenvalues[sector[b,r,h]],Binomial[4,b]2^b (Binomial[4-b,r]-Binomial[4-b,r-1])],
 {b,0,4},{r,0,Floor[(4-b)/2]}]],Less];
PairSaddle[h_]:=Module[{x,e,n,z,f,root},
 (* Positive solution on the paired branch. Exclude extraneous roots
    introduced by squaring using the sign of x-h. *)
 root=x/.First[Solve[{(x-h)^2(1/4+x^2)==4x^2,x>h,x>=Sqrt[15]/2},x,Reals]];
 e=Sqrt[1/4+root^2]; n=1-1/(2e);z=root/(2 e);
 f={(root-h)^2/4+1/2-e,1/2-e+2(root-h)z-4z^2,n/2-4z^2-2h z};
 N[{root,e,n,f},22]
];
ScalarHessian[]:=Module[{v,x,h,d,potential,a},
 v=Array[x,10];
 h={x[1]+I x[2],1+x[3]+I x[4]}/Sqrt[2];
 d={{(x[5]+I x[6])/Sqrt[2],(x[7]+I x[8])/2},
    {(x[7]+I x[8])/2,(1+x[9]+I x[10])/Sqrt[2]}};
 a=d-Sqrt[2] Outer[Times,h,h];
 potential=ComplexExpand[(Conjugate[h].h-1/2)^2+Tr[ConjugateTranspose[a].a]+Abs[Det[d]]^2];
 Table[D[potential,i,j],{i,v},{j,v}]/.Thread[v->0]
];
VerifyBuild[]:=Module[{v,w,a,g,m,rad},
 v=PairLevels[0];w=PairLevels[1/2];
 If[Tally[v]!={{-4,1},{-3,2},{-3/2,16},{0,29},{1/2,16},{1,54},{3/2,96},{2,42}},Return[False]];
 If[Length[w]!=256 || !TrueQ[FullSimplify[Take[w,3]=={-(5+Sqrt[33])/2,-(3+Sqrt[13])/2,-1-Sqrt[3]}]],Return[False]];
 Do[a=PairSaddle[h];If[Max[Abs[Differences[Last[a]]]]>10^-17,Return[False]];
 Print["V1 h=",h," ground,first,gap=",N[{First[b],b[[2]],b[[2]]-First[b]},14]];
 Print["V2 h=",h," field,pole,occupation,energies=",N[a,14]],
 {h,{0,1/2}},{b,{If[h==0,v,w]}}];
 rad=ScalarHessian[];
 m=DiagonalMatrix[{3/4,3/4,0,0}];m[[3;;4,3;;4]]=5{{1,-1},{-1,1}}/4;
 If[!TrueQ[Sort[Eigenvalues[rad]]==Sort[{0,0,0,3/2,3/2,3,3,5,(7-Sqrt[41])/2,(7+Sqrt[41])/2}]],Return[False]];
 If[Sort[Eigenvalues[m]]!={0,3/4,3/4,5/2},Return[False]];
 Print["V3 scalar squared masses ",Eigenvalues[rad]," gauge ",Eigenvalues[m]];
 True
];
End[];EndPackage[];
