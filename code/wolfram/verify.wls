(* This invocation starts in a fresh kernel. No .wl source is loaded
   until the native artifact has already passed the exact assertions. *)
Get[FileNameJoin[{Directory[],"code","build","wolfram","QuantumGravity.mx"}]];
If[!TrueQ[QuantumGravity`VerifyBuild[]],Exit[1]];
nb=Get[FileNameJoin[{Directory[],"code","wolfram","QuantumGravity.nb"}]];
inputs=Cases[nb,Cell[BoxData[b_],"Input",___]:>b,Infinity];
If[Length[inputs]!=6 || !AllTrue[inputs,MatchQ[ToExpression[#,StandardForm,HoldComplete],_HoldComplete]&],Exit[2]];
Print["V4 native artifact reloaded and six notebook inputs parsed"];Exit[0];
