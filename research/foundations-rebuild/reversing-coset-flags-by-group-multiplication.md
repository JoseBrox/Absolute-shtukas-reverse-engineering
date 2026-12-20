# Reversing coset flags by group multiplication

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8f7ab9a13d5e8da484a98afd51a40d06b8e8f593/research/foundations-rebuild/reversing-coset-flags-by-group-multiplication.md).*

**AP-007.11j.** We can reverse the direction of a whole family of coset readings at every prime, including the primes dividing the group order. The group may be nonabelian. The new reading takes a product in the group. Each factor is recorded separately on the new side of the origin.

The theorem below is finite in the word alphabet. Its error is bounded by the horizontal radius times a constant depending only on the size of the coefficient matrix. In particular neither the logarithm of the group order nor the number of subgroup steps enters the error. This allows groups as large as the symmetric group on the positions of a word. We use no common diagonalization of the subgroups.

## 1. The comparison

Use the planar prices of [AP-007.8e §3](signed-contractions-and-the-starting-volumes.md#3-application-to-the-matrix-volumes). Use either $H$ or a local sample $P_{p,1/\log p}$ on its full set of rules, in particular integral domination. Write $\Pi$ for the price. Use coordinates with positive horizontal direction **to the left** for the family being reversed. A reflection here only chooses coordinates in the given plane.

For an $m\times\ell$ rational matrix $B$ of full row rank $m>0$ use the array with coefficient $B_{li}$, row $l$ and the label's hub index at $(0,h)$, column $i$ at every cloud site, and the prescribed column score including an arbitrary fixed shift $\beta_i$. Each label has hub alphabet size $D$. Denote the scored value after normalization by
$$
          F(B)=m\lim_{h\to\infty}
                         \big(\Pi^*(T;h)-h\log(mD)\big).
$$
All cloud sites are on the horizontal line and include the origin. Use the union of the sites across the list. We will also compare lists with extra sites carrying just the column tag. The limit exists for our arrays by hub transport and the pivot bound. In fact each individual label used below, without $\beta_i$, has limiting excess zero. Taking a square pivot, projecting and undoing the pivot at the hub gives a finite lower bound by the diagonal list with a fixed scalar cost. At a fixed finite height there is a finite upper bound.

Let $G$ be a finite group, $L=\log |G|$. In each column choose a chain
$$
 G=K_0\supseteq K_1\supseteq\cdots\supseteq K_d=1,\qquad
 l_j=\log[K_{j-1}:K_j],\qquad y_1\ge\cdots\ge y_d .
$$
Choose representatives $T_j$ of the left cosets of $K_j$ in $K_{j-1}$. Every $z\in G$ is uniquely $z_1\cdots z_d$ with $z_j\in T_j$. The prefix through $j$ and $zK_j$ determine one another. All these choices may depend on the column. We include at least one step in each chain, allowing repetition. At both ends of our comparison the hub records the **same** element $v\in G$ in the same basis.

Take $s_-\le s_+$ so that all $t_j=y_j+s_+$ are nonnegative and all $b_j=-(y_j+s_-)$ are nonnegative. Use the following two labels, with coefficient one on the indicated assignments.

* **Left.** Record $v$ at zero and $vK_j$ at $t_j$. Give the score $-\tfrac12\sum_j t_j l_j$.
* **Right.** Sum over $a\in G$ and $z_j\in T_j$, with $v=a z_1\cdots z_d$. Record $a$ at zero and $z_j$ at $-b_j$. Give the score $-\tfrac12\sum_j b_j l_j$.

In each column allow also a fixed factor $X_i$ on a separate hub register, with the same hub size across columns, kept unchanged throughout. It can be an arbitrary ordinary reading on the other word. More generally take a finite integral array with a scalar score, of limiting excess zero individually for $H$ and for the price in use. The scores of the factors add.

**Theorem.** Suppose all $t_j,b_j$ and absolute horizontal coordinates on the fixed factors are at most $r$. Then, with the same shifts,
$$
 \boxed{\quad
   |F_{\rm left}(B)-F_{\rm right}(B)|
       \ \le\ 40r\big((m+2)\ell\log 2+m\log\ell\big).
 \quad}                                                               \tag{1}
$$
This holds before averaging over the local law. When $r\to0$ we get the same matrix volumes in subsequent limits of the normalized finite-alphabet values, even when the groups and fixed factors vary. The hub limit is taken first at each fixed alphabet; (1) does not on its own exchange the hub limit with group growth.

The output has all moving points on the right, with an ordered product at the hub. Its several factors need not be determined by the symbol at zero. Thus one should not apply the one-chain copying theorem to this output without a further argument. For abelian groups [AP-007.11f](reversing-quotient-flags-by-finite-duality.md) gives a different output with ordinary quotient readings away from the order of the group.

## 2. Two estimates with no factor of the alphabet size

First we recall a useful lower estimate. Let a tensor have coefficient one on $A$ distinct assignments, in separate coordinate entries. For each of finitely many angular chambers choose digits readable from individual sites, determining the assignment together, with product of alphabet sizes $A$. The digits and the sites reading them can vary between chambers. If $x_j$ are the chosen sites and $q_j$ the digit sizes for direction $u$, then
$$
                   \Pi(T)\ \ge\ \tfrac12\int_{S^1}
                                     \sum_j(u\cdot x_j)\log q_j\,du .  \tag{2}
$$
Here $du$ is arc length. This is the gathering part of the projection-order argument in [AP-007.5a §3](complementary-rows-on-the-physical-labels.md#3-local-values-of-the-masks). To recall the proof, choose a large polygon $P$ with normal fan refining the chambers, including all sites in its interior. Copy the tensor on the vertices of $tP$ at cost at most $tW(P)\log A$ by convexity, since grouping all the coordinates reads the entire assignment. Here $W$ is half perimeter. At each vertex $w$ gather its chosen digits at $(t+1)w$ by ordinary copying from $x_j+tP$. The width cost per log digit is
$$
       \tfrac12\int_{S^1}
        \big[t(u\cdot w-h_P(u))+u\cdot(w-x_j)\big]_+\,du ,
$$
where $h_P$ is the support function. It tends to the integral of $u\cdot(w-x_j)$ against half arc length on that vertex chamber, by dominated convergence. After gathering, erase the original coordinates and use the shared assignment on $(t+1)P$. Subtract the costs to obtain (2). The proof works at each local sample with the stated price and copying laws.

Second we spell out the error in replacing a normalized label by a cloud restriction. Work on a common list of cloud sites of diameter $w$. Suppose the normalized label $A'$ can be made from $A$ by cloud maps with entries integral at the place in use, after adjoining an independent cloud tensor whose scored value is zero. The same hub basis is required and the scores add. Then switching one column from $A$ to $A'$ changes $F$ by at most
$$
                               (m+2)w\log 2 .                        \tag{3}
$$
Indeed the unshifted one-row switch $[A\ A']$ has value at most $w\log2$. Adjoin to $A$ the scored direct sum of the scalar one and the auxiliary tensor, with the choice flag throughout the cloud, and apply the maps on the second choice. The direct sum costs at most $w\log2$ by the logarithmic sum law, including a one-point cloud by continuity.

For two lists in a block sum, the normalized value is between the sum of their values and that sum plus $(m_1+m_2)w\log2$. In fact the width of all sites lies between $h$ and $h+w$. At width $h$ expand the logarithmic sum at infinity, with the terms $h\log(m_jD)$ subtracted in the separate values. Changing the width costs at most $w\log2$ before normalization. The block estimate requires no bound uniform in $D$ on the excesses.

Start with the matrix using $A$ and the one-row switch in block sum, giving the switch the shift of the column under consideration. Add the last row times the column vector to the upper block. Subtract the two copies with label $A$ into a single lower-only column. The upper block now uses $A'$ with a possible entry underneath, and the lower-only column uses $A$. Merging identical labels uses integral maps on the tags, with the sign at one site. Keep the block diagonal as leading coefficient by scaling the lower row and inversely scaling the lower-only column. The leading coefficient bound of [AP-007.2b §2](complementary-volumes-of-wire-presentations.md#2-finite-operations-and-limits) applies, including with the scores. The common shift cancels. This gives one inequality in (3), and interchanging the two names in the block argument gives the other. We used an integral column vector here. Clear denominators of the whole matrix beforehand, which adds the same scalar term on both sides.

Finally extending a list by cloud sites carrying only the column tag costs at most $mw\log\ell$. Send a copy of the tag from zero with a shared alphabet of size $\ell$ over the cloud. All these bounds are independent of how many sites there are.

## 3. The value of the product label

For the left label, number the successive cosets by the digits above. This gives independent shared symbols at the hub, zero and $t_j$, with redundant intermediate taps. The width for one such triangle is $(h+t_j+\sqrt{h^2+t_j^2})/2$. This proves the claimed zero excess after scoring.

For the right label take $u=(u_x,u_y)$ in (2). In the lower semicircle use $a$ and all $z_j$. In the upper semicircle use $v$ and a second set of digits, $a$ if $u_x\ge0$ and all $z_j$ otherwise. Each choice recovers the assignment of size $|G|^2$. The lower integral is zero by symmetry. Thus the unscored price is at least
$$
                          hL+\tfrac12\sum_j b_j l_j .                 \tag{4}
$$
This argument does not require the subgroups to be normal.

For an upper bound it suffices to use $H$. First suppose all $b_j$ are zero or $b>0$. The digits at zero are a prefix. Absorb them into $a$ there. The spare prefix is now a local vector and may be discarded, since it is an independent nonzero tensor at one point. The suffix is a whole subgroup $K$ at $-b$. Decomposing the new $a$ and $v$ by their common left coset of $K$ gives a plain wire on $G/K$ and a group multiplication tensor on $K$ with sites $0,-b,(0,h)$, the first two denoting horizontal positions.

The geometric price of the latter tensor is $W\log|K|$ for the width $W$ of that triangle. Indeed, for the geometric calculation extend scalars to the splitting field $\overline{\mathbf Q}$; there the group algebra is a direct sum of matrix algebras of sizes $d_\rho$, with $\sum_\rho d_\rho^2=|K|$. An invertible change on the three legs realizes the corresponding direct sum of multiplication tensors. Each matrix multiplication tensor uses one wire of size $d_\rho$ on every edge, of value $2W\log d_\rho$ in total. Apply the logarithmic sum law of width $W$. This change of basis is used **only for $H$**. No integrality of a Fourier inverse is needed anywhere in the local lower bound.

In this case the difference from (4) is at most $b^2 L/(4h)$. In general $0\le b_1\le\cdots\le b_d\le b$. Every such vector is a convex combination of zero and the suffix steps of height $b$, by successive differences divided by $b$ if $b>0$. The tensor entries stay fixed as the positions move. Geometric convexity, the affinity of (4), and integral domination prove the same upper error. This gives limiting excess zero in every case.

## 4. An array through both orders

Keep the same $G$ at the hub and let $t_j=y_j+s$ move with $s$. Take $M>0$ with $|t_j|\le M$ on the range considered. Use one term for each $a,z\in G$, with the following readings and score.
$$
\begin{array}{c|c}
 \text{site}&\text{reading}\\ \hline
 \text{hub}&v=az\\
 0,\ M&a\\
 -M&z\\
 t_j& zK_j
\end{array}
\qquad
                  -2ML-\tfrac12\sum_j t_j l_j.                     \tag{5}
$$
In the lower half of (2) with $u_x\ge0$ use $a$ at $M$ and the successive digits of $z$ at $t_j$. With $u_x<0$ use $a$ at zero and $z$ at $-M$. In the upper half use $v$ together with $a$ at $M$ for $u_x\ge0$ or $z$ at $-M$ otherwise. The result is the lower bound $hL+2ML+\tfrac12\sum_j t_j l_j$ before scoring.

When $t_j\ge0$ for every $j$, start from the left label and supply independent shared $a$ on $[0,M]$ and $z$ on $[-M,0]$. At zero check $az=v$. At $t_j$ compute $a^{-1}(vK_j)=zK_j$. Erase the unused symbols. The two auxiliary labels have total cost $2ML$.

When $t_j\le0$ for every $j$, start with the right label at $b_j=-t_j$. Supply a copy of $a$ by a shared label on $[0,M]$ checked at zero, and similarly one shared symbol of size $|T_j|$ on $[-M,t_j]$ checked against $z_j$ at $t_j$. At $t_j$ one can read the entire prefix through $j$, since $t_1\ge\cdots\ge t_j$. Thus one can output $zK_j$, and at $-M$ one can output $z$. The total auxiliary cost is
$$
             ML+\sum_j(M+t_j)l_j=2ML+\sum_j t_j l_j .
$$
In either case give the auxiliaries score minus cost. Adding the scores gives precisely (5), and each retained assignment has multiplicity one. The maps are integral at every prime.

These two constructions give the upper bound matching the lower one in limiting excess on both tails. At intermediate parameters use convexity with $M$ fixed between a point on each tail. This proves zero individual excess on the intervening segment as well. If a column is already on one tail throughout the segment, the corresponding calculation alone suffices. We always choose $M$ large enough to have both common tail points available. The score is affine through the changes of order. Thus the entire scored **matrix** made with (5) has a finite convex normalized value $F_M(s)$ on that segment. This follows by keeping separate moving occurrences, putting the column tag on every occurrence in every branch, and using Gauss convexity and the hub limit. All extra copies of tags are included in this convention.

## 5. A bounded comparison of the two tails

Keep the ordinary left list on the whole half-line beyond $s_+$, and the product list on the half-line below $s_-$. Use moving occurrence sites as above, one full tagged copy at each distinct site after grouping. For either list increasing the outward parameter by $d'\ge0$ increases its value by at most
$$
                                m d'\log\ell .                       \tag{6}
$$
To see this first use $H$. The geometric normalized volume at infinite height is sublinear in the positions and scores for fixed tensor entries, by scaling $h$ and using convexity. Here the limit is finite in the directions used, as also follows from the collapse below. The outward direction has all moving levels at the same distance $d'$ and all fixed positions at zero. The fixed factors collapse to plain wires up to invertible changes on the cloud. Indeed a smaller hub flattening rank would contradict zero limiting excess by transport after compression. The column tag at the collapsed site permits each cloud change separately.

On the ordinary side all moving readings now give the full group symbol at one site. On the product side all digits at that site can be renamed by their product $z$ in each column. Thus on either side the new group label is identical in all columns, even for different chains and different choices of representatives. It has zero limiting excess by §3. Sending the column tag to the extra site costs at most $d'\log\ell$. Without this extra tag the coefficient matrix is just the rank $m$ wire between zero and the hub after geometric basis changes. This proves (6) for $H$. For integral $B$ the local value on the half-line is convex and bounded above by the geometric value there. Its secant slopes cannot exceed the same upper bound on the growth rate. Clear denominators for rational $B$.

Write $d'=s_+-s_-\le2r$, since $d'=t_j+b_j$ at each step. For $r>0$ choose $M=4r$. The four parameters
$$
                s_--d',\quad s_-,\quad s_+,\quad s_++d'
$$
lie in the allowed range of (5), since the absolute moving positions there are at most $3r$. At each of the four points $F_M$ differs from its corresponding tail value by at most
$$
                 E=8r\big((m+2)\ell\log2+m\log\ell\big).
$$
Indeed use the union of the cloud sites of diameter at most $8r$, apply (3) once in each column by §4, and allow for the additional tag sites. If the two parameters coincide one uses the comparison with each label at that point.

For $d'>0$ use the midpoint inequality for $F_M$ at $s_+$ between $s_-$ and $s_++d'$. It gives
$$
    2F_{\rm left}(s_+)
        \le F_{\rm right}(s_-)+F_{\rm left}(s_++d')+4E
        \le F_{\rm right}(s_-)+F_{\rm left}(s_+)+m d'\log\ell+4E .
$$
The other midpoint gives the reverse inequality with the same error. This proves (1), including coincident parameters by the preceding comparison. At $r=0$ everything is at the origin except the hub, and one may use an arbitrarily small positive $r$ in (1).

In particular the estimate does not need uniform bounds in the size of the group on the values of an individual matrix. It uses the two extra tail points at a **bounded** distance. The argument is a paper proof and does not assert a new sharp determinant estimate for products of this form.
