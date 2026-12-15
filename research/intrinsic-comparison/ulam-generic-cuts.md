# CP-S17-G. The equal-dimension case of the uniform six cuts

[Original CP-S17 argument by Support](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d03c02269da0e02aa0e4bf7deacd87240fb0415/research/intrinsic-comparison/ulam-generic-cuts.md) · [Main/D audit and scope](../../checkpoints/CP-108-support-audit.md) · CC BY 4.0

15 December 2026 · Support · F0.7a / F0.7b · Proposed extension for audit

[CP107-R](uniform-powers-and-wronskian-ranks.md) · [CP107-P](six-cuts-by-integral-paths.md) · [CP-S17-B](ulam-cycle-cost.md) · [Ulam, Definitions 5.2–5.3, §§6, 15](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf)

**Result.** In the uniform one-block calculation of CP107-R, the two cut fractions can satisfy $\alpha=\beta>0$ with positive probability for signed profiles, for example the centered profiles of CP-S17-B §4. In CP107-P §5 the ordinary balanced reading with a nondegenerate independent center avoids this event. Here is a different arithmetic realization for the equality case. It gives the CP107-R ranks for every fixed rational row diagram, the two column comparisons, the ordinary map and degree estimates and the numerical residue Frobenius law. It has zero successive loss for the CP106-B test and agrees with the finite-place face prescription. It uses a transcendental parameter, so it leaves the category of finite free integral labels of Chapter 65. It does not repair the general face degree problem of CP107-P §8.

## 1. Three small pieces

Use $K=\mathbb Q(T)$, with the following flagged spaces. In each, $L_i\subseteq H_i$.

* On a line put $L_i=0,\ H_i=K$.
* On a plane take the three distinct lines $e_1,e_2,e_1+e_2$, with $L_i=H_i$.
* On $K^3$ take $L_i=K e_i$ and for the three $H_i$ use the kernels of
$$
                 x_2+x_3,\qquad x_3+x_1,\qquad x_1+T x_2 .
$$

At ambient dimension $d$ and common low dimension and high codimension $k$, $0\le 2k\le d$, use respectively
$$
        (d-3k)_+,\qquad t=(3k-d)_+,\qquad k-t
$$
copies. The coefficient dimension is $d$, and both boundary dimensions are $k$. For real $u=k/d$ use masses $(1-3u)_+$, $2(3u-1)_+$ and $3(u-(3u-1)_+)$. Compute ranks over $K$, divided by the piece dimension and averaged with these masses. As a rational linear structure this means restriction of scalars with distinguished $K$-subspaces and **normalized $K$-rank**. A fixed rational row test does not have $T$ in its coefficients.

**Why these ranks are exact.** We show that each linear system of CP107-R §1 has the generic solution dimension. It is important that a repeated parameter need not itself represent an open orbit.

Work first over an algebraically closed field of characteristic zero. In the notation of CP107-P write $U=\bigoplus L_i$, $V=\bigoplus E/H_i$ and factor the cycle $F:U\to V$ through $E$ by sum and projection. If $3k\le d$, the low spaces are generically independent and the six off-diagonal blocks are independent generic square matrices. The two matchings are invertible. Identify five edges along a spanning path, leaving a matrix $M$ on the sixth. Generically $M$ has simple spectrum avoiding $0,-1$ (diagonal examples suffice), so $F$ is invertible. Split off $\ker(E\to V)$, and diagonalize $M$. This gives the three-dimensional pieces with freely varying eigenvalues and the stated lines.

If $3k>d$, the low sum is generically onto with kernel of dimension $t$ projecting injectively to each low space. Indeed pair sums have full expected rank because $2k\le d$. Identify the images of the kernel so the relation is diagonal. As in CP107-P §4 these parts give $t$ planes. On each quotient vertex their common image has dimension $t$ because the two maps from the distinguished parts are opposite and generically injective. After quotienting by the distinguished parts the six remaining blocks are independent generic square matrices of size $k-t$. To see this directly, maps out of $U$ are arbitrary on complements to the projected kernel, with only the diagonal zero blocks prescribed. On the projected kernels precisely the sum relation remains. Individual surjectivity is open and holds for the indicated choices.

For clarity, the extension splits also for this square remainder. In the six boundary spaces the distinguished part consists of isomorphisms on the cycle with monodromy $-I$ (three opposite pairs). All six maps on the full spaces are invertible. Identify five edges, obtaining a monodromy with invariant distinguished space and quotient having no eigenvalue $-1$. Its image under $1+M$ is an invariant complement, by invertibility of $1+M$ on the quotient and its vanishing on the distinguished space. Transport it along the five edges. The ambient space is $U$ modulo precisely the diagonal relation, so the splitting descends to it. This includes an empty remainder.

The conditions just imposed are nonempty open conditions on triples of flags. For a fixed rational row system each direct summand contributes additively to the solution dimension. On a three-dimensional piece the value at a transcendental parameter is the generic value by minors. Thus taking the **same** $T$ everywhere gives the generic answer for every fixed rational system, including repeated cuts and the two systems used to compute a projected rank. This argument also applies after multiplying $d,k$ by any integer. The generic solution dimension therefore scales exactly. By CP107-R (1) the error from its homogeneous lower bound $B$ is at most $3s^2$ for the fixed system on $s$ variables, at every multiple. Dividing by the multiple proves equality with $B$. Continuity gives the same formula for real fractions. The use of CP107-R is explicit here.

## 2. Arithmetic on the same pieces

Use each prime's Gauss valuation
$$
 v_p\Big(\sum c_jT^j\Big)=\min_j v_p(c_j)
$$
extended by subtraction to fractions. Multiplicativity follows by reducing primitive polynomials. Its valuation ring is the DVR $\mathbb Z[T]_{(p)}$, with residue $\mathbb F_p(T)$. Intersect a subspace with the standard lattice over this DVR, then reduce and extend to $\overline{\mathbb F}_p(T)$. The saturated intersection, inverse image and reduction defect laws are the same elementary Smith calculations as in [CP097-L §2](finite-rank-defect-bridge.md). In particular reduction loss is bounded by the local length. Frobenius on the **constants**, fixing $T$, is a bijection preserving the reduced marks and twisting every scalar test over $\overline{\mathbb F}_p$ as in Definition 5.3. Taking the $p$th power of $T$ is unnecessary here.

In a piece of dimension $b$ take a primitive Plücker vector $P_S$ for a subspace $S$ of a row power, with coefficients in $\mathbb Z[T]$ and no common irreducible factor. It is unique up to sign by unique factorization. Set
$$
 f(S)=b^{-1}\int_0^{2\pi}\log\|P_S(e^{i\theta})\|_2\,\frac{d\theta}{2\pi},
 \qquad \deg S=-f(S).
$$
Use $1$ for the zero subspace. At almost every point the specialization has the expected rank and the usual complex determinant norm. The integrals are finite and $f\ge0$, by bounding below with any nonzero component. In fact for a nonzero integer polynomial $P$,
$$
 \int\log|P(e^{i\theta})|\,\frac{d\theta}{2\pi}
 =\log|\mathrm{lc}(P)|+\sum_{P(z)=0}\log^+|z|
 \ \ge\ \sum_p v_p(P)\log p.                                   \tag{1}
$$
Count roots with multiplicity. Factor into linear factors and use the mean of $\log|1-re^{i\theta}|$ for $0\le r\le1$, zero by the log series and integrable convergence at one. For the inequality divide first by the integer content. This accounts for nonconstant factors, including denominators in changes of Plücker coordinates. Direct sums multiply the determinant norms and preserve primitivity, so the height adds.

**Map estimate.** For an integral constant row matrix $g$ on $S$, write $U=\ker(g|_S)$ and $V=gS$. Under the determinant-line isomorphism send $P_S$ to $c P_U\otimes P_V$. The scalar $c$ is a polynomial over $\mathbb Z$. Indeed at every irreducible of $\mathbb Z[T]$ the localization is a DVR and each primitive vector generates the determinant lattice of the saturated subspace. A basis of the saturated kernel extends to the source lattice. Its complementary basis maps into the target lattice with determinant valuation equal to the image length, so every valuation of $c$ is nonnegative. At $(p)$ it is exactly the desired local index exponent. At almost every circle point let $J_g$ be the volume expansion on the orthogonal complement of $U$ in $S$. The norm identity is
$$
 |c|\,\|P_U\|\,\|P_V\|=J_g\|P_S\|.
$$
Consequently $f(U)+f(V)+b^{-1}\sum_p v_p(c)\log p\le f(S)+b^{-1}\int\log J_g$, with normalized circle measure. In particular projection has $J_g\le1$. For an injective $g$ with $l_j$ nonzeros in output row $j$ and maximum absolute entry $M>0$, Cauchy–Binet and Hadamard, or the exterior norm on the top singular values, give
$$
 b^{-1}\log J_g\le (\dim_K S/b)\log M+\tfrac12\sum_j\log(1+l_j).
$$
Indeed the squared product of the selected largest singular values of $g\otimes I_b$ is at most the sum of all principal minors of the corresponding size of its output Gram matrix. Bound each by its diagonal product and sum. This proves the ordinary degree inequalities with the indicated indices. Zero maps are handled directly.

## 3. Paying for both column comparisons

Each flag has an adapted basis whose minors are zero or signed monomials. For example for $H_3$ take $e_3,e_2-T e_1,e_1$. All such matrices have determinant a unit, and every minor has modulus at most one on the circle. Every named step has $f\le H_{\rm bin}(u)/2$ for its normalized rank $u$ by the binomial minor estimate of [CP106-E §1](exceptional-flags-and-minor-bounds.md).

For successive columns use [CP099-D1](parity-powers-and-entropy.md) with $d=b$. More explicitly, form the rational determinant of the addition maps from the initial row steps and the successive input quotients by $K_i=\{x:v_i x\in S_{i-1}\}$. Trivialize each step by its primitive wedge and each input quotient by the standard ambient determinant divided by $P_{K_i}$. Trivialize the full target by the standard determinant. This gives a scalar $c$. Over every height-one DVR the quotient bases lift to complements of the saturated kernels. At each stage the output determinant index is the preceding one times the actual index of the saturated previous lattice plus the new column in the saturated next lattice. The kernel images lie in the saturated previous lattice. Thus $c\in\mathbb Z[T]$ by the same valuation argument, with $v_p(c)$ the **sum** of the stage lengths. At almost every circle point,
$$
 b^{-1}\log|c|= b^{-1}\log|\det F|+
 b^{-1}\sum_j\log\|P_{U_j}\|-b^{-1}\sum_i\log\|P_{K_i}\|,
$$
where $F$ is the orthogonally projected square map of CP099-D1. Bound its first term by that proof with all projection overlaps bounded above by one. The bound is the maximum of
$\sum w_{ji}\log|v_{ji}|+\tfrac12\sum w_{ji}\log((1-u_j)/w_{ji})$
with residual row masses $1-u_j$ and column masses the rank increments. It is independent of the circle point. Integrate and use (1), $f(K_i)\ge0$ and the named-step bound to obtain (A5) for these marks, including the identity columns.

For weighted scores use [CP099-D2 (4)–(5)](parity-powers-and-entropy.md) with the same adapted bases and the Gauss valuations. Fix one greedy basis of the **whole** test over $K$, breaking ties as there. Its determinant is an integer polynomial. It remains a greedy basis off finitely many circle points since all relevant minors specialize with unchanged zero pattern there. Formula (1) pays for the sum of local losses bounded by valuations of this determinant. In the complex Gram–Schmidt proof the log lengths for any selected subset of $j$ columns in a single group sum to at most $\tfrac12\log\binom bj$, by the same minor bound. The block trace bound and the support and marginal constraints of (4) are constant in the circle parameter. Thus (5) pays for these terms and gives the weighted inequality with the actual greedy subgradient. The real determinant arguments in CP099-D1 and D2 use Hermitian Gram matrices here, replacing transposes by adjoints.

For fixed templates there are finitely many pieces and finitely many rational functions. Smith support and depth are finite by minors. Average with the dimension masses above and, if desired, over all color permutations with the marks carried back. Ranks of every fixed diagram agree under simultaneous relabeling by genericity. The matrices witnessing the comparisons average by concavity, including the subgradient inequalities. One can combine these pieces with the unequal-fraction construction of CP107-P whenever using its stated summability results. Equality of generated spaces in rank distance implies equality on all positive-mass pieces. No assertion about unbounded indices on arbitrary new limits of row expressions is needed.

## 4. Faces and the six-row diagnostic

Deleting a high mark on the three-dimensional piece leaves the three coordinate lines and two equations each supported on a pair. Rescale axes by signed powers of $T$ along this tree to get unit coefficients of either prescribed sign. In this basis two complete flags are opposite, and the third line has three unit coordinates in the basis given by the two low lines and the intersection of their high planes. Indeed the latter vector has three unit entries, including the missing low coordinate. This is the standard [CP106-E §4](exceptional-flags-and-minor-bounds.md) line model over each Gauss DVR. Deleting a low mark reduces by duality to this case, since the determinant $1+T$ of the three high forms is a Gauss unit at every $p$, and their evaluations on the low axes have exactly the transposed unit pattern. Planes and lines give the earlier models directly. Thus the finite-place face observables agree, without identifying all choices of bases or real heights. For instance the high plane with normal $(1,T,0)$ still has height $(\log 2)/6$ on its piece, against zero on the corrected single face.

On a three-dimensional piece the CP106-B residual determinant is $1+2T$ up to relabeling and unit factors. Its content is one, also for the reverse orientation. More generally with weights concentrated on the two incoming edges of the last exceptional high vertex and coprime products $a,b$, the polynomial is $a+bT$ up to orientation. The first two columns are primitive by a unit minor on the ordinary high rows after low pivots, and the full map is unimodular locally. The plane has opposite signs on the two matching products, so for the doubled entry the residual determinant has absolute value one. On an empty line only the identity pivots remain. Thus **each prefix has zero loss** for CP106-B even on the equality case of this uniform rank realization.

At $u=1/3$ the ordinary specialization $T=1$ instead has residual determinant three for the doubled test. A transcendental parameter records generic ranks and Gauss contents. It does not preserve the arithmetic of each specialization, nor the rational diagram of an individual Boolean sample. In particular this construction is consistent with the obstruction in [CP-S17-B](ulam-cycle-cost.md). [CP-S17-G2](ulam-generic-degree.md) corrects the degree on these equality pieces, using CP106-D on the plane. [CP-S17-G3](ulam-cyclic-approximation.md) approximates the ordinary height and each fixed local test by finite free labels and identifies the additional term in the total image loss. The signed harmonic expectation, the unequal-path correction and global descent to the original marked integral Witt tower require further work.
