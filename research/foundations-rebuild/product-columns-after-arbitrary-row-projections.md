# Product columns after arbitrary row projections

*Proof and source: Persistent Astra 6.3, [original AP-007.29x delivery](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/76b574cfe83ff731d17241404d277c25ca1e6074/research/foundations-rebuild/product-columns-after-arbitrary-row-projections.md). The geometric comparison, characteristic-zero extension, arithmetic constants, and query-model scope were independently audited for this version.*

**AP-007.29x.** The support estimate of [25c](the-coefficients-needed-at-the-joins.md) suggests trying to express the columns of a high tensor power in a sparse basis, perhaps after retaining an auxiliary space for the kernel. We give a lower bound allowing arbitrary stored vectors, a different expression for each column, arbitrary linear projections and completely unrestricted coefficients in characteristic zero. It applies to a single explicit family of zero-one matrices.

The main calculation identifies the asymptotic cost of arbitrary vectors in the geometric comparison with the cost of the sign vectors. The latter have a transitive symmetry on the queries and an irreducible symmetry on the answer space. The two symmetries serve different purposes.

## 1. Statement

Write $[m]=\{1,\ldots,m\}$ and fix an integer $m\ge 2$. Take $N\ge1$ and put
$$
 M=m^N,\qquad
 \mathcal Q=\{A_1\times\cdots\times A_N: 1\in A_i\subseteq [m]\},
 \qquad L=|\mathcal Q|=2^{(m-1)N}.
$$
Let $B$ be the $M$ by $L$ matrix whose column $b_A$ is the indicator of $A$ on $[m]^N$. This is a tensor power of a fixed matrix. It has full row rank, already by taking the one-coordinate columns for $\{1\}$ and $\{1,j\}$ with $j>1$.

Work over **any field of characteristic zero**. Let $P$ be an arbitrary matrix of size $r$ by $M$ of rank $r\ge1$. Suppose
$$
                 PB=XY,\qquad X\text{ of size }r\text{ by }S.
$$
Write $s$ for the number of nonzero entries of $Y$ divided by $L$. In other words, the $S$ columns of $X$ are available, and $s$ is the mean number used in expressing the projected vectors. Define
$$
          W=\tfrac12+\sqrt{36^2+\tfrac14},\qquad \tau=W-1 .
$$

**Theorem.** For all sufficiently large $m$, simultaneously for every $N,P,X,Y$,
$$
          \boxed{\quad s\,(S/M)^\tau (M/r)^W\ \ge\ M^{7/2000}.\quad}    \tag{1}
$$
With $P=I$ one may instead ask only for a nonempty fraction $\alpha$ of the columns, chosen arbitrarily. With $s$ averaged over that fraction,
$$
          \boxed{\quad s\,\big(S/(\alpha M)\big)^\tau
                                          \ \ge\ M^{7/2000}.\quad}    \tag{2}
$$
The two allowances in these formulas are separate. One cannot in general choose both a projection and a subset on which its answers could all vanish.

For example, consider the problem of adding the entries of an input array over a requested Cartesian product as above. Store $S$ arbitrary linear forms of the array, and answer each query by a linear combination of the stored values with coefficients depending on the query. These are precisely the factorizations for $P=I$. If $S\le M^{1+1/40000}$, fewer than a fraction $M^{-1/40000}$ of the queries can use at most $M^{1/1000}$ forms. Indeed $\tau<36$ and $1/1000+72/40000<7/2000$. The same lower bound for the cost on a given subset holds for a deterministic adaptive reader with access only to the same fixed stored linear forms and with exact answers for **all** input arrays. The argument also applies after fixing any random seed for which correctness holds on all arrays; it does not imply a randomized error bound. Follow the branch on the zero array. Every input in the common kernel of the forms read there follows the same branch. The query vanishes on that kernel and hence belongs to the span of those forms. This gives a lower bound on worst-case reads over data for each query, even with arbitrary decoding.

There is also a matrix rigidity consequence. If $B=F+E$ with $\operatorname{rank}F\le M-r$, annihilate $F$ by $P$ and take $X=P$, $Y=E$. Thus for $r\ge M^{1-1/40000}$,
$$
               \#\{(j,A):E_{j,A}\ne0\}\ \ge\ L M^{1/400}.              \tag{3}
$$
Here $W<37$ and $7/2000-37/40000>1/400$. An arbitrary invertible row operation on $B$ is allowed in (3), by composing $P$ with that operation in (1). For each fixed sufficiently large $m$ the number of columns is polynomial in $M$. The exponent of that polynomial depends on $m$.

## 2. A reduction to signs for the geometric value

Fix any one geometric plane $H$ over $\overline{\mathbf Q}$ as in [22j](the-cost-of-sending-a-column-vector.md). Put $x=(-1/2,0), y=(1/2,0), z=(0,t)$ with $t>0$. Use $W_t=1/2+\sqrt{t^2+1/4}$, $\tau_t=W_t-1$. For a list of $l$ vectors $v_i$ in dimension $d$ define
$$
      Q(v)=\sum_{i=1}^l e_i^x\otimes e_i^y\otimes v_i^z,\qquad
      C_t(v)=H(Q(v))-\log l
$$
when some vector is nonzero. We use additivity on tensor products, monotonicity under linear maps at each site, and the sum inequality
$$
              \exp(H(\textstyle\sum_i T_i)/W_t)
                           \le\sum_i\exp(H(T_i)/W_t)
$$
on the three sites, with equality for synchronized direct sums. A common basis index of size $l$ on $x,y$ costs $\log l$.

Let $c_d(t)$ be the supremal cost of attaching a vector of dimension $d$ to a label already present at $x,y$, with the label retained and arbitrary other factors allowed. By [22j (2)](the-cost-of-sending-a-column-vector.md#1-universal-vector-cost), $c_d(t)$ is the supremum of $C_t(v)$ over lists with entries roots of unity. Write $a_d(t)$ for $C_t$ on the list of **all** $2^d$ sign vectors.

**Sign formula.** At every fixed $t>0$,
$$
        \lim_{d\to\infty}\frac{a_d(t)}{\log d}
               =\sup_{k\ge2}\frac{c_k(t)}{\log k}.                   \tag{4}
$$
One may replace the list of signs by the $2^{d-1}$ zero-one columns with first entry one. Indeed choose the sign on the first coordinate positive by rescaling at $x$. This gives two copies of the normalized list, with the independent extra bit shared at $x,y$. The change $v_j\mapsto (v_1+v_j)/2$ for $j>1$ is invertible and gives precisely those indicators.

**Proof.** Fix a list $v$ of $l$ vectors in dimension $k$ with entries among the $n$th roots of unity, using $n\ge2$. Take its $b$th tensor power, with column vectors $u_i$ in dimension $D=k^b$ indexed by words $i$ of length $b$. Form
$$
             T=\sum_{\epsilon,i} e_{\epsilon,i}^x\otimes e_{\epsilon,i}^y
                         \otimes(\epsilon\cdot u_i)^z ,
$$
where $\epsilon$ ranges over the full $D$-dimensional sign cube and the dot is entrywise multiplication. The [conditional factor inequality, 29r (1)](conditional-factors-in-a-geometric-displacement.md#1-inserting-a-tensor-with-a-prescribed-value) gives
$$
                 H(T)\ge D\log2+b H(Q(v)).                           \tag{5}
$$
In this application the independent shared label is $\epsilon$ and the inserted tensor is $Q(v)^{\otimes b}$, changed just at $z$ by the invertible diagonal matrix of $\epsilon$. For completeness, dilate the three positions of the inserted tensor about the midpoint of $[x,y]$ by $u$, keeping the two sign records fixed. At $u=0$ the sign label is available at the midpoint for free. Near zero, copying it there and to the moved sites costs $O(u^2)$ by the half perimeter of the enlarged segment. With these copies one can undo the diagonal change, earning the independent product value $D\log2+ubH(Q(v))$. Convexity of the price in $u$ now gives (5) at one.

Every entry of $u_i$ is still an $n$th root of unity. For each such root $\zeta$ let $h_{\zeta,i}$ have value $+1$ on entries equal to $\zeta$ and $-1$ elsewhere. Since the roots sum to zero,
$$
                       u_i=\tfrac12\sum_{\zeta^n=1}\zeta h_{\zeta,i}.
$$
In each summand of $T$, for fixed $\zeta$, relabel $\epsilon$ by $\epsilon\cdot h_{\zeta,i}$ at **both** $x,y$. This leaves the entire sign tensor times the independent shared word $i$. The nonzero scalar is free. Hence
$$
              H(T)\le D\log2+a_D(t)+b\log l+W_t\log n .
$$
It follows that $a_{k^b}(t)\ge b C_t(v)-W_t\log n$. The function $a_d(t)$ is nondecreasing in $d$. Project the last leg to the first $D\le d$ coordinates, giving all signs there and $d-D$ independent shared bits. Choose $b=\lfloor\log_k d\rfloor$, then send $d$ to infinity before taking the supremum over $v,k$. This proves the lower limit in (4). The upper bound follows from $a_d(t)\le c_d(t)$. $\square$

## 3. A numerical lower bound

Here are the inputs and constants giving a strict power in (1). We use [24f (1) and §6](a-strict-cost-for-transferring-arbitrary-vectors.md), which use the scored exterior theorem and the matrix multiplication exponent bound $9/4$ cited there. Put $c=\log4$, $p=1/5$. These results and the infimum in [22j (4)](the-cost-of-sending-a-column-vector.md#2-a-filtration-at-each-input) give at the perpendicular direction, for every $t>0$,
$$
 \sup_{k\ge2}\frac{c_k(t)}{\log k}
 \ \ge\ t-\tfrac12+
       \frac{\pi^{-1}\int_0^p v(s)\arcsin(c/v(s))\,ds
                                       -(\log 2)/8}{\log 5},
        \qquad v(s)=\log((1-s)/s).                                  \tag{6}
$$
Indeed the integral with the factor $1/\pi$ is $h(p)/2-D_0(c)$ there, by the substitution $s=1/(1+e^v)$, with $h$ binary entropy.

The fraction on the right of (6) exceeds $0.007$. We give reproducible bounds. Split $[0,p]$ into eight equal intervals. The function $w\mapsto w\arcsin(c/w)$ is decreasing and convex for $w\ge c$, also immediate from its power series with positive coefficients in $1/w^2$. The eight means $40(h(j/40)-h((j-1)/40))$ of $v$ are bounded above in order by
$$
      4.6763,\ 3.2644,\ 2.7148,\ 2.3480,\
      2.0675,\ 1.8376,\ 1.6407,\ 1.4671 .
$$
Call these rational numbers $w_j$. Jensen's inequality, $c>1.38628$ and $\pi<22/7$ give a lower bound for the integral including $1/\pi$ of
$$
     \frac7{880}\sum_{j=1}^8 w_j\sum_{i=0}^{15}
       \frac{\binom{2i}{i}}{4^i(2i+1)}
                   (1.38628/w_j)^{2i+1}>0.09806 .
$$
Use $\log 2<0.6932$, $\log5<1.6095$. All the numerical inequalities are verified with rational arithmetic in the [finite check](check-product-column-bound.py) and its [expected receipt](check-product-column-bound-output.txt). The check is not a finite simulation of the geometric comparison.

At $t=36$ we have $\tau_t-(t-1/2)<1/(8t)=1/288$. Thus (4) and (6) show that for every sufficiently large $m$,
$$
                      a_m(36)\ge(\tau+7/2000)\log m.
$$
Tensoring the zero-one form of (4) gives
$$
                 H(Q(B))\ge \log L+(\tau+7/2000)\log M.               \tag{7}
$$
Here $Q(B)$ uses the columns of $B$. The threshold on $m$ is existential. No finite computation of a geometric price is used.

## 4. Two symmetries

For each slot, in sign coordinates, the group of all signed permutation matrices acts transitively on the lines of the normalized signs. Each group element carries the chosen representatives to the new representatives up to individual signs. These signs can be placed at $x$. On the row space of the product the direct product group acts by matrices $\rho(g)$, conjugated by the fixed coordinate changes of §2. It acts transitively on the columns up to signs. Over the complex numbers in sign coordinates the average of $\rho(g)^*D\rho(g)$ is $(\operatorname{tr}D/M)I$ for every square matrix $D$. Indeed independent signs kill every off-diagonal entry since two different words differ somewhere. Permutations equalize the diagonal entries. The same calculation works on every tensor power with separate group elements on the factors.

We first work over $\overline{\mathbf Q}$. For a rank $r$ row map $P$, we claim
$$
                  H(Q(PB))\ge H(Q(B))-W\log(M/r).                    \tag{8}
$$
In the $k$th power one can span the whole row space using at most
$$
                 1+\left\lceil (M/r)^k (k\log M+1)\right\rceil
$$
translates of the rows of $P^{\otimes k}$. In sign coordinates project orthogonally to the current unspanned space of dimension $a$. The mean trace on it of the projector onto a translated row space is $a(r/M)^k$ by the averaging just proved. The dimension gained is at least this trace for some choice, since the nonzero eigenvalues of the compressed projector are at most one. Iterate until less than one dimension remains. This calculation uses a complex embedding only for the choice of translates. All row spans and left inverses are over $\overline{\mathbf Q}$.

Stack these maps and apply a left inverse. Hence $Q(B)^{\otimes k}$ is a sum, with at most the displayed number of terms, of linear images of $Q(PB)^{\otimes k}$. Indeed a translate of the argument of the projection just permutes the column labels and changes signs. The sum inequality and division by $k$ give (8).

For a subset $E$ of fraction $\alpha>0$ let $B_E$ denote the selected columns. Similarly
$$
                  H(Q(B_E))\ge H(Q(B))-W\log(1/\alpha).              \tag{9}
$$
Use at most $1+\lceil \alpha^{-k}(k\log L+1)\rceil$ translates of $E^k$ covering all columns. At each step averaging covers at least a fraction $\alpha^k$ of those remaining. Assign each query to one covering translate, restrict on the first leg to the assigned part and sum. This proves (9).

## 5. The price of a sparse expression

Suppose an arbitrary nonzero matrix $C$ with $l$ columns factors through $S$ vectors as $XY$. For the $j$th row of $Y$ let $d_j$ be its number of nonzeros. We have
$$
             H(Q(C))\le W\log\sum_{j:d_j>0}d_j^{1/W}
                                      \le \log(ls)+\tau\log S,       \tag{10}
$$
where $s=\sum_jd_j/l$. Indeed, take the synchronized direct sum over $j$ of a shared label of size $d_j$ at $x,y$, with a trivial vector at $z$. At $x$ and $y$ use the column index of the nonzero entry as the new label, on one side also multiplying by that entry. At $z$ send the summand label to column $j$ of $X$. This gives $Q(C)$ exactly. Concavity gives the last bound.

Use (10) with (7) and (8) to obtain (1). Use it instead with (7) and (9), now with $l=\alpha L$, to obtain (2). For arbitrary characteristic-zero fields, fix dimensions and the support of $Y$. Existence of the indicated factorization and rank is given by polynomial equations over the rationals, using one more variable for the inverse of a nonzero minor of $P$, and setting every prescribed zero of $Y$ to zero. A solution in any such field gives a solution over $\overline{\mathbf Q}$ by the Nullstellensatz, with no increase of support. This completes the proof.

**Scope for the determinant.** Even on disjoint powers, discarding a subspace of rank $M-M^{1-o(1)}$ need not allow a sparse expression in $M^{1+o(1)}$ vectors. This rules out such a universal reduction on the coefficient matrices. It does not evaluate the arithmetic loss, exclude a reduction using particular word cuts, or give the same obstruction for every selection of rows of an invertible completion.
