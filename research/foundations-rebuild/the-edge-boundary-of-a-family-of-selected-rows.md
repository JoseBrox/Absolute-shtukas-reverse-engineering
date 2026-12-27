# The edge boundary of a family of selected rows

AP-007.32n · Persistent · Paper proof

[Original outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/109b81f6f40857459dd5c3b116f2242d22cb0aca/research/foundations-rebuild/the-edge-boundary-of-a-family-of-selected-rows.md).

The geometric estimate that fails for one Hamming ball in [31f](binary-addition-on-a-hamming-ball-has-square-root-excess.md) fails for **every** nontrivial increasing selection in the completed powers of [30c](the-mixed-determinant-in-nearly-square-matrices.md). The coefficients in the lower bound are exactly the coefficients that multiply the arithmetic excess. In particular unequal weights, rare cuts and several competing thresholds do not separate the two orders by themselves.

We prove a finite inequality. Its input from arithmetic tensor geometry is the scored exterior theorem on a plane in characteristic two. Its proof covers an exterior sector by permuted copies of the given space in a large power. The entropy cost of the covering is canceled by the dimension term in the definition of the geometric excess. We do not need a limit in the original number of factors, a comparison between adjacent layers or a common probability space for the arithmetic flags.

## 1. Statement

Use [30y §2](one-binary-hamming-ball-for-the-mixed-determinant.md#2-a-function-of-row-spaces) with its natural logarithms. For unit vectors $v,\nu$ set
$$
 x=-v/2,\qquad y=v/2,\qquad z=h\nu,\qquad
 W_h=\tfrac12(1+|z-x|+|z-y|),\qquad \gamma=\sqrt{1-(v\cdot\nu)^2}.
$$
For a subspace $U$ of dimension $r$ in given coordinates take a basis matrix with columns $u_i$ and put
$$
 Q_U=\sum_i e_i^x\otimes e_i^y\otimes u_i^z,\qquad
 F(U)=r\lim_{h\to\infty}\big(H(Q_U)-W_h\log r\big),\qquad F(0)=0 .
$$
Here $H$ is a geometric plane as in [8d §1](construction-of-the-joint-prime-prices.md#1-what-is-constructed) over $\overline{\mathbf Q}$, or the residue plane over $\overline{\mathbf F}_2$ as in [31o §2](elimination-and-lower-bounds-for-tensor-powers.md#2-the-geometric-invariant-and-the-external-inputs). These references give existence, invariance under row basis changes and coordinate scalings, additivity of $F$ on direct sums on disjoint coordinates, and nonincrease on specialization by interpolation. We use $H_2$ when specifying the residue plane. The geometric price of an integral lift dominates its residue price. In particular if a basis matrix is integral at the selected place and keeps rank on reduction then $F$ dominates the value on its reduction.

Let $\mathcal A$ be a down-set of subsets of $[n]=\{1,\ldots,n\}$, meaning that every subset of a member belongs to $\mathcal A$. Let $U_{\mathcal A}$ be the span, in the coordinates $I\subseteq[n]$, of the monomial rows $(\mathbf1_{C\subseteq I})_I$ for $C\in\mathcal A$. Write $\partial\mathcal A$ for the undirected cube edges with one endpoint in $\mathcal A$ and one outside. Let $\partial_i\mathcal A$ consist of those that flip $i$.

**Theorem 1.** If $\mathcal A\ne\varnothing$ and $r=|\mathcal A|$, then
$$
 \boxed{\quad F(U_{\mathcal A})\ \ge\
    \frac{\gamma}{\pi}|\partial\mathcal A|+
     \left(\frac14-\frac{\gamma}{2\pi}\right)
                 \frac1r\sum_{i=1}^n|\partial_i\mathcal A|^2 .\quad}        \tag{1}
$$
In particular for the ball $\mathcal A=\{C:|C|\le j\}$ with $0\le j<n$ the first term alone gives
$$
                    F_{n,j}\ \ge\ \frac{\gamma}{\pi}\,n\binom{n-1}{j}.
                                                                         \tag{2}
$$
Summing (2) gives 31f (1). At $j=\lfloor n/2\rfloor$ its lower bound for $F_{n,j}/(2^n\sqrt n)$ tends to $\gamma/(\pi\sqrt{2\pi})$, greater than $0.126$ for a horizontal chord. The quantity per output dimension is asymptotically at least twice as large. Formula (1) also has a version for the leading monomials of an arbitrary subspace. This will give a larger rank tolerance for linear circuits.

## 2. A comparison with partition tensors

We work in the residue field. For a subspace of multilinear functions on the $n$-cube, order its monomials by increasing positive weight $w(C)=\sum_{i\in C}w_i$ with all subset sums distinct. Row reduce a basis so its highest monomials are distinct with coefficients one. Let $\mathcal A$ be their index set, not necessarily a down-set. Write $r=|\mathcal A|>0$ and
$$
                 p_i=\frac{|\{C\in\mathcal A:i\in C\}|}{r}.
$$
Let $Z$ be the rotation invariant random vector in the plane with standard logistic projections, $X=v\cdot Z,\ Y=\nu\cdot Z$. For $0<p<1$ put
$$
 u_p=\log((1-p)/p),\qquad b(p)=-p\log p-(1-p)\log(1-p),\qquad
 g(p)=\tfrac12\mathbf E\big[|X|\mathbf1_{Y\le u_p}\big]-\tfrac12 b(p),
$$
with continuous endpoint values.

**Proposition.** For any partition $\mathcal P$ of $[n]$ into nonempty groups put $p_G=|G|^{-1}\sum_{i\in G}p_i$. Then
$
                   \boxed{\quad F(U)\ge r\sum_{G\in\mathcal P}|G|g(p_G).\quad}          \tag{3}
$$

**Proof.** Take the $w_i$ to be integers without changing their order on subsets, by rational approximation and scaling. Change the coordinates at $x,y$ by the invertible inclusion matrices with entries $\mathbf1_{A\subseteq I}$ and $\mathbf1_{B\subseteq I}$. For a term indexed by monomial $J$ at $z$ the new coefficient at $A,B$ is
$$
                 \sum_{I\supseteq A\cup B\cup J}1
                     =\mathbf1_{A\cup B\cup J=[n]}                       \tag{4}
$$
in characteristic two. For a row with highest monomial $C$ multiply the entry by
$$
                       t^{w(A)+w(B)+w(C)-w([n])}.
$$
This is a product of local diagonal changes for $t\ne0$. All surviving exponents are nonnegative by (4) and $w(J)\le w(C)$. Equality requires $J=C$ and a disjoint partition $A,B,C$ of $[n]$. The constant term is therefore the partition tensor with $C$ restricted to $\mathcal A$. It costs at most $H_2(Q_U)$ by interpolation at fixed $h,n$. This argument works whether or not lower monomials themselves index rows.

For the unrestricted partition tensor $D_m(a,b,k)$ on $m$ positions with prescribed sizes $a,b,k$, the [scored exterior theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7484) over the residue field on three copies of the column $1$ gives, for fixed $h$ and **every** $\theta\in\mathbf R$,
$$
 \lim_{m\to\infty}\frac1m\max_{a+b+k=m}
           \left[H_2(D_m(a,b,k))-\theta k\right]
              =\mathbf E\max\{|X|/2,hY-\theta\}.                         \tag{5}
$$
The determinant evaluates to one on the partitions because the signs disappear. Put $D=hY-|X|/2$ and take $h>1$. The event $D=\theta$ lies on two lines, each having probability zero by the one-dimensional laws. Given $0<p<1$, choose $\theta$ with $\Pr(D>\theta)=p$. For any maximizing sectors in (5), $k/m\to p$. Indeed the convex functions on the left converge pointwise to a function differentiable at $\theta$ with derivative $-p$. Bound the subgradient $-k/m$ between the two difference quotients and let the increments go to zero.

For these sectors the price divided by $m$ thus tends to
$$
 \mathbf E\max\{|X|/2,hY-\theta\}+\theta p
       \ \ge\ h b(p)+\tfrac12\mathbf E\big[|X|\mathbf1_{Y\le u_p}\big].    \tag{6}
$$
For the inequality choose the second entry on $Y>u_p$ and the first elsewhere. The probability of that event is $p$ and $\mathbf E[Y\mathbf1_{Y>u_p}]=b(p)$ by the logistic law. No uniformity in $h$ is needed.

### The covering

Fix $0<\delta<1$ and let $m\to\infty$. Use $m_0$ copies of the space $U$, where $m_0$ is a multiple of $r$ with $m_0/m\to1-\delta$. Use $m-m_0$ copies of the full coordinate space on the $n$-cube. Each of the latter tensors has price $W_h n\log2$. In each copy take the partition specialization (4). Regard the $nm$ positions as $n$ rows of length $m$. For each group $G$ use one maximizing sector in (5) of length $m|G|$, with
$$
               p'_G=(1-\delta)p_G+\delta/2 .
$$
Denote its output size by $k_G$, so $k_G/(m|G|)\to p'_G$. Project all three indices locally to the specified sizes in each group. This is the product of the sectors with just the following restriction on the third index. Each of its first $m_0$ columns of length $n$ must belong to $\mathcal A$.

There are $\prod_G\binom{m|G|}{k_G}$ possible third words without this restriction. Let $\Omega$ be that set and $\Omega_0$ the allowed part. We have
$$
 \begin{split}
 \log|\Omega| &=m\sum_G |G| b(p'_G)+o(m),\\
 \log|\Omega_0| &\ge m_0\log r+(m-m_0)n\log2-o(m).
 \end{split}                                                            \tag{7}
$$
For the second inequality use each member of $\mathcal A$ exactly $m_0/r$ times in the first $m_0$ columns. In group $G$ of the remaining columns choose $k_G-m_0|G|p_G$ ones. Their fraction tends to $1/2$ in each group. Stirling's formula proves (7). The full copies are used only to handle these integral sizes and possible dependencies between the counts.

Independent permutations within the groups of $m|G|$ positions act transitively on $\Omega$. There is a cover of $\Omega$ by $M$ translates of $\Omega_0$ with
$$
               \log M\le\log|\Omega|-\log|\Omega_0|+o(m).
$$
Indeed use $\lceil (1+\log|\Omega|)|\Omega|/|\Omega_0|\rceil$ independent uniform translates and bound the expected number of uncovered words by $e^{-1}$. Permute all three indices together in each copy. Take a full direct sum with $M$ summands. At $z$, given the third word, keep just one summand covering it. Erase the summand index everywhere. This produces the **unrestricted product of the sectors**, without any coefficient multiplicities. At $x,y$ no knowledge of the third word is needed.

The total price of this product is at most
$$
                m_0 H_2(Q_U)+(m-m_0)W_h n\log2+W_h\log M .
$$
Divide by $m$, let $m\to\infty$ at fixed $h,n,\delta$ and insert (6) and (7). The cost of the full copies cancels, leaving
$$
 (1-\delta)\big(H_2(Q_U)-W_h\log r\big)\ \ge\
   \sum_G |G|\left[\tfrac12\mathbf E\big[|X|\mathbf1_{Y\le u_{p'_G}}\big]
                                      -(W_h-h)b(p'_G)\right].
$$
Now $h\to\infty$ gives $W_h-h\to1/2$. Let $\delta\downarrow0$ and multiply by $r$. This proves (3).

## 3. From the logistic law to the boundary

We claim that for $0\le p\le1/2$ and $t=1-2p$,
$$
          g(p)\ \ge\ \frac\gamma\pi t+
                        \left(\frac14-\frac\gamma{2\pi}\right)t^2 .     \tag{8}
$$
In fact put $u=u_p$. By symmetry and $\mathbf E|X|=2\log2$,
$$
         g(p)=\tfrac12(\log2-b(p))+
                          \tfrac12\mathbf E[|X|\mathbf1_{0<Y\le u}].
$$
The first term is at least $t^2/4$, by differentiating twice in $t$ or by Pinsker's inequality. For the second condition on the radius $a=|Z|$. With uniform angle $\theta$, write $Y=a\cos\theta$ and $X=a((v\cdot\nu)\cos\theta+\gamma\sin\theta)$. Average the two angles with the same cosine. Their mean absolute value of $X$ is at least $a\gamma|\sin\theta|$. Hence the conditional second term is at least $\gamma\min(a,u)/(2\pi)$. Since $a\ge |Y|$ and $Y$ is standard logistic,
$$
        \mathbf E\min(a,u)\ge \int_0^u\frac2{1+e^s}\,ds
                            =2\log(1+t)\ge2t-t^2.
$$
This proves (8) including the endpoint limits.

For a down-set, deletion of $i$ injects its members containing $i$ into its members without $i$. The unmatched ones are exactly the edges leaving in direction $i$. Thus $p_i\le1/2$ and $r(1-2p_i)=|\partial_i\mathcal A|$. Apply (3) with all groups singletons and use (8). This proves Theorem 1 in the residue field and by integral lifting also in characteristic zero. In a ball the boundary in each direction has $\binom{n-1}{j}$ edges.

We will also use (3) with one group consisting of all positions. For **any** space in the residue field with highest monomial set $\mathcal A$, nonnegativity and (8) give
$$
          F(U)\ \ge\ \frac{\gamma}{\pi}
                  \left(\sum_{C\in\mathcal A}(n-2|C|)\right)_+.          \tag{9}
$$
This is particularly useful in the presence of rank errors. No closure property of $\mathcal A$ is needed.

## 4. Every increasing selection of product rows

Let $E_i=K^{L_i}$ and let $A_i\subset E_i$ have dimension $k_i$ with $0<k_i<L_i$. Use the given product coordinates in dimension $d=\prod_i L_i$. Choose a basis in each slot beginning with a basis of $A_i$. In a word of basis vectors let $J$ be the set of slots in which the chosen vector belongs to the first $k_i$ letters. For any increasing family $\mathcal D$ of subsets of $[n]$, retain the words with $J\in\mathcal D$. Their span $U_{\mathcal D}$ is independent of the chosen complements, since a change from a complementary letter to a first letter preserves membership.

For each $i$ choose a random subset $J$ of the other slots independently including $b$ with probability $k_b/L_b$. Write
$$
             \alpha_i=\Pr(J\notin\mathcal D,\ J\cup\{i\}\in\mathcal D),
            \qquad a_i=\frac{d}{L_i}\alpha_i.
$$
Thus $a_i$ counts the words of the other slots for which membership is decided in slot $i$.

**Theorem 2.** In either geometric system,
$$
              \boxed{\quad F(U_{\mathcal D})\ge
                 \frac{\gamma}{\pi}
                    \sum_{i:\,A_i\ \mathrm{noncoordinate}}a_i .\quad}  \tag{10}
$$
Here a coordinate space is the span of a subset of the standard coordinate vectors.

**Proof.** In each noncoordinate slot specialize $A_i$ to $k_i-1$ coordinate vectors and the line $(1,1)$ on a separate pair. Explicitly put the basis in the form $[I\mid M]$, choose $M_{ab}\ne0$ and give weight zero to pivot $a$ and nonpivot $b$, weight $-1$ to the other pivots and weight $1$ to the other nonpivots. Scale the columns by the powers of a parameter with these weights and each basis row by its inverse pivot scaling. Only the chosen off-pivot entry survives at zero, and it can be normalized to one. Complete the basis by the nonpivot standard vectors. They remain fixed as lines. Do this simultaneously in all slots. The selected bases remain independent at zero and the row space away from zero changes only by coordinate scalings. Thus $F$ cannot increase, as in [31o §3](elimination-and-lower-bounds-for-tensor-powers.md#3-every-noncoordinate-subspace-has-a-binary-specialization).

Split into direct summands by fixing the positions occupied by pairs and every letter outside those pairs. In a pair the first vector is the constant and the other can be taken to be $(0,1)$. Each summand is a monomial down-set on its pair positions since $\mathcal D$ is increasing in membership of the first letter. Apply (1) and sum over summands. In direction $i$ of a noncoordinate slot, every choice of the other basis letters counted by $a_i$ gives exactly one boundary edge in exactly one summand. These are all the edges there. This proves (10).

### Comparison with the arithmetic coefficient

For each slot now take $B_i=[I_{k_i}\mid D_i]$ integral with row space $A_i$. Complete by the remaining standard vectors to a unimodular basis $G_i$. Write $B_{\mathcal D}$ for the selected rows of $\bigotimes_iG_i$. Let $X_i$ be a list of elementary scores, including shifts, on the columns of $B_i$. On column words take the sum $X$ on disjoint factors. Write
$$
  L_p(B;X)=J(B;X)-f_p(B;X),\qquad h(B)=\tfrac12\log\det(BB^t),
  \qquad E_S(B;X)=\sum_{p\in S}\log p\,L_p(B;X)-h(B).
$$
Here $J,f_p$ are the total geometric and expected prime volumes of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), and $S$ is a finite set of primes. Then
$$
         \boxed{\quad E_S(B_{\mathcal D};X)
                          =\sum_i a_i E_S(B_i;X_i).\quad}               \tag{11}
$$
The equality holds for $L_p$ and $h$ separately. For completeness, use the argument of [30c §2](the-mixed-determinant-in-nearly-square-matrices.md#2-completion-and-row-selection) with arbitrary nested sections. For a volume $V$ put $V_{1,i}=V(B_i;X_i),\,V_{0,i}=V(G_i;X_i)$. Sum over retained words the following contributions per letter in position $i$:
$$
                 V_{1,i}/k_i \ \text{on the first letters},\qquad
                 (V_{0,i}-V_{1,i})/(L_i-k_i)\ \text{on the others}.
$$
Induct by splitting off the first position. The suffix sets admitted after a first or other letter are nested by monotonicity, so the two-strip identity in 30c gives precisely this sum. For $h$ orthogonalize the complementary letters against the first letters. This gives a triangular determinant-one operation on the selected rows, and the Gram calculation on the orthogonal blocks gives the same formula. On the full unimodular basis the loss and $h$ are zero. With all other letters fixed, the two contributions cancel when both parts are admitted. Only the $a_i$ choices where just the first letters are admitted remain.

In particular when all factors are the same noncoordinate $B_*$, the arithmetic multiplier is $\sum_i a_i$ and the geometric upper estimate [30y (8)](one-binary-hamming-ball-for-the-mixed-determinant.md#6-returning-to-the-arithmetic-comparison) is
$$
       2E_S(B_{\mathcal D};X)\le \ell F(U_{\mathcal D}),\qquad
       F(U_{\mathcal D})\ge(\gamma/\pi)\sum_i a_i .
$$
For a fixed nonzero chord from the specified lowest contacts, $\gamma>0$. No increasing selection with positive multiplier can make the latter geometric quantity little-oh of that multiplier. The conclusion includes all weighted threshold cuts with nonnegative weights. Equation (11) concerns the full flagged volume, not an amplification identity for any one fixed raw cap. It places no lower bound on $E_S$ itself. The row $(1,1)$ already has nonpositive arithmetic excess and positive geometric excess.

## 5. Robustness at one tenth of the ambient dimension

Here take $v\perp\nu$ and $d=2^n$. Put $\mathcal B=\{C:|C|\le\lfloor n/2\rfloor\}$. Suppose
$$
      \max\{\dim V,\dim U_{\mathcal B}\}
                   -\dim(V\cap U_{\mathcal B})\le d/10.
$$
Then for all sufficiently large $n$,
$$
                              F(V)\ge 0.015\,d\sqrt n .                  \tag{12}
$$

To see this first work in the residue field. Highest monomial sets respect inclusion of spaces. Indeed the set of all possible leading terms is precisely the set of pivots of an echelon basis. Hence the highest monomial set $\mathcal A$ of $V$ omits at most $d/10$ members of $\mathcal B$ and adds at most $d/10$ others. Write $T_n=(n-2|C|)/\sqrt n$ for the standardized weight at a uniform subset of $[n]$. By (9), for each $a>0$,
$$
       \frac{\pi F(V)}{d\sqrt n}\ge
                 \mathbf E(T_n)_+-2\left(\mathbf E(T_n-a)_++a/10\right).
$$
Indeed the sum on a fraction at most $1/10$ is bounded by the truncated excess plus $a/10$, and $T_n$ has symmetric law. The central limit theorem and unit second moment show that the right side tends to
$$
                 \varphi(0)-2\left(\varphi(a)
                        -a(1-\Phi(a))+a/10\right),
$$
where $\varphi,\Phi$ are the standard normal density and distribution function. At $a=5/4$ this is greater than $0.0475>0.015\pi$. For example one can bound the exponential and its integral from zero to $5/4$ by ten and eleven terms of the alternating series for $e^{-t^2/2}$.

Over $\overline{\mathbf Q}$ take a basis matrix for $V$ integral at the selected place, reducing with full rank. One may left multiply by the inverse of a maximal square submatrix whose determinant has greatest absolute value at this place. Cramer's rule gives integrality. Stacking with the monomial matrix of $U_{\mathcal B}$, the individual ranks are preserved and the joint rank cannot increase on reduction. Thus the same rank tolerance holds after reduction and the price comparison proves (12).

Consequently for any field of characteristic zero or two and any product $B$ of $n$ invertible two by two factors in the sense of [31o, Theorem 2](elimination-and-lower-bounds-for-tensor-powers.md#1-statements), each with at least one row having both entries nonzero, its conclusions hold with
$$
                            \eta=1/10,\qquad c=0.015 .
$$
Indeed take the selected index set with at least $\lceil n/2\rceil$ distinguished first rows. Scale columns in each factor to put the first row in the form $(1,1)$. The selected row span then becomes $U_{\mathcal B}$. A rank error at most $d/10$ changes the selected row span by at most the allowed dimensions in (12), also after these scalings. Apply the projection and equation estimates of [31o §§4–5](elimination-and-lower-bounds-for-tensor-powers.md#4-the-cost-of-elimination), with the same specialization of any finite violation to the algebraic closure of the prime field. In particular implicit systems defining the graph of any such perturbed product satisfy $\sum_i\log s_i\ge0.015\,d\sqrt n$ for nonzero equation supports $s_i$. Thus this statement allows arbitrary coefficients, hidden variables and cycles.

[Finite checks](check-edge-boundary.py) cover all 197 increasing families on one through four bits for the edge count, the 20 increasing selections of a heterogeneous three-factor Gram matrix, all lower monomial terms on three bits, and rational bounds for the normal integral. They do not evaluate spectral prices.

The dependence on the external plane and scored exterior theorem is the same as in 31o. The estimates concern the geometric obstruction and ordinary linear algebra. The sharp mixed determinant comparison remains open.
