# Three descriptions of one fermion pairing problem

PROJECT QuantumGravity

## Contents

- One pairing problem, three descriptions

## One pairing problem, three descriptions

Assumption. A solvable reduction isolates the lower dark component in a fixed orientation. Keep $N$ degenerate orbitals with two spin modes each, with a global particle-number symmetry and no spatial dynamics. Fix $G>0$ as the collective attraction and $\xi>0$ as the one-particle energy relative to the chemical potential. Neither parameter is derived from gravity. The grand Hamiltonian, meaning energy minus chemical potential times particle number, is

$$\begin{gathered}\mathcal K=\xi\widehat N_f-(G/N)\mathcal B^\dagger\mathcal B,\\ \mathcal B=\sum_{j=1}^N c_{j\downarrow}c_{j\uparrow},\quad\widehat N_f=\sum_{j,s}c^\dagger_{js}c_{js}.\end{gathered}$$

 Operators for different modes anticommute. A mode and its adjoint have anticommutator one. Retain the diagonal terms in the finite problem. This reduction is a benchmark for the local spin-zero channel. It omits gauge fluctuations, antiparticles, momentum dispersion and backreaction.

### When can a scalar produce this attraction?

Assumption. Retain the lower component of a symmetric pair field. Call the scalar component $d$, the lower fermion pair $P$ and the imposed alignment $c_0$. Let $M_D>0$ be heavy compared with external frequencies and momenta. Neglect its derivatives and fluctuations of all other scalar components. The determinant interaction is zero along this rank-one line. This is a tree-level projection. For the rest spinors below also require $m_{\rm ds}>0$ and $|\mathbf p|\ll m_{\rm ds}$, independently of the heavy scalar assumption. The massless case needs a different projection.

In the potential keep $M_D^2|d-c_0|^2+(y_{\rm d}d^*P+y_{\rm d}^*P^*d)/2$. Differentiating in $d^*$ gives $d=c_0-y_{\rm d}P/(2M_D^2)$. Substitution gives the source $(y_{\rm d}c_0^*P+\mathrm{h.c.})/2$ and $-G_{\rm c}|P|^2$ with $G_{\rm c}=|y_{\rm d}|^2/(4M_D^2)$. The pure number-conserving benchmark requires the source to be switched off. In the aligned model freezing the doublet at its selected value sets $c_0=w/\sqrt2$. For $w>0$ and $y_{\rm d}\ne0$ the pair source persists. We separately assume $c_0=0$ for the benchmark, changing the background. **[D1, P5]**

To normalize this projection use the rest columns $R_{\rm s}=(1_2,1_2)^T/\sqrt2$ in block notation. Then $R_{\rm s}^T\mathsf{Sing}R_{\rm s}=-E$ with $E_{12}=1=-E_{21}$ and diagonal entries zero, since $\mathsf{Sing}=-\mathrm{diag}(E,E)$. Thus the two orders of the fields add to $2c_\downarrow c_\uparrow$. Keep only the spatially uniform part, using mutually conjugate, orthonormal spin orbitals of volume $\mathcal V$. The average of their product is $\delta_{jk}/\mathcal V$. This gives $P_{\rm uniform}=2\mathcal B/\mathcal V$. Volume integration of the normal-ordered interaction gives $G=4NG_{\rm c}/\mathcal V$. This conditional matching neglects finite momentum spin corrections and nonuniform pair channels. **[D1, P5, M2]**

### Finite spectrum before any mean field

A singly occupied orbital is blocked because neither creation nor removal of a pair is possible. Fix the identity and spin of every blocked orbital. For $b$ blocked orbitals and $k$ pairs each configuration has $k$ diagonal and $k(N-b-k)$ off-diagonal pair transfers. Two fermions crossing a spectator produce an even number of exchanges. Thus the equal-weight sum of configurations is an eigenstate with

$$\mathcal E_{b,k}=\xi(2k+b)-(G/N)k(N-b-k+1).$$

 It is lowest in this block. Subtract its energy and the remaining quadratic form is $G/N$ times the sum of squared differences of amplitudes over unordered hopping edges. Equality forces equal amplitudes on the connected block. **[M5, R5, C5, X3, Y3]**

Take $N=4$, $\xi=E_0/2$, $G=4E_0$, with arbitrary energy unit $E_0$. Building the $2^8$ occupation matrix gives a unique ground state $(\mathcal B^\dagger)^2|0\rangle/\sqrt{24}$ with energy $-4E_0$. There are six choices of two pairs, each counted twice. The two first excited states are normalized one- and three-pair sums with energy $-3E_0$. The unrestricted gap is $E_0$. The lowest odd state costs $5E_0/2$ above the ground state. At fixed particle count four the distinct energies are $(-4,0,2)E_0$, giving gap $4E_0$. **[M5, C5, R5, X3]**

For a direct verification, number the occupation bits from zero. If bit $j$ of integer $a$ is occupied, $c_j$ clears it with sign $(-1)^{\mathrm{popcount}(a\bmod 2^j)}$, counting occupied lower bits. Otherwise it gives zero. Multiply the two matrices per orbital, sum them and form $\mathcal K$. Exact characteristic roots by connected block give the following energies and multiplicities in increasing order

$$\begin{gathered}\mathcal E/E_0=(-4,-3,-3/2,0,1/2,1,3/2,2),\\ d=(1,2,16,29,16,54,96,42).\end{gathered}$$

 This also checks for nonsymmetric states between the displayed levels. **[M5, C5]**

![levels](../figures/levels.png)

Lowest energies by particle number. Lines connect separate sectors to guide the eye. The even minimum occurs at four particles. **[M5, R5, F]**

### An exact density functional in the finite example

Allow a statistical mixture with mean total count $\nu$. Minimizing its energy is a convex-envelope problem. Indeed the mean count and energy are weighted averages of simultaneous eigenvalues of $\widehat N_f$ and $\mathcal K$. The lower boundary of their convex hull consists of the straight segments between $(0,0),(2,-3),(4,-4),(6,-3),(8,0)$ in units of $E_0$. For $2j\leq\nu\leq2j+2$ the minimum divided by $E_0$ is

$$j(j-4)+(j-3/2)(\nu-2j).$$

 Each line lies below every sector energy, as direct enumeration verifies. A mixture of its two endpoints attains it. **[D2, P5, M5]**

At count four the slopes change from $-1/2$ to $+1/2$. At count three an equal mixture of the two- and four-particle minima has energy $-7E_0/2$, whereas a pure three-particle sector reaches only $-3E_0/2$. Thus specifying a mean count alone loses the odd-sector constraint. A density functional for a parity gap needs an additional restriction. This exact ensemble calculation is independent of the following stationary approximation. **[D2, P5, X3]**

### Hubbard--Stratonovich auxiliary field

Definition. A Hubbard--Stratonovich transformation [4,5] rewrites a quadratic form in a composite operator as a Gaussian integral over an auxiliary field. It is an algebraic identity before one fixes that field at a stationary value. Here $\Delta$ is complex, $x=|\Delta|$ and $\kappa=\langle\mathcal B\rangle/N$ is the pair expectation per orbital in a phase-selected trial state.

Use coherent-state variables on an imaginary-time slice of width $\epsilon>0$. Writing $\mathcal B^*$ for the independent conjugate symbol, complete the square

$$\begin{aligned} &N|\Delta|^2/G-\Delta^*\mathcal B-\Delta\mathcal B^*\\ &=N|\Delta-G\mathcal B/N|^2/G-G\mathcal B^*\mathcal B/N.\end{aligned}$$

 Multiplication by $-\epsilon$ and integration over both real components with measure $\epsilon N\,d^2\Delta/(\pi G)$ removes the displaced Gaussian. This recovers the attractive term. Use normal ordering and take the time-slice limit before making the static approximation. **[M4, P4]**

Assumption. For the shared approximation retain only a uniform pair mean field, replacing the collective pair by its expectation in one factor at a time. A mean field is this state-dependent average acting on one orbital. Discard fluctuations and the finite-size normal self-energy. Choose a real positive phase. Use the independent particle and hole column $(c_\uparrow,c_\downarrow^\dagger)^T$ once per orbital. Imaginary time is $\tau$ and $\omega$ is its Fourier frequency.

The kinetic term is inherited from $\sum_s c_s^*\partial_\tau c_s$. The single block has Hamiltonian $h=\xi\sigma_3-x\sigma_1$, inverse propagator $i\omega-h$ and $h^2=(\xi^2+x^2)1_2$. Its eigenvalues are $\pm E_x$, $E_x=\sqrt{\xi^2+x^2}$. The fermionic Gaussian gives minus the logarithm of the determinant. Relative to $x=0$, the logarithm has argument $(\omega^2+E_x^2)/(\omega^2+\xi^2)$. Differentiate its integral with respect to $E_x$. Integration of $2E_x/(\omega^2+E_x^2)$ with measure $d\omega/(2\pi)$ gives one, so the integral is $E_x-\xi$. **[M4, P4]**

The zero-temperature effective potential, energy per orbital of the constant trial field, is

$$V_{\rm HS}=x^2/G+\xi-E_x,\quad V'_{\rm HS}=x(2/G-1/E_x).$$

 At $G\le2\xi$ it is minimized at zero. Above that value the derivative changes from negative to positive at $x_*=\sqrt{G^2/4-\xi^2}$, where $V''_{\rm HS}=8x_*^2/G^3$. The minimum is $-(G-2\xi)^2/(4G)$. The excitation energy of the quadratic quasiparticle, a mixture of particle and hole, is $E_* = G/2$ in this branch. **[M4, P4, Y3]**

![saddle](../figures/saddle.png)

Stationary potential in the selected channel at $G=4E_0$ and $\xi=E_0/2$. The horizontal coordinate is a pair amplitude. **[M4, P4, F]**

### Cornwall--Jackiw--Tomboulis variation

Assumption. Use the Cornwall--Jackiw--Tomboulis (CJT) method [3], a Legendre transform with a source coupling two field points, so that a two-point Green function $\mathcal S$ is varied. A two-particle-irreducible diagram stays connected after cutting two internal lines. In this truncation keep the leading anomalous contraction of the separable attraction. Use a stationary imaginary-time state and one independent particle-hole block. The functional below has the sign of minus the thermodynamic potential. Drop field-independent constants by subtracting the normal state.

For a free Grassmann Gaussian with inverse kernel $K_0=i\omega-\xi\sigma_3$ and bilocal source $J$, the logarithm is $\mathrm{Tr}\log(K_0+J)$. Its derivative is $(K_0+J)^{-1}=\mathcal S$ with reversed indices. Subtract $\mathrm{Tr}(J\mathcal S)$ and substitute $J=\mathcal S^{-1}-K_0$. The result is $-\mathrm{Tr}\log\mathcal S+\mathrm{Tr}(K_0\mathcal S-1)$. Here $\mathrm{Tr}$ includes $d\omega/(2\pi)$ and the matrix trace, with matching frequency cutoffs in differences. **[M4, X3]**

Define $k_{ij}=\int\mathcal S_{ij}(\omega)\,d\omega/(2\pi)$ for the off-diagonal entries. The attraction contributes $+G k_{12}k_{21}$ in this sign convention. Indeed the independent pair sums give $N^2$ equal disconnected contractions, multiplied by $G/N$ and divided by $N$. Terms restricted to the same orbital have only $N$ choices. Varying $\mathcal S_{ji}$ gives

$$\mathcal S^{-1}=K_0+G\begin{pmatrix}0&k_{12}\\k_{21}&0\end{pmatrix}.$$

 With real $x=G k_{12}=G k_{21}$, inversion gives $\mathcal S_{12}=x/(\omega^2+E_x^2)$. Integration yields $x=Gx/(2E_x)$. **[M4, X3]**

The trace term at this stationary propagator supplies $-2x\kappa$ and the interaction restores $G\kappa^2$, with $\kappa=x/G$. Their sum is $-x^2/G$. After reversing the functional sign the logarithm and this term reproduce the stationary HS energy. This reasoning equates stationary values. The functionals have different arguments away from their stationary points. **[M4, X3, W18]**

### Kohn--Sham construction and the kinetic term

Assumption. A Kohn--Sham (KS) construction [6,7] chooses a solvable auxiliary system to reproduce specified densities. Here use the occupation $n$ and the anomalous density $\kappa$, the expectation of removing a pair. Approximate the interaction energy per orbital by $-G|\kappa|^2$. This is a chosen density functional, without an exact exchange-correlation functional for the curved gauge theory.

Use $|\Phi\rangle=\cos u|0\rangle+e^{i\phi}\sin u|\uparrow\downarrow\rangle$ on each orbital. Direct expectation gives $n=2\sin^2 u$, $\kappa=e^{i\phi}\sin u\cos u$. Thus $|\kappa|^2=n(2-n)/4$ in this pure state. The energy is $\xi n-Gn(2-n)/4$. Minimizing on $[0,2]$ gives $n_*=\max(0,1-2\xi/G)$. Before imposing the pure-state constraint, varying at fixed $n$ with respect to $\kappa^*$ gives the auxiliary off-diagonal potential $-G\kappa$. The real auxiliary matrix is the same $h$ as above. The stationary state is the product of these orbital states with a common phase. **[M4, X3, W18]**

One can check the time derivative without guessing a scalar kinetic coefficient. For the above column, $i\langle\Phi|\dot\Phi\rangle=-n\dot\phi/2$ since the two terms proportional to $\dot u$ cancel. In the real-time variational action the Lagrangian per orbital is

$$\mathcal L_{\rm red}=-n\dot\phi/2-\xi n+Gn(2-n)/4.$$

 In HS variables, replace the last term by $2x|\kappa|-x^2/G$ and eliminate the aligned $x$ by stationarity. In CJT the frequency term is $i\omega\mathcal S$ in the trace. The same real-time product state is an additional ansatz for dynamics in the CJT treatment. Its Berry term, the phase contribution to the time derivative of the state, comes from this ansatz. **[M4, X3]**

Take $G>2\xi$ and $0<1-(2\xi+\dot\phi)/G<2$. In the interior, varying $n$ gives $n=1-(2\xi+\dot\phi)/G$. Substitute it back to get $-V_{\min}-n_*\dot\phi/2+\dot\phi^2/(4G)$. The phase has no static restoring potential in this ansatz. There is no position coordinate in the reduced model. A spatial stiffness, propagating Goldstone wave or amplitude mass cannot be inferred from this coefficient. **[X3, M4]**

At the test point the stationary energy per orbital is $-9E_0/16$, $n_*=3/4$, $x_*=\sqrt{15}E_0/2$ and the positive quasiparticle energy is $2E_0$. The auxiliary particle-hole eigenvalues follow directly from the specified quadratic Hamiltonian. They do not give the exact finite-system excitation gap. The Gaussian identity, the free Legendre transform and the pure-state density relation are independent steps. The common pair energy approximation accounts for agreement of the three stationarity equations. **[M4, P4, R5, M5, X3]**

NOT COMPUTED. The exact ground state of interacting quantum gravity, a continuum dark-sector gap, finite-density charge neutrality, the full frequency-dependent two-particle kernel and the spatial phase stiffness. A nonzero gauge-fixed pair expectation does not by itself establish a physical superfluid.

## References

1. E. A. Lord, General relativity from gauge invariance, Proc. Cambridge Philos. Soc. 69, 423--442 (1971).

2. P. L. Nash, Identities satisfied by the generators of the Dirac algebra, J. Math. Phys. 25, 204--209 (1984).

3. J. M. Cornwall, R. Jackiw and E. Tomboulis, Effective action for composite operators, Phys. Rev. D 10, 2428 (1974).

4. R. L. Stratonovich, Dokl. Akad. Nauk SSSR 115, 1097--1100 (1957).

5. J. Hubbard, Calculation of partition functions, Phys. Rev. Lett. 3, 77 (1959).

6. W. Kohn and L. J. Sham, Self-consistent equations including exchange and correlation effects, Phys. Rev. 140, A1133 (1965).

7. L. N. Oliveira, E. K. U. Gross and W. Kohn, Density-functional theory for superconductors, Phys. Rev. Lett. 60, 2430 (1988).

8. I. L. Shapiro, Covariant derivative of fermions and all that, Universe 8, 586 (2022).
