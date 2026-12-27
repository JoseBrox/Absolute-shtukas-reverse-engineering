# CP-T07 — Explicit non-cut pressures, linear-precision marked costs, and true-real simultaneous comparison

**T-006 / F0.7b highest priority; F0.7a-R and G-Amp. Status: proved on the indicated arithmetic domains; independent review pending.** Start and last observed live main CP094 5424fb5f2cf12c26c53321631d9df8d22c049423; starting T 4f00ec085b2ba9b843d31b3e7d8278aee5a777bd. [Issue #39 scope claim](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/39#issuecomment-7703776981). No main edits, self-approval or merge.

This round advances the explicit, cost-sensitive part of the native spectrum, rather than merely the existence theorem of T27. We construct a family of arithmetic **non-cut monotones** (submultiplicative and subadditive; not asserted to be spectral homomorphisms), attaining the sharp unit-clearing Tate endpoint. A joint Newton/digit entropy inequality strictly improves the previous intermediate-cost upper bounds on an actual prime-power example. We also obtain scaled nonaligned linear-precision lifting, an exact finite-precision law for actual Cartesian evaluation marks, a simultaneous global real norm construction at the composite-order endpoint, and an integral boundary obstruction for the actual amplified canonical deck paths. No general ATG/ACH comparison theorem, conjectural arithmetic inequality, or independent original supported map is a premise.

Direct inputs:
- [T01](CP-T01-native-hopf-conductor-and-pressure.md), [T02](CP-T02-sharp-native-clearing-and-precision-correspondences.md), T05/T23–25, [T06/T26–30](CP-T06-cost-sensitive-native-spectrum-and-tate-endpoints.md), actual A268/CP086-G; [CP090-N](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5424fb5f2cf12c26c53321631d9df8d22c049423/research/intrinsic-comparison/conductor-restriction-pressure.md), CP093-N and [CP094-F/P/H](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5424fb5f2cf12c26c53321631d9df8d22c049423/research/intrinsic-comparison/finite-precision-spectrum-and-equivariance.md). Credit Main for N's evaluation Smith pressure, exact coarsening and finite-precision expansion/diagonal law.
- [S14-T](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5ac51cf7193fd4bda8b17b775436c104f609f792/research/intrinsic-comparison/CP-S14-low-clearing-tate-rate.md) for the exact shifted-root recurrence slope and coefficient-type entropy upper, sharp three-site endpoint and native auxiliary-grade cancellation. T29's all-color endpoint uses Lovasz–Sauermann at its previously checked hypotheses. T31 uses these actual arithmetic coefficient bounds and the proved endpoints, not a new external asymptotic theorem.
- [T18](CP-T04-true-marked-relative-and-adelic-convolution.md), T24, T9/T12 genuine precision quotient, actual mark and norm/cotangent operations. T33's valuation profiles are computed before coefficient truncation. No assumption of splitting the other actual Kummer-unit components.
- [S15-F](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b215a318a960ccddb11f73a1750be4255dea6800/research/intrinsic-comparison/CP-S15-native-precision-lifting-and-cancellations.md), independently developed this round and read on refresh: actual grade-subring coefficient descent even on nonflat truncated rings, internal grade correction, sharp residual scalar charge, and quantitative cancellation obstruction. Credit S15 for the stronger removal of the register on the H-supported domain. Our scaled lifting and pressure/marking laws are separate; T32 combines them with S15 on its actual domain.
- [T17/CP093-P](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5424fb5f2cf12c26c53321631d9df8d22c049423/research/intrinsic-comparison/derived-tensor-descent-and-integral-paths.md), C48/AP220, C49/AP221–223 and [C50/AP224–226](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9f27755f5d952b7c66e4b7881cf335d6250b277e/research/additive-period-geometry/148-original-high-unit-paths-and-finite-tensor-deck-descent.md). Credit C50 for the actual Kummer high-form tensor realization, independent high-unit classes and all-choice root path/deck obstructions. T35 proves an additional integral Bockstein detector of its specific deck tensor difference, using the actual integral coefficient triangle. Keep E37/CP094-P's all-sector absolute vanishing separate.

All new calculations below use elementary lattice operations, convexity, exact finite Newton interpolation, tensor/coefficient triangles and the pinned actual arithmetic objects. References to the prior external spectrum and all-color results retain their stated scopes.

## T31. Explicit lattice-pressure functionals on nonaligned arithmetic tensors

### T31.1. Definition and order properties

Fix a local fraction field K with its DVR O, normalized valuation v (in the actual p-adic application v(p)=1), s>=2 independent sites, and specified finite free lattices L_i in their generic spaces. The lattices may be the underlying actual native graded root lattices (forget only the grade restriction when proving a lower bound), not a choice of uncharged rational coordinates. All extensions in the following *numerical definition* are finite DVR extensions with the inherited normalization. They are used for an invariant bounding actual comparisons, not to assert the existence of maps over the original arithmetic coefficient.

For a nonzero tensor T and real \(\tau>0\), consider, over any such extension O', full fractional site lattices M_i in L_i[1/varpi] tensor K', satisfying
$$
T\in\bigotimes_i M_i .
$$
Write w_{ij} for the normalized signed Smith exponents of M_i relative to the actual extended L_i: in an integral unimodular basis M_i is spanned by scalar multiples of the basis vectors of valuations w_{ij}. Set
$$
 \mathcal P_\tau(T)=\inf_{O',\,M_i}
      \prod_{i=1}^s\left(\sum_j e^{-\tau w_{ij}}\right)^{1/s}.
 \tag{T31.1}
$$
Set \(\mathcal P_\tau(0)=0\). Equivalently minimize over actual integral bases and rational weights (real weights give the same infimum by approximating downward and choosing further finite ramification) such that each nonzero coefficient satisfies
$$
 \sum_i w_{i,j_i}\le v(T_{j_1,\ldots,j_s}).
 \tag{T31.2}
$$
The equivalence is the tensor product of the actual fractional lattices. Rational weights can be realized by a finite ramified extension, by adjoining a suitable root of a uniformizer of the field already chosen. No universal uniform bound on that extension is asserted. In the definition one may use the underlying DVR O=B of the actual Tate root chart; valuations are normalized by v(p)=1 also there.

**Theorem.** For nonzero T this is a finite positive function. It is monotone under every actual integral independent-site map, submultiplicative for sitewise tensor product, subadditive for matching block direct sum, and satisfies
$$
 \mathcal P_\tau(aT)=e^{-\tau v(a)/s}\mathcal P_\tau(T),\qquad
 \mathcal P_\tau(\Delta_r)=r .
 \tag{T31.3}
$$
There is a positive asymptotic regularization
$$
 \widehat{\mathcal P}_\tau(T)=
      \lim_{n\to\infty}\mathcal P_\tau(T^{\otimes n})^{1/n},
$$
with all the same order, scalar, diagonal and subadditivity/submultiplicativity properties. It need not be assumed multiplicative or additive on arbitrary tensors; we do **not** identify it with a semiring spectral point. Nevertheless it is an explicit non-cut cost-sensitive monotone for actual asymptotic comparisons.

Proof. Given integral factor maps f_i, take the image of each M_i. Relative to the target reference lattice its nonzero singular values (with absolute value e^{-v}) do not exceed the corresponding singular values of M_i in decreasing order, by the approximation-number property of Smith normal form (T23.2). For rank-deficient image add an integral complement with arbitrarily large positive weights. These lattices contain the image tensor in their product, and their pressures are at most the old pressure in the limit. This proves monotonicity including arbitrary nonaligned maps. Tensor products of fractional lattices realize the constraints for tensor products; the exponent multisets add pairwise, so pressures multiply. Take a common finite extension for the two choices. This proves submultiplicativity. To add two tensors in matching blocks, first balance each set of site sums by shifting all weights at each site by a constant with total sum zero. This preserves T31.2 and changes the sums to their geometric mean. Use rational approximations if necessary. Then their direct sum has at each site the sum of those two balanced numbers, proving subadditivity. Scalar multiplication changes one site's weights by v(a) and the reverse division changes them back, proving its exact scaling.

For a diagonal, the upper bound uses zero weights. For the lower, fix arbitrary admissible weights in bases, balanced as above. Write S for their common site pressure. On the n-th power retain at site i the span of basis words with weight at most zero. Its dimension is at most \(S^n\) by exponential counting. Every coefficient with none of its word factors in these low spaces has positive valuation by T31.2. Project to their free quotients and reduce modulo the maximal ideal. The residue diagonal must lie in the sum of those slice spaces. The diagonal slice-rank lower bound over every field is r^n (T4, N2, S14/T29): contracting a covector annihilating the first slice space with at least r^n-dim U_1 nonzero entries and inducting proves it. Thus r^n<=s S^n, hence r<=S. This proof works in the chosen extension; the bound is independent of it. For approximate balancing apply the inequality with arbitrarily small errors, then take the infimum. This proves T31.3. In particular P is positive on any nonzero tensor because a single actual nonzero coordinate can be extracted to a nonzero scalar unit-line tensor, and (T31.3) bounds P from below. This scalar contraction also gives an exponential lower bound on its powers, so the submultiplicative limit exists and is positive by the elementary Fekete lemma on logarithms. Monotonicity, scalar and diagonal laws pass to the limit. For subadditivity of the regularization, given a number strictly above each regularized value, submultiplicativity gives a constant C with \(P(T^n)\le C a^n\) for all n (choose one block length, handle the remainder). Expand the matching block direct sum power and use subadditivity and submultiplicativity of P. Its value is at most \(C_T C_U(a+b)^n\); take roots and limits. Submultiplicativity of the regularized function follows from commuting equal tensor powers. QED.

Consequently any native exact comparison of H_n copies of T^n to \(\alpha_n\Delta_{r_n}\) satisfies
$$
 r_n\le H_n e^{\tau v(\alpha_n)/s}\mathcal P_\tau(T^n).
 \tag{T31.4}
$$
The same argument permits integral ideal resources: locally multiply each domain by its actual fractional ideal twist, whose valuation shifts the corresponding exponents; no uncharged factoring of a global principal scalar is used. On actual free tensors, all cut power sums are different tests. This is a genuine multipartite obstruction derived without invoking a spectral point existence theorem.

**Fixed-basis exact formula.** Keeping a fixed coefficient basis, let \(\mathcal A\) be its nonzero coefficient support and \(w(e)=v(T_e)\). The logarithm of the infimum over just the weights in that basis is exactly
$$
 \max_{P\in\mathcal P(\mathcal A)}
   \left\{\frac1s\sum_i H(P_i)-\frac{\tau}{s}\mathbb E_P w(e)\right\}.
 \tag{T31.5}
$$
Here P_i are the site marginals. The lower inequality is the elementary Gibbs inequality at each site, summed and using T31.2. For the reverse, take a maximizing joint distribution P. Each active marginal letter has positive mass: mixing a little of an edge containing a missing letter increases the entropy by order \(-\epsilon\log\epsilon\), while all finite-weight costs and decreases in positive-mass terms are O(epsilon). Inactive letters may be given weights tending to infinity. Put \(C=\tau^{-1}\sum_i H(P_i)-\mathbb E_P w\). The one-sided derivative in the direction of any support edge e is nonpositive at this maximum, so
$$
 -\tau^{-1}\sum_i\log P_i(e_i)\le w(e)+C.
$$
The weights \(w_{ij}=-\tau^{-1}\log P_i(j)-C/s\) are feasible and give each site sum \(e^{\tau C/s}\), proving equality in the infimum. Approximation from below allows rational weights. This gives a self-contained entropy dual, not an assumed quantum functional formula. Infimizing over the actual bases and extensions makes (T31.1) basis-independent and nonaligned; we do not claim a computable minimization over all bases at this stage.

### T31.2. Robust finite precision version

On the ordinary free quotient R_L of an actual DVR root chart, with valuation length L in root-uniformizer units, use the same normalized valuation as T31.1, so that the quotient is modulo an element of normalized depth \(\ell_L\). Define the finite pressure by the infimum of T31.1 over **actual lifts of the finite tensor to the corresponding extended free lattices**, over finite extensions as above with the inherited quotient ideal. This is also the fixed-basis weight formula with zero entries omitted and each nonzero entry assigned its actual valuation below \(\ell_L\). Indeed in each lifted basis one can set every zero residue coefficient to zero and lift all other coefficients with their exact valuation; bases of the free quotient lift by their unit determinants. The definition does not declare a nonzero finite tensor equivalent to a generic lift of some unrelated relation.

It is monotone under actual integral maps modulo that precision (lift the matrices and use the exact monotonicity), and submultiplicative/subadditive for the same common precision, using compatible lifts and common extensions. Scalar truncation need not satisfy the exact untruncated scalar law; a killed scalar signal is zero. But for a **nonzero** scalar diagonal modulo this precision, with \(c=v(\alpha)<\ell_L\), one has
$$
 \mathcal P_{\tau,L}(\alpha\Delta_r\bmod L)
      \ \ge\ s^{-1}r\,e^{-\tau c/s}.
 \tag{T31.6}
$$
To prove it for any lift, use balanced feasible weights and low slices with weight <=c/s at each site. After projection onto free quotients by these slices, the remaining coefficients have valuation >c. Since the lift agrees with the actual scalar diagonal modulo depth \(\ell_L>c\), the projected diagonal after cancelling alpha is zero in the residue quotient. The same slice-rank lower bound gives \(r\le\sum_i \#\{j:w_{ij}\le c/s\}\le s e^{\tau c/s} S\). Take infima. No division in a killed torsion module is performed; projection and cancellation are in the full lifted free lattices.

In particular for arbitrary nonaligned finite-precision comparisons of an actual fixed T at tensor exponent n with h_n copies to a nonzero scalar diagonal, (T31.4) holds with extra factor s on the right, using the actual untruncated \(P_\tau(T^n)\). This yields the same asymptotic upper bounds on the **nonzero** diagonal rates at any linear precision with c_n below its depth, even when the remaining precision slack is bounded. It does not lift these comparisons to exact integral maps, nor measure a generic-zero cohomology class solely by its reduction. The use of actual free modules here is essential.

### T31.3. Joint Newton/digit pressure on the genuine Tate coefficient

Let \(N=p^a\), \(E=\prod_{t=0}^{N-1}B[X_t]/(X_t^N-U^t)\) as in T29, s=k+1>=3. Set \(\phi=\varphi(N)\) and
$$
 d_j=j,\qquad
 s_j=\phi^{-1}\sum_{h=1}^j p^{v_p(h)},\quad 0\le j<N .
$$
Use the actual perfect associative Frobenius pairing lambda of the monic component, top-coefficient extraction, to turn the output into a dual site integrally. For an upper bound only extend to a splitting DVR and use its actual unit roots \(\beta_t\zeta_N^h\). In the **same** integral monic Newton basis
$$
 P_j(X)=\prod_{h<j}(X-\beta_t\zeta_N^h)
$$
the coefficient of the symmetric s-site tensor at indices \(j_1,\ldots,j_s\), in the same component, satisfies simultaneously
$$
 v\bigl(\lambda(\prod_i P_{j_i})\bigr)\ \ge\
 \max\left(0,\frac{\sum_i j_i-(N-1)}{\phi},
                      \sum_i s_{j_i}-a\right).
 \tag{T31.7}
$$
The last inequality is the actual Newton evaluation Smith and conductor inequality of CP090-N: every evaluation of P_j is divisible by its Newton denominator, and the primitive point lambda weights have valuation -a. For the middle inequality put y=X-\(\beta_t\). Each factor \(X-\beta_t\zeta_N^h=y+\beta_t(1-\zeta_N^h)\) has constant term of valuation >=1/phi (including the zero constant at h=0). The coefficient of y^d in the product of total degree J has valuation >=(J-d)/phi. The monic recurrence of S14-T1 gives \(\lambda(y^d)=0\) for d<N-1 and valuation >=(d-(N-1))/phi otherwise. Sum the actual terms. This proves the claimed simultaneous inequalities in one basis, not an intersection of two unrelated estimates chosen after the restriction. Coefficients from mixed top components vanish; J<N-1 also gives zero.

Let \(\mathcal R(c)\) be the subexponential-copy diagonal-output exponent at original-base valuation clearing rate c, as in T29. Then for all c>=0 we have the explicit **joint** bound
$$
\boxed{
 \mathcal R(c)\le \log N+
 \max_{\substack{P\ \text{digit distribution}\\
                 \sum j P_j\le (N-1+\phi c)/s\\
                 \sum s_j P_j\le (a+c)/s}}H(P).
}
 \tag{T31.8}
$$
This holds also for nonzero finite scalar comparisons at linear precision as just specified. One proof is S14's saturated-slice type argument using both constraints in the single Newton basis. Every coefficient of valuation <=cn has a joint type whose averaged marginals satisfy both moment constraints. Some marginal entropy is <=H of the averaged marginal, by concavity. Include all such low-entropy marginal types at each site, with polynomial type-count overhead; saturation/cancellation gives the bound. Another proof uses T31.4 with weights
$$
 w_j=u\bigl(j/\phi-(N-1)/(s\phi)\bigr)+
           (1-u)(s_j-a/s),\quad 0\le u\le1,
$$
which are feasible by T31.7. Optimize over u and tau>0. The resulting infimum is the same constrained Gibbs bound: the two nonnegative multipliers are \(\tau u/\phi,\tau(1-u)\) for the two mean constraints. For degenerate boundary cases use limits (or the type proof). One may further use T31.5 with the *exact* nonzero Newton coefficients and valuations, not merely T31.7, and take the minimum with any other valid basis pressure. This includes actual cancellations, not a falsely exact valuation formula for all coefficients.

**Strict genuine intermediate improvement.** Take N=4, p=2, s=3 and c=3/20. The digit and Smith weights are (0,1,2,3) and (0,1/2,3/2,2). The joint limits are 11/10 and 43/60. Both constraints are active and the unique maximizing distribution is
$$
 Q=(34,26,17,13)/90.
$$
Indeed consecutive ratios are 13/17,17/26,13/17, so Q has the form proportional to exp(-u j-v s_j) with u,v>0: the first ratio exceeds the second, and the second exceeds the square of the first. Its two moments attain the required values. The entropy inequality proves optimality and uniqueness. Either one-variable constraint alone has strictly larger maximum: its unique Gibbs maximizer cannot have this ratio pattern with both positive multipliers. Alternatively the digit-only parameter x is >719/1000 (the mean at that rational test point is <11/10) and the Smith mean there already >43/60; the Smith-only parameter x is >79/100 using doubled Smith exponents, and the digit mean there already >11/10. The mixed-moment violations follow by strict monotonicity of the expectation of increasing weights under the corresponding Gibbs parameter. These inequalities are exact rational diagnostics in the checker.

In this example (T31.8) is strictly better **also than S14's exact shifted-basis coefficient-type upper**. For the original shifted basis at N=4, the coefficients from its actual recurrence at u=0,2 are 1,10, so their valuations are 0,1. Choose a symmetric joint type with total mixture weights (13,18,3,2,2,2)/40 on the unordered digit triples
\((003),(012),(111),(023),(113),(122)\) respectively, symmetrizing each triple. Its cost is 3/20 and its marginal \(P=(138,99,72,51)/360\). Thus S14's shifted-type entropy upper is at least H(P). Our joint Q has common-denominator counts (136,104,68,52) at denominator 360. The exact integer comparison
$$
 138^{138}99^{99}72^{72}51^{51}
   <136^{136}104^{104}68^{68}52^{52}
$$
is checked by arbitrary-precision integer arithmetic. It proves \(H(P)>H(Q)\). No floating-point optimization is a proof input. This is an actual positive-clearing nonaligned improvement over both single-moment bounds and the stated shifted-basis entropy bound. It is **not** a matching lower construction at c=3/20 or an explicit determination of the entire rate curve.

### T31.4. Explicit non-cut monotone attaining the Tate endpoint

For the actual Tate tensor X, each ordinary native cut across the underlying ungraded monic lattices has rank N² and all nonzero Smith factors are units: group multiplication on each side splits by insertion of units, and the intervening perfect pairing is unimodular. Hence every ungraded root-lattice cut power-sum test equals N². There are genuine scalar-sensitive functions different from all these tests.

From T31.7's digit bound we get
$$
 \mathcal P_\tau(X)\le
 N e^{\tau (N-1)/(s\phi)}\sum_{j=0}^{N-1}e^{-\tau j/\phi}.
$$
At the unique minimizing parameter \(\tau_*>0\), equivalently x=exp(-tau_*/phi) in the definition of Gamma_{N,s} of T29, this is \(N\Gamma_{N,s}\). Conversely the **actual** scalar-one, one-copy T29 extraction of \(X^n\) to diagonals of exponential rate \(N\Gamma_{N,s}\) and T31.3 imply
$$
 \mathcal P_{\tau_*}(X)\ge\widehat{\mathcal P}_{\tau_*}(X)\ge N\Gamma_{N,s}.
$$
Thus the displayed explicit lattice pressure attains the exact endpoint, even *without* regularization on this tensor. At the full-rate scalar threshold \(c_*=(k-1)a/2\), T02/T8 gives \(\widehat{\mathcal P}_\tau(X)\ge N^2 e^{-\tau c_*/s}\). Using the Newton-only weights \(s_j-a/s\) gives the upper \(N e^{\tau a/s}\sum e^{-\tau s_j}\). By CP090-N the mean of s_j is a/2, so the right derivative of \(\log\widehat{\mathcal P}_\tau(X)\) at zero is exactly \(-c_*/s\), with continuous value \(2\log N\) at zero. These are exact scalar sensitivities. The functions are monotone and compatible with the asymptotic rate bound, but we have not established their full multiplicativity; do not call them an explicit classification of T27's spectral homomorphisms.

For shared-label diagonal tensors with unequal coefficient valuations \(a_j\) one has the exact formula \( \mathcal P_\tau(D(a))=\widehat{\mathcal P}_\tau(D(a))=\sum_j e^{-\tau a_j/s}\). The upper is immediate by choosing the same weights \(a_j/s\) at all sites. For the lower choose in its n-th power one type with empirical distribution converging to P; its scalar valuations are all the same. Coordinate selection followed by multiplication by integral units, and if needed clearing one uniformly bounded root valuation rounding, yields its actual scalar diagonal. Monotonicity and T31.3 give the lower exponential rate \(\exp(H(P)-\tau\sum_j P_j a_j/s)\), and optimization is the Gibbs sum. This proof also works for fractional scalar coefficients and for fixed field extensions, with no free principalization. It is consistent with CP094-F's exact diagonal filtration law and T28's finite-only spectral restrictions.

## T32. Scaled nonaligned lifting at linear precision, and a derived obstruction

Use CP094-F1's actual free root coefficient \(R=A[z]/(z^m-\pi)\), s fixed sites. In this section measure depths by integer root valuations, \(v_z(z)=1\), and let \(R_L=R/(z^L)\). Let X be an actual primitive free tensor (a unit coordinate in a homogeneous basis), Y an actual target; first allow underlying ungraded maps. Suppose H copies of X restrict to \(\alpha Y\) modulo \(z^b\), where \(c=v_z(\alpha)<b\) and alpha belongs to the original base. The following strengthens CP094-F1's unscaled expansion.

Lift the maps to the actual full free lattices; write \(\alpha Y=P+E\), \(v_z(E)\ge b\). Since b>c, also \(v_z(P)\ge c\) as a tensor, regardless of the valuations of individual factor maps. Write D_Y for the product of target site dimensions. By extracting one unit coefficient of X, each pure coordinate error term is obtainable from one copy of X with its actual coefficient, so E is obtainable from at most D_Y copies. Tensor q times and expand by the positions in which E occurs. A term with j such positions has depth at least qc+j(b-c). Therefore at any precision \(L_q>qc\), the following number of copies suffices for the **actual** scalar \(\alpha^q\) comparison:
$$
\boxed{
 H_q=\sum_{0\le j\le \min(q,\lfloor(L_q-1-qc)/(b-c)\rfloor)}
       {q\choose j}H^{q-j}D_Y^j .
}
\tag{T32.1}
$$
All factor maps are literal products of the lifted maps and the pure coefficient maps, on matching block sums. We have not divided by alpha in the quotient. If Y is primitive the scalar target is nonzero at that precision; otherwise its actual surviving depth must be checked. For \(L_q/q\to\lambda\ge c\), the upper exponential copy rate is
$$
 \log H+\max_{0\le t\le \min(1,(\lambda-c)/(b-c))}
                  \{h(t)+t\log(D_Y/H)\}.
 \tag{T32.2}
$$
Here \(h(t)\) is binary entropy. In particular when \(0<L_q-qc=o(q)\), the overhead beyond H^q is subexponential, **even though the actual scalar depth itself grows linearly**. If the remaining precision is positive linear, (T32.2) is a genuine quantitative nonaligned achievability statement from a finite block certificate. It is an upper bound, not a classification of arbitrary nonaligned linear-precision restrictions. Block lengths fixed then increasing slowly give the usual asymptotic version; to preserve a rigid precision sequence, use the required depth at that exponent, not monotonicity in the wrong direction.

**Native realization without an external register on the actual Tate domain.** On X=T_k(E) with \(N=p^a\), grades of its generators belong to \(H_0=D(\mathbf Z/N)\), where D is the actual nome-depth parameter. Suppose Y's homogeneous free generators also have grades in H_0. The independently developed S15-F1 (refreshed source cited above) removes the external register of CP094-F1 on precisely this domain, even for arbitrary ungraded maps at nonflat finite coefficient. For use with T32.1 the necessary details are as follows. Put \(h_0=\gcd(N,D)\), \(S=\oplus_{d\in H_0}B_d\). At precision L the actual subring \(S_L\) is the ring in \(r^{h_0}\) truncated at \(\lceil L/h_0\rceil\); projection is an S_L-linear retraction and \(1,r,\ldots,r^{h_0-1}\) generate B_L over it (not asserted free at the truncated length). Expanding the first s-1 factor maps in that spanning family and applying the projection to the last multiplied coefficient descends the equality with at most \(h_0^{s-1}\) copies. The scalar and the actual tensor coefficients lie in S_L. Degree decomposition now uses just H_0 shifts; for each retained degree tuple summing to zero, an actual unit-coefficient monomial in one extra Tate factor realizes that grade tuple at top index 1. Its input indices solve \(D u_i=d_i\bmod N\) and the output index is their sum mod N, yielding the last required grade. If the target also gets an extra factor Y, append its actual homogeneous coordinate terms, compensating the coefficient grade at the first site; this is S15's construction with at most \(\prod_i\operatorname{rank}Y_i\) extra copies. The total additional copy factor is at most \(N^{s-1}D_Y\), with exact scalar and precision unchanged. If one appends a trivial target factor rather than Y, the D_Y factor is absent. Equivalently one can supply the H_0-grade register by one extra Tate factor and a bounded top-component diagonal (T29 unit monomials). All these are actual native maps. S15's more general target-grade version gives its exact rounded residual scalar charge; keep it if using target grades outside H_0. In particular for fixed blocks at arbitrary sublinear slack the scaled expansion lifts natively with no extra scalar on the H_0 domain. At an extra exponent reserve one factor for this correction and handle bounded remainders by primitive coordinate extraction. At fixed data the one-factor overhead does not change any limiting rate. No comparison of independently prescribed marks follows solely from this ungraded expansion.

**A genuine derived failure of the primitive correction premise.** The pure coordinate-error step in T32.1 cannot simply be replaced by "primitive relation" for perfect complexes. Here is a counterexample from the actual coherent specialization of T20/AHE45, with its full Tor. Take m=3, j=2 and \(R=A[z]/(z^3-\pi)\), actual specialized monomial algebra \(R[f,u,v]/(z^2 u)\). Choose the torsion summand generated by u at the first two sites and by \(u v^2\) at the third. Denote the actual graded discrete modules \(Y_1,Y_2,Y_3\) (all isomorphic as ungraded modules to R/z², generator grades 0,0,1). They are actual perfect summands of the coherent degree-one and degree-three coefficients. Their full native derived tensor is computed by the three 2-term free monomial resolutions \([z^2]\), shifted in grade by the specified generators. The Koszul differential sends each relation variable e_i to z². In the actual Koszul model \((e_1-e_3)\wedge(e_2-e_3)\) is a degree-minus-two cycle; changing relation variables to these differences and e_3 shows that its cohomology module is R/z². Its total grade is \(1+2j=2\bmod3\). Multiply by z to obtain a genuine **grade-zero nonzero** class y in \(H^{-2}(\otimes_R^{\mathbf L}Y_i)\). Its reduction at precision z is zero (the representative has a factor z), whereas at any precision z^L with L>=2 it is nonzero: the actual derived reduction exact sequence injects \(H^{-2}/z^L\) into the reduced cohomology.

Take as typed source the single primitive unit relation \(R[2]\to R[2]\otimes R\otimes R\) (identity under the displayed identification; cohomological shifts as in T21). At residue precision there is a restriction to the zero reduction of y. At higher precision no independent site maps, even ungraded and with any finite number of copies, can give the nonzero y: the first map must be \(R_L[2]\to Y_1\otimes_R^{\mathbf L}R_L\) and its class is zero since that actual derived specialization is represented by a 2-term complex in degrees -1,0, hence has zero H^{-2}. This is a finite **typed relation** obstruction, not a counterexample to the free-tensor hypotheses of CP094-F1 or an assertion about all asymptotic powers of y (z-divisible torsion may vanish on powers). It shows exactly why error divisibility in a full derived mapping complex does not imply a decomposition into independently accessible pure coordinate errors. It uses actual Tor, with no generic splitting or separate cohomology substitution. The original prescribed nonzero path must be tested separately.

## T33. Exact finite-precision laws for genuine Cartesian evaluation marks, and norm-path obstruction

### T33.1. General actual interpolation law

Keep T12/T18/T24's genuine four-site Tate/Kummer quotient, upper precision M=p^a and lower L=p^l, g=M/L>1, l>=1. On a given lower top component the lower ring over a marked coefficient DVR O is \(A=O[Y]/(Y^L-U_0)\), and the actual upper relative algebra is the product over upper top lifts of
$$
 A[X_b]/(X_b^g-c_bY),\qquad c_b\in O^* .
$$
Here O contains the specified compatible upper/lower coordinates, not necessarily every other Kummer unit root. Normalize integer valuations by \(w(\varpi)=1\) for a uniformizer of O; write \(e=w(p)\). Use truncation O/\(\varpi^P\) (capital P denotes coefficient depth, not probability). In the genuine graded version use the zero-top bottom marks below, with the actual homogeneous coefficient extension; all their coordinates have grade zero. More general marked bases require their actual grading conditions. The following theorem is first for the ungraded relative-linear class, and in the indicated bottom-mark case constructs genuine graded maps.

We impose the **actual normalized scalar relative-linear return equations** of T18:
$$
 R\pi_Q^*=\alpha\,\operatorname{id},\quad
 \operatorname{ev}_{y_i}R=\alpha\,\operatorname{ev}_{(b_i,x_i)}
       \pmod{\varpi^P}
 \tag{T33.1}
$$
for the prescribed actual marks. We do not merely require equality of the final multiplied tensor modulo precision, which could be weaker when its trace scalar is nonunit. For n Cartesian tensor copies keep the indicated fixed input precision pullbacks and the corresponding relative-linear output equations, with one common scalar alpha. The actual tensor equality then has scalar beta=g^n alpha by T12.6; this trace cost is not omitted. No division by g after finite reduction is used.

For each marked lower component form the actual evaluation matrix V (row i the powers of y_i of degree <L), allowing repetitions of lower points. If lower marks are distinct one can equivalently use their monic remainder basis. Choose Smith matrices \(A_0,V,B_0\) so \(A_0VB_0\) is diagonal of depths a_j, with \(a_j=\infty\) for any zero output row. For each upper relative monomial on branch b, exponent 0<=d<g, let the column \(v_{b,d}\) have entries \(1_{b_i=b}x_i^d\), and put \(b_j=\min_{b,d} w((A_0v_{b,d})_j)\) (zero has valuation infinity). Keep the finite alphabet of these pairs (a_j,b_j) for all marked components, omitting rows with b_j=infinity. If no marks exist the extra cost is zero. This is a calculation with the actual prescribed arithmetic values, not a residue assignment of free symbols.

**Theorem.** The least integer valuation of an O-scalar solving (T33.1) on n copies with every Cartesian product mark is
$$
 \boxed{C_n(P)=
   \max\left(0,\max_{j_1,\ldots,j_n}
           \left\{\min(P,\sum_t a_{j_t})-\sum_t b_{j_t}\right\}\right).}
 \tag{T33.2}
$$
For an original-base scalar round this up to its allowed value group. For nonzero alpha modulo P, require the resulting exponent <P; for the true multiplied tensor, require also \(n w(g)+w(\alpha)<P\).

Proof: an A-linear R is determined by the output polynomials of the relative monomial basis on every upper branch. Each is required to interpolate alpha times its marked column modulo P. Under the actual unimodular row/column transformations this is exactly the divisibility condition \(w(\alpha)+w(A_0v)_j\ge\min(a_j,P)\), including zero Smith rows. This works over the truncated free modules, without division by a nonunit of the truncated ring. If the chosen polynomials for the branch constants fail to sum to alpha, their sum differs from alpha by an element vanishing at all specified lower marks modulo P. Subtract this difference on a default branch constant; it leaves all prescribed evaluations unchanged and enforces the relative-linear equation on the whole component. Unmarked components have the default constant extraction. This proves existence with the same scalar simultaneously on all components. On Cartesian products the evaluation matrices are tensor products, whose Smith exponents add, with infinity for zero rows. The prescribed monomial data are products too, their transformed coefficients have summed valuations. Taking minima independently over the chosen monomials in every factor proves (T33.2). The default-branch correction works on every product component. Necessity follows from the same interpolation condition and applies even to arbitrary non-product maps in the relative-linear class. This is not a classification of all independent-site maps.

If all a_j are finite and \(P_n/n\to\lambda\), the exact exponent rate is
$$
 \max\left(0,\max_{Q}\bigl[
      \min(\lambda,\mathbb E_Q a_j)-\mathbb E_Q b_j\bigr]\right).
 \tag{T33.3}
$$
Use the fixed finite alphabet, empirical count rounding and continuity. This also covers zero depths. If a null evaluation row has finite b_j, it expresses a genuine collision of lower marks. For instance two distinct upper lifts in the same branch of one lower point have exact collision cost \((P-w(x_1-x_0))_+\) at every Cartesian power (choose a row of difference and ordinary constant evaluations in other positions, or use (T33.2) and the zero-depth constant row). If the upper branches differ the indicator difference is a unit and no nonzero normalized marked scalar is possible at any precision. The ordinary sublinear residue order can identify two same-branch lifts that coincide modulo a uniformizer, even though their simultaneous normalized marked equations are impossible at any depth exceeding their actual difference unless the scalar is almost entirely killed. This is a precise obstruction to restoring omitted marks from residue equivalence.

For two **distinct** lower marks with upper values in one branch, \(a=(0,d_y)\), \(b=(0,d_x)\), where \(d_y=w(y_1-y_0)\), \(d_x=w(x_1-x_0)\) by the actual Newton difference. In particular
$$
 C_n(P)=\max_{0\le j\le n}\bigl(\min(P,jd_y)-jd_x\bigr)_+.
$$
If the marks are in distinct upper branches replace d_x here by 0. For the same branch and ratio of order \(p^u\) with u>v_p(g), the depths satisfy \(d_y=g d_x\le e/(p-1)\le w(g)\). The distinct-branch depth \(d_y\) also satisfies that upper bound. Hence in either case **nonzero true tensor output forces the complete integral marking cost**: P must exceed \(n w(g)\), thus all Smith exponents are below P, and the exact C_n is n(d_y-d_x) or n d_y respectively. This is not apparent from generic interpolation alone.

### T33.2. Full bottom-mark finite-precision law with explicit slope changes

Specialize to T24's actual marked zero-top component with all L lower bottom roots
$$
 y_i=\zeta^{g i},\quad x_i=\zeta^i,\quad 0\le i<L,
$$
in the zero upper top branch, for \(\zeta\) primitive Mth root in the charged coefficient DVR O. Keep the actual remaining nonsplit unit components and their equations. Put \(\eta=\zeta^g\). The actual normalized Newton evaluation at the lower roots is the Gaussian binomial triangular matrix
$$
 \frac{\prod_{u<j}(\eta^i-\eta^u)}
      {\prod_{u<j}(\eta^j-\eta^u)}
 ={i\brack j}_\eta .
$$
For i<j the numerator vanishes. The matrix is integral unit triangular by the actual Newton divisibility of CP090-N. Its inverse is the row normalization for the Smith profile; the diagonal exponents are
$$
 a_j=e\,s_j(L),\qquad s_j(L)=\varphi(L)^{-1}
                  \sum_{d=1}^j p^{v_p(d)},\quad 0\le j<L .
$$
For the marked data \(x_i^d=\zeta^{di}\), \(0<d<g\), the transformed coordinates are
$$
 \prod_{u<j}(\zeta^d-\eta^u).
$$
Indeed for a variable t,
\(t^i=\sum_j {i\brack j}_\eta\prod_{u<j}(t-\eta^u)\);
induct using \(t\prod_{u<j}(t-\eta^u)=\prod_{u<j+1}(t-\eta^u)+\eta^j\prod_{u<j}(t-\eta^u)\). This identity is in the actual cyclotomic integer ring. Since \(v_p(d-gu)=v_p(d)<v_p(g)\), every factor has valuation \(e p^{v_p(d)}/\varphi(M)\). Taking d=1 gives the minimum \(b_j=e j/\varphi(M)\) for j>=1 (j=0 is zero), and no other branch data impose a greater cost. This explicitly computes all needed Smith/data pairs. The constant branch correction in T33.1 is homogeneous on this zero-top component, as are the default unmarked returns.

For normalized precision \(\lambda=\lim P_n/(e n)\), the exact limiting normalized alpha-clearing rate on n Cartesian marks is
$$
 C(\lambda)=\min(\lambda,l)-B(\min(\lambda,l)),
 \tag{T33.4}
$$
where B(t) is a simple fractional knapsack value: write j in its base-p digits \(j=\sum_{h=0}^{l-1} d_h p^h\), set
$$
 a_h'=\frac{p^h(1+h(1-1/p))}{\varphi(L)},\qquad
 b_h'=\frac{p^h}{\varphi(M)} .
$$
Then B(t) is the minimum \(\sum_h b_h' q_h\) subject to \(0\le q_h\le p-1,\ \sum_h a_h' q_h=t\). These means are independently realizable as digit distributions. The identity \(s_j(L)=\sum_h d_h a_h'\) follows by expanding \(\sum_{d\le j}p^{v_p(d)}=j+\sum_{h=1}^{l-1}(p^h-p^{h-1})\lfloor j/p^h\rfloor\). Each a_h'>b_h'>0. In maximizing T33.3 it is therefore optimal to fill a-depth exactly min(lambda,l); otherwise increasing or reducing a digit improves the objective. Since the ratios \(a_h'/b_h'=g(1+h(1-1/p))\) strictly increase, fill the highest digit first, up to capacity p-1, then the next highest, etc. This is the exact continuous piecewise-linear rate (and T33.2 is the exact finite integer rule). The slope changes are at \((p-1)\sum_{j=h}^{l-1}a'_j\). Rounding empirical digit counts yields the asymptotic law; the finite integer costs are obtained by taking counts from 0 to n(p-1) and evaluating T33.2. For \(\lambda\ge l\) the rate is \(l-(L-1)/\varphi(M)\), exactly T24's integral mark depth.

There is a particularly useful conclusion for the **actual nonzero transferred tensor**. At the maximal Newton index j=L-1 the two normalized depths are \(l\) and \(\delta=(L-1)/\varphi(M)\), with \(0<\delta<1/(p-1)\le1\le v_p(g)\). Repeating this index n times in T33.2 gives
$$
 C_n(P)\ge \min(P,ne l)-ne\delta .
$$
If \(P\le ne l\), then \(n w(g)+C_n(P)\ge P\), and the true output with scalar \(g^n\alpha\) is necessarily killed. If \(P>ne l\), all the amplified evaluation Smith exponents are below the precision and the actual interpolation cost is exactly the integral cost \(ne(l-\delta)\). Consequently **at every finite precision admitting a nonzero true scalar output, this class must pay the entire integral amplified marking cost** (with actual base-scalar rounding where required). Over the marked coefficient O the exact threshold for nonzero true output is \(P>ne(a-\delta)\); it is attained by reduction of the integral T24 scalar. Thus (T33.4)'s lower normalized clearing at low precision is not a nonzero four-site marked transfer. These are same-output comparisons of the actual quotient, with the fixed input pullbacks, and preserve the specified evaluation marks. The exact integral real norm result T24 on this domain remains valid; the finite law supplies no free real approximation or descent of marks not defined on the base.

### T33.3. An actual wild finite obstruction for normalized norm-root returns

The evaluation-mark conditions should not be confused with unit and norm paths. There is a decisive local obstruction even on a split coefficient field. In the zero-top branch of the genuine precision quotient take \(A=O[Y]/(Y^L-1)\), upper branch \(A[X]/(X^g-Y)\). Here \(L>1\), \(g>1\) are p-powers. An algebra section of the relative degree-g monic map (in the return direction) at **any positive coefficient precision** would give an element f in A modulo that precision with \(f^g=Y\). Reduce further modulo the maximal ideal. Over its residue field the lower ring is \(k[u]/(u^L)\), Y=1+u; the g-th power of any element has only powers of u divisible by g, never the coefficient of u required by Y. This contradiction holds over every residue field extension. It also excludes a section of the full product of upper branches, because the lower residue ring is local, so the branch idempotents select a single branch; on that branch the radicand is a scalar unit times Y, which has the same obstruction. These are the actual lower wild unit-root rings, not point arrays.

Even a normalized linear relative return S on a selected branch that purports to represent the determinant norm by taking a g-th power, \(S(v)^g=\operatorname{Norm}(v)\) on units v, is impossible at positive precision: take v=X and use the actual monic determinant norm \((-1)^{g-1}Y\). The sign does not change the residue obstruction. In the full product use the element X on one branch and 1 on all others; its norm has the same unit-linear radicand. The full rank (a p-power) replacing g also gives a p-power obstruction. If one scales a normalized map by a scalar alpha of depth c and imposes the scaled power-norm equality modulo depth P, this particular obstruction still applies whenever \(g c<P\) for the degree-g branch (or rank times c<P for the full map): cancel the scalar in the full lifted free lattice to the remaining positive precision and reduce. This last assertion assumes the return is **alpha times an integral normalized linear map**; it does not claim that every scaled nonlinear or nondivisible map admits that normalization. Genuine determinant norms of T13 are perfectly valid nonlinear operations and their cotangent maps remain the actual trace; the obstruction is to identifying them with a normalized linear return or algebra section. In particular the exact marked finite maps of T33.1–2 do not supply the original W/deck homotopies or an uncharged root-preserving correspondence.

## T34. Amortized global Bezout with actual real costs at the composite-order endpoint

### T34.1. A simultaneous amplification lemma for exact arithmetic scalar comparisons

Let \(a_1,\ldots,a_r\) be fixed positive integers with gcd 1. Put \(b=\max a_i\) and reorder so a_r=b. For every q>=1 there is an exact identity
$$
 1=\sum_{t=1}^q\sum_{i<r}c_{t,i}\,a_i^t b^{q-t}+c_0 b^q,
 \quad |c_{t,i}|\le b/2,\quad |c_0|\le1+(r-1)qb/2.
 \tag{T34.1}
$$
If r=1, gcd1 gives the trivial identity. Proof: start z=1. For t=q,q-1,...,1 choose the c_{t,i} modulo b so that \(z-\sum_{i<r}c_{t,i}a_i^t\) is divisible by b. The indicated powers and b are collectively coprime, so this is possible; use centered representatives. Replace z by the quotient. The identities telescope to the displayed formula with final z=c_0. Its bound follows by dividing the identity by b^q and using a_i<=b. The number of terms is polynomial in q; there is no exponentially growing Bezout coefficient at fixed initial integers. This is elementary arithmetic, not a height-free CRT on maps.

Suppose on actual integral arithmetic tensor coefficients there are finitely many exact independent-site comparisons \(H_i X\to a_i Y\) to the **same** nonzero tensor, with the same specified actual metric spaces, and let \(M_{i,j,\sigma}\) be their true operator norms at site j and embedding sigma. The integers H_i are copy resources. For q powers, for every term \(a_i^t b^{q-t}\) tensor those actual comparisons, then take the sum of matching blocks with coefficients c_{t,i} absorbed into one site. The common output is exactly \(Y^{\otimes q}\) by (T34.1), with scalar 1. Source copy count is at most \(((r-1)q+1)\max_i H_i^q\). At each embedding each site's horizontal block map has norm at most the square root of the number of blocks times the maximal norm of the component maps, with the extra polynomial coefficient on the chosen first site. Thus the normalized logarithmic real product norm per q is at most
$$
 \frac1{[K:\mathbf Q]}\sum_\sigma
            \sum_j\max_i\log M_{i,j,\sigma}+o(1).
 \tag{T34.2}
$$
At fixed initial comparisons the coefficient and copy polynomial factors have zero rate. This is a single global set of maps, not a separate CRT construction at infinity. If the individual branch norms are unbalanced across sites, it is the sum of their sitewise maxima, **not** automatically the maximum of their products. No arbitrary rescaling of true metrics is allowed. As initial blocks vary we fix each block first, then increase their length sufficiently slowly so that its actual constants have vanishing additional per-factor rate.

### T34.2. Exact finite endpoint with explicit true point-metric rate for composite N

Use T30's actual global root-group order \(E_{\mathbf Z}=\mathbf Z[X]/(X^N-1)\), with B_top actual direct-product components if desired. Fix N>=2, k>=2, s=k+1. Retain the actual point-function Hermitian metric at infinity and its dual, not an orthonormal monomial replacement. For each p|N put \(P_p=p^{v_p(N)}\), \(Q_p=N/P_p\). By the actual cyclic monomial CRT, the order is the tensor product of the two monic root orders of degrees \(P_p,Q_p\). At every complex embedding the monomial norms and orthogonality are compatible with this isomorphism: the norm of a monomial is sqrt(N), the product of the two actual monomial norms.

For a fixed large block length m choose the T29 actual scalar-one monomial extraction on the \(P_p\)-order and top components, of size \((B_{\rm top}\Gamma_{P_p,s})^{m-o(m)}\). On the Q_p-part over the fixed cyclotomic coefficient ring take the genuine full Fourier idempotent comparison with scalar \(Q_p^{k m}\): inputs use \(Q_p^m\) times each primitive point idempotent, output uses evaluation. The product tensor comparison reaches size \((B_{\rm top}Q_p\Gamma_{P_p,s})^{m-o(m)}\). Trim to the common minimum r_m of these sizes. This is the arithmetic construction of T30, retaining the actual monic integral maps and the scalar. Its true norms, at each embedding of the fixed field, are at most
$$
 N^{\epsilon_j m/2} Q_p^{m/2},\qquad
 \epsilon_j=1\ (k\text{ dual input sites}),\quad
 \epsilon_j=-1\ (\text{output}).
 \tag{T34.3}
$$
Indeed on the wild coordinate extraction each dual-input row has length \(P_p^{m/2}\), each output row \(P_p^{-m/2}\). On the tame full point diagonal the input maps have norm \(Q_p^m\), output norm 1, by the orthonormal point basis. These calculations are for independent maps on the genuine tensor Hilbert spaces; they do not replace the arithmetic lattice by a split lattice.

The fixed-field coefficient expansion descent of T8/T30 can here be made **uniform in block length in these norms**. In the actual integral monomial and dual-monomial bases of both source and target, the reference Euclidean operator norm differs from the true point norm by just the common factor \(N^{\epsilon_j m/2}\) (target shared diagonal has unit metric). For each coefficient functional extracting a coordinate in a fixed integral basis of the cyclotomic integer ring, or the last retraction applied after multiplication by a fixed basis tuple, express its complexification as a fixed linear combination of all field embeddings. Entrywise application to a coefficient matrix then has operator norm at most the sum of the absolute constants times the largest conjugate matrix norm. This is a matrix triangle inequality, independent of dimension and m. The descent of T8 uses a fixed number of copies and these finitely many functionals. Horizontal concatenation introduces only the square-root of that fixed count. Thus the actual Z-linear descended factor maps still obey (T34.3) up to constants depending on N,k and the fixed field/basis, **not** on m. The common scalar \(a_p=Q_p^{km}\) remains in Z. No permanent coefficient field or independent Galois-orbit collapse of output labels remains. Field constants are fixed here; if N varies they must be paid.

Apply T34.1–2 to these comparisons at each fixed block m. Their scalar gcd is 1. There are boundedly many source copies in each block (independent of m), and the same output \(r_m\) at all primes. The amplified exact global unit-scalar comparison has output \(r_m^q\), and the real rate is bounded by the sitewise maxima of (T34.3) with the fixed constants. Take q large first, then let m increase sufficiently slowly. Handle a bounded remainder by selecting an actual scalar-one monomial entry, at negligible additional cost. The logarithm of the copy resource per total factor tends to zero (the fixed descent copy count costs O(1/m)). Hence at the exact optimal simultaneous **finite-only** rate of T30,
$$
 \log\bigl(B_{\rm top}\min_{p|N}Q_p\Gamma_{P_p,s}\bigr),
$$
we achieve a genuine single global integral comparison, scalar exactly one, with true normalized real log product norm rate at most
$$
 \boxed{\frac{k-1}{2}\log N+\frac{k+1}{2}\max_{p|N}\log Q_p.}
 \tag{T34.4}
$$
No exponential Bezout penalty is added to the true norm rate of the input block comparisons. For a prime power this matches T30's sharp value (Q_p=1). For composite N the general lower bound is still \((k-1)\log N/2\): choose one nonzero target diagonal entry, each of its actual integral site rows is nonzero, and orthogonality/lengths of the monomial and dual bases give the respective \(N^{m/2}\) and \(N^{-m/2}\) bounds. This is independent of the number of copies. At lower output rate the all-color scalar-one monomial extraction on the full cyclic N-order gives \(B_{\rm top}\Gamma_{N,s}\) with exactly that lower real cost; tensoring it with T34.4's construction gives intermediate achievable joint pairs. At the optimal composite-modulus output rate the gap between the two displayed norm bounds is **not closed**.

There is a related genuine distributed-ideal comparison: choose one p-branch alone at the common output rate and divide each of the k input maps by \(Q_p^m\). These are actual rational maps out of ideal twists \((Q_p^m)\) at the corresponding sites, with exact normalized output tensor and aggregate finite cost \(k\log Q_p\) per factor. The generic true operator norm product rate is at most \((k-1)\log P_p/2\) by the same uniform descent. These are principal site ideals here; no assertion that an arbitrary common scalar factors in distributed ideals (T26's correction). Together with the integral construction this supplies explicit joint finite/real points and their tensor mixtures in the T27 rate region. No original Hodge metric or global elliptic nome is substituted. For arbitrary varying fields, composite-order optimal real norms, or more general arithmetic relations, this is a bounded fixed-data construction rather than a complete adelic classification.

## T35. Integral coefficient obstruction for the actual high-root amplified supported deck path

Use C50/AP226 on the actual surviving low inverse-factor row with its own V,Z,W_inv, high H and distinct W_hi. Retain the actual strict pair G>h, k=G/h, and single inclusion k|c|M. Let \(\widetilde V_{j,c}\) be the genuine canonical degree-three weight-(j+2) supported two-path class on the base-changed high projective ambient, as in C47/AP216 and T17, j=1,2,3,4. The specified two paths are the actual precision and inverse-W restriction paths, **not** identified with the independent original Frobenius/source maps. E37 and CP094-P prove absolute vanishing of the larger cup in their chamber, but the prescribed relative class and integral boundary remain nonzero. We use exactly these latter facts.

C50 forms the external ordered tensor with b>=1 copies of the actual finite Kummer class \(K_c(W_{\rm hi})\) on the common high-root extension, using the actual natural morphism on the entire supported square and separate weights. Its two high-root deck pullbacks differ by a primitive tensor-form detector of order five, not by an exterior cup. We prove that **the deck difference also has a nonzero integral coefficient boundary**, and hence cannot be produced by reduction from any strictly larger auxiliary coefficient while retaining the specified diagram.

Work on the actual high-root deck double extension, written at the common first diagonal as \(D^{hi}[\Theta]/(\Theta^M-1)\) with p_1(W_hi)=W_hi and p_2(W_hi)=W_hi Theta. As in C48/AP220, make the actual common high nilpotent base change \(\bar B=B/(5^{D_{\rm hi}})\) with \(D_{\rm hi}=v(2M-1)\), and put
$$
 \mathcal E=(\bar D^{hi}/(Z^h))[\Theta]/(\Theta^M-1).
$$
The monic extensions are finite free on the indicated base, and the derived overlap/precision/inverse-W square is retained before taking its Hodge detector. The coefficient module \(\mathcal E\) has characteristic five, since hv<=M and r^M=5. The scalar \(Z=r^v V\) is nonzero in it, since \(v<hv\), and the monic root factors are units or free coefficient bases. Both high-root deck projections of the first supported factor come from its actual pre-high-root construction and agree, as in AP226. Denote this common finite class on the double cover by x_c.

C48/AP220 gives an actual *integral* chain detector on the supported precision fiber after forgetting only the inverse-W direction, to the degree-four selected quotient \(\bar D^{hi}/(Z^h)\), taking the integral coefficient boundary \(\beta_c(x_c)\) to the unit times Z (the Hodge chain quotient and projective-line Cech projection are its proof). Adding the independent monic deck root preserves it: on the diagonal its extra relative cotangent pair is the normalized relation and dlog Theta with differential M, and can be projected away in the first factor. Base change to \(\mathcal E\) is the actual Hodge projection, with its monic basis; no claim that cohomology of all cochains commutes with arbitrary nonflat base change is needed.

For each ordered extra Kummer factor use the integral Kummer morphism \(K(W_{\rm hi})\) of weight one and degree one, whose reduction is the specified finite morphism. The unit is common along the actual square, hence these integral morphisms and their deck pullbacks are natural on all the actual vertices. Use the integral derived tensor of the weight-one cochain factors with the supported cochain factor, then reduce coefficients. Derived coefficient base change commutes with this tensor, so the result is precisely C50's finite tensor object with its prescribed paths, not a different finite cup. The difference of the two ordered integral Kummer tensor morphisms defines a natural map out of the first supported factor shifted by b. Under it the image of x_c is exactly the finite deck difference of C50. Naturality of the multiplication-triangle connecting map therefore identifies its integral boundary with the image of \(\beta_c(x_c)\) under the **integral** difference morphism, up to the conventional fixed sign for shifts. This is an equality on the actual diagram, not a product formula for arbitrary unrelated cohomology classes.

For each additional weight-one factor, project its integral Hodge complex relative to the first high cover onto the deck form \(d\log\Theta\), after actual pullback to the above \(\mathcal E\). This is an integral chain map to the degree-one free line over \(\mathcal E\), because the normalized monic conormal differential is M and M vanishes in \(\mathcal E\). The first pullback K(W_hi) has zero image; the second K(W_hi Theta) gives the primitive deck line by the actual weight-one dlog comparison (the same normalization as AP226). These line projections are compatible with the precision arrows. Tensor the first-factor boundary detector and these integral projections, using the natural tensor balancing over \(\mathcal E\) and exact total fiber on the retained precision diagram. The resulting image of the deck-difference integral boundary is
$$
 \boxed{\ \pm\eta_j Z\,(d\log\Theta)^{\otimes b}
       \quad\text{in the selected degree }4+b
               \text{ quotient over }\mathcal E.\ }
 \tag{T35.1}
$$
The unit \(\eta_j\) is the actual T17/CP093-P coefficient. All extra form words are ordered tensor lines, not exterior powers of one line; they have unit coefficient. In particular (T35.1) is nonzero and of exact scalar order five in the detector, for all four sectors, all three low contacts, every finite b and every allowed single inclusion. At adjacent k=5 the actual finite class and its integral boundary are killed by five and detected nontrivially, hence have exact order five. At larger k only the detector order is asserted.

By the actual coefficient-triangle identities of AP220, for any strictly larger 5-power coefficient c' (even beyond M), the integral boundary of a class obtained by reduction to c has detector multiplied by c'/c. This kills the whole target of (T35.1), of characteristic five. Thus the **specific amplified deck difference** cannot be the reduction of any class on the same integral tensor path diagram at c'>c. It has no integral lift either. In particular an auxiliary-coefficient lift of the amplified class itself would lift its deck difference by naturality, also impossible. This result is stronger than just nonzero finite deck difference, and is consistent with the separate absolute vanishing and the existence of finite joint target corrections in the CP094-P chamber. It does not say the unamplified canonical vertical class fails high-root descent; the specific added ordered deck form factor matters. Nor does it exclude other higher marked operations or prove the original two independent marks must impose this particular deck restriction. Preserve C50/AP225's exact distinct raw-unit path obstruction, C49's exterior/tensor distinction, and the independent primary inverse trace and its actual determinant norm. The detector proves no uncharged high-form amplifier can remove this specified path obstruction by increasing coefficient precision.

## Verification, refresh and boundaries

[Exact ECMAScript checker](../computations/CP-T07/check.js), executed in the available isolate, and [additional entropy/deck-depth checker](../computations/CP-T07/check_extra.js). Reproduce with node on these files. The [first output](../computations/CP-T07/output.json) and [additional output](../computations/CP-T07/output_extra.json) record:
- 31 actual Newton denominator tests and 4,348 exact cyclotomic monic Newton coefficient joint-depth/vanishing tests (prime powers through N=9, arities 3..5); 2 exact rational Gibbs strictness tests; 6 extra integer entropy certificate tests.
- 134 Gaussian normalized Newton identities, 175 actual transformed marked-value/numerator tests, 31 lower Smith tests, 40 base-p digit identities, 45 finite digit-total DP equalities, 3,870 exact finite depth/knapsack tests and 3,870 no-cheaper-surviving-output checks; 4,275 elementary collision valuation tests.
- 280 exact multivariate Bezout identities and 11,480 centered coefficient tests, 4,200 scaled precision expansions, 21,420 actual grade tuple unit-register tests, 12 derived Koszul cycle/grade diagnostics, 3,150 point-metric squared exponent identities and 2,340 additional deck/Bockstein depth arithmetic tests.
The counters overlap. General claims are proved symbolically, including entropy/pressure monotonicity, Smith law and coefficient naturality. These are finite arithmetic diagnostics, not computation of the full syntomic groups, numerical real Hodge periods, formal kernel replay, or proof of the complete spectrum. The first attempted extra checker contained an incorrect algebraic test for positivity of the Gibbs multiplier (swapped powers in the ratio criterion); corrected to \(Q_2 Q_0^2>Q_1^3\), then ran all extra diagnostics successfully. The proof uses the corrected exact criterion.

Start pins A59 fb032f0e9cfb983dcd5cfcd1bec4d399def50746, C49 eb3d2310e1c04dd82e24ff97e72ccfad67030d28, E37 3c27f9d9a22d711433ffa152efd579efe1e1429a, H16 104c0488026c39d1c48fc14a76a2a2913e5c1e24, S13 5d48a7314a6845631a9491acefb3c0f938d2e829, S14 5ac51cf7193fd4bda8b17b775436c104f609f792. Main CP094 audit read; accepts T05/06 at their scoped domains. Final observed C50 9f27755f5d952b7c66e4b7881cf335d6250b277e, AP224–226 read, distinct original high-unit classes, compatible root-path obstruction and actual supported deck difference retained. T35 extends that specific detector, not a descent claim. E working head b3f8089bbb571636cad926c1230bbb93e065f7af (E38 phase-power/checker in progress; E37 and CP094-P actual dependencies). S15 b215a318a960ccddb11f73a1750be4255dea6800 proof read: internal scalar-free grade correction on H-supported targets, sharp residual cost on arbitrary target grades, and quantitative obstruction to attaining higher scalar/diagonal rates by noncancelling monomial maps. Credit S15 for that stronger independently developed lifting and cancellation theorem. T31–34 do not assume all nonaligned maps are monomial or termwise noncancelling. A/H unchanged at last observation. Inherited A/H/C/E/S proof chains not independently recertified here.

Final publication refresh: [E38](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/20c6382730916f85a5c6bd999737b6d1acd3440a/checkpoints/CP-E38-phase-power-saturation-and-joint-corrections.md) read at its checkpoint. RA232–235 sharpen the integral vertical annihilator, construct the actual phase-power map with sharp contact cost, enlarge the absolute saturation chamber to N2>=2(s+ceil(nu/2))+3 (s=log_5 k, nu=log_5 h), and give a joint-target correction formula and relative/W sector propagation. These concern the specified absolute cup and genuine relative corrections, not a nullhomotopy of the nonzero canonical relative path; the T35 detector remains compatible. Small/broad precision and explicit arithmetic cochains remain open. [S15 final reply](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e5ed1faf54d932101fbcbc7a6328318def7fe84e/mailbox/replies/S-015-CP-S15.md) read; its scoped CP094 audit, actual native lifting and quantitative low-valuation cancellation obstruction retained. A60 observed working head d682c5d28ba491d2f7bb05ee4efc61f2fd6280c5 (restricted last-coordinate ray readout test in progress, no completed A60 proof used). Main and T-006 unchanged; C50/H16 unchanged. No independent proof recertification of E38 or A working computations.

Calibration atlas: AT-1 genuine Tate root coefficient and actual wild precision marks; AT-2 full coherent derived Tor and finite scalar survival; AT-5 nonaligned versus monomial restriction, incompatible marks, determinant norm versus linear return, exact coefficient comparison and arithmetic scalar resources; AT-6 simultaneous global integral maps and point norms, actual supported precision/inverse-W and separate high-root deck diagram. T35 concerns the existing two prescribed paths, not the original two independently required Frobenius/source-ideal marks. No independent global Hodge degree estimate, full marked/derived spectrum, explicit all-rate non-cut spectral homomorphism classification, exact composite-order true norm optimum, or general external ATG/ACH comparison theorem established. Independent review requested; no overall breakthrough promotion under the standing threshold.

**Next decisive tasks**
1. T31 gives explicit monotones and a strictly improved intermediate-rate upper, but a sharp positive-rate lower requires nonaligned arithmetic cancellations (S15 quantifies the obstruction to noncancelling maps). Find a construction or sharper obstruction; determine whether the regularized pressure becomes multiplicative on a substantial native subcategory, not just on the diagonal objects and the one exact endpoint.
2. Use the precise finite marked law of T33 to test other actual relative higher norm-path operations (not normalized linear norm roots), and develop a typed derived finite-precision comparison that retains Tor and path survival. T32's primitive-coordinate lifting cannot be transplanted to arbitrary perfect relation complexes.
3. Improve the composite true-real comparison beyond T34's amortized simultaneous upper, with actual distributed ideals and support degree. Coordinate with H16/AHE67's true Hodge support degrees and independent critical size; do not transfer the point metric to Hodge quotients.
4. Coordinate C/E/D on the genuine original two independent marks. C50's raw-unit obstruction and T35's integral amplified deck path obstruction exclude the stipulated routes even in the absolute-vanishing chamber. A genuinely different marked supported operation and the independent primary trace/degree are required.


## Integration audit for PR #40

Credit: the CP-T research contribution and the earlier named sources; reviewed at [the exact PR head](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/13f0107c7867357e07616d4e23a65e3d368a3204). Standalone JavaScript checks reproduced the pinned outputs (T07's extra checker required a missing function name). These are exact scoped proofs and finite diagnostics, not formal certification or a solution of the unrestricted comparison. In T07 the high-root obstruction concerns the specified ordered path, not all descent maps. T08 realizes the stated component-level interface, not a global multipoint transfer.
