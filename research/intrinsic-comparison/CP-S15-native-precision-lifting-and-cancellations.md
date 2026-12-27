# CP-S15-F — Intrinsic grade correction at finite precision and a quantitative cancellation obstruction

S-015, F0.7b-M/T, independent audit and new proof on Main CP094, 5424fb5f2cf12c26c53321631d9df8d22c049423, issue #45. This note addresses the actual nonaligned finite/linear-precision comparison, not a reconstruction programme. The source is T01's genuine finite Tate multiplication tensor. We remove the external grade register in CP094-F1 on a substantial actual subcategory, quantify the exact uniform scalar for more general target grades, and show that monomial/termwise noncancelling comparison cannot realize an intermediate rate above T29's unit-clearing endpoint.

Direct inputs: [CP094-F1–F3](finite-precision-spectrum-and-equivariance.md), [T01/T3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/735a3f92665ba312e2f8386dc2519d17bfb1f78e/checkpoints/CP-T01-native-hopf-conductor-and-pressure.md), [T06/T26–30](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4f00ec085b2ba9b843d31b3e7d8278aee5a777bd/checkpoints/CP-T06-cost-sensitive-native-spectrum-and-tate-endpoints.md), [CP-S14-T](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5ac51cf7193fd4bda8b17b775436c104f609f792/research/intrinsic-comparison/CP-S14-low-clearing-tate-rate.md), T8's finite coefficient expansion. Credit A/C/E for the actual monic root and Tate geometry, T for the actual multiplication tensor and all-color endpoint, Main for the finite-precision expansion, grade register and diagonal criterion. For the sharp free-diagonal bound we use Lovasz–Sauermann, [A lower bound for the k-multicolored sum-free problem in Z_m^n, arXiv:1804.08837v2](https://arxiv.org/abs/1804.08837v2), Definition 1.1 and Theorems 1.2–1.3, PDF pp.1–2 (primary statements and pages rechecked). Their classical result is not claimed new. The lifting theorem below is elementary and does not rely on the general ATG/ACH, Fritz or Vrana theorems.

## 1. The actual coefficient and its internal unit grade tuples

Use N=p^a≥2, A=Z_p (the proof works over a DVR with the same root presentation), B=A[r]/(r^N-p), G=Z/N with deg r=1, and actual Tate coefficient
\[
E=\prod_{j=0}^{N-1} B[x_j]/(x_j^N-U^j),
\qquad \deg e_{j,i}=-Dji\quad \bmod N.
\]
Here U is the given invariant integral unit and D is the actual nome-depth parameter in the T01 convention. The relation X is the actual k-input multiplication tensor on the k dual sites and one output site, s=k+1≥2. Write h=gcd(N,D), H=D G=hG⊂G. Thus the original homogeneous basis grades of every site belong to H. All assertions concern the actual independent linear site maps and block direct sums of T21, not multiplicative maps preserving every unit or the original higher marked gauge.

Write B_L=B/(r^L), L≥1, or B_infty=B. All comparisons at L use this actual quotient ring; valuations of nonzero entries are root exponents in [0,L-1] (infinity for zero). The scalar alpha is invariant, and for our original-base cost convention alpha∈A. If finite, assume alpha nonzero modulo r^L when making a nondegeneracy assertion. A killed target gives a formal zero equality, not a nonzero comparison.

**Unit tuple property.** For every (a_1,...,a_s)∈H^s with sum zero in G, the actual tensor X has a unit-coefficient monomial with these site grades. Take the common top component j=1, choose i_\nu∈[0,N-1] satisfying D i_\nu=a_\nu for each input \nu=1,...,k, and let output index i_s be the residue of their sum modulo N. Then output grade -D i_s=a_s, and its coefficient is the actual unit
\[
 U^{\lfloor(\sum_{\nu=1}^k i_\nu)/N\rfloor}.
\]
It lies in A and remains invertible at every finite precision. This is the precise arithmetic mechanism that can supply grade shifts. It is not a strong-grading assertion for the entire Tate algebra (its top-zero component has only grade-zero monomials).

## 2. Bounded coefficient descent at every precision, including the nonflat quotients

Put S=⊕_{c∈H} B_c=A[w]/(w^{N/h}-p) with w=r^h. For finite precision L put S_L=S/(w^{ceil(L/h)}); for L=infty put S_infty=S. Under the original monic inclusion S_L is exactly the component of B_L of grades in H (equivalently of grade zero modulo h). It is a subring, with an S_L-linear retraction \(\epsilon:B_L\to S_L\) given by projecting to that summand. In particular epsilon(1)=1. Every element of B_L is a sum \(\sum_{j=0}^{h-1}r^j c_j\) with c_j in S_L. For L not divisible by h, some coefficients have annihilators; we do **not** assert this presentation is free. The actual monic bases show both the inclusion and the projection, because the r-exponents retained in S are precisely multiples of h below L. All assertions hold also for the complete ring before reduction.

Let Y be any actual grade-zero tensor on homogeneous finite free B_L-sites whose basis grades belong to H. Its coefficients, as well as X's and the coefficients of their powers, belong to S_L. Suppose that ungraded B_L-linear maps \(F_i\) give a comparison from J copies of X^q to alpha Y^q, q≥1. There are genuine **ungraded S_L-linear** maps from at most h^{s-1}J copies giving that same equality on the S_L monomial presentations.

Proof: on the first s-1 sites expand each actual matrix in the spanning family r^j with coefficients over S_L, choosing any such coefficients for every entry. For each tuple (j_1,...,j_{s-1}) use the corresponding coefficient maps on its own J-copy block, and on the last site use the entrywise map epsilon(r^{sum j_i} F_s). Expanding the restriction and applying epsilon is legitimate because every tensor coefficient and all other matrix entries in the expanded term lie in S_L. The resulting sum is exactly epsilon(alpha Y^q)=alpha Y^q. This uses only module generation and the actual retraction of 1, not flatness of B_L over S_L. The maps can be regarded again as maps of the original free B_L-modules by the given inclusion of the coefficient entries. This is T8's coefficient-expansion principle with a generating set instead of a free basis. It is particularly important at precision not divisible by h.

## 3. Native nonaligned lifting with no extra scalar on the actual H-supported domain

Let D_Y be the product of the site ranks of Y. At the same precision L, with all source and target basis grades in H, the following theorem holds.

**S15-F1.** If the ungraded comparison
\[
 J X^{\otimes q}\longrightarrow\alpha Y^{\otimes q}
\]
exists at precision L, then there is a genuine graded comparison
\[
 \big(N^{s-1}D_Y J\big)\, X^{\otimes(q+1)}
        \longrightarrow \alpha Y^{\otimes(q+1)}
 \tag{F1}
\]
with at most the displayed number of matching copies. The scalar is exactly the same, and the precision is exactly the same. No register tensor outside the actual Tate coefficient, no field of point values, no additional root extension or scalar clearing. There is no assumption of aligned site maps or of monomial form for the original comparison.

Proof. First apply §2, giving h^{s-1}J copies with entries over S_L. Decompose each map into its homogeneous degree shifts d_i∈H (project each coefficient on its unique required grade; the usual projection works over the truncated graded ring). Tensor the decompositions and project the given relation equality onto total grade zero. Since X^q and alpha Y^q are actual grade-zero tensors, the surviving tuples are exactly sum d_i=0. There are at most (N/h)^{s-1} such tuples.

For a fixed shift tuple and a nonzero coordinate term \(t\,y_1\otimes\cdots\otimes y_s\) of Y, let e_i be the grade of y_i. The coefficient t is homogeneous of grade -sum e_i. Choose auxiliary source grades
\[
 a_1=d_1+e_1+\deg t,\qquad
 a_i=d_i+e_i\ (i>1).
\]
They belong to H and have sum zero in G. By §1 choose one actual source monomial of X with these grades and coefficient an invariant unit u. At each auxiliary site select just that monomial coordinate and send it to y_i (to (t/u)y_1 at the first site), zero on every other coordinate. This auxiliary site map has shift -d_i, so tensoring it with the original shift-d_i map gives a **degree-zero** map on the (q+1)-st native tensor power. Its contribution is the corresponding original shift-tuple output tensored with the specified pure term of Y. All constructions are integral, including when t is nilpotent. Summing by block direct sums over all retained shift tuples and at most D_Y terms gives exactly alpha Y^{q+1}. The product of the two constant copy factors and D_Y is \(h^{s-1}(N/h)^{s-1}D_Y=N^{s-1}D_Y\). This verifies both the equality and the genuine grade-zero property. In particular it works for arbitrary mixing of all the original source basis coordinates.

This also gives the variant with target Y^q rather than Y^{q+1}, using an auxiliary grade tuple d_i and trivial target factor (no D_Y cost), if only the source amplification is allowed one extra factor. It is a literal construction of the register needed by CP094-F1 from X itself. For instance the auxiliary tensor with all grade tuples of H of sum zero is the sum of those unit monomial restrictions on matching copies of X; for each chosen grade tuple the coordinate maps themselves are grade zero after giving the target lines the selected grades. At h=1 this supplies the entire register; at h>1 it supplies the H-register and §2 handles the other coefficient shifts.

### Consequence at both sublinear and linear precision

At fixed N,s and fixed source X,target Y as above, consider achievable rates \((\lambda,\gamma,\rho)\): for every sufficiently large q there is an exact scalar comparison at actual precision L_q, scalar root depth c_q<L_q, copy count J_q, with \(L_q/q\to\lambda,\ c_q/q\to\gamma,\ \limsup q^{-1}\log J_q\le\rho\). The sequences may vary subject to these rates, and the scalar is from the original base. The same definition with exact integral comparison rather than finite truncation uses L_q=infty. On this domain the ungraded and genuinely graded achievable rate regions are **identical**, with no scalar resource lost. The reverse implication forgets grades. For the forward one apply F1 at q+1 using the same L_q,c_q; the one-factor and constant-copy loss change none of the rates, and c_q<L_q remains true. This is an existence theorem for rate regions, not a classification of all ungraded restrictions or a claim that the original marked homotopy is automatically preserved. For a rigidly prescribed precision sequence at each particular q, the same lifting works with L_{q+1} and the required scalar at input exponent q; one-step lookahead or appropriate slack is needed if only the comparisons at L_q are given. Do not silently use monotonicity of precision in the wrong direction.

In particular for primitive Y and a fixed arbitrary sequence L_n=o(n), the **unregistered native** sublinear-precision order with scalar 1 and exp(o(n)) copies is exactly the residue asymptotic restriction order on the underlying tensors. Necessity follows by reduction. Sufficiency uses CP094-F1's ungraded expansion at source exponent n-1 and actual requested precision L_n, for which L_n=o(n-1); apply F1 once to supply the extra target factor and grade correction. Both fixed and growing sublinear precision are covered. This strengthens the relaxed-register statement of CP094-F1 on the actual Tate-source domain. It also removes that particular grading obstruction at linear precision; the nonaligned ungraded linear-precision problem itself is still open.

## 4. General target grades: sharp uniform residual grade scalar

For an arbitrary actual grade-zero Y with homogeneous free site bases (not necessarily H-supported), skip §2. Decompose the given ungraded maps into shifts in all of G. Again retain tuples of total shift zero. For each pure term of Y form a_i as in §3, now possibly outside H. Put
\[
 \delta_i=[-a_i]_h,\qquad
 C_s(h)=s-\lceil s/h\rceil,\qquad
 B_*=\left\lceil h C_s(h)/N\right\rceil .
\]
Then \(\sum_i\delta_i\) is a multiple of h and at most \(h C_s(h)\). Add \(NB_*-\sum_i\delta_i\) to \(\delta_1\); this is a nonnegative multiple of h. Denote the corrected list by \(\delta'_i\). Now all \(a_i+\delta'_i\) belong to H and have total zero modulo N. Use §1 with these actual auxiliary grades. At site i multiply the auxiliary output used above by \(r^{\delta'_i}\). It still has degree shift -d_i because the source grade was increased by that amount. The common product factor is \(r^{NB_*}=p^{B_*}\). Thus the identical block construction gives an actual comparison of q+1 powers with at most \(N^{s-1}D_YJ\) copies and scalar \(p^{B_*}\alpha\), at the same precision. In the finite case this is a useful nonzero comparison only if the new scalar and actual target do not vanish. This proof includes \(h=N\) and \(h=1\); for h=1 the overhead is zero even for arbitrary target grades.

**Sharpness of the uniform original-base scalar.** Choose residues \(r_i∈[0,h-1]\) summing to \(hC_s(h)\), possible by the elementary capacity bound. Take a single free line at each target site of grade e_i with \([-e_i]_h=r_i\) and \(\sum e_i=0\bmod N\); start with e_i=-r_i and compensate the sum by an element of H at the first site. Let Y be the unit tensor on these lines. For \(q=N\) the ungraded scalar-one comparison X^q→Y^q exists by extraction of one unit coefficient. At q+1 the target grades equal e_i. Every source basis word in X^{q+1} has each grade in H, so every graded map entry into the i-th line has root valuation at least r_i. Every term of the output is divisible by \(r^{h C_s(h)}\), regardless of the number of copies or mixing. Consequently any nonzero original-base scalar giving the specified output has exponent at least \(B_*\). This holds integrally, or at a sufficiently large L for a nonzero output. It does not assert a positive overhead for every particular Y or q.

For the actual T01 depth channels D=2,10,4 at p=5, h=1,5,1 respectively for N≥5. Thus the two prime-to-five channels have zero scalar loss in this lift; the depth-five channel has zero loss on H-supported targets and otherwise only the precise rounded residual charge. For fixed s=3 and N≥25 the latter uniform exponent is 1, versus the general root-chart grade projection exponent s-ceil(s/N)=2. This is a genuine arithmetic improvement; independent splitting-deck descent not already built into the chosen category, original raw return and real metrics are still separate charges.

## 5. Quantitative obstruction to positive-rate improvement without low-valuation cancellations

We now treat the actual multiplication tensor X in its **original monomial basis**, where every nonzero structure coefficient is an invariant unit (a product of U powers on a common top tuple). Let s=ell≥3. Use q native powers, J matching copies, and arbitrary integral independent-site maps (graded or ungraded) at precision L, giving \(\alpha\Delta_b^{(s)}\) with \(c=v_r(\alpha)<L\). The target has b shared diagonal labels and trivial grades. The same argument applies to exact integral maps, with L=infty. Count an off-diagonal **position** in the output as requiring low-valuation cancellation if its prescribed value is zero but some term of the actual monomial expansion of the restriction has root valuation ≤c. This is a property of the specified native basis and maps, not an invariant of arbitrary basis changes.

Let
\[
 \Gamma=\Gamma_{N,s}=\min_{0<x\le1}
       \Big(\sum_{i=0}^{N-1}x^i\Big)x^{-(N-1)/s},
 \qquad K=(c+1)^s,\quad B_0=J N^q\Gamma^q .
\]
The following bound holds for every such comparison:
\[
 \boxed{
 \#\{\text{off-diagonal positions requiring low-valuation cancellation}\}
 \ \ge\ \max\left(0,\frac{b^2}{2 K B_0}-\frac b2\right).
 }                                                     \tag{F2}
\]
In particular a comparison with **no** such cancellation satisfies \(b\le K B_0\). For any linear or sublinear scalar depth c_q, and subexponential copies, the largest exponential output rate of the entire noncancelling class is exactly \(\log(N\Gamma)\), independent of the positive clearing budget. The lower is T29's unit monomial extraction; it has no off-diagonal contributions in this basis. This applies also at finite precision whenever the target scalar is nonzero. Thus positive intermediate-rate improvement requires low-valuation arithmetic cancellation in these original coordinates, whether the maps are graded or ungraded; merely allowing arbitrary coordinate selections, independent valuation rescalings, or individually vanishing off-diagonal terms cannot do it.

Proof. For every target label j choose one actual term in its diagonal coefficient sum of root valuation ≤c, which exists by the nonarchimedean triangle inequality (a sum of higher-valuation terms cannot equal the nonzero scalar). This selects one actual source basis word w_i(j) at every site, including its copy and top tuple, with nonzero source structure coefficient. Since that coefficient is a unit, the valuations \(a_i(j)\) of the corresponding site-map entries are nonnegative and sum ≤c. Partition the b labels by these tuples. There are at most K classes.

In one class of size v, form a hypergraph on the selected labels: for every nonconstant ordered s-tuple (j_1,...,j_s) in that class for which the source coefficient on (w_1(j_1),...,w_s(j_s)) is nonzero, insert the edge with vertex set the distinct labels of the tuple. Each such ordered tuple yields an actual off-diagonal output position whose selected contribution has valuation ≤c, since the valuation tuple is fixed. It is a nonzero term at the given precision and must cancel against other contributions (at least two terms of minimum valuation are required, whether or not that minimum equals c). The number e of distinct hyperedges is at most the number of these distinct positions. If no cancellation occurs, this hypergraph has no edges.

An independent vertex set I gives a free diagonal of the actual native monomial support. Indeed its selected site words are distinct at each site: if two labels shared one site word, interchange that occurrence in a selected diagonal term to obtain a nonconstant tuple with the same nonzero source coefficient. And every mixed tuple in I with a nonzero coefficient would give an edge. On each common source copy and top tuple the support of the multiplication is precisely addition in \((\mathbb Z/N)^q\) (use the negative output digit). Thus the independent set on that block is an s-colored sum-free set, in the exact sense of Definition 1.1 of Lovasz–Sauermann. Since N is a prime power, their Theorem 1.2 bounds its size by \(\Gamma^q\). Sum over J copies and N^q top tuples: the entire independent set has size at most B_0. Alternatively the elementary residue-field slice proof of T29 gives the same exponential bound with a harmless factor s; no asymptotic equality for general supports is assumed.

For a quantitative bound choose one distinct pair of vertices from each hyperedge. The resulting simple graph has at most e edges, and any graph independent set is a hypergraph independent set, hence has size ≤B_0. For a graph on v vertices with e' edges, a random ordering and selection of vertices preceding all their neighbors gives expected independent size \(\sum_j 1/(\deg(j)+1)\ge v^2/(2e'+v)\), by Cauchy–Schwarz. Therefore e≥(v^2/B_0-v)/2. Sum this over valuation classes. Off-diagonal positions from different classes are distinct. If the class sizes are v_j, \(\sum v_j=b\), then \(\sum v_j^2\ge b^2/K\). This proves F2 and the no-cancellation bound. The proof does not count the same vanishing tensor coefficient repeatedly for different selected contributions, and uses no bound on the number of individual terms in the actual maps.

Asymptotically put R_0=log(N Gamma). If \(\log J_q=o(q)\), \(\log(c_q+1)=o(q)\), and \(q^{-1}\log b_q\to R>R_0\), F2 implies at least \(\exp((2R-R_0-o(1))q)\) distinct off-diagonal coefficient positions requiring cancellation. This strengthens the qualitative obstruction to monomial-only constructions. It does not bound the real cost of those cancellations or rule out their existence (T8's higher-clearing maps do use cancellations in the original coordinates). The finite-only spectrum and the actual positive intermediate tradeoff remain unknown.

## 6. Scope and verification

S15-F1 and §4 are actual independent linear restrictions on the original ordinary free graded Tate coefficient. They do not transport arbitrary original marked identities, their Frobenius/W paths, or derived Tor. The auxiliary pure-term expansion generally changes such markings and may have large real operator norms; no true adelic metric bound or field-uniform estimate follows. All fixed-level constants are charged if N, arity or Y grows. F2 is a basis-specific obstruction to a broad concrete class, not a new spectral monotone or a no-go theorem for arbitrary cancellation.

The source of the new mathematical leverage is that X itself contains the necessary unit grade tuples, so an arbitrary exact nonaligned finite-precision comparison can be restored without postulating an extra register. The sharp residual scalar shows exactly when this fails on more general target grades. The cancellation count gives a necessary feature for any improvement of the intermediate Tate rate. These are native tests relevant to T-006 and D-014, not a new research line.

Exact tests and their limits are recorded in the accompanying checker and checkpoint; they do not prove the infinite results by sampling or recertify the full external or syntomic theorems.

## Integration note

Submitted by **@JoseBrox** through Support S-015 in [PR #46](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/46), whose reviewed head was `e5ed1faf54d932101fbcbc7a6328318def7fe84e`. Existing contributions and external mathematical credit above are retained. The standalone arithmetic replay matched the committed output byte for byte. S15-F1 and the sharp uniform residual charge are for the fixed ordinary free graded Tate coefficient and original truncated precision; they do not prove a general linear-precision classification or preserve higher marked/real data. F2 is a necessary cancellation count in the specified native basis, not an unrestricted no-go.

The finite cancellation bound also holds with the sharper count $K=\binom{c+s}{s}$: the selected integer valuation tuples have nonnegative entries of total at most $c$, so adding a nonnegative slack coordinate gives exactly this many possibilities. This refines the finite bound without changing its exponential endpoint.
