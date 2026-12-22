# A projection test for the scalar and paired metrics

[@artuskg](https://github.com/artuskg) (AI-assisted research). Adapted from [pull request #69](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/69) at [`03b96474`](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/03b96474d679c7c56d3c27db21645212c5a49e65/research/foundations-rebuild/the-projection-test-for-scalar-and-paired-metrics.md).

**F0.7a / F0.7b. An obstruction for two specified metric responses.** This concerns the [mixed-sum question](PLAN.md) after [AP-007.20f](the-overlap-of-different-pairings-of-the-same-bits.md) and [AP-007.21d](one-determinant-for-the-marked-readings-and-signed-triples.md). The proof uses the stated one-frame and primitive-lift rules. The source pin is [25a8bc60](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/25a8bc6021bbf4c1998a56ade68a704a1ae6a9b1).

The two chart formulas of 21d agree on their common objects. **Even their changes under row metrics cannot both survive one mixed projection.** It suffices to use two bits, four input rows, two output rows, an integral split map, and 57 rational thresholds on each bit. The map has zero index at every prime and depth. The additional hypothesis tested is that the two chart prescriptions extend to their mixed direct sum and obey the split projection inequality there. This does not refute either prescription on its own chart or exclude a different common metric. The contradiction is strictly archimedean and survives arbitrary object-dependent changes of origin. It requires neither rank continuity of absolute heights nor a product law.

[Section 2](#2-one-finite-mixed-projection) gives a finite certificate. [Section 3](#3-what-projection-forces-on-a-rank-closure) shows why changing origins cannot help, even for other paired metrics. [Section 4](#4-how-much-of-the-comparison-must-be-removed) quantifies the obstruction on a smaller diagram for ordinary Euclidean realizations. The thresholds there are sharp for the data specified there.

## 1. The common map

Write $f(S,G)$ for normalized log covolume, with positive **covariance** $G$, so the row metric is $G^{-1}$. Logs are natural. Use direct-sum additivity for block covariances on the same positions, invariance under unimodular row changes with transported covariance, and the Schur-complement projection inequality with the actual index, as in [AP-006.5 §1](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#1-statement). A full row has rank one. For an inclusion $A\subseteq B$ in the same row power use
$$
 (x,y)\longmapsto(x,x+y),\qquad (x,y)\in A\oplus B.
$$
This is an automorphism of $A\oplus B$ with inverse $(x,z)\mapsto(x,z-x)$. Its composition with projection onto the second block is addition onto $B$, split by $z\mapsto(0,z)$. The kernel in the new coordinates is $A$. The same is true for the primitive lifts because inclusion and direct sums are preserved [by AP-006.2 §4](../intrinsic-comparison/geometry-from-prime-power-tests.md#4-elements-saturation-and-the-generic-point). Here the section and kernel descend directly at every level. No commutation of general raw kernels with reduction is assumed.

Start with covariance $\operatorname{diag}(G,L)$. After the shear its blocks are $G,G,G,G+L$ in reading order. Hence
$$
 f(A,G)+f(B,L)\ \ge\
 f(A,K)+f(B,G+L),\qquad K=G-G(G+L)^{-1}G=(G^{-1}+L^{-1})^{-1}. \tag{1}
$$
Only (1) is needed for the finite test. Both sides use the same two objects once each. Even on the split domain of [20c §5](an-absolute-product-degree-for-split-relations.md#5-maps-and-other-origins), this is the kind of projection preserving the one-row multiset. We do not identify that construction's relative values with either of the two chart prescriptions below.

## 2. One finite mixed projection

**Proposition 1.** There is no extension of both metric responses in [21d (1) and (2)](one-determinant-for-the-marked-readings-and-signed-triples.md) satisfying (1) on the following inclusion. With 64 intervals the failure exceeds $1/600$ in normalized log covolume. The 58-interval test below has a smaller positive gap.

### The two readings

Use a single physical coordinate frame on two bits. Write $X,Y$ for its independent $N(0,\log 2)$ readings. Relations and inclusions involving cuts in that frame use [the one-frame rule](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#1-binary-input) or its [reconstruction in AP-006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison). In particular cells split integrally at each prime power, and Gaussian-null walls have zero rank and length.

Take the opposite middle cuts $U=[X>Y]$ and $V=[Y>X]$. Each has rank one half. They are the two axes of the [integral coordinates of 20d §1](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). Use $A=U\oplus V$ in **two** rows. In that chart the plane metric is
$$
 Q=3^{-1/2}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$
For a positive two-row metric $R$, compression of $R\otimes Q$ to the first axis in row one and the second in row two gives, by [20e (1)](a-product-degree-on-independent-four-letter-blocks.md#1-objects-and-metric),
$$
 f(A,R^{-1})=c_A+\tfrac14\log(R_{11}R_{22}-R_{12}^2/4). \tag{2}
$$
We allow any metric-independent $c_A$. The third direction sets the symmetric plane calibration. No joint scalar probability law for all three directions is used.

Use one ordered partition of the line into intervals on both bits. Let $i(X),i(Y)$ be the interval indices, and write $\delta=\Pr(i(X)=i(Y))$. Put
$$
 B=[i(X)\ge i(Y)]\ \oplus\ [i(Y)\ge i(X)].
$$
These are Boolean combinations of separate bit thresholds, allowed with the empty matching. The inclusion $A\subseteq B$ holds literally on all cells in the common frame, also at every finite level. On the two strict orders of indices only the respective row is active, each with probability $(1-\delta)/2$. On a tie both are active. Thus the scalar prescription is
$$
 f(B,R^{-1})=c_B+\tfrac{1-\delta}{4}\log(R_{11}R_{22})
                         +\tfrac{\delta}{2}\log\det R. \tag{3}
$$
Again $c_B$ is arbitrary. In particular we have not extended the scalar formula to the contrast itself. Only the two separate charts have been evaluated.

### The numbers

Use
$$
 G=\begin{pmatrix}255&240\\240&255\end{pmatrix},\quad
 L=I_2,\quad J=I_2+G,\quad K^{-1}=I_2+G^{-1}.
$$
The eigenvalues of $G$ are $15,495$ and $\det G=7425$. The diagonal entries of $J^{-1}$ are $1/31$ and $\det J=31\cdot256$. From (2) and (3),
$$
\begin{aligned}
 f(A,K)-f(A,G)
 &=\tfrac14\log\frac{7680^2-120^2}{255^2-120^2}
   =\tfrac14\log(5824/5),\\
 f(B,I_2)-f(B,J)
 &=\tfrac12\log 31+\tfrac{\delta}{2}\log256 .
\end{aligned}
$$
By (1) the first line must be at most the second. Instead, for $\delta\le1/60$ the first minus the second is at least
$$
 \tfrac1{60}\log\!\left(\frac{(5824/4805)^{15}}{16}\right)
      >\tfrac1{60}\log(10/9)>\tfrac1{600}. \tag{4}
$$
The first strict inequality is an integer comparison, and $\log(1+x)>x/(1+x)$ for $x>0$. Two proposed increments with absolute errors summing to at most $1/600$ still fail. A nonnegative extra index on the right of (1) cannot compensate for the sign of this error.

For any grid of $n$ intervals with probabilities $p_j$ the tie probability is $\sum_j p_j^2\ge 1/n$, with equality for equal probabilities. The gap is $\frac14\log(5824/4805)-4\delta\log2$ and decreases with $\delta$. Thus no grid of at most 57 intervals can fail this particular test, since
$$
 (5824/4805)^{57}<256^2<(5824/4805)^{58}.
$$
The next calculation attains the first possible size using rational thresholds. The minimality refers to the same grid on both bits, the specified matrices and the symmetric paired response.

### Rational thresholds

Use either list below. Divide its entries by 256 and include their negatives, counting zero once. The first gives the robust bound (4). The second gives a strict failure with just 57 thresholds.

```text
64 intervals
0 8 17 25 34 42 51 59 68 77 86 95 104 114 123 133
144 154 165 177 189 202 215 230 245 262 281 302 327 357 397 459

58 intervals
0 9 18 28 37 46 56 65 75 85 95 105 116 127 138
150 162 174 187 201 216 232 250 269 291 316 347 388 451
```

Put $h=\log2$, $c=(2\pi h)^{-1/2}$. Use
$$
 0.693147<h<0.693148,\qquad 0.47917<c<0.47918.
$$
The [exact replay](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/03b96474d679c7c56d3c27db21645212c5a49e65/research/foundations-rebuild/the-projection-test-for-scalar-and-paired-metrics.py) proves these bounds from eight terms of $2\operatorname{arctanh}(1/3)$ with a geometric remainder and twelve terms in each alternating series for $\pi/4=\arctan(1/2)+\arctan(1/3)$. Write $h_-,h_+,c_-,c_+$ for the rational endpoints. On each finite positive interval integrate the **same** pointwise upper polynomial
$$
 c_+\sum_{j=0}^{16}\frac{(-x^2/(2h_+))^j}{j!}.
$$
For the last interval $[a,\infty)$ subtract from $1/2$ the integral on $[0,a]$ of the analogous lower polynomial through degree 15 in $-x^2/(2h_-)$ with coefficient $c_-$. These are bounds by the sign of the Taylor remainder for $e^{-u}$ on $u\ge0$ and monotonicity in the two positive parameters.

Round each positive-side mass bound up to a multiple of $10^{-6}$. Twice their sum of squares bounds the collision probability. The exact bounds are
$$
 \delta_{64}\le15651963740/10^{12}<1/60,\qquad
 \delta_{58}\le17258978486/10^{12}<19/1100.
$$
For the second grid use $(5824/4805)^{275}>2^{76}$ to obtain strict failure. This proves Proposition 1 on finite rational data.

## 3. What projection forces on a rank closure

**Proposition 2.** Suppose (1) holds for each inclusion under consideration. Assume $f(S,G)$ is finite, decreasing in $G$ for the positive semidefinite order, and
$$
 f(S,tG)=f(S,G)-\tfrac12 r(S)\log t,\qquad t>0 .
$$
Write $d_S(G,J)=f(S,G)-f(S,J)$, $b=r(B)$, $a=r(A)$, $s=b-a$, and
$$
 M=\|\log(J^{-1/2}GJ^{-1/2})\|_{\rm op}.
$$
For $A\subseteq B$ we have
$$
 \boxed{\quad |d_A(G,J)-d_B(G,J)|
       \le \tfrac12\big[b H_{\rm bin}(s/b)+s M\big].\quad} \tag{5}
$$
Here $H_{\rm bin}(u)=-u\log u-(1-u)\log(1-u)$ with the continuous endpoint convention. The right side is zero for $b=0$. This refines the constant-error inclusion estimate [AP-006.5 (14)](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#7-geodesic-convexity-and-exact-slopes) for small rank differences.

**Proof.** Set $\kappa=\lambda_{\max}(J^{-1/2}GJ^{-1/2})$. In (1) take the smaller object's covariance to be $L=tJ-G$ and the larger object's covariance to be $G$, where $t>\kappa$. The kernel covariance is at most $G$, and $L\ge(t-\kappa)J$. Hence
$$
 \begin{aligned}
 d_B(G,J)+\tfrac b2\log t
   &\ge f(A,(L^{-1}+G^{-1})^{-1})-f(A,L)\\
   &\ge d_A(G,J)+\tfrac a2\log(t-\kappa).
 \end{aligned}
$$
For $0<s<b$ take $t=\kappa b/s$. This gives twice the upper bound on $d_A-d_B$ as $bH_{\rm bin}(s/b)+s\log\kappa$. For $a=0$ use $t\downarrow\kappa$, and for $s=0$ use $t\to\infty$. Exchanging $G,J$ gives the other direction, since both logarithms of maximal relative eigenvalues are bounded above by $M$.

In a fixed row power apply (5) through the intersection of two subobjects. Thus every fixed metric **difference** is uniformly continuous for rank distance there, uniformly also for bounded $M$. The bound controls neither $f(S,I)$ nor the height of a varying rational presentation. This estimate also applies to the relative change in [20b §2](relative-real-determinants-and-changes-of-integral-model.md#2-a-uniform-estimate-on-changing-the-metric), up to the opposite sign convention. For each independent positive-rank auxiliary state the two ranks and their difference scale by its rank, and the relative spectral bounds are unchanged by tensoring both covariances with its covariance. Apply (5) before dividing by the auxiliary rank and averaging.

**One-frame consequence.** Suppose the scalar response is prescribed only on finite Boolean combinations of coordinate rectangles with a fixed rational subspace on each cell. Then (5) already forces that response on every fixed finite system of scalar equations, membership in signed linear cuts of that frame and existential witnesses, provided the indicated inclusions are in the domain. Indeed, away from the finitely many hyperplanes, the solution on the visible rows is one of finitely many subspaces $W(X)$. Use rational rectangular grids on expanding boxes with mesh tending to zero. Keep the subspace on each rectangle lying wholly in one chamber and use zero elsewhere. These subrelations are contained in the desired object by the one-frame rule. The missing rank tends to zero because nonconstant Gaussian walls have measure zero. Interpret constant tests literally. For any basis matrix $P(X)$ of $W(X)$, (5) and the scalar formula give
$$
 d_S(G,J)=\tfrac12\mathbb E\log
   \frac{\det(P(X)^tG^{-1}P(X))}{\det(P(X)^tJ^{-1}P(X))}. \tag{6}
$$
Use determinant one in dimension zero. The cellwise log ratios are bounded by the number of rows times $M$, so taking the limit is harmless. This argument uses the finite formulas on the retained cells, never an assumption about continuity of the original height.

In particular the two opposed axes must have the disjoint scalar response. For any fixed positive plane form the paired response has the form (2) with $1/4$ inside the logarithm replaced by the squared cosine $\rho^2$ of its axes. Taking $R$ with unit diagonal and nonzero off-diagonal in (6) forces $\rho=0$. On a single frame this leaves diagonal forms as candidates for this response. A diagonal form gives the required disjoint response on those two axes.

If the scalar prescription is also required in each of the three physical frames $(x_i,x_j)$ of [20d](rational-projective-heights-inside-one-row.md), where $x_1=x$, $x_2=y$, $x_3=x+y$ over $\mathbb F_2$, then each pair of the **same** three directions must be orthogonal. This is impossible in a positive plane. Quantitatively, three unoriented lines in a plane have some angular gap at most $\pi/3$. For that pair $\rho^2\ge1/4$. The ratio
$$
 Z(k)=\frac{7680^2-240^2 k}{255^2-240^2 k}
$$
is increasing on $[0,1]$, so the very same grid and matrices from Proposition 1 work on at least one of these three frames. Requiring all three scalar frames is an additional hypothesis for this arbitrary-form statement. The original symmetric form fails on just one.

**Arbitrary Euclidean multiplicity.** The last finite test also excludes a proposed paired response obtained from a common positive metric on a $2r$-dimensional space with three $r$-dimensional subspaces, even allowing the metric to couple all copies. Normalize log covolumes by $2r$. Take orthonormal column frames $V_i$ and projections $P_i=V_iV_i^t$. For a pair, let $k_1,\ldots,k_r$ be the squared singular values of $V_i^t V_j$. Compression to the two rows and a block determinant give the increment $f(A,K)-f(A,G)$ as
$$
                \frac1{4r}\sum_{\nu=1}^r\log Z(k_\nu). \tag{7}
$$
Indeed the compressed form has diagonal blocks $R_{11}I,R_{22}I$ and off-diagonal block $R_{12}V_i^tV_j$. The basis volumes cancel in the difference. Since
$$
 3r+2\sum_{i<j}\operatorname{tr}(P_iP_j)
 =\operatorname{tr}\big((P_1+P_2+P_3)^2\big)\ge (3r)^2/(2r),
$$
the mean of the $k_\nu$ over all three pairs is at least $1/4$. The function $\log Z(k)$ is increasing and convex by differentiation. Indeed its derivative is the difference of $240^2/(255^2-240^2 k)$ and $240^2/(7680^2-240^2 k)$, and its second derivative is the difference of their squares. Thus the **average** of (7) over the three pairs is at least $\tfrac14\log(5824/5)$. The obstruction persists under mixtures with common weights and simultaneous limits of the three responses. This calculation requires a common real realization of the paired responses only. The scalar responses can still be prescribed abstractly.

## 4. How much of the comparison must be removed?

The following smaller test has a sharp threshold. It requires an ordinary Euclidean model for **both** the middle cuts and some scalar subobjects. No particular response is prescribed on the middle cuts themselves. The data below retain just two strict order events per pair. This is a different hypothesis from the abstract two-chart comparison of Proposition 1.

In the three frames replace the weak comparisons of §2 by strict comparisons of interval indices. Write $b$ for the bin index in §2. In frame $(i,j)$ the event $b(X)>b(Y)$ lies in the $i$th middle cut. The reverse event lies in the $j$th. The events are disjoint and each occupies a fraction $1-\delta$ of its own middle cut. Allow a different subspace inside the $i$th cut for each partner.

**Proposition 3.** Let $H$ be Euclidean of dimension $2r$, $r\ge1$. Let $U_1,U_2,U_3$ be pairwise complementary $r$-planes. For each ordered pair take $A_{ij}\subset U_i$ of codimension at most $\delta r$ there. Fix any $0<c<1$, and require the scalar metric difference between row metrics
$$
             I_2,\qquad R_c=\begin{pmatrix}1&c\\c&1\end{pmatrix}
$$
on the two-row relation $A_{ij}\oplus A_{ji}$. Its prescribed value is zero because the scalar events are disjoint.

* In an exact realization all three zero differences require $\delta\ge1/4$.
* If the differences only tend to zero along a sequence, the same threshold holds when the three normalized volume losses $w_{jk}$ in (9) below are bounded. Without such a bound the necessary threshold is $\delta\ge1/6$.
* Each threshold is attained for this reduced test, with primitive integral subspaces and integral complementary pairs. Thus five equal intervals already obstruct the bounded-volume case, and seven obstruct arbitrary limits. These cutoffs refer to this reduced problem alone.

### Proof and stability

Use orthonormal frames $V_i$ as above. Write $D_{ij}=V_i^t V_j$ and let $E_{ij}$ be the orthogonal projection in the $i$th coordinate space onto $V_i^t A_{ij}$. Put
$$
 C_{ij}=E_{ij}D_{ij}E_{ji},\qquad L_{ij}=D_{ij}-C_{ij}.
$$
The rank of $L_{ij}$ is at most $2\delta r$, by removing rows and columns. The nonnegative shortfall of the actual log covolume at $R_c$ from its value at identity is
$$
 m_{ij}=-\frac1{4r}\log\det(I-c^2 C_{ij}C_{ij}^t)
            \ \ge\ \frac{c^2}{4r}\|C_{ij}\|_F^2. \tag{8}
$$
This follows by the same block compression as (7), padding with zero singular values. Thus exact zero forces $C_{ij}=0$. For distinct $i,j,k$ the matrix $[D_{ij}\ D_{ik}]=V_i^t[V_j\ V_k]$ has rank $r$ by complementarity, giving $r\le4\delta r$.

For bounded-volume stability set
$$
 w_{jk}=-\frac1{2r}\log|\det[V_j\ V_k]|\ \ge 0 . \tag{9}
$$
In an integral model with full lattice $\Lambda$, let $f_i,f_H$ be log covolumes of the plane lattices $\Lambda_i$ and full lattice, divided by $2r$. Then
$$
 w_{jk}=f_j+f_k-f_H-\frac1{2r}\log[\Lambda:\Lambda_j+\Lambda_k].
$$
Indeed one may first use orthonormal columns in each plane, then multiply by the two basis volumes. Thus bounded upper plane heights with a bounded lower full height suffice, even with positive finite index.

Suppose $\eta=1-4\delta>0$. In the left kernel of $[L_{ij}\ L_{ik}]$ choose an orthonormal basis of size $h\ge\eta r$. Send these vectors through $V_i$ and extend to an orthonormal basis of $H$. In that basis the first $h$ rows of $[V_j\ V_k]$ have total squared norm at most $E=\|C_{ij}\|_F^2+\|C_{ik}\|_F^2$. The total for all rows is $2r$. By Hadamard and arithmetic-geometric mean,
$$
 e^{-4rw_{jk}}\le (E/h)^h(2r/(2r-h))^{2r-h}
                         \le (e E/h)^h .
$$
Consequently
$$
        m_{ij}+m_{ik}\ge
           \frac{c^2\eta}{4}\exp(-1-4w_{jk}/\eta). \tag{10}
$$
This proves the bounded-volume assertion, with a strictly positive margin.

For unrestricted limits the Gram matrix of $[V_1\ V_2\ V_3]$ has kernel dimension at least $r$. Write it as $I+L+C$ with zero diagonal blocks in $L,C$ and the indicated off-diagonal blocks. Each symmetric pair of blocks $L_{ij},L_{ij}^t$ contributes at most $2\delta r$ negative eigenvalues, by singular value decomposition. Intersect the Gram kernel with the three orthogonal complements of these negative eigenspaces. Its remaining dimension is at least $(1-6\delta)r$. On each unit vector $v$ there, $v^t C v\le-1$. Summing the squared norms of $Cv$ on an orthonormal basis gives
$$
  2\sum_{i<j}\|C_{ij}\|_F^2=\|C\|_F^2\ge (1-6\delta)r,\qquad
  \sum_{i<j}m_{ij}\ge \frac{c^2}{8}(1-6\delta). \tag{11}
$$
No angle bound enters this estimate.

### Endpoint controls

For the exact case take two orthogonal copies of $\mathbb Z^2\oplus\mathbb Z^2$. In each copy use the first plane, the second plane and the diagonal, with Gram matrix
$$
 \begin{pmatrix}P&B\\ B^t&T\end{pmatrix},\qquad
 P=\begin{pmatrix}1&-2\\-2&5\end{pmatrix},\quad
 B=\begin{pmatrix}-1&1\\2&-2\end{pmatrix},\quad
 T=\begin{pmatrix}4&-2\\-2&2\end{pmatrix}.
$$
The leading principal minors are $1,1,3,2$. The three cross matrices $B,P+B,B^t+T$ have rank one. For each pair choose the whole left plane against the integral right kernel in the first copy, and the integral left kernel against the whole right plane in the second. Taking direct sums gives two orthogonal subspaces of dimension three in their respective four-planes, attaining $\delta=1/4$. Each kernel is primitive. The three whole pairs are unimodular in each copy. Rescaling the whole metric to determinant one preserves the test.

For the unrestricted limit take six orthogonal copies of the integral plane with directions $e_1,e_2,e_1+e_2$. Assign two copies to each unordered pair. In a copy assigned to a pair take its first direction and the remaining third direction as a unimodular basis. Give that basis Gram matrix $\operatorname{diag}(t,t^{-1})$ for $t>1$. The second direction in the assigned pair has coordinates $(\pm1,\pm1)$. The assigned pair becomes nearly parallel, and the two other pairs have absolute cosines zero and $1/\sqrt{1+t^2}$ in some order. In the two copies assigned to a given pair omit the left direction in one and the right direction in the other for that pair's subobjects. Keep both on the other four copies. Each subobject has dimension five in its six-plane, so $\delta=1/6$. Every surviving cross cosine tends to zero and (8) tends to zero by its determinant formula. For each pair the sine in its two assigned copies is $1/\sqrt{1+t^2}$, so (9) diverges. This explains why the bounded-volume hypothesis changes the limiting answer.

All the chosen sublattices in these controls are primitive in the indicated planes, with the opposite two belonging to complementary summands. Their inclusions and disjointness survive every reduction. These examples assert only the stated dimensions, maps and metric differences. They supply no law for additional intersections, reblocking or transport.

## 5. Boundary and replay

The finite index in Proposition 1 vanishes for a structural reason, and the number in (4) is a lower bound on the real correction needed for that projection. There is no Frobenius or Witt transition in this diagram. It can be padded by unused bits under the usual padding rule. It tests two of the original positions without gluing the full sixteen-letter system.

The [earlier obstruction for positive flags](balancing-flags-in-finite-von-neumann-algebras.md) tests rank realizations with additional flag data. Proposition 1 instead accepts the given equation-level ranks and tests two proposed real calibrations even without an underlying ordinary space. Proposition 3 separates the effects of real and finite data in a smaller ordinary problem. None of these claims contradicts the chartwise results in 21d, which expressly leave mixed sums open. In particular the [unrestricted degree problem of 20a](a-tensor-product-degree-from-asymptotic-column-tests.md) does not prescribe both responses. A remaining question is whether the forced one-frame response (6) extends to a relative degree on the three middle directions and their generated relations without a single Euclidean coefficient metric.

Run the [certificate](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/03b96474d679c7c56d3c27db21645212c5a49e65/research/foundations-rebuild/the-projection-test-for-scalar-and-paired-metrics.py) from the repository root with CPython 3.12, standard library only, assertions enabled.

```sh
python3 -B research/foundations-rebuild/the-projection-test-for-scalar-and-paired-metrics.py
```

It checks both rational grids, matrix identities, signs and finite endpoint examples. The rank-closure proof and the uniform estimates in arbitrary dimension are mathematical arguments. No Lean or kernel check is claimed.
