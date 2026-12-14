(* Execute the released notebook in a fresh, headless kernel. Replace only
   the front end's NotebookDirectory[] with the extracted notebook location.
   Parse each cell immediately before evaluating, so loading the package
   changes the symbol search path for later cells, just as in an open notebook. *)
base=FileNameJoin[{Directory[],"wolfram"}];
book=Get[FileNameJoin[{base,"QuantumGravity.nb"}]];
boxes=Cases[book,Cell[BoxData[b_],"Input",___]:>b,Infinity];
If[Length[boxes]!=6,Exit[1]];
evaluate[b_]:=ReleaseHold[ToExpression[b,StandardForm,HoldComplete]/.HoldPattern[NotebookDirectory[]]->base];
res=Table[evaluate[bx],{bx,boxes}];
If[!TrueQ[Last[res]],Exit[2]];
If[!TrueQ[(Total[#[[All,2]]]&/@res[[{2,3}]])=={256,256}],Exit[3]];
If[!TrueQ[Abs[res[[4,1]]-2.459923641995547]<10^-11 && Length[res[[5]]]==10],Exit[4]];
Print["Released notebook: six inputs evaluated in order. Both spectra, pair field and ten scalar modes passed."];
Exit[0];
