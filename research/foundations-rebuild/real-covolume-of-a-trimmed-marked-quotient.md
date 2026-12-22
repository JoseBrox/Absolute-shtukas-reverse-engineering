# Real covolume of a trimmed marked quotient

One can keep the real metric and the primitive arithmetic on the same marked quotient after a scalar cut has refined the inputs. The following example retains the three incompatible left half-cuts of [the six-column comparison](a-mixed-prime-invisible-to-every-scalar-minor.md). Only the right scalar scores are disintegrated. The ranks and capped prime losses of the quotient stay fixed as one right cut varies, but its real covolume varies continuously.

## 1. Covolume after scalar refinement

Take a right support with a certified scalar cut law \(\mu\), independent of a fixed complementary-cut chart from the equation-first construction on the other support. Write \(D\) for the physical dimension of that chart, and equip its coefficient lattice with one fixed positive definite metric. Each physical coordinate has normalized rank \(1/D\). The right gates are actual primitive upper cuts, and the left factors and coefficient maps retain their original marks.

For a finite right grid, the primitive event calculus gives each cell a quotient of the right support of rank equal to its \(\mu\)-mass. On this quotient use precisely the original columns whose gates pass. This works integrally: [the raw grade formula](raw-images-on-a-primitive-cut-grid.md) identifies the grade with the raw image of those columns, and identifies the preceding primitive lift with the saturated preceding coefficient span on that same cell. The independent primitive product with the left chart preserves the formula at each depth. One does not solve membership afresh after reduction.

Let \(A_\omega\subset V_\omega\) be the preceding and terminal saturated lattices in the finite chart at scalar outcome \(\omega\). Write \(L_\omega\subset V_\omega/A_\omega\) for the **actual** current image modulo this preceding primitive lattice. In particular, \(L_\omega\) need not be saturated. The real log covolume of the primitive quotient is
\[
 {\mathsf h}(V/A)=\frac1D\int
             \log\operatorname{covol}(V_\omega/A_\omega)\,d\mu(\omega),
 \tag{1}
\]
in the quotient of the fixed metric. The capped prime loss is separately
\[
 e_{p,h}(L)=\frac1D\int \sum_j
                \min(h,v_p(s_j(L_\omega)))\,d\mu(\omega),
 \tag{2}
\]
with \(s_j\) the Smith factors relative to \(V_\omega/A_\omega\). Thus (1) is a target covolume, not a covolume of the raw image.

A refinement of the right grid leaves these integrals unchanged. In a fixed named chart they depend on the primitive flags, not on their presentations: if two presentations represent the same primitive object, integrate the ranks of their pointwise intersections by the [scalar cut law](scalar-disintegration-from-residue-ranks.md). Equality of the objects forces their coefficient spaces to agree almost everywhere, and their primitive lattices are determined by those spaces. The construction is invariant under a common coordinate change transporting the metric, and the quotient covolume logs add on nested primitive flags. It is not a degree on unmarked abstract isomorphism classes of quotients.

For slanted upper cuts of two scores in one actual scalar frame, bracket by finite grids of upper orthants. The boundaries used below have Gaussian probability zero. The coefficient chart takes only finitely many configurations; their covolumes and capped lengths are bounded for fixed \(p,h\). Thus (1) and (2) pass to the true cuts. In particular, no joint scalar law of the incompatible left flags is required.

## 2. The actual six-column reading

Use the original left [complementary triple](rational-projective-heights-inside-one-row.md) with directions \(e_1,e_2,e_1+e_2\). Write \(P,Q_0,R\) for the three successive pairs of columns in
\[
 B=\begin{pmatrix}
 1&0&0&1&-1&-2\\
 0&1&0&2& 2&-1\\
 0&0&1&-1&2&-2
 \end{pmatrix}.
\]
Thus the left images are \(P\) in the first physical coordinate, \(Q_0\) in the second, and \(\Delta R\) with \(\Delta v=(v,v)\). Keep the specified symmetric physical metric
\[
 Q_{\mathrm{phys}}=\frac1{\sqrt3}
                    \begin{pmatrix}2&-1\\-1&2\end{pmatrix}
\]
and the ordinary Euclidean coefficient metric in all three rows.

On the right use two independent standard Gaussian readings \(X,Y\) on disjoint registers. For \(\theta\ge0\), gate \(P,Q_0,R\) respectively by the original upper cuts
\[
 C_\theta=\left\{\frac{X+\theta Y}{\sqrt{1+\theta^2}}\ge0\right\},
       \qquad E=\{X\ge0\},\qquad F=\{Y\ge0\}.
\]
For \(\theta>0\), \(C_\theta\) is not a product of cuts in the two scalar registers. It is a cut of their actual summed score. All three score marginals remain standard normal. This is a fixed zero-threshold rectangular reading, not a claim about a supporting power window.

The predecessor \(A\) is the primitive image of the gated \(P,Q_0\); the terminal \(V\) also includes the gated \(\Delta R\) and is taken primitive. The current charge uses \(\Delta R\) **before** its saturation in \(V/A\). The two preceding planes are primitive in their respective axes, so the predecessor on a cell with both active is their direct sum. Off \(F\) the grade is zero. On \(F\) its chart rank is two. Because \(\theta\ge0\), \(E\cap F\subseteq C_\theta\). The three cells inside \(F\) are as follows; the covolume column is for the primitive quotient in the fixed metric, before the physical factor \(1/2\) in (1).

| Active predecessor on \(F\) | Right mass | Index of the raw grade | Squared quotient covolume |
|---|---:|---:|---:|
| \(P,Q_0\) | \(1/4\) | \(14\) | \(3/20\) |
| \(P\) only | \(\arctan(\theta)/(2\pi)\) | \(1\) | \(235/4\) |
| None | \(1/4-\arctan(\theta)/(2\pi)\) | \(1\) | \(260/3\) |

The two variable masses follow from rotational symmetry in the \((X,Y)\)-plane: on \(X<0<Y\), the portion with \(X+\theta Y\ge0\) is a wedge of angle \(\arctan\theta\).

Here are arithmetic and metric checks for the table. With both preceding planes active, the raw terminal map is the original block matrix
\(\left(\begin{smallmatrix}P&0&R\\0&Q_0&R\end{smallmatrix}\right)\), of Smith entries \((1,1,1,1,1,14)\). Its first four columns are primitive, so the last two have grade index \(14\). With \(P\) alone, remove its two first-coordinate axes. The two remaining grade vectors are \((2,-1,2,2)\) and \((-2,-2,-1,-2)\). Their maximal minors have gcd one (they include minors of absolute values \(5\) and \(6\)). With no predecessor the diagonal embedding is primitive and the two \(R\)-columns span a primitive plane: their cross product is \((-2,-6,5)\).

For the metric calculation use \(I_3\otimes Q_{\mathrm{phys}}\), with coefficient and physical coordinates ordered consistently. In the unnormalized physical form \(\sqrt3 Q_{\mathrm{phys}}\), the Gram determinants of \(P\), \(P\oplus Q_0\), \(P+\Delta R\), and \(\Delta R\) on their given columns are \(4,60,705,260\), respectively. Divide by \(3^{r/2}\) in dimension \(r\). The full primitive terminal lattice with both predecessors has squared covolume one. In the other two cases the listed current terminal image is itself primitive. Dividing terminal by predecessor squared covolume gives the table. The calculation uses the quotient metric, not a metric independently chosen in each cell.

## 3. Exact refined values and the Jacobian bound

The physical coordinate weight is \(1/2\). The table and (2) give, at every positive depth,
\[
                     e_{p,h}=\tfrac18\min(h,v_p(14)).
\]
The grade has normalized rank \(1/2\). From (1) its real quotient log covolume is
\[
 {\mathsf h}_\theta=
     \frac{\log13}{16}
       +\frac{\arctan\theta}{8\pi}\log\frac{141}{208}.
 \tag{3}
\]
In particular \({\mathsf h}_1=\frac1{32}\log(1833/16)\). All input gate ranks, the predecessor and terminal ranks, the grade rank, and the capped prime loss at every prime and depth are independent of \(\theta\). Formula (3) is strictly decreasing. Thus these data do not determine the real quotient covolume, even in one fixed chart and metric with unchanged score marginals.

There is also a direct real bound on the same raw comparison. Write \(c=2/\sqrt3\). The two \(R\)-inputs, with the original diagonal line and gate \(F\), have integrated source log covolume \({\mathsf h}_{\rm src}=\frac14\log c\). On each \(F\)-cell their two-dimensional map into the quotient is injective. For its ordinary log Jacobian, the exact index formula gives, after integration,
\[
 {\mathsf J}_\theta=\tfrac18\log14+{\mathsf h}_\theta-{\mathsf h}_{\rm src}.
\]
Orthogonal projection away from the primitive predecessor only contracts physical volumes. The unprojected map has squared Jacobian \(\det(R^tR)=65\) in the same source and target metrics, since the identical diagonal norm occurs on both sides. The mass of \(F\) and the physical normalization give \({\mathsf J}_\theta\le \frac18\log65\). Consequently for every finite prime set \(S\) and depth \(h\),
\[
 \sum_{p\in S}\log p\, e_{p,h}
                + {\mathsf h}_\theta-{\mathsf h}_{\rm src}
                  \ \le\ \tfrac18\log65 .
\]
This is a bound on the actually trimmed quotient with its original names and raw maps. It neither assigns heights to arbitrary incompatible trims nor replaces the primitive predecessor by a nominal full-cut predecessor.
