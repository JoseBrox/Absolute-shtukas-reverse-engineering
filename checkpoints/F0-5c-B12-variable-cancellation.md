# F0.5c-B12 — Exact cancellation criterion for finite variable-exponent scalarizations

**Track:** F0.5c-B, secondary. Continues [B11](F0-5c-B11-cyclic-scalar-normalization.md), base f901c6a79a8dcf44b00d36e5f2f77fe2333e4304. **Status:** exact criterion including arbitrary finite multiplicative dependencies, plus an explicit common nonalgebraic scalar after cancellation. No new conductor-sensitive capacity lower bound, no GP/abc proof.

## B66. Necessary and sufficient cancellation

Use the A-analytic differential field mathcal A of B45a and the logarithm independence theorem B45b. Let U_1,...,U_m be formal units with constant term one, coefficients in Z[1/M][[t]] for one fixed M, and positive convergence radius at every place. Let a_i(t) be rational functions in Q(t), regular at zero. Consider the actual common formal scalar
$$S(t)=\exp\left(\sum_i a_i(t)\log U_i(t)\right).$$
The logarithms have zero constant term and the exponential has constant term one. It converges near the mark at every place, by the local log and exponential convergence after shrinking. The issue is A-analyticity, not mere local convergence.

Let L_1,...,L_d be a Q-basis, selected from the log U_i, of their finite-dimensional Q-linear span. Write log U_i=sum_j c_ij L_j with c_ij rational, and set A_j(t)=sum_i c_ij a_i(t). These constants c_ij encode exactly the actual multiplicative relations of the formal units after allowing rational powers.

**Theorem B66.** The following are equivalent:
1. S is A-analytic.
2. S is algebraic over mathcal A (view all germs inside the formal Laurent field with algebraic coefficients).
3. Every combined exponent A_j(t) is constant.

In particular no nontrivial residual variable exponent is permitted, even when the variable terms are distributed among many different Pochhammer, theta, or other fixed-denominator integral units. The criterion is invariant under the choice of Q-basis of the logarithm span.

**Proof.** By B45a, mathcal A is a differential field. Each derivative L_j'=U_j'/U_j belongs to it. By B45b, the chosen logarithms L_j are algebraically independent over mathcal A. If S is algebraic over mathcal A, then S'/S is algebraic over it as well: differentiation of a separable minimal polynomial expresses the derivative in the algebraic extension. Yet
$$\frac{S'}S-\sum_j A_j L_j'=\sum_j A_j' L_j.$$
The subtracted term is in mathcal A. A nonzero linear form in algebraically independent variables over a field is transcendental over that field, so every A_j' must be zero. In characteristic zero this says every rational A_j is constant. Conversely if all A_j are rational constants, S is a product of constant rational powers of the basis units. Outside the finite set of denominators of those powers and of M, their binomial coefficients are p-integral (by p-adic continuity of the integral binomial polynomials on Z_p), hence the graph has integral formal coefficients there. It is analytic near the mark at every place as already shown, so the integral-graph criterion of Bost–Chambert-Loir, Proposition 3.8, gives A-analyticity. The implication from A-analyticity to algebraicity over mathcal A is tautological. If d=0 the scalar is one. ∎

The necessity argument also works for coefficient exponents a_i in mathcal A, whenever the indicated Laurent expression and exponential define a nonzero formal Laurent germ: each combined exponent must be in the constant field. We do not claim sufficiency for arbitrary algebraic constant exponents, only for the rational constants in the stated equivalence.

This strengthens B65's one-unit first-nonintegral-coefficient obstruction. It uses the actual multi-log theorem, not an assumption that unrelated analytic products are multiplicatively independent. In particular variable-exponent cancellation must occur as an exact identity of formal logarithms. A finite list of local congruences or a finite cancellation of Taylor terms is not such an identity.

## B67. A test of cancellation with a surviving nonalgebraic scalar

Retain B64's Pochhammer product P(q,x). In one independent formal variable z set P_0(z)=P(z,z)=prod_(j>=1)(1-z^j). For an integer d>=2 define the distribution defect
$$U(z)=P_0(z)^d/P_0(z^d).$$
The shifted description
$$U^\sharp(z)=P(z,z^2)^d/P(z^d,z^{2d}),\qquad V(z)=(1-z^d)/(1-z)^d$$
satisfies U^\sharp=UV exactly by the product shift of B64. Thus for every rational function a(z) regular at zero the common formal identity
$$U^{1+a(z)}(U^\sharp)^{-a(z)}V^{a(z)}=U$$
has actual variable-exponent cancellation. Its interpretation is via normalized formal logs. The surviving product U is nonconstant, integral and nonalgebraic; the identity does not say that the individual variable powers are A-analytic. This is a concrete benchmark, not a way of obtaining new local radius profiles merely by changing an exponent presentation.

Nonalgebraicity has a simple direct proof. For real 0<z<1,
$$U(z)=\prod_{d\nmid j}(1-z^j)^d\prod_{d\mid j}(1-z^j)^{d-1}>0.$$
For every positive integer N it is bounded above by (N!)^(d-1)(1-z)^(N(d-1)), by keeping only the first N factors and using 1-z^j<=j(1-z). Hence it tends to zero faster than any power of 1-z, which is impossible for a nonzero algebraic function on this branch by the Puiseux theorem. The product converges on |z|<1 at every place; in particular each factor is nonzero there and the inverse products used in the definition converge on each smaller closed disk. It has integral Taylor coefficients and hence is A-analytic. The product representation itself, not the variable powers in isolation, supplies the domains.

For a primitive triple a+b=c and gamma=abc, take z=gamma t³, or any nonzero positive integer gamma. The resulting common scalar is nonalgebraic by rational pullback and integral. Its actual adapted disks have radii |gamma|_v^(-1/3) at every place, including the complex disk. Their total logarithmic degree is exactly zero by the product formula. These are sharp individual capacitary suprema: if any adapted meromorphic continuation had strictly larger capacity, retain the displayed disks at every other place and use Bost–Chambert-Loir Theorem 7.9 to obtain rationality of the nonalgebraic scalar, a contradiction. This is another neutral benchmark, not a conductor-sensitive gain. It illustrates the distinction between an exact successful normalization cancellation and the additional independently required capacity inequality.

## B68. Research decision

The finite variable-exponent strategy is now classified in this scalar class. A further construction must either produce a genuinely different integral extension scalar or exhibit a common identity outside finite powers of these integral units. It is not enough to distribute the problematic cyclic exponent over multiple products: B66 already accounts for all exact multiplicative dependencies. B10's best-profile compatibility theorem and the neutral ceilings remain necessary tests. No new positive net degree or epsilon-height estimate has been found here.

The main progress of this round is instead A13's actual chart covariance, bounded cyclic gauge reduction and central carrying cohomology. The noncollapsed sector is not identified with a global arithmetic cotangent line. Route C remains independent.

**Inputs:** the already established B45a–b (with its checked Bost–Chambert-Loir size hypotheses and characteristic-zero differential-field argument), B64's exact reindexing identities, and Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, Proposition 3.8 and Theorem 7.9, previously checked in B11/B9. The cancellation criterion is a differential-field deduction; the example is proved by exact product identities and a real limit, with no numerical test required. No independent review or Lean verification. No assertion of literature priority for the criterion.
