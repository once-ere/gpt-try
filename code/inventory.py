"""Scope of the independent calculations at revision 68efe1d.
A partial result names the earlier checkpoint. A dash means absent. A plus
means the task was already computed in that implementation. Identifiers
refer to mathematical operations, not to PDF rendering or packaging.
"""
# Key, historical check groups, prior Wolfram/Rust/C, observable.
spec="""lift|L1 L2 L3 L4 L5 L8 L9 L10 L12 L22 W1 W2 M1 O3|W1 R9 C9|Complex Lorentz lift, adjugates, both frame actions, generators and boosts
frame|L6 L7 L7a|_ _ _|Leibniz, noncommuting derivations, structure coefficients and Jacobi
moving|L11 L13 L14 L30 L31 W4|W4 R9 C9|Rest wave, moving lift and wrong sign on both tensor powers
projection|L15 L16 L17 L18 L19 L20 L21 L23 L24 L25 L32 W5 W6 W20|W6 R9 C9|Inverse trace, moving gamma, dual signs, full alternating tensor
spin2|L26 L27 L28 W15 R10 Y1 W22|W15 R10 _|Slash, divergence, curl and stacked ranks over complex and real scalars, trace polynomial
forms|L29|_ _ _|Exact exterior derivative and nonclosed counterexample
affine|L33 L34 L35 L36 L37 L38 L39 L40 L41 L42|_ _ _|Frame projection, bracket, affine product rule, Jacobians, integrability
hessians|L43 L44 L45 L46 L47 L48 W14 W20|W14 _ _|Metric reconstruction, spinor and covector second derivatives with torsion
bianchi|L49 L50 L51 W13 W19 Y2|W13 _ _|Both Bianchi sums, printed residual, separate derivative and product witnesses
sourceTrace|L5S|_ _ _|Four-index source trace reversal, inverse metric scaling
freedom|X1 W16 S5 M1|W16 _ _|Forty metric derivatives, two commutants and scaling dimensions
cosmology|G1 G2 W7 W9 W21 C9 R9 X4|W7 R9 C9|Two full metrics, connections, spin lifts, curvature and Einstein tensors
square|G3 W10 Y3|W10 _ _|Riemann basis rank and Dirac square, product-gauge covariance
stress|G4 X4 W8 W11 A4|W11 _ _|Ten inverse metric variations of frame, determinant, Dirac, scalar and vector actions
fluid|G4 X4 W9 W21|W9 _ _|Continuity, expansion solutions, static clocks and first variation
binding|G5|_ _ _|Radial normalization, gradient, inverse radius, minimum
loop|O1 C10 R11|_ + C10|Polarized composition, Moufang and both divisions
charges|O2 O3|_ _ _|Quaternion products, determinants, automorphism, charge action and dispersion
pairForms|M2 P2 C2 W3 O3|W3 _ C2|Both local pair forms, exchange, triplet action, lower projection
symmetry|M3 X2 O3 W12 W17|W12 R12 C11|Tensor ranks, disconnected sign, stabilizer, Yukawa and charge traces
vectors|M3 X2 V3 C11 R12|V3 R12 C11|Doublet and tensor Gram matrices, null and massive eigenvectors
scalar|D3 A3 V3 O3 R12 C11|+ R12 C11|Potential variations, ten-field Hessian and spectrum
contorsion|T1 T2 T4 U1 U2 U3 U5 C8 R8|U3 R8 C8|Full 24-variable elimination, divergence, axial Clifford contraction and boost
contact|T3 T4 U3 U4|U4 _ _|Rest projection, spin eigenvalues, torsion-free limit and contact strengths
matching|D1 P5|_ _ _|Complex heavy-field elimination, spin normalization, source and volume coefficient
fermions|M5 R5 C5 X3 Y3|V1 R5 C5|Mode anticommutators, finite ground column, adjacent states, number and parity gaps
ensemble|D2 P5 X3|_ R6 _|Supporting lines, sector minima, mixtures, jump and fixed-count levels
eigenstates|A1 S6 C6 R6 V1|+ R6 C6|Sourced ground and first vectors, orthogonality, count below minus three
gaussian|M4 P4|_ _ _|Independent complex shifts, determinant, inverse and frequency integrals
legendre|M4 X3 W18|W18 _ _|Full propagator derivative, anomalous trace and double counting
berry|M4 X3|_ _ _|State expectations, Berry derivative, density elimination and phase inertia
saddle|M4 P4 X3 Y3 C5 R5|W9 R5 C5|Threshold, minimum, curvature and density saddle
response|A2 A7 C7 R7 V2|V2 R7 C7|Restricted sourced CJT derivative, density curvature, stationary values
lattice|A5 S1 S2 S3 S4 C11 R12|+ R12 C11|Spatial bond, stiffness, density curvature, mode and slope
spectra|N1 C6 R6 V1 M5|+ + +|Two complete ordered spectra with degeneracies
plots|F A6|_ _ _|All plotted series for eleven figures including markers"""
records=[line.split("|") for line in spec.splitlines()]

def inventory():
    import csv,json
    from pathlib import Path
    import build
    mapped=set()
    with open("results/omissions.csv","w",newline="",encoding="utf8") as out:
        w=csv.writer(out,lineterminator="\n")
        w.writerow(["calculation","check_ids","Wolfram_68efe1d","Rust_68efe1d","C_68efe1d","scope"])
        for key,ids,before,scope in records:
            labels=[{"_":"missing","+":"present"}.get(s,"partial "+s) for s in before.split()]
            w.writerow([key,ids,*labels,scope])
            mapped.update(ids.split())
    # V4 parses Wolfram notebook cells and reloads the kernel image.
    # It is an artifact check, reported separately from physics calculations.
    physics=build.ids-{"V4"}
    if mapped!=physics:raise RuntimeError((physics-mapped,mapped-physics))
    print(len(records),"calculation families covering",len(mapped),"IDs")
if __name__=="__main__":inventory()
