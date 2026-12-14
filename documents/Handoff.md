# Handoff for the dark spinor and Lord calculation

PROJECT QuantumGravity

## Contents

- Decision record and remaining work
- Symbol decisions by input
- What is being compared
- A connection functional
- An equation-by-equation audit of Section 4
- Where Einstein dynamics enters
- Inputs and conventions
- How to reproduce the calculations
- Document control

## Decision record and remaining work

For the proposed single Dirac field, a boost of rapidity $\log 4$ scales the first density coefficient to $1/4$. The local four-fermion operator has dimension six. The commuting complex-linear endomorphisms of one Dirac representation are scalar on each chirality. Treat the two right-handed columns from the loop as representation data. Adding an independent left-handed doublet and quantizing are new hypotheses. **[M1, W2, O2]**

A symmetric tensor of dark weight two admits a lower-component vacuum with a residual sign in addition to the continuous circle. A scalar doublet of weight one aligned in that component removes the sign. The residual operator on the two dark labels is $\mathrm{diag}(1,0)$. These are weights of the dark group only. **[M2, M3, X2, W3, W12]**

The reduced grand Hamiltonian is $\xi N_f-(G/4)\mathcal B^\dagger\mathcal B$, with particle count $N_f$ and $\mathcal B$ the sum of spin-pair annihilators on four orbitals. At $\xi=E_0/2$, $G=4E_0$ in energy units $E_0$, its ground and first excited energies are $-4E_0,-3E_0$. Holding four particles fixed gives gap $4E_0$. The shared stationary approximation gives a quasiparticle cost $2E_0$. A dynamical matching calculation to the dark scalar theory remains open. **[M4, M5, X3, R5]**

The homogeneous solution tests the spin dilution term $3\dot a/(2a)$ for scale factor $a(t)$. The static test uses a position-dependent clock rate. The gravitational binding estimate concerns two Newtonian particles. Neither a cosmological abundance nor a many-body gap from gravity was calculated. **[G1, G2, G4, G5]**

The objective is an equivalence of spin derivatives, followed by a test of the original dark-spinor potential and revisions. The source paper was inspected on twenty pages. The owner's Windows equivalents and a process-by-process and review-stage time limit of 360 seconds were authorized. A MATLAB license error prevented script execution on both authorized launches. A separate reader examined documents against the ledger, without program or reasoning access.

The exact text of the referenced Parts C.4, D.13, E.10 and F had not been supplied at the time of this record. The explicit instructions governed the checks. Reconcile those parts when received. No earlier project's conclusions about the printed equations were imported. No independent definition of cg or ncg was provided. The internal quotient used here assumes the commuting action. The author chose bibliographic credit for published sources used.

The article is a research draft. No transfer to a journal has been made. Original scientific priority, author approval, completeness against the missing parts and journal readiness are unverified. The source scan remains outside the repository.

## Symbol decisions by input

The M31 context fixes signature, chiral order, the map of quaternion units, spinor charge basis and the distinction between operators and numerical columns. The scanned paper by E. A. Lord, Proc. Cambridge Philos. Soc. 69, 423--442 (1971), uses a different spin label, an opposite chirality convention, derivative-last affine indices and a minus spin connection. The task statement supplies the proposed symmetry, potential and restrictions. The project rules supply the execution and evidence requirements. The project root contains code for reproducible calculations, documents for reader outputs, figures for plots and results for test records. Local notebooks are private inputs excluded from version control. The unrelated dimension-specific notebooks and papers are outside this input set.

Definition. A suffix LL preserves a named M31 object. Plain frame gamma matrices mean the numerical matrices $\gamma_{\rm LL}$ with a frame label. Coordinate gamma matrices are $Y^\mu$. $\mathsf{Sing}=C_{\rm LL}\gamma^{\rm ch}_{\rm LL}$ is the invariant two-spinor pairing form, with $C_{\rm LL}=i\gamma^2\gamma^0$. $E=i\sigma_2$ is the skew form $\mathsf E_{\rm LL}$. The displayed $J^{AB}$ is a Clifford bivector, distinct from an angular momentum generator $J^j_{\rm LL}$.

Definition. The matrix $B=M_{\rm LL}(q)$ acts on right-handed columns. Lord's two-dimensional spin matrix is denoted by $A=(B^\dagger)^{-1}$ when writing $S=\mathrm{diag}(A,B)$. Upright frame positions on other symbols use $A,B$ as indices only. $\Gamma^\rho{}_{\mu\nu}$ puts the derivative first. $\Gamma^{\rm L}_{\nu\mu}{}^\rho$ puts it last. $K_\mu$ denotes the required spin matrix in the minus convention. $\Omega_\mu$ is the plus-convention matrix. $G_{\rm N}$ is Newton's constant. $g_{\rm L}$ is the coefficient of Lord's antisymmetric potential and $g_{\mu\nu}$ is the metric.

Definition. An uppercase hat marks a quantized field when ambiguity is possible. In the single-field trial $\Psi$ abbreviates $\Psi_{\rm ds}$, the integration variable associated with the operator $\widehat\Psi_{\rm ds}$. The enlarged field has two dark components, each a Dirac column. The project matrices $\tau_j$ are Pauli matrices on internal indices. The task's half-normalized matrices are $t_j=\tau_j/2$. The gauge fields called DS and YDS in the proposal are $W^j_\mu$ and $B_\mu$, with couplings $g_{\rm d},b_{\rm d}$. $Q_{\rm Lord}$ denotes solely the residual dark generator. A spinor charge denotes a loop tangent vector. The two meanings of charge are separate.

Definition. The scalar $D$ has two dark indices, the operator $\mathcal D_\mu$ differentiates fields and the symbol $D_\mu$ in the numbered audit follows Lord. The doublet $H$ is distinct from the expansion rate $H_{\rm c}$. The tensor $P_{ab}$ has dark species labels. $P_{AB}$ in the spin-two audit has frame indices and is a chiral matrix. Scalar $N(x)$ is the lapse, whereas integer $N$ counts orbitals. $G$ in the reduced Hamiltonian is an energy and $G_{\rm c}$ is a cutoff coupling. A matrix $G$ in the coordinate-change derivation denotes a Jacobian. $V_0$ is independent of the gap and of the coefficients of the original trial.

Each meaning above is fixed by its object type, index positions and declared domain. Local dummy names in a finite calculation are scoped to that calculation. The notation does not transplant particle identities from another gauge theory.

## What is being compared

Definition. M31 is the real vector space of Hermitian two by two matrices $X=x^0 1_2+x^j\sigma_j$. Here $1_d$ is the identity of size $d$, $i^2=-1$, $j=1,2,3$, and repeated spacetime indices run from 0 to 3. Use $\hbar=c=1$ and $\eta=\mathrm{diag}(1,-1,-1,-1)$. A curved spacetime uses a copy of M31 in each orthonormal tangent frame. Frame labels are $A,B,C$ and coordinate labels are Greek. Work on an oriented, time-oriented spin patch, where frames admit consistent spinor lifts.

Write $E=i\sigma_2$, $\sigma^A=(1_2,\boldsymbol\sigma)$ and $\bar\sigma^A=(1_2,-\boldsymbol\sigma)$. Explicitly

$$\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad \sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad \sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.$$

 Multiplying gives $\det X=(x^0)^2-\sum_j(x^j)^2$. The adjugate of a two by two matrix $Y$ is $-EY^T E$, as entrywise multiplication shows. Applying this to each $\sigma^A$ gives its barred partner. **[O2, L1, L2, L3, L4, L5, W1]**

The Clifford algebra is generated by matrices with $\{\gamma^A,\gamma^B\}=2\eta^{AB}1_4$. Use

$$\gamma^A=\begin{pmatrix}0&\sigma^A\\\bar\sigma^A&0\end{pmatrix},\qquad J^{AB}=\tfrac12[\gamma^A,\gamma^B].$$

 Multiplying the blocks gives $\sigma^A\bar\sigma^B+\sigma^B\bar\sigma^A=2\eta^{AB}1_2$, proving the relation. The project chirality $\gamma^{\rm ch}_{\rm LL}=i\gamma^0\gamma^1\gamma^2\gamma^3=\mathrm{diag}(-1_2,1_2)$ places the left-handed spinor first. Lord's chirality in (1.9, 1.13) is its negative. Brackets mean a commutator and braces an anticommutator. **[L5, L9, W1, O3]**

A bi-quaternion is a quaternion with complex coefficients $q_p$, $p=0,\ldots,3$. The map $M_{\rm LL}$ sends the scalar unit to $1_2$ and the three imaginary units to $-i\sigma_j$. These four matrices form a complex basis and multiply by the quaternion rule $e_1e_2=e_3$ and cyclic permutations, $e_j^2=-1$. Thus $B=M_{\rm LL}(q)$ has determinant $\sum_p q_p^2$. Restricting to determinant one gives exactly $SL(2,\mathbb C)$, the group of complex two by two matrices of determinant one. **[O2, L1, L8, L9, L10, L22, L30]**

Take Lord's two by two matrix to be $A=(B^\dagger)^{-1}$, where the dagger denotes conjugate transpose. The change $B\mapsto A$ is an involutive homomorphism since taking the dagger and taking the inverse each reverse product order. His spin lift is therefore precisely $S=\mathrm{diag}(A,B)$ in the project convention. A change of representation replaces matrices by $S\gamma^A S^{-1}$ and columns by $S\psi$. Its upper block is $A\sigma^A A^\dagger$ with the frame label held fixed, and the lower block is the adjugate. Here and below the letter naming a matrix in a product is distinguished from an index in a superscript. **[L1, L2, L3, L4, L5, L8, L10, L22, L30]**

An active Lorentz transformation sends $X$ to $BXB^\dagger$. Taking the trace against $\sigma^\mu/2$ gives its real matrix $\Lambda^\mu{}_\nu=\mathrm{tr}(\sigma^\mu B\sigma^\nu B^\dagger)/2$. Determinants preserve the interval. In $S^{-1}\gamma^\mu S$, the upper block $B^\dagger\sigma^\mu B$ has these same coefficients by cyclicity, and the lower block follows by adjugation. Hence $S^{-1}\gamma^\mu S=\Lambda^\mu{}_\nu\gamma^\nu$. The two lifts $B$ and $-B$ give the same vector map. In a passive change of spin basis a fixed geometric vector keeps its coordinates. The actions agree after this distinction and the inverse convention are specified. **[L8, L10, L12, L22, W2]**

## A connection functional

Definition. A coframe or vierbein $e^A{}_\mu$ measures coordinate displacements in an orthonormal frame. Its inverse $h^\mu{}_A$ supplies the basis vectors. A connection is the matrix added to a derivative to compare neighboring components. Assume $g_{\mu\nu}=\eta_{AB}e^A{}_\mu e^B{}_\nu$ and vanishing torsion, the antisymmetric part of the coordinate connection. Define $Y^\mu=h^\mu{}_A\gamma^A$.

Metric compatibility says $\partial_\mu g_{\nu\rho}=\Gamma^\lambda{}_{\mu\nu}g_{\lambda\rho}+\Gamma^\lambda{}_{\mu\rho}g_{\nu\lambda}$. Add the expression with $\mu,\nu$ exchanged and subtract the derivative with respect to $\rho$. Symmetry in the lower pair leaves

$$\Gamma^\lambda{}_{\mu\nu}=\tfrac12g^{\lambda\rho}(\partial_\mu g_{\rho\nu}+\partial_\nu g_{\rho\mu}-\partial_\rho g_{\mu\nu}).$$

 Here $g^{\mu\nu}$ is the inverse metric. Writing $\Gamma_\mu$ for this matrix on vectors, resolve the derivative of each frame vector along the other three and itself. This gives

$$\omega_\mu=\eta e(\partial_\mu h+\Gamma_\mu h),\qquad \Omega_\mu=\tfrac14\omega_{\mu AB}J^{AB}.$$

 Differentiating $h^T g h=\eta$ gives $\omega_\mu^T=-\omega_\mu$. The sums count both orders of each pair. **[G1, G2, L33, L34, L35, L36, L37, L38, L43, L44]**

Anticommuting one gamma through two gives $[J^{AB},\gamma^C]=2(\eta^{BC}\gamma^A-\eta^{AC}\gamma^B)$. Thus $[\Omega_\mu,\gamma^C]=-\omega_\mu{}^C{}_B\gamma^B$. Substitution of the frame derivative now gives

$$\partial_\mu Y^\nu+[\Omega_\mu,Y^\nu]+\Gamma^\nu{}_{\mu\rho}Y^\rho=0.$$

 This compatibility is the reason for the factor $1/4$. **[G1, G2, L19, W5, W6]**

Write Lord's spin derivative (4.13) as $\partial_\mu-K_\mu$. The connection required by covariance in this sign convention is obtained by applying $S(\partial_\mu+\Omega_\mu)S^{-1}$ to an arbitrary column. The product rule gives

$$K_\mu=(\partial_\mu S)S^{-1}-S\Omega_\mu S^{-1}.$$

 Consequently $(\partial_\mu-K_\mu)S\psi=S(\partial_\mu+\Omega_\mu)\psi$. For $S=1_4$ throughout the patch $K_\mu=-\Omega_\mu$. Equivalence of derivatives holds for all sections precisely when the multiplication terms agree in the same frame. It does not require an equation of motion. **[L13, L14, L30, L31, W4, G3]**

For fixed gamma matrices, frame and affine connection the difference of two compatible spin matrices commutes with every gamma. Solving those linear equations gives $z1_4$ with complex $z$. Restriction to traceless spin lifts removes it. A separate internal connection must be fixed independently. Even on a flat patch, $S=\exp(x^1 J^{01}/2)$ has derivative $J^{01}/2$ at zero and leaves the metric unchanged. Thus a prescription for the matrix in every gauge needs frame or spin-basis information. **[X1, W16, L31]**

There is a related restriction on any generally covariant local scalar of a metric and its first derivatives alone. Choose an orthonormal basis at a point. Write $q_{abc}=\partial_a g_{bc}$ there. A quadratic coordinate change with lowered second derivatives $-C_{abc}$ shifts $q_{abc}$ by $-C_{cab}-C_{bac}$. Choose $2C_{abc}=q_{bac}+q_{cab}-q_{abc}$. Substitution removes all 40 entries. Every such scalar therefore takes its value at $(\eta,0)$ on this signature class. This argument permits constants, additional fields, curvature and nonlocal prescriptions when their respective assumptions are changed. **[X1, W16]**

## An equation-by-equation audit of Section 4

Eric A. Lord, Proceedings of the Cambridge Philosophical Society 69, 423--442 (1971), uses a slash equation for symmetric multispinors. His first three sections pass from free spin equations to a curvature-like spin-two field and then introduce a current. Section 4 changes representation locally. Section 5 makes an additional identification of curvature with the field strength. Numbers in parentheses below are his. All traces here are ordinary four-dimensional Dirac traces unless a two by two matrix is displayed. Each L number denotes a program test of the corresponding item in Section 4. L5S denotes the separate source and scaling check. Definitions are tested for consistency and examples can disprove universal identities.

### Spin frames and derivations

Equations (4.1)--(4.5) follow from the block lift and adjugate just derived, which also give (1.1)--(1.4), (1.9), (1.10), (1.15), (1.21)--(1.23) in the chosen basis. In particular $\mathrm{adj}(AYA^\dagger)=(A^\dagger)^{-1}\mathrm{adj}(Y)A^{-1}$. Linear independence of Hermitian matrices alone is weaker than orthonormality. Doubling only $\sigma^0$ makes $(\gamma^0)^2=4\,1_4$. One must either transform the metric too or stay on the normalized orbit. The unrestricted similarity group of a four by four Clifford representation is larger than this selected lift. For example $\mathrm{diag}(2,1,1,1/2)$ has determinant one and its upper block has determinant two. **[Y1, L1, L2, L3, L4, L5, W1]**

Equations (4.6), (4.7) define derivations $d_A$ and $[d_A,d_B]=X_{AB}{}^C d_C$. Expand $[d_A,X_{BC}{}^E d_E]$ on a test function. Its coefficient of $d_F$ is $d_A X_{BC}{}^F+X_{BC}{}^E X_{AE}{}^F$. The cyclic sum over $A,B,C$ cancels by the operator Jacobi identity, yielding (4.7a) for an independent frame. For $d_1=\partial_u,d_2=u\partial_v,d_3=uv\partial_w$ at $u,v>0$, the brackets include $X_{12}{}^2=1/u$ and $X_{23}{}^3=u/v$. The program checks all coefficients. **[L6, L7, L7a]**

Equations (4.8)--(4.10) and (4.22) use the active identity above in the form $\gamma^A=\Lambda^A{}_B S\gamma^B S^{-1}$. The upper block of $J^{AB}/2$ is $(\sigma^A\bar\sigma^B-\sigma^B\bar\sigma^A)/4$. Equation (4.12) needs the summed label $B$ on the right gamma. For (4.11), act on a rest wave $e^{-imt}$ with real $m$. In the project convention $i\gamma^0\partial_t$ has eigenvalue $m$ on the positive rest column. Omitting $i$ gives $-im$. The project inserts $i$ for real mass. The covariance issue persists at zero mass. **[L8, L9, L10, L11, L12, L22, O3]**

For (4.12)--(4.14), a rank-$n$ column transforms by $S^{\otimes n}$. Differentiating gives one $dS$ per slot, requiring one $-K$ in each slot. With $d'_A=(\Lambda^{-1})^B{}_A d_B$, the needed connection is $K'_A=(\Lambda^{-1})^B{}_A SK_BS^{-1}+(d'_A S)S^{-1}$. Lord's added term uses $S d_A S^{-1}$. Even after transforming the derivative label this has the opposite sign. In (4.30)--(4.31) the label is fixed. At $S=1$, $dS=H$, the printed law leaves $2H\psi$. The corrected law leaves zero. For a moving lift of a fixed rotation one may take $S(x)=R(x)S_0R(x)^{-1}$, so $dS=[(dR)R^{-1},S]$. The test uses this nonconstant example on one and two slots. **[L11, L12, L13, L14, L30, L31, W4]**

### Recovering coefficients without a trace convention ambiguity

For (4.15) let $U_{BC}=g_{\rm L}a_{ABC}$ with derivative slot $A$ fixed and $g_{\rm L}$ Lord's coupling. Antisymmetrize the last pair. Then $K=\tfrac12 U_{BC}J^{BC}$. Cyclically moving a gamma through the trace by the Clifford rule gives $\mathrm{tr}(\gamma_A\gamma^B)=4\delta_A^B$ and $\mathrm{tr}(J_{AB}J^{CD})=4(\delta_A^D\delta_B^C-\delta_A^C\delta_B^D)$. Contracting fully gives

$$U_{BC}=-\tfrac14\mathrm{tr}(J_{BC}K).$$

 Consequently use $U'_{BC}=-\mathrm{tr}(J'_{BC} K')/4$ for (4.16) and (4.32), including all transformed labels. The printed homogeneous term of (4.16) also leaves an unmatched third label. In the fixed-label case $U'=U-\mathrm{tr}(J'_{BC}(dS)S^{-1})/4$ componentwise. The printed factor $-1/g_{\rm L}$ on the trace containing $S dS^{-1}$ must be $+1/(4g_{\rm L})$ with the transformed bivectors. **[L15, L16, L19, L20, L32, W5, W6]**

Equations (4.17)--(4.19) put $-C_B{}^E$ on a lower vector slot and its opposite transpose on an upper slot. Differentiating their contraction cancels these terms. For a moving normalized gamma basis impose $d\gamma_B-[K,\gamma_B]=C_B{}^E\gamma_E$. Right multiplication by $\gamma^E$ and tracing isolates one component. Since $[K,\gamma_B]=-2U_B{}^E\gamma_E$, the result replacing (4.20) is

$$C_B{}^E=2U_B{}^E+\tfrac14\mathrm{tr}[(d\gamma_B)\gamma^E].$$

 The two printed multipliers are 1 and $1/2$, respectively. In a constant frame taking $K=J^{01}$ gives $U_{01}=1$ and $C_0{}^1=-2$. Differentiating the traced Clifford relation gives $C_{BE}=-C_{EB}$, as in (4.24). It is the symmetrized product that is constant. **[L17, L18, L19, L20, L24, W6]**

For (4.21)--(4.23), set $H=(d'S)S^{-1}$. Differentiate the lower gamma transformation. For (4.21)--(4.23) the Lorentz transformation of frame labels $M=(\Lambda^{-1})^T$ is constant. If it too varies, differentiating $M$ adds $(d'M)M^{-1}$ to the transformed lower-slot coefficient. Besides the rotated derivative $d\gamma$, the product rule produces $[H,\gamma'_B]$. Its projected coefficient is $\mathrm{tr}(J'_B{}^E H)/2$ by cyclicity. The increment in $2U$ is its negative. This proves the cancellation with corrected factors. If the projection instead uses half a trace as printed, the extra term is twice this size. With (4.17) each lower slot of the volume form in (4.25) contributes a minus sign. The four insertions sum to $-\mathrm{tr}(C)\epsilon_{ABCD}=0$ since $C$ is metric skew. The overall sign is immaterial for this zero. **[L21, L22, L23, L24, L25, W6, W20]**

### A finite test of the spin-two step

For (4.26)--(4.28), take a completely symmetric rank-four column in the upper chiral block at a point. Its five entries are indexed by the number of second components. The four independent derivatives give 20 complex numbers $z_{A,r}$, $r=0,\ldots,4$. The slash equation has rows $\sum_A\sum_{b=0}^1(\gamma^A)_{ib}z_{A,r+b}$ for lower rows $i=2,3$ and $r=0,\ldots,3$, using zero-based matrix indexing. **[L26, L27, L28, W15]**

Form $P_{AB}$ from the upper block of $\mathrm{diag}(E,-E)J_{AB}$ as in the contraction in (2.7). For each $ABCD$, take the coefficients of the product $[(1,t)P_{AB}(1,t)^T][(1,t)P_{CD}(1,t)^T]$. These five coefficients multiply the five spinor entries. Overall nonzero real normalization has no effect on the homogeneous system. Apply this row to each derivative column. Contract the derivative with the first tensor index using $\eta$, or cyclically add over the derivative and the first two tensor indices. These give the divergence and curl matrices. Compatibility lets the construction be performed pointwise with covariant derivatives. **[L26, L27, L28, W15]**

The trace needs a separate test. Write $p_{AB}=(1,t)P_{AB}(1,t)^T$. Multiplication gives $(p_{01},p_{02},p_{03})=(1-t^2,i(1+t^2),-2t)=\mathbf v$ and $p_{jk}=-i\epsilon_{jkl}v_l$ with $\epsilon_{123}=1$ totally antisymmetric. Thus $\eta^{AD}p_{AB}p_{CD}=\eta_{BC}\mathbf v\cdot\mathbf v=0$ since $(1-t^2)^2-(1+t^2)^2+4t^2=0$. Each coefficient and its real part vanishes. The determinant identity $A^TEA=E$ supplies the invariant form for this contraction. **[Y1, W22]**

The slash, divergence and curl matrices each have complex rank eight. Stacking them with the slash matrix leaves rank eight. Equal row spaces give identical kernels. For the real tensor use the real part of each row, acting on real and imaginary variables by $[\mathrm{Re}\,P,-\mathrm{Im}\,P]$. Stacking the real divergence, curl and both parts of the slash equations gives rank 16, equal to each real system separately. This tests equivalence of first-derivative constraints under the indicated symmetries. Existence of a global potential is a different question. **[L26, L27, L28, W15]**

The cyclic derivative in (4.29) is a field condition. For a one-form $A$, set $f_{ij}=\partial_i A_j-\partial_j A_i$. In the torsion-free case the symmetric connection terms cancel in the cyclic sum and mixed partials cancel in pairs. This gives the local content of (5.9)--(5.10). For a separate arbitrary two-form with $f_{23}=uv$, $f_{31}=-u^2/2$, $f_{12}=0$ in coordinates $(u,v,w)$ the sum is $v$. Closure is additional input. **[L29, G1]**

### Coordinate indices and the two Bianchi identities

For (4.33)--(4.38) arrange the four independent reference vectors as the columns of $h$. Their pairings give $g^{-1}=h\eta h^T$, hence $h^Tgh=\eta$ by inversion. Projection of a covector is $h^T v$. With the vector connection $(C_{\rm v})^E{}_B=C_B{}^E$ on frame components, expand $(\partial+\Gamma)hV=h(\partial+C_{\rm v})V$. Cancel $h\partial V$ and solve $\Gamma=(hC_{\rm v}-\partial h)h^{-1}$. This is precisely the frame equation. In (4.39) expand $d_\mu=e^A{}_\mu d_A$ twice. The second derivatives subtract to $e^A{}_\mu e^B{}_\nu X_{AB}{}^C d_C$. The leftover coefficient is $d_\mu e^C{}_\nu-d_\nu e^C{}_\mu$. Multiplication by $h^\rho{}_C$ gives the new bracket coefficients. **[L33, L34, L35, L36, L37, L38, L39]**

In (4.40)--(4.42) put $h'=Gh$. The inverse frame picks up $G^{-1}$. For commuting coordinates, equality of mixed partials requires $\partial_\mu G^\rho{}_\nu=\partial_\nu G^\rho{}_\mu$ for a Jacobian. Locally integrate each closed row to a coordinate, on a contractible chart. Differentiating $V'=GV$ and solving for its connection gives $\Gamma'_\nu=(G^{-1})^\mu{}_\nu G(\Gamma_\mu G^{-1}+\partial_\mu G^{-1})$. Merely requiring determinant one misses the rescaling $z'=2z$ and admits $\mathrm{diag}(1,u,1/u,1)$, which violates the row condition. A general local coordinate change needs an invertible Jacobian and the integrability condition. For initially noncommuting derivatives the calculation must retain their bracket in (4.39). **[L40, L41, L42]**

To test torsion without changing index order, denote the vector connection by $A_\mu{}^\rho{}_\nu=\Gamma^{\rm L}_{\nu\mu}{}^\rho$. Let $T_{\mu\nu}{}^\rho=(A_\nu)^\rho{}_\mu-(A_\mu)^\rho{}_\nu$ as in (4.44). This is the negative of the frequently used derivative-first torsion. Lower its last index with $g$. Repeating the metric sum with the antisymmetric terms retained gives (4.43),

$$2g_{\rho\lambda}\Gamma^{\rm L}_{(\mu\nu)}{}^\lambda=\partial_\mu g_{\nu\rho}+\partial_\nu g_{\mu\rho}-\partial_\rho g_{\mu\nu}+T_{\nu\rho\mu}+T_{\mu\rho\nu}.$$

 Parentheses in this expression take the average. The torsion-free Christoffel symbol is only the metric part. **[L43, L44, L45, L46, W20]**

Define $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+[A_\mu,A_\nu]$ and $R^{\rm L}_{\mu\nu\rho}{}^\sigma=-(F_{\mu\nu})^\sigma{}_\rho$. This expands to (4.46). On covectors the connection is $-A_\mu^T$. In the second derivative the new covector slot contributes $-(A_\mu)^\lambda{}_\nu D_\lambda$. Form $(D_\mu D_\nu-D_\nu D_\mu)v_\rho$, letting the outer derivative act on both lower slots, to obtain (4.45), $R^{\rm L}_{\mu\nu\rho}{}^\sigma v_\sigma+T_{\mu\nu}{}^\lambda D_\lambda v_\rho$. Merely commuting matrices of differential operators without the derivative slot would omit the last term. **[L45, L46, L47, L48, W14]**

On spinors the same slot gives the same torsion term. Expand $D=\partial-K$ to find spin curvature $\partial_\nu K_\mu-\partial_\mu K_\nu+[K_\mu,K_\nu]$. By the commutator with gamma, the frame lift $a\mapsto(\eta a)_{AB}J^{AB}/4$ preserves brackets. Here $a=e(\partial h+Ah)$ is the frame connection with curvature $eFh$, obtained by applying the product rule to $eh=1$. Lowering the last index of $R^{\rm L}$ and projecting the last pair to the frame gives the matrix $\eta eFh$ because $F$ is metric skew. Thus (4.47)--(4.48) need $R^{\rm L}_{\mu\nu AB}J^{AB}/4$ with full ordered summation. For a small test let $B_j$ have unit entries at $(0,j)$ and $(j,0)$ and zero elsewhere. On a Cartesian patch take only $A_1=x^0 B_2$. At the origin $F_{01}=B_2$. The spin lift $J^{02}/2$ has entry $i/2$ at $(0,1)$ in zero-based notation. The printed multiplier doubles it. **[L47, L48, W14, Y2]**

For (4.49)--(4.51) let $\mathcal C$ add the three cyclic orders of $\lambda,\mu,\nu$. Expanding the nested commutator cancels each ordered triple. Acting on a covector with the inner commutator $R^{\rm L}+T D$, the derivative of the curvature contributes $D_\lambda R^{\rm L}_{\mu\nu}$, and the term $T_{\mu\nu}{}^\alpha[D_\lambda,D_\alpha]$ contributes $T_{\mu\nu}{}^\alpha R^{\rm L}_{\lambda\alpha}$. Hence (4.50) gives $\mathcal C(D_\lambda R^{\rm L}_{\mu\nu}+T_{\lambda\mu}{}^\alpha R^{\rm L}_{\nu\alpha})=0$ with the vector slots suppressed. **[L49, L50, L51, W13, W19]**

For the coefficient of a first derivative, commuting the inner pair past $D_\lambda$ also acts on its lower label, contributing $-R^{\rm L}_{\mu\nu\lambda}{}^\sigma D_\sigma$. Moving this term to the other side gives

$$\mathcal C R^{\rm L}_{\lambda\mu\nu}{}^\sigma=\mathcal C(D_\lambda T_{\mu\nu}{}^\sigma+T_{\lambda\mu}{}^\alpha T_{\nu\alpha}{}^\sigma).$$

 Both signs on the right differ from (4.51). At the origin in the preceding example the cyclic sums for $012$ and upper label 0 are $(-1,-1,0)$ in the order curvature, derivative, torsion product. Instead take constant $(A_0,A_1,A_2,A_3)=(B_1,B_3,B_2,0)$. For upper label 2 the same three sums are $(-1,-2,1)$. Thus both terms matter. With torsion set to zero the sign distinction disappears. **[L49, L50, L51, W13, Y2]**

## Where Einstein dynamics enters

In (5.1)--(5.7) fixing the spin representation sets $d\gamma=0$ so the corrected coefficient is $C_{BE}=2U_{BE}$. If $h=1+q f$ in (5.3), with coupling $q$ and fixed matrix $f$, direct differentiation gives $\delta h=f\delta q$, twice (5.4). From $g=(h\eta h^T)^{-1}$ the first metric change is $-(\eta f+f^T\eta)\delta q$ at zero. Using $qf/2$ in the starting expansion instead recovers the half factor. These are separate normalizations. **[L5S, L20, L37, L47]**

Assumption. For (5.8), (5.13), (5.17)--(5.18), identify the real spin-two tensor with $2R^{\rm L}_{\mu\nu\rho\sigma}/q$, $q\ne0$ constant, and impose zero torsion.

The cyclic derivative comes from the differential Bianchi identity. The vanishing trace becomes $R^{\rm L}_{\mu\nu}=0$, where $R^{\rm L}_{\mu\nu}=g^{\rho\sigma}R^{\rm L}_{\rho\mu\nu\sigma}$. The contraction first gives $-R_{\nu\mu}$. The torsion-free cyclic identity contracted on the first and fourth indices gives $R_{\nu\mu}=R_{\mu\nu}$ by antisymmetry of the last pair. It is minus the Ricci tensor $R_{\mu\nu}=(F_{\rho\nu})^\rho{}_\mu$ used here. Thus either contraction gives the vacuum equation. **[L5S, L26, L27, L28, L50, L51, Y1]**

Assumption. In place of the vacuum identification, for (5.20)--(5.25) let $j_{\mu\nu}$ be symmetric and $j=g^{\mu\nu}j_{\mu\nu}$. Assume the same scaled curvature equals a trace-free part plus $q(g_{\mu\rho}j_{\nu\sigma}-g_{\nu\rho}j_{\mu\sigma}+g_{\nu\sigma}j_{\mu\rho}-g_{\mu\sigma}j_{\nu\rho})$.

Contract the first and fourth slots. The four terms give $j_{\mu\nu},-g_{\mu\nu}j,j_{\mu\nu},-4j_{\mu\nu}$ after relabeling. Therefore $R^{\rm L}_{\mu\nu}=-q^2(j_{\mu\nu}+g_{\mu\nu}j/2)$, whose trace is $-3q^2 j$. Subtract half the metric times this trace and reverse the Ricci sign. The result is $G_{\mu\nu}=q^2(j_{\mu\nu}-g_{\mu\nu}j)$, with $G_{\mu\nu}=R_{\mu\nu}-g_{\mu\nu}R/2$ and $R=g^{\mu\nu}R_{\mu\nu}$. **[L5S]**

Assumption. Identify the last source with $8\pi G_{\rm N}T_{\mu\nu}$ for Newton's constant $G_{\rm N}$ and physical stress tensor $T_{\mu\nu}$. Require $\nabla^\mu(j_{\mu\nu}-g_{\mu\nu}j)=0$ as the source consistency condition. This fixes a source normalization independently of spin-basis covariance. No inference of the matter dynamics from the representation law is assumed.

The checks test algebraic identities, local derivative constraints or explicit witnesses. They do not purport to solve the global interacting spin-two equations. The numbering covers the equations used from Section 5. Unused weak-field potential and Weyl-current formulae are outside this derivation.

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
