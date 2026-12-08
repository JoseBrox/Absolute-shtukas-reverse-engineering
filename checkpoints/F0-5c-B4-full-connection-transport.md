# F0.5c-B4 / S021 — Full rank-two relative Gauss–Manin transport, wider tubes, and the good-prime logarithm obstruction

**Track:** F0.5c-B / S021, issue #5, PR #7. Continues [B3](F0-5c-B3-open-continuation-tubes.md), initial base 9ae2fcb513aa83906d4f5a48e2aecb8dbbee477c. **Status:** explicit full-rank relative connection transport, with genuinely wider open tubes across shared period poles and exact finite capacities; integral mirror coordinate; and a proved A-analyticity obstruction for all nontrivial rational scalar extractions from this particular full transport. Frobenius-weighted cancellation and a universal multiple-prime matrix obstruction are also established formally. A common A-analytic nonalgebraic germ achieving the required net adelic gain remains OPEN. This does not prove GP or abc.

We use the full Legendre Gauss–Manin connection, not its individual unit-root solution. In particular the following analytic continuation estimates do not require a Hasse polynomial to be a unit. The relative Taylor formula is proved directly, including its convergence on explicit strict neighborhoods; we do NOT assume a choice of full overconvergent Frobenius matrix with an unspecified normalization constant. The distinction between that global Frobenius problem and the actual relative analytic transport below is important.

## B22. The actual rank-two connection and its relative Taylor transport

Let
$$F(s)=\sum_{n\ge0}\binom{2n}{n}^2(s/16)^n.$$
The recurrence of the coefficients proves
$$s(1-s)F''+(1-2s)F'-F/4=0.$$
This is the Legendre Picard–Fuchs equation. For a solution y, write v=s(1-s)y' and w=sy'. In the frame (y,v) the full connection matrix of the solution system is
$$A(s)=\begin{pmatrix}0&1/[s(1-s)]\\1/4&0\end{pmatrix},$$
and in the frame (y,w) it is
$$A_\theta(s)=\begin{pmatrix}0&1/s\\1/[4(1-s)]&1/(1-s)\end{pmatrix}.$$
These two gauges differ by the rational diagonal matrix diag(1,(1-s)^(-1)). No invariant rank-one subspace has been selected.

For rational arguments f,g write z=g/f-1 when this quotient is defined, and B=f/(1-f). We will use rational pairs with z and B regular at common zeros or poles. In the theta frame the connection in the relative variable z for s=f(1+z) is
$$C(B,z)=\begin{pmatrix}0&(1+z)^{-1}\\ B/[4(1-Bz)]&B/(1-Bz)\end{pmatrix}.$$
This expression is regular at f=0 (B=0), and at f=infinity (B=-1), when z is sufficiently small. In particular these common period singularities need not be singularities of the relative transport.

Define the fundamental comparison
$$P(B,z)=I+\sum_{n\ge1}P_n(B)z^n,\qquad
\partial_z P=C(B,z)P,\qquad P(B,0)=I.$$
All P_n are rational polynomial matrices in B, of degree at most n, by the recurrence
$$(n+1)P_{n+1}(B)=\sum_{i=0}^n C_i(B)P_{n-i}(B),\quad
C_i(B)=\begin{pmatrix}0&(-1)^i\\B^{i+1}/4&B^{i+1}\end{pmatrix}.$$

**Theorem B22 (full relative analytic comparison).** At an odd prime p the matrix P is analytic on
$$|z|_p\max(1,|B|_p)<p^{-1/(p-1)}.$$
In particular the stricter open domain with the right side replaced by p^(-1) suffices. The determinant is exactly (1-Bz)^(-1), so the transport is invertible there. If both rational arguments have a common zero of the same order and leading coefficient at the mark and z vanishes there, its formal germ is the actual full relative period matrix Y_theta(g)Y_theta(f)^(-1). Here Y_theta is the two-solution fundamental matrix normalized at the cusp as in B24.

**Proof.** On an odd p-adic field use the entrywise maximum matrix norm. With q=max(1,|B|_p), the recurrence gives
$$\|P_n(B)\|_p\le q^n|1/n!|_p.$$
Indeed the coefficient norms of C_i are at most q^(i+1), and |1/(n-i)!|≤|1/n!|. Dividing the recurrence by n+1 completes the induction. Legendre's factorial formula gives the stated convergence, uniformly on every compact affinoid in the strict convergence domain. The same proof works when B,z are analytic functions on the domain: pointwise bounds on |z|max(1,|B|), uniformly strict on a compact affinoid, bound the norms of the series terms. The trace of C is B/(1-Bz); differentiation of the determinant gives det P=(1-Bz)^(-1).

For nonsingular f and g sufficiently close in the relative variable, uniqueness of the analytic ODE solution identifies P with Y_theta(f(1+z))Y_theta(f)^(-1), with coherent local branches. This identity at the formal cusp follows as well by expanding in z with f formal, or by ordinary complex analytic Taylor expansion for t near the mark. The apparent logarithm of t cancels because the arguments have the same order and leading coefficient. The relative matrix and its formal germ will be described explicitly in B24. Analytic uniqueness then identifies the extended matrix with that germ on the component of the mark. ∎

This supplies a strict analytic neighborhood even across supersingular directions whenever the two arguments satisfy the displayed relative closeness bound: for instance if |z|≤p^(-1) and |f/(1-f)|≤p^eta with 0<eta<1−1/(p−1). There is no condition on the Hasse polynomial. It is an explicit relative Taylor transport of the full connection on this region, not an assertion that individual period frames or the global Frobenius lift extend on that region.

## B23. Wider actual open tubes at the c-boundary

Return to B18's bounded-degree pair for a positive primitive rational triple a+b=c, c>2. Put gamma=abc, beta=a²+ab+b²,
$$D(t)=1-\beta t^2-\gamma t^3,\quad
f(t)=2\gamma t^3/D(t),\quad
g(t)=(1-ct)f(t)=2\gamma t^3/((1+at)(1+bt)).$$
Thus z=-ct and
$$B(t)=f/(1-f)=2\gamma t^3/H(t),\qquad H(t)=1-\beta t^2-3\gamma t^3.$$
These rational expressions make the full comparison P(B(t),-ct) explicit, including the points where f and g have common poles.

Fix an odd prime p|c of depth k=v_p(c)≥2. The reduction of H is 1-a²t², with two distinct simple unit roots. Let alpha_1,alpha_2 in Z_p^times be their Hensel lifts to zeros of H. H has these two unit roots, with any remaining root outside the unit disc. On |t|≤1 the third factor in the factorization with these roots is a unit (division by the two normalized unit-root factors gives a polynomial reducing to 1). The argument also covers p=3.

**Theorem B23 (explicit enlarged relative tube).** The following actual adapted open domain contains zero and supports the full analytic theta-frame transport:
$$\boxed{\Omega_p^{\rm full}
=\{\,|t|_p<p^{k-1},\quad |t-\alpha_i|_p>p^{-(2k-1)}\ (i=1,2)\,\}.}$$
It is exactly the domain specified by |ct|max(1,|B(t)|)<p^(-1), with t=0 included. It contains the two common poles -1/a,-1/b of the original arguments. Thus the cancellation is not merely a formal cancellation of their leading jets. Its exact capacitary radius at zero in the t-coordinate is
$$\boxed{\rho_p^{\rm full}=p^{\,1/(1/(k-1)+2/(2k-1))}
=p^{(k-1)(2k-1)/(4k-3)}.}$$
For k≥3 this exceeds the radius p^(k/3) of the common individual-argument tube at this boundary in B18. Its logarithmic exponent is k/2+O(1) as k tends to infinity.

**Proof.** For |t|<1 the relative convergence inequalities are automatic, since H is a unit and |ct|<p^(-1). On |t|=1 the first inequality still holds and |ct B|=p^(-2k)/|H(t)|. Since the two unit root discs are disjoint, the second inequality is exactly the pair of stated strict root-distance bounds. For 1<|t|<p^(k-1), the term -beta t² in H dominates both the constant and cubic terms: beta is a unit and |gamma t|<p^(-1). Thus |B|=p^(-k)|t|<p^(-1). The first inequality alone describes the outer cutoff in this range. Outside that cutoff it fails. At a pole t=-1/a or -1/b of f, H=-2gamma t³ is nonzero with valuation k, so both convergence inequalities hold for k≥2. This proves the analytic-domain assertion, including at the common poles. It does not assert that F(f), F(g), or their individual unit-root lines have analytic continuations there.

For the capacity, choose a positive integer L divisible by both k-1 and 2k-1. Let m_0=L/(k-1) and m_1=m_2=L/(2k-1), m=m_0+m_1+m_2. The rational function
$$p^{-L}(t-\alpha_1)^{m_1}(t-\alpha_2)^{m_2}/t^m$$
has sole pole at zero of order m, leading polar coefficient of absolute value p^L, and its strict superlevel set |.|>1 is exactly Omega_p^full. Indeed on the outer direction its absolute value is p^L/|t|^m_0, on the two unit-root directions the only small factor is the corresponding t-alpha_i, and on |t|<1 all numerator factors are units. Its complementary sublevel set is a nonempty affinoid. Bost–Chambert-Loir Example 5.12 therefore gives the stated cap radius p^(L/m). This argument is also the parallel-resistance formula of B12. The comparison with k/3 is direct algebra, valid for k≥3. ∎

There is no assertion here that these wider tubes support the old scalar Xi, or that a full-matrix entry with this extension is A-analytic globally. In fact the latter issue is decisive, as the next theorem shows. This local improvement alone cannot be summed as a gain on an admissible global formal leaf.

## B24. The exact cusp normalization and the integral mirror coordinate

Put V=s(1-s)F'(s) and introduce a formal function L with logarithmic leading term:
$$L(s)=\log s+\lambda(s),\quad \lambda(0)=0,\quad
L'(s)=1/[s(1-s)F(s)^2].$$
Then the full determinant-one solution frame for A(s) is
$$Y(s)=\begin{pmatrix}F&FL\\V&VL+F^{-1}\end{pmatrix}
=B_0(s)U(L(s)),\qquad
B_0(s)=\begin{pmatrix}F&0\\V&F^{-1}\end{pmatrix},\quad
U(z)=\begin{pmatrix}1&z\\0&1\end{pmatrix}.$$
Direct differentiation proves Y'=A Y and det Y=1. It is the regular solution and its logarithmic companion, with the normalization fixed by lambda(0)=0. The theta-frame solution is diag(1,(1-s)^(-1))Y(s).

Define the mirror coordinate Q(s)=s exp(lambda(s)), with leading coefficient 1. We need its integral coefficients, not only convergence of lambda.

**Lemma B24.** Q(s) belongs to s Z[1/2][[s]], and Q'(0)=1.

**Proof.** The standard Landen identity (DLMF 19.8.12) is
$$F(4z/(1+z)^2)=(1+z)F(z^2).$$
Substituting this into the formula for L' shows by differentiation, and then by the leading logarithms at zero, that
$$L(4z/(1+z)^2)=\tfrac12 L(z^2)+\log4.$$
Equivalently Q(4z/(1+z)^2)^2=16Q(z²) as formal power series. Inverting the rational substitution uses
$$b(s)=(1-\sqrt{1-s})/(1+\sqrt{1-s})\in s\mathbb Z[1/2][[s]],\qquad b'(0)=1/4.$$
Writing Q(s)=s J(s), J(0)=1, the identity becomes
$$J(s)=\frac{4b(s)}s\,\sqrt{J(b(s)^2)}.$$
The square root is the formal branch of constant term 1. Coefficients of order n>0 on the right involve only coefficients of J of order at most floor(n/2)<n. They are dyadic if the earlier ones are dyadic, since the formal square root of an integral dyadic unit with constant term 1 is dyadic by its coefficient recursion. This proves the lemma without an appeal to integrality of a modular q-expansion. ∎

For rational f,g vanishing at zero to the same positive order with the same leading coefficient, their quotient of mirror coordinates
$$\mathcal U(t)=Q(g(t))/Q(f(t))$$
is a formal unit of constant term 1, with coefficients in Z[1/M][[t]] for some fixed M depending on f,g. If f≠g, this unit is nonconstant because Q is invertible under formal composition. In B23, specifically, g/f=1-ct and both arguments vanish to order three, so the first nonconstant coefficient of the unit is -c at degree one.

The full determinant-one relative transport germ is therefore
$$\boxed{\mathcal M(t)=Y(g(t))Y(f(t))^{-1}
=B_0(g(t))U(\log\mathcal U(t))B_0(f(t))^{-1}.}$$
This has rational formal power series entries: no log t is left. The other gauges are obtained by rational diagonal multiplications. The remaining logarithm of the unit is not innocuous for A-analyticity.

## B25. A general good-prime logarithm obstruction

Use the field
$$\mathscr K=\bigcup_{M\ge1}\mathbb Z[1/M][[t]][t^{-1}]\subset\mathbb Q((t)).$$
It is a field: inversion of a nonzero Laurent series needs only inversion of its leading rational coefficient, in addition to the finitely many existing prime denominators.

Let U(t)=1+u_r t^r+... be any nonconstant unit in this field with r≥1, u_r nonzero, and put H(t)=log U(t). For every sufficiently large rational prime p, the coefficients before degree rp of H are p-integral and the coefficient at rp has valuation exactly -1. Indeed in log U=sum_{n≥1}(-1)^(n+1)(U-1)^n/n, up to degree rp only the n=p term can have a p denominator; its coefficient is a p-adic unit divided by p. This uses p large enough that u_r is a unit and all coefficients of U are p-integral.

We need a stronger version than failure of integrality for H itself.

**Lemma B25a.** H is transcendental over the field mathscr K.

**Proof.** An element h∈Q[[t]] algebraic over mathscr K must itself belong to mathscr K. To see this, take a nonzero polynomial P(X) over mathscr K with P(h)=0 and P'(h)≠0, possible by separability. Clear t-powers and place the coefficients in one Z[1/M][[t]]. Put j=ord_t P'(h) and take a rational polynomial truncation h_0 with h-h_0 divisible by t^n, for n>j. Then P(h_0) is divisible by t^(n+j) and P'(h_0) has the same nonzero leading coefficient as P'(h). Substitute h=h_0+t^n W and divide the polynomial relation by t^(n+j). The terms of degree at least two in W have t-divisible coefficients; the linear coefficient has nonzero constant term. After enlarging M to include the prime denominators of h_0 and the inverse of that constant, ordinary formal coefficient recursion gives W in Z[1/M][[t]]. Thus h is in mathscr K. The infinitely many prime denominators just proved for H contradict this. ∎

**Theorem B25b.** For any nonconstant rational function R(X) over mathscr K, if R(H(t)) is a power series (regular at the mark), its formal graph is not A-analytic over Q.

**Proof.** By B25a, R'(H) is nonzero; let its t-order be j, an integer, and let its leading coefficient be a nonzero rational number. For sufficiently large p write H_0 for the truncation before degree rp. Since these coefficients are p-integral, and the coefficients of R are p-integral Laurent series, R(H_0) is a p-integral Laurent series. In detail the leading coefficient of its denominator agrees with that of the denominator evaluated at H once rp is sufficiently large, and this fixed rational coefficient is a p-unit for all sufficiently large p.

In the t-adic field put delta=H-H_0. The rational difference expansion gives
$$R(H)-R(H_0)=\delta R'(H_0)+O_t(\delta^2),$$
where the t-order loss in the quadratic remainder is bounded independently of p. This follows by clearing the fixed numerator and denominator polynomials and using the stable orders of their denominator values at H_0 and H. Also R'(H_0) has the fixed order j and the same leading coefficient as R'(H) for large p. For sufficiently large p, the first nonzero term of the difference has order rp+j, and its coefficient has p-valuation -1 (the leading coefficient of delta has that valuation and the fixed derivative leading coefficient is a p-unit). All earlier coefficients of R(H) are p-integral. At degree rp+j adding the coefficient of R(H_0) does not cancel the pole.

If the resulting graph is not p-adically analytic, it already fails A-analyticity. Otherwise use Bost–Chambert-Loir Proposition 3.5(2) on the scalar graph after subtracting its constant term and using an integral linear shear to make the derivative at zero equal to 1. This shear is an integral affine automorphism at every sufficiently large prime and does not change size. It does not alter the coefficient of degree rp+j≥2. Thus the graph size S_p is at most
$$p^{-1/(rp+j-1)}.$$
The sum of its logarithmic losses diverges over all sufficiently large primes, since sum_p (log p)/p diverges. Definition 3.7 excludes A-analyticity. ∎

The theorem permits all globally fixed-denominator power series coefficients, not merely rational coefficients. In particular multiplying by integral period series or forming a nonconstant rational function of the logarithm cannot remove the good-prime obstruction. To escape it by this class of operations one must eliminate the logarithmic dependence identically, not just at finitely many selected primes.

## B26. For the concrete two-argument germ, no nonconstant rational scalar of the full transport alone is A-analytic

We now check that the logarithm cannot be eliminated by a rational scalar extraction from the full transport of B23. The argument uses complex monodromy of the actual pair, not an assumption that all period values are independent.

### Independence of the two first-column frames

The monodromy of the Legendre equation in the determinant-one frame has Zariski closure SL_2 over C. Around zero and one it has two nontrivial unipotents with distinct fixed lines. At zero this is immediate from B24's logarithmic companion. At one the same analysis applies by symmetry s↔1-s. The analytic solution at zero F(s) diverges logarithmically at one, as shown by the integral formula in B8, so the two invariant lines are distinct. Powers of a nontrivial unipotent are Zariski dense in its one-parameter subgroup, and two such subgroups with distinct fixed lines generate SL_2 (choose their fixed lines as coordinate axes). Thus the closure assertion follows.

Each nonconstant rational pullback f or g separately still has dense monodromy: after removing the finite branch values in the base and their inverse images, it is a finite topological covering, with fundamental group image of finite index. Removing finitely many points from the base punctured at 0,1,infinity surjects on the original fundamental group. Hence the pullback monodromy is dense in the connected group SL_2. Removing the additional finitely many points needed for the other pullback does not change this argument.

For the pair B23, at the positive real point s_0 of B16, f(s_0)=1 with nonzero derivative while g(s_0)=1-cs_0∈(0,1). A small complex loop there gives joint monodromy (unipotent nontrivial, identity). The algebraic closure of the joint monodromy in SL_2×SL_2 contains the entire first factor: conjugate that unipotent subgroup by the dense projection onto the first SL_2 and use the generation assertion. Its second projection is also dense, so the joint closure is the full product.

It follows that the four first-column functions
$$F(f),\quad V(f),\quad F(g),\quad V(g)$$
are algebraically independent over C(t). Indeed any polynomial relation with rational-function coefficients, evaluated at an ordinary basepoint at which not all polynomial coefficients vanish, persists under all joint monodromy continuations. The resulting two first columns range over a Zariski dense subset of the product of two nonzero C²'s, since each solution matrix is invertible and the joint closure is SL_2×SL_2. This contradicts a nonzero polynomial relation at the basepoint. The argument uses ordinary analytic continuation from the cusp and can choose the basepoint outside the finitely many zeros of any proposed polynomial coefficients.

### Rational scalar extraction theorem

Let R(t,M) be a rational function on SL_2 over Q(t) with nonconstant dependence on M, such that R(t,mathcal M(t)) is a well-defined scalar formal germ (allow subtracting a rational polar part to make it regular at the mark). Then **this scalar germ is not A-analytic.**

To prove it, write mathcal M=B_g U(H)B_f^(-1) as in B24. The entries of B_f,B_g belong to mathscr K. By B25b it suffices to prove that R(t,B_g U(Z)B_f^(-1)) is a nonconstant rational function of an indeterminate Z. Suppose otherwise. The algebraic independence just proved turns this into a universal rational identity for independent lower triangular matrices B_f,B_g of determinant 1. Fix B_f. As B_g and Z vary, B_g U(Z)B_f^(-1) ranges over a dense open cell of SL_2 (the usual lower triangular times upper unipotent decomposition). Independence of Z would make R invariant under every right translation by B_f U(w)B_f^(-1). Varying B_f over the lower triangular group supplies unipotent subgroups with distinct fixed lines, which generate all of SL_2. Therefore R would be constant as a function of M, a contradiction. This proves the scalar extraction theorem.

It covers all rational expressions in the entries of the full transport alone, with rational functions of t as coefficients, including its rationally changed theta gauge. It also covers rational expressions involving t-derivatives of the transport, because the horizontal equation
$$\mathcal M'=g'A(g)\mathcal M-\mathcal M f'A(f)$$
expresses every higher derivative rationally in t and the entries of mathcal M. A rational function of t alone is of course not an eligible nonalgebraic leaf. The assertion is specific to the stated pair and this rational/differential-rational extraction class. It does not rule out nonlinear transcendental operations such as a multiplicative extension coordinate, extra genuinely different period data, or pairs with correlated monodromy.

Consequently B23 supplies genuine full-connection cancellation on wider analytic domains, but no scalar obtained by this method can be passed directly to Theorem 7.9. The obstruction is at infinitely many good primes, independently of the size of the local gain at the bad primes. It is stronger than the failure of the original scalar unit-root continuation.

## B27. Frobenius weighting does cancel the logarithm locally; multiple-prime descent is not a commutative product

There is a different, genuinely Frobenius-weighted, formal construction worth retaining. For each odd prime p consider
$$C_p(s)=Y(s)\begin{pmatrix}1&0\\0&p\end{pmatrix}Y(s^p)^{-1}.$$
In the formula of B24 the logarithmic term is now p L(s)-L(s^p). Its log s terms cancel, leaving
$$p\lambda(s)-\lambda(s^p)=\log(J(s)^p/J(s^p)).$$
Since J=Q/s is dyadic integral, the unit in the last logarithm is in 1+p Z_p[[s]]. Hence the log series has all coefficients in p Z_p[[s]], by the ordinary logarithm expansion. The full formal C_p has integral coefficients at p, determinant p, and satisfies the Frobenius horizontality equation
$$C_p'=A(s)C_p-p s^{p-1} C_p A(s^p).$$
The calculation proves cancellation and integrality in the completed local ring. It does **not** by itself identify C_p with the actual geometric overconvergent Frobenius matrix on the smooth special-fiber base. A horizontal matrix there that is log-free at the cusp must have, in these solution frames, a constant intertwiner proportional to diag(1,p)+b_p E_12: the residue relation E_12 K=p K E_12 gives this form. Determining b_p requires the actual Frobenius normalization, not merely horizontality. The explicit hypergeometric Frobenius residue results of Asakura–Hagihara, arXiv:2307.08940, especially Theorem 4.15, illustrate this extra normalization; we have not computed it in the chosen solution frame here.

Even with genuine full Frobenius matrices and actual overconvergence at every selected p, the scalar Möbius product B11 cannot simply be replaced by a universal noncommutative matrix invariant. Here is a precise algebraic obstruction.

**Cube pairing lemma.** Let S be a finite set with at least two elements, index independent determinant-one frames Z_d by the squarefree divisors d of prod_{p∈S}p, and allow nonzero fixed determinant scalars as well. If a universal rational scalar of all frames is expressible, for EACH p in S, solely in terms of the pair transports Z_d Z_{pd}^(-1) for d not divisible by p, then it is constant on the fixed-determinant frame space.

**Proof.** For each p, the scalar is invariant under simultaneous right SL_2 changes of the two frames in each p-edge of the divisor cube, independently for each such edge. At a vertex choose two different incident directions p,q. The corresponding diagonal right actions on their two edges have just that vertex in common; their commutator acts only on that vertex, by the commutator in SL_2. Such commutators generate SL_2 (over an algebraically closed characteristic-zero field this follows already using diagonal conjugations of upper/lower unipotents). The scalar is therefore invariant under independent right SL_2 actions at every vertex, which are transitive on the product of the fixed-determinant frame spaces. ∎

For example when arguments f_d vanish to order md, the normalizations Z_d=Y(f_d)diag(1,1/d) arrange a common logarithmic order; the pair Z_d Z_{pd}^(-1) is the Frobenius-weighted transport. The lemma shows that treating those frames as independent variables and pairing them universally at every prime cannot give the desired transcendental scalar. It does not exclude special functional relations among the actual argument frames. Such a relation, or a new nonlinear multiplicative coordinate, must be proved rather than assumed.

## B28. Next independent S021 task

1. Retain the rigorous enlarged full-connection tubes of B23, including their exact radii and the cancellation of common poles. Find a scalar realization of that gain which is A-analytic at all good primes; an arbitrary rational invariant or derivative of the B23 pair cannot work by B25–26.
2. Investigate the multiplicative cusp extension coordinate Q(g)/Q(f), already proved dyadic integral in B24, as a scalar extracted through logarithmic/crystalline or multiplicative period transport rather than a rational function of the comparison matrix. The present work does not prove that this exponentiated coordinate continues to the enlarged tubes. Alternatively choose genuinely correlated pullbacks and use their proved functional relations; a universal matrix-pairing product alone is excluded by B27.
3. For Frobenius-weighted comparisons, compute the actual residue normalization and use genuine overconvergent transport rather than infer it from formal integrality. Then prove a COMMON formal germ, its A-analyticity, and actual continuation to adapted open domains. The required global bound is still a quantitative lower estimate of the form (1−epsilon)h−r−O_epsilon(1), not just an increase in individual local radii.
4. Neither the global capacity estimate nor GP/abc is obtained. The Kummer trace route remains independent.

## Verification and references

The script [check_full_connection.py](../computations/check_full_connection.py) was actually executed locally with Python 3.13.5. Output: 64 dyadic mirror coefficients, 95 good-prime logarithmic obstruction checks, 1,088 Frobenius-weighted logarithmic divisibility checks, 133 matrix determinant coefficients, 665 exact Taylor coefficient norm tests, and 6,440 relative open-domain tests on rational points (1,540 beyond the individual small-argument domains, including 168 common poles). All passed. These checks do not certify every analytic point or the monodromy and graph-size theorems; proofs are given above.

Essential inputs verified in their original sources: Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, arXiv:math/0702593v3 (https://arxiv.org/abs/math/0702593), Proposition 3.5 (printed pp.11–12), Definition 3.7, Example 5.12 (p.31), Theorem 7.9 (p.48); NIST DLMF https://dlmf.nist.gov/19.8.E12, the complete descending Landen identity. The reference to Asakura–Hagihara, *Frobenius structure on hypergeometric equations, p-adic polygamma values and p-adic L-values*, https://arxiv.org/abs/2307.08940, Theorem 4.15, is contextual for the normalization problem, not an invoked continuation theorem. The actual analytic tube proof uses only the explicit rank-two ODE, factorial estimates, and Bost–Chambert-Loir's capacity formula. The complex monodromy argument uses the two local logarithmic solutions and ordinary finite-covering theory as explained in the text. No independent review or Lean verification.
