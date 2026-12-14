(* Run from the repository root with the installed WolframScript kernel.
   Export the context as a native cache, and write a portable notebook
   that loads the adjacent plain-text package using NotebookDirectory[]. *)
root=Directory[];
out=FileNameJoin[{root,"code","build","wolfram"}];
If[!DirectoryQ[out],CreateDirectory[out,CreateIntermediateDirectories->True]];
Get[FileNameJoin[{root,"code","wolfram","QuantumGravity.wl"}]];
If[!TrueQ[QuantumGravity`VerifyBuild[]],Print["BUILD FAILED"];Exit[1]];
cache=FileNameJoin[{out,"QuantumGravity.mx"}];
If[FileExistsQ[cache],Export[cache,"","Text"]];
DumpSave[cache,{"QuantumGravity`","QuantumGravity`Private`"}];
If[!FileExistsQ[cache] || FileByteCount[cache]<128,Exit[2]];
nb=Notebook[{
 Cell["Toward Quantum Gravity","Title"],
 Cell["Exact calculations for the dark spinor","Subtitle"],
 Cell["Evaluate in order. The energy unit is E0. The four orbitals have single particle energy E0/2 and collective attraction 4 E0. The source h multiplies minus the sum of pair creation and pair removal.","Text"],
 Cell[BoxData[RowBox[{"Get","[",RowBox[{"FileNameJoin","[",RowBox[{"{",RowBox[{RowBox[{"NotebookDirectory","[","]"}],",","\"QuantumGravity.wl\""}],"}"}],"]"}],"]"}]],"Input"],
 Cell["Finite spectrum and multiplicities","Section"],
 Cell[BoxData[RowBox[{"Tally","[",RowBox[{"PairLevels","[","0","]"}],"]"}]],"Input"],
 Cell[BoxData[RowBox[{"Tally","[",RowBox[{"PairLevels","[",FractionBox["1","2"],"]"}],"]"}]],"Input"],
 Cell["Stationary pairing energy","Section"],
 Cell["Entries give total pairing field, quasiparticle pole, occupation and the three energies in the order Hubbard-Stratonovich, Cornwall-Jackiw-Tomboulis and Kohn-Sham. They use the same uniform pairing approximation.","Text"],
 Cell[BoxData[RowBox[{"PairSaddle","[",FractionBox["1","2"],"]"}]],"Input"],
 Cell["Scalar mass matrix","Section"],
 Cell["The Hessian uses ten canonically normalized real fluctuations. The two vacuum scales, tensor mass and scalar couplings are set to one in the chosen units.","Text"],
 Cell[BoxData[RowBox[{"Eigenvalues","[",RowBox[{"ScalarHessian","[","]"}],"]"}]],"Input"],
 Cell[BoxData[RowBox[{"VerifyBuild","[","]"}]],"Input"]},StyleDefinitions->"Default.nb"];
Put[nb,FileNameJoin[{root,"code","wolfram","QuantumGravity.nb"}]];
Print["Wolfram package and notebook built with ",$Version];Exit[0];
