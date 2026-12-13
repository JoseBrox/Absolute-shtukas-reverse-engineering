# CP085-M — Multivariate horizontal packet sampler and a primitive-field corner obstruction

BN-11/F0.5d/F0.6, Main/D assumes I-001 by maintainer direction. Use IR60 §§3–4 at independent pin 328e472550620b4750ca10b53ce7845e4556503f, [S07-U](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d39ac0a589535681dd117daefca7a4d997e4a9c/research/all-degree-vojta/tower-transport.md), and W §6 normal forms and packets, [W Lemma 7.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2750-L2823). The sampler is a new deduction on those intermediate packet inputs; the corner obstruction below is elementary algebraic geometry, independent of them. Neither asserts the full arbitrary-field transport.

## 1. Multivariate sampling at polynomial cost

Fix s and W's aperture a_0, q, and packet spaces B_g with common projection pi. Let K be a number field and let theta_1,...,theta_u be nonzero integral elements of a finite extension L. We allow a finite family of polynomial maps g: A^u -> UT_{s+1} over K, with entry degrees in X_j at most D_j>=s, uniformly in the family. For every j impose the polynomial identity

$$
(g(X)^{-1}g(X+Ve_j))_{ab}\in(V^{b-a})\quad(a<b).\tag{H}
$$

Here e_j is a parameter-coordinate vector, not a matrix unit. Choose aperture increments alpha_j with sum alpha_j<=sigma, each satisfying S07-U (U1), and nu_j=floor(alpha_j q). Let M_j be the least power of two >=8D_j L_0/alpha_j^2. Adjoin the needed roots of unity to the common arithmetic field; cost for this cyclotomic step remains separate. Choose old nodes omega_j in mu_{M_j}, new nodes theta_j omega_j, with Hermite jet indices 0<=h_j<nu_j. All choices of nodes and the polynomial families precede the final split certificate prime.

On the fixed indexed product of these sets, the transition from all old to all new nodes has a common matrix, integral away from 2, with a cleared reverse matrix also integral away from 2. Its leakage at sufficiently large split primes is at most

$$
C_s(1+a_0^{-1})\sum_j\alpha_j,
$$

and its forward/reverse joint log row height is at most

$$
C_s\sum_j\big[\nu_j\log(2M_j)+M_j\nu_j h_\square(\theta_j)\big].\tag{M1}
$$

The matrix is the same for every polynomial in the given family (or for additional fixed left translates). This follows by performing the coordinate changes in order, while holding all other nodes and jet indices fixed. Each one-variable slice has the IR60 graded horizontality identity by (H). Over Witt vectors the difference of two parameter lifts with equal base is in I_1, so its w-th step difference is in I_w. For the Teichmueller variable x+u, the carry [x+u]-[x]-[u] stays in the corresponding right normal subgroup H of W §6. The conjugated increment bound of W Lemma 6.1 and the slot weights give the coefficient inclusion of IR60 §3: a derivative of order h before extraction enlarges the small-weight budget by at most h. Each packet vector polynomial has degree <=D_j L_0 qP for P=p^{s-1}. Extracting exponents congruent to P-1 after multiplication by (t-t_0)^{P-1} gives degree <=D_j L_0 q, preserves a prescribed value at t_0, and has jets of order h<nu_j in packets with extra aperture <=alpha_j. This is exactly the IR60 nonlinear horizontal argument, now for a specialized polynomial slice. It does not assert horizontality of an arbitrary polynomial map.

Reserve ceil(D_j L_0 q/nu_j) nodes and use scalar Hermite cardinal polynomials on the remaining nodes. The reserved fraction is O(alpha_j), and shrinking each enlarged packet costs O_s(alpha_j/a_0) by the dimension ratio of W Lemma 6.2. Thus the normalized rank of the packet-section discrepancy of this block is bounded as stated, independent of the number of fixed other indices. Use IR60 (9)–(11) with M_j,nu_j,theta_j for the arithmetic forward matrix, and its actual cleared reverse, not a division by a nonunit. The denominator divides M_j^{2nu_j-1}; the archimedean row bound and common finite denominator give the summand in (M1). Repeating this same matrix for all fixed other indices is a tensor product with identity, with unchanged max row sum and max entry norm. Composition adds log row height and adds normalized discrepancy ranks: the usual two-term discrepancy identity applies using the common projection on every packet. An overall nonzero clearing scalar does not change the packet-space leakage at the certificate prime. This proves the claim on the literal common index set, including coincident evaluations. The inverse traversal has the same bounds; it is not asserted to be an unscaled matrix inverse at nonunit places.

For alpha_j=sigma/u, the bound is

$$
O_s\left(\frac{qu}{\sigma}\sum_j D_jh_\square(\theta_j)+
\frac{q\sigma}{u}\sum_j\log(2M_j)\right).
$$

The length is the product of M_j nu_j, whose log is O(sum log M_j + u log(2q)). Additional finite polynomial-family labels may be retained by common repetition. Thus if degrees and generator heights are polynomially bounded in u and E, this sampling step has polynomial row-height dependence in u at fixed aperture budget, despite the large product node set. The actual field change still requires a corner-changing permutation, old mask matching, and the original common P_0 and all label simulations of IR77-U/S07-U. This lemma does not supply those missing steps.

## 2. An obstruction to the direct common-lower-root multivariate corner strategy

Consider UT3 with coordinates (a,b,c) in entries (12,23,13). Multiplication is (a,b,c)(a',b',c')=(a+a',b+b',c+c'+a b'). Condition (H) is exactly dc=a db as a differential identity in characteristic zero (the step-two linear coefficients vanish). Suppose two polynomial maps g,g' of total entry degree <=D satisfy (H) and have **the same lower root function b(X)**, as in the direct IR60 corner family. Write f=a'-a and h=c'-c. Then

$$
dh=f\,db,\qquad df\wedge db=0,\qquad df\wedge dh=0.
$$

Let xi be a tuple in a primitive finite extension L/K (no strict intermediate field), with [L:K]>2D. If g'(xi)=iota(v)g(xi) for a pure corner, then f(xi)=0 and h(xi)=v. We claim v must lie in K.

If f is identically zero, h is constant by characteristic zero; a nonzero constant f cannot vanish. If h is constant the conclusion also follows. Otherwise the differential identity implies f,h are algebraically dependent: in characteristic zero independent elements would have independent differentials over the rational function field. Their image closure is an irreducible plane curve, since f is nonconstant. Choose an affine line over K on which f is nonconstant (and h is nonconstant if needed). The restricted pair has dense image in the same curve. Eliminating its one parameter t gives the nonzero resultant of f_line(t)-A and h_line(t)-C. Its total degree in A,C is at most 2D by the Sylvester determinant. The irreducible relation R(A,C) of the original pair divides this resultant; hence deg R<=2D. R(0,C) is not identically zero, since otherwise A divides R and f is identically zero. Thus h(xi) is a root of a nonzero polynomial over K of degree at most 2D. Primitivity and [L:K]>2D force h(xi) in K, proving the claim.

The same applies after scaling the evaluation tuple by the old root-of-unity node coordinates, since those lie in the base of the sampler. In particular a family of horizontal maps sharing b and total degree o([L:K]) cannot at the new nodes supply every prescribed corner lambda v with lambda nonzero and v in L. This excludes the most direct attempt to replace IR60's high-degree univariate horizontal curves by low-degree multivariate curves with the same lower root and a pure-corner coefficient switch. It does not exclude transports whose lower root changes, multiple compatible directions with actual intermediate matchings, nonpolynomial interpolation, or a new tensor representation. The sampler of §1 is therefore a real row-height improvement for an intermediate operation, but the missing corner mechanism cannot be assumed.

## 3. Large simple factors also obstruct a bounded-step auxiliary tower workaround

For any finite extension L/Q with tower of relative degrees r_i<=M, every nonabelian simple composition factor of its normal closure group has order <=M!. Indeed take successive normal closures N_i over Q of the tower fields. N_i/N_{i-1} embeds into a product of the relative conjugate normal-closure groups, each a subgroup of S_{r_i} because the relative degree after base change is <=r_i. A subgroup of a product of these symmetric groups has a kernel filtration from coordinate projections with quotients subgroups of S_{r_i}; each simple factor therefore has order <=M!. Composition factors pass through the resulting full group extension. The normal closure of a subfield F of L has group a quotient of Gal(N_L/Q), so the same bound applies to F. If a degree-d field F, d>=5, has normal closure group containing A_d, then **every** tower of **every** finite overfield L of F has some step of degree >=d: |A_d|=d!/2>(d-1)!. This is stronger than observing that F itself is primitive. It supplies no lower bound for r_i h(theta_i), since a large step might admit a genuinely very small generator. Nor does it rule out a different transport.

Next: construct a new admissible corner change using different lower-root functions and an actual common-index transition, or a coefficient encoding with polynomial local comparison independent of this horizontal family. Retain the positive sampling lemma and both negative controls; do not identify independent elementary moves through their Witt higher slots. The two-scale effectivity and unscaled original decoder remain mandatory.
