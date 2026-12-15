# CP113-Q. Quarter events on the sixteen-letter grid

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-113-crossed-geometry.md) · [Integral charts](sixteen-letters.md) · [Exact check](../../computations/CP-113/chart.py)

There are two distinct requirements. A group can act consistently on the constructed family, yet a larger permutation group may already force extra pair equalities **within** that family. Here we test those equalities. We give a sharper obstruction to the [CP112-X §4](alphabet-obstruction.md) parameters in the common lattice, a further correction satisfying **all single-factor pair equalities**, and a product obstruction independent of that correction.

Use the three frames of [CP113-X](sixteen-letters.md). Divide covariances by $h=\log 2$ and transverse vectors by $\sqrt h$. Write
$$
      p=\frac{s}{2h}=1-\frac38\log_2 3,\qquad
      2/5<p<5/12.
$$
The strict inequalities follow from $3^5<2^8$ and $3^9>2^{14}$. This $p$ is a real parameter throughout. A singleton on two bits has coefficient scores $(p,p)$ and must have transverse squared norm $R=2p(1-p)$. Use independent products on disjoint factors and require invariance under the bit flips and permutations of CP113-X. The scalar model adds the inner products of transverse vectors to the integral coefficient pairings. We allow correlations in that scalar space.

## 1. A necessary bound on the same-factor pairing

Write $r$ for the inner product of distinct singleton residuals in one factor. The corresponding normalized correlation of the flags is $\rho=(2p^2+r)/(2p)$. Two quarter events on the **same** pair of bits, with different labels, are disjoint. Two events on overlapping bit pairs that disagree on their common bit are also disjoint. All ordered pairs of disjoint quarter events are equivalent under a permutation of sixteen letters. The integral part in the two cases is $2p^2$ and $p^2$, respectively. Thus the transverse pairing in the second case must be $c=r+p^2$. For the CP113-X independent transverse spaces the two readings already differ.

Even allowing the scalar correlations to vary, this test forces
$$
                              \rho\le1/3.                      \tag{1}
$$
In fact let $d$ be the transverse pairing on overlapping bit pairs when the common bit agrees. Symmetry gives one $d$. Take the orthogonal four-by-four Walsh change of coordinates on the four residual vectors of each factor, with coefficients $\pm1/2$. The constant vector has squared norm $A=R+3r$, and each of the three character vectors has squared norm $B=R-r$. On the six bit pairs the constant vectors have inner product $2(c+d)$ on adjacent pairs and zero on disjoint pairs. Positivity on the alternating signs around a four-cycle gives $2(c+d)\le A/2$. For the three pairs through a fixed bit the corresponding character vectors have pairings $2(d-c)$. Positivity on their sum gives $2(d-c)\ge-B/2$. Thus $4c\le(A+B)/2=R+r$, or $3r\le2p-6p^2$, proving (1).

In particular CP112-X has $r=0$ and $\rho=p>1/3$. Its scalar parameters cannot be saved here just by correlating different triangles. This Gram argument is **only on the specified auxiliary real vectors**. It would be invalid on arbitrary noncommuting rank flags.

## 2. A second correction

Keep the entire coefficient geometry. The following choice is convenient because it also matches incidences involving three-class partitions:
$$
 r=2p(2p-1),\qquad c=p(5p-2),\qquad d=-c/2 .
$$
Here $A=2c>0$, $B=2p(2-3p)>6c$ (equivalently $p<4/9$), and $\rho=3p-1$. Use all ten triangles of the five-vertex graph to define the vectors. On triangles meeting only at a vertex set every cross pairing to zero. On triangles sharing an edge use $d$ for agreement and $c$ for disagreement on its value. This is a positive semidefinite prescription. To construct it, take the following orthogonal groups of Walsh coordinates.

* For the constant coordinate on a triangle use $\sqrt c$ times the sum of the two unit vectors indexed by its **omitted** vertices. Distinct triangles sharing an edge omit one common vertex.
* For each edge take a private three-vector Gram matrix with diagonal $B$ and off-diagonal $-3c$, indexed by its three containing triangles. Use these as their character vectors for that edge. The two eigenvalues $B-6c$ and $B+3c$ are positive. Take different edge groups orthogonal to one another and to the constants.

Inverting the Walsh change gives vectors $z_{T,i}$. On one triangle the norms and off-diagonal pairings are $R,r$. On two neighboring triangles they give $(c\mp3c)/4$ for the two respective cases. The construction is equivariant, including translations changing the signs of edge characters. For $C$ with singleton classes $i,j$ take
$$
                     z_C=(z_{T,i}+z_{T,j})/(4p).
$$
Use $\sqrt h$ times these vectors for $w$ in CP113-X. The norm squared of $z_C$ is $2(R+r)/(16p^2)=1/4$. The pairing with either singleton residual is $(R+r)/(4p)=p/2$. Thus all norms and comparable pairings are correct. In particular the merged singleton pairs with $C$ at $3p/2+r/(2p)$ including the coefficient term, which is positive and less than $3p/2$. This and $\rho<p$ preserve the upper bounds used in CP112-X §4.

Faithfulness on a single factor still holds. In the independent basis of four singleton residuals on that factor the two-class singleton drop adds to one coordinate, and a $C$ drop adds equally to the two singleton coordinates of $C$. When both occur the singleton is one of those two. The smaller of the two positive coordinates therefore recovers the scaled $C$ drop, including a tie. A sole positive coordinate indicates only a singleton drop. The remaining line amplitude and scalar shift recover the other parameters. No private $C$ coordinate is needed.

Use these data for the **fifteen-frame domain without $C$** of CP113-X §5. Its proof still applies. A coarser singleton absorbed by the uniform part of a finer mark cannot share an edge with a new active singleton, since that edge would belong to the uniform part and violate directness. A retained singleton is orthogonal to the other simultaneous factors. The rank transfer works separately on every frame with the revised within-factor chart. This version passes the disjoint quarter test on all ten triangles.

With $C$ added within each individual frame the construction gives all the required single-frame readings and a common lattice for comparing them. The next section tests the additional mixed requirements. For the full three-frame **comparable path** domain keep CP113-X, where residuals of different triangles are orthogonal.

## 3. Single-factor tests and the limit of their force

For all 140 nontrivial single-factor observations on all ten triangles, the pairing is a function of the two-way contingency table up to permutations of its rows and columns. This finite statement includes every single-factor equivalence under arbitrary permutations of the sixteen letters. It says nothing about identifying all products across all fifteen frames.

Here are reproducible details of the exact verification by [chart.py](../../computations/CP-113/chart.py). Enumerate the $10(1+4+3+6)$ marks and all $19\,600$ ordered pairs. Take representatives of the sixteen letters by setting vertex 4 to zero. For each table permute its at most four columns in all ways, sort the rows each time and take the lexicographic minimum. There are 55 keys. On the same triangle pair the two high positions if they agree, otherwise reverse the order. On triangles sharing an edge pair only the two scores assigned to that edge, using the lower score if a different edge is high. On complementary triangles the integral pairing vanishes. These rules are precisely the two-flag intersection dimensions of CP113-X §1. Add the indicated scalar terms. On multiplying by $p^2$ all resulting expressions have degree at most four. The code checks equality within each key at the five distinct nonzero rational values $1,\ldots,5$, so the polynomial identities are exact. These interpolation values are used algebraically, outside the geometric parameter range.

For the comparable path failure take $U_{12}$ marking $x_1=x_2=0$ and the finer observation reporting $x_2$ and $C(x_1,x_3)$, where the latter reports $x_1$ and reveals $x_3$ when $x_1=0$. Both bits of the coarser observation are known. The coefficient pairing is $2p$. The extra residual pairing is $2d/(4p)\ne0$. Thus the second correction does **not** solve the full three-frame path test. In fact **no** scalar prescription of the stated kind achieves both full comparable paths on three frames and all single-factor table equalities. For comparability with this finer observation and its opposite split, the $C$ residual must be orthogonal to all the singleton residuals on an adjacent pair. The equality for a merged singleton under all permutations then requires its within-factor residual pairing with $C$ to be $-p/2$. Indeed its integral part there is $3p/2$, and the cross-factor integral pairing is $p$. Together with the two comparable pairings $p/2$ this prescribes the entire character component on its own factor.

To finish, take two $C$ observations on adjacent bit pairs both splitting their common bit. As before add the remaining bit of the first pair to the second observation. This makes the first observation coarser, so the two residuals must be orthogonal. Their integral pairing is one. When they split on **opposite** sides the joint table is that of opposite splits within a single factor. There the integral pairing is $5/4$, forcing the two within-factor residuals to have inner product $-1/4$. Being of squared norm $1/4$, they are negatives. This alone gives no contradiction, since $C$ residuals on different factors can form a nonorthogonal family if their splitting bits differ. Instead use the preceding orthogonality with **all** adjacent singleton vectors as follows.

On each of the three bit pairs through a fixed bit take the singleton Walsh vector for that bit. Its inner product with twice the appropriate $C$ residual (a unit vector) on the same pair is $2p$, and zero on either other pair. These three unit vectors are orthogonal by the preceding argument. Project them out of the three Walsh vectors. Their Gram matrix must have diagonal $B-4p^2$ and off-diagonal $2(d-c)$. Positivity on their sum forces $2(d-c)\ge-(B-4p^2)/2$. The alternating four-cycle bound on the constants still gives $2(c+d)\le A/2$. Consequently $4c\le R+r-2p^2$, hence $3r\le 2p-8p^2$. But $A\ge0$ requires $3r\ge -2p+2p^2$, incompatible for $p>2/5$. This proves the claimed obstruction. Only the decorrelation across adjacent pairs, the prescribed same-side pairing, and the disjoint quarter test are essential for this last argument.

## 4. A product obstruction independent of the scalar choices

There is a stronger limitation of the common coefficient recipe for three frames. Even without (1), any bit-symmetric scalar prescription with the displayed coefficient scores, zero residual on bits and additive residuals on products fails an arbitrary sixteen-letter permutation test.

Write $B_i=x_i$, $B_{ij}=x_i+x_j$ over $\mathbf F_2$ and let $C(i,j)$ reveal $x_i$ always and $x_j$ when $x_i=0$. Use the three product partitions
$$
 X=(U_{12},B_3),\quad Y=(B_{13},C(2,4)),\quad
 Y'=(C(1,3),B_{24}).
$$
The contingency tables of $(X,Y)$ and $(X,Y')$ agree after relabeling classes. For example, with suitable row and column orders both are
$$
 \begin{pmatrix}
 2&2&1&1&0&0\\
 2&2&0&0&1&1\\
 0&0&1&1&0&0\\
 0&0&0&0&1&1
 \end{pmatrix}.
$$
Bijections within the corresponding cells give a permutation of the letters. The transverse pairings are equal by the simultaneous swap $1\leftrightarrow2,\ 3\leftrightarrow4$ on the contributing singleton and three-class terms.

On coefficients $X$ has score one on bit 3 and $p$ on the remaining two directions of the span of bits $1,2,3$. Both other flags have scores one and $1/2$ on nested spaces of dimensions two and three. The two-by-two intersection dimensions in increasing flag order are
$$
 \begin{pmatrix}0&0\\2&2\end{pmatrix}
 \quad\text{and}\quad
 \begin{pmatrix}0&1\\1&2\end{pmatrix}
$$
respectively, by the edge spans, also checked in chart.py. Taking successive differences gives coefficient pairings $2p$ and $p+1/2$. The strict gap in the original scale is $(h-s)/2$. No adjustment of these transverse inner products repairs it. In particular CP113-X remains a valid geometry for its stated symmetry group, with no extension preserving these mixed product pairings to the full group. A new model must change the mixed coefficient readings or the way products are represented.
