# Provenance for Task record and corrected spin-transport dictionary

PROJECT QuantumGravity

The registered calculation identifiers are G1, G2, G3, G4, G5, L1, L10, L11, L12, L13, L14, L15, L16, L17, L18, L19, L2, L20, L21, L22, L23, L24, L25, L26, L27, L28, L29, L3, L30, L31, L32, L33, L34, L35, L36, L37, L38, L39, L4, L40, L41, L42, L43, L44, L45, L46, L47, L48, L49, L5, L50, L51, L5S, L6, L7, L7a, L8, L9, M1, M2, M3, M4, M5, O2, O3, R5, W1, W12, W13, W14, W15, W16, W19, W2, W20, W22, W3, W4, W5, W6, X1, X2, X3, Y1, Y2.

## Inputs and conventions

Record date 13 December 2026, Pacific time. The requested local context is version 1.0 dated 29 November 2026. Its SHA-256 starts with 4126ae868a40d438. The governing rules have digest prefix 5f56ad1a733de4a7. The input by Eric A. Lord, Proceedings of the Cambridge Philosophical Society 69, 423--442 (1971), was checked against this exact SHA-256. Concatenate the two lines.

```powershell
c928b11e5721bb37093f9b19b19e8e9d
4a743fcd3f8f4779e804845fcaff2275
```

All twenty scanned pages were inspected, with enlarged review of the connection and curvature equations. No paper or page image is distributed. Only the indicated context, instructions and paper are project inputs to the derivations. Unrelated notebooks and earlier drafts are excluded. The evidence is algebraic or numerical within the stated model. A test on a chosen input can refute a universal identity. Passing a test at one point does not prove such an identity.

## How to reproduce the calculations

Start at the root of the clean checkout of https://github.com/once-ere/gpt-try.git on Windows in PowerShell. Use Python 3.14.5, SymPy 1.14.0, NumPy 2.4.6 and Matplotlib 3.11.0. Run with assertions enabled. Each program exits on a failed assertion. The following algebraic checks require neither an evolution solver nor a downloaded physics dataset.

```powershell
python code/checks/model.py
python code/checks/lord.py
python code/checks/curvature.py
python code/checks/gravity.py
python code/checks/loops.py
python code/checks/extensions.py
python code/checks/witness.py
python code/checks/matching.py
python code/checks/figures.py
```

M1 to M5 cover the representation, pair symmetry, mass matrix, stationary model and full fermion spectrum. L numbers refer to Lord's Section 4. L5S covers source contraction and scaling. G1 to G5 cover geometry, stress variation and binding. O1 to O3 cover loops, the intertwiner and matter algebra. X1 to X4 add metric, gauge and phase checks. Y1 to Y3 give small curvature witnesses and additional algebra. D1 to D3 and P5 test the heavy scalar reduction, finite ensemble and radial variation. F generates the figures. Numeric torsion witnesses use the NumPy default generator with seed 1971 and integer matrices. The small witnesses use exact matrices.

CMake 4.1.2 with the Visual Studio 2022 C toolchain and Windows SDK produced the C executable. Rust 1.91.1 with Cargo uses a separate workspace and a locked dependency-free manifest. The empty workspace section isolates the crate from an invalid ancestor manifest. C2 and C5 enumerate exchange parities and allowed angular momenta. R5 constructs occupation rows and bounds their lowest energy.

```powershell
cmake -S code/checks/c -B code/build/native -G "Visual Studio 17 2022" -A x64
cmake --build code/build/native --config Release
& code/build/native/Release/pair_checks.exe
cargo run --locked --offline --manifest-path code/checks/rust/Cargo.toml
```

The installed Wolfram 15.0.1 kernel ran W1 through W22. These include an independent chiral rank comparison, trace and curvature tests. Maple 2025 checked exact derivatives and exchange symmetry in P2 and P4. The owner authorized Windows applications and the batch engine. No ordinary differential equation integrator is used.

```powershell
$ws = 'C:\Program Files\Wolfram Research\WolframScript'
& "$ws\wolframscript.exe" -file code/checks/independent.wls
$mp = 'C:\Program Files\Maple 2025\bin.X86_64_WINDOWS'
& "$mp\cmaple.exe" -q code/checks/pair.mpl
& "$mp\cmaple.exe" -q code/checks/matching.mpl
```

MATLAB R2025a is unexecuted. The installed application rejected its license at startup with error minus 8.2 on the original launch and on one owner-requested retry. No MATLAB output is counted. The owner authorized continuation. This invocation is recorded for reproduction after activation. It is the exception to the verified runs.

```powershell
$ml = 'C:\Program Files\MATLAB\R2025a\bin'
& "$ml\matlab.exe" -batch "run('code/checks/pair.m')"
```

## Document control

The claims ledger contains the exact text, check identifiers and source commit prefixes for computed paragraphs. Editorial metadata, definitions, model choices and open questions are carried as assumptions with explicit roles. Identifiers at a paragraph's end apply to its calculations and displays. Illustrations cite their generator and underlying checks. A human or independent reader still needs to judge whether the stated checks support the scope of each claim.

Use MiKTeX with pdfLaTeX, Latin Modern, amsmath, amssymb, graphicx, xcolor, geometry, hyperref and REVTeX 4.2 installed. The gate compares the source records, registered ledger and complete Markdown and TeX renderings. Each of three compilation passes rechecks the TeX. Run from the checkout root. The following commands rebuild from the registered source. A changed paragraph needs deliberate registration after verification. The build never enrolls a change.

```powershell
python code/build.py emit
python code/build.py verify
python code/build.py build
```

For an adversarial gate test with temporary copies, the page rendering check and the repository code layout check, install Poppler with pdfinfo and pdftoppm on the command path. Use a checkout with the cited check commits in its history.

```powershell
python code/verify.py
```

The verification covers the printed records and their check references. The compiler does not try to prove natural-language statements. Program output and tested parameter choices delimit the conclusions. The author's affiliation is a placeholder. Submission is reserved to the author.
