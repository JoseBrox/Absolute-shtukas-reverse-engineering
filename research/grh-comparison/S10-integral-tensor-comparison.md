# CP-S10-M — Integral, phase-sensitive arithmetic tensor comparison

New elementary results for F0.5c, F0.7a, BN-01 and BN-11. These do not assume any announced Diophantine inequality, modular spectral flat, adelic spectral functional or unproved absolute-shtuka identification. They strengthen particular **interfaces** of the December arithmetic tensor geometry, not the entire theory. Applications to existing arithmetic-surface metrics, supported coefficients, Frobenius comparisons and the original marked degree are explicitly conditional on the actual identifications and budgets. See [CP-S10 audit](../../checkpoints/CP-S10-arithmetic-tensor-foundations.md).

Sources: OpenAI, [Arithmetic tensor geometry, 11 December 2026](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), especially §2 (432–581), §§6–8, Appendix A (6988–7398), Appendix B (7399–8040). The integral nerve is the project's [AKS19](86-global-kummer-root-stack-and-degree.md#aks19-exact-tensor-nerve-comparison-and-bounded-graded-coarse-descent), not a newly invented replacement. The interval decomposition extends [CP085-S](113-interval-width-rank-one-semistability.md). The new elementary arguments below are Support's deductions; no novelty priority claim for the classical tools.

## S10.1 — Two simultaneous errors over all places, with the full determinantal profile

Fix a number field K, with local degree weights w_v=[K_v:Q_v]/[K:Q], and absolute values extending the usual ones on Q. At a finite place over p use the integer-valued valuation ord_v and put tau_v=log(p)/e_v. Thus log|x|_v=-tau_v ord_v(x), in natural logs. Choose matrices of the same format over K with

$$
B=Y-E=Z+G.
$$

At every finite place suppose G has entries in the ideal of exponent q_v, and Z has entries in the fractional ideal of exponent -b_v, where q_v,b_v are nonnegative integers of finite support. Let a_{v,1}<=...<=a_{v,R} denote the Smith exponents of Z at v, where R is its rank over K. Append +infinity up to the smaller matrix dimension. Use the actual DVR lattices in this assertion (equivalently, integral bases of source and target after localization).

**Theorem.** For every s up to the smaller matrix dimension, every s-minor of B has valuation at least

$$
L_v(s)=\sum_{j=1}^s\min(a_{v,j},q_v).
$$

For a fixed place and fixed Z the bound is sharp as G ranges over matrices in the indicated ideal; indeed all the minima for s are attained by one such perturbation at that place. This does not assert simultaneous attainability subject to any imposed archimedean error conditions.

Proof: apply unimodular integral changes of basis giving the fractional Smith diagonal of Z. These preserve the ideal of allowed G, and preserve the fractional ideal of s-minors by Cauchy–Binet and the inverse changes of basis. In the new coordinates the first R rows of B have factors of valuations min(a_j,q_v); all remaining rows have factors of valuation q_v. The sum of the s smallest row exponents is L_v(s). For sharpness, replace each diagonal entry whose exponent exceeds q_v (including a zero in a diagonal position) by an element of exponent q_v, and keep the others. The resulting difference from Z has the required divisibility. Undo the two changes of basis.

Suppose B has rank at least s. Choose **one** nonzero s-minor across K, indexed by fixed row and column subsets I,J. The product formula gives

$$
\sum_{v\text{ finite}}w_v\tau_v L_v(s)
 \le \sum_{v\mid\infty}w_v\log|\det B_{I,J}|_v
 \le \sum_{v\mid\infty}w_v\sum_{j=1}^s\log\sigma_j(B_v).
\tag{1}
$$

Here the singular values are in decreasing order, for the standard Euclidean or Hermitian metrics in the chosen bases. The last inequality is the operator norm bound on the exterior power. One may instead bound each minor by (its Frobenius norm/sqrt(s))^s. Crucially, one must not independently choose different nonzero minors in different completions and apply the product formula as if these were the same scalar.

If all that is known is R and b_v, put

$$
 Q=\sum_{v\text{ finite}}w_v\tau_v q_v,\qquad
 D=\sum_{v\text{ finite}}w_v\tau_v b_v .
$$

When R<=s, (1) implies

$$
 sQ-R(Q+D)\le\sum_{v\mid\infty}w_v\log|\det B_{I,J}|_v.
\tag{2}
$$

This coarsening is sometimes useful but throws away the additional information in L_v(s). In particular, even if a congruence preserves rational rank, it can alter the determinant budget. The local profile theorem works independently of the global product formula and permits retaining other local coefficient metrics by charging the actual changes of bases.

### A phase-sensitive robust rank theorem

The target Y below is the actual coefficient array, not its unsigned support. This extends the two-error rank estimate of ATG §2 to quadratic phases, arbitrary finite abelian codes, arbitrary number fields, and simultaneous finite places. It is not a new semiring comparison theorem.

Use the phase-code notation of S10.2. The cut matrix Y has r=r_0 m nonzero singular values, all equal to sqrt(|C|/r) at every embedding, and its nonzero blocks have a perfect m-by-m character matrix with each row repeated u_0 times and each column repeated v_0 times. Assume

$$
 \sum_{v\mid\infty}w_v\|E_v\|_F^2\le\epsilon^2 |C|,
 \quad 0\le\epsilon<1,\quad Q+D>0.
$$

Then the rank of the full Z is at least

$$
(1-\epsilon^2)r
 \frac{\big[Q-\frac12\log m-\log(1+\epsilon/\sqrt{1-\epsilon^2})\big]_+}{Q+D}.
\tag{3}
$$

Choose, in every state block, one representative of each repeated-row class and one of each repeated-column class, independently uniformly, but use the **same choices at all embeddings and finite places**. Ignore zero rows/columns of Y. Every retained candidate entry has probability 1/(u_0 v_0) of selection. The expected weighted squared Frobenius error of the resulting r-by-r submatrix is at most epsilon^2 |C|/(u_0 v_0)=epsilon^2 mr. Fix one choice achieving the bound. The selected Y' is block diagonal, each block a character matrix up to unit diagonal multipliers, and Y'^*Y'=m I at every embedding. For B'=Y'-E', write s=rank B'. The error on the kernel of B' has squared norm m(r-s) at every embedding, so s>=(1-epsilon^2)r.

Choose a nonzero s-minor of B' over K, again one choice globally. The corresponding minor of Y' has Frobenius norm at most sqrt(ms), since each row has at most m entries of modulus one. Write epsilon_v=||E'_v||_F/sqrt(mr); its weighted square mean is <=epsilon^2. The determinant upper bound and Jensen's inequality, followed by Cauchy–Schwarz, yield

$$
\sum_\infty w_v\log|\det B'_{I,J}|_v
 \le s\left(\tfrac12\log m+\log(1+\epsilon\sqrt{r/s})\right).
$$

Apply (2) to this submatrix; its Z' has rank <=R. If R>s, the claimed bound is automatic. Otherwise (2) remains true with R in place of rank Z'. When the bracket in (3) is positive, use s>=(1-epsilon^2)r in both factors; when it is nonpositive the assertion is vacuous. This proves (3). For unsigned code tensors take m=1, and for products of shared labels over Q with a single dyadic denominator and divisible error this recovers the source bound, with natural logs instead of base two. A bound on the error at only one embedding is not sufficient for this proof; the missing conjugate bounds must be obtained by a genuine trace or a specified estimate.

## S10.2 — Code cuts with quadratic Kummer phases

Let C be a subgroup of a product of finite abelian groups A_j, and let q:C→mu_M(K) be a function with q(0)=1 and polarization

$$
 b(c,d)=q(c+d)/(q(c)q(d))
$$

a bicharacter. In characteristic zero consider the array with coefficient q(c) on each c in C and zero otherwise. For a cut into S and its complement T define the two subgroups

$$
 U=C\cap(\prod_{j\in S}A_j\times0),\qquad
 V=C\cap(0\times\prod_{j\in T}A_j).
$$

The state classes are C/(U+V), with number r_0=|C|/(|U||V|). Put U_0=ker(b(-,V)|_U), V_0=ker(b(U,-)|_V). The induced pairing on U/U_0 and V/V_0 is perfect into roots of unity; their common order is m. Indeed both groups inject into the character group of the other, whose order is that of the other because the quotient exponents divide M. Equality follows and the pairing identifies each with the dual of the other.

In a state class with representative c_0 the rows and columns form a rectangle parametrized by U,V. Its entries are

$$
 q(c_0)q(u)b(c_0,u)\,q(v)b(c_0,v)\,b(u,v).
$$

The first five factors, including the constant, can be removed by diagonal unit changes of rows and columns. Distinct states use disjoint sets of rows and columns: shared row or column implies the difference of the corresponding codewords is in V or U respectively. The remaining matrix is the Fourier matrix of U/U_0, with rows repeated |U_0| times and columns repeated |V_0| times. This proves the following exact claims.

- Rank over K is r=r_0 m. All nonzero singular values at every archimedean embedding are sqrt(|U||V|/m), with multiplicity r, since a perfect character table of order m has Gram matrix mI and repeated rows/columns multiply the squared singular values by |U_0||V_0|.
- Over each finite DVR with the given roots of unity, subtract the repeated rows and columns. The nonzero Smith exponents are exactly those of that Fourier matrix, repeated r_0 times. They are computable by the next theorem, and the rank of reduction at residue characteristic p is r_0 m_{p'}, where m_{p'} is the prime-to-p part of m.
- The unphased Gaussian code formula in ATG Appendix A uses r_0, not r_0 m. For a concrete negative control take C=(Z/N)^2 with q(x,y)=zeta_N^{xy}. The unsigned cut has rank one, the phase-sensitive cut rank N, and the wild p-power reduction can have rank one again. Neither rational rank nor unphased support recovers the local integral determinant or primitive phase.

Here a separable character gauge (a product of local unit factors) is harmless for these ranks and Smith exponents; genuinely coupled phases need not be. No claim is made that the Gaussian spectral-price formula itself holds for arbitrary phase tensors. This construction is a cut-level benchmark and a source of examples that a proposed signed extension of that theorem must pass.

The standard saturated image/quotient determinant norm of this cut matrix has finite log contribution minus the sum of its nonzero Smith exponents weighted by w_v tau_v; the archimedean log contribution is the sum of logs of its nonzero singular values. By S10.3, the finite sum is -r log(m)/2, while the archimedean sum is r log(|U||V|/m)/2. Hence their signed total is

$$
 \frac r2\log(|U_0||V_0|).
$$

This identity uses standard coordinate lattices and metrics, not arbitrary marked lattice metrics. Even when the signed sum vanishes (pure Fourier), the two unsigned norm costs can grow. In particular a determinant product formula cannot justify a cheap two-sided comparison.

## S10.3 — Exact wild Fourier and root-nerve Smith spectrum

Let O be a characteristic-zero DVR of residue characteristic p containing a primitive Nth root of unity zeta, with N=t p^a, (t,p)=1. Let z be a nonzero element of O. Consider the actual evaluation map

$$
 O[X]/(X^N-z^N)\longrightarrow O^N,\qquad
 f\longmapsto(f(z\zeta^i))_{0\le i<N}.
$$

Over its fraction field this is an isomorphism. Use the monomial basis on the left and the standard coordinate basis on the right. The exact ordered Smith exponents, numbered 0<=j<N, are

$$
 s_j=j\,\operatorname{ord}(z)+c\left(\left\lfloor j/t\right\rfloor+
 \sum_{b=1}^{a-1}(p^b-p^{b-1})\left\lfloor j/(tp^b)\right\rfloor\right),
 \quad c=\operatorname{ord}(p)/\varphi(p^a).
\tag{4}
$$

For a=0 omit the entire term involving c. The formula includes N=1 and z=1. In particular

$$
 s_{N-1}=(N-1)\operatorname{ord}(z)+\operatorname{ord}(N),\qquad
 s_j+s_{N-1-j}=s_{N-1},\qquad
 \sum_j s_j=\tfrac N2s_{N-1}.
\tag{5}
$$

Proof: change from monomials to the monic Newton polynomials P_j(X)=prod_{0<=k<j}(X-z zeta^k). This is an integral triangular column change with diagonal one. The evaluation matrix is lower triangular. Its jth diagonal is d_j=z^j prod_{k<j}(zeta^j-zeta^k). For i>=j, the nonzero factors of P_j(z zeta^i) correspond to the j consecutive exponents i-j+1,...,i. The valuation of 1-zeta^l is zero unless t divides l; if t divides l it is c p^{ord_p(l/t)} for 1<=l<N. This follows from the tame reduction of the prime-to-p roots and the standard cyclotomic ramification valuation: the primitive p^d-root has 1 minus that root of valuation ord(p)/phi(p^d), by the Eisenstein polynomial Phi_{p^d}(1-X). Every interval of j consecutive integers contains at least floor(j/(tp^b)) multiples of tp^b, with simultaneous equality on 1,...,j. Summation gives (4), and proves divisibility of every entry in column j by d_j. Dividing each column by its diagonal therefore gives a lower triangular **unimodular** matrix, so these diagonal entries are indeed the Smith factors, since the valuations in (4) are nondecreasing. The maximum is the valuation of the derivative N(z zeta^i)^{N-1}; the mirror identity follows since ord(1-zeta^l)=ord(1-zeta^{N-l}). This proves (5).

For an arbitrary finite abelian group A of order m, its perfect character matrix in a cyclic decomposition is a Kronecker product of these matrices with z=1. Tensor the unimodular changes of bases. Thus the Smith exponents are the sums of the cyclic exponents, sorted. They have sum m ord(m)/2, largest ord(m), and exactly |A_{p'}| of them vanish. This supplies every finite assertion used in S10.2, including mixed tame and wild groups.

There is also a natural dual description. For H=O[X]/(X^N-z^N) in its split generic algebra K^N, let H^vee denote its trace-dual lattice, and let P=X^N-z^N. Then H^vee=P'(X)^{-1}H. Indeed the trace of f/P' for deg f<N is the leading coefficient of f, by Lagrange interpolation; reducing monomials modulo P shows integrality of all pairings and gives a perfect anti-triangular duality between the polynomial basis and this scaled basis. This is the codifferent of the **order**, not the field different of an auxiliary splitting field. Since O^N is self-dual for the split trace pairing, the pairing between H^vee/O^N and O^N/H with values in K/O is perfect. The derivative scales by a constant valuation s_{N-1} at all split coordinates. This gives another interpretation of the mirror symmetry, and supplies a compatible record of the different and both paired torsion quotients. The map retains the full valuation of z, not just its reduction or the size of the reduced support.

### Apply to the actual AKS19 root stack

In AKS19 the local DVR A has uniformizer pi and B=A[z]/(z^N-pi); the tensor-to-group-scheme-action nerve in degree q has map on the chart

$$
 B^{\otimes_A(q+1)}\longrightarrow B[w_1,\ldots,w_q]/(w_i^N-1),
 \qquad z_i\longmapsto z w_i\quad(i>0).
$$

This is already an exact diagonal comparison of finite free B-modules, with exponents sum_i j_i, 0<=j_i<N, in the z-valuation. The diagonalizable grading in AKS19 has a natural one-prime quasi-inverse on genuinely graded coefficients. It is **not** evaluation at the geometric points of a constant group scheme.

Base-change these actual two rings along the first B-factor to a DVR O containing the chosen roots. Now additionally evaluate the action variables at all q-tuples of zeta^i. The composite with the original tensor nerve is precisely a q-fold Kronecker product of (4). It has rank N^q and Smith exponents

$$
 \left\{\sum_{\ell=1}^{q}s_{j_\ell}:0\le j_\ell<N\right\}.
$$

The maximum (annihilator exponent of its cokernel) is q((N-1)ord(z)+ord(N)), and the sum of the exponents is (q N^q/2)((N-1)ord(z)+ord(N)). Normalize the length by N^q ord(pi), using ord(pi)=N ord(z). The per-rank comparison charge is exactly

$$
 \frac q2\left(1-\frac1N+\frac{\operatorname{ord}(N)}{\operatorname{ord}(\pi)}\right).
\tag{6}
$$

The first term is the original tensor-to-action nerve charge. The **additional** charge for replacing the group-scheme ring by its split point values is q ord(N)/(2 ord(pi)). For A=Z_p and N=p^a this is qa/2 (in units log p); it is unbounded in wild level. Before the further evaluation, reduction of the original diagonal comparison has rank one if z is a nonunit. The action evaluation itself reduces to rank t^q, and the composite reduces to rank one. At q=0 the formula gives the identity as it should.

This does not contradict AKS19's uniform pi-inverse on the genuine equivariant graded modules. It measures a different additional map, and proves an obstruction to treating that replacement as uniformly affordable, even for the finite algebra itself. To import the complex character/Fourier operations of ATG or ACH, a candidate actual coefficient comparison must either remain group-scheme graded throughout, explicitly absorb this exact wild cost, or exhibit a genuine paired cancellation on the original supported mapping complexes. One cannot infer such cancellation from generic invertibility, generic ranks, or the bare trace product formula. Compatibility of the two native Frobenius endpoints and of the two marked cup homotopies remains a separate requirement. Equations (4)–(6) identify a concrete benchmark, including its nonzero integral kernel/cokernel profile on reduction, on precisely the existing root nerve.

## S10.4 — The integral and Hermitian two-flag decomposition

Let L be a projective torsion-free O_K-lattice in V⊂K^d, with specified Hermitian metrics on V at the archimedean places, for example induced by an ambient metric. Write V_{ij}=V intersect the coordinate subspace on the interval [i,j], L_{ij}=L intersect V_{ij}; empty intervals mean zero. Fix i<=j and abbreviate A=(i+1,j), B=(i,j-1), I=(i+1,j-1), taking these three spaces zero for a singleton. Let

$$
 S_{ij}=L_A+L_B,\qquad
 S_{ij}^{\rm sat}=L_{ij}\cap(V_A+V_B),\quad
 T_{ij}=S_{ij}^{\rm sat}/S_{ij},\quad
 P_{ij}=L_{ij}/S_{ij}^{\rm sat}.
$$

T is finite torsion; P is projective, equipped with the quotient metric. Its rank is exactly the interval multiplicity n_ij of CP085-S. Define

$$
 t_{ij}=\frac{\log|T_{ij}|}{[K:\mathbb Q]} .
$$

At each archimedean place form the orthogonal complements of V_I inside V_A and V_B, using the actual given metric. Their intersection is zero. Let theta_l denote their principal angles, counted up to the smaller dimension. Define

$$
 a_{ij}=-\sum_{v\mid\infty}w_v\log\prod_l\sin\theta_l(v)\ge0,
$$

with the empty product one. The angle factor is strictly positive in this convention since the common subspace has already been removed.

**Theorem.** There is an integral interval-adapted projective decomposition, i.e. a direct sum of chosen lifts of the projective P_ij that is a sublattice of L and induces the rational simultaneous prefix/suffix basis decomposition. Its index at every finite place is exactly sum_{ij} length_v(T_ij). This is the minimum possible index among integral decompositions by lifted projective blocks of ranks n_ij adapted rationally to both interval flags. Moreover

$$
 \widehat{\deg} L_{ij}=
 \widehat{\deg}L_A+\widehat{\deg}L_B-\widehat{\deg}L_I+
 \widehat{\deg}P_{ij}+t_{ij}+a_{ij},
\qquad
 \widehat{\deg}L=\sum_{i\le j}(\widehat{\deg}P_{ij}+t_{ij}+a_{ij}).
\tag{7}
$$

Use normalized determinant degrees, with integral lattices, standard product-formula normalization of determinant lines, and the stated metrics. In particular the degree over Z is minus log covolume. Formula (7) concerns number-field Hermitian lattices, not arithmetic surface second Chern classes.

Proof: choose a section of each projection L_ij→P_ij, possible since P_ij is projective over the Dedekind ring. Induct on interval length. The earlier subblocks contained in [i,j] generate a direct sum inside L_ij whose rational span is V_A+V_B, because the two earlier decompositions intersect exactly in their common subblocks in I. The new lifted P_ij is rationally complementary and integral. This is the same rational interval argument as CP085-S but not an assertion that the earlier integral sum is saturated. If l_ij is the index length in L_ij of all the chosen subblocks within it, the exact sequence for the sum, using L_A∩L_B=L_I and the corresponding identity for the chosen direct sums, gives

$$
 l_{ij}=l_A+l_B-l_I+\operatorname{length}_v T_{ij}.
$$

Telescoping gives the stated index. An arbitrary adapted integral frame has extra nonnegative indices from the images of its subblocks in P_ij; the same recurrence with those extra terms proves minimality. At infinity choose an orthonormal basis of V_I and bases of the two quotient subspaces. The Gram determinant of their union is the product of the two Gram determinants times the product of squared sines of principal angles. Thus the determinant norm in the sum incurs exactly the angle factor. Saturation adds t_ij to its degree and the quotient by the saturated sum uses the exact quotient metric on P_ij. This proves the first equality of (7), with the indicated plus signs. The second follows by telescoping the rectangle of intervals. This proof includes projective blocks that are not globally free; it needs no assumption of a unimodular simultaneous integral basis.

Here are two negative controls. Over Z let L be the kernel of the row (1,N,1), N>=2. Its two adjacent primitive syzygies generate a sublattice of index N; the angle correction stays bounded. For the row (N,1,N) those syzygies generate the kernel integrally, but the squared sine of their angle is (2N^2+1)/(N^2+1)^2. Its angle charge grows like log N. The interval ranks are identical in both examples, and independent of N. Thus one cannot transplant the generic interval-width proof to an arithmetic determinant by discarding either correction.

### Explicit rank-one formula, and a new cheapness criterion

Let L be the kernel on O_K^d of a row a=(a_1,...,a_d) with every entry nonzero, using the standard coordinate lattice and Euclidean/Hermitian metric. Fractions in the row are allowed. Its image is the fractional ideal generated by the a_i. In a length-two interval P_{i,i+1} is the primitive kernel line; all other P_ij vanish. At a finite place for i+1<j write u_k=ord_v(a_k) and c=min_{i<k<j}u_k. Then

$$
 \operatorname{length}_v T_{ij}=(c-\max(u_i,u_j))_+ .
\tag{8}
$$

To verify (8), project a kernel vector in [i,j] to its last coordinate. Its image ideal consists of those x with a_j x in the ideal generated by the entries in [i,j-1], so its exponent is (min(u_i,c)-u_j)_+. The kernel of this projection is L_B. Projecting the smaller kernel L_A gives exponent (c-u_j)_+. Their difference is the asserted length; S_ij has full rank in L_ij. In particular no nonlocal gcd or hidden choice of primitive syzygy enters the result. Telescoping the interval recurrence, or taking maximal minors of the primitive adjacent syzygies, gives the total local charge

$$
 \sum_{ij}\operatorname{length}_v T_{ij}
 =\min_k u_k+\sum_{1<k<d}u_k-\sum_{k=1}^{d-1}\min(u_k,u_{k+1}).
\tag{9}
$$

At each embedding, put b_k=|a_k|^2 and s=sum_{i<k<j} b_k. For i+1<j both quotient complements in the angle comparison are one dimensional. One may use endpoint coordinate 1 with the interior vector proportional to the conjugate of the interior row and chosen to cancel the row value. Their squared sine is exactly

$$
 \sin^2\theta=\frac{s(s+b_i+b_j)}{(s+b_i)(s+b_j)}.
$$

Thus the product over all intervals is

$$
 \prod_{i+1<j}\sin^2\theta_{ij}=
 \frac{(\sum_{k=1}^d b_k)\prod_{1<k<d}b_k}
 {\prod_{k=1}^{d-1}(b_k+b_{k+1})}.
\tag{10}
$$

For d>=2 this follows immediately by cancellation of the inner-interval sums; it also follows from the maximal-minor norm of the adjacent syzygy frame. For d=1 there is no correction.

Let h_2 denote projective height with the max norm at finite places and Euclidean norm at infinity. Equations (9)–(10) and the product formula, equivalently (7) with the rank-one quotient ideal and primitive kernel lines, give the intrinsic total correction in these metrics:

$$
 \boxed{\quad\sum_{ij}(t_{ij}+a_{ij})
 =\sum_{i=1}^{d-1}h_2(a_i:a_{i+1})-h_2(a_1:\cdots:a_d).\quad}
\tag{11}
$$

In particular the right side is nonnegative. It is invariant under common scaling of the row. This is more informative than replacing it by a bound proportional to the full height of each row entry.

Suppose a_i=lambda^{r_i} epsilon_i, where r_i are integer exponents and the corrections epsilon_i are specified nonzero elements of K. Let TV(r)=sum_i|r_{i+1}-r_i| and range(r)=max r-min r. Pick indices u,v attaining max and min. Write h for the usual scalar height. Using the triangle inequality for h and the fact that h_2 differs from the max-norm pair height by at most log(2)/2, (11) gives

$$
\sum_{ij}(t_{ij}+a_{ij})\le
 (\mathrm{TV}(r)-\mathrm{range}(r))h(\lambda)
 +\sum_{i<d}h(\epsilon_{i+1}/\epsilon_i)
 +h(\epsilon_u/\epsilon_v)+(d-1)\log(2)/2.
\tag{12}
$$

Indeed each pair cost is bounded above by its exponent gap times h(lambda), plus the correction ratio height and log(2)/2. The full row height is bounded below by the height of the extreme pair ratio, itself at least range(r)h(lambda)-h(epsilon_u/epsilon_v). For monotone exponent order and epsilon_i=1, (8) vanishes everywhere (the valuation sequence is monotone, possibly reversed), and (12) gives a total purely archimedean correction at most (d-1)log(2)/2, independently of h(lambda) or the magnitude of the exponent gaps. Rational exponents can be used after choosing a common algebraic root in a finite extension and retaining the actual field and descent costs; the height estimate itself is absolute.

**Project interface.** CP085-S's generic width criterion remains valid. Equations (7)–(12) give the missing integral/metric information for a two-flag decomposition on the same row, and show exactly when it is cheap in standard coordinates. In IR42 the actual rows in the X_i frame are (1,...,1) and (lambda_i); in IR44 they arise with rounded exponents, residue and embedding-cell restrictions, and actual weighted norms. One cannot assume the lambda_i are monotone powers with small corrections, nor replace the induced metric by the standard coordinate metric for free. The first modified bundle's metric and finite image ideals must be retained. Use (7) directly for its actual metrics or pay the explicit comparison to those in (11); apply (12) only after verifying the actual selected coefficient sequence and its correction heights. The same proof applies to general projective L and any rank, but the simplified height formula (11) is specifically rank one in standard coordinates. No arithmetic-surface Bott–Chern identity, uniform positivity or CB100 bound follows without those remaining steps.

## S10.5 — Quantitative finite-energy crossing size

This small strengthening of the integral crossing argument is independent of the harder modular-flat/controller construction. Credit the source's free-fermion construction: [OGeometry, curvature.tex, theorem of shifted crossing](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L21-L44) and [crossing-appendix.tex](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/crossing-appendix.tex).

Let D(H) count finite subsets of nonnegative integers with energy sum(i+1/2)<=H. Put A=int_0^infty log(1+exp(-x)) dx. For H>=1,

$$
 \log D(H)=2\sqrt{AH}+O(H^{1/4}).
\tag{13}
$$

The generating product of independent occupation numbers is Z(lambda)=prod_{i>=0}(1+exp(-lambda(i+1/2))). Monotone Riemann sums give log Z(lambda)=A/lambda+O(1). The tilted mean energy is A/lambda^2+O(1/lambda), by the bounded total variation of x/(exp(x)+1) on the positive half-line, and integration by parts. The variance is O(lambda^{-3}) by comparison of the exponentially decreasing tail with its integral. For the upper bound use lambda=sqrt(A/H), multiplying the generating function by exp(lambda H). For the lower bound choose a fixed sufficiently large K0 and lambda=sqrt(A/(H-K0 H^{3/4})), for large H. The mean is H-K0 H^{3/4}+O(sqrt(H)); Chebyshev gives probability bounded below by a positive constant on [H-2K0 H^{3/4},H], since the variance is O(H^{3/2}). The number of states there is at least that probability times Z(lambda) exp(lambda(H-2K0 H^{3/4})). Taking logarithms proves (13), extending the constant to bounded H. No local limit theorem is used.

In the source crossing appendix the dimensions are D(H)-1 and D(E), and the factorization sizes are poly(H+1) D(E+H+s), poly(H+1) D(E+H-s). Thus for the prescribed H=(nt/c)^2, E=(nu/c)^2, s=floor(delta n^2/c^2), c=2 sqrt(A)/log 2, the log base two dimensions are nt+O(sqrt n), nu+O(sqrt n), and the log base two factorization bounds are

$$
 n\sqrt{t^2+u^2+\delta}+O(\sqrt n+\log n),\qquad
 n\sqrt{t^2+u^2-\delta}+O(\sqrt n+\log n).
$$

Constants are uniform on compact parameter sets with t,u positive and both shifted sums separated from zero. The integral factorization uses the actual signed compound Pascal pairing: for an energy downset of m-subsets, the restricted compound of the unit lower triangular Pascal matrix is unit lower triangular, since any nonzero minor has column indices componentwise at most its row indices. Cauchy–Binet consequently loses no terms by restricting to the downset. The pairing C in the source is therefore unimodular, not just invertible over characteristic zero. In particular the finite-size normalization in this part of the proof does not hide a field-dependent denominator. This verifies the algebraic pairing and strengthens the occupation estimate, not the full Wick-to-crossing argument or the subsequent modular routing theorem. It does not imply a quantitative CAT(0) theorem with all geometric constants or a bound on the original proof-search running time.

## S10.6 — Coherent common-row measurements: pay the joint kernel once

Motivated by the actual common-row/mean-order argument in [Monodromy and algebraic relations among periods, introduction 139–260 and period orbit proof 3210–3290](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L213-L260). The following is elementary and holds for arbitrary finite abelian coefficient modules, not just free lattices or residue fields.

Let B be a finite abelian p-group, with any filtration B=B_0⊇B_1⊇...⊇B_l=0, and a **single fixed tuple** of maps f=(f_1,...,f_h) into a product of finite abelian p-groups. All of these maps act on the same B_i; in particular this is not a family of pointwise witnesses with different sources. Write K_i=B_i intersect ker(f), Y_i=f(B_i), Y_{r,i}=f_r(B_i), and use base-p logarithms of orders. Set C_i=sum_r log_p|Y_{r,i}|-log_p|Y_i|>=0. We have the exact identity

$
 \log_p|B_i/B_{i+1}|=
 \sum_r\log_p|Y_{r,i}/Y_{r,i+1}|+
 \log_p|K_i/K_{i+1}|+C_{i+1}-C_i .
\tag{14}
$

Indeed f induces a surjection on the quotients by the indicated image filtration and its kernel is K_i/K_{i+1}, by subtracting an actual preimage in B_{i+1}. Add and subtract the separate row-image sizes. Summing (14) over all bands gives

$
 \log_p|B|=\sum_r\log_p|f_r(B)|+\log_p|B\cap\ker f|-C_0.
\tag{15}
$

The nonnegative joint-kernel charge is paid once; the additional correlation terms telescope with total -C_0. There is no assumption of independence of the row images. Positive weights on different bands cannot be inserted for free: in that case use summation by parts on the actual C_i and K_i.

For B inside Lambda/p^N Lambda with Lambda a free Z_p-lattice of rank d, if the full integral row stack f on Lambda has rational rank d and Smith exponents a_1,...,a_d, the total kernel cost is at most sum_j min(a_j,N). This is an exact bound on the kernel of the induced full matrix modulo p^N, by Smith reduction. More generally, if rational rank is R<d, add (d-R)N. Nothing here assumes the individual rows are primitive. Multiplication by p^a on a single coordinate gives loss min(a,N), independent of how N is partitioned into bands.

**Boundary of application.** The filtrations on the image groups in (14) are **induced image filtrations**, not the intersections with the ambient output's digit filtration. They can differ. For f=p on Z/p^N and unit-size consecutive bands, the map on every *ambient* associated graded is zero, although the full image has order p^{N-1}. This is a simple counterexample to identifying those two types of output filtration. The monodromy paper constructs separate states and separate comparisons on short bands after transporting at conjugate embeddings; these are not asserted to be the coherent induced filtration in (14). Its band-index error cannot be removed merely by quoting (15). A new comparison would have to exhibit exactly this coherent filtration on the original supported object, with the same marked maps, and retain the correlation differences if using individual bands or weighted measurements. In the project, this is a finite linear-arithmetic budget to request of C/E/A and D: retain the full joint kernel (including the wild and reduced radical components) and one common tuple of the actual maps, not independent choices of lifts for the rows. It is not a solution of simultaneous cup globalization.

## Verification

Run the exact [Node.js checker](../../computations/support/s10-integral-tensor-check.js); its [recorded output](../../computations/support/s10-integral-tensor-check-output.txt) is from the actual execution in the tool environment. It uses integer arithmetic and modular Gaussian elimination; cyclotomic valuations are computed independently in the integral polynomial quotient by the Eisenstein polynomial Phi_{p^a}(1-X). It checks 345 Newton product/valuation cases (including an actual nonunit root scale), 47,487 mixed-order combinatorial valuation cases, 82 phase-code cut-rank cases (split reduction and wild collapse), 16,920 fractional Smith-minor cases and 1,800 local sharpness profile cases, 11,900 interval torsion checks, 700 exact squared-angle identities, and 38,081 energy-downset compound Pascal identities. These are counts of finite diagnostic cases, not independent proofs or a kernel replay. General claims are proved above. The mixed tame/wild checker uses the combinatorial root-difference valuation formula; it does not construct every mixed local cyclotomic field. No actual supported elliptic coefficient or marked cup class was computed by this script.
