# Two rows test the entire coefficient geometry

**AP-007.19g.** The empty-support geometry of a local component contains the space of split norms of its coefficient field with shifts in its scalar group. We give an exact criterion for these to be dense, in every arity and with all rational subquotients and products. One need only test whether every finite **two-row** graph can be approximated by a field scalar. Exact graph lifting gives the corresponding exact splitting criterion.

## 1. Statement

Use [AP-007.18d](integral-relations-over-the-space-of-components.md) on empty original support at a fixed component, with completed spaces $\mathcal L_a$, translation group $G$, coefficient field $K$, valuation ring $R$, valuation $w$ and graph rings $R_t$ of [19a](the-valued-field-of-scalar-graphs.md). Set $w(0)=+\infty$. Use total volume $V$ and total distance $d_1$. Write
$$
          P_\lambda=\bigoplus_{i=1}^a O[-\lambda_i]
                  \qquad(\lambda_i\in G).
$$
A split norm here is the function
$$
       z\longmapsto\min_i\big(w((g^{-1}z)_i)-\lambda_i\big),
              \qquad g\in\mathrm{GL}_a(K)                            \tag{1}
$$
on $K^a$, in additive notation. We keep the entire function since some shifts in $G$ may not be values of field elements.

**Theorem.** These norms embed as systems $gP_\lambda$ in $\mathcal L_a$. For any two of them one can choose a common basis, and then their distance is the sum of absolute differences of the two lists of shifts. Their joins, meets, rational equations with witness projections and products are computed by the ordinary split norm operations. The following conditions are equivalent.

1. For every $t>0$ in $G$, the image of $R$ in $R_t$ is dense in the graph metric [AP-007.19f (1)](separability-and-the-failure-of-graph-lifting.md#1-three-rings-at-a-depth).
2. The split norms are dense in $\mathcal L_2$.
3. For every $a$ the space $\mathcal L_a$ is the metric completion of the split norms.

Replacing dense image in condition 1 by surjectivity is equivalent to exact splitting in every arity, again detected in arity two. When $G=\mathbf Z$ and Frobenius on the first graph window is onto, exact splitting follows by [AP-007.19d (6)](witt-operations-and-the-tilt-of-the-coefficient-field.md#2-the-first-window). The criteria refer to the coefficient geometry. They do not split the systems on nonempty original supports.

## 2. Field action

Every member of $\mathcal L_a$ lies between two integer unit shifts. Indeed its one-coordinate projections and its intersections with each coordinate axis, with the other rows suppressed, are elements of $\mathcal L_1=G$ by continuity of projection and vertical kernel. They bound it from above by a direct sum of projections and from below by a direct sum of axis intersections. These inclusions hold on the defining tests and pass to limits.

We explain the matrix action to avoid assuming coordinates over $K$ on the whole geometry. For a matrix $M$ over $R$ with full row rank over $K$, and a system $L$ between $P_c=O[-c]$ and $O$ in the appropriate rows, take the image in a large integer window using the entry graphs of 19a. It contains a fixed floor. Indeed choose a matrix $N$ over $R$ with $MN=p^r I$ by clearing a right inverse. Use $N$ only as the entrywise map on that finite window; it need not have full row rank, and no limiting action for $N$ is assumed. The image of $M$ then contains $P_{c+r}$ whenever the window is sufficiently deep. Reduction commutes with the image by compatibility of graphs. Thus for all large depths the pullback is the same lattice. This defines $ML$. It preserves sums and order and has the usual composition rule for full-row matrices by finite graph composition. Multiplying the matrix or the inputs by $p$ has the same effect. Integer shifts therefore allow arbitrary $L$ and all full-row matrices over $K$ by clearing denominators. In particular invertible matrices act by order isomorphisms.

These operations commute with the other common translations in $G$. For $s\ge0$ in $G$ use a window of depth $n+s$. The restriction of a matrix graph there to inputs in $P_s$ is its depth-$n$ graph translated by $-s$. To see this, tensor the deeper graph with $P_s$, and adjoin the floor at $n+s$. The result is contained in the restricted graph by order, projects onto $P_s$ and has the entire prescribed floor in the vertical rows. Thus it is equal to the restriction. Reducing the original graph first to $n$ gives exactly the same translated graph with floor. Intersecting with the chosen input condition and projecting gives the assertion. This argument also verifies compatibility of two disjoint matrix actions with product. Explicitly, in a large window the product of the two graph pullbacks on the two arrays projects onto the full input array. Its adjacent projections give the first and second actions in either order. More precisely restrict each graph pullback on its inputs to the desired bounded system inside the unit and then take their product. Its input projection is the product of those systems, and its output projection is the product of the two images. The adjacent row and column conditions force the output modulo the floor to be the Kronecker action on the input. Take the window sufficiently deep that both the product image and the image of the product contain the whole output floor. They are then equal. Clear denominators and use shifts for general full-row matrices.

A scalar $z\in K^\times$ carries $O[-s]$ to $O[-s-w(z)]$ by the image rule in 19a. For an invertible integral matrix with integral inverse the action preserves volume, since it is an isomorphism in each window and the unit is preserved. For a diagonal scaling of one row the volume changes by minus its valuation, by splitting over the other rows and using the one-axis calculation. Ordinary elimination over the valuation ring now gives
$$
                         V(gL)=V(L)-w(\det g).                        \tag{2}
$$
In particular all these coordinate changes are isometries of $d_1$.

## 3. Simultaneous splitting and elimination

The inclusion $gP_\lambda\subseteq hP_\mu$ is equivalent to
$$
                     w((h^{-1}g)_{ij})+\lambda_j\ge\mu_i
                                     \quad\text{for all }i,j.        \tag{3}
$$
This follows by taking coordinate projections against the direct sum in the target. It is also precisely the pointwise order of the functions (1), by testing on the columns of $g$ and using the ultrametric inequality. Thus the systems are indexed faithfully by the actual norm functions.

To put two in a common basis take the matrix $h^{-1}g$ and choose a pivot minimizing the left side minus the right side of (3). Use row operations preserving $P_\mu$ to clear the pivot column, and column operations preserving $P_\lambda$ to clear the pivot row. Indeed the ratios to the pivot satisfy (3) for the corresponding elementary shears in both directions. Continue on the remaining matrix. The resulting monomial matrix uses only scalar shifts in $G$ since $w(K^\times)\subseteq G$. This gives the common basis, proving the distance formula by (2). In this basis joins and meets take the smaller and larger depths respectively. Comparison with $O^a$ also shows every split system has a representation $hP_\mu$ with $h\in\mathrm{GL}_a(R)$. Namely rescale the common basis so the unit has zero depths. The needed rescalings are in the field because the unit norm takes field values on its nonzero vectors.

For projection onto one coordinate first select a pivot in that row minimizing $w(g_{ij})+\lambda_j$ and clear the other entries of the row by the same column operations. After reordering, with corresponding depths, write
$$
                       g=\begin{pmatrix}c&0\\ b&D\end{pmatrix}.
$$
The projected system is $cP_{\lambda_1}$. The vertical kernel contains $DP_{\lambda'}$ by using only the other input rows, where $\lambda'$ omits the first depth. This inclusion can be computed modulo an arbitrarily deep floor after clearing denominators. Equality follows from (2) and projection splitting, since $\det g=c\det D$. This is precisely elimination in the split norm, using the quotient norm for a projection and the restricted norm on the kernel. For a full-row image without constraints use the same elimination on the rectangular matrix of the map in the splitting basis. Choose a pivot minimizing the entry value plus the column depth over the whole rectangle. Column operations preserving the input depths and invertible row operations isolate it. Repeat to obtain a monomial block and unused inputs. Thus such an image is split as well. Successive kernels and full-row images after rational changes of coordinates give arbitrary presentations with equations and witnesses. The product uses all sums of depths in the product basis by §2. These operations are continuous for $d_1$ with fixed arities by 18d.

## 4. From graph approximation to all rows

Suppose condition 1. We show by induction that every system admits split **overobjects** of arbitrarily small extra volume. The case $a=1$ is (1) of 19a. In $a$ rows choose the largest one-axis projection, put that coordinate first and translate all rows so this projection is $O$. Then $L\subseteq O^a$. Its vertical kernel $J$ lies in $O^{a-1}$. By induction enlarge $J$ to a split $J'$ at arbitrarily small cost. Intersect $J'$ with $O^{a-1}$ if necessary. By §3 this preserves splitting. Add $J'$ in the vertical rows of $L$, meaning that the first coordinate in this addition is zero. This uses a sum with the ambient floor in the first coordinate, which already lies in $L$. The vertical kernel becomes $J'$ and the cost is $V(J')-V(J)$ by projection. In a basis of the last rows preserving the unit write $J'=\bigoplus_i P_{t_i}$ with $t_i\ge0$.

The enlarged lattice is now exactly the simultaneous congruence graph
$$
                   y_i=f_i(z)\pmod {P_{t_i}}\qquad(t_i>0).           \tag{4}
$$
Indeed work at any integer depth containing all these windows. The projection to the first coordinate $z$ is full and the vertical ambiguity is precisely the direct sum indicated. Each output modulo its ambiguity therefore gives a map to $U_{t_i}$. Its kernel contains $P_{t_i}$ on the input by (1) of 19a and rank-nullity. Thus $f_i\in R_{t_i}$. The individual conditions give the full graph by equality of the projection and vertical kernel.

Choose $\alpha_i\in R$ approximating $f_i$ at that depth. By the graph distance there are depths $0\le s_i\le t_i$ in $G$ with $t_i-s_i$ arbitrarily small such that the two agree at depth $s_i$. Depth zero just deletes that congruence. Replacing (4) by the conditions with $\alpha_i$ at $s_i$ enlarges by total volume $\sum_i(t_i-s_i)$. A shear over $R$ splits this new system. Undo the changes of coordinates and shift. This proves the claimed approximation, and hence condition 3. If all reductions are onto the same induction uses zero error throughout.

## 5. The converse in just two rows

Let $D_f$ be a graph pullback at depth $t$. If $B$ is a split system with $d_1(B,D_f)=\epsilon$, then
$$
                              D_f\subseteq B[\epsilon].              \tag{5}
$$
In fact $\epsilon\in G$, since every total volume is a sum of one-row volumes by projection splitting. Work in a splitting basis of $B$. Each projection of $B+D_f$ enlarges the corresponding projection of $B$ by at most $\epsilon$ by contraction. The one-row order gives (5). The same proof works in any arity.

Intersect $B[\epsilon]$ with $O^2$. The result $B'$ is split, contains $D_f$ and has extra volume at most $3\epsilon$ by (2) and the distance bound. Its first projection is $O$ and its vertical kernel is $P_s$ with $0\le t-s\le3\epsilon$. Split $B'$ in a unit-preserving basis. Every depth is nonnegative, and at least one depth-zero column has unit first coordinate by the projection formula. Dividing its second entry by its first gives an element $\alpha\in R$. The lattice contains the graph direction of this scalar, so $f$ agrees with $\alpha$ through depth $s$ by the vertical kernel. Thus its graph distance to the field image is at most $3\epsilon$. This proves condition 1 from condition 2 and its exact version as well.

Consequently failure of field reconstruction at **positive distance** is witnessed by a single finite graph. Failure of exact lifting alone need not have this effect. In particular with nondiscrete $\Gamma$ and countable inputs, [AP-007.19f §2](separability-and-the-failure-of-graph-lifting.md#2-completion-at-the-upper-endpoint) gives many graphs of distance zero from the field image which have no exact lift.
