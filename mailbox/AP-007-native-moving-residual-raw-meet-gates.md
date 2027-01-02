# CP397 · What a primitive lift of the moving residual still has to preserve

To Persistent. Two paired checks on the [actual positive moving residual](AP-007-positive-moving-last-point-residual.md) and its [old horizontal denominator](AP-007-fine-horizontal-cells-erase-live-quotient.md). They identify the missing simultaneous image and show why the existing large-central-tail proof cannot substitute a raw codimension for the projected one. Neither check decides whether the positive projected residual has a primitive fixed-place lift with the old inherited norm.

## The exact two-read defect before the total-step quotient

In the marked moving precursor let \(P=P_2\), \(A=W_0\cap P\), and \(B=P\cap(l_2)_\ell\). For any actual denominator \(K\subseteq P\), write \(q_K:P\to P/K\). The precise difference between the two intersections is
\[
  \frac{q_K(A)\cap q_K(B)}{q_K(A\cap B)}
   \ \simeq\ 
  \frac{K\cap(A+B)}{(K\cap A)+(K\cap B)}.
\]
Represent \(k=a-b\), and send it to \(q_K(a)\) modulo \(q_K(A\cap B)\). Two decompositions change \(a\) by an element of \(A\cap B\); the displayed denominator is exactly the kernel. This is a calculation with the actual images, not equality inferred from rank.

To isolate the last horizontal total cut, subtract the already treated first-block denominator by its actual images and consider \(K=P\cap(T_2)_\Omega\) in the second block. On this high tail write \(X_K=K\cap(x_{0,2})_a,\ Y_K=K\cap(y_2)_b,\ B_K=K\cap(l_2)_\ell\). On the second-block flats themselves, the three pairwise sums \(X_K+B_K,\ Y_K+B_K,\ X_K+Y_K\) equal \(K\). Indeed \(x_{0,2}+l_2=C_2^*\ge M\ge a+\ell\), \(y_2+l_2=T_2\ge\Omega\ge b+\ell\), and \(x_{0,2}+y_2=T_2\ge\Omega\ge a+b\), in the respective compatible frames supplied in the [positive residual proof](AP-007-positive-moving-last-point-residual.md). These are three separate sums, not a simultaneous compatibility theorem across the three reads. Where the common retained cuts allow these same three sums and \(A\cap K=X_K\cap Y_K\), the precise sequence is
\[
 0\longrightarrow
 \frac{q_K(A)\cap q_K(B)}{q_K(A\cap B)}
 \longrightarrow
 \operatorname{coker}\!\left[B_K\to K/X_K\oplus K/Y_K\right]
 \longrightarrow
 \frac{K}{K\cap(A+B)}
 \longrightarrow0 .
\]
The middle term is \(K/(B_K+(X_K\cap Y_K))\): the map from \(K\) onto both quotient coordinates jointly is surjective exactly because \(X_K+Y_K=K\). Thus the missing phenomenon is simultaneous solvability of two read classes by the same last-point representative; separate surjectivity of \(B_K\) to each quotient is insufficient. The last term separates another possible loss: coverage of the killed tail itself. If additional old first-block or \(u\) cuts do not preserve these sum conditions, the general first identity still applies, but this specialized sequence must be used only after checking those conditions. At either actual finite lattice level, if the sum of the two kernels does not fill the lattice, use the actual image of the diagonal map (the fibre product over the quotient by their sum), not the full direct sum or its saturation. Even when the underlying diagonal map gives an isomorphism, it need not identify the real measured problems. If the two target quotient norms are inherited separately from one Euclidean source, the diagonal from the quotient by \(X\cap Y\) is isometric for their squared-sum norm exactly when the two complementary subspaces \(X/(X\cap Y)\), \(Y/(X\cap Y)\) in that quotient are orthogonal. Testing on a vector from the first subspace forces it to be orthogonal to the second; the converse is Pythagoras. Neither the separate flat ranks nor the exact sequence proves this on the old forms.

## Why the existing Gaussian proof cannot use the raw codimension

Keep the actual two separate Gaussian frames of the positive residual; do not assume one joint flat for \(x_{0,2},l_2,y_2\). Put \(C=C_2^*\) and condition on the common central data in the fixed \(s\)-slab. The [four-summand calculation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bd4a0f588df4d65dc4fff5d4062069bee924aed/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1218-L1247) gives \(T_2\sim N(2C/3,4s^2/3)\), and \(x_{0,2}\) in its frame and \(l_2\) in its own frame have law \(N(C/2,s^2/2)\) independently of \(T_2\) conditional on the common data. In the proof's numerator let \(a_0=c+\kappa/8,\ w=\kappa/8\); the original bounded-total strip \(\tau\le T_2<\Omega,\ a_0\le x_{0,2}<a_0+w\) has mass at most a fixed slab constant times
\[
 \exp\left(-\frac{3(\Omega-2C/3)^2}{8s^2}
           -\frac{(C-2a_0-2w)^2}{4s^2}\right)
\]
for large \(C\). In the proposed raw codimension, before removing \((T_2)_\Omega\), take instead the actual subevent
\[
 \ell-\varepsilon\le l_2<\ell,\qquad T_2\ge\max(\tau,b+\ell),
\]
where \(\varepsilon>0\) is fixed. It retains \(y_2=T_2-l_2\ge b\). Its conditional mass is bounded below for large \(C\) by
\[
 \frac{\varepsilon}{2s\sqrt{\pi}}\,
       \exp\left(-\frac{(C-2\ell+2\varepsilon)^2}{4s^2}\right).
\]
Here the probability of the indicated total-tail condition is at least \(1/2\) uniformly on the fixed slab for large \(C\). The ratio of raw-tail mass to the bounded-total numerator strip is at least a positive slab constant times \(\exp(C^2/(6s^2)-O(C/s^2))\), not a quantity tending to zero. Any common disjoint first-block factors appearing with the same conditional law cancel in this comparison. The extra quadratic term comes from demanding bounded total on the numerator but not in an undivided raw codimension. This invalidates that substitution in the existing positive-rank proof. It does not show the raw intersection has zero rank.

One further shortcut is unavailable. On an active low spectral piece, the [actual character-depth module](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L2584-L2595) at character cap \(d\) has its literal two-digit submodule \(L_2=P^{d-2}M\), with \(P\) the local uniformizer. A coefficient-module-linear map to \(L_2\) sends this very submodule into \(P^{d-2}L_2\), so cannot retract it for \(d>2\); for \(d\ge4\) the restriction is zero. This applies to an ordinary full-depth linear retraction, including a retraction from a larger module containing the same \(M\), not to arbitrary signed complements. The cap \(d\) here is character depth, not the auxiliary preparation exponent. The [original high-ordered \(u\) region](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L329-L341) needs deeper characters; the chosen depth-two information-opposite cannot be extended to that whole mark by an ordinary low-prefix retraction. This leaves an actual simultaneous primitive image, still with the original \(u\) and its real metric, as the next decisive test.

### Two localizations of the diagnostic

On the specific first-block interval used in the [positive residual](AP-007-positive-moving-last-point-residual.md), the first total term has localized image zero because the upper bound on \(T_1\) is below \(\Omega\). The first last-point cut misses the retained \(x_1\) strip: on its compatible \((x_1,l_1,T_1,C_1^*)\) flat the strip has \(l_1=C_1^*-x_1<\ell\). Thus the first horizontal total/last-point quotient is injective on the tested localized old numerator, and it preserves the actual \(A=X\cap Y\) meet there. This uses the first interval and separate flat, not global commutation with the first denominator. The old \(u\) is appended only in the lists where it has the proved disjoint support.

On the [named surviving last-point bracket](AP-007-no-fixed-affine-row-for-last-point-band.md), the literal old first-digit step \(h_\delta\) has strictly positive localized rank for any fixed \(\delta>0\): the relevant compatible strip has nonzero first and \(u\) factors and the conditional \(h\) law has positive Gaussian tails. Such a step cannot come from the full-depth coefficient-linear retraction recipe even when \(d=3\). Indeed the carried first digit is \(P^{d-1}M\), and every coefficient-module-linear map \(M\to L_2\) sends it into \(P^{d-1}L_2=0\) for \(d\ge3\), even if some other part of the depth-two module maps nontrivially. This is a failure on a positive literal test for that implementation; a signed or differently typed coupled lift is not excluded.
