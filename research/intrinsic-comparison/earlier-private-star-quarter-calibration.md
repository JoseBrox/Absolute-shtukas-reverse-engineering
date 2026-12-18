# Earlier-private borrowing calibrates the three singleton quartets of one star

**Correction (CP-190).** [The shared graph reader does not have the claimed pairings](../../checkpoints/CP-190-star-graph-reader-correction.md). Treat the combined star realization and its propagated tests below as unproved; independently verified flag gadgets and rank inequalities remain available with their stated assumptions.

**Result and boundary.** Take the three edges \(e,f,g\) incident to one bit \(v\). Use the [negative-graph earlier split construction](negative-graph-quarter-variance.md) on \(e\), with \(t=73/4000\), and the [two shared graph split directions](optimal-two-graph-defect-sector.md) \(C,D\) on \(f,g\), with common normalized defect \(d=1/3\). There is an explicit earlier-private overlap giving all three edges **four unit singleton residuals** with the old uniform distinct-label covariance \(r_0\), and every adjacent disjoint quarter pair across these three edges the required covariance \(\eta=r_0+\rho^2\). It also retains the tested mixed comparable paths against the **other** edge's split, in both directions, and keeps the earlier edge's own split signs.

This is not yet a valid full star chart: the new \(f,g\) labels do not have the required own-split fine/merged pairings with \(C,D\). In fact any later split that retains those fine pairings must now itself use the borrowed earlier-private geometry. If that split decomposes additively across the borrowed factors and the rest, its borrowed share must exceed \(1/5\) of unit residual variance. No assertion about all six edges, incomparable profile tests, or summed arithmetic price follows.

[CP-175](../../checkpoints/CP-175-star-late-split-obstruction-and-optimal-partial-fit.md) proves the fixed quartet cannot attain all four signs. [CP-181](../../checkpoints/CP-181-star-local-signs-with-rank-three-flags.md) constructs different singleton geometry and achieves four local signs for each selected split, but not the outgoing mixed comparisons.

## Old-private directions, with an actual reflected spare

Use \(R_\rho=\rho^2\), \(\ell=(1+r_0)/2,\ \lambda=1-\ell\), \(q_0=\sqrt2/(24+\sqrt2)\). Set
$$
 M=(1-t)(1-q_0)/3,\quad Q=(1-t)q_0,\quad D_0=M+t\lambda,
 \quad B=M+QD_0/(D_0+4Q).
$$
In the optimal earlier split from the negative-graph construction, write the private amplitudes as
$$
 x^2=MR_\rho/B^2,\qquad
 z^2=QD_0^2R_\rho/[B^2(D_0+4Q)^2],\qquad
 y^2=4Qz^2M/D_0^2,\qquad u^2=1-R_\rho/B.
$$
Here \(x,z,y,u\) are the coefficient on the common split score \(B_c\) of the four cross anchors, the common scalar \(G\), the appropriate old spare flag \(P_a\), and the split's private scalar fill, respectively. Thus the two earlier coordinate splits revealing \(v\), restricted to these private factors, have scores
$$
 C_0^{\rm old}=xB_c+zG+yP_1+uE_0,\qquad
 C_1^{\rm old}=-xB_c+zG+yP_0+uE_1 .
$$
All displayed score axes are unit centered, with \(B_c\) the signed sum of four opposite scores divided by two, independent of the other registers. The \(P_a\) spare flag lives on the same-bit anchor \(a\). The \(E_0,E_1\) are independent fills.

**Care with the sign of a spare.** One cannot negate a spare color and assume this negates its covariance with both of the two active singleton colors there. Instead duplicate the old anchor unchanged in two equal copies. On the first copy define a new reflected-spare flag \(P_a'\) using the first active singleton color, on the second the second color. It is genuinely opposite to the spare \(P_a\) on each copy, but has covariance \(0\) with each of the two active singleton colors after averaging (one same and one opposite). Thus in the common \(P_a,P_a'\) splitting one can read \(P_a'\) as \(-P_a\) for the earlier split scores, without treating the earlier singleton colors as simultaneously split there. This is implementable with unit opposite pairs (the three-line integral packet), and duplicating the old flags unchanged leaves their readings unchanged.

In the common scalar grid for the two displayed split scores, project the even target \(\sqrt Q\,G\) off their sum, and the odd target \(\sqrt M\,B_c\) off their difference. Call these projections \(P_e,P_o\). If \(\Delta=(y^2+u^2)/2\), their squared norms are
$$
 K_e=Q\Delta/(z^2+\Delta),\qquad
 K_o=M\Delta/(x^2+\Delta).
$$
Their mutual covariance is zero. The subtraction coefficients are
$$
 \ell_e=\sqrt Q\,z/[2(z^2+\Delta)],\qquad
 \ell_o=\sqrt M\,x/[2(x^2+\Delta)].
$$
They satisfy \(\ell_e>\ell_o>0\). In either sum \(P_e\pm P_o\) the spare coefficients are therefore negative, and are implemented as **positive** coefficients of the appropriate reflected-spare flags. Both modes pair zero with \(C_0^{\rm old},C_1^{\rm old}\). For an actual earlier singleton, its contribution in these modes comes only from its common scalar and the two active cross anchors. The reflected-spare contributions vanish by the two-copy construction, not by linearity of rank pairing across three colors. It follows that \(P_e\pm P_o\) has covariance \(K_e+K_o\) with each of the two labels of the chosen bit side, and \(K_e-K_o\) with either label of the other side. For instance the \(B_c\) coefficient of an individual earlier singleton has projection \(\pm\sqrt M\) on the cross-anchor sum: each of its two active anchors contributes one half of that amplitude. These statements are about actual two-flag pairings.

## The late quartet formulas

Let \(X\) be the normalized outside-pair convolution direction on the graph sector, so \(\langle X,C\rangle=\langle X,D\rangle=d=1/3\), \(\langle C,D\rangle=0\), and each earlier singleton's full graph contribution pairs \(\sqrt{t\ell}\) with \(X\) and zero with \(C,D\). In their common split define
$$
 W_f=\frac{\sqrt{t\ell}}{1-d^2}(X-dD),\qquad
 W_g=\frac{\sqrt{t\ell}}{1-d^2}(X-dC).
$$
The appropriate mode pairs zero with the **other** late split. These modes also pair zero with both earlier coordinate splits' graph parts: \(X\) is supported on compensation, where those graph parts vanish, while \(C,D\) are orthogonal to them by the negative-graph construction. Each \(W\) has squared norm \(G_0=t\ell/(1-d^2)\) and pairing \(G_0\) with every earlier singleton. The \(W_f,W_g\) covariance is \(G_\times=t\ell(1-2d^2)/(1-d^2)^2\).

Define
$$
 K=G_0+K_e+K_o,\qquad \gamma=\eta/K,\qquad S=\gamma^2K .
$$
For a label on \(f\) use the common component \(\gamma(W_f+P_e\pm P_o)\), with the sign chosen to align to the **opposite** earlier bit value; on \(g\) similarly use \(W_g\). Its norm squared is \(S\), and its pairing with either disjoint earlier label is exactly \(\eta\). It pairs zero with both earlier \(v\)-coordinate splits and the other late split. The cross covariance of the two late common components for opposite bit values is \(\gamma^2(G_\times+K_e-K_o)\).

Let
$$
 j=\gamma^2(G_\times+K_e-K_o)-\eta,\quad
 b=2\gamma^2K_o,\quad
 a=\ell-S-j,\quad k=1-\ell-b .
$$
Add independent correction modes as follows:
* one scalar of variance \(j\), read with opposite sign on \(f,g\);
* on each edge, a different independent pair-opposite slot of variance \(b\) for its two labels at each fixed bit value (zero on its other pair);
* a common private scalar of variance \(a\) on each late edge;
* on each late edge, four distinct opposite colors of variance \(k\), one for each label.

All four variances are positive. Total variance is \(S+j+b+a+k=1\). The same-bit within-edge covariance is \(S+j-b+a-k=r_0\). The opposite-bit one is \(S-b+j+a-k=r_0\) as well: the odd mode changes sign, rather than the pair-opposite slot contributing. The opposite late-edge groups pair by \(\gamma^2(G_\times+K_e-K_o)-j=\eta\). The other new factors do not change any tested covariance with an earlier mark or with the two specified late splits.

These computations can be implemented with primitive lattice splittings: use exact finite opposite line packets over number rings with unit slope differences for the private color factors; use the shared graph/latent sector already constructed; and use integral scalar multiplicity factors. Each needed pair can be split using the designated opposite colors. Along the reverse mixed path with one late singleton, the two earlier split frames split in its borrowed slots by the two-copy \(P_a,P_a'\) procedure; the graph modes split in the existing graph/C/D frame, and all other factors are independent. Conversely the earlier outside singleton and earlier compatible split path is unchanged. If actual Gaussian scores are desired, repeat independent full finite stages and take normalized score sums; the tested pair and indicated chain laws are Gaussian by the common splittings and CLT, with rational-grid matching at fixed depths. This does not claim the arbitrary three-color generated rank language of the new residuals is unchanged.

## Exact constants and why the late splits must now borrow too

The [exact interval checker](../../computations/check_earlier_private_star.py) uses only rational interval arithmetic. From \(3^{306}<2^{485}\), \(3^{53}>2^{84}\) take \(331/970<R_\rho<43/126\); bracket \(\sqrt2\) by \(1.4142,1.4143\) for \(q_0\). It certifies
$$
 S\in(0.24239,0.24474),\quad j\in(0.04056,0.04214),\quad
 b\in(0.11117,0.11231),\quad a\in(0.08356,0.08748),\quad k\in(0.51726,0.51840),
$$
the strict ordering of \(\ell_e,\ell_o\), and the final threshold below.

For either same-bit pair of late labels, their two opposite slots cancel in the rank convolution, and its squared norm is \(4\ell\). Its squared component in the earlier private factors is \(4s_p\), where \(s_p=\gamma^2(K_e+K_o)\in(0.17571,0.17761)\). If a later own split is independent of the borrowed earlier-private factors, its two fine pairings have sum at most \(2\sqrt{\ell-s_p}<2\rho\) by rank convolution and Cauchy. Thus borrowing for singleton labels alone **cannot** complete the calibration of this star.

More quantitatively, if a candidate own split separates additively across the borrowed earlier-private factors and everything else, and spends borrowed variance \(v\), its two required fine pairings imply
$$
 \rho\le\sqrt{s_p v}+\sqrt{(\ell-s_p)(1-v)}.
$$
The right side is increasing up to \(s_p/\ell\); the exact interval computation shows its value at \(v=1/5\) is below \(\rho\). Hence either later split fitting its fine side on this fixed singleton geometry must devote **more than 20 percent** of its unit residual variance to these old private factors, or evade the additive assumption. This is a quantitative obstruction with the singleton covariances and mixed comparable-path readings genuinely achieved, not merely a failed covariance fit.

### An independent obstruction to a scalar-sheet late split

Let \(X_f\) be the normalized convolution of the two prospective fine singleton labels on \(f\), and let \(U_g\) be either singleton on \(g\) with the **same** shared-bit value. Their actual pair covariance is
$$
 r=\langle X_f,U_g\rangle=\frac{\eta+b}{\sqrt\ell};
$$
the addend \(b=2\gamma^2K_o\) is the odd-mode difference between same and opposite late bit values. This follows directly from their common split on the shared axes and the independent private slots (half-convolution on \(f\) cancels both opposite-color corrections).

A future unit \(C_f\) must have \(\langle C_f,X_f\rangle\ge\rho/\sqrt\ell\) by its two fine pairings and the convolution inequality. The mixed comparable law requires \(\langle C_f,U_g\rangle=0\). If the three flags \(C_f,X_f,U_g\) co-split, actual scalar Bessel would force
$$
 \rho^2+(\eta+b)^2\le\ell,
$$
which the exact interval checker disproves. In particular this forbids an additive split whose shared part is a scalar score on the common rank grid of the displayed shared components, even if arbitrary new borrowing from \(g\)'s private factors is allowed: \(X_f\) is constant on those factors, \(U_g\) on \(f\)'s private factors, and each remaining two-flag pair splits. The physical mixed chain does not itself require this three-flag splitting; this is a restriction on that proposed completion.

Equivalently, in the actual compatible pair grid of \(X_f,U_g\) set
$$
 Z=(X_f-rU_g)/\sqrt{1-r^2}.
$$
Then \(X_f=(rU_g)*(\sqrt{1-r^2}Z)\) as a genuine compatible convolution. A successful late split necessarily has positive superadditivity defect
$$
 \langle C_f,X_f\rangle-r\langle C_f,U_g\rangle
       -\sqrt{1-r^2}\langle C_f,Z\rangle
 \ \ge\ \frac{\rho}{\sqrt\ell}-\sqrt{1-r^2}>0 .
$$
Numerically the required lower bound is about \(0.0118\). This is a precise local target for noncommuting graph mixing, not an assumption of a scalar Gram matrix for the unbuilt split.

### Even arbitrary noncommuting flags within individual factors do not suffice

There is a separate failure test for a split that is additive across the displayed score factors, even if its component on each single factor is an arbitrary noncommuting flag and it imposes no mixed tests. Let \(f,m\) be its mean fine and mean merged singleton pairings. In the common axes of the late labels, the half-difference of the two bit-group scores is \(\gamma P_o\), of squared norm \(b/2\). More explicitly, on the graph, shared sign scalar, and common private fills the two groups have identical scores and the signed contrast cancels. For a cross or filler axis where the two coefficients use opposite score directions, the difference is bounded by the sum of the two covariance magnitudes (twice the corresponding odd coefficient times the split norm). For a reflected-spare axis both amplitudes refer to the same flag, so linearity under nonnegative scalar multiplication gives the same odd-coefficient bound. Cauchy over these independent axes bounds their total contribution to \((f-m)/2\) by \(\sqrt{b/2}\) times their split norm.

On the two group-opposite slots and the four-opposite slot the fine-pair convolution is zero, so its aggregate covariance is nonpositive. The merged pairings in these slots are bounded below by the ordinary two-flag Cauchy bound, with total per-label variance \(b+k\) (the other group's slot is inactive). Their total contribution to \((f-m)/2\) is therefore at most \(\sqrt{b+k}/2\) times the split norm there. A last Cauchy–Schwarz across the common and opposite slots gives
$$
 \frac{f-m}{2}\le
       \sqrt{b/2+(b+k)/4}=\sqrt{b/2+(1-\ell)/4}<\rho .
$$
The exact brackets in the checker give an upper bound below \(0.463\), whereas \(\rho>0.584\). This excludes a genuinely noncommuting split **inside each separate factor**, not just one scalar on their common grid. A successful late split on this fixed four-label geometry must mix different factors nonadditively; mixing scores on a single factor is insufficient.

### Decisive failure for the fixed quartet, even allowing arbitrary new split flags

In the constructed geometry let \(X_f\) again be unit normalized convolution of the prospective two fine singleton flags on \(f\). For **either** merged singleton \(Y\) on that edge the actual rank covariance is
$$
 \langle X_f,Y\rangle=\frac{\ell-b}{\sqrt\ell}>0.
$$
Indeed the two opposite corrections on the fine pair cancel, so its half-convolution is the fine common score plus the common private scalar. Against the other bit group it shares all common axes except that the odd term reverses, reducing its covariance by \(b\). The late corrections on distinct/private factors do not contribute. This pair covariance is not determined merely by the six U/U covariances; it uses the given singleton geometry.

Suppose a unit split \(C\) fit the fine and merged signs. Then \(\langle X_f,C\rangle\ge A=\rho/\sqrt\ell\) by the two fine pairings, and \(\langle C,Y\rangle=-\rho\). For any \(h\ge0\), use an actual two-flag splitting of \(X_f,C\) to express
\(hC=X_f*(hC-X_f)\).
Rank convolution superadditivity and two-flag Cauchy–Schwarz give
$$
 \langle X_f,Y\rangle
 \le -h\rho+\sqrt{1+h^2-2hA}.
$$
No simultaneous splitting with \(Y\) is assumed. For \(h=1\) this upper bound is negative by the exact brackets above. Optimizing instead gives
$$
 \langle X_f,Y\rangle
 \le -A\rho+\sqrt{(1-A^2)(1-\rho^2)}\approx-0.332,
$$
attained in the numerical optimization at \(h=A+\rho\sqrt{(1-A^2)/(1-\rho^2)}\). This is a sharp pairwise bound in a Hilbert plane. It contradicts the actual positive value, about \(0.425\). Thus **no own late split at all** can fit the local signs of this fixed singleton star, even by arbitrary nonadditive or non-state-decomposable mixing. The previous borrowed-variance and scalar-sheet bounds describe more restricted necessary interactions; this decisive test shows that a genuine completion must also change the late singleton geometry (not just its split frames) while retaining the fitted pair comparisons.

## A reweighted borrowing variant survives this particular lower-bound test

The positive star above used the minimum-norm common borrower \(\gamma(W_f+P_e\pm P_o)\). Instead, write the even common direction \(W_f+P_e\) and the odd direction \(\pm P_o\) with different amplitudes
$$
 \beta=\frac72,\qquad
 \alpha=\frac{\eta-\beta K_o}{G_0+K_e}.
$$
This leaves the old disjoint pairings at exactly \(\eta\), and leaves their zero mixed pairings unchanged, since the two directions satisfy those zero constraints separately. The analogous choice is made on \(g\). Put
$$
 S_0=\alpha^2(G_0+K_e)+\beta^2K_o,\qquad
 J_0=\alpha^2(G_\times+K_e)-\beta^2K_o-\eta,
 \qquad b'=2\beta^2K_o.
$$
Choose the \(f,g\) common correction scalar with variance \(|J_0|\) and relative sign \(-\operatorname{sgn}(J_0)\), then use the same opposite-group and private-filler construction with the resulting \(b'\) and \(S_0+|J_0|\). The exact interval checker gives all required filler variances positive, hence all the star's singleton and mixed-pair conclusions still hold.

For a new, arbitrary independent private correction on either late edge, the previous convolution argument would give the lower bound
$$
 \frac{c-\sqrt{(\ell-S')(1-S')}}{\sqrt\ell},
 \qquad S'=S_0+|J_0|,\quad c=S'-b'.
$$
In this variant that bound is about \(-0.355\), **below** the required upper threshold about \(-0.333\) from the fine/merged sign test. Thus the particular independent-correction obstruction proved above for the minimum-norm common geometry does **not** settle the reweighted geometry. The displayed simple opposite corrections still fail; a successful new correction must supply very negative rank pairing of its fine convolution with the merged inputs. This is a surviving necessary-condition test, not an existence assertion for that missing correction.
