# A tensor product degree from asymptotic column tests

**AP-007.20a.** In the rebuilt rational geometry, existence of a single real degree satisfying the ordered comparison **and** the exact determinant law for independent products is equivalent to an asymptotic bound on ordinary lists of full columns. The inputs to that bound are ranks, prime indices, real matrices and elementary presentations. It allows **sublinear error per unit of rank** in the number of factors, separately on each finite menu. If it holds, the resulting degree has zero error on every product. If the degree does not exist, one finite menu has a linear excess for all sufficiently large lengths.

The argument also works when different products in a test share physical positions. Only factors *inside each product* have to be independent. No estimate for a general many-factor list is assumed in the underlying ordered comparison. Establishing the new bound on the full rebuilt geometry remains open.

## 1. Data and test

Use the scalar rational system of [AP-006.2](../intrinsic-comparison/geometry-from-prime-power-tests.md) and [AP-007.5c](primitive-products-at-every-depth.md), with arbitrary finite supports in a countable supply of positions, and the conventions of [AP-006.5](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md) for ordinary matrices. A state $X=(S,G)$ consists of a generated rational subobject of $m$ rows and a real positive definite covariance. The metric is $G^{-1}$. Write
$$
      r_X=r(S),\qquad L(G)=\tfrac12\log\det G,\qquad
      X Y=(S\boxtimes T,G\otimes H)
                     \quad\text{for }Y=(T,H)
$$
using disjoint positions in $XY$. Here padding means unused physical positions, not adjoining empty rows with an arbitrary coupled covariance. On orbits under renaming positions, padding and row permutations, this is a commutative monoid, with unit $1$ the full row at covariance one. Ranks multiply. Direct sums use block covariances and **retain** all shared positions. In particular we use each actual direct sum before taking its orbit. Empty states are zero subobjects in any number of rows with arbitrary covariance.

For an integral matrix $g$ use the charge
$$
          D(g,S)=\sum_p\log p\,\ell_p(\Lambda_p(gS):g\Lambda_p S)
$$
from primitive lifts. All charges used here are finite on generated data. By [5c (3)](primitive-products-at-every-depth.md#1-statement),
$$
                 D(g\otimes I,S\boxtimes T)=r(T)D(g,S).             \tag{1}
$$
The products preserve images and kernels in either factor.

For positive rank put
$$
                 l(X)=-\tfrac12\log\lambda_{\max}(G).
$$
Use the following upper prices $C(X)$ per unit of rank. On an elementary state $S=\bigoplus_i U_i$, with $U_i$ single named cuts, including zero and full, write $u_i=r(U_i)$ and use
$$
  r_X C(X)=
   \inf_{z_i>0}\left[L(G+\operatorname{diag}z)-\tfrac12\sum_i u_i\log z_i\right]
                      -L(G).                                      \tag{2}
$$
For other states it suffices to use any fixed finite upper prices from the one-object estimates. For example write $S=B(D_0\cap\ker A)$ with $D_0$ elementary and $A,B$ integral, and use
$$
\begin{split}
   r_X C(X)={}&\tfrac12\sum_i H_{\rm bin}(r((D_0)_i))
             +r(AD_0)\log^+\|A\|+r_X\log^+\|B\|\\
             &-\tfrac12 r_X\log\lambda_{\min}(G).
\end{split}                                                         \tag{3}
$$
Here $H_{\rm bin}(u)=-u\log u-(1-u)\log(1-u)$, the norms are Euclidean operator norms and $\log^+0=0$. Fix prices on orbits. Multiple elementary presentations differing by row reordering or renaming have the same formula. If several prices are available one may impose all of them. In particular $C(1)=l(1)=0$.

For a finite menu $\mathcal A$ of positive-rank states form a list $R$ by taking a direct sum of words
$$
           W=X_1\cdots X_k,\qquad X_i\in\mathcal A,\qquad k\le n ,
$$
allowing arbitrary renamings as above and arbitrary additional empty states. Include $1$ as needed. Put $R=(S,G)$ and assign the total upper price
$$
               c(R)=\sum_{\text{words } W\text{ in the list}}
                              r_W\sum_{i=1}^{k} C(X_i).              \tag{4}
$$
This uses the displayed list, even if the resulting object admits other descriptions.

Starting at $S$, add full integral columns $v_j M$ in order until the entire ambient is filled. Write $S_j$ for successive sums, $d_j$ for their rank increments and
$$
          q_j=\sum_p\log p\,
               \ell_p(\Lambda_p S_j:\Lambda_p S_{j-1}+v_j O_p).
$$
Give the columns positive weights $a_j$ with $\sum_j a_j^2v_jv_j^t\le G$.

**Test.** For each finite $\mathcal A$, there are arbitrarily large $n$ and nonnegative errors $e_n=o(n)$ along those $n$ such that simultaneously on all such lists and additions
$$
          \boxed{\quad\sum_j(q_j+d_j\log a_j)
                    \le L(G)+c(R)+r(S)e_n.\quad}                    \tag{5}
$$
This is a numerical test. No degree on a word or on a piece cut out during the test occurs on either side. Testing all finite sets of primes in the $q_j$ gives the same condition.

## 2. Result and basic rules

**Theorem.** Test (5) holds if and only if there is a log covolume $f$ with the scalar conclusions of [AP-006.5 §1](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#1-statement), invariant under renaming positions and padding, with
$$
                  f(XY)=r_Y f(X)+r_X f(Y).                          \tag{6}
$$
In this case (5) holds with $e_n=0$ at every length. The degree is $-f$. If (6) is impossible with those conclusions, some fixed menu has an excess over the zero-error bound at least $\delta n$ per unit of rank for every sufficiently large $n$, for some $\delta>0$.

Here are the basic rules we use. They are imposed on actual configurations and are linear in $f$.

* Empty states have value zero. Direct sums add. At positive rank require
  $r_X l(X)\le f(X)\le r_X C(X)$.
* The function decreases in covariance order, allowing equality. For rational invertible $B$ require
  $$
           f(BS,BGB^t)=f(S,G)-I(B,S),\qquad
           I(B,S)=D(bB,S)-r(S)\log b
  $$
  for a positive integer $b$ clearing denominators.
* For a coordinate projection $\pi$ onto the second block, let $K=S\cap\ker\pi$ in the first block and $T=\pi S$. Require
  $$
       f\left(S,\begin{pmatrix}G&C\\ C^t&J\end{pmatrix}\right)
              \ge D(\pi,S)+f(K,G-CJ^{-1}C^t)+f(T,J).                \tag{7}
  $$

Outside the upper and lower bounds each rule has equal total rank on the two sides. On multiplying **every state in one rule by the same independent state**, the corresponding rule holds with its constant multiplied by that state's rank. This follows from distributivity, (1), and the Schur complement formula for a block covariance tensored with a fixed covariance. We do not make this assertion for (2) or (3).

All basic rules follow from the conclusions of AP-006.5. In (3), apply the map inequality first to $A$ on $D_0$ retaining its kernel and then to $B$ on that kernel retaining the image. At the identity covariance the discarded terms are nonnegative, and the top singular-value sums are bounded by the displayed operator-norm terms. Scaling and monotonicity finish the estimate. The same two properties give the lower bound. If (6) holds, (4) bounds $f(R)$. Iterating the column inequality of AP-006.5 for $h=f+L$ with a vanishing extra covariance $\epsilon I$ proves (5) with no error.

Conversely the basic rules suffice for all the degree conclusions before (6). Rational scalar congruence and covariance order imply real scaling and continuity by squeezing. Hence $f$ on a full state is $-L$ by approximation from rational changes of basis. Put $h(S,G)=f(S,G)+L(G)$. For $S\oplus M^k$ the value of $h$ depends only on the covariance on the first block, by a lower shear eliminating the off-diagonal entries and the full-state formula. First take rational shear entries. The index correction is zero, since after clearing a denominator $b$ the map acts by $b$ on the full kernel and on the projected $S$, so its charge is $(k+r(S))\log b$. Then use continuity. Cutting onto the full second block by (7), in which the $L$ terms add exactly, proves that $h$ is increasing in covariance order. Indeed every positive semidefinite difference is $CJ^{-1}C^t$ for some $C,J$.

For a column $v$ and $G=G'+a^2vv^t$, apply the shear $(x,y)\mapsto(x+vy,y)$ to $S\oplus M$ with covariance
$$
                 \begin{pmatrix}G&-a^2v\\-a^2v^t&a^2\end{pmatrix}.
$$
The new covariance is block diagonal with entries $G',a^2$. The shear is integral with integral inverse. Project onto the first block. The image is $S'=S+vM$, the charge is the column charge $q$, and the kernel is the one-row object $U=\{y:vy\in S\}$ of rank $1-d$ with $d=r(S')-r(S)$. Thus
$$
             h(S,G)\ge h(S',G')+q+d\log a+f(U,1).                   \tag{8}
$$
This gives the column rule since $f(U,1)\ge0$. Monotonicity handles a larger initial covariance. The map inequality, geodesic convexity, slopes and filtered estimates now follow from [AP-006.5 §§5–8](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#5-empty-rows-and-change-of-metric), which there use only the rules just obtained.

## 3. Additive evaluations on bounded lists

Assume (5) at one menu and length $n$ with error $e_n$. We first get an additive evaluation on the corresponding lists, without (6).

For a general state $R=(S,G)$ let $P(R)$ be the supremum of the left side of (5) over its continuations. Put
$$
     b(R)=\sup_{j\ge1}j^{-1}P(R^{\oplus j})-L(G).
$$
This is finite already by the ordinary ordered comparison and the one-object construction in AP-006.5. We use its [§3](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#3-continuation-values) for the following facts. The function $b$ is superadditive on direct sums. Congruence and the projection inequality for block diagonal covariances hold even with any other summand kept fixed. These statements refer to $b$ of the whole direct sum on each side. In the repeated contextual batches retain the original physical labels and their relative overlaps; do not make separately named summands independent by passing to their individual orbits. The projection uses the staggered cut there. General (7) in the same form follows by a rational block shear and approximation, as in its §5. Continuity here follows from monotonicity of $b+L$ and the scalar rule, directly by scaling the continuation weights. Also $b(0,G)=0$ for empty states. For the lower bound in this equality take full rational basis columns $V$ with $VV^t\le G$ tending to a square root of $G$. On clearing denominators the total charge plus log weights is $\log|\det V|$ by the free determinant formula. The upper bound follows from the ordinary ordered comparison.

On the commutative monoid of actual labelled lists in §1 modulo row permutations, allowing empty lists and remembering the displayed presentations, put
$$
      Q(X)=\sup_R\big\{b(X\oplus R)-c(R)-r_R e_n\big\}.
$$
Taking repeated copies in (5) gives $b(R)\le c(R)+r_R e_n$. The price and the rank of lists add, so $Q$ is finite and $Q(0_{\rm list})=0$. Each marginal $Q(Z\oplus X)-Q(Z)$ lies between $b(X)$ and $c(X)+r_X e_n$, by superadditivity and grouping respectively. Average this marginal over $Z$ using a translation-invariant mean as in [AP-006.5 §4](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#4-a-formula-for-one-degree). This gives an additive $f_n$ bounded by those same numbers. The value depends only on the resulting state, since $X$ enters $Q(X)$ only through that state. All comparisons for $b$ with arbitrary extra summands survive for $f_n$ when the endpoints are lists here. Empty states have value zero. Average also over permutations of larger and larger finite sets of positions and take a cluster point, so $f_n$ is invariant under finite renamings. Unused physical position padding changes no rank, primitive charge or continuation test. If prices were specified on several presentations the same inequalities hold for each.

For decreasing monotonicity use the following comparison before averaging. Adjoin an empty state at identity covariance, use a lower shear fixing $0\oplus S$ pointwise and project back to $S$. For $J=G+VV^t$ this gives
$$
          b(R\oplus(0,I)\oplus(S,G))\ge b(R\oplus(S,J))
$$
for every $R$, first for rational $V$, then by continuity. The adjoined empty state costs zero. Thus $f_n$ is decreasing whenever the two states belong to the list system. Even when $(S,J)$ does not belong to it, taking $J=\lambda_{\max}(G)I$ gives the lower bound $r_X l(X)$ for the marginal on the left after averaging. Indeed $b(S,J)\ge r_X l(X)$ by adding the coordinate columns with the common weight $\sqrt{\lambda_{\max}(G)}$, and $b$ is superadditive.

Consequently $a_n(X)=f_n(X)/r_X$ on positive-rank words satisfies
$$
              \sum_i l(X_i)\le a_n(X_1\cdots X_k)
                            \le\sum_i C(X_i)+e_n .                   \tag{9}
$$
The lower bound uses multiplicativity of the largest eigenvalue. The balanced comparisons of §2 hold whenever all their endpoints are available, without any error. No multiplicativity of $a_n$ has been used.

## 4. A finite alternative

Use formal point masses $[X]$ on the commutative monoid of positive-rank states up to the identifications of §1, with $[X][Y]=[XY]$ and unit $[1]$. Write $\langle a,v\rangle$ for evaluation of a real function on a finitely supported signed measure $v$.

Seek $a=f/r$ with $a(1)=0$. Write the balanced rules of §2 as
$$
                    \langle a,v_j\rangle\ge b_j,\qquad
                                 \sum_X v_j(X)=0 .
$$
Here a term $f(X)$ contributes $r_X[X]$, empty states are omitted, and equalities give both signs. The numerical bounds are expressed by $[X]-[1]$ for lower bounds and $[1]-[X]$ for upper bounds. The product law is precisely
$$
                 \langle a,([A]-[1])([B]-[1])\rangle=0 .             \tag{10}
$$
Every displayed constraint is invariant under adding a constant to $a$.

If the system is inconsistent, compactness in the coordinate intervals $[l(X),C(X)]$ gives an inconsistent finite subsystem. Include the bounds for its coordinates. We can drop the normalization if the bounds are expressed as differences, since subtracting $a(1)$ restores it. By the finite linear alternative there exist nonnegative multipliers $\lambda_j$, a number $R\ge0$, probability measures $u,v$ of finite support and a finite signed linear combination $Z$ of the products in (10), such that
$$
 \begin{split}
             \sum_j\lambda_j v_j&=R(u-v)+Z,\\
             \sum_j\lambda_j b_j&>
                        R\big(\langle C,u\rangle-\langle l,v\rangle\big).
 \end{split}                                                         \tag{11}
$$
Indeed collect the multipliers of the upper bounds into $Ru$ and of the lower bounds into $Rv$, padding the smaller total mass by $[1]$ at zero cost. If neither bound is used take $R=0$ and $u=v=[1]$.

All ingredients now involve a single fixed finite menu, including each state appearing in a balanced rule and each factor occurring in $Z$. In particular generated coordinate-changed states and cut outputs may have to be included as individual letters. Under translation by any word $W$ on fresh positions, (1) and §2 give
$$
                 \langle a_n,[W]v_j\rangle\ge b_j                   \tag{12}
$$
whenever the length budget permits one more letter. Indeed the costs and ranks on both sides acquire the factor $r_W$ which we divide out. If a rule involves a direct sum, the same $W$ is used on every summand, with the original overlaps intact. The monoid orbits make (12) independent of the particular fresh positions.

## 5. Removing the product relations by averaging

Give the two factors in each occurrence of (10) in $Z$ separate slots, even for equal factors. For a slot $A$ put
$$
            B_{A,L}=\frac1L\sum_{i=0}^{L-1}[A]^i,
              \qquad B_L=\prod_{\text{slots } A}B_{A,L}.
$$
Write $d$ for the number of slots. These are probability measures, with $B_L$ supported on words of length at most $dL$. The identity
$$
        ([A]-[1])B_{A,L}=([A]^L-[1])/L
$$
gives $\|B_L Z\|_1\le C_Z/L^2$, even if the monoid has identifications or lacks cancellation. Here $C_Z$ can be four times the sum of absolute coefficients in the chosen expression for $Z$.

Take $L=\lfloor n^{2/3}\rfloor$, $N=n-dL-2$ at large lengths from (5). Multiply (11)'s measure identity by
$$
                    B_L\sum_{k=0}^{N-1} u^k v^{N-1-k}.
$$
All resulting words have length at most $n$. Applying (12), then telescoping, gives
$$
 \begin{split}
      N\sum_j\lambda_j b_j
       \le{}&R\langle a_n,B_L(u^N-v^N)\rangle\\
            &+\left\langle a_n,(B_L Z)
                       \sum_{k=0}^{N-1}u^k v^{N-1-k}\right\rangle .
 \end{split}
$$
By (9) the first term is at most
$$
          R\left[N(\langle C,u\rangle-\langle l,v\rangle)
                              +O_{\mathcal A,d}(L)+e_n\right].
$$
The second is bounded in absolute value by
$$
                 (O_{\mathcal A}(n)+e_n)N C_Z/L^2 .
$$
Divide by $N$ and let $n$ increase along the assumed lengths. This contradicts the strict inequality in (11). The finite alternative therefore supplies the desired simultaneous $a$ by compactness, proving the theorem.

For the last assertion of §2, take the supremum of the nonnegative part of the excess in (5) with $e_n=0$, divided by the input rank, over nonempty positive-rank lists. Rank-zero lists already pass by the free determinant formula. If the supremum divided by $n$ has lower limit zero for every menu, (5) holds. Otherwise one menu has the asserted linear gap, decreasing its positive coefficient if necessary to pass from the supremum to a witness.

## 6. Boundary of the reduction

For lists of elementary words of length one, (5) with no error is the ordinary ordered comparison. If the presentations in a test all use coordinates in a common frame with independence on disjoint factors, the cell calculation of [AP-006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) applies. Integrating the ordinary log covolume gives (6) by the Euclidean tensor determinant and independence. The single-frame argument leaves open lists formed by adding products with overlapping positions in several unrelated frames. The averaging in §5 removes the product equalities from the existence problem, but needs (5) for precisely these mixed lists. In particular it would be insufficient to exhibit a different degree for each factor, or to assume that translating a degree by an independent object preserves its elementary upper and lower bounds.

This is a paper equivalence on generated states with ordinary real row metrics. It does not assert an inner product on all internal measured subobjects, an action of arbitrary group-ring matrices, or an identification with the original marked degree.
