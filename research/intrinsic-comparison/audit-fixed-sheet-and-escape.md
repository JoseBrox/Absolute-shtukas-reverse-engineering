# Independent audit: bounded summed costs, prescribed escapes, and fixed-sheet tightness

The moving-graph and fixed-parity sum-price constructions are valid in their respective restricted languages. They illustrate different Gaussian pair laws: the moving-graph binary signs are opposite, whereas the fixed parity sheet's distinct-edge signs have independent pair laws. Neither claims a simultaneous classical law for all chart flags or calibration of the full CP121-X diagram.

## 1. Same-laws graph escape and arbitrary prescribed single charges

The shift examples give the full integral Smith lists advertised in the graph note. The first $N-1$ columns of $2I-T$ have a unit minor on the last $N-1$ rows; the determinant is $2^N-1$ or $2^N$; the last-column repair gives a unit determinant. The cut is full, high, or empty in each ordinary scalar cell. Only the both-high cells can have charged torsion. In the Gaussian limit their mass $w$ is positive; the limiting rank-normalized cost gap is $w\log 2/2$. Rank and fixed-depth closeness is stronger than pointwise for this example: after dividing lengths by depth the error is at most $w_N/(2N)$ simultaneously for every prime and depth. The same uniform type of estimate holds for every fixed naturally flagged scalar/primitive test by rank-distance Lipschitz bounds. It yields neither tightness nor convergence of the total cost.

The repaired sequence has the same full arithmetic as scalar refinement of a **fixed** rank-two core, with no growing basis effect. In fact, $T'-2I$ is unimodular and
\[
   (x,y)\longmapsto (x,A(y-2x)+2x),\qquad A=-(T'-2I)^{-1},
\]
carries the three marked primitive spaces $\Gamma(2I),\Gamma(T'),0\oplus\mathbb Z^N$ to $\Gamma(2I),\Gamma(I),0\oplus\mathbb Z^N$. This is $N$ copies of one rank-two core. Thus fixed-core convergence and moving-core escape can be compared in the *exact same* restricted rational and Gaussian laws, not merely in analogous models. Single-frame arithmetic is preserved because only one shared graph is visible in a frame and its vertical complement is fixed by the elementary transvection.

There is also direct numerical control of the escaping factor, not just the divisors of a shift determinant. Fix a radix $k\ge2$ and write a prescribed positive integer $m$ as digits $b_1,\ldots,b_L$ in that radix. On generators
\[
    y_0,\ldots,y_L,\ x_1,\ldots,x_L
\]
use relation columns
\[
 y_j-y_{j-1},\qquad x_j-kx_{j-1}-b_jy_j\quad(j=1,\ldots,L;\ x_0=0),
 \qquad x_L.
\]
The square presentation $P$ has size $n=2L+1$. Its first $2L$ relations are unit substitutions and yield the free generator $y_0$; the last relation becomes $m y_0$. Hence its Smith matrix is $[1]^{2L}\oplus[m]$. Replace just the last column by $y_0$ to get a unimodular presentation $P'$. The absolute column and row sums of both matrices are bounded by $2k$ and $k+1$, respectively; thus their Euclidean norms are at most $\sqrt{2k(k+1)}$, uniformly in $m$. With $T=2I-P$, $T'=2I-P'$, the graph construction has the same uniform norm and rank-one perturbation controls, and just the one prescribed charge in the both-high cell. For example choose one prime $m_L$ in each interval $(2^{L-1},2^L)$, which exists by Bertrand's postulate for $L\ge2$. For $k=2$ the only exceptional prime at that stage is exactly $m_L$, the fixed-prime charges are eventually zero, and the limiting cost is $w\log 2/4$. Prescribed single-prime depth sequences follow by choosing $m$ to be a prime power; disjoint blocks permit mixing finitely many such charges without changing the normalized rational sign law. This construction is separate from the fixed four-edge TU scalar language.

In general, under pointwise convergence of normalized nonnegative Smith layers, weighted $\ell^1$ convergence is equivalent to convergence of their total weighted masses (discrete Scheffé) and to joint tail tightness across a finite prime set and finitely many depths there. A uniform upper bound for those masses is not enough.

## 2. Fixed parity sheet: a quantitative mesh rate

The two-edge rational laws use no fictitious simultaneous splitting of the six marks. For adjacent edges the one-particle planes described in the sheet note have primitive join, and the two-particle planes have primitive common line and full join; occupancy three contributes its one common line. Thus the two positive steps have primitive join, intersection mass $1/4$, and one integral common two-flag splitting with four equal masses. Opposite edge flags split by independent product factors. Separate independent half-normal variables turn the signs into independent standard normal pairs. The ordinary scalar centers have their stated joint-normal covariance. These are only pair laws. All finite scalar and primitive template calculations use the existing integral sheet directly.

The sheet's uniform degree convergence has a simple quantitative proof. Midpoint-quantile equally weighted sampling of a continuous scalar CDF at size $N_i$ has Kolmogorov discrepancy at most $1/(2N_i)$ for either a left- or right-closed half-line probability. Replace the finitely many scalar coordinates by their limit laws one at a time, conditioning on the others. Each endpoint comparison for a cut changes at most once along the current scalar axis (it is affine), with at most $K_i$ nonconstant comparison breakpoints in all. The state word is constant on the intervals between these breakpoints, and singleton endpoints can be treated separately. Each interval or singleton probability changes by at most $1/N_i$. The conditional $\ell^1$ state-law error is at most $(2K_i+1)/N_i$ for an active coordinate; inactive coordinates give zero. Add these bounds. This is uniform over every choice of thresholds, even with finite-stage ties. Multiplying by the largest fixed template cost yields an explicit $O(\sum_i K_i/N_i)$ rate for the weighted joint prime-depth array. No density bound or tail estimate is needed for this affine finite-state claim. The same principle gives uniform approximation over unbounded ordered reward vectors for **arithmetic penalties** of a fixed template family: each template has a finite, reward-independent bound by subset-sum saturation costs.

## 3. Fixed parity sheet: total row-normalized TU bound but no row-uniform tails

There is a universal upper bound independent of the number of scalar rows or columns for raw totally unimodular scalar matrices $B$, with the fixed parity sheet and its whole/empty/high columns. To see this, expand the determinant of any raw square minor by writing each selected tensor column $b_j\otimes u$ as $\sum_a u_a(b_j\otimes e_a)$ in the standard residual basis. Every term groups by residual coordinate into a zero determinant or a signed product of ordinary scalar minors of $B$: group rows and columns by residual coordinate, taking zero if the block counts differ. Scalar minors have modulus at most one, including a repeated scalar column (which contributes zero). Hence the determinant is bounded by the product of the selected residual-column $\ell^1$ norms. Any maximal nonzero minor bounds the gcd of all such minors and therefore bounds the image-saturation torsion.

For the binary positive parity half, every occupation basis column is a singleton or a sum of two standard vectors; the whole sheet uses standard singleton columns. Each occupied sector of the raw map is independent. At occupancy zero and four there are only singleton columns and the matrices are TU, so no torsion. At occupancies one, two and three the combined target dimension is $14r$ for $r$ scalar rows, and each selected column norm is at most two. Consequently the raw normalized log-prime sum per full target dimension is at most
\[
                 \frac{14r\log 2}{16r}=\frac78\log 2 ,
\]
conditional on every scalar state and after averaging. This estimate is not claimed sharp and does not substitute for a bound on undeclared primitive transformations or arbitrary scalar arrays.

In contrast, the row-normalized family is **not** tight in primes or depths when the TU scalar array is allowed to vary, even with this single fixed Gaussian sheet. The four-cycle balanced occurrence encoding uses at most $6\lfloor\log_2 m\rfloor-1$ scalar rows for a prescribed $\mathbb Z/m$. The very same all-high state on its four edges has a fixed positive Gaussian mass $q_*$. For arbitrarily large prime $m=P$, its odd-primary torsion gives fresh-prime contribution at least
\[
       q_*\,\frac{\log P}{16r}\ \ge\ q_*\,\frac{\log2}{96}.
\]
Every other cell contributes nonnegative cost. For $m=2^d$ use pure doubling relations: each is a balanced relation with four signed occurrences after including the dummy variable. Thus $r=4d-1$, and the contribution in the layers above any fixed depth $H$ is at least $q_*(d-H)\log2/(16r)$ for $d>H$. Its limit inferior as $d\to\infty$ is at least $q_*\log2/64$. Fixed-test uniform convergence in thresholds, uniform total row-normalized bounds over raw TU arrays, and failure of uniform prime/depth tightness over those arrays can therefore all hold on the very same fixed finite Gaussian sheet.

**Independent checks.** The [prescribed sparse Smith checker](../../computations/audit_prescribed_sparse_escape.py) tested 51 integer/radix pairs, comparing exact Smith form of the sparse matrix, its unit repair, the full graph matrix on smaller cases, and row/column bounds. The original finite checks were rerun: 44 shift/repair Smith forms in two algorithms and 108 exact scalar-cell comparisons; 15 fixed-sheet pair joins and 63 occurring patterns across 256 scalar cells. These checks do not replace the analytic mixture arguments or the integral determinant bounds.
