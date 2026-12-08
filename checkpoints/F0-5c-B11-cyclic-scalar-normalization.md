# F0.5c-B11 — Pochhammer scalar identities for the relative cyclic regulator and the variable-exponent obstruction

**Track:** F0.5c-B, secondary to the nonabelian route. Continues [B10](F0-5c-B10-local-parameter-selection.md), base 1dd868040448fc0a68ab2734bdc510f78b06c9e2. **Companion:** [A11: relative cyclic regulator](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9e58a431939f9f254a8866962e0ec3814fd9bcbf/checkpoints/F0-5c-A11-relative-cyclic-regulator.md). **Status:** an actual common integral product with the relevant distribution and shift identities, and an exact all-good-prime obstruction to the variable-exponent normalization that would scalarize A11's mixed cyclic logarithm. No conductor-sensitive continuation gain or GP/abc proof.

## B64. The direct scalar identity suggested by A11

A11's cyclic logarithm uses the mixed denominator m[m]_q, not the squared q-integer denominator of C03. At finite roots of unity the primitive cyclic product is normalized by 1-q, and the actual local p-depletion is also present. The finite-level chart transitions of A55 are algebraic; they cannot themselves yield a nonalgebraic scalar formal leaf. We test an infinite-product realization instead of another fixed elliptic-gamma reparametrization.

For formal q(t),x(t) in t Z[1/M][[t]], both with positive order, define the ordinary infinite Pochhammer product
$$P(q,x)=\prod_{k\ge0}(1-q^kx)\in1+t\mathbb Z[1/M][[t]].$$
At each fixed coefficient degree only finitely many factors contribute. For analytic q(t),x(t) near zero this product converges normally on sufficiently small complex disks and local closed p-adic disks, by |q|<1. Hence it gives a common integral graph with actual positive local convergence radii. Its identities
$$P(q,qx)=P(q,x)/(1-x),\qquad
\prod_{\zeta^d=1}P(q,\zeta x)=P(q^d,x^d)$$
hold by reindexing or multiplying the normally convergent factors. These are classical identities, not new continuation theorems.

The formal logarithm is
$$\log P(q,x)=-\sum_{m\ge1}\frac{x^m}{m(1-q^m)}.$$
Thus the scalar whose logarithm is the **undepleted** mixed q-regulator is
$$S(q,x)=P(q,x)^{q-1}
=\exp\left(\sum_{m\ge1}\frac{x^m}{m[m]_q}\right).$$
For each fixed prime l the common unit
$$U_l(q,x)=P(q,x)^l/P(q^l,x^l)$$
has integral formal coefficients, with first nonconstant term -l x. Direct subtraction of the two log series gives
$$-\frac{1-q}{l}\log U_l(q,x)=
\sum_{l\nmid m}\frac{x^m}{m[m]_q}.$$
Consequently the corresponding depleted scalar exponential would be U_l(q,x)^((q-1)/l). This formula is an exact common formal identity on the small-q branch, and not a claim about a radial or p-adic limit at q a root of unity. At such roots A11 instead uses finite cyclic products and actual finite q-Witt orders.

The formal functions on the right are well-defined over Q at the small-q mark. The issue is A-analyticity of their graphs, not whether one can take these formal exponentials.

## B65. Exact variable-exponent obstruction

**Theorem B65.** Let U in 1+t Q[[t]] be a nonconstant unit with coefficients in Z[1/M], analytic near zero at every place. Let a(t) be a nonconstant rational function regular at zero, with rational coefficients. For the zero-constant logarithm and the exponential normalized at zero set S=exp(a(t) log U(t)). The graph of S is not A-analytic.

More precisely, if j=ord_t(U-1) and s=ord_t(a(t)-a(0)), then for every sufficiently large prime p, the coefficients of S before degree pj+s are p-integral, and the coefficient at degree pj+s has valuation -1.

**Proof.** Enlarge the finite excluded set to include the prime denominators of the Taylor coefficients of a, the numerator/denominator primes of the two leading nonzero coefficients, and p<=2. Such a finite set exists for rational a regular at zero. Write L=log U. At any remaining p the terms (U-1)^k/k with k<p are integral, and terms k>=p have order at least pj. At degree pj the k=p term is a p-unit divided by p, with no other contribution of negative valuation. Thus the first coefficient of L with negative p-valuation is at degree pj, and its valuation is -1.

Write a=a_0+b with ord b=s and leading p-unit. The first nonintegral coefficient of bL is therefore at pj+s, of valuation -1. In exp(bL), all terms of degree less than pj+s are integral: every factorial divisible by p occurs only in a term of order at least p(j+s)>pj+s, and every lower-order coefficient of bL is integral. At degree pj+s the linear contribution has valuation -1 while all higher contributions are integral. Multiplication by U^a_0 changes neither assertion, since this is an integral unit at these primes (the binomial coefficients of an element of Z_p are p-integral, by continuity from integers), and its constant coefficient is 1. This proves the claimed exact coefficient valuation.

The logarithm and exponential converge on sufficiently small disks at each place, so the obstruction is genuinely the adelic size condition. Subtract the constant of S and use an integral linear shear to make the linear coefficient of its graph a unit; the first nonintegral coefficient of degree pj+s>=2 is unchanged. Bost–Chambert-Loir Proposition 3.5(2) and the coordinate invariance of size now give
$$-\log \operatorname{size}_p\ge\frac{\log p}{pj+s-1}.$$
The sum over all sufficiently large primes diverges. Definition 3.7 excludes A-analyticity. ∎

This applies directly to S(q,x) of B64 when q,x are nonconstant rational functions vanishing at zero and x is not identically zero. P has leading nonconstant term -x, so is nonconstant; q-1 is a genuinely variable exponent. The same applies to the p-depleted exponential for EVERY fixed l, with U_l leading term -l x (l itself is just one of the finite excluded primes in the theorem). Applying finitely many such depletion operators does not solve the all-good-prime obstruction: for a nonzero resulting product unit the variable-exponent theorem still applies.

The conclusion is specific to these variable-exponent scalarizations, and does not exclude other nonlinear operations on integral extension objects. Constant rational powers of an integral formal unit are a different case. Nor does it assert that P itself fails A-analyticity: its graph is integral and analytic at every place under the hypotheses. The problem is the normalization required to obtain the mixed cyclic logarithm, which is not an allowed integral scalar operation over the rational formal base. Taking such a power on a single local branch with local normalization cannot supply a common A-analytic graph.

## Next steps

1. Investigate relative extension constructions retaining the boundary and actual integral comparison maps, instead of exponentiating the mixed cyclic logarithm with a variable coefficient.
2. Seek common scalar identities where the required boundary normalization cancels **identically** before scalarization, but a nonalgebraic surviving germ remains; prove integrality and actual adapted continuation separately.
3. No new capacitary lower bound was obtained. Prioritize A11's relative comparison and nonabelian regulator; the exact B8–B10 scalar capacity ceilings remain relevant.

## Verification and references

Run [check_variable_exponent.py](../computations/check_variable_exponent.py). Actually executed with Python 3.13.5 using exact fractions: 92 cases and 2,234 coefficient checks for the four specified monomial (q,x) pairs, the good primes 5,7,11,13,17,19 and fixed depletion primes 2,3,5. The ordinary product coefficients were checked by independent finite product multiplication and log-exponential recursion, and the first nonintegral coefficient was checked exactly. All passed. SHA256 5666cc33328e9ac6cac74dd4ea7b6645aa98bf4cd2e91650f8b21e79c71cef80. These checks complement the proof, and are not an asymptotic or continuation certificate.

Essential analytic reference: J.-B. Bost and A. Chambert-Loir, [Analytic curves in algebraic varieties over number fields](https://arxiv.org/pdf/math/0702593), Proposition 3.5(2), p.11 (checked in page image), Definition 3.7, p.13. The ordinary Pochhammer identities are proved by the convergent products; compare Garoufalidis–Scholze–Wheeler–Zagier, *The Habiro ring of a number field*, §2.1, for their established root-of-unity analysis, which is not applied here as an arithmetic continuation theorem. No independent review or Lean verification.
