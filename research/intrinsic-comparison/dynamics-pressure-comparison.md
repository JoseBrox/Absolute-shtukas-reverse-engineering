# CP-S-Dyn — Dynamics, derived arithmetic and a local pressure comparison

**Bounded Support research, direct maintainer request (Strogatz's remarks).** Main pin 46e96f931974e0c58b866f562da6e9ad4ae8eefe, CP087 and F0.7b/BN-10. Issue #35. S-009 remains active; this separate note does not complete the outstanding CP-S12 checkpoint or change operative priorities. We extract two proved elementary project interfaces and an analytic trace test. We do not assume any announced Diophantine inequality, general arithmetic tensor theorem, or the existence of a global arithmetic flow. No priority claim for the classical methods.

Sources examined:
- C. Deninger, [Primes, knots and periodic orbits, arXiv:2301.11643v1](https://arxiv.org/abs/2301.11643), especially §§3–4, equations (7)–(12), Theorems 4.1–4.4. Also [Dynamical systems for arithmetic schemes, arXiv:1807.06400](https://arxiv.org/abs/1807.06400), and [The Hilbert–Polya strategy and height pairings, arXiv:1001.1621](https://arxiv.org/abs/1001.1621) (conjectural common cohomological mechanism). The project already attributes this programme and uses the latter paper in the RAG handoff; do not present it as a new discovery.
- T. Eto, [Reading OpenAI's Proof of the Extended Riemann Hypothesis: An Introduction to Arithmetic Tensor Geometry, v1](https://hexagonmath.org/pdf/2612.01637v1), especially §§4–6 and §§8–10 (actual PDF text and page images inspected). Distinguish the paper's explanatory decomposition, its reported independent Lean checks, and its own explicit limits. We have not performed that kernel replay. Its pressure/tag method is not the local moment construction below.
- T. Fritz, [A generalization of Strassen's Positivstellensatz, arXiv:1810.08667v6](https://arxiv.org/abs/1810.08667), Comm. Algebra 49 (2021), 482–499. The connection of asymptotic semiring comparisons to large deviations is a known mathematical direction. The finite-alphabet entropy argument below is a direct proof on our actual comparison category, not an attribution of a new general asymptotic-spectrum theorem.

## 1. What Deninger's construction really offers

The rational Witt ring packages characteristic polynomials of finite projective modules with endomorphisms; direct sum and tensor product have precisely the expected addition and multiplication. Its sheafification defines a ringed space with multiplicative Frobenius operations. Deninger takes multiplicative complex-valued character points, inverts the positive-integer action and suspends the resulting action by positive real scaling. Under his admissibility conditions, closed points give compact **packets** of periodic orbits with periods log of the residue-field cardinality, not necessarily one orbit per prime. This is not a trace formula on the required global cohomology. In §4 he explicitly identifies missing additive/Steinberg data in the rational cohomology of these spaces. The local p-adic modification requires additivity after reduction modulo p of a multiplicative map, and has a relationship with the Fargues–Fontaine curve. This is a concrete reason to examine the relation with our genuine pre-dlog root and q-Witt coefficients; it does not identify their categories.

Two precise warnings for F0.7a/F0.8:

1. Finite point values and characteristic polynomials cannot capture the original wild phases and higher Ext data. For example, on a root DVR with uniformizer r, the matrix [[1,r^(-a)],[0,1]] has characteristic polynomial (1-X)^2 in the determinant convention det(1-XF), just like the identity. Its Smith exponents are (-a,a) for a>0 (the minimum entry valuation is -a and the determinant is 1). The two unsigned comparison charges grow with a. The corresponding unipotent shear can also encode actual extensions invisible to eigenvalues. On a perfect two-term torsion complex [A --p^a--> A], identity acts with alternating determinant 1, while the integral homology length is a. Thus rational Witt data, a determinant of an Euler characteristic, or a complex spectral measure alone cannot replace CP087-P/O's phases and integral derived maps.
2. The smooth compact everywhere-transverse foliated model in Deninger §3 has conformal factor exp(alpha t); the stated index formula puts degree-one exponents on Re rho=alpha/2, but the smooth compact hypotheses force alpha=0, whereas the arithmetic analogue needs alpha=1. The source also notes the missing archimedean fixed-point contribution and the obstacle of a functorial real structure. Singular/laminated geometry, boundary data and an actual metric are indispensable. Merely putting a circle of length log p at every prime cannot prove global positivity.

### Dyn-P. Derived root refinement versus inversion at a fixed level

This is an exact test on the existing CP087-P identity cotangent, extending its finite-level calculation. Let A be a p-flat coefficient ring, and let C_a=[A --p^a--> A] in cohomological degrees -1,0 be the identity cotangent of mu_(p^a) relative to A, with the specified conormal and logarithmic differential basis. For a root-level refinement mu_(p^(a+1))->mu_(p^a) the contravariant map C_a->C_(a+1) is (1,p). Therefore the filtered colimit of the actual free complexes is

$$
 C_\infty=[A\longrightarrow A[1/p]].
 \tag{D1}
$$

Indeed embed the degree-zero copy at level a by multiplication by p^(-a); the degree-minus-one copies are all identified by the identity. The differentials become the inclusion. Since A is p-flat, its degree-zero homology is A[1/p]/A. Both terms are flat, so derived reduction gives, functorially,

$$
 C_\infty\otimes_A^{\mathbf L} A/p^N
 \simeq (A/p^N)[1],\qquad
 R\!\varprojlim_N(C_\infty\otimes_A^{\mathbf L}A/p^N)
 \simeq \widehat A_p[1].
 \tag{D2}
$$

The latter equality uses surjective quotient transitions, not an illicit exchange of inverse and direct limits. At fixed output l=p^N a character from a source root of order p^a, a>=N, into mu_l given by exponent p^(a-N)b has cotangent map (b,p^(a-N)b). Its conormal coefficient b survives every source refinement and maps to b mod p^N in the shifted term of D2. Thus the actual root and deck phase vectors of CP087-P admit this coherent derived refinement test. It retains the wild phase even when the degree-zero differential goes to zero at fixed output. It does NOT assert the corresponding realization of the original syntomic cup or divided Frobenius.

In contrast, the **power-p endomorphism at a fixed root level** induces (p,p) on C_a. Localizing this map by its direct iteration makes both terms A[1/p] and the differential invertible. Equivalently fixed-level p-primary homology is killed after a finite number of iterations. Even the refined complex D1 vanishes upon inverting p. If A=Z_p, completing D1 in the derived sense first and then inverting p gives Q_p[1], whereas inverting p first and then completing gives zero. This demonstrates the noncommutativity of the two operations on the actual phase detector. It also complements Chapter 54's separate warning that the ordinary q-Witt Frobenius limit loses ramification. It is not a claim that Deninger's rational Witt-space Frobenius is this fixed-level root endomorphism.

There is an all-level analogue over Z: use C_n=[Z --n--> Z] with divisibility refinements (1,m/n). The direct limit is [Z -> Q], with H^0=Q/Z, and its derived completion at each rational p is Z_p[1]. The product of these completed pieces is the shifted profinite integer module. This is a concrete local-to-all-prime detector on the root group scheme, not a global cohomology theory realizing arithmetic zeta functions.

**Actionable base test.** Any proposed Frobenius suspension of our intrinsic base must specify whether it changes root level or iterates an endomorphism, and must preserve D2 or account for its loss. Test both independent deck changes and the actual CP087-O residual Ext class. Deninger's missing addition suggests retaining the actual relation a+b=c and Steinberg/cup data as part of the arithmetic diagram; it is not repaired by simply requiring a multiplicative character over a finite-characteristic residue field to be a ring map into C, which is impossible. No new identification of a Deninger space with an absolute shtuka is asserted.

## 2. A rigorous pressure theorem for the native comparison category

Eto's exposition separates the arithmetic upper bound from an independent nondegeneracy construction on the same tensor functional. The use of pressure is a useful exact mathematical idea, not evidence that the tensors already carry a chaotic Hamiltonian. This suggests asking whether CP086-B's own local comparison moments actually characterize an asymptotic **order** beyond split summands. On a restricted native comparison category they do.

### Dyn-T1. Exact local order

Let B be a DVR with uniformizer z, fraction field K. A comparison f is an isomorphism between generic fibers of two finite free B-lattices P,Q of the same rank, with signed Smith exponents a_1<=...<=a_r in z-valuation. Define f preceq g when f=b g a with actual B-linear maps a:P_f->P_g and b:Q_g->Q_f (after generic extension for the possibly fractional comparison). Maps a,b need not themselves be isomorphisms. Their finite-place operator norms in the respective lattice metrics are <=1. Direct sum and tensor are the usual operations on the comparison pairs and are compatible with this preorder.

If g has rank s and exponents b_1<=...<=b_s, then

$$
 f\preceq g \quad\Longleftrightarrow\quad
 r\le s,\quad a_i\ge b_i\ (1\le i\le r).
 \tag{D3}
$$

Equivalently each cumulative count # {a_i<=x} is <= # {b_i<=x}. Sufficiency: diagonalize and match the ith basis entries, using the scalar z^(a_i-b_i) on the target, then undo the unimodular bases. Necessity follows from the rank-(i-1) approximation numbers: in a lattice max norm the optimal operator norm distance from f to a map of rank at most i-1 is |z|^(a_i). Dropping all but the first i-1 Smith entries gives the upper bound. Any lower-rank competitor has a nonzero kernel vector in the first i source coordinates; normalize that vector to max norm one, and its f-image has norm at least |z|^(a_i). Integral pre- and post-composition are contractions, so the approximation number of f is at most that of g. This proves the claimed inequalities. The same matching statement for real/complex Hilbert norm uses singular value decomposition and the same min-max argument, with real costs -log singular values.

### Dyn-T2. Completeness of pressure on this order, with polynomial overhead

Write

$$
 \Phi_t(f)=\sum_{i=1}^{r}e^{-t a_i},\quad t\ge0.
$$

These are the CP086-B moments with the sign chosen so that smaller Smith exponents are the stronger comparisons. They are additive on direct sum, multiplicative on tensor product, and monotone for D3.

**Theorem.** For any fixed nonzero comparisons f,g the following are equivalent:

1. Phi_t(f)<=Phi_t(g) for every t>=0.
2. There are positive integers c_n with log c_n=o(n) and actual integral factorizations f^tensor n preceq (g^tensor n)^direct sum c_n for every n>=1.

In fact c_n=(n+1)^(5s) always suffices, where s is the rank of g. No uniformizer clearing factor is needed. This is not the general Strassen theorem or the planar ATG comparison; the proof is elementary and restricted to the indicated same-map lattice objects. The usual Archimedean assumption of Strassen's theorem is not available here (no number of copies of the scalar z can integrally simulate the unit). The direct proof avoids it.

Proof. Necessity follows by applying each Phi_t and taking nth roots.

For a finite list d=(d_1,...,d_m) of costs, let N_{d,n}(x) count words of length n whose total cost is <=x. Let H(q)=-sum q_i log q_i on the probability simplex, 0 log 0=0. Define

$$
 S_d(y)=\max_{\sum q_i d_i\le y} H(q)
       =\inf_{t\ge0}\left(\log\sum_i e^{-t d_i}+ty\right).
 \tag{D4}
$$

Use -infinity for an empty feasible set. The equality is the elementary finite Gibbs variational principle: relative entropy against q_i(t) proportional to exp(-t d_i) gives the upper bound for every t; the mean cost of q(t) decreases continuously from the uniform mean to the minimum as t increases, with derivative minus its variance. Choose the indicated t for intermediate means, t=0 above the uniform mean, and t->infinity at the minimum (uniform on minimizing letters). This proves the endpoints too. The exponential Markov bound, or summing exp(-t total cost) over words, gives N_{d,n}(x)<=exp(n S_d(x/n)).

For the converse finite bound for the s-letter list b of g, choose a maximizing probability vector q. Fix one index i0 with minimum cost. Round every n q_i down for i≠i0 and give all remaining counts to i0. This preserves the total mean inequality exactly, even for signed or real costs. Let q' be the resulting type. Each other coordinate changes by at most 1/n, and the distinguished coordinate changes by at most (s-1)/n (or 1). The scalar inequality |(-u log u)-(-v log v)|<=delta(1+log(1/delta)), delta=|u-v| in [0,1], follows from subadditivity of -x log x on sums <=1 and its derivative lower bound -1. It implies n(H(q)-H(q'))<=2(s-1)(1+log n) for s>=2; if s=1 there is no loss. The multinomial count of this type is at least exp(n H(q'))/(n+1)^s: under the multinomial law of q'=k/n the type k is a mode, as is verified by comparing factorial factors coordinatewise with any other type, and there are at most (n+1)^s types. Since 1+log n<=2 log(n+1),

$$
 (n+1)^{-5s}\exp(n S_b(x/n))
 \le N_{b,n}(x).
$$

For infeasible x this inequality is read with both lower quantities zero. Moment domination in the hypothesis gives S_a<=S_b by D4. Thus N_{a,n}(x)<= (n+1)^(5s) N_{b,n}(x) for every threshold x, including boundary values. The tensor exponent lists are exactly the cost sums counted by these words. D3 now constructs the integral factorization. QED.

The real comparison functions here have their ordinary finite-dimensional statistical interpretation: log Phi is a pressure, its derivative is minus the weighted mean cost, and its second derivative is variance. D4 is a genuine entropy maximization on **one** coefficient profile, rather than a probabilistic assertion about primes. For a fixed local signed integral profile the condition in part 1 is even decidable by rational polynomial sign testing on 0<q<=1 after setting q=e^(-t) and clearing a common Laurent power. Do not infer this from finite sampling of t. The polynomial multiplicity estimate is subexponential for fixed s (or sufficiently slow growing s); it is not uniform in arbitrary growing coefficient ranks.

### Dyn-T3. Genuine graded lift on CP086-G

Take the actual root chart B=A[z]/(z^N-pi), A a DVR, deg z=1 mod N, with the finite free graded B-coefficients and homogeneous comparison arrows of CP086-G. The maps of C41's ordinary monic orders before specializing split points, and their native tensor/exterior comparisons, give examples. Let f,g be generic isomorphisms of such graded lattices, of degree zero. They admit homogeneous Smith diagonalization: choose an entry of least valuation, clear its row/column by the indicated homogeneous quotient operations, and induct. Each nonzero homogeneous entry is a power of z times a unit of degree zero, and signed exponents can first be cleared by powers of pi. In the resulting bases each source grade equals the target grade plus the entry exponent modulo N.

For any actual degree-zero graded comparison f=bga the same inequalities as D3 are necessary. Conversely an ungraded exponent matching can be made genuinely graded by tensoring **both comparison pairs** with the fixed regular-character module R_N, the direct sum of all N homogeneous grade lines, carrying the identity comparison. For each old diagonal position this gives every source grade exactly once with the same exponent. In the matching of D3 choose the corresponding source grade on the g-side and multiply the target by z^(a_i-b_i), which is precisely homogeneous by the relation between the two grades. The comparison remains integral and respects the actual root action, not split geometric point characters. Equivalently R_N is the genuine regular-character module of the root group, in its Hopf-monomial basis; no Fourier evaluation occurs.

Consequently the theorem of Dyn-T2 supplies the genuine local graded comparison

$$
 f^{\otimes n}\otimes\operatorname{id}_{R_N}
 \preceq
 \left(g^{\otimes n}\otimes\operatorname{id}_{R_N}\right)^{\oplus (n+1)^{5s}} .
 \tag{D5}
$$

This is a fixed-rank auxiliary tensor factor at each fixed N, with its precise rank N. Normalizing exponents by N gives the same moments under the actual root-level refinements of CP086-G, since the elementary exponents and the root order scale together. The theorem is an explicit asymptotic order on actual graded comparison pairs, **not** a proof of the Strassen axioms for the whole root category or a common subtheory of the general placed-tensor plane. The tensor factor must actually be allowed by the category under study; its rank, integral descent and metric must be retained if N varies or if it is inserted into a supported arithmetic coefficient.

Example of a strict improvement over the single-step order: f with exponents (1,1) and g with exponents (0,2). For q in (0,1], 2q<=1+q^2. The ordinary comparison f preceq g is false, but f^tensor n preceq two copies of g^tensor n for all n: the binomial count of words with total exponent <=n is at least half the total 2^n. This is exact compression by tensor powers. The theorem also explains why a signed determinant cancellation does not make an inverse cheap: if a comparison has a negative exponent, for sufficiently large t its pressure exceeds the pressure of any fixed number of integral unit comparisons with no negative exponent, on the exponential scale of tensor powers.

**Critical limitation (actual markings).** If one requires pre- and post-maps to preserve the distinguished coordinate lines, equal scalar profiles need not suffice. For f=diag(1,z), g=diag(z,1) with first source and target lines marked, an integral line-preserving factorization would need 1 divisible by z on the first marked line. Even tensor powers and arbitrarily many copies do not fix that requirement if maps must preserve the corresponding pure marked lines: the g-images on their direct sum are contained in z^n times the target marked lattice. Similarly separate placewise matches cannot be used as if one global rational factorization simultaneously satisfied the given finite and real bounds. CP087-P/O's derived phases and Ext are not part of the unmarked exponent multiset. The proof does not give a new original two-mark map, independent degree inequality, or arbitrary-field transport. The next actual test is to construct a common allowable comparison order for those diagrams or identify an invariant forced by their marks; do not replace them with a numerical profile.

## 3. A precise local dynamical trace and a reason random phases alone cannot work

This complements, rather than replaces, [IR74's oriented q-Witt graph ideals](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/76-oriented-degrees.md) and [RS3–4](../../manuscript/17-ramified-spectral.md). IR74 constructs the actual arithmetic local return matrices P_I L_gamma^k from graph lengths, including inertia and wild primes, whose traces after applying rho give the Artin coefficients c(p^k). Deninger's periodic-orbit interpretation suggests the following exact operator calibration.

Fix a finite-image representation rho, unitary after finite-group averaging over C. For each rational prime p set W_p=V_rho^(I_p), d_p=dim W_p, U_p=Frob_p on W_p (arithmetic Frobenius), ell_p=log p, a_p=p^(-1/2). On L^2(R) let tau_t f(x)=f(x+t). Then S_p=U_p tensor tau_(ell_p) is unitary on W_p tensor L^2(R). The genuine holonomy along a suspension circle of length ell_p is U_p; its nth return gives the actual c(p^n). Define the bounded positive operator

$$
 P_p=(1-a_p^2)(1-a_p S_p)^{-1}(1-a_p S_p^*)^{-1}
     =\sum_{k\in\mathbb Z}a_p^{|k|} S_p^k .
$$

The equality is the norm-convergent geometric series. Take the unnormalized partial trace over the finite-dimensional W_p, obtaining B_p on L^2(R). Its centered part is

$$
 B_p-d_p I=\sum_{k\ne0}p^{-|k|/2}
           \operatorname{tr}(U_p^k)\tau_{k\ell_p}.
 \tag{D6}
$$

By spectral calculus on the unit circle, d_p(1-a_p)/(1+a_p) I <= B_p <= d_p(1+a_p)/(1-a_p) I. With the convention g=f*tilde f, <tau_t f,f>=g(t), linear in the first slot, the prime term of RS3 is exactly

$$
 -\sum_p\log p\,\langle(B_p-d_p I)f,f\rangle .
$$

For a compactly supported test only finitely many prime return shifts contribute. This gives a precise local positive-kernel/renormalized-prime realization with the actual coefficients, no invented random spectrum or zero-side measure. The subtraction and the minus sign are essential; the archimedean gamma, conductor and expected-pole terms remain those in RS3/RS4. The resulting operator expression is not a global positive pairing, nor a trace of a constructed arithmetic flow. For instance the completion's signed divisor can still have critical-line poles.

There is a useful exact negative control to any attempt to infer uniform cancellation by treating these rotations as random phases. For a finite set S of primes let B_S=sum_{p in S} log p (B_p-d_p I). Its Fourier multiplier is

$$
 \sum_{p\in S}\log p\,b_p(y\ell_p),\qquad
 b_p(\theta)=\sum_{j=1}^{d_p}
   \left(\frac{1-a_p^2}{1-2a_p\cos(\theta+\alpha_{p,j})+a_p^2}-1\right)
$$

up to the harmless common Fourier sign, where exp(i alpha_{p,j}) are the eigenvalues of U_p. The functions are continuous and periodic. The real flow y -> (y log p mod 2pi)_{p in S} is dense in the full torus by Kronecker's theorem: no nonzero integer combination of log p vanishes, by unique factorization. Hence the supremum of this multiplier over y is *exactly* the sum of the separate maxima (including the log p weights), and likewise for the infimum. The essential supremum agrees with the supremum by continuity, so this is also the exact upper spectral bound of the finite translation operator on L^2(R). Uniform operator-norm cancellation of these finite prime contributions cannot follow from averaging the phases. The actual compact-support compression and the archimedean multiplier change this problem: quantitative control of simultaneous phase alignment at the frequencies permitted by the gamma/conductor cost could be useful. No such bound is proved here. This test explains why random-matrix statistics, frequency averaging or independent local positivity do not settle the fixed-representation sign criterion AS1.

## 4. Research decision

Highest technical value: incorporate Dyn-T as a *restricted native local comparison theorem* in F0.7b. Use exact pressure/entropy and the true grading, not unproved global ATG axioms; retain the phase, marked maps and real norm as independent constraints. Dyn-P is a useful mandatory test of any proposed dynamical/Frobenius absolute base, directly complementary to CP087-P/O and the q-Witt Frobenius-limit losses. For BN-10 retain D6 as a local trace/positivity calibration and the Kronecker obstruction; a successful Deninger-style global construction would need a single intrinsic cohomology, boundary terms and a positive pairing making the centered generator skew-adjoint, and correct trace with the signed divisor. Producing a self-adjoint operator by declaring its eigenvalues to be zero ordinates is not such a construction.

Eto's independent lower-bound design suggests further bounded work on our actual marked determinant: first construct the *same* intrinsic observable for both finite arithmetic costs and real/geometric nondegeneracy, then seek a lower bound independent of the counted primes/deficit. Its Dwork tag and sector mechanisms might replace some matching-prime amplification only after proving the actual filtered translation law and two-error bound on our coefficient; no Dwork tag for the original marked cup is currently constructed. Do not simply import the final ERH or Vojta result as the proof of that independent positivity. The cyclic-root phase, derived extension, same-array cost and nonzero geometric output are essential. RMT/quantum-chaos comparisons are useful for hypotheses and diagnostics, not a new primary track without such a map.

**Verification scope:** symbolic proofs above are elementary on stated domains. The exact [checker](../../computations/support/dynamics-pressure-check.js) and [actual output](../../computations/support/dynamics-pressure-output.json) were executed in ECMAScript with BigInt arithmetic. There are 16,160 exponent-list pairs certified by a sufficient exact polynomial sign criterion (nonnegative coefficients after the substitution q=x/(1+x) and denominator clearing); 2,510 of these do not satisfy the single-step order. For tensor powers n=1,...,6, check 1,443,522 cumulative-count inequalities and 96,960 exact minimum copy multiplicities, plus 138,130 signed-exponent homogeneous-factor matches, 4,410 exact rational entropy-loss/rounding checks, 5,490 multinomial-mode comparisons and 616 phase/refinement tests. The sign criterion is not exhaustive; counts include related and overlapping diagnostics. An initial run encountered a Number/BigInt type mismatch at the final refinement loop; the corrected full run passed. No numerical zero experiment, kernel replay of the December release, proof of global Frobenius dynamics, original marked comparison, or new unconditional Diophantine inequality. No central promotion.
