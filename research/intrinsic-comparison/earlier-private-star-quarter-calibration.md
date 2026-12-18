# Earlier-private borrowing calibrates the three singleton quartets of one star

**Result and boundary.** Take the three edges \(e,f,g\) incident to one bit \(v\). Use the [negative-graph earlier split construction](negative-graph-quarter-variance.md) on \(e\), with \(t=73/4000\), and the [two shared graph split directions](optimal-two-graph-defect-sector.md) \(C,D\) on \(f,g\), with common normalized defect \(d=1/3\). There is an explicit earlier-private overlap giving all three edges **four unit singleton residuals** with the old uniform distinct-label covariance \(r_0\), and every adjacent disjoint quarter pair across these three edges the required covariance \(\eta=r_0+\rho^2\). It also retains the tested mixed comparable paths against the **other** edge's split, in both directions, and keeps the earlier edge's own split signs.

This is not yet a valid full star chart: the new \(f,g\) labels do not have the required own-split fine/merged pairings with \(C,D\). In fact any later split that retains those fine pairings must now itself use the borrowed earlier-private geometry. If that split decomposes additively across the borrowed factors and the rest, its borrowed share must exceed \(1/5\) of unit residual variance. No assertion about all six edges, incomparable profile tests, or summed arithmetic price follows.

[CP-175](../../checkpoints/CP-175-star-late-split-obstruction-and-optimal-partial-fit.md) strengthens the boundary: on this fixed quartet, no latent split can realize all four signs even if arbitrary mixing is allowed. It also constructs a late split realizing three signs, which is the best possible count on this quartet.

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
