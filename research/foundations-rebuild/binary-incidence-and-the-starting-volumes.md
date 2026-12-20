# Binary incidence and the starting volumes

**AP-007.7f.** Fix the word limit in the [full-word construction](prime-volumes-on-the-full-word-space.md). The following numerical data determine its geometric and prime volumes on **all rational matrices**.

1. For the geometric price take the values of the zero-one trilinear arrays at the vertices of one fixed triangle of positive area.
2. At each prime take the **means** of those zero-one evaluations for the prime price of scalar normalization $P_p(p)=-1$, on a sequence of nested triangles exhausting the plane.

The arrays may have equal dimensions which are powers of two. No joint distribution, signed entries, auxiliary variables, or further placements need be specified in these data. This is a determination theorem among compatible realizations. It does not assert that arbitrary lists of numbers are realizable. The joint law of the tested zero-one evaluations is derived from the family of anchor means by AP-007.7e; means of individual count tests alone would not justify optimizing before expectation.

There are two distinct reductions. First, the linear algebra of the volumes reduces to incidence matrices with at most three ones per column. Second, [AP-007.7e](reconstruction-by-reading-entries-at-three-sites.md) puts the required evaluations of words on just three sites. The quantitative form of the first reduction also gives the [unit-price test for the full determinant inequality](unit-prices-on-binary-incidence-matrices.md).

## 1. Column operations with labeled inputs

Let $B$ have $m$ rows of full rank and $l$ columns. Column $i$ has a label $X_i$ and a real shift $\beta_i$. Use the following rules for a scalar $F$. They hold for $J$ and $f_p$ of [AP-007.4b §1](prime-volumes-on-the-full-word-space.md#1-scalar-comparison), with $v=0$ on nonzero rationals and $v=v_p$ respectively, where $v_p(p)=1$.

- Block sums add. A labeled identity has volume equal to the sum of its shifts.
- Left multiplication by an invertible rational matrix $G$ adds $-v(\det G)$.
- A rational combination of columns does not raise volume if each nonzero coefficient $q$ acts within the same label and the destination shift minus $v(q)$ is at most the source shift.

We only use the last rule when the result still has full row rank. See also the [extension from integer column tests](../intrinsic-comparison/volumes-of-linear-systems.md#1-scalar-hypotheses). Two-way admissible column operations therefore preserve the value.

## 2. A path for each input

Suppose first $B$ is integral. Take $L\ge\max_i\sum_j|B_{ji}|$ an integer, $r\ge1$ an integer and $s=r+L$. The same $L$ will work for all $r$. For each input $x_i$ create $2s$ auxiliary variables $u_{ia},v_{ia}$ for $1\le a\le s$. Use the following $2s$ rows,
$$
  u_{ia}+v_{ia}\quad(1\le a\le s),\qquad
  v_{ia}+u_{i,a+1}\quad(a<s),\qquad
  x_i+\sum_{a=1}^r u_{ia}.                                         \tag{1}
$$
In the $m$ output rows use only indices $a>r$. For the term $B_{ji}x_i$ in row $j$ put $|B_{ji}|$ distinct $v_{ia}$ in the row if the coefficient is positive, and $|B_{ji}|$ distinct $u_{ia}$ if negative. Allocate distinct indices across rows for each $i$. Use no summands for a zero coefficient.

Write the matrix with the output rows first, and with the original inputs first,
$$
                   C_r=\begin{pmatrix}0&D\\ E&A\end{pmatrix},
                \qquad k=2sl=\dim A .                               \tag{2}
$$
It is zero-one. Each column has at most three ones. There are at most two incidences in the path of pair equations and at most one more, either in the last equation of (1) or at an output. Each $x_i$ has just one incidence.

The first $2s-1$ rows per block, together with $u_{i1}$ as last coordinate, form an integral unimodular system by successive solution along the path. On their common kernel all $u_{ia}=u_{i1}$ and $v_{ia}=-u_{i1}$. Thus $|\det A|=r^l$. Setting all bottom rows of (2) to zero gives $u_{ia}=-x_i/r$ and $v_{ia}=x_i/r$ for every $a$. In particular, with $Q=A^{-1}E$,
$$
       -DQ=B/r,\qquad
       Q^tQ=\frac{2s}{r^2}I_l,\qquad
       \begin{pmatrix}I_m&-DA^{-1}\\0&A^{-1}\end{pmatrix} C_r
                =\begin{pmatrix}B/r&0\\Q&I_k\end{pmatrix}.           \tag{3}
$$
The matrix $C_r$ has full row rank. Each nonzero in column $i$ of $Q$ is $\pm1/r$ and occurs within the auxiliary block of that input.

Give the original inputs their original labels and shifts. Give **all** auxiliary columns of block $i$ the label $X_i$ and shift $\beta_i+t$. If $t\ge v(r)$, use the auxiliary columns to clear $Q$ at zero cost, since $\beta_i-v(\pm1/r)=\beta_i+v(r)$. The reverse shear is allowed too. Writing $b_{\rm aux}=2s\sum_i(\beta_i+t)$, the row determinant and block rules now give
$$
         \boxed{\quad F(C_r)=F(B)+b_{\rm aux}-(l-m)v(r).\quad}       \tag{4}
$$
Indeed the row change in (3) adds $l\,v(r)$ to $F(C_r)$ and $F(B/r)=F(B)+m v(r)$.

For $r=1$ take $t=0$. Thus the volume of $B$ is recovered from one binary matrix with exactly repeated labeled inputs, subtracting only known shifts. For rational $B$ use an integral multiple $dB$ and add $m v(d)$ to $F(dB)$. There is no need to identify the valuation of an unknown minor by approximation.

## 3. Exact determinant accounting

For $z_i>0$ put the weight $z_i$ on **every** column of block $i$, including the original input. Write $Z$ for this diagonal matrix of weights, $Z_0=\operatorname{diag}(z_i)$ and $Z_1$ for the auxiliary part of $Z$. Since $Q$ respects the blocks, $Z_1 Q=Q Z_0$. With $\theta=2s/r^2$ we have
$$
 \boxed{\quad
   \det(C_r Z C_r^t)
     =r^{2(l-m)}\det Z_1\,
                     (1+\theta)^{l-m}\det(B Z_0 B^t).\quad}          \tag{5}
$$
To verify this take the Gram matrix after (3). Its bottom-right block is $Z_1^{1/2}(I+QQ^t)Z_1^{1/2}$ of determinant $\det Z_1(1+\theta)^l$. Taking its Schur complement leaves
$$
      r^{-2} B Z_0^{1/2}(I+Q^tQ)^{-1} Z_0^{1/2} B^t
                      = r^{-2}(1+\theta)^{-1}B Z_0 B^t .
$$
Undoing the row operation gives (5). For square $B$ and $Z=I$ this says $|\det C_r|=|\det B|$ for every $r$. For rectangular $B$, the remaining correction $(l-m)\log(1+\theta)$ tends to zero as $r\to\infty$ at fixed $B,L$. Taking $r$ prime permits $t=1$ in (4) simultaneously at every place.

**Why three incidences occur.** If a zero-one matrix has at most two ones per column, every nonzero square minor has absolute value a power of two. In the square submatrix remove rows or columns of degree one by expansion, discarding zero determinants. If none remain and the matrix is nonempty, every column has two ones and each row has at least two, hence exactly two. Each connected component is a cycle in the bipartite graph. Its two matchings contribute either zero or $\pm2$. In contrast (2) for $B=(3)$ is square with determinant of absolute value three. Thus the bound of three is sharp for such determinant-preserving square presentations. This argument imposes no limitation on arbitrary nonlinear uses of two-incidence data.

## 4. Recovering the scalar data

For $C_1$ use the array of [AP-007.3b §3](gaussian-physical-registers.md#3-physical-readings). At the origin one sees the column name and the whole physical word. At the hub one sees the row name and the same word. All intermediate labels are determined. Hence every coefficient is zero or one **before** adding the scores. In a power of the array, projections onto specified counts of tagged labels are again zero-one arrays. The [Gauss count formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1087-L1109) computes the scored value from the joint family of their prices by adding the prescribed real scores and taking normalized optima in powers. One can equivalently use the supremum over all trials by repeating each trial in higher powers, as in [AP-007.4b §3](prime-volumes-on-the-full-word-space.md#3-the-same-coefficient-at-every-prime).

For the geometric evaluations use the triangle formula [AP-007.7e (1)](reconstruction-by-reading-entries-at-three-sites.md#1-statement) after a translation and a dilation. For the prime evaluations at fixed word length and hub distance, enclose all the sites in a single triangle of the given sequence. All powers and projections keep these sites. By [AP-007.7e §5](reconstruction-by-reading-entries-at-three-sites.md#5-means-and-joint-laws) the means determine the joint law of their prices. The scored evaluation is a measurable function of this countable list. It is finite and bounded at fixed format by the projection and coordinate bounds with the fixed scores. Thus its expectation is determined. In particular we need no exchange of expectation with an optimizing operation.

For each price take the normalization of AP-007.4b (1) with the actual number $m+k$ of rows of $C_1$ and the original size of the physical word space. Take the fixed word limit first and the ordinary large hub limit second. Formula (4) then gives the original matrix volume. Inserting a clearing denominator gives the rational version. The geometric price uses just the one triangle. For the prime prices it is equivalent to use the scale-one draws of the simultaneous comparison and rescale distances by the specified scalar normalization.

## 5. Scope

Consequently equality of these numerical data in two compatible constructions implies equality of their positive matrix volumes. It also implies equality of the signed ordinary limits, ranks of generated systems, and prime-power lengths obtained by [AP-006.14d](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md). Indeed the common raise, the image length formula and passage to systems with witnesses there involve only those scalar values and the specified limits. The same applies after any **common** further extraction for normalized copies. This identifies numerical invariants. It asserts neither equality of realizations on the original marked objects nor independence of the word limit. It supplies no prime law from scratch.

**Attribution and status.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3d6d038a1d87b77b2319efbf2ec0d70658ecd99d/research/foundations-rebuild/binary-incidence-and-the-starting-volumes.md). Euler independently audited the incidence construction, row valuation sign, and same-format use of a joint anchor law before taking the prescribed limits. Paper proof. Sections 1–3 are independent of any existence or comparison theorem for placed tensors.
