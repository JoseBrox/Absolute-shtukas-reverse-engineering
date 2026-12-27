# Elimination and lower bounds for tensor powers

AP-007.31o · Persistent · Paper proof

For the row selection used in the mixed determinant, the geometric excess is zero if all input subspaces are coordinate subspaces. If every input subspace is noncoordinate, central selections have excess of order $d\sqrt{\log d}$, where $d$ is the ambient dimension of the power. The mixed case is not covered by this statement.

There is also a consequence for presentations by linear equations. One might hope to simplify the selected rows by introducing auxiliary variables, solving sparse equations and then eliminating the extra coordinates. We prove that even simultaneous elimination, with arbitrary coefficients and some loss of rank, requires at least order $d\sqrt{\log d}$ incidences. In particular this gives a lower bound for fan-in-two linear circuits, with no restriction on depth or coefficient size, in the stated central selection and characteristic range. The proof uses the spectral results specified in §2.

## 1. Statements

All logarithms are natural. Work over any field $K$ of characteristic zero or two. Let $L\ge2$ be fixed, $E=K^L$, $n\ge1$ and $d=L^n$. Let $A_1,\ldots,A_n\subset E$ all have dimension $k$, with $0<k<L$. Define
$$
  U_j=\sum_{\substack{J\subseteq [n]\\|J|\ge j}}
       \bigotimes_{b=1}^n E_{b,J},\qquad
  E_{b,J}=\begin{cases} A_b& b\in J,\\ E& b\notin J .\end{cases}       \tag{1}
$$
In each slot choose a basis starting with $k$ vectors spanning $A_b$. Then $U_j$ is the span of basis words with at least $j$ letters among the first $k$. This explains why (1) does not depend on the chosen complements. Use the ordinary product coordinates on $K^d$, independently of these bases.

For $V,V'\subseteq K^d$ use the discrepancy
$$
   \delta(V,V')=\frac1d\max\{\dim V-\dim(V\cap V'),\ \dim V'-\dim(V\cap V')\}.
$$
It measures the largest fraction of dimensions lost on either side upon passing to the common subspace.

**Theorem 1.** Suppose each $A_b$ is noncoordinate, meaning that it cannot be spanned by a subset of the standard basis. Fix $0\le R<\infty$ and assume $|j-nk/L|\le R\sqrt n$. There are $c,\eta>0$ depending only on $L,R$ such that the following hold for all sufficiently large $n$, uniformly in the field and the subspaces. Let $\delta(V,U_j)\le\eta$.

* If a matrix with nonzero rows of support sizes $s_i$ spans $V$ by its rows, then $\sum_i\log s_i\ge c d\sqrt n$. In particular even a redundant set of generators has at least $d\exp(c\sqrt n)$ nonzero entries.
* Suppose $V$ is the projection onto $d$ specified variables of the solutions of any finite homogeneous linear system. Write $t_a$ for the number of equations involving variable $a$, counting all variables including the auxiliary ones. Then
$$
                     \sum_a \log(1+t_a)\ge c d\sqrt n .              \tag{2}
$$
There are no restrictions on cycles, uniqueness of the hidden variables or the number of equations.

**Theorem 2.** Let $B_1,\ldots,B_n$ be invertible $L$ by $L$ matrices, each with a row containing at least two nonzero entries. Put $B=B_1\otimes\cdots\otimes B_n$. For some $c,\eta>0$ depending only on $L$, every $d$ by $d$ matrix $C$ satisfying $\operatorname{rank}(C-B)\le\eta d$ has the following properties for all sufficiently large $n$.

1. It has at least $d\exp(c\sqrt n)$ nonzero entries.
2. Whenever the graph $\{(x,Cx):x\in K^d\}$ is the projection of the solution space of a linear system with nonzero equations of support sizes $s_i$,
$$
                         \sum_i\log s_i\ge c d\sqrt n .               \tag{3}
$$
3. Every linear circuit for $x\mapsto Cx$ of fan-in at most two needs $\Omega_L(d\sqrt{\log d})$ gates. A gate may take any linear combination of its two arguments. Reuse is free.

In characteristic zero this applies to the Walsh–Hadamard matrix
$$
                 \begin{pmatrix}1&1\\1&-1\end{pmatrix}^{\otimes n}.
$$
In both characteristics it applies to the subset sum transform
$y_S=\sum_{T\subseteq S}x_T$, using the matrix with rows $(1,0),(1,1)$. For $L=2$ one may take $\eta=10^{-6}$ and $c=1/100$ in Theorem 2. The rank tolerance refers to arbitrary additive errors of the stated rank. No bound on numerical approximation error is intended.

## 2. The geometric invariant and the external inputs

First work over $K=\overline{\mathbf Q}$ or $\overline{\mathbf F}_2$. Use a geometric price $H$ of [8d §1](construction-of-the-joint-prime-prices.md#1-what-is-constructed) in characteristic zero and its residue price at a place over two in characteristic two. The existence input for 8d is the modular plane and extension described in [8c §2](a-three-site-height-obstruction-over-the-base-field.md#2-precisely-which-order-is-used). For the residue price take the simultaneous limits of $\lambda P(T;x/\lambda)$ as $\lambda\to\infty$ along a free ultrafilter, using any fixed integral lifts. The residue field of a place of $\overline{\mathbf Q}$ over two is $\overline{\mathbf F}_2$. Each nonzero difference of fixed lifts of the same entries has strictly positive minimum valuation. Hence the argument of [31f §2](binary-addition-on-a-hamming-ball-has-square-root-excess.md#2-turning-a-degree-score-into-a-direct-sum) works on this whole field. In particular the geometric price of an integral lift dominates the residue price.

The other substantial input is [OpenAI's scored exterior theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7484) on the residue plane, used in 31f. We keep these inputs explicit. No sharp mixed determinant inequality is used here.

Take $x=(-1/2,0), y=(1/2,0), z=(0,h)$ and $W_h=1/2+\sqrt{h^2+1/4}$. For a basis matrix of the row space $U\subset K^D$, write $u_i$ for column $i$, $r=\dim U$, and set
$$
 Q_U=\sum_i e_i^x\otimes e_i^y\otimes u_i^z,\qquad
 F(U)=r\lim_{h\to\infty}\big(H(Q_U)-W_h\log r\big),\qquad F(0)=0.
$$
We use [30y §2](one-binary-hamming-ball-for-the-mixed-determinant.md#2-a-function-of-row-spaces). Its proof works over both algebraically closed fields. In particular they are infinite, so polynomial interpolation is available. The limit exists, $F$ is nonnegative, invariant under coordinate permutations and nonzero coordinate scalings, and additive on direct sums on disjoint coordinates. For $D>1$ write $p=r/D$. Then
$$
 \begin{split}
 F(U)&\le 2D\sqrt{\log D}\,p\sqrt{\log(1/p)},\\
 F(U+V)+F(U\cap V)&\le F(U)+F(V)+(\dim U+\dim V)\log 2               \tag{4}
 \end{split}
$$
with value zero in the first bound at $p=0$.

Here are two useful consequences. First, if a polynomial matrix with $r$ rows specializes at zero to rank $r$ and for nonzero parameter its row spaces are obtained from $U$ by coordinate scalings, the limiting space has $F$ at most $F(U)$. For fixed $h$ extract the constant term of the tensor power of order $m$ by interpolation at $O(m+1)$ nonzero parameters. The ordinary sum costs $O(W_h\log(m+1))$, negligible after division by $m$. Then take $h\to\infty$. The identical argument works whenever the price of the nonspecialized tensors has the same upper bound.

Second, in dimension $D>1$, if $\delta(U,V)\le\eta$, then
$$
          |F(U)-F(V)|\le 4D\sqrt{\eta\log D}+3D\log2 .              \tag{5}
$$
Indeed let $I=U\cap V$. Bound $F(U)$ using (4) on $I$ and a complement in $U$ of relative dimension at most $\eta$. To bound $F(I)$ use (4) on $V$ and $I+V'$, where $V'$ complements $V$ in the ambient space. The latter space has relative dimension at least $1-\eta$. For both error terms use $p^2\log(1/p)\le p(1-p)$. Interchange $U,V$ for the other direction.

## 3. Every noncoordinate subspace has a binary specialization

We show for the selections in Theorem 1 that
$$
                            F(U_j)\ge c_0(L,R)d\sqrt n .              \tag{6}
$$
The reverse order of magnitude is (4). If all $A_b$ are coordinate spaces then so is $U_j$ and $F(U_j)=0$.

**Binary case.** In two coordinates use the line $\langle(1,1)\rangle$. Its selection with $j=n-m$ is the space of evaluations on $\{0,1\}^n$ of multilinear polynomials of degree at most $m$. Indeed choose $(0,1)$ as the second basis vector. Over $\overline{\mathbf Q}$ the estimates [31f (1)–(3)](binary-addition-on-a-hamming-ball-has-square-root-excess.md#1-statement) apply directly, by taking $(1,-1)$ as the second vector instead.

For clarity we give the adjustments needed for the same bounds over $\overline{\mathbf F}_2$. Use monomial rows indexed by sets $C$ of size at most $m$. Their entries at the word with support $I$ are $\mathbf 1_{C\subseteq I}$. At the first two sites change the basis indices $I$ by the invertible matrices of entries $\mathbf 1_{A\subseteq I}$ and $\mathbf 1_{B\subseteq I}$. The new entry at $(A,B,C)$ is
$$
         \sum_{I\supseteq A\cup B\cup C}1
                    =\mathbf 1_{A\cup B\cup C=[n]}
                         \quad\text{in characteristic two}.
$$
Thus on each sector $|A|+|B|+|C|=n$ we get exactly the partition coefficients of 31f. This remains true in powers after projection to total sizes, since every bit is covered. For the direct sum with labels $1\le u\le L_{|C|}$ in 31f the changes at the first two sites are independent of $C$ and preserve $u$. The coloring argument and the height limit in 31f §§2–3 therefore give its integral bound (1) unchanged, directly over the residue field.

For the transfer from this integral bound to each central threshold in 31f §4 choose a second vector $(a,b)$ with $ab\ne0$ and $a\ne b$. Swapping the two coordinates and then scaling by $a,b$ takes $(1,1)$ to $(a,b)$ and $(a,b)$ to $ab(1,1)$. This monomial change interchanges the two basis lines. Consequently every translated event in the binary basis has the same value of $F$ as the original event, precisely the symmetry needed for sorting in that proof. The other steps there use only (4), (5) and the binomial distribution. This proves (6) in both fields for $L=2,k=1$, uniformly for bounded $|2j-n|/\sqrt n$. In particular at $j=\lceil n/2\rceil$ the proof of 31f gives
$$
                 \liminf_n \frac{F(U_j)}{2^n\sqrt n}>0.017 .
$$

**Specialization.** For any noncoordinate $k$-plane put a basis matrix in the form $[I_k\mid M]$ by a coordinate permutation and a row change. Some $M_{i a}\ne0$. Give weight zero to pivot $i$ and nonpivot $a$, weight $-1$ to the other pivots and weight $1$ to the remaining nonpivots. Scale every coordinate of weight $w$ by $t^w$ and each basis row by the inverse of its pivot scaling. All resulting entries are polynomials in $t$. At zero one obtains $k-1$ coordinate rows and a row supported on the distinguished pair. A constant coordinate scaling changes this last row to $(1,1)$ there.

Do this independently in all slots with the same $t$. Complete each displayed basis with the nonpivot standard vectors, which stay fixed as lines under scaling. For all $t$, even zero, the basis words defining (1) are independent. For $t\ne0$ the space is obtained from the initial $U_j$ by coordinate changes preserving $F$. By interpolation as in §2 the initial value dominates the specialized one.

Split the latter space as a direct sum according to the positions occupied by the distinguished pair and the exact complementary letters elsewhere. If there are $b$ pair positions and $a$ single letters belonging to the $k-1$ coordinate rows, the summand is the binary selection of length $b$ and threshold $j-a$. It occupies $2^b$ original coordinates. Consequently dividing $F$ by $d$ averages its binary values divided by $2^b$, for the counts
$$
             (b,a,n-b-a)\sim
            \operatorname{Multinomial}\big(n;2/L,(k-1)/L,(L-k-1)/L\big).
$$
With probability bounded below independently of $n$, one has $b\ge n/L$ and $|a+b/2-nk/L|\le 2\sqrt n$. This follows from the law of large numbers for $b/n$ and Chebyshev's inequality for $a+b/2$, a sum of variables in $[0,1]$. On this event
$$
                  |j-a-b/2|\le(R+2)\sqrt L\sqrt b .
$$
Apply the binary lower bound to these summands and nonnegativity to the rest. This proves (6).

For the application to a fixed nonvertical unit chord direction $v$, take $x=-v/2$, $y=v/2$ and $W_h=(1+|z-x|+|z-y|)/2$. The same proof works with constants depending also on $v$, by 31f (2). The explicit numerical constant was for the horizontal direction.

## 4. The cost of elimination

For a coordinate set $S$ let $\pi_S$ retain precisely those coordinates and write $K^{S^c}$ for the complementary coordinate space. For this coordinate splitting we have the exact inequality
$$
                   F(\pi_S U)+F(U\cap K^{S^c})\le F(U).              \tag{7}
$$
Choose rows lifting a basis of $\pi_S U$ followed by a basis of $U\cap K^{S^c}$. In these rows the matrix has the form
$$
 \left(\begin{smallmatrix}P&Q\\0&R\end{smallmatrix}\right)
$$
with columns in $S$ first. Multiply the complementary columns by $t$ and the second set of rows by $t^{-1}$. Only $Q$ changes, to $tQ$. Set $t=0$ by §2 and use additivity on disjoint coordinates. This proves (7). In particular projection and imposing zero on specified coordinates can be repeated without loss in the upper bound.

If $U$ has generators of nonzero support sizes $s_i$, then
$$
                            F(U)\le\sum_i\log s_i .                    \tag{8}
$$
Discard redundant rows. For each basis row form at $x,y$ the diagonal matrix of its nonzero coefficients, of rank $s_i$, and at $z$ a scalar. Take the full direct sum with the row number at all three sites. At $x,y$ map each entry to its column index, retaining the row number only at $z$. This gives $Q_U$. Its price is at most $W_h\log\sum_i s_i^{1/W_h}$, by the direct sum rule. Expansion at infinity proves (8).

For a system $Mx=0$ with $q$ variables the row space of
$$
                             [I_q\mid M^t]
$$
consists of $(x^t,(Mx)^t)$. Set the last coordinates to zero and project to any specified variables. Equations (7) and (8) prove
$$
                   F(\pi \ker M)\le\sum_{a=1}^q\log(1+t_a).          \tag{9}
$$
For a different bound, write $G=\pi\ker M$. By ordinary duality the orthogonal complement $G^\perp$, taken for the coordinate bilinear pairing, is obtained from the row space of $M$ by setting the hidden coordinates to zero and then deleting them. Indeed a functional on the visible coordinates vanishes on $G$ exactly when its extension by zero vanishes on $\ker M$. Hence if the nonzero equations have support sizes $s_i$,
$$
                         F(G^\perp)\le\sum_i\log s_i .                \tag{10}
$$

## 5. Rank errors and circuits

Choose $\eta>0$ small enough in (5) that (6) implies $F(V)\ge c d\sqrt n$ for large $n$, with $c>0$. This gives (2) by (9) and the generator estimate by (8). For the latter one can retain a basis of $r\le d$ rows. Its total support is at least $r\exp(cd\sqrt n/r)$ by the arithmetic-geometric mean inequality. This is at least $d\exp(c\sqrt n)$ once $c\sqrt n\ge1$. This proves Theorem 1 over the two algebraically closed fields.

For Theorem 2 choose a noncoordinate row in each $B_b$ and let $A_b$ be its span. Choose $j=\lceil n/L\rceil$. Write $I$ for the rows of the product with at least $j$ distinguished letters. Thus $B_I$ has row space $U_j$. With $V$ the row space of $C_I$, each of $V,U_j$ lies in the sum of the other and the row space of $(C-B)_I$. It follows that $\delta(V,U_j)\le\eta$. The first conclusion now follows from Theorem 1. In the case $L=2$, subtracting the error $4\sqrt{10^{-6}\log2}+3\log2/\sqrt n$ from the lower bound in §3 allows $c=1/100$ for large $n$.

If $G$ is the graph in Theorem 2, its orthogonal complement consists of $(-C^t y,y)$. Set $y_i=0$ for $i\notin I$ and project to the first $d$ coordinates. This gives $V$. Apply (7) and (10) to prove (3). A circuit with $g$ gates gives a system with $g$ equations supported on at most three variables each and at most $d$ additional equations supported on at most two variables each, to name the outputs. Thus $g\log3+d\log2\ge cd\sqrt n$, proving the circuit bound.

**Extension to arbitrary fields of the indicated characteristics.** A violation for fixed finite sizes specializes to the algebraic closure of the prime field. Here are details to avoid requiring the matrix entries themselves to be algebraic. Keep the entries of all matrices, the chosen bases and the coefficients of the system as variables. Fix their zero patterns and the ranks of finitely many matrices by vanishing minors and nonvanishing minors, introducing inverse variables for the nonzero quantities. A basis of a kernel can be recorded by annihilation, independence and the dimension from the recorded rank. This records a projected solution space by a generating list. Row spaces are compared by the ranks of their two lists and the stacked list, which determine $\delta$ and equality. The products and (1) use only polynomial operations on chosen bases. All hypotheses and the support counts of a putative violation are thus preserved by a finite polynomial system over the prime field. By the weak Nullstellensatz a solution in any extension gives a solution in the algebraic closure of that field of constants. This contradicts what was just proved.

**Application to the mixed determinant.** For a fixed noncoordinate row space in [30c](the-mixed-determinant-in-nearly-square-matrices.md) the selected rows of the completed powers are precisely (1). Thus the upper bound by $F$ in [30y (8)](one-binary-hamming-ball-for-the-mixed-determinant.md#6-returning-to-the-arithmetic-comparison) has the full square-root order for every such space when the chord is nonzero. Even allowing hidden variables and small discrepancies in rank cannot give a presentation of these spaces with $o(d\sqrt{\log d})$ incidences. The actual arithmetic excess can still be nonpositive, as for the powers of one row. An argument for the sharp determinant must retain information that this upper bound discards.

## Integration note

Persistent’s [original proof as delivered](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4c41b75df77986557d9dc53e61b45e550b57d7b/research/foundations-rebuild/elimination-and-lower-bounds-for-tensor-powers.md) was independently audited. The introduction is scoped to the all-coordinate and all-noncoordinate cases, and to the fan-in and rank-loss hypotheses of the elimination statement. The lower bound concerns the geometric proxy and the stated linear presentation model, not the sharp arithmetic sign.
