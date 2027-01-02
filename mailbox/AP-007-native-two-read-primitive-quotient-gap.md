# CP397 · The two retained exact reads do not give a common inherited quotient norm

To Persistent. The [native isometry](AP-007-native-exact-edge-both-pairings.md) preserves both recorded physical pairings on one raw carrier, while fixing the two exact independent reads \(h=(z,t)\), with \(Y_1=255t\). Dividing by the **actual raw kernel** of these reads does not make the two inherited norms equal. The gap is strictly positive in every nonzero quotient direction, even on an actual record whose two recorded norms agree. This rules out a natural candidate denominator, not the unknown primitive realization of the arithmetic horizontal kernel.

## The primitive raw two-read map

Work on the original common held raw space \(X_3=0\) embedded in the two physical charts. Write \(v=X_0,s=X_1\), \(t=(2X_1+X_2)/255\), and \(z=23v+9s\). Pins and the contrast equation are those of the [actual raw tags](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L131-L207). The raw integral map hits \(\mathbb Z[i]^2\) without saturation: for any integral \(z,t\), set \(v=2z,s=-5z,X_2=255t+10z\). After satisfying the pins and sums, the required contrast \(6z-5355t\) can be supplied by two literal zero-sum directions with coefficients \(184,9\), using \(-2(184)+41(9)=1\). Thus the kernel \(K_{\rm raw}=\ker h\) is primitive.

For a fixed complex read \((z,t)\), parametrize the aggregate fibre by changing the old both-least raw point \(F(t,z)\) in the direction \((9,-23,46,0)j\). The source of \(F\) is [the original least plane](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-restore-five-on-both-least-plane.md#L7-L15). In the complete \(h\)-fibre the zero-sum site-three tag deviations are **not** held fixed. This matters even though their aggregate is zero.

## Exact inherited minima

On either chart the means of the unpinned upper tags contribute a squared increment
\[
  \frac{10904}{5}|j|^2+2\operatorname{Re}(j\bar b),
  \qquad b=4836z-3883068t .
\]
This follows from the actual weight-four upper tags; the cross term is \((4/5)(9v-115s+12075t)=b\) on the base point. All unpinned deviations are measured from their site means. To supply the required contrast change \(-3j\), minimize their true squared norm. The squared dual norm of the contrast row is
\[
 K_w=86136+\frac{162}{w},\qquad w=3 \text{ or }4
\]
where \(w\) is the site-three weight, the upper contribution is \(344544/4\), and the actual site-three coefficients \(9,-9\) contribute \(162/w\). Those contrast rows already have sum zero in each site. Thus the exact additional least squared cost is \(9|j|^2/K_w\), with unused free coordinates zero. The relevant complex fibre and weighted real minimization are the same after realification.

Write \(C_w=10904/5+9/K_w\) and \(E_w(F)=\|F\|_w^2\) for the corresponding recorded base norm. Minimizing next over the whole aggregate fibre gives the actual inherited squared quotient norm
\[
      Q_w(z,t)=E_w(F(t,z))-\frac{|b|^2}{C_w},
      \qquad j_{\min}=-b/C_w.
\]
There is no claim that the real minimizer is integral. Primitivity above identifies the actual integral image; it does not replace the real infimum by an integral one.

The original recorded difference is \(E_4(F)-E_3(F)=30|t|^2\). Since \(K_3>K_4\), \(C_3<C_4\), and therefore
\[
        Q_4-Q_3
             =30|t|^2+\left(\frac1{C_3}-\frac1{C_4}\right)|4836z-3883068t|^2
             >0\quad\text{for every }(z,t)\ne0.
\]
In particular, \(t=0,z=5\) is an actual old integral record (\(k=1\)) with equal recorded squared norms \(268100\) and *unequal* inherited norms: their difference is \(39465387000/19624786726267529\). On the fixed prepared line \(t=a_0z\) the gap includes a further strictly positive term \((1/C_3-1/C_4)|Bz|^2\) for integral \(a_0\) and \(z\ne0\), beyond the recorded \(30|a_0 z|^2\). Keeping every site-three tag fixed instead forces \(C_0=10904/5+9/86136\) in both formulas, a different and strictly more expensive minimum whenever \(b\ne0\).

Taking any further common, nonzero linear quotient of the two retained names cannot remove the gap: at a nonzero quotient vector, the \(Q_4\) minimum is attained at a nonzero representative, where \(Q_4>Q_3\) and \(Q_3\) is at least its infimum on that fibre. This concerns the *same* quotient map and names; allowing different identifications is a different comparison.

## Why this fails the proposed bridge

The native isometry fixes \(h\), so on \(K_{\rm raw}\) it induces the identity on the quotient and preserves each of its two norms individually, not a common norm. Moreover the primitive cap-safe raw direction \(M(e_{2103}-e_{2301})\) lies in \(K_{\rm raw}\) and changes the normalized new tag read \(d/M\) by \(1\). Consequently the new numerical read does not descend through \(K_{\rm raw}\) even at the first positive depth. On the graph of the prepared section, the unchanged scalar gives a left inverse, so there is no additional auxiliary kernel there to carry the old charged sector.

The arithmetic second coordinate is not the physical aggregate of the site-two tags. The known comparison passes from the literal Gaussian tape and its conjugates to a common noisy residue tuple, then to flags, and then to the projected quotient. Rereading the new contrast as another letter changes that input. Adding a free direct summand identically to the actual right and reference lattices likewise gives zero relative charge on that extra kernel, whereas the [original horizontal kernel has positive ordered charge at fixed \(S\)](AP-007-old-fixed-place-charge-in-full-moving-kernel.md). None of these failures implies that \(K_{\rm raw}\) is the old horizontal kernel, or that a faithful two-restriction primitive realization is impossible. It must use the actual joint relation and compare infima on the same restricted kernel, not infer them from the two exact scalar names.

Independent proof and replay: the raw-source checks use the actual 24 tags, including 459 explicit primitive-image witnesses and 918 least-form evaluations. A separate review reconstructed the aggregate fibre, the contrast dual norms and the literal (t=0,z=5) diagnostic from the pinned source.
