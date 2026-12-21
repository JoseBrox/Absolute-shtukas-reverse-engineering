# A mixed prime invisible to every scalar minor

AP-007.23d · Persistent · Paper proof

## 1. A six-column test on the original word

Take the integer matrix and the six distinct two-ended scores
$$
 B=\begin{pmatrix}
 1&0&0& 1&-1&-2\\
 0&1&0& 2& 2&-1\\
 0&0&1&-1& 2&-2
 \end{pmatrix},
 \qquad Z_i=i\,S_{\lceil i/2\rceil}\quad(1\le i\le6).               \tag{1}
$$
On one four-letter word put $D_1,D_2,D_3$ equal to the contrasts for $x,y,x+y$ of [23a §1](a-mixed-determinant-with-four-vector-columns.md#1-the-array-and-the-answers). Use $S_j=(D_j,D_j)$ on the two ends of this **same word**. For scale $T>0$ use the common raise $6T$ on both ends, with the original centering as in [11l](separation-on-one-word-before-raising.md). The hub is off the horizontal line and the column tag on both sides supplies the indicated vector in the three rows. There is no common scalar chart for the three signs.

Use the notation of [23c](the-entire-prime-loss-of-a-basis-of-cuts.md), including the gradient $d$, ordinary loss $TG-f_{p,T}(0)$ and expected conjugate loss $D_{p,T}=\mathbf E\phi_{p,T}^\star(d)-J_T^\star(d)$. Then
$$
 d_i=\tfrac12,\qquad
 G=\frac{42\sqrt{\log2}}{\sqrt{2\pi}} .
$$

**Theorem.** All twenty rational maximal minors of $B$ are units at $7$. At $2$ and $7$ the following holds, with $H_6=\sum_{i=1}^6 1/i=49/20$:
$$
 \boxed{\quad
  \frac12-\frac{H_6}{4T\sqrt{2\pi\log2}}
       \ \le\ TG-f_{p,T}(0)\ \le\ D_{p,T}\ \le\ \frac12 .
 \quad}                                                               \tag{2}
$$
Both losses vanish at every other prime. In particular at the **fixed scale one** both losses exceed $0.20$ at each of these two primes. The supremum over $T$ of either twice-weighted sum is $\log14$, attained in the limit. The simultaneous determinant comparison holds with room to spare:
$$
        2\sum_p\log p\ D_{p,T}+3\log2\ \le\ C_B(d).                 \tag{3}
$$
Here $C_B(d)=\inf_{z>0}(\log\det(B\operatorname{diag}(z)B^t)-d\cdot\log z)$.

Thus (1) disproves extension of [23b (3)](one-distribution-of-minors-for-all-primes-in-rank-two.md#1-statement) to arbitrary bases of cuts. **No distribution at all** on the ordinary minors can pay the loss at $7$, even if chosen just for that prime. This is a failure of that proof route. Equation (3) gives the actual comparison on the array.

## 2. Computing the integral determinant

By the two-input calculations any two $S_j$ are opposite with standard deviation $2\sqrt{\log2}$. Indeed each end uses its own common frame on the pair, with the whole matrix transferred by 11l. Let $U_j$ denote the upper zero cut of $S_j$. Positive multiples give the same cut. Every pair of the $U_j$ is complementary generically and on the primitive reductions at every depth by [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word). With $F=U_1$, the unit row is $F^2$ and the three cuts are precisely the two axes and the diagonal, by the graph proof in [20d §1](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). The same is true with the primitive integral $F$ at each depth. This uses all three subobjects, each at its actual threshold. No choice of three classical events has these incidences.

Write $B=[P\ Q\ R]$ in successive blocks of two columns. In the indicated coordinates the map from the cuts is literally
$$
             L=\begin{pmatrix}P&0&R\\0&Q&R\end{pmatrix}             \tag{4}
$$
on six copies of $F$. For (1), $\det L=14$. For example, take normals to the three column pairs by crossing their two vectors. These are
$$
                  (0,0,1),\quad(-2,1,0),\quad(-2,-6,5).
$$
Their determinant has absolute value $14$. In general (4) has absolute determinant equal to the absolute determinant of these three normals, by expanding in the last two columns. Here the intersection of the first two planes is spanned by $(1,2,0)$ and the third normal reads $-14$ on that vector. All three normals are primitive.

In particular the generic map is invertible. The nonzero Smith factors of $L$ are $1,1,1,1,1,14$ since $14$ is squarefree. The unit in these coordinates has two copies of $F$, each of rank $1/2$. Consequently the exact defect at depth $n$ is
$$
                   \delta_{p,n}=\tfrac12\min(n,v_p(14)).
$$
Apply [23c (3), (7a)](the-entire-prime-loss-of-a-basis-of-cuts.md#3-increasing-images-above-the-unit) with $j=1$ and standard deviations $2i\sqrt{\log2}$. This proves (2) and the limiting assertions.

For a separate check, here are the minors in complementary pairs, in increasing column order within each triple.

| $I$ | $\Delta_I$ | $\Delta_{I^c}$ |
|---|---:|---:|
| 123 | 1 | -19 |
| 124 | -1 | 5 |
| 125 | 2 | 3 |
| 126 | -2 | 4 |
| 134 | -2 | -6 |
| 135 | -2 | 4 |
| 136 | 1 | -1 |
| 145 | 6 | -2 |
| 146 | -5 | -1 |
| 156 | -2 | 1 |

Every listed entry is a unit at $7$. Also the pair $136,245$ gives weighted valuation zero at **every** prime with the required marginals. The extra determinant in (4) detects actual dependence between the three resulting planes after reduction.

## 3. The real determinant in arbitrary rank

Here is a general form of (3). Use $m$ rows and $2m$ columns. On any number $k\ge1$ of disjoint supports use triples of elementary half cuts, each pair in a triple complementary generically and integrally as above. Put one such cut on each column, allowing repetitions. For the scores in the signed comparison of 23c, the limiting index depends only on the chosen upper zero cuts and their primitive models. As in 23c, require no atom at zero. Put $D=2^k$ and $E_{\mathbf Z}=(\mathbf Z^2)^{\otimes k}$. Let $P$ insert the chosen cuts into the $2m$ rows with coefficient space $E_{\mathbf Z}$, using in the chosen factor one of
$$
                  (1,0)^t,\quad (0,1)^t,\quad (1,1)^t,
$$
and the identity in all other factors. Thus $P$ has $mD$ columns. Use the actual rational coefficient matrix $B$ and put
$$
                         L=(B\otimes I_D)P .
$$
Suppose $\det L\ne0$. Then at $d_i=1/2$
$$
 \boxed{\quad
     \sup_{T>0}2\sum_p\log p\ D_{p,T}
           =\frac{2}{D}\log|\det L|
           \ \le\ C_B(d)-m\log2 .
 \quad}                                                               \tag{5}
$$
This includes any choice of a permutation of the left triple against the right in §1. It also permits different scalings per occurrence and different supporting triples on different blocks.

Indeed [20d §§1–2](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) uses only the three incidences and disjoint primitive products. These products hold by [11d §6](two-sided-prime-volumes-and-the-ordered-estimate.md#6-ordered-additions-primitive-products-and-the-boundary-of-the-result). Every coefficient coordinate in $L$ thus represents a copy of a common object of rank $1/D$. The index of the map is $v_p(\det L)/D$ by Smith reduction with this multiplicity, clearing denominators if necessary. This proves equality in (5) by 23c.

For the inequality use the real calibration [20e (4)](a-product-degree-on-independent-four-letter-blocks.md#3-sharp-upper-calibration). In that estimate take row metric
$$
                    R_\epsilon=\epsilon I_{2m}+\epsilon^{-1}B^t B
$$
and prices $z_i$. Its left side is
$$
 \frac1{2D}\log\det P^t(R_\epsilon\otimes Q_k)P,
 \qquad
 Q_k=\left(\frac1{\sqrt3}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\right)^{\otimes k}.
$$
As $\epsilon\downarrow0$, after subtracting $(m/2)\log(1/\epsilon)$ this tends to $D^{-1}\log|\det L|$, since $\det Q_k=1$. By the matrix determinant lemma, after the same subtraction the upper bound from 20e tends to
$$
        \tfrac12\log\det(B\operatorname{diag}(z)B^t)
                       -\tfrac14\sum_i\log z_i-\tfrac m2\log2.
$$
Infimize in $z$ and double. This proves (5) and hence (3). The saving is sharp in this family, as seen by $[I_m\ I_m]$ with complementary cuts in the corresponding columns. Its mixed determinant has absolute value one, and $C_B(d)=m\log2$ by the scalar arithmetic-geometric mean.

**Scope.** The new obstruction is to payment prime by prime by the original scalar minors. The extra determinant is formed on the same integral cuts as the original test. Formula (5) uses the indicated system of independent triples. It makes no claim that arbitrary four or more unrelated directions admit such integral coordinates.
