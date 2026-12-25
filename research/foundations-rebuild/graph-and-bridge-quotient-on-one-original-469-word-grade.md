# Graph and bridge quotients on one original 469-row grade

**AP27CW companion.**

**Abstract.** On one actual doubly admitted suffix, two literal names of the original 469-row comparison lift the same output through one ordinary grade. The two connecting rows have a nonzero cross term in the metric induced from the unchanged counted physical coordinates, so independent elimination by their original lengths gives the wrong quotient volume. The separate image intersection and the reduced ordinary equality graph have the same output at every prime and depth, although fresh equality has an extra witness digit at \(7\). The real formula is for the designated physical rows and this fixed inherited quotient, not an arbitrary W metric or a minimization over other original words.

## 1. Same actual overlap and same literal deterministic quotient

Use [AP-007.21c §§1–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-reading-on-the-original-word-powers.md) and [AP-007.21d §1, formula (1)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/one-determinant-for-the-marked-readings-and-signed-triples.md) on the original CHAIN45 row \(X=\mathbb Z^{469}\), with the pointed unit counting basis of AP-007.21b §1, and its counting suffix. No metric is assigned to the auxiliary Smith coordinates. At each finite score length, fix a suffix omega in the intersection of the actual AP21c receiver-0 cut on \(E=e_{132}\) and receiver-3 cut on \(H=e_{319}\), at central threshold zero. This is a genuine overlap on the same word coordinates. To see it already over the integers at finite length, choose the second letter in the first physical pair to be an old reader outside both receivers; then put n equal-letter pairs of receiver 0 and n equal-letter pairs of receiver 3 among the remaining pairs, and pad with old-reader pairs. These choices give both original sums +sigma sqrt(n) on that same suffix. The prescribed L allows them, and no supplemental suffix element is used. At central thresholds the simultaneous-active suffix count, divided by the full suffix count, tends to \(1/4\) by AP21c §2; no identification of these scores with W’s signed paths is made.

Use the displayed deterministic presentation in [AP-007.21a §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/reading-the-joint-price-on-the-original-probe-modulo-four.md) in its \(0<\text{height}\le1\) window. First pay the actual \(v_i=d_i f_i\) for every \(i\) except \(0,1,303\), but temporarily retain the two named additional connecting rows \(B=e_{112}\) and \(L=e_{128}\) as columns. On the finite fixed suffix the retained quotient has free part a three-dimensional lattice \(S\) with named auxiliary quotient directions \(x=f_0,\ x'=f_1,\ z=f_{303}\), and the actual untouched spectator torsion from the paid nonunit axes. All four columns B,L,E,H have no spectator component in this quotient: AP21a (1) shows each unlisted nonzero coordinate is on a paid unit; the only additional nonunit coordinate \(y=f_{302}\) has payment \(7\), and its two coefficients \(b,d\) on \(L,H\) are divisible by \(7\). These facts eliminate those contributions integrally and on every finite reduction, without resetting their geometric norms. The four named free components are
\[
 b_0=(-1,-1,0),\quad \ell_0=(0,-1,a),\quad e_0=(-1,0,0),\quad h_0=(0,0,c),
\]
where \(a,c\) are exactly AP21a (1)–(2) and \(\gcd(a,c)=7\). Do not pay \(v_0,v_1\) in this comparison: that later literal raw probe in AP21a §2 is a different (torsion) grade whose real quotient is zero. In the present grade the matrix with columns \(b_0,\ell_0,z\) has determinant +1. Thus the literal simultaneous pay is a primitive plane; the old spectator torsion remains separate at every p,h. Its surviving free line has generator \(z\) and evaluation \(\omega_0=(-a,a,1)\) on the free basis; \(E,H\) map to \(az,cz\) on the same target. Adding B and L independently would not change the ordinary basis indices, but the separate norms would not give the true real quotient.

## 2. Simultaneous physical quotient versus independent connecting rows

Write eta_i for the actual integral dual column to f_i in the original counted physical coordinates. The real metric on \(S\) inherited by quotient is \(D^{-1}\), where \(D\) is the Gram of \((\eta_0,\eta_1,\eta_{303})\) in the original unit basis, not the identity in the \(f_i\) basis. Indeed the full quotient-to-free coordinates are exactly those three independent linear forms, and the least counted physical lift of a coordinate w is their adjoint multiplied by \(D^{-1}w\). The three eta's here are explicitly extracted from CHAIN45's actual named dyadic and signed return vectors, with full checks \(f_j\eta_i=\delta_{ji}\) for all 469 rows. AP21a’s named support gives \(D_{11}=6,D_{12}=1,D_{22}=4\). Let the remaining entries be u,v,w and put
\[
D=\begin{pmatrix}6&1&u\\1&4&v\\u&v&w\end{pmatrix},
\quad \Delta=\|{-a\eta_0+a\eta_1+\eta_{303}}\|^2
=8a^2+2a(v-u)+w.
\]
The exact extraction gives \(u=0\) and \(v=-a\); moreover \(w=\|\eta_{303}\|^2\ge a^2+c^2>a^2\), because the two distinct original rows 128 and 319 of \(\eta_{303}\) are \(a\) and \(c\). Thus \(\Delta=w+6a^2\), \(\det D=23w-6a^2\), and the bridge Gram is the exact matrix
\[
 \frac1{23w-6a^2}
 \begin{pmatrix}8w-a^2&5(w-a^2)\\5(w-a^2)&6w+11a^2\end{pmatrix}.
\]
The cross term is strictly positive in this prescribed basis. The checker extracts the actual integers from the pinned original rows and prints their exact digest for reproducibility; \(w\) is not a fitted parameter.

In particular the primitive \(z\)-generator after both literal connecting rows has physical norm \(1/\sqrt{\Delta}\). On the pre-connection free grade define \(A,B,C\) to be the numerator entries of the actual bridge Gram:
\[
 A=8w-(u-v)^2,\quad B=6w-u^2-2a(u-6v)+23a^2,\quad
 C=5w+uv-u^2+a(3u+5v).
\]
Its actual matrix is \((\det D)^{-1}\bigl(\begin{smallmatrix}A&C\\ C&B\end{smallmatrix}\bigr)\), by multiplying \((b_0,\ell_0)\) against \(\operatorname{adj}(D)\). Directly \(AB-C^2=\Delta\det D\), or compare the square volume of the whole unimodular basis with the measured quotient. Thus the area of the actual simultaneous plane, divided by the product of the individually measured bridge lengths in the same starting grade, is
\[
 \vartheta=\sqrt{1-C^2/(AB)}.
\]
The shared quotient norm is larger by \(\vartheta^{-1}\) than the value obtained by removing the two independent lengths from the original three-dimensional determinant. Here \(\vartheta^2=(w+6a^2)(23w-6a^2)/((8w-a^2)(6w+11a^2))\) is strictly between \(23/48\) and \(1\), as seen by setting \(r=a^2/w\in(0,1)\). The two comparisons keep the literal integral coefficients and output lattice fixed; only the second, geometric-independent computation omits the cross term. In sequential exact coarea the second row is first projected off the first, so that prescribed operation does include the same Schur factor and agrees with the joint result. In particular this is not a relaxation of the native prime-depth data or a replacement of B and L by orthogonal columns, and metric calculation occurs after, not in place of, ordinary row elimination. No norm factor at this step comes from raw torsion.

## 3. Exact nonzero common graph and exact same observable ordinary image

On the actual both-active suffix retain the two unchanged source names on their own literal coordinate lines E,H, each with original unit counting norm. The common-output equality graph is
\[
 \Gamma=\{(u,v)\in\mathbf Z^2:\ a u=c v\}
       =\mathbf Z\,(c/7,a/7),\qquad
 \operatorname{im}\Gamma=(ac/7)\mathbf Z z.
\]
Thus the same output is lifted by two genuine admitted named words. This is an ordinary computation on one overlap, not comparing two unrelated score realizations or only measuring images of two operators. Spectator torsion is unchanged and supplies no competing source. The raw construction commutes with the fixed suffix splitting.

At every \(p,h\) put \(R=\mathbb Z/p^h\mathbb Z\). The intersection \((aRz)\cap(cRz)\) is exactly \((ac/7)Rz\): \(v_p(ac/7)=\max(v_p(a),v_p(c))\) since the gcd is \(7\). This is also the image of the reduced ordinary graph. To see the fresh witness distinction, complete \((c/7,a/7)\) to a unimodular basis by choosing the second column \((x,y)\) with \((a/7)x-(c/7)y=1\). The equality equation on that basis only requires 7 times the second amplitude to vanish. Consequently fresh equality gains precisely \(R[7]\) over the ordinary reduced graph, and its extra coefficient contributes zero to the output \(aR\). This is one extra last digit at 7 for every h≥1 and none elsewhere; not a new output deficit or an equality of raw kernel reductions. It applies before and independently of any real choice of quotient norm.

For a real common output \(sz\), the two independent exact lifts \((s/a)E\) and \((s/c)H\) are unique. In their unaltered external orthogonal product counting form the equality graph quotient has squared norm
\[
 \|s z\|_{\Gamma,\mathrm{lift}}^2=s^2(a^{-2}+c^{-2}),\qquad
 \|s z\|_{\mathrm{out}}^2=s^2/\Delta.
\]
Therefore the exact inverse Jacobian (lift length per unit inherited output length) on this same line is \(\sqrt{\Delta}\sqrt{a^{-2}+c^{-2}}\). It exceeds the larger separate inverse Jacobian by the exact factor \(\sqrt{1+(\min(|a|,|c|)/\max(|a|,|c|))^2}\), keeping the basis and ordinary graph fixed. For the actual common lattice choose the one output generator \((ac/7)z\) on both sides: its graph covolume is \(\sqrt{a^2+c^2}/7\) and its physical output covolume is \(|ac|/(7\sqrt{\Delta})\). In contrast the two-bridge omission in §2 would underprice the inherited output covolume by \(\vartheta\), hence overprice inverse Jacobian by \(\vartheta^{-1}\). This is a genuine mixed real discrepancy relative to two different independent comparisons, not failure of exact additive squared energy for the direct-sum equality graph. After fixing the same physical output line, one may normalize over the counted suffixes: the excess log ratio on both-active suffixes is that constant times their normalized mass, tending at central thresholds to 1/4 times the constant in AP21c’s own normalization. No normalized-rank claim supplies any of these finite singular values; they come from the physical metric and fixed explicit matrices.

Scope: this treats the two designated names and the two literal bridge constraints in AP21a's visible grade of the AP21c original 469-row benchmark, with its unit counted reserved rows. It is not a minimization allowing other renamed original sources, an identification of multiple W Hilbert models, or arbitrary-overlap estimates. AP21a already computes its distinct raw probe and scalar joint price; the new comparison is the actual physical simultaneous-versus-independent bridge quotient determinant, the measured true paired lift on the same overlapping output, and its separately checked graph arithmetic.

## 4. Reproducibility and scope

The companion verifier in the [same-landing computation bundle](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-paid-face-and-469-overlap-quotients/README.md) requires the pinned read-only project checkout as an argument. It uses the original CUT46 and CHAIN45 checkers and their pinned stock, extracts the actual physical cotangents, checks their pairing against all 469 rows, and verifies coarea and 72 prime-depth observations. The all-depth result is proved by the literal primitive quotient and Bézout calculation, not extrapolated from those tests. The norm is the actual quotient of the stated physical count. There is no extension to a positive signed W score model or to a minimization that adds other source names.

## References

- CHAIN45, [*One literal native column chain for the constant-cut Alpöge comparison*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md), §§1–2 (literal row frame, dual marked probes and signed return).
- AP-007.21a, [*Reading the joint price on the original probe modulo four*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/reading-the-joint-price-on-the-original-probe-modulo-four.md), §§1–3 (original B, L, E, H columns and exact deterministic window), and AP-007.21b, [*A determinant test for two marked word readings*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-determinant-test-for-two-marked-word-readings.md), §1 (original counted basis).
- AP-007.21c, [*A reading on the original word powers*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-reading-on-the-original-word-powers.md), §§1–3 (actual simultaneous suffix admissions), and AP-007.21d, [*One determinant for the marked readings and signed triples*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/one-determinant-for-the-marked-readings-and-signed-triples.md), §1 (actual reserved physical-row metric and counted suffix in the empty-matching chart).
- AP27CW, *Overlapping quotients on an original paid marker face* (same publication batch; the distinct fixed-face relative-volume result).
