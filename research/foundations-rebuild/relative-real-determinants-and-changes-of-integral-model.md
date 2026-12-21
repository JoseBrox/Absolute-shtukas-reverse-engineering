# Relative real determinants and changes of integral model

**AP-007.20b.** For two real metrics and two integral models of the **same generated rational relation**, we construct a simultaneous real log covolume difference. It adds along changes of model and on direct sums, has the exact rank-weighted product law on independent supports and is compatible with rational changes of coordinates. It uses the primitive local indices and has the Euclidean singular-value bound. The construction fixes one marked rational realization and its primitive local data. It does not compare unrelated realizations or charts with the same numerical ranks. The construction works without the new column estimate of [AP-007.20a](a-tensor-product-degree-from-asymptotic-column-tests.md).

More generally we give a log Jacobian for every rational row map, including with a kernel. The Jacobians satisfy an exact identity for elimination in stages. They are always finite for isomorphisms admitting a rational row inverse on the object. For general maps the value $-\infty$ is allowed. A right inverse to a projection alone is not the two-sided condition needed for finiteness. A final formula tests how much the simultaneous relative construction can vary.

## 1. Statement

Use the generated rational objects, primitive lifts, disjoint products and real covariances of [20a §1](a-tensor-product-degree-from-asymptotic-column-tests.md#1-data-and-test). For $X=(S,G)$, the metric is $G^{-1}$. A rational row map $g$ takes $S$ onto its image $T=gS$, given covariance $J$. Write $K=S\cap\ker g$, with the original input covariance, and $t=r(T)$. Its finite-place charge is
$$
      I(g,S)=D(bg,S)-t\log b,\qquad
      D(bg,S)=\sum_p\log p\,\ell_p(\Lambda_p T:bg\Lambda_p S)
$$
for any positive integer $b$ clearing denominators. The charge is independent of $b$ by the scalar index formula applied on the image. Put
$$
     \mathcal L_t(Z)=\inf_{a>0}
         \left(t\log a+\tfrac12\operatorname{tr}\log_+(ZZ^*/a^2)\right)
$$
where $\log_+ x=\log\max(1,x)$. This sums the top $t$ logarithmic singular values, allowing a fractional multiplicity.

**Theorem.** There is a simultaneous assignment $j(g;S,G,J)\in[-\infty,\infty)$ satisfying the following properties. We suppress metrics when they are understood.

* It adds on direct sums, is invariant under renaming and padding, is zero on identities with unchanged metric and on zero maps, and satisfies
  $$
           j(g;S,G,J)\le\mathcal L_t(J^{-1/2}gG^{1/2}).              \tag{1}
  $$
* Let $h$ follow $g$, with input $T$ at the specified intermediate metric, and put $M=S\cap\ker(hg)$. Use the restricted map $g|_M$ from $M$ onto $T\cap\ker h$ at the original and intermediate metrics. Then
  $$
                 j(g)+j(h)=j(hg)+j(g|_M).                           \tag{2}
  $$
  This includes the correction from any hidden variables still mapping into the next kernel.
* For every independent state $Y=(V,H)$,
  $$
                     j(g\otimes I_Y)=r(V) j(g).                     \tag{3}
  $$
  Covariances multiply, with $0\cdot(-\infty)=0$. In particular for two maps injective on their objects, on disjoint supports,
  $$
                      j(g\otimes h)=r(V)j(g)+r(S)j(h).              \tag{4}
  $$
* If $g$ admits a two-sided rational row inverse between the represented objects $S,T$, then $j(g)$ is finite and $j(g^{-1})=-j(g)$. For any two covariances on $S$ the number
  $$
                    d_S(G,J)=j(\mathrm{id};S,G,J)
  $$
  is finite. It adds through intermediate metrics, is geodesically convex in the final covariance and satisfies
  $$
          d_{S\boxtimes V}(G\otimes H,J\otimes L)
                           =r(V)d_S(G,J)+r(S)d_V(H,L).             \tag{5}
  $$

On ordinary rational subspaces tensored with the free row this is the usual Euclidean log Jacobian on the orthogonal complement of the kernel. Section 5 incorporates finite changes of lattice. The theorem is relative. In particular (5) does not give a product formula for the **absolute** unit-metric heights of all rational subobjects.

## 2. A uniform estimate on changing the metric

Use any of the log covolumes $f$ of [AP-006.5](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md) for ordinary row matrices, invariant under renaming positions. Such choices exist by averaging over finite permutations and taking a cluster point, using the one-state bounds of 20a. We do **not** assume $f$ has the product law.

Let $Y=(V,H)$ be an independent state of positive rank $s$. Put
$$
          \delta_{f,Y}(S;G,J)=
           \frac{f(S\boxtimes V,J\otimes H)-f(S\boxtimes V,G\otimes H)}s.
$$
This is bounded in absolute value by
$$
               \tfrac12 r(S)\|\log(G^{-1/2}JG^{-1/2})\|_{\rm op}
$$
by scaling and covariance order. We need the stronger estimate
$$
          \delta_{f,Y}(S;G,J)
                     \le \mathcal L_{r(S)}(J^{-1/2}G^{1/2}).        \tag{6}
$$
In particular the multiplicity on the right is independent of the ambient number of rows of $V$.

First take $G=I$ and $J=\operatorname{diag}(e^{-2x_i})$. Apply the apartment slope bound [AP-006.5 (13)](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#7-geodesic-convexity-and-exact-slopes) with block covariance $H$ in each row. For any subset $A$ of input rows, the rank of the projected product is $s\,r(\pi_A S)$ by the disjoint image law. Consequently
$$
        \delta_{f,Y}(S;I,J)\le
              \max_{z\in\mathcal B_S} z\cdot x,\qquad
        \mathcal B_S=
        \{z\ge0:z(A)\le r(\pi_A S),\ \sum_i z_i=r(S)\}.              \tag{7}
$$
Enlarging to $0\le z_i\le1$ with the same sum gives (6).

For general $G,J$, simultaneously diagonalize by a real congruence, with $G$ taken to the identity. Approximate the congruence by rational invertible matrices $B$. Congruence by $B\otimes I$ preserves the difference since the arithmetic corrections cancel. On $BS$ use the diagonal bound with $I$ and the limiting diagonal matrix. The two errors tend to zero uniformly in $BS$ by the first estimate in this section. The diagonal exponents are the log singular values in (6). This proves (6) without continuity of the object in a real change of coordinates.

## 3. The Jacobian before averaging

With $Y$ as above use
$$
 b_g(f,Y)=I(g,S)+\frac{1}{s}\left(
      f(K\boxtimes V,G\otimes H)+f(T\boxtimes V,J\otimes H)
                              -f(S\boxtimes V,G\otimes H)\right).   \tag{8}
$$
The charge in this formula is the product charge divided by $s$ by [AP-007.5c (3)](primitive-products-at-every-depth.md#1-statement). The scalar map estimate of AP-006.5 applies also to rational matrices using $I$, by clearing denominators. Applied to $g\otimes I$ it gives $b_g\le0$ whenever $Z=J^{-1/2}gG^{1/2}$ has norm at most one.

To recover the sharp bound for arbitrary $Z$, first use target covariance
$$
                J'=J^{1/2}\max(a^2 I,ZZ^*)J^{1/2}
$$
with any $a>0$. This makes the map contractive. Return from $J'$ to $J$ by (6) for the image. Summing the top $t$ log singular values costs at most
$$
                    t\log a+\tfrac12\operatorname{tr}\log_+(ZZ^*/a^2).
$$
Optimize in $a$. Thus (1) holds already for $b_g$, uniformly in both $f$ and $Y$. Applying the unrefined singular-value sum directly on $g\otimes I$ would count each singular value with the ambient multiplicity of the auxiliary rows.

The terms involving $f$ in (8) satisfy (2) by cancellation. The charges obey the same identity. For integral maps at each prime, filter $\Lambda T/g\Lambda S$ by the kernel $L=T\cap\ker h$. The two pieces are
$$
          \Lambda L/g\Lambda M,\qquad h\Lambda T/hg\Lambda S ,
$$
since $g\Lambda S\cap\Lambda L=g\Lambda M$ by the primitive inverse image rule. Length additivity gives the identity. For rational maps the scalar corrections cancel by $r(T)=r(L)+r(hT)$. The same reasoning shows that (8) depends only on the restricted map between the given objects. A row map zero on $S$ vanishes on the primitive lift after denominators are cleared.

Equation (8) is additive on direct sums. It vanishes on identity maps with unchanged metric and on zero maps. When $g$ has a two-sided row inverse on the represented objects, (2) bounds (8) below as well by the negative of the upper bound for the inverse. For an independent state $A$ of positive rank,
$$
            b_{g\otimes I_A}(f,Y)=r_A\, b_g(f,AY).                  \tag{9}
$$
This is just associativity and the disjoint kernel and index identities. In contrast, the unaveraged quantity at $Y=1$ need not a priori satisfy (3).

## 4. Simultaneous averaging

Let $\Omega$ be the set of pairs $(f,Y)$ above, with auxiliary states taken up to row permutations, padding and renaming. Take a positive normalized mean $\mathfrak m$ on bounded real functions on $\Omega$ invariant under
$$
                             (f,Y)\mapsto(f,AY)
$$
for every positive-rank auxiliary state $A$. Such a mean exists. Fixing even one $f$ suffices for existence. Starting at $Y=1$, average over products of the first $0,\ldots,N-1$ powers independently for each member of any finite set of states, with multiplicity. For any one of these states translation changes a bounded average by at most $2\|\cdot\|_\infty/N$. Take a cluster point over increasing finite sets and $N$.

Extend $\mathfrak m$ to upper-bounded real functions by truncating below at $-n$ and taking the decreasing limit. This gives an additive, order-preserving operation with values in $[-\infty,\infty)$ on these functions. For additivity subtract constant upper bounds and use
$$
              \min(x+y,n)\le\min(x,n)+\min(y,n)
                                  \le\min(x+y,2n)\quad(x,y\ge0).
$$
Translation invariance persists.

Define
$$
                              j(g)=\mathfrak m(b_g).
$$
Sections 2–3 give (1), (2) and all the stated finiteness assertions for inverses. Equation (9) gives (3), with a rank-zero auxiliary handled directly. Composing $g\otimes I$ and $I\otimes h$ proves (4), since the extra kernel map is zero. This argument never separates a difference of two possibly infinite averages of absolute heights.

For the identity between different metrics, (8) equals $\delta_{f,Y}$. The cocycle law in the two metrics and the additive scalar scaling law follow directly. Geodesic convexity holds for the final covariance since $J\mapsto J\otimes H$ takes positive matrix geodesics to geodesics. Equation (5) follows from (4). The sharper coordinate bound (7) survives unchanged, but equality in its asymptotic slopes would require another argument after the averaging.

For ordinary rational subspaces tensored with a free row the usual normalization persists even before the mean. Choose an integral basis matrix $P$ of the primitive lattice of the rational subspace. By [AP-006.5 (12)](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#5-empty-rows-and-change-of-metric) and integral basis completion, if $P$ has $d$ columns,
$$
       f(PM^d\boxtimes V,G\otimes H)
          =d f(V,H)+\tfrac12s\log\det(P^tG^{-1}P).
$$
Indeed use the induced covariance and diagonalize the real $d$ by $d$ factor by approximation with rational congruences, which act on $V^d$ with correction $s\log|\det B|$ by Smith form. The term $d f(V,H)$ cancels by rank-nullity in (8). The ordinary determinant formula on the kernel, image and domain together with the primitive lattice index gives exactly the Euclidean log Jacobian.

## 5. Integral modifications and hidden variables

For each prime take a full integral model $A_p\subseteq\Lambda_p S$ of the same generic object with
$$
                c(A)=\sum_p\log p\,\ell_p(\Lambda_p S:A_p)<\infty .
$$
This includes images of integral presentations of $S$. For two such models at covariances $G,J$, set
$$
         \mathcal D((A,G),(B,J))=d_S(G,J)+c(B)-c(A).                 \tag{10}
$$
This is the log covolume difference, final minus initial. Its negative is the degree difference. It adds along any chain and through direct sums. The local difference also equals
$$
           \ell_p(A_p:A_p\cap B_p)-\ell_p(B_p:A_p\cap B_p)
$$
by additivity. Thus (10) is independent of any shared finite-index reference model.

More generally take an integral isogeny $u:E\to E'$ of the generated graph category of [AP-007.14b](derived-products-of-integral-relations.md), with generic map represented by a rational row isomorphism $g$ on the objects having a rational row inverse. Represent the generic source and target by $S,T$ with the given metrics, and put
$$
          \mathcal D(u)=j(g)-\sum_p\log p\, i_p(u),\qquad
          i_p(u)=\ell_p(\operatorname{coker}u_p)
                              -\ell_p(\ker u_p).                     \tag{11}
$$
Absolute summability follows from [AP-007.14c](lengths-and-indices-of-integral-products.md). Formula (11) composes exactly. The generic maps compose by (2), and the signed local indices add by the kernel-cokernel sequence. This also defines differences over spans of isogenies by subtraction, invariant under common refinement. In the case of two sublattices of one object, using their intersection as the source gives (10).

For a row isomorphism between generic objects carrying the primitive lifts, the expression is $j(g)-I(g,S)$, equal to the averaged difference of the two log covolumes in (8). When denominators are needed, clear them and subtract the scalar index on both sides. For a rational change of coordinates with covariance transported by $G\mapsto gGg^t$ and $g$ invertible on the ambient rows, $j(g)=0$ by (1) in the two directions. Thus the index correction has exactly the sign of the coordinate law in AP-006.5. If the integral model itself is transported by an integral isomorphism as well, the comparison is zero.

For two isogenies $u:E\to E'$ and $v:F\to F'$ on disjoint supports write
$$
                 t(E,F)=\sum_p\log p\,
                         \ell_p(\operatorname{Tor}_1(E_p,F_p)).
$$
By (4) and [AP-007.14c (4)](lengths-and-indices-of-integral-products.md#1-statements),
$$
      \mathcal D(u\otimes v)=r(F)\mathcal D(u)+r(E)\mathcal D(v)
                                      -t(E',F')+t(E,F).             \tag{12}
$$
Using the derived index removes the last two terms. In particular (10) has the exact product law for the torsion-free integral products of [AP-007.14a](the-product-of-arbitrary-integral-modifications.md).

For a comparison obtained by eliminating successive blocks of variables, apply (2) to the projections from the relation to its successive images. The charge $I$ satisfies the same identity. Hence the differences $j-I$ obey (2) as well, including the contribution from projecting the composite kernel. This is the precise composition statement when the witnesses themselves are not uniquely recovered. It is not a rule for suppressing their kernel contribution.

## 6. Which choices remain

The set of simultaneous comparisons produced by the means in §4 on **bounded** observables is compact and convex. There is a test of the range of any finite real linear combination $b$ of the bounded measurements in (8), for example metric differences and maps with rational row inverses. Write $\lambda$ for a finitely supported probability on positive-rank auxiliary states. The greatest value over those means equals
$$
       \inf_\lambda\ \sup_{(f,Y)\in\Omega}
                    \sum_A\lambda(A)b(f,AY).                        \tag{13}
$$
The least is the negative of this expression for $-b$. In particular the two expressions agreeing tests independence of all choices in this construction for the specified measurement. One may also keep the starting $f$ fixed throughout.

Indeed invariance gives the upper bound. For the reverse let $c$ be the right side. For every finite list of translations, the closed convex hull of their evaluation vectors in finite-dimensional space meets the orthant with all coordinates at least $c$. Otherwise strict separation from that orthant would supply nonnegative coefficients, normalizable to a probability contradicting the infimum. Compactness of the space of positive normalized means now gives a mean for which **every** translate has value at least $c$. Average its translates as in §4 to obtain an invariant one. This proves (13).

Thus the relative determinant can be constructed before proving any estimate on absolute tensor heights. What is still missing is a choice of origins for these differences on all rational objects obeying the full projection and calibration inequalities with (6) of [20a](a-tensor-product-degree-from-asymptotic-column-tests.md). In particular we have not proved finiteness of the averaged Jacobian for every projection or uniqueness of the real comparison. Paper proof.
