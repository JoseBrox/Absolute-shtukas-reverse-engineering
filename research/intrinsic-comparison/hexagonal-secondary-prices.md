# Quadratic ordered transport with a free packet and bounded secondary planes

Main/D · F0.7a / F0.7b · [Secondary arithmetic models](shift-products.md) · [Unrestricted two-packet comparison](product-prices.md)

Consider one unrestricted shift packet $E$ and any finite collection of independent secondary shift packets **on the CP120-X language**: on each secondary factor keep one unrestricted flag and two individual fixed cuts from two other colors. A column chooses one permitted flag on each factor (inactivity allowed); its reward is any decreasing function of its product mass coordinates. Columns may depend simultaneously on all their chosen factors. No common ordering of rewards between columns is required. All ranks, prices and allocations are those of CP121-U/T.

**Theorem.** For every feasible ordered allocation there is one transport for all primes with $L_B(d)\le C_2(B,w)$ under either hypothesis:

1. There are at most **36 secondary factors** (or at most 36 nontrivial plane factors in every positive-mass secondary model cell).
2. The total number of secondary factors is arbitrary, but each individual column depends on at most **five** of them.

Unlike the earlier ordered estimate CP120-X §3, these assertions allow arbitrary mixed down-sets in each column. They do **not** make a secondary packet unrestricted and do not resolve the quadratic conjecture for two completely unrestricted packets. Nor are 36 or five arithmetic impossibility thresholds.

## Reduction to a real metric problem on planes

For finite grids, CP120-X §2 represents the restricted secondary diagrams on lines and planes. In a plane each of the three flags is trivial or has one of the three intermediate lines $\mathbf Ze_1,\mathbf Ze_2,\mathbf Z(e_1+e_2)$. The primary decomposition argument gives the same limiting multiplicities at every fixed precision; the bases need not coincide across primes. For a finite number of factors, use the product cells with dimension weights. This is a fixed-precision reduction **before** summing prices. At a given prime and reward the determinant maximum of a direct sum is additive. Consequently the supremum of the price on the mixture is bounded by the mixture of the cell suprema. Rational prefix ranks add by the same dimension weights.

Fix a secondary cell. Keep a Euclidean metric of determinant one on each of its plane lattices, with unit metric on the lines. Expand along an adapted integral basis on each secondary flag and product cell. A mixed column now gives ordinary columns on the unrestricted $E$ with their own ordered reward profiles. Apply the scalar volume bound CP120-V §4. Within each $E$ atom a vector of a secondary bin enters after all strictly earlier bins of that same column in the product order; ties can be refined in any compatible order, including for inactive directions. By the earlier-vector subtraction argument of CP121-T §2, the selected-vector cost can be charged using real Gram–Schmidt **residuals**, even where an earlier vector was discarded. For several secondary factors the residual logs add by tensoring the coordinatewise triangular substitutions, as in CP121-T §8. The expanded row metric is the scalar row metric $M$ tensored with the cell metric. Its normalized covolume term is just $-\tfrac12\log\det M$ because the cell metric has unit covolume.

If $s_j$ is a column's selected fraction within the cell, each secondary frame vector is selected over at most its full $E$ mass. Thus the extra is bounded by the integral of the top fraction $s_j$ of that column's residual log lengths. No independence of the selected entries is asserted here. For a given cell, its normalized rational prefix ranks and hence $s_j$ do not depend on the integral adapted basis chosen inside each flag.

Suppose this reasoning gives, for every column in every cell, an expected extra at most $H(s_j)/4$, where the expectation allows random choices of metrics or axes, and $H$ is binary entropy in natural logs. Average the path bounds over these choices and over cells, keeping the scalar $M$ fixed. The same applies to a dominating path mixture for a general allocation by convexity of $L_B$ and concavity of $H$, as in [the mean-mass argument](quadratic-column-regime.md). Repeat for the reversed complementary path: the annihilators of a primitive three-line plane diagram are again such a diagram up to integral basis and orientations. The same bound holds at the complementary totals. Now optimize the scalar metrics as in CP121-T §6. The extra is at most $(A+A')/4$ at the mean masses, while the complementary-minor bound subtracts $\max(A,A')/2$. This gives the quadratic transport. Increasing grids and integrable rewards pass as in CP121-U/T.

## The hexagonal metric

Use in every plane the determinant-one Gram matrix
$$
          Q=\frac2{\sqrt3}
             \begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix}.
$$
Each of the three line generators has log length $\ell=\tfrac14\log(4/3)$ and is part of a basis consisting of two generators. The second Gram–Schmidt vector has log length $-\ell$ by the covolume. Even a trivial flag can be refined with such a basis. Consequently the distribution of residual lengths on a product cell with $k$ planes is $\ell S_k$ for a sum $S_k$ of $k$ independent fair signs; independence here is only the counting law of the tensor basis. Let $R_k(s)$ be the top-fraction integral of $S_k$. It increases with $k$ by conditional Jensen on stop losses (or by selecting the same events after adjoining a sign). One therefore needs just
$$
                 \log(4/3)R_{36}(s)\le H(s).
$$
The symmetric function $R_n$ is linear between binomial upper-tail masses $s=2^{-n}\sum_{i=0}^j\binom ni$. Concavity of $H$ reduces the check to their endpoints. There are 18 interior endpoints at or below $1/2$ for $n=36$. The [exact rational certificate](../../computations/check_plane_prices.py) proves the inequality at all 18 using the convergent $2\operatorname{artanh}$ series with explicit remainder, and verifies that the analogous bound at $37$ fails at $s=1/2$. This proves the first assertion.

## Many secondary factors, few active per column

Choose two of each plane's three lines uniformly as unimodular orthonormal axes, independently from plane to plane. For a given column using that plane, an omitted active line has Gram–Schmidt logs $\pm\tfrac12\log 2$ (take a chosen axis as complement); the other lines and inactive flags have an adapted orthonormal basis. With at most $k$ active secondary factors, its expected extra is at most
$$
 \tfrac12\log 2\,T_k(s),\qquad
 T_k(s)=3^{-k}\sum_{l=0}^k\binom kl 2^{k-l} R_l(s).
$$
Indeed, the omitted-active count on $j$ active planes is binomial $(j,1/3)$ and $j\le k$; adding dummy Bernoulli opportunities can only increase the bound. The selected fraction $s$ is invariant under the choices by the prefix-rank argument above. Other columns may use different active factors and receive different omitted counts; independence between columns is not needed to average their bounds.

For $k=5$ the seven positive breakpoints of $T_5$ up to $1/2$ are $1/32,1/16,1/8,3/16,1/4,5/16,1/2$. At them, respectively, the ratios $2T_5(s)/(4s(1-s))$ are
$$
 \frac{80}{93},\ \frac{3232}{3645},\ \frac{1574}{1701}, \frac{8720}{9477},\ \frac{1391}{1458},\ \frac{12256}{13365},\ \frac{1895}{1944}.
$$
All are less than one, and concavity extends the bound between breakpoints. Now $H(s)\ge 4(\log2)s(1-s)$: in the series for $\log2-H((1-x)/2)$ the nonnegative coefficients of even powers sum to $\log2$, so the series is at most $x^2\log2$ for $|x|\le1$. This proves $\tfrac12\log2\, T_5(s)\le H(s)/4$, as required. At $k=6$, $2T_6(1/2)=233/216>1$: this **particular** scalar certificate no longer suffices. The exact checker verifies the seven rational bounds and this comparison.

**Reproducibility and scope.** Run the linked checker with Python 3 and the standard library. The arithmetic comparison relies on CP120-X's proved line/plane scope and CP121-T's signed ordered projection lemma. The finite computations certify only the displayed scalar inequalities; neither these nor the scoped transport prove that full sixteen-letter frames have a common degree.
