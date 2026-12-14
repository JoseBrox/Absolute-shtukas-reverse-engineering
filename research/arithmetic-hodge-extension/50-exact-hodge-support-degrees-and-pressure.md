# AHE67 — Exact actual Hodge support degrees and a slope-normalized two-point comparison

CP-H16 / H-013 / F0.7b. Inputs AHE41/54/64, Main CP092-R/CP093-N and T05/T23's exact two-point pressure identity (credit T for the latter). New arithmetic degree theorem on the actual pure Hodge coefficient, with true quotient metrics, arbitrary permitted jumps and arbitrary number of bounded-degree tensor factors. No external multipoint ATG/ACH theorem or target height inequality assumed.

## 1. Actual filtration and individual line degrees

Let E/K be semistable on the actual Hodge-lattice hypotheses, with W,B, h=h_F, reduced conductor ideal I and \(\bar n=\log NI/[K:\mathbf Q]\). Use AHE41's genuine metrics and \(\deg W=h,\deg B=-h-\log\pi\), normalized by field degree. Fix actual permitted root jumps \(\theta_{a,v}\in(0,1)\) at each bad v, possibly unequal among factors, and positive symmetric degrees \(k_a\). Take products of the actual *free native* symmetric coefficients and optionally their native duals, coarsened **after** native convolution on a common root refinement. The separately evaluated ordinary products, with ordinary duals when specified, have the parallel calculation below. We are not replacing the full coherent derived specialization by its free image; this theorem concerns the explicitly specified free Hodge lattice diagram, and its application to a coherent diagram would require retaining AHE61/63's Tor.

Index each positive factor by j_a=i_a (number of W factors), and each dual factor by j_a=k_a-i_a (number of B-dual factors). In both cases increasing j_a increases the actual Hodge slope by \(2h+\log\pi\) before the finite carry and the binomial metric term. In an actual primitive section frame the positive monomial line is \(W^{i_a}B^{k_a-i_a}\) with metric scaled by \(\binom{k_a}{i_a}^{-1/2}\); the dual line is its dual with inverse metric. Its local signed root exponent is \(i_a\theta_{a,v}\) for positive and \(-i_a\theta_{a,v}\) for dual. On the product the free native-coarse exponent is the ceiling of the sum of those signed exponents. For the separately evaluated product it is the sum of the individual ceilings for positive factors and the negative ceilings for ordinary duals. Good places have zero exponents. In every case a unit increase of one j_a increases the finite exponent at each bad place by zero or one.

Let \(d_{\bf j}\) be the actual normalized degree of this monomial line using those finite exponents and the product of its true quotient line metrics. Thus for an all-positive product, writing \(K_{\rm tot}=\sum k_a\), it is exactly
\[
 d_{\bf j}=(2|{\bf j}|-K_{\rm tot})h-
       (K_{\rm tot}-|{\bf j}|)\log\pi-\bar c_{\bf j}
          +\tfrac12\sum_a\log\binom{k_a}{j_a}.              \tag{67.1}
\]
Here \(\bar c_{\bf j}\) is the normalized weighted prime sum of the actual local exponent, not the sum of fractional root weights. Dual factors use the corresponding negative of the untwisted line degrees and the inverse binomial metric, with the actual signed coarsening exponent as just specified. In both cases the one-step change of the binomial degree term is at least \(-\frac12\log k_a\). Hence if
\[
 g=2h+\log\pi-\bar n\ \ge\ \tfrac12\log\max_a k_a,       \tag{67.2}
\]
then \(d_{\bf j}\) is nondecreasing in every coordinate. This condition is automatic for degrees k_a<=9 in the strict conductor-deficit region \(\bar n<2h\); the hypothesis is on the maximum individual degree, not on total degree or number of tensor factors. Actual stable field and conductor charges remain as in AHE34–35/62.

Every upward-closed subset of the product index poset gives an actual rational subspace, spanned by the corresponding monomial lines in a primitive section frame. It is independent of the chosen section: a shear by W replaces each monomial by itself plus coordinatewise higher monomials. The dual case uses the reverse indexing just defined, with the same upper triangular property. At finite places its saturated intersection lattice is the direct sum of the indicated line lattices in that actual primitive frame. At infinity replace the section by the true orthogonal section; the span is unchanged, and the indicated monomials become orthogonal. Therefore for an increasing flag obtained by adding one monomial at a time in upper-closed order, every actual metric line subquotient is exactly the line whose degree is d_j. This is not a declaration that the original primitive integral frame is orthogonal.

## 2. Exact rank-wise maximal support degrees

Order the indices by descending d_j, breaking ties in a linear extension with higher coordinatewise indices first. Under (67.2) every prefix is upper-closed. Let the resulting degrees be d_1>=...>=d_N, N the product rank. The associated actual saturated flags F_r have degrees \(\sum_{a=1}^r d_a\).

For any saturated subspace H of rank r, intersect with the full flag. Its successive nonzero subquotients have rank one and inject into distinct flag line quotients. The injection at finite places can have an integral index, never a gain in degree. At infinity its metric operator norm is at most one: the quotient by H intersect the preceding step has distance at least the distance to the entire preceding step. The determinant degree of an exact flag with its induced quotient metrics is additive, by the ordinary determinant-line isometry. Thus the degree of H is at most the sum of the selected line degrees, which is at most the sum of the largest r. The actual F_r attains that bound. We have proved
\[
 \boxed{\max_{\operatorname{rank}H=r}\widehat{\deg}H
                    =\sum_{a=1}^r d_a.}                  \tag{67.3}
\]
The maximum is over actual saturated lattice subobjects with the true induced metrics, not all Hermitian metrics on their generic spans. This is an exact Harder--Narasimhan polygon (in the sense of the rank-wise maximum of degrees) for the stated pure Hodge product. It applies before/after free coarse convolution with their respective actual exponents. The proof is field-degree independent and works with any number of factors satisfying (67.2), even where the Hodge extension size is extremely small. It needs no positivity conjecture or orthogonal integral splitting.

If (67.2) fails, the same intersection argument with any upper-closed linear extension still proves the upper bound by the sum of the r largest line degrees, without asserting its attainability. This distinction matters for growing individual symmetric degrees.

## 3. Rank-aware true adelic pressure and a monoidal normalization

T05/T23 proves on actual two-point cut lattices with rank r and saturated supports U,V the identity
\[
 \sum_v n_v(P_v-H)=\frac{\lambda}{2}\log r
      -\frac{\lambda}{r}(\deg U+\deg V)+\sum_v n_v w_v J_v,
 \qquad J_v\ge0.
\]
Here all finite Smith and true archimedean singular values are those in the specified grouped-product metrics, and n_v are the normalized local weights of T23. We use this intrinsic proof, not an external comparison axiom. If the two groups are genuine Hodge products as above, (67.3) gives the **independently proved rank-aware lower bound**
\[
 \sum_v n_v(P_v-H)\ \ge\ \frac{\lambda}{2}\log r-
                 \frac{\lambda}{r}(D_E(r)+D_F(r)),        \tag{67.4}
\]
where D_E,D_F are the explicit top sums of the two groups' actual line degrees. There is no reference shear penalty. In particular the condition that *every* such nonzero tensor on the two generic groups satisfies \(\sum n_v(P_v-H)\ge0\) is exactly
\[
 d_1(E)+d_1(F)\le0
\]
on the monotone domain: sufficient by (67.4); necessary because a rank-one tensor in the actual top lines has zero centered dispersion terms and attains minus lambda times this sum by the product formula. This uses arbitrary rational tensors, with their actual norms; a claim restricted to one given marked tensor would not follow from the necessity argument.

There is a genuine monoidal line normalization on the chosen native free coefficient class. For each positive symmetric factor use its actual top native line \(W_M^{k_a}\), and for a native dual use its actual top line \(B^{-k_a}\). Twist by the corresponding native dual line with its true metric, then perform native convolution and take the actual coarse free lattice. The top line of the whole normalized product is the trivial line with degree zero. For both types of factor the normalized signed exponent of a monomial is \(-(k_a-j_a)\theta_{a,v}\); its true line-degree contribution apart from finite carry is \(-(k_a-j_a)(2h+\log\pi)\) plus the original signed binomial metric term. Thus for an arbitrary product, writing ell_a=k_a-j_a, its normalized line degree is bounded above by
\[
 -g\sum_a\ell_a+\tfrac12\sum_a\log\binom{k_a}{\ell_a}
 \ \le\ \sum_a \tfrac12\log\max_{0\le\ell\le k_a}
             \{\binom{k_a}{\ell}e^{-2g\ell}\}.             \tag{67.5}
\]
Indeed the coarsened exponent is \(-\lfloor\sum_a\ell_a\theta_{a,v}\rfloor\), so its contribution increases the degree by at most \(\bar n\sum\ell_a\); dual binomial terms are nonpositive and can safely be bounded by the positive terms. This line twist is the actual one on the native module, not an orthogonalization or arbitrary metric normalization. The analogous ordinary normalized product twists each evaluated group by its actual top evaluated line and uses the separately evaluated exponents. Its finite contribution differs from the native normalization by the actual ceiling carry; it satisfies the same upper bound. In particular twisting a whole coarsened native group by the dual of its own top evaluated line need not equal coarsening after the native twist; their finite exponents differ by zero or one. That correction must be retained.

Under (67.2), each term in the right of (67.5) is zero, since binom(k,ell)<=k^ell. Thus **every saturated subspace of every such normalized product has nonpositive degree**, by the flag argument. Direct sums with the actual orthogonal sum metric also have this property. On this genuine specified class, the two-point pressure has the uncorrected based-type nonnegative bound, in fact \(\sum n_v(P_v-H)\ge(\lambda/2)\log r\), without assuming standard based metrics or a free archimedean shear. This is a proved common two-point comparison domain on actual native Hodge coefficients, closed under the indicated tensor products and sums for a fixed E and degrees satisfying the condition. It is not a rigid category under literal duality without renormalizing the dual factors, or a full multipoint spectral theorem. For growing k_a outside the condition, (67.5) gives an explicit possible extra archimedean line-metric charge, bounded by \(\frac12\sum_a k_a\log(1+e^{-2g})\), from the binomial sum. This is a charged bound, not a replacement of the true original metric.

Importantly, the original untwisted comparison still has its original degree correction (67.4). Twisting by a line changes the actual support determinant and the true norm factors; to use a bound on normalized objects for the original tensor one must account for those line degrees and, when applicable, the finite native/coarse comparison of CP093-N. Thus this result explains when genuine two-point positivity is available on normalized Hodge data and exactly why it does not directly give independent positivity on the original supported coefficient. Its exact maximal degrees on the monotone domain are independent of the orthogonal-splitting defect S; they cannot supply the missing lower bound merely by being inserted into a determinant identity.

The checker verifies the monotone degree-change inequalities and normalized finite exponent bounds for mixed rational jumps, positive and dual factors, and the rank-wise sorted flag condition on representative small diagrams. The degree and pressure assertions above are algebraic/metric proofs with the actual filtration, not numerical approximations to periods. No original higher supported marks, canonical interior jump, or uniform critical lower size is asserted.
