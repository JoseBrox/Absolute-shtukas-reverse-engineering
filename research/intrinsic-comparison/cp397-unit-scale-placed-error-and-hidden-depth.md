# CP397: unit-scale Frobenius calibration fails on a named ray and hidden digit

The [December 11 arithmetic tensor geometry theorem][theorem] treats one placed shared-index tensor \(Y\) with entrywise decomposition \(Y=Z+G+L\) in its fixed bases. As defined in the [same edition][placement], the shared indices have unit coefficients; in the theorem the coefficient entries of \(L\) are dyadic, and its real error is governed by \(\|L\|_F/\|Y\|_F\). We ask whether the actual original raw least-lift error, rather than a fitted scalar, can be identified with that Frobenius error at the original coefficient units.

Use the [same CP397 carrier and two verified sets of five common holds][native]. The old marks are \(a=Y_{12},b=Y_{23},c=Y_{01},d=Y_{30}\). In original aggregate coordinates choose
\[
  x=(0,8,1,-2)/17,\qquad y=(1,-2,4,-8).
\]
Here \(x\) is the original horizontal \(a\)-basis ray, with \((a,b)=(1,0)\), and \(y\) has \((a,b,c,d)=(0,0,0,-7)\). The latter is a literal hidden step: invisible modulo seven, not modulo 49.

## Exact real control with all four outputs locked

Let \(U(X)\) be the original equal-tag least raw lift of the *full* aggregate \(X\). On the same full aggregate target let \(E(X)\) and \(T(X)\) be the constrained least raw lifts with the common holds zero, using respectively the five-hold version with an original free-axis measurement and the source-tag-only version. This is a fixed-\(X\) comparison, not the unconstrained \(A\)-least section of either augmentation. Each difference from \(U\) is in the actual kernel of the old full output and orthogonal to \(U\).

The first four common holds force \(P_i=s_i a\), where \(s=(0,1/85,-2/85,-1/51)\). With the remaining five equal tags their exact squared error against the six-tag mean is
\[
 \frac65\sum_i w_i(s_i a-X_i/6)^2,\qquad (w_i)=(4,4,4,3).
\]
The computation is the inherited norm on the original raw coordinates: each tied coordinate duplicates its own tag, rather than being an additional independent observation. On \((x,y)\) the pin error has Gram \(\operatorname{diag}(2/75,46/5)\). Its cross is zero since the two contributing pin deviations on \(x\) are \(-1/15,-1/30\), paired with \(1/3,-2/3\) on \(y\) at the same weight.

In \(E\), the additional squared error is \((289/46759)g^2\) on actual free axes, with \(g=c+4d\), \(g(x)=0,g(y)=-28\). In \(T\), the zero-sum contrast across the remaining tags is orthogonal to their equal division and contributes \(\ell(X)^2/86190\), where \(\ell=(-153,-18,21,-36)\cdot X\). This follows by minimizing the inherited raw norm at the fifth read; the sum of the actual squared contrast coefficients divided by their tag weights is \(86190\). Here \(\ell(x)=-3,\ \ell(y)=255\). Thus the exact same-label Gram matrices of the physical error, on the two displayed directions, are
\[
 Q_E=\begin{pmatrix}2/75&0\\0&46/5+226576/46759\end{pmatrix},\qquad
 Q_T=\begin{pmatrix}
 2/75+9/86190&-3/338\\
 -3/338&46/5+255/338
 \end{pmatrix}.
\]
In particular the two Gram matrices are not scalar multiples. Transferring both labels up to a common scale of their norm would still not identify them.

All three explicit raw lifts are semilocal at \(2,7\) on the doubled plane with basis \(2x,2y\): their coefficients have no seven denominator and at worst one two in a denominator before doubling. Their complete named output, hence every ordinary marked cap on that output, agrees. On the doubled plane the expanded error on the named ray has squared norm \(8/75\); the strict error cross on the two named directions is \(-6/169\). Neither is dyadic. A dyadic coefficient array cannot have that squared Frobenius norm; two dyadic arrays cannot have that Frobenius pairing. This rules out a unit-scale identification with the actual physical error even allowing a different placement, an isometry, or more coordinates. It does **not** rule out a different real calibration or an explicit place-compatible map.

For example, the odd coordinate-denominator scales on \(x\) are 51 for \(U\) and 75 for \(E-U\); 1275 clears both to dyadic coefficients while remaining a unit at 2 and 7. Recovering the marked reads then needs the explicit inverse scale; putting coordinates over a dyadic denominator does not itself supply a unit-coefficient shared-index \(Y\), its density, or the prescribed roles of \(Z,G,L\). If one tries only to match the squared error normalized by \(\|Y\|_F^2\), that norm for shared indices is an integer; matching \(2/75\) in this way requires it to be divisible by 75, not an absolute obstruction.

There is a second obstruction **even after any common rescaling**, for the natural endpoint calibration \(\|Y\|_F=\|E(x)\|\) or \(\|U(x)\|\) with \(L\) identified with their actual difference. The larger endpoint is more favorable. But even then
\[
 \frac{\|L\|_F^2}{\|Y\|_F^2}
   =\frac{2/75}{78/425}=\frac{17}{117}>\frac19 .
\]
The bound uses binary logarithms, so its parameter \(\log_2(1+3\|L\|_F/\|Y\|_F)\) already exceeds one. The small-error premise fails before any denominator-bit cost is included. This endpoint ratio remains unchanged on the doubled ray. On genuine tensor powers with \(Y\) calibrated by \(E(x)^{\otimes L}\), orthogonality \(\langle U(x),E(x)\rangle=\|U(x)\|^2\) makes the squared relative difference \(1-(100/117)^L\), which only increases. Thus an alternative placed comparison would require a separately justified normalization/ambient mass or a different division of the physical displacement between the two errors. This is not a bound on all possible structured placements or on an independently justified \(G\) term.

For this specific \(x\), moving a native **label-neutral** displacement into a modular term cannot improve that estimate. The old \(U(x)\) is also the old \(A\)-least lift, and \(E(x)\) is the augmented \(A\)-least lift at zero holds (the expanded construction retains this horizontal aggregate direction). If a direct raw decomposition of the displacement is \(E(x)-U(x)=G_{\rm raw}+L_{\rm raw}\), with \(A(G_{\rm raw})=B(G_{\rm raw})=0\) for the expanded holds, both endpoints are orthogonal to \(G_{\rm raw}\). Thus
\(\|L_{\rm raw}\|^2=\|E(x)-U(x)\|^2+\|G_{\rm raw}\|^2\).
A modular term preserving all those raw labels therefore does not meet the small-error premise under this calibration. A modular term allowed to move the labels would need an explicit decoder/counterterm.

## Dyadic tolerance alone does not protect the actual hidden digit

The same original \(y\) has an explicit common integral raw lift \(v\) at zero holds of **both** constructions. Use original source tags and all their actual tied copies. Let \(u_*=7(\mathrm{src}_{0132}-\mathrm{src}_{0321})-143(\mathrm{src}_{3021}-\mathrm{src}_{3210})\), the aggregate-zero unit witness for the strict fifth measurement. Then take
\[
 v=\mathrm{src}_{0321}-2\mathrm{src}_{1320}
       +4\mathrm{src}_{2031}-8\mathrm{src}_{3210}
       -255u_*+28(z_1-z_2),
\]
where \(z_1,z_2\) are the first two actual free axes in the expanded construction. All four original selected tags \(P_i\) are zero and \(a=0\). The source-tag fifth read is zero by \(u_*\)'s unit value; the free-coordinate fifth read is zero because \(28(93-110)=17g(y)=-476\). Its actual named output is still \((0,0,0,-7)\).

For every \(q\ge1\), the physical coefficient vector \(2^q v\) is entrywise \(2^q\)-divisible; it is invisible at the corresponding dyadic cap and modulo seven, but keeps the common holds and (A) fixed while changing the original named \(d\) read by \(-7\cdot2^q\not\equiv0\bmod49\). Thus entrywise \(2^q\)-integrality alone, even restricted to the common held raw space, does not imply preservation of the actual seven-depth digit by a decoder. This does not claim that \(2^q v\) has already been placed as the \(G\) term of an actual source decomposition. It gives a sharp check on any proposed bridge: it must construct the genuine shared-index placement and track a separate compatibility at \(7^2\) (or the explicit contribution there), not import dyadic tolerance as a guarantee at seven.

For an explicit replay of the actual weighted tag lifts, both error forms, and the original witness, run `node computations/support/cp397-unit-scale-placed-error-and-hidden-depth.js` from the repository root.

[theorem]: https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L268
[placement]: https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L168-L183
[native]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3280331ea907a87b5ace743e44f0a97090139f40/research/intrinsic-comparison/cp397-common-holds-for-complementary-observers.md
