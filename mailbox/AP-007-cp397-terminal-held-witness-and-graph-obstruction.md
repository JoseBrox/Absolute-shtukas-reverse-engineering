# AP-007 · Two original CP397 terminal tests: exact held witness and a fixed-graph obstruction

These are two different original CP397 charts. In the pole band the terminal read is the literal infinity coefficient $I=\operatorname{Re}V_{D-1}$. In the five-hold fixed graph it is the read $\rho=8v-b=7t$. No identification of those two terminals, of their metrics, or of native determinant with source defining height is made.

## Pole band: keep the actual infinity coefficient exactly

Use the original [filled trace, inherited limb metric and all-pole columns](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-allpole-nearleast-arithmetic.md#L7-L32) and [held prefix, fill, exact poles and full raw cap](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-two-places-at-13-physical-threshold.md#L7-L28). In that chart let $D=64n,L=34n$, $m=D-L$, $Y=X-i$, $F(X)=\prod_{a=-21}^{-1}(X-a)$. The free band is $L\le\ell<D$. The fill and lower prefix stay fixed. On the old integral limbs the real inner product is $g_{j,B}$ times ordinary Euclidean, and the actual pole map $A$ is the linear free-band contribution to the 21 filled trace values after subtracting the held prefix and fill. Put $t=\operatorname{Re}V_{D-1}$ on this band. All arithmetic maps in what follows use their original unnormalized coordinates.

The old true-kernel columns on this band consist of $F(Y+i)Y^\ell$ and its $i$-multiple for $L\le\ell\le D-22$, and the 21 original columns
\[
  H_a=20!\,i(a-i)^{21}Y^{D-21}L_a(Y+i),\qquad -21\le a\le-1 ,
\]
where $L_a$ is the original Lagrange polynomial. Here $A$ is the pole map of the real trace, not complex evaluation. Its first family vanishes at the poles; the latter gives a purely imaginary actual trace at its single marked pole. Let $b=F(Y+i)Y^{D-22}$. It has $Ab=0$ and $t(b)=1$ exactly. Keep $ib$, omit $b$, and replace each $H_a$ with $H_a-t(H_a)b$. The result is a short integral set of $2m-22$ independent columns spanning the real joint kernel of $(A,t)$. Independence follows from that of the original columns, which follows by the separate complex evaluations at the actual poles before taking the real part. This gives a full-rank **sublattice**, not an assertion that the short columns are a saturated integral basis. All coefficient row/column sums remain bounded independently of $n$, since the extra term overlaps only fixed-length coefficient blocks.

Start from the actual original record $a_0$ satisfying the intended exact terminal, old holds, and full old cap modulo $M_0$. Round from its difference to the new true real least point in that joint affine fibre using these columns with $M_0$-grid coefficients. Centered unbiased adjacent-grid choices yield one deterministic corner with squared distance to least at most
\[
  \frac{g_{j,B}M_0^2}{4}\sum_\nu\|b'_\nu\|^2
  =O(g_{j,B}mM_0^2).
\]
Choose a deterministic minimizer among the finitely many grid corners; no new random actor is supplied. This preserves the actual prefix, fill, 21 poles, exact terminal $I$ and full old raw cap on the same labelled sample and raw lattice, rather than a terminal congruence alone. Unheld limbs may change. It does not preserve unretained infinity flags or all noise laws. Under the original near-least envelope hypotheses it stays within the stated source house allowance. The already checked [same post-cut source witness](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-postcut-direct-outer-charge.md) and [one gross rough term](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-postcut-literal-rough-charge.md) refer to the unchanged named source point and calibration. They keep their imported full-roster source assumptions. We do not equate that defining cost with the fibre determinant computed next.

### Exact inherited determinant and penalty

Let $K=\ker(A)\cap\mathbb Z^{2m}$ and $K'=K\cap\ker t$. The primitive split $t(b)=1$ gives $(A,t)(\mathbb Z^{2m})=A(\mathbb Z^{2m})\times\mathbb Z$ with the original unsaturated pole image. On an old cap coset, the image is its corresponding translate and modulus multiple, not its saturation. For the unscaled primitive kernels, let
\[
   \theta_m=\|\operatorname{proj}_{\operatorname{span} K}e_t\|^2 .
\]
Then $\|b\|^{-2}\le\theta_m\le1$ and
\[
 \frac{\operatorname{covol}_{g_{j,B}I}(K')}{\operatorname{covol}_{g_{j,B}I}(K)}
   =\sqrt{\theta_m/g_{j,B}} .
\]
Indeed the height of the last split generator over $\ker t\cap\operatorname{span}K$ is $1/\sqrt{\theta_m}$ in unweighted Euclidean units. The additional squared least cost for changing the terminal to a specified value $s$ is exactly $g_{j,B}(s-t(a_*))^2/\theta_m$, where $a_*$ is the old pole-held least point. This penalty is not the measured RMS of a naturally correlated terminal, where the residual can be small.

For a reproducible computation of $\theta_m$, reverse free indices to $k=D-\ell=1,\ldots,m$ and, **only for the real Gram computation**, divide row $a$ by $(a^2+1)^D$. Put $\alpha_a=(a-i)^{-1}$, $v_a=\Re\alpha_a$. The normalized real pole Gram and the row-angle Schur complement are
\[
 S_m(a,b)=\Re\sum_{k=1}^m(\alpha_a\overline{\alpha_b})^k,\qquad
 \theta_m=\frac{\det\begin{pmatrix}S_m&v\\v^t&1\end{pmatrix}}{\det S_m}.
\]
The norm includes both real limbs at each slot; the sign on the imaginary coefficients cancels in the Gram. The increasing positive Gram tends to $S_\infty(a,b)=ab/(a^2b^2+(a-b)^2)$, so $\theta_m=1-v^tS_m^{-1}v$ increases to its limit. Exact integer elimination gives the following floors:
\[
\begin{array}{c|rrrr}
m&30&60&90&\infty\\ \hline
\lfloor10^{40}\theta_m\rfloor&
71059360&71059365&71059365&71059365 .
\end{array}
\]
To reproduce the finite integer determinants, use the integer row with real and signed imaginary coordinates of $(a+i)^k(a^2+1)^{m-k}$ for $k=1,\ldots,m$; take its Gram and the first real column for the bordering vector. Evaluate the ratio of the two integer determinants by Bareiss elimination. For the infinite matrix clear a common denominator $D_0$ of the entire augmented matrix; divide the augmented integer determinant by $D_0$ times the integer determinant of its upper block. This gives $71059360\,10^{-40}\le\theta_m<71059366\,10^{-40}$ for all $m=30n,n\ge1$. These row scalings are not available operations on the original raw cap.

## Five-hold graph: an exact obstruction beyond least lifts

Now use the **other** [original $168$-axis strict five-hold systems](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8h-cp397-distinct-stage-boundary.md#L7-L38) on the semilocal ring $R=\mathbb Z_{(2)}\cap\mathbb Z_{(7)}$. On the fixed [actual $T_w$ graph](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/research/foundations-rebuild/print/the-cost-of-prescribing-the-integral-image.tex#L1538-L1567), put $W=45w$, $t=X_3(x)$, $y=x+(t/675)W$. The four tag-group weights change from $(4,4,4,3)$ to $(4,4,4,4)$; the free part is unchanged. For exact original old parameter $x$, let $E_x$ be its six site-three tags, and take unweighted dot products on the tag list. The actual inherited squared-norm difference is
\[
 d(x,x)=\|E_x\|^2+\frac{8t}{675}\langle W,x_{\rm tags}\rangle
                         +\frac{4t^2}{675^2}\|W\|^2 .
\]
It is congruent to $t\bmod2$ in $R$; in particular no nonleast completion on this graph can preserve the original norm exactly at a primitive odd terminal. This uses all actual physical weights, not the least section. Free coordinates do not change the difference.

For $t=0$, exact norm equality forces all site-three tags zero, hence their held pin gives $a=0$ and $X=(z,s,-2s,0)$. The original tag contrast and first three group formulas then give $\langle W,x\rangle=(477/2)z$, with no choice of hidden coordinates. Against any second old-stage terminal vector $x'$ the polarized difference is $d(x,x')=(106/75)z\,X_3(x')$ on this norm-equal kernel. Hence an $R$-linear family preserving all pairwise inherited products and with nonzero terminal has at most one aggregate direction in its terminal kernel, and at most rank two in total. The same bound holds for the linear span of any set whose every pair of products is retained. On the positive plane $a=u=0$, the kernel is zero in aggregate coordinates, giving rank at most one. If the terminal is identically zero the same rank bounds follow directly from the indicated constraints. These are ranks of the **marked image**, not of the raw space of auxiliary fills.

### Sharp semilocal witnesses on the fixed graph

Order six tags at each site by lexicographic permutations beginning with that site. In that order the four groups of $W$ are
\[
 (0,285,-267,315,-297,9),\quad (0,312,-348,312,-348,-18),\quad
 (0,36,36,36,36,36),\quad (0,-29597,29102,45,45,45).
\]
With $h_0=10e_{0132}-9e_{0231}-e_{0321}$ in the tied parameter expansion and $z=-3489400459/321975$, use the two original raw vectors
\[
\begin{split}
 x_t={}&z e_{0321}-2z e_{1320}+4z e_{2310}
        -2e_{3021}-e_{3102}+e_{3120}+e_{3201}+3e_{3210}
        +((33z+81)/4)h_0,\\
 x_s={}&e_{1320}-2e_{2310}+15h_0 .
\end{split}
\]
All unspecified tags and free variables are zero. Since $z\equiv3\bmod4$ and the displayed denominator is prime to $14$, the entries are in $R$. Substitution into the literal holds and graph gives $X_t=(z,-2z,4z,2)$, $X_s=(0,1,-2,0)$, and exactly the same four named edges in both stages. Substituting into the polarized difference formula gives $d(x_t,x_t)=d(x_t,x_s)=d(x_s,x_s)=0$, checked by exact rational arithmetic on all original weighted tags. Thus the rank limits are attained; $x_t$ alone lies on the positive plane. The terminal parameter spans exactly $2R$, i.e. the tangible raw terminal read $7t$ spans $14R$; this loses one dyadic digit of the former $7R$ target.

The new basis is primitive in both **raw** embeddings: the tags $(1320,3102)$ give a unit minor, with second entry $-1$ for the first chart and $57529/675$ for the second on the terminal vector. The common edge image is a different lattice. Its columns are $(1,0,-4,0)$ and $(0,0,8z+2,z+2)$. The second column is primitive at $2$, and has common valuation exactly one at $7$, since $z\equiv5\bmod7$ and $8(z+2)-(8z+2)=14$. Thus the edge Smith factors are $(1,7)$ in this semilocal sense, even though each raw section has full rank-two caps. The separate sole terminal read loses one digit at both $2$ and $7$; it is not the edge image. The common inherited Gram on the chosen raw basis is positive definite, given by summing the original weighted coordinate products, not a renormalized common least quotient.

These are a scoped exact terminal witness and a scoped no-go plus sharp alternative on **different** charts. Neither proves the cofinal charged CP397 comparison required by j23, or permits use of a saved pole-band price as the real cost of the old five-hold graph. No Lean replay is asserted.
