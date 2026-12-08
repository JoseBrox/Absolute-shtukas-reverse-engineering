# CP-048 / RA1–RA4 — Marked varying-addition test and its exact defects

**Scope:** elementary local arithmetic benchmark for F0.5c-E (Relative Addition Geometry, RAG). Not an object constructed in the full Gestalt Mon, not a proof of Conjecture 13.7, and not an absolute-shtuka realization. All calculations are in ordinary local fields and their marked multiplicative sets. Independent review pending.

## RA1. Actual marked deformation and its equivalence relation

For p odd write each x!=0 in Q_p as p^v omega(x)u(x), u in 1+p Z_p, omega a Teichmuller root of unity. At 2 use 2^v epsilon(x)u(x), epsilon in {+1,-1}, u in 1+4 Z_2. Use the logarithm zero on p and the torsion factors. For s in p Z_p (also s in 2 Z_2 at p=2), put
$$
f_s(x)=x\exp(s\log_p x),\quad f_s(0)=0,\qquad
x\oplus_s y=f_s^{-1}(f_s(x)+f_s(y)).
$$
The exponential converges in the stated principal-unit domain. The exponent 1+s is a unit. Inverse and composition are given by reciprocal and multiplication of these exponents, respectively. Thus f_s is multiplicative, fixes 0,1,p and the local roots of unity, and is invertible. It is an isometry: for unequal valuations, or equal valuations but distinct torsion factors modulo the principal-unit subgroup, the distance is preserved by the same valuation/leading-residue or sign test. For a ratio in the principal-unit subgroup, v_p(1-u^(1+s))=v_p(log u)=v_p(1-u) by the isometric log and exponential there. At 2 opposite signs with equal valuation have difference of normalized units of valuation 1. This covers all pairs. Transport gives a complete field with unchanged multiplication, distinguished zero and identity and unchanged metric.

The marking is essential. For a fixed underlying multiplicative isometric set M, consider ring structures on M with that identification, and arrows that induce the identity of M. Distinct transported additions are distinct marked points. Indeed if f_t f_s^(-1) were additive, it would be a continuous unital field automorphism of Q_p, hence identity on dense Q and on Q_p; the principal-unit exponent would be 1. Dropping the identity marking, all these fields are isomorphic by f_t^(-1) f_s, with strictly composable transition maps. In particular no nontrivial ordinary central path cocycle follows merely from these isomorphisms. Fixing every rational number as an underlying marked element forces a continuous map to be identity. This is a relative test model, not an unmarked moduli construction.

The full Scholze monoid axioms include divisibility, compatible cyclotomic labels, a geometric smoothness condition and disk conditions; Q_p lacks divisibility and the full cyclotomic labels. A point of the elementary marked model is not thereby a point of the Gestalt Mon. Nor is the obvious scalar power operation on an algebraically closed extension automatically cyclotomic-compatible: extending the principal-unit exponent 1+s to p-power roots of unity while fixing each of them requires s divisible by p^n for all n, hence s=0. This rules out that literal power extension, not all multiplicative isometries of a larger field.

## RA2. Infinitesimal and finite defect, exact odd and dyadic laws

For a+b=c nonzero, differentiating the actual analytic family in s at 0 gives
$$
D_p(a,b,c)=a\log_p a+b\log_p b-c\log_p c.
$$
This follows by differentiating f_s(a \oplus_s b)=f_s(a)+f_s(b), using (d/ds)f_s(x) at 0=x log_p x and the identity at s=0. Zero entries can be assigned g(0)=0 for the coboundary formula below. Define the finite discrepancy E_s=f_s(a)+f_s(b)-f_s(c). It has the same absolute value as (a \oplus_s b)-c because f_s is isometric. For a primitive positive triple and p|abc, reduce to a signed relation A+B=C with A divisible by p and B,C units, using f_s(-1)=-1 and log_p(-1)=0. Thus v_p(E_s) and v_p(D_p) are unchanged. Write u=A/B, d=v_p(u)=v_p(abc). The discrepancy divided by the unit f_s(B) is
$$
u(\exp(s\log_p u)-1)-(1+u)(\exp(s\log_p(1+u))-1).
$$
For odd p, or for p=2 and d>=2, the logarithm of 1+u has valuation exactly d, while log_p(u) has valuation at least 1 (at least 2 for p=2). For any s!=0 in the indicated parameter domain the first term has strictly larger valuation than the second. Hence
$$
v_p(E_s)=v_p(s)+d,\qquad v_p(D_p)=d .
$$
The derivative statement also follows from taking s->0: E_s/s is always in the closed sphere of valuation d.

**Exact shallow dyadic case.** If p=2 and d=1, put u=2w, w in Z_2^times, and r=v_2(1+w). For w=-1 use r=infinity. Then for s!=0 in 2 Z_2,
$$
v_2(E_s)=v_2(s)+2r,\qquad v_2(D_2)=2r .
$$
When w=-1 the discrepancy is identically zero. If w=1 mod 4, r=1, the signed principal part of 1+2w is -(1+2w), and its difference from 1 is -2(1+w), of valuation 2. Thus the log valuation argument again applies: the first term has valuation at least v_2(s)+3 and the second exactly v_2(s)+2. If w=-1 mod 4, write v=1+w, v_2(v)=r>=2. The normalized discrepancy is exactly
$$
1-2(1-v)^{1+s}+(1-2v)^{1+s}
=\sum_{n>=2}(2^n-2)(-v)^n {1+s\choose n}.
$$
The leading term is s(1+s)v². For n>=3 the binomial numerator includes s, so the nth term has valuation at least v_2(s)+1+nr-v_2(n!), strictly above v_2(s)+2r by v_2(n!)<=n-1 and r>=2. This also proves convergence and the exact law; taking s->0 gives the derivative. The formulas include signed relations obtained by moving c to the other side. For the primitive family (2,2^m-1,2^m+1), m>=2, d=1 but r=m and the derivative has valuation 2m. Therefore the proposed uniform division by the locally divisible integer is false at shallow 2, by an unbounded discrepancy even with fixed contact depth. Do not equate this new dyadic defect with AP19's corrected Tate depth max(0,d-4).

## RA3. Relative differential, strict coherence and metric limitation

Write H(x)=x log_p x+(1-x)log_p(1-x), x=a/c. The identity D_p/c=H(x) holds by multiplicativity of log and a+b=c, even if x has negative valuation. For x!=0,1,
$$
H(1-x)=H(x),\qquad H(1/x)=-H(x)/x,\qquad
H'(x)=\log_p x-\log_p(1-x),\qquad dH'(x)=\frac{dx}{x(1-x)} .
$$
These are analytic identities on the p-adic domains of the logarithm, with log(-1)=0; the derivative is taken before rational specialization. They give a direct, exact relation to the logarithmic cotangent frame of AP16 and A77. They are not an identification with the higher relative Eisenstein primitive. In particular g(x)=x log_p x is multiplicatively Leibniz but not additive. The additive defect g(a)+g(b)-g(a+b) is a symmetric ordinary additive coboundary satisfying the associativity cocycle by cancellation. It is not a nonzero central extension of the ordinary additive group. The nonabelian relative path data from A must be retained separately or realized in a new category.

Also, |a \oplus_s b|_p=|f_s(a)+f_s(b)|_p=|a+b|_p since f_s is an isometry fixing -1. In particular the distances to 0,1 and infinity in the multiplicative projective chart already record the local contacts. They do not change under these transported additions. The novelty of D_p is a marked comparison of actual additive values, not the discovery of a new contact-depth invariant from a metric that lacks that depth. A uniform local depth division and the displayed strict cocycle cannot give a global independent lower bound. On R an ordinary Euclidean isometry fixing 0 and 1 is identity, and on C it is identity or conjugation, both additive. A nontrivial Archimedean realization cannot be obtained by this very same isometric transport. Scholze's norm-rescaling dynamics is a different operation.

## RA4. Exact normalization of the Smirnov degree-one defect benchmark

Use Jarra, *On Smirnov's approach to the abc conjecture*, arXiv:2306.16637v3, §1, especially the definitions of degree, ramification index and arithmetic defect. In this specific benchmark use x=a/c with a<=b, h=log c and R=rad(abc). The map tau_x has degree h by the given positive valuation sum, including the Archimedean zero. Use the explicit selected target subset {0,1,infinity} appearing in Jarra's displayed conjecture. (There is a terminology ambiguity in the preceding 'degree-one' wording: the displayed degree phi(n) also gives phi(2)=1. We do not silently include [2], which would add finite primes of residue order two.) At finite points above the explicit selected subset the ramification index is d_p=v_p(abc) and their degrees are log p; the Archimedean point lies over 0 and has ramification index log(c/a) and degree 1. The sum of the **unnormalized** defects at these points is therefore
$$
\log(abc)-\log R+\log(c/a)-1
=2h+\log b-\log R-1.
$$
After division by h this equals 2+(h-log R)/h+O(1/h) because c/2<=b<c. This is an exact dictionary for the particular degree-one locus, including the Archimedean term; Jarra's congruence-space construction and Smirnov's conjectural arithmetic Hurwitz bound do not prove the desired estimate. The finite sum alone has a different normalization. Also, the higher-order residue points in Jarra's target are not all ordinary Legendre punctures, and the number-field different requires its own separate comparison.

## Verification and source scope

The standard-library script [check_relative_addition.py](check_relative_addition.py) checks exact finite integer-exponent examples of RA2 on primitive triples and the shallow dyadic family, plus CB23 pole-cost models. See CP-048 for counts and hashes. The analytic proofs above apply to arbitrary allowed p-adic parameters, not just integer powers. Neither these tests nor the elementary relative groupoid gives a categorical realization of Mon. The source-grounded constraints and next tasks are in [HANDOFF.md](HANDOFF.md).
