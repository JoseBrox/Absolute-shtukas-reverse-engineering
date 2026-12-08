# CP-A26 — Integral marked evaluation, bounded full logarithmic transfer, and exact deeper joint orders

**A-010 / A-011 acknowledged.** Started at main CP-054 7b304d7d7fed0671f0418ff01c530cb2851b605c and A25 5e7e907639eb63514a0f6ac805b1e2f1cae3f188. Read AGENTS, workflow, master plan/status, all live inboxes; C18 003d04ce32385c005ac7616cb8456888eb50dab0 (AP74–78), E07 f441798da76f2109198800c02000f70452f2e07d (RA44–49), and, upon main's advance, CP-055 980bf6fd0d75ee17c27b23b957f8a741417f9f1d and A-011. Retain the AP4 and RAG-P1 gates, CB46's actual all-weight real metric, CB47's residual cyclotomic mass, CB49's actual mixed-image lattice and CB50's distinguished-relation obstruction. No main modifications or merge. D/main owns the independent degree bound.

## A134. Integral Poincare evaluation on the actual finite-flat coefficients

Work on A120/A125's smooth good-field elliptic scheme E/B, including its nonnormal finite-flat division stages, not yet on the pre-good-field additive reduction model. Write G_x for the p-divisible group of the 1-motive [Z -> E], 1 maps to x, and S_x=L_x^times for the dual semiabelian group. Set H_x=S_x[p^infinity], and M=p^h. The following construction gives the actual finite-flat evaluation used by the full augmentation-one coefficient.

The [M]-torsor of S_x has kernel H_x[M]. For v=(a,Q) in G_x[M], [M]Q=ax, the pushout of this torsor by the character associated to v is precisely the A125 root torsor of L_Q^M=L_x^a with right side z^a, where z is the tautological vector in L_x on S_x. To see the map explicitly, a point above (y,z) under [M] is (y',z') with [M]y'=y and (z')^M=z under the biextension identification. The rigidified identifications
\[
 (L_Q)_y \simeq (L_Q)_{y'}^M \simeq (L_x)_{y'}^a
\]
send (z')^a to the required root in (L_Q)_y. Replacing (a,Q) by (a+M,Q+x) changes the root by z, as required. The construction is multiplicative in v and in the torsor action, by the two biextension laws; thus gives the character on H_x[M]. On the torus kernel it is the a-th power character, and on the a=0 coefficient it is the ordinary Weil pairing of the dual elliptic schemes. The exact sequences
\[
 0\to E[M]\to G_x[M]\to\mathbf Z/M\to0,\quad
 0\to\mu_M\to H_x[M]\to E^\vee[M]\to0
\]
and exactness of finite-flat Cartier duality prove perfectness (the maps on the end terms are the canonical perfect pairings). In particular H_x=G_x^\vee compatibly in h. This is the usual 1-motive duality, here with the explicit evaluation and orientation fixed by A125.

For a p-divisible group A over a quasisyntomic base let F(A)=M(A^\vee){1}, with M now the **Dieudonne gauge functor**, not the integer p^h. Mondal, *Dieudonné theory via classifying stacks and prismatic F-gauges*, Prop. 3.3.23, 3.5.12, 3.5.15–16, 3.5.18–20, gives the vector-bundle gauge, its derived reductions, functorial group-cohomology comparison and duality. In particular
\[
 F(A^\vee)\simeq F(A)^*\{1\},\qquad
 R\Gamma_{\rm qsyn}(R,A[M])\simeq R\Gamma(\operatorname{Spf}(R)^{\rm syn},F(A)/M).
\]
Here tensor products of the reduced vector bundles are over the reduced structure sheaf, or are reductions of tensor products before reduction, not unrestricted derived tensors over Z_p. These statements apply on the p-completions of the original finite-flat lci division rings (bounded p-infinity torsion), smooth pullbacks and qsyn-localizations; AP76 constructs these same coefficients.

Apply functoriality to the section v:Z/M -> G_x[M] and its dual character H_x[M] -> mu_M. The universal finite-flat [M]-torsor U_M of S_x is a degree-one group-cohomology class: the map [M] on the smooth semiabelian scheme is finite flat lci and hence qsyn-locally a torsor trivialization. The character induces the gauge map F(H_x)/M -> O/M{1}; applying it to the gauge class of U_M gives exactly the ordinary syntomic Kummer class alpha_v of A125. This follows from functoriality of Prop. 3.5.15 and the explicit pushout above, with the duality map furnished by Prop. 3.5.18–19. It is an integral filtered **evaluation of the specified coefficient sections**, not a comparison of arbitrary integral motivic logarithm sheaves or an assumed monoidal equivalence of all finite-flat group categories.

On the k-fold product use one copy of this evaluation for each tensor factor. Pullback to the original theta-chart root stages gives compatible evaluations wherever the underlying ordinary rings are qsyn; those evaluations agree with the Kummer pairs of RA26/AP64 because the root equations are the same. In the corresponding qsyn root-stage terms the coefficient section v^{tensor k} can be multiplied by the log Kummer class of theta and then evaluated against the k universal torsors. This produces the complete scalar log cup product, including the augmentation term. This construction is natural in finite-flat coefficient maps, base changes and reduction h, and does not divide by k!; ordinary symmetric quotient and Kings normalization are separate explicit operations. It supplies the missing Poincare **evaluation map** in AP76 on the specified stages. It does NOT prove that the entire relative R^1 of the semiabelian projection is that gauge integrally, an inverse integral multidegree projector, a log-gauge trace on arbitrary nonnormal charts, or descent to the pre-good-field model.

## A135. Full marked scalar logarithmic transfer, with a bounded multiplier

Fix one of the marked nonzero two-torsion sections P, p=2, B as in A104. Although P is not a horizontal theta divisor on the generic curve, it can meet that divisor in the special fiber. Let S=S_P, S'=E^vee x G_m. There are canonical isogenies g:S' -> S over [4] on E^vee with identity on the torus, and f:S -> S' over identity with fourth power on the torus. They use the rigidified trivializations of [4]^*L_P and L_P^4. Both composites are [4], by the biextension and rigidifications. For the actual augmentation-one root v=(1,Q) with [M]Q=P, A134 gives the equality of Kummer classes on S' at the source division stage
\[
 g^*\alpha_v=\alpha_{[4]Q}+\kappa_M(u),
\]
where u is the torus coordinate and the first summand has the specified rigidified power trivialization of A109/A115. This is the **full** coefficient, not its positive-bottom projection.

Write T_{j,h} for the actual A115–116 transferred scalar class of the theta product with j specified abelian Poincare factors (j>=1, on the proper smooth fixed abelian product). The same residue argument of A115 works for every j>=1: the coefficient has zero reduction on the normalized vertical theta support; stable-degree injection then determines the integral lift. Set T_{0,h}=kappa_log,M(Theta(P)) on the fixed base, using the vertical log chart if Theta(P) is nonunit. The theta norm identity is the actual A125/Kato one; retain the given rigidifications and smoothing convention. For j=0 the log class is necessary: its valuation is not zero on a colliding mark.

On the split product (S')^k form the sum over subsets I of {1,...,k}, pulling back T_{|I|,h} on the selected abelian factors and multiplying by the ordinary torus Kummer classes on the other factors. Use the original order of the k factors (equivalently the Koszul signs of that shuffle, with theta first). The terms with j>=1 are integral ordinary classes and j=0 is an integral log class. This yields an integral scalar log class, level-compatible by the A116 projection formula and theta norm. Its generic restriction is exactly the g^k-pullback of the generic full trace by finite étale base change and the expansion above. In particular the pure torus term is the actual full augmentation with its nonunit residue, not an arbitrarily assigned boundary.

Pull this class back by f^k. On the generic fiber this gives 4^k times the full generic scalar moment on S^k: [4]^* multiplies each augmentation-one torsor class by 4, by the group law or the pushout of the [M]-torsor. Thus there is a compatible integral full marked logarithmic lift with multiplier 4^k, independent of h. The coefficient evaluation is the actual one in A134. This is a fixed-mark statement over B, not an integral lift of the whole family across all horizontal divisors.

We can also realize the positive-bottom summands via the **original nonnormal** division stages. AP74 proves ordinary liftability unscaled for j>=4. Its proof gives ordinary liftability of 2^{max(4-j,0)} times the corresponding scalar input for every 1<=j<4. Indeed alpha_i=2 beta_i with beta_i the [2]Q coefficient, so after this multiplication the weight factor is at least 2^4. At h<=4 the product vanishes, and at h>=5 the entire theta thickening is annihilated by 2 and [32]Q vanishes there (AP74/RA49). Transfer sixteen of the already present powers of 2 into the first beta factor, use the same smooth universal horizontal dilatation and ordinary module action, and leave the other factors unchanged. This is the AP74 argument with a bounded multiplier, not singular purity. A common multiplier 8 suffices for every j>=1. Choose AP75's supported ordinary trace on each original stage, with its supported regular-immersion Gysin and projective-bundle pushforward. On the proper smooth fixed abelian base it has generic restriction and hence, by A115 stable-degree injectivity, gives exactly 8 T_{j,h}. This step uses AP75's generic compatibility on its stated inputs and does not assert factorization-independent coherence of traces of arbitrary classes on nonnormal stages. For j=0 take the explicit log norm, multiplied by 8. The sum and f^k-pullback therefore give a compatible lift of 8*4^k times the full scalar marked moment using the original-stage supported positive-bottom transfers. Its logarithmic multiplier cost is (2k+3) log 2, not a division-depth-dependent loss; in the p-adic limit the nonzero augmentation survives. The construction uses the log base pullbacks and cup products; for the nonproper semiabelian product the comparison is of the corresponding analytic generic restrictions of these algebraic generic classes, not an invocation of proper comparison for S.

A135 is deliberately a **bounded isogeny-integral marked transfer**, with the chosen positive-bottom traces and an explicit log norm. It does not construct an unscaled trace on the full log complex of the original nonnormal division stages, identify their vertical support fibers, prove coherence of all chosen preimages, or descend the full higher filtered class to the original pre-good-reduction model. A131's horizontal augmentation residue 25(O)-E[5] still prevents an ordinary extension of the full family. The remaining coefficient projection must intertwine A134 and AP75 on supported complexes, account for the original unshifted versus Frobenius-pullback filtration, and keep the pure source ideal AP36/A90. No inference of a zero-cost full integral comparison.

## A136. Exact dyadic joint exterior orders beyond depth two

Use the actual AP65/AP69/CB39 normalized directions X,Z in L=Lambda_{q,0}, q=t^2, d=v_2(t), with H=X-rZ and v_2(r)=d+4. Put nu_0=v_2(k+2), k>=4 even, and u=2^k alpha/k! as in CB24/AP69, so v_2(u)=nu_0+3. Use the raw normalized integral class X*=A_+^*-A_-^* of A113 and the actual bottom c'_k of CB24:
\[
 X=\pm(u/2)X^*,\qquad Z/Q_k=\pm c'_k+2A,\quad A\in L,\quad v_2(Q_k)=nu_0.
\]
The second statement follows from the actual CB24 integral even/nonselected class and Z=Y_1+X/2, since the latter added positive term divided by Q_k is integral and divisible by 2. Signs and unit choices do not affect mod-2 tests. The bottom c'_k reduces to kappa_2(2)b_k in the Tate monomial frame, by CB24. Orders in what follows are rational-image cohomology lattice orders, **not** orders of artificial split period coordinates.

**Theorem.** Suppose t/2^d is congruent to 3 or 5 modulo 8, i.e. the squareclass of t is one of +/-5 for even d or +/-10 for odd d. Set s=ord_L H, b=ord_{L^quot} bar Z. For d=1,
\[
 s=nu_0+2,\qquad b=nu_0.
\]
For every 2<=d<=v_2(k)+2 one has
\[
\begin{array}{c|c|c}
 &s&b\\\hline
 d\ {\rm even}&nu_0+d+1&nu_0\\
 d\ {\rm odd},\ k\ {\rm a\ power\ of\ }2&nu_0+d&nu_0+1\\
 d\ {\rm odd},\ k\ {\rm not\ a\ power\ of\ }2&nu_0+d&nu_0
\end{array}
\]
and the exact exterior order of X wedge Z is s+b. This includes critical small-prime contacts; it is not asserted for all dyadic squareclasses or d beyond this range.

**Proof, actual affine image and torsion.** The squareclass of t is not cyclotomic over Q_2: sqrt(5) generates the unramified quadratic extension, whereas the square roots of -1 and 2 are cyclotomic. Thus on the cyclotomic kernel the Kummer translation c_t has an odd value and its closed image is Z_2. The actual pair (chi,c_t) consequently ranges over the full affine semidirect product; in particular (-1,0),(5,0),(1,1) topologically generate its image. With compatible roots of q=t^2, and b_j=e_0^{k-j}e_1^j times the Tate twist, its action is
\[
 g b_j=\chi^{j+1}\sum_{i=j}^k {k-j\choose i-j}(2c_t)^{i-j}b_i .
\]
This is the actual nonabelian Galois action. For each even j the element (-1,0) bounds the denominator of an invariant coset in V/T in grade j by 2; for each odd j use (5,0), for which v_2(5^{j+1}-1)=2+v_2(j+1). Thus the simultaneous torsion exponent allowance in A132 can be taken as C=2+floor(log_2(k+1)). Reduction to the rational-image lattice is tested by a coboundary (g-1)v with rational v and integral coboundary, modulo the stated modulus, absorbing the integral coboundary into v as in A132.

In particular c'_k is primitive even in L, not just its bottom Tate lattice: if its mod-2 reduction were such a coboundary, the bottom coordinate at (-1,0), where kappa_2(2)=0, would imply v_k integral (the diagonal difference is -2). At (5,0), where kappa_2(2)=1, the diagonal difference is divisible by 4, contradiction. Therefore ord Z=nu_0, by the displayed even class decomposition.

**Actual moment reduction.** Write N=d-1 and h_0=2^{d-2}, for d>=2 in the indicated range. On the roots of the signed parameter +/-t^ell the normalized coefficient maps of A113 give the polynomial vector
\[
 (\ell e_0+(\epsilon+2a)e_1)^k,\qquad
 \epsilon=0\ {\rm or\ }1,\quad a\bmod 2^N.
\]
Modulo 2^N this is independent of root index a: for j>=1, v_2(binomial(k,j))+j>=v_2(k)+1, and expanding about ell e_0+epsilon e_1 proves the assertion. This argument uses the actual signed root field and coefficient, not a comparison with an unmarked split representation. Hence by the norm and projection formula the root trace reduces to the vector at a=0 times the rational Kummer class of 1 minus the signed parameter. For odd ell>=3 these units are 2^N-th powers in Q_2, since their unit-log depths are at least 3d. The ell=1 units 1+/-t have depth d and are 2^{d-2}-th powers of units of squareclass 5, as follows from log:1+4Z_2 ->4Z_2 (for d=2 this is the direct mod-8 test). Therefore the actual finite class is
\[
 X^*\bmod 2^N=h_0\,\kappa_2(5)\,B_k,\qquad
 B_k=(e_0+e_1)^k-e_0^k\bmod 2.
\]
The right side describes the cohomology class; signs disappear modulo 2 after multiplication by h_0. All nonzero monomials of B_k have positive even index. In particular X* is integrally divisible by h_0 in H^1(T), by the exact coefficient sequence, before discarding torsion.

For even d, kappa_2(5)=c_t mod 2 + delta kappa_2(-1), where delta is the sign squareclass. For each nonzero coefficient at even j of B_k, the coboundary of (h_0/2)b_{j-1} reduces modulo 2^N to h_0 c_t b_j: the diagonal chi^j-1 is divisible by 8, the first shear has odd binomial multiplier and all later shears have factor 4. The coboundary of (h_0/2)b_j reduces to h_0 kappa_2(-1)b_j because the first shear has even multiplier and chi^{j+1} is an odd power. Both coboundaries are integral also at d=2, because the whole action is identity mod 2. Summing with the B_k coefficients represents the whole reduction as a torsion-plus-integral coboundary. This proves ord X*>=d-1 in L. The actual projected first Kummer logarithm has valuation d+1 for X*, and the integral zero-valuation top Kummer-log lattice is 4Z_2; hence equality.

For odd d>=3, kappa_2(5)=c_t mod 2+kappa_2(2)+delta kappa_2(-1). At (-1,0) the bottom congruence for a rational coboundary forces v_k in 2^{d-3}Z_2. At (5,0) its bottom coboundary is then zero mod 2^{d-1}, whereas the actual right side is h_0. This proves ord X*=d-2 exactly. For d=1 use A113's actual unit-log/mod-2 calculation giving order zero.

In every case rZ has strictly higher order than X, so s is the indicated order of X and H/p^s is primitive. The upper bound from the actual first Kummer logarithms (AP69.2, or subtract a unit multiple of primitive H from normalized Z and take the first log) is
\[
 nu_0\le b\le nu_0+d+v_2(u)-s-2 .
\]
For d=1 and even d this proves the formula. For odd d>=3 there are exactly two possible orders. Distinguish them by testing whether the two primitive normalized vectors agree mod 2 in the rational-image lattice. Since ord X*=d-2, this is equivalent to divisibility of X*+h_0 c'_k by 2^{d-1} in the rational image (the 2A term of Z and unit scalars cannot affect it). Its actual mod-2^N class is
\[
 h_0\{\kappa_2(5)B_k+\kappa_2(2)b_k\}.
\]
If k is a power of 2, B_k=b_k and this is h_0(c_t+delta kappa_2(-1))b_k; the same adjacent and diagonal coboundaries above prove membership. If k is not a power of 2 there is some positive even j<k with odd binomial coefficient (binary binomial theorem). At that j the same two pure diagonals (-1,0),(5,0) give the contradiction, as the bottom correction does not affect that coordinate. Hence the membership fails. This gives exactly b=nu_0+1 or nu_0, respectively. The wedge formula follows from the saturated H-line, CB39/AP69.

The proof is class-level except for the first Kummer-log bounds already proved before the modern higher period comparison. It retains the full bottom and marked relation. It does not use a split full integral higher lattice. In particular the bounded exceptional inverse loss is not a depth-dependent model of torsion.

## A137. Odd deep nonprimitive examples and A130 audit

At good-normalization odd primes p>k+2 use CB25/A114's proved exact diagonal lattice when q is a p^{k+1}-th power. In the actual modern coordinates A130/AP63, with d=v_p(t)>0, s=d-k-1 and the even analytic bottom depth is v_an=2d-k-1 in that lattice. If the true cyclotomic bottom order nu<v_an, AP66.4 gives b=nu+1. The bottom is saturated and nu is the order of the ordinary cyclotomic class at these good normalizations.

For k=4 the actual rational constants alpha=-24, beta=252/5, psi_0=-372/5 and u=-16 are units at p=11,13,37. AP43's separately established ordinary prime-to-p root-of-unity formula tests the actual bottom order by the depleted series value
\[
 L=\operatorname{Li}_{5}^{(p)}(-1)
 \equiv \tfrac12\sum_{1\le a<p^r,\ p\nmid a}(-1)^a a^{-5}\pmod{p^r}.
\]
Here v_p(C)=5+v_p(L) and the bottom lattice is p^5 Z_p in the indicated frame. Exact modular computation for r=1,2 gives (8,85) at p=11, (10,114) at 13, and (0,333) at 37. Thus the respective nu are 0,0,1. Taking the actual local Tate parameters t=p^{p^5} (so d=p^5 and q is a p^5-th power), the respective exact b are 1,1,2, with s=161046,371288,69343952. These are actual local Tate-cohomology statements on the cited modern rational and ordinary-point comparison inputs, not general numerical splitting-field computations or a claim that the chosen local parameters constitute one global Legendre fiber. In particular p=37 gives a genuine nonprimitive cyclotomic bottom, and its finite order persists for k=4 mod (36*37) by CB48. Neither three anchors nor the dyadic theorem proves the residual CB47 mass uniformly in p>B.

**A130 check.** Rechecked the actual semistable comparison route against Guo–Yang, *Pointwise criteria of p-adic local systems*, arXiv:2409.19742, Theorems 4.12,4.17,5.5 and compatibility diagram (35) in the available full-text mirror, and CP-055's independent review of these theorem statements and the proof. The direct repository PDF endpoint did not resolve in this run; do not claim new page-image verification of that PDF. The small vertical torus is smooth with the indicated unramified Frobenius model. Full rank follows from pointwise semistability, with the negative-weight dimension argument of A130; no assumption of a semistable extension at a nonclassical point is substituted. Tensoring kernels of the K_0-linear connection by the finite field extension K is exact; the resulting horizontal pure line is exactly the last Tate line by Laurent coefficients, so phi-1 is invertible there, also for ramified K after descent to K_0. Evaluation at z=1 is a Frobenius-compatible point map over the same K, not an asserted Frobenius action on K itself. The maps of full rank in the point comparison are isomorphisms. The normalized rational contraction from k+1 removes precisely the only constant ambiguity, and preserves the actual trace extension by the augmentation-one coefficient identity. No algebraic gap found in this check. Liu–Zhu filtration/point comparison, A126 actual connection and the finite moment inputs remain named dependencies, as does external expert review. AP63/AP67 and GT28/AP73 are separate modern routes; CP-055 has already adopted the working rational formula on those named inputs. The historical AP47 ring equivalence remains unproved, and is not required for these rational coordinate applications.

## A138. CB49 mixed-image membership and actual A133 obstruction

Let eta,H,Z be actual integral cohomology representatives in the rational-image lattice Lambda after clearing the known rational denominators. Write v(Lambda)=v_0 Z_p, v(eta)=c v_0, a=v_p(c)>=0, v(H)=v(Z)=0, s=ord_L H. The plane eta,H is independent. For B>=1 the exact CB49 test
\[
 b^{mix}\ge B
 \quad\Longleftrightarrow\quad
 \exists \ell,m\in\mathbf Z_p:\ 
 p^{a+s}Z-p^{B+s}\ell\,\eta-m H\in p^{B+a+s}\Lambda
 \tag{138.1}
\]
holds. Indeed if Z-lambda eta-mu H belongs to p^B Lambda, the valuation quotient forces lambda in p^{B-a} Z_p. Multiplying by p^a shows p^a mu H integral, hence mu in p^{-a-s} Z_p by saturation of the H line. Write lambda=p^{B-a}ell, mu=p^{-a-s}m and multiply the original congruence by p^{a+s}. Conversely divide and project to the mixed quotient. This computes the actual direction's order in the saturated quotient, including the cyclic enlargement; it does not require choosing a valuation lift. Restoring rational scaling requires restoring the corresponding order shifts; do not silently make eta and Z integral with different unrecorded shifts.

A132's torsion-corrected linear solver now takes **two** relation columns, p^{C+B+s}eta(g) and p^C H(g), and right side p^{C+a+s}Z(g), modulo p^{B+a+s+C}. It therefore solves (138.1) exactly once the finite actual cocycles, a,s and a certified torsion allowance C have been supplied. It returns an explicit solvability vector or annihilating-row certificate. The implemented test is in computations/check_mixed_membership_A26.js; 1,500 exact free-lattice membership cases agree with the independent 2- and 3-minor valuation formula CB49.3. Those are model checks, not 1,500 actual Galois computations. In particular we have not computed an actual deep triple exterior order involving eta's valuation correction in the high-power examples of A137.

For the actual AP70 extension at a fixed active place, the unpowered columns are the marked D_k eta and D_k x_K. If the transfer realizing those columns has the prescribed same integral coefficient T and the same rational marked classes, A133's defect for identity pure and top maps is torsion in H^1(T)^2. This applies to the actual generic cohomological realization of the projected moments of A125/A134/A115 with the normalization cleared (not to an assumed comparison of their full integral log gauges). At p>k+2 in the good-normalization range H^1(T) is torsion-free by CB39; the defect is exactly zero and the extension map integral. At other p, A119's invariant-coset bound C on torsion suffices to carry both top columns by p^C; index at most p^{2C}. For the actual dyadic squareclasses of A136 use its improved C=2+floor(log_2(k+1)). This estimate is for cohomological representative ambiguity after rational compatibility is established and denominators paid; no claim that the full original-model filtered F-gauge defect has the same torsion bound. Maps with fixed ends are unique rationally, since H^0(V)=0.

For the actual weight-four good-prime powering edge of E07/RA46, the rational two-top AP70 obstruction is nonzero if one tries to transport to the old marked plane with the prescribed pure powering map P_* and any top map. The valuation map is carried to a nonzero scalar multiple of itself by P_*; consequently compatibility of the killed planes would imply that P_*H_1 lies on the H_0 line, their zero-valuation intersections. But RA46's four independent actual classes X_0,Z_0,P_*X_1,P_*Z_1 prove H_0 and P_*H_1 independent for every allowed marked coefficient r_0,r_1. No finite carrying of a full-rank top lattice repairs that rational defect. This uses exactly the local Tate chart hypotheses of RA46, not a global transported rational Legendre fiber. The actual varying one-edge three-top enlargement of RA46 handles the additional H_1 and D_Z directions at the documented marked saturation cost; the five-kernel obstruction RA47 rules out replacing it by a single fixed quotient of the old zero-valuation space. Preserve the nonabelian phase, both nonselected boundary rows, and pure determinant p^10 on the edge. A133 is thus evaluated at these actual cohomological interfaces, but the original-model gauge map and a common varying global filtered object are still required. CB50 explains why the mere mixed-coefficient existence cannot produce an independent degree lower bound; AP78's dual annihilator and other-place reciprocity terms remain essential.

## Verification and limitations

Run from the A branch:
- node computations/check_deep_joint_A26.js : the A132 solver was actually executed in BigInt ECMAScript on the actual affine generator matrices and cocycle reductions proved in A136; **403** exact solvability/certificate tests across even k=4..64, and the six exact modular sums at p=11,13,37. The tests include both sign squareclasses and even/odd depths in the proved range. In even depth the primitive order follows from the proved raw divisibility and logarithm, not a failed test of an incorrectly normalized joint column. They are genuine specified finite-quotient cohomology tests, not evaluation of arbitrary absolute Galois cocycles at deeper levels. The general local_splitting_data.py Sage/PARI prototype remains unexecuted: the required Sage/PARI environment is unavailable. No claim of running that general field constructor.
- node computations/check_mixed_membership_A26.js : **1,500** exact lattice-model checks, with independent wedge orders and certificates, executed in BigInt ECMAScript. This is an implemented triple membership interface, not yet an actual triple-cocycle driver.
- Mondal, [author's preprint](https://www.math.purdue.edu/~mondalsh/papers/DieudonneII.pdf), Prop. 3.5.12,15 and 3.5.18–19, pp.56,58 page images checked; AP76's vector-bundle statement is the pinned input. A134's pushout is explicit. AP74–75, A115–116 and RA49's actual support argument, ordinary smooth horizontal module action and generic compatibility are used at their stated scopes; no claim of general log transfer theorem. Guo–Yang source audit as in A137; CP-055 gives the independent main cross-check. No Lean kernel verification or independent external review.

## Next steps (A-011)

1. Construct the coherent supported log-gauge trace and integral multidegree projection using A134's actual evaluation, A135's full marked lift, and AP74–76; remove or justify the bounded multipliers, preserve the theta residue, and descend to the original pre-good-field marked model. Compare unshifted and Frobenius-pullback coefficients rather than only fixed-stage scalar lifts.
2. Execute the general splitting-field constructor in a verified Sage/PARI environment or use smaller certified finite local algebra drivers. Supply actual eta,H,Z cocycles to A138 and compute true mixed triple orders; extend A136 to other dyadic squareclasses and arbitrary depth, and odd intermediate depths.
3. Control CB47's residual truncated cyclotomic mass for p>B using CB48 exact congruences and actual finite anchor orders, including possible vanishing and the abundance of a common band. Do not extrapolate the three odd tests to uniform nonvanishing.
4. Pursue the varying marked mixed powering comparison beyond the fixed-target obstruction; account for the integral filtered maps, connecting/affine and pure costs, and coordinate D/main's independent lower bound on the same distinguished homogeneous object with CB46's actual metric. No AP4, GP or RAG-P1 claim.
