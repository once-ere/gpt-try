# Provenance for Task record and corrected spin-transport dictionary

PROJECT QuantumGravity

The registered calculation identifiers are A2, A4, A6, C8, C9, D1, F, G1, G2, G3, G4, G5, L1, L10, L11, L12, L13, L14, L15, L16, L17, L18, L19, L2, L20, L21, L22, L23, L24, L25, L26, L27, L28, L29, L3, L30, L31, L32, L33, L34, L35, L36, L37, L38, L39, L4, L40, L41, L42, L43, L44, L45, L46, L47, L48, L49, L5, L50, L51, L5S, L6, L7, L7a, L8, L9, M1, M2, M3, M4, M5, O2, O3, P5, R10, R5, R8, R9, T1, T2, T3, T4, U1, U2, U3, U4, U5, W1, W10, W11, W12, W13, W14, W15, W16, W19, W2, W20, W21, W22, W3, W4, W5, W6, W7, W8, W9, X1, X2, X3, X4, Y1, Y2, Y3.

## Inputs and conventions

Record date 13 December 2026, Pacific time. The requested local context is version 1.0 dated 29 November 2026. Its SHA-256 starts with 4126ae868a40d438. The governing rules have digest prefix 5f56ad1a733de4a7. The input by Eric A. Lord, Proceedings of the Cambridge Philosophical Society 69, 423--442 (1971), was checked against this exact SHA-256. Concatenate the two lines.

```powershell
c928b11e5721bb37093f9b19b19e8e9d
4a743fcd3f8f4779e804845fcaff2275
```

All twenty scanned pages were inspected, with enlarged review of the connection and curvature equations. No paper or page image is distributed. Only the indicated context, instructions and paper are project inputs to the derivations. Unrelated notebooks and earlier drafts are excluded. The evidence is algebraic or numerical within the stated model. A test on a chosen input can refute a universal identity. Passing a test at one point does not prove such an identity.

## How to reproduce the calculations

Start at the root of the clean checkout of https://github.com/once-ere/gpt-try.git on Windows in PowerShell. Use Python 3.14.5, SymPy 1.14.0, NumPy 2.4.6 and Matplotlib 3.11.0. Run with assertions enabled. Each program exits on a failed assertion. The following algebraic checks require neither an evolution solver nor a downloaded physics dataset.

For a single command to repeat Python and both Maple calculations, use the following invocation. It also builds the equation index from the completed calculation groups and checks that every number from (4.1) to (4.51), plus (4.7a), occurs. An index entry identifies a test group. It is not an independent proof.

```powershell
python code/checks/reproduce.py
```

To run each mathematical program in isolation use the commands below.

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
python code/checks/torsion.py
python code/checks/response.py
```

M1 to M5 cover the representation, pair symmetry, mass matrix, stationary model and full fermion spectrum. L numbers refer to Lord's Section 4. L5S covers source contraction and scaling. G1 to G5 cover geometry, stress variation and binding. O1 to O3 cover loops, the intertwiner and matter algebra. X1 to X4 add metric, gauge and phase checks. Y1 to Y3 give small curvature witnesses and additional algebra. D1 to D3 and P5 test the heavy scalar reduction, finite ensemble and radial variation. F generates the figures. Numeric torsion witnesses use the NumPy default generator with seed 1971 and integer matrices. The small witnesses use exact matrices.

Use CMake 4.1.2, the Visual Studio 2022 x64 C toolchain, Windows SDK and Rust 1.91.1 with Cargo. The dependency-free crate has an isolated workspace. The following driver checks registered documents before building. The all target compiles the C programs in Release mode, runs CTest, builds and tests locked offline Rust, executes the Rust release, runs the independent Wolfram checks, builds the notebook and native image, then reloads that image in a fresh kernel. It compares two full 256-state spectra. An unsuccessful command stops the build. Individual targets are c, rust and wolfram. Only all assembles the ZIP under code/build.

```powershell
python code/native.py all
```

Equivalent CMake and Cargo commands for the separate executable targets follow. The CMake generator is for the installed Windows toolchain. Run all commands from the project root.

```powershell
$gen = 'Visual Studio 17 2022'
$out = 'code/build/c-release'
cmake -S code/c -B $out -G $gen -A x64
cmake --build $out --config Release
ctest --test-dir $out -C Release --verbose
$manifest = 'code/rust/Cargo.toml'
cargo build --release --offline --locked --manifest-path $manifest
cargo test --release --offline --locked --manifest-path $manifest
& code/rust/target/release/dark-pair-check.exe
```

C2 and C5 test exchange and the finite benchmark. R5 checks the lowest energy by occupation rows. C6 and R6 generate all levels. C7 and R7 compare stationary calculations and C8 and R8 test directional derivatives of the contorsion action. C9 and R9 use Clifford blades and Dirac matrices. R10 tests spin-two minors modulo 101. C10 and R11 test loop identities. C11 and R12 check mass and stiffness examples.

T1 through T4 and U1 through U5 test the independent connection, axial source and rest projection. A1 through A7 test the frozen pair source, scalar and gauge variations, lattice motion and four figures. S1 through S6 include bond derivatives, the single-column commutant and finite eigenvectors. V1 through V4 cover exact sector spectra, stationary values, mass matrices and native reload. N1 compares all sorted eigenvalues including multiplicity with absolute tolerance 0.0000000001 in the chosen energy unit.

The installed Wolfram 15.0.1 kernel ran W1 through W22. These include an independent chiral rank comparison, trace and curvature tests. Maple 2025 checked exact derivatives and exchange symmetry in P2 and P4. The owner authorized Windows applications and the batch engine. No ordinary differential equation integrator is used.

```powershell
$ws = 'C:\Program Files\Wolfram Research\WolframScript'
$app = "$ws\wolframscript.exe"
& $app -file code/wolfram/independent.wls
& $app -file code/wolfram/extension.wls
& $app -file code/wolfram/spatial.wls
& $app -file code/wolfram/build.wls
& $app -file code/wolfram/verify.wls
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

For a separate test of the published Windows archive, run the replay command. It verifies the pinned archive digest, extracts the release into an isolated temporary directory and compares all four executable outputs with the recorded results. One Wolfram kernel loads the extracted native image. Another executes all six notebook inputs in order with the extracted directory supplying the front end location. The package command then checks the binary inventory and both complete spectral tables. It assembles and reads back the article, supplemental material and author archives under build/submission. The article and supplemental archives retain the relative figure paths. The cover letter remains separate.

```powershell
python code/replay.py
python code/package.py
```

The verification covers the printed records and their check references. The compiler does not try to prove natural-language statements. Program output and tested parameter choices delimit the conclusions. The author's affiliation is a placeholder. Submission is reserved to the author.
