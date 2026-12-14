# AHE53 — Triangular metric restriction and exact minimizing ramified tensors

CP-H12 / H-010. Inputs actual AHE1–2/14–15/34–35, AHE38 (short integral rational basis), AHE41/45/48–50 and AHE52. Work on actual rational Frey curves and their charged stable fields. Independent review pending. No new conjectural lower bound.

## 1. Actual first coefficient controls the minimum to second order

Retain \(S_k,S^{[k]},s_0\) of AHE48; in particular the fractional coset in \(S^{[k]}\) is not presumed to consist of primitive integral sections. On the actual low-dyadic rational Frey stable field K write \(d=[K:\mathbf Q]\), \(\tau=A_{\rm raw}/\pi\), R and \(J_i\) as in AHE52, extending the definition to any fixed k. The relative coefficients of a primitive tensor in the actual s_0 frame satisfy the native local divisibility \(c_{i,v}=\lceil i\theta_v\rceil\) at odd bad places and the actual scale \(u^{2i}\) at good dyadic places. The corresponding global coefficient ideal in the raw generic frame contains
\[
 2^{2i}J_i\,\mathcal O_K .
\]
Indeed \(e_v d_{i,p}\ge c_{i,v}\) at every odd v, and \(2i\ge i(\kappa+2)/3\) at the dyadic places; all other places are good with the original frame. This pays the actual scaling cost. It is an inclusion, not an equality of arbitrary coefficient ideals.

By AHE38, d linearly independent algebraic integers have house at most rd(K). Their Z-span is a full sublattice of the Minkowski lattice; rounding coordinates in this basis covers the full Minkowski real space with house radius at most \(d\,\operatorname{rd}(K)/2\). This estimate does not need a bounded-index integral basis. The corresponding normalized RMS radius is no larger. Multiplying by the preceding integer gives an explicit covering radius for the actual coefficient ideal.

Choose the first coefficient of a tensor to realize the true minimum \(S^{[k]}\); such a coefficient exists by discreteness of the fractional affine lattice. The true orthogonal first component of its error has squared norm \(k(S^{[k]})^2\), since the contraction D_k is precisely the first orthogonal coefficient and has operator norm sqrt(k). In increasing order i=2,...,k, choose the next raw coefficient in its actual lattice to approximate the negative of the current orthogonal coefficient offset. This is ordinary affine lattice approximation in the Minkowski space, including the compatible complex-conjugate embeddings. The offset is already determined by the previous coefficients and the actual archimedean shear from s_0 to the orthogonal section. Its size does not affect the covering radius. In physical Hodge units the residual i-th coefficient has RMS at most \(2^{2i-1}d\,\operatorname{rd}(K)\tau^i J_i\); its squared norm contribution is divided by \(\binom{k}{i}\). Consequently
\[
 \boxed{
 0\le S_k^2-k(S^{[k]})^2
 \le \frac{d^2\operatorname{rd}(K)^2}{4}
      \sum_{i=2}^{k}\frac{2^{4i}(\tau^iJ_i)^2}{\binom{k}{i}} .}
 \tag{53.1}
\]
The first inequality is the actual AHE48 lower bound. This proof retains all conductor factors and the precise binomial quotient metric, does not extract any root field, and works for every permitted set of jumps. It also has the evident rational semistable variant in a global minimal frame without the dyadic factor.

For fixed K,k, \(\tau R\le1\), the right side is \(O_{K,k}((\tau^2 J_2)^2)\), since \(J_{i+1}/J_i\mid R\). On the low-dyadic fixed-field small-size families \(S\asymp_K\tau R\to0\) of AHE50, this is \(O_{K,k}(S^4)\). In odd k, AHE48's nonrational trace dispersion gives \(S^{[k]}\gg_{K,k} S\), so \(S_k=\sqrt k S^{[k]}(1+O_{K,k}(S^2))\). This is an asymptotic formula even when the fractional minimum differs from S.

There is an exact-minimizer restriction in even degrees as well. If the total first coefficient is rational t, the actual trace conditions are
\[
 t\equiv k r_p\bmod p\quad(p|R),\qquad
 t+k r\in u^2\mathcal O_{K,v}\quad(v|2).
\]
For even k, \(v_2(kr)\ge1+\kappa/2>\lambda\), so the dyadic condition is exactly \(t\equiv0\bmod2^{\lceil\lambda\rceil}\). Every such rational integer t occurs as total first coefficient of an actual tensor, since the other relative coefficients can be set to zero. This is an exact rational trace grid, not a claim that t/k is integral in U. If \(S^{[k]}=o(S)\) along a low-dyadic sequence with S tending to zero, (53.1) shows \(S_k=o(S)\). Any exact minimizing tensor must then have rational total first coefficient for all sufficiently late members: otherwise the AHE30.2 odd-residue dispersion on its total coefficient gives \(S_k\gg_{K,k}S\) by contraction. In particular in even degree the small exceptional regime reduces to the stated rational trace progression. More generally, if a quartic defect is smaller than a sufficiently small fixed multiple of \(\tau^3 Q_3\), where \(Q_i=\prod_{p\mid R,\ p\text{ unramified in }K}p^{\min_{v\mid p}\lceil i\theta_v\rceil}\), AHE49.3 and AHE52.3 show that its first three raw coefficients must be rational and its fourth nonrational. As clarified in AHE55, the threshold with \(J_3\) in place of \(Q_3\) follows up to a fixed field factor if the exponents agree above each unramified rational prime; with arbitrary varying jumps this substitution is not justified by the finitely many ramified primes alone. This follows from \(\tau R\le1\) and the decreasing coefficient scales, and includes the case of exact minima if they meet the indicated threshold. It is a structural restriction, not a proof that such tiny minima exist.

## 2. A certified exact closest-vector calculation

For the genuine high-dyadic rational deficit curve of H09/H11,
\[
 (L,R,H)=(121,48234375,48234496),\quad N=53130,\quad
 [a_1,a_2,a_3,a_4,a_6]=[1,12058654,0,364773376,0],
\]
the global primitive minimizing coefficient is 766084 in the minimal frame. In true units let \(y=s_0-s_\perp\) (signed scalar) and \(x=N A_{\min}/\pi\). We independently recalculate both using a 60-digit outward integer interval AGM with 20 iterations, the explicit AGM tail of AHE15, Machin's alternating-series pi interval and complementary Legendre identity enclosure. Recheck all actual node congruences, minimal invariants and the strict deficit/nearest-grid tests. The new intervals begin
\[
 y=-0.004606597446391591993686163895959629198944904\ldots,\quad
 x=0.069034591018987204038563557410211936333914479\ldots.
\]
The precise outward intervals are in minimize-output.txt.

For a uniform jump theta and degree k, put \(c_i=\lceil i\theta\rceil\), \(T=A_{\min}/\pi\). The **actual entire** primitive tensor lattice in the s_0 frame has integer grid variables \(m_i\), i=1,...,k, with \(m_0=1\) and raw coefficients \(N^{c_i}m_i\) in minimal cup-dual frames. Its physical squared norm is exactly
\[
 \mathcal E(m)^2=\sum_{i=1}^k
 \frac{1}{\binom{k}{i}}
 \left|\sum_{j=0}^i \binom{k-j}{i-j}
                 y^{i-j}T^j N^{c_j}m_j\right|^2 .
 \tag{53.2}
\]
This is the actual binomial shear of the Hermitian symmetric quotient metric; no normalized distance alone. A rounded triangular candidate supplies an initial upper bound. At each successive integer variable, the previously certified lower bound on the partial sum of squares plus the current upper bound gives a necessary finite interval for that variable. Using outward endpoints and a rigorous square-root bound, recursively enumerate all feasible integers. Every discarded branch has a rigorously larger lower bound or violates that necessary interval. Compare final interval costs strictly; the algorithm certifies uniqueness when successful, not only a floating-point Babai guess. In all six specified cases the final search visits a single possible leaf with the certified bound. The executable proof is computations/CP-H12/minimize.py; it independently verifies the metric quantities and all interval pruning.

In the table below the polynomials are in the shift from s_0, so adjoining a root supplies the actual primitive section after the charged stable extension. All four displayed non-pure polynomials are irreducible over Q by explicit irreducible reductions modulo 19 or 13, with independent finite-field power/GCD tests in the checker.

| degree | jump | unique grid (m_1,...,m_k) |
|---|---|---|
|3|1/5|(0,-710,-1678439)|
|3|1/2|(0,-710,-32)|
|3|4/5|(0,0,0)|
|4|1/5|(0,-1419,-6706665,-8915041392)|
|4|1/2|(0,-1419,-126,-166977)|
|4|4/5|(0,0,0,0)|

For the original half-weight cubic the actual unique minimizing shift polynomial is
\[
 X^3-37722300X+90329500800,\qquad
 S_3\in[0.007978860827180703969213,0.007978860827180703969214].
\]
Its Newton polygon at 5 is the single segment of slope -2/3; thus its extracted field is locally degree three and totally ramified there. At 3,7,11,23 the polygon has slopes -1 and -1/2 of lengths one and two. The actual field therefore cannot be unramified at all conductor primes, and has no linear factor over Q. Its polynomial discriminant is -5593211076630149280000; SymPy round_two reports field discriminant -123840185700 and index 212520, with exact square-index equality checked. The latter is a library maximal-order computation, not a separate proof of maximality. The local ramification obstruction is independent of it. For the 1/5 cubic, the exact minimizer is totally ramified at 2,3,5,11,23 by the single slope -1/3 at those primes.

For the half-weight quartic the actual unique minimizing polynomial is
\[
 X^4-75391470X^2+355672409400X-471342157971300,
\quad S_4\in[0.009213194892797519843873,0.009213194892797519843874].
\]
It is irreducible modulo 19. At each of 2,5,7,11,23 every local root has valuation 1/2 (single segment). Therefore every corresponding local ramification index is even; there is no unramified local factor at any of these primes. At 3 the single slope is -1, with no conclusion about unramifiedness. No maximal-order discriminant is claimed for this quartic (an exploratory SymPy round_two call failed with ClosureFailure; the rigorous Newton and finite-field certificates suffice). At jump 1/5 the quartic is totally ramified of degree four at 5,7,11,23. At jump 4/5 the exact minimizers in both degrees are instead the pure powers. All exact norms, shifts and slopes are recorded. The half-weight cubic example is a **counterexample about an exact minimizer**, not only the arbitrarily near-minimal perturbation of AHE50. It rules out a universal assertion that exact minimizers of these actual tensor problems always have linear factors or unramified root fields. It does not establish an infinite counterexample sequence, exclude a more special low-dyadic minimizer property, or prove that every permitted weight has this obstruction.

## 3. Limits

The stronger centered quartic and first-coefficient restriction isolate the remaining arithmetic of the actual fractional trace and higher coefficients. They do not prove a uniform strict-exponent lower bound for S on the conductor-deficit domain. In particular the low-dyadic AHE35/38 radical-growth equivalence barrier, AHE39's Pell growth gap and AHE40's minimizer-classification gap remain. No free root-field enlargement, determinant positivity axiom or original higher supported comparison is assumed.
