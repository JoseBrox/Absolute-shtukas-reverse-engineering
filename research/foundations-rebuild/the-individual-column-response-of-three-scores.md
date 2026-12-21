# The individual column response of three scores

AP-007.23j · Persistent · Paper proof

## 1. Statement

Use three signed elementary scores $X_g$ of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), including real shifts. A group can have arbitrarily many vector columns carrying the same score. Take a rational matrix $B=[B_g]$ of full row rank $m$ and write $S_g=\operatorname{im}B_g$. Use the three-subspace decomposition of [23f §2](the-sharp-determinant-for-three-column-spaces.md#2-the-rational-pieces). In its rational output coordinates write
$$
                      B_g=P D_g M_g .
$$
Here $P$ is the common change back to the original target, $D_g$ includes the chosen basis of $S_g$ in the split target and $M_g$ is a full-row-rank matrix of coordinates. Normalize each plane piece to have columns $e_1,e_2,e_1+e_2$ in group order, absorbing scalars in the $M_g$. Put $D=[D_1\ D_2\ D_3]$.

With the other groups denoted by $h,k$, partition the rows of $M_g$ into the following sets.

| Symbol | Part of the split target |
|---|---|
| $T$ | Lines common to all groups |
| $H$ | Lines of $g,h$ |
| $K$ | Lines of $g,k$ |
| $F$ | Planes with three distinct directions |
| $R$ | Private lines of $g$ |

Concatenation of symbols denotes union. Use one extra shift per group on the geometric score functions of the three-column line, each two-column line and the three-column plane. Suppose they are differentiable at zero. This condition is on the three group shifts only, and holds for almost every choice of them. Write
$$
 \alpha_g=\partial_g J_{\rm line},\quad
 q_{gh}=\partial_g J_{\{g,h\}},\quad
 \gamma_g=\partial_g J_{\rm plane},\quad
 \lambda_g=\Pr_g(Y<0,Z<0),
$$
where the last law is [23i (1)](two-competitors-at-a-moving-score.md#1-the-joint-law) based at $X_g$ with competitors $X_h,X_k$. In particular $q_{gh}=\Pr_g(Y<0)$ and $q_{gk}=\Pr_g(Z<0)$, since pair differentiability excludes a tie of positive mass.

Use the following weights on sets $J$ of rows of $M_g$, retaining the six terms even when row sets agree.

| $J$ | $w_{gJ}$ |
|---|---|
| $THKFR$ | $\alpha_g$ |
| $HKFR$ | $\lambda_g-\alpha_g$ |
| $HFR$ | $q_{gh}-\lambda_g$ |
| $KFR$ | $q_{gk}-\lambda_g$ |
| $FR$ | $\gamma_g-q_{gh}-q_{gk}+\lambda_g$ |
| $R$ | $1-\gamma_g$ |

For the trivial or prime valuation $\nu$, put
$$
 h_\nu(M;b)=
   \max_{I\text{ column basis of }M}
        \left(\sum_{i\in I}b_i-\nu(\det M_I)\right),
$$
zero in row rank zero. Write $V_\nu(B;tX+b)$ for the total volume when column $i$ of group $g$ has score $tX_g+b_{gi}$. Use $V_\nu(D;tX)$ for the split matrix with no additional shifts.

**Theorem.** The weights are nonnegative and sum to one in each group. For every vector $b$ of **individual** shifts,
$$
 \boxed{\quad
 \lim_{t\to\infty}\big(V_\nu(B;tX+b)-V_\nu(D;tX)\big)
    =-\nu(\det P)+\sum_{g,J}w_{gJ}\,h_\nu(M_g[J,:];b_g).
 \quad}                                                               \tag{1}
$$
This holds for the geometric and expected prime volumes. At a fixed prime it holds also on almost every joint sample, taking integer $t\to\infty$, simultaneously in $b$.

Geometrically the left side is the directional derivative at the grouped scores in direction $b$, by homogeneity and rational change of coordinates. Consequently the entire subdifferential for independent shifts is the product over $g$ of
$$
                   \sum_J w_{gJ}\,P(M_g[J,:]),                       \tag{2}
$$
where $P(M)$ denotes the column basis polytope. The formula determines the weights missed by sorting the pair pieces in a single order. At a prime it retains the valuations of the minors in the **split coordinates**, including the possible denominators. The common output determinant must be kept.

## 2. A calculation in a finite band

We give details of the conditional calculation. All lattice operations, including in several rows, use [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md). Write $v$ for total volume, $A$ for a one-row input which may vary with a limit parameter, and $A_-=A[-L]$, $A_+=A[L]$ for fixed $L>0$. In $s$ rows write $|W|=v(W)-s\,v(A_-)$ for length in the band $[A_-^s,A_+^s]$.

Say a one-row element $E$ in this band has proportion $\mu_E$ if for each $-L\le u\le L$
$$
                   |E\wedge A[u]|=(L+u)\mu_E+o(1).                   \tag{3}
$$
In particular $|E|=2L\mu_E+o(1)$. Take $W=M\bigoplus_i A[b_i]$ in $s$ rows, with $M$ full row rank, and choose $L$ large enough to contain $W$ in the band. Such bounds follow from the entries and a nonsingular pivot. Then
$$
     v(W)=s\,v(A)+h_\nu(M;b),\qquad |W\wedge E^s|=\mu_E|W|+o(1).     \tag{4}
$$
For the first identity select a maximizing basis. Every other column is redundant by Cramer's rule with the shift inequalities. For the second, diagonalize the presentation by output operations invertible over the valuation ring in $\mathbf Q$. One can select a nonzero entry maximizing $b_i-\nu(M_{ji})$, permute it to the leading position and clear the rest of that column by integral row operations. The leading input covers the first coordinate of every other column at its given shift, so those entries can be dropped reversibly. Continue on the remaining rows. Such operations preserve $E^s$ and both ends of the band. The diagonal shifts lie in the band and (3) gives (4).

The same argument applies to the part of $W$ with any specified rows zero, regarded on the remaining rows. Indeed pivot first on the specified rows by a maximizing basis for their projected matrix. Replace each other column by its difference from its pivot expansion on those rows. This is a reversible change on the input lattices by the same shift inequalities. To give zero on the specified rows the pivot inputs must now vanish. The remaining matrix is surjective on the other rows, and its image still contains their floor and lies below their ceiling.

Now let $D_i'$ be one band element in each row, and put $S=W\vee\bigoplus_i D_i'$. We evaluate an increment from $E_0$ to $E_1$ with $E_0\le E_1$. Suppose
$$
 E_1=E_0\vee U,\qquad E_0=E_1\wedge V.
$$
Assume (3) for $E_0,E_1,U,V,U\wedge E_0$ and $V\vee E_1$. Divide the rows into occupied rows $C$ with $D_i'\ge U$ and free rows $J$ with $D_i'\le V$. Then
$$
 \begin{split}
 |S\wedge E_1^s|-|S\wedge E_0^s|
    &=(\mu_{E_1}-\mu_{E_0})\,|W\vee F_C|+o(1),\\
 |W\vee F_C|
    &=2L|C|+L|J|+h_\nu(M[J,:];b),                                   \tag{5}
 \end{split}
$$
where $F_C$ is full on $C$ and the floor elsewhere. The second line is projection onto the free rows, together with the full occupied rows. In this display $|C|,|J|$ denote cardinalities.

Here is the first line. Put $G=W\vee F_C$. For any tested $E$, (4) applies to $G$ by its projected presentation. Also
$$
           (W\wedge U^s)\vee(F_C\wedge U^s)
                              \ \le\ G\wedge U^s
$$
with length discrepancy $o(1)$. Indeed $W\wedge F_C$ is the kernel on the free rows with their floor adjoined, by modularity since $W$ contains the floor. Apply (4) to that kernel and use modularity on both sides. The left side lies in $S$. Also $S\le G\vee V^s$. The tested increment is increasing as a function of $S$, by modularity. For $G\wedge U^s$ its value is
$$
             (\mu_U-\mu_{U\wedge E_0})|G|+o(1)
                  =(\mu_{E_1}-\mu_{E_0})|G|+o(1).
$$
For $G\vee V^s$ its value by modularity is
$$
     s(|E_1|-|E_0|)-|G\vee(V\vee E_1)^s|+|G\vee V^s|.
$$
Apply (4) and $V\wedge E_1=E_0$ to get the same answer, proving (5).

## 3. The proportions at one group

Fix $g$, and now take $A=tX_g$, $B'=tX_h[c]$, $C'=tX_k[c]$, with $[c]$ a common fixed shift **after** dilation. Write $[Y]_{\rm band}=A_-\vee(A_+\wedge Y)$, and
$$
 E_T=[B'\vee C']_{\rm band},\quad
 E_H=[B']_{\rm band},\quad E_K=[C']_{\rm band},\quad
 E_F=[B'\wedge C']_{\rm band},\quad E_R=A_- .
$$
Then the following elements satisfy (3), omitting the subscript $g$ on $\alpha,\gamma,\lambda$.

| Element | Proportion |
|---|---|
| $A_+$ | $1$ |
| $E_T$ | $1-\alpha$ |
| $E_H\vee E_K$ | $1-\lambda$ |
| $E_H$ | $1-q_{gh}$ |
| $E_K$ | $1-q_{gk}$ |
| $E_H\wedge E_K$ | $1-q_{gh}-q_{gk}+\lambda$ |
| $E_F$ | $1-\gamma$ |
| $A_-$ | $0$ |

For the first competitor alone, the missing proportion of any nonempty sub-band is the probability that its relative height is negative in the large-scale limit. This gives $q_{gh}$ by the pair law with no tie. The other gives $q_{gk}$.

For $E_T$ use
$$
 |E_T\wedge A[u]|
   =L+u-v(A[u]\vee B'\vee C')+v(A_-\vee B'\vee C').
$$
The gain from raising the first input in this join is $(L+u)\alpha+o(1)$. Indeed divide the volume by $t$ and vary the first input shift by $t x$. The convex functions obtained converge to the geometric triple-line function, and the secant in question approaches its derivative at zero. More explicitly bracket the secant on $[-L/t,u/t]$ by secants out to fixed small distances on either side and then send those distances to zero. The fixed shift $c$ costs $O(1/t)$ in the divided values. For $E_F$ the same comparison uses $v(A[u]\vee(B'\wedge C'))$. Its increments are those of the matrix volume of the three-column plane. Indeed the kernel of that plane on the three inputs is their common intersection up to signs, so its volume is
$$
              v(B'\vee C')+v(A[u]\vee(B'\wedge C')).
$$
This gives $1-\gamma$ in (3).

The convergence of the divided volumes used here follows from [11d (1)](two-sided-prime-volumes-and-the-ordered-estimate.md#1-the-estimate). For individual samples use fixed test shifts in a countable dense set. For the normalized tests with zero fixed postshift, the nonnegative gap for each integral test at scale $t$ is nondecreasing by convexity and domination, with bounded expectation. A bounded fixed postshift changes the divided volume by $O(1/t)$. Hence it is bounded almost surely along the integers. This proves the required convergence also there.

For $E_H\vee E_K$ compute the top portion of the band first. Its missing length between $A[u]$ and $A_+$ is $L_{L-u}(A_+;B',C')$ in the notation of 23i. Dividing by $L-u$ when positive gives $\lambda+o(1)$ by that theorem. The constant changes of height can be bracketed by shifts $\pm t\epsilon$ of the competitors and then $\epsilon\downarrow0$, since neither marginal has an atom at zero. Subtract the top result from the whole-band result. For $E_H\wedge E_K$ restrict first to the band ending at $A[u]$. The join of the two restricted parts there has missing proportion $\lambda$ by precisely the same argument with top $A[u]$. Use modularity in that band. This proves the table. In particular we did not assume that clipping preserves a join or a meet.

Apart from $E_H,E_K$ the displayed elements form a chain in the indicated descending order, using their actual join and meet. Insert $E_H$ between the join and the meet. Read this chain from bottom to top in (5), taking $D_i'$ equal to the element of the corresponding row type. For comparable steps take $U=E_1,V=E_0$. For the step from the meet to $E_H$ take $U=E_H,V=E_K$. For the step from $E_H$ to the join take $U=E_K,V=E_H$. Thus the free rows and the successive differences of proportions are exactly the six sets and weights of §1, read in reverse. This proves in particular their nonnegativity. The formula is independent of the order chosen between the two incomparable events.

## 4. Restoring the actual columns

Work first in the split target. Change the groups from the reference $D$ to $[D_g M_g]$ one at a time, keeping the other groups at their then-current columns and shifts. We compute the change at $g$. Its old and new inputs on $S_g$ are $W_0=A^s$ and $W=M_g\bigoplus_i A[b_{gi}]$, where $s=\dim S_g$. Both lie between the floor and ceiling of §2. Use the same intermediate replacement by the floor for each, and compare their gains above this floor.

First suppose the other groups use their reference bases with common additional shift $c$. Project the target off $S_g$ using complementary coordinates. This projection has full row rank on the other groups and is unchanged for the floor and either $W_*$. By the [projection formula](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), the volume increment is that on the vertical kernel, in the $s$ rows of $S_g$. For this kernel impose zero on the projection of the other groups, and add $W_*$ on the vertical coordinates. With the floor in place the kernel is full in those $s$ rows. Meet it with $A_+^s$ to get the background $D'$. The gain on passing from the floor to $W_*$ is
$$
                         |W_*\vee D'|-|D'|
$$
by modularity since $W_*\le A_+^s$. No separate volume of the other groups in the full target is needed.

On the split pieces the indicated background is exactly $\bigoplus_i D_i'$ of §3. On a triple line it is the clipped join, on a pair line a clipped single competitor, on a plane the clipped meet of the two others, and on a private line just the floor. The plane assertion follows by taking coordinates on the two competitor lines, in which the $g$ line is diagonal up to signs. These are unimodular coordinates on each plane.

For the actual other groups there is a constant $c_0$ such that their background lies between the two reference backgrounds with $c=\pm c_0$. This follows separately for each other group from a pivot and the entry bounds, since each $M_h$ is surjective and the individual shifts are fixed. The gain for adding $W_*$ above its floor decreases when enlarging the background. The sum of the increments (5) for $W_*$, minus the same sum for the floor, gives its limiting gain, independent of $c$. Thus the squeeze applies to each of $W_0,W$ separately.

Subtract the two gains. The terms in (5) involving only the band lengths cancel, leaving exactly $\sum_J w_{gJ}h_\nu(M_g[J,:];b_g)$ since the reference projected identity has value zero. Summing the changes and restoring $P$ proves (1). For a prime sample one first uses a countable dense set of shifts in (1). The uniform Lipschitz bounds for shifts on both sides give the simultaneous assertion. Finally (2) follows by equality of support functions, since $h_0$ is the support function of the indicated basis polytope.

**Example.** In [the four-column test at the end of 23f](the-sharp-determinant-for-three-column-spaces.md#5-an-individual-price-consequence), the scores are independent and identically distributed. Group one has only its two pair rows. Both appear with probability $1/3$, either specified row alone with probability $1/6$, and neither with probability $1/3$. Formula (2) gives the full segment with endpoints $(2/3,1/3)$ and $(1/3,2/3)$, including the formerly missed multiplicities.
