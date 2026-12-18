# 61 — A one-sided split-prime criterion for the nonabelian analytic target

**Status:** proved conditional reduction, using the classical Landau principle and Heilbronn character argument. Neither the needed prime-sum estimate nor Artin holomorphy is established here. Track F0.8 / GRH mechanism investigation. This is a fixed-field criterion, with no averaging over changing representations or frequencies.

The [GRH source audit](../research/grh-comparison/01-source-mechanism.md) explains the particular weighted nonsplit-prime sum and auxiliary quadratic twist in Sernau's rewrite of Alpöge's proof. The following reduction is separate: it uses the positive regular-representation coefficients of a specified Galois splitting field. We do not infer its one-sided bound from the source's Dirichlet theorem.

## PL1. The Dedekind zeta remainder

Let L be a number field and let
$$
A_L(s)=-\frac{\zeta'_L(s)}{\zeta_L(s)}
=\sum_{n\ge1}\Lambda_L(n)n^{-s}\quad(\Re s>1),
\qquad \Lambda_L(n)=\sum_{(N\mathfrak p)^j=n}\log N\mathfrak p .
$$
Define the real constants a_L=lim_(s->1)(A_L(s)-1/(s-1)) and c_L=a_L-1. Thus a_L is the negative Euler–Kronecker constant, not the Euler–Kronecker constant. Set
$$
R_L(x)=\sum_{n\le x}\Lambda_L(n)(n^{-1}-x^{-1})-\log x-c_L .
$$
For real u>=0 this is of at most polynomial growth in u: the coefficients satisfy 0<=Lambda_L(n)<=[L:Q] Lambda(n), by the factorization of rational primes. A crude sum of log(n)/n suffices. For Re s>1, integrating the individual weights against exp((1-s)u) and using absolute convergence gives
$$
\int_0^\infty R_L(e^u)e^{(1-s)u}\,du
=\frac{A_L(s)}{s(s-1)}-\frac1{(s-1)^2}-\frac{c_L}{s-1}.
$$
Indeed the integral of the nth weight starts at u=log n and is n^(-s)/(s(s-1)). The choice of c_L removes the singularity at s=1. The expression extends meromorphically to Re s>0. At a zero rho of multiplicity m in 0<Re rho<1 its residue is m/(rho(1-rho)). In particular at every real zero in that interval the residue is strictly positive. Dedekind zeta has no pole other than s=1 and is zero-free in Re s>1.

**Theorem PL1.** If for some beta in (0,1) and C>=0,
$$R_L(x)\le Cx^{\beta-1}\qquad(x\ge x_0),$$
then zeta_L has no zero in Re s>beta.

**Proof.** After a finite cutoff in u the difference C exp((beta-1)u)-R_L(e^u) is nonnegative. Its Laplace transform with the above weight is initially analytic in Re s>1 and meromorphic in Re s>beta, with the opposite residue to that of R_L at every zero there. Changing the function on the finite initial interval changes the transform by an entire function. If its abscissa of convergence were a real sigma>beta, Landau's lemma for nonnegative measures would force a singularity at sigma. A meromorphic singularity here can only be a real pole from a zero of zeta_L, with strictly negative residue. This contradicts nonnegativity of the transform as real s decreases to sigma from above. Hence the abscissa is at most beta, and the transform is analytic for Re s>beta. No zero can remain there, since the nonzero factor s(s-1) at such a zero gives a nonremovable pole. This is the classical Landau argument, in the normalization of the pinned source's Lib/Analytic/Landau.lean; it does not depend on Artin holomorphy or a signed spectral positivity assertion.

The required scale beta=1/2+epsilon is an independent analytic estimate. PL1 alone is not progress on proving this estimate.

## PL2. Exact reduction to completely split rational primes

Now suppose L/Q is Galois with group G and D=|G|. For an unramified p,
$$
\frac{\Lambda_L(p^j)}{D}=(\log p)\,1_{\mathrm{Frob}_p^j=1}.
$$
In fact if the Frobenius order is f, the number of primes above p is D/f and the norm of each is p^f. For a ramified p with e,f its ramification and residue degrees, the corresponding normalized coefficient is (log p)/e when f divides j, and zero otherwise.

Define the convergent constant
$$
C_2=\sum_{\substack{p\ {\rm unramified}\\j\ge2,\ \mathrm{Frob}_p^j=1}}\frac{\log p}{p^j}
+\sum_{p\ {\rm ramified}}\sum_{j\ge1}\frac{\Lambda_L(p^j)}{D p^j},
\qquad c_{\rm sp}=c_L/D-C_2.
$$
Only finitely many primes ramify. Let
$$
R_{\rm sp}(x)=\sum_{\substack{p\le x\\p\ {\rm completely\ split\ in}\ L}}\log p\,(1/p-1/x)
-\frac{\log x}{D}-c_{\rm sp}.
$$
There is the exact relation R_L(x)/D=R_sp(x)-E(x) with E(x)>=0 and
$$E(x)=O_L(x^{-1/2}\log^2(2x)).$$
Here E consists of the omitted tails of C_2 beyond x and the subtraction x^(-1) times its included coefficients. For the unramified higher-power terms, the number of prime powers p^j<=y with j>=2 is at most sqrt(y) log_2 y. The corresponding sum of coefficients is O(sqrt(y) log^2(2y)); summation on the dyadic intervals above x gives the asserted tail bound. At each ramified prime the number of included powers is O(log x), and its omitted geometric tail is O(1/x). This proves the claimed error, with no Chebotarev error estimate or hypothesis about zeros.

Consequently the following two families of one-sided inequalities are equivalent, with field- and epsilon-dependent constants:
$$
R_L(x)\ll_{\rm upper,L,\epsilon}x^{-1/2+\epsilon},
\qquad
R_{\rm sp}(x)\ll_{\rm upper,L,\epsilon}x^{-1/2+\epsilon},
\qquad\text{for every }\epsilon>0 .
$$
The notation means an upper bound only. This is a precise alternate analytic cornerstone for the regular representation of a fixed Galois field. Unlike using only the j=1 term without its constant correction, the criterion accounts for all prime powers and ramified terms.

## PL3. Transfer to every Artin factor without presuming holomorphy

Suppose the bound of PL1 holds for L/Q Galois. At any s0 with Re s0>beta and s0!=1, define the Heilbronn virtual character
$$
\Theta_{s_0}=\sum_{\chi\in\operatorname{Irr}(G)}\operatorname{ord}_{s_0}L(s,\chi)\,\chi .
$$
Classical Brauer meromorphy is sufficient to define the integer orders, which may be negative. For a cyclic subgroup H of G, Artin formalism identifies the inner product of the restriction of Theta with a one-dimensional character psi of H with the order of the Hecke L-function L(s,psi,L/L^H). These functions are holomorphic at s0 (for the trivial character the only possible pole is s=1). Their product is zeta_L. By PL1 this product is nonzero at s0. Thus every such order is zero, so the restriction of Theta to every cyclic H is zero. Every element generates a cyclic subgroup; hence Theta=0 and every Artin order is zero. This proves absence of both zeros and poles in the stated region. The proof is the classical Heilbronn–Stark restriction argument; see P.-J. Wong, *Zeros of Dedekind zeta functions and holomorphy of Artin L-functions*, J. Ramanujan Math. Soc. 34 (2019), 253–261, Proposition 3.1 (and the stronger order bound in Proposition 3.2). We include the argument to specify that the transfer does not assume Artin's conjecture.

If the estimates hold for every beta>1/2, Artin functional equations then exclude all off-line nontrivial zeros and poles in the critical strip of every factor (use the contragredient for the reflected half). This says **nothing about possible poles on the critical line**, so does not prove Artin holomorphy or positivity of the signed divisor. For factors known independently to be entire, this conditional criterion gives the corresponding zero-location assertion. The relative finite Heisenberg p-groups in the Steinberg tower, for example, have monomial irreducible characters by the classical supersolvable-group induction theorem, so their relative nontrivial irreducible factors are Hecke inductions. That observation does not identify all representations over Q with those relative factors.

## PL4. Research boundary

The pinned GRH proof establishes its Dirichlet prime-remainder estimate via CM and automorphic methods, a special auxiliary quadratic twist, and the matching determinant main term. It does not provide PL2 for arbitrary L. An actual source of PL2 for a Galois splitting field must be independently constructed; the Frobenius cofiber trace or the alternating-cycle module alone gives neither the needed bound nor its negative main term. The above criterion keeps the representation and field fixed and never averages away an adverse spectral direction. It is an alternative *target*, not an unaveraged spectral cancellation theorem. For full F0.8 one must also prove the needed holomorphy/positive divisor or establish the signed pairing by another method.

[CP-151](../checkpoints/CP-151-alpoge-finite-prime-band.md) builds a distinct compact positive kernel by exact cancellation of the pinned Alpöge kernel at both ends. Its checked Mellin multiplier permits an analogous fixed-field lower-bound criterion without poles from filter zeros in the relevant strip. The prime power saving is a hypothesis, not a result of the filter construction.

[CP-155](../checkpoints/CP-155-quadratic-prime-moment-cubes.md) supplies a centered power estimate on actual finite families of quadratic fields for the exact source prime moment. It does not justify applying the preceding fixed-field analytic continuation to one quadratic field over all scales.

[CP-158](../checkpoints/CP-158-small-height-linked-quadratic-windows.md) lowers the finite-family discriminant budget and allows literal prescribed or reference local prefixes. It preserves the linked finite window, not a single field as that window tends to infinity.

[CP-161](../checkpoints/CP-161-linked-windows-and-global-obstruction.md) distinguishes actual finite linked Frobenius moments from a genuine global factor. A compatible local limit has strong prime-linear estimates but a half-integral order at the first square-prime boundary. Genuine fixed quadratic characters instead have an unconditional square-root lower obstruction for this band.

[CP-167](../checkpoints/CP-167-artin-prime-bands-and-signed-orders.md) separates the exact prime-square calibration from conditional recovery of signed Artin orders and a nonabelian obstruction to any purely local converse.

[CP-172](../checkpoints/CP-172-translated-a5-prime-band-readout.md) proves quantitative signed two-channel readout for a fixed degree-three Artin pair, with a calibration using an external finite-height certificate instead of global ERH.

[CP-178](../checkpoints/CP-178-twisted-artin-order-certificates.md) characterizes fixed-field regularized Artin GRH by compact-band boundedness and coefficient signs. Pre-twisting the prime powers yields a separate finite order test conditioned on the stated local certificate.

[CP-185](../checkpoints/CP-185-quadratic-artin-zero-certificate-and-prefix-boundary.md) gives a direct finite Artin certificate using the entire fixed-field period law and completion; a finite local prefix alone does not determine an exact zero certificate.

[CP-193](../checkpoints/CP-193-certified-radius-and-small-artin-readout.md) implements both pieces in a fixed example: an exact finite archimedean guard and a certified compact prime-power readout of the signed order.

[CP-199](../checkpoints/CP-199-ramified-biquadratic-two-channel-readout.md) executes two marked compact channels on the same ramified biquadratic field. Both signed orders are certified with exact local coefficients and independently certified line guards.
