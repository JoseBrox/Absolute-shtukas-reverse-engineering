# CP397: a literal prefix gives a two-scale height witness, but cannot be cancelled

The [conditional projection obstruction](cp397-raw-to-source-block-projection.md) concerns the original unboxed source point \(y_m\). Here is a different, **augmented** source point on that same literal marked shear. It retains an existing prefix explicitly. It admits a uniform ordinary height construction and reads a deeper original cap, but does not recover the unaugmented point by cancellation.

Use the actual G3000 streams \(X,K\), \(Y_m=X+p^mK\), \(W=\log p\), \(N=HW\), and the original full-period \(H\)-digit profile \(b\). Put \(r=\min(m,2H)\). Write \(C\) for the actual balanced low \(r\)-digit block of \(X\) (constant when \(r=0\)), and write \(Y_m=C+p^r Z\). Thus \(C\) is independent of \(Z\), and for \(m\le2H\) the literal \(Z=X_{\rm high}+K\). For \(m\ge2H\), \(C=X\), \(Z=p^{m-2H}K\).

Define
\[
 a=\mathcal I(C),\quad z=\zeta_b(Z),\quad w=y_m\mathbin{\dot+}a .
\]
When \(m\le2H\), \(Z\) is uniform modulo \(p^{2H}\) because \(K\) is, so \(z\) has full norm at \(b\). For \(m\ge2H\) the generic \(z\) is \(\zeta_b(K)\) by nonzero scalar invariance. Applying the same scalar invariance and [independent information absorption](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L123-L131) gives the **exact generic identity**
\[
 w=z\mathbin{\dot+}a,\qquad \|w\|^2=(H+r)W .
\]
Here the right-hand addition uses independent variables. The original \(y_m\) is generically orthogonal to \(a\) by independent full-norm noise, even though its actual cap sees \(C\). In the cone, the sum identity for the norm and superadditivity of inner products with the sum give \(\langle w,y_m\rangle=N\) and \(d(w,y_m)^2=rW\). Thus adjoining \(a\) is a real change when \(r\) is of order \(H\).

## The original deeper right cap and ordinary height

Use \(u=\mathcal I(Z\bmod p^H)\) for \(m\le2H\), and \(u=\mathcal I(K\bmod p^H)\) for \(m\ge2H\). The source right-period theorem applied to \(Z\) in the first case and \(K\) in the second gives \(z\sim u\); it is not applied directly to a nonunit multiple of \(K\) as though its residue were uniform. The original \(C\) and the tail box are truly independent, so \(\beta_p(a,u)=0\) by actual reduction. It follows \(\beta_p(a,z)=0\). These are the orientations required for [carrying this right equality through one addition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L262-L269). The result is
\[
 w\sim a\mathbin{\dot+}u
     =\mathcal I(Y_m\bmod p^{m+H}).
\]
The right equality uses the actual old scalar read \(T=4Y_m\), with 4 a unit. When \(m\le2H\), the balanced low block decodes \(C\) and then the first \(H\) digits of \(Z\); after \(m=2H\), the fixed gap instead gives \(C=X\) and the first \(H\) digits of \(K\). In particular the left test \(\mathcal I(X\bmod p^H)\) still has contact \(\min(m,H)W\) with \(w\): the low shared block is unchanged, and when \(m<H\) uniform \(K\) makes the remaining tail box independent of the complementary \(X\) digits.

For ordinary \(H_\Lambda\), [cone subadditivity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L439-L447) and [zero height of information points](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L618-L622) give \(H_\Lambda(w)\le H_\Lambda(z)\). [Conditional projection onto the independent tail variable](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L198-L215) \(Z\) takes \(w\) to \(z\); [ordinary height does not increase under this projection](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L484-L499). Thus equality is exact. This calculation is ordinary height, not an assertion for a moved functional without its stabilizer hypothesis.

On the same literal sample, for \(m\le2H\) let \(\widehat Z\) be the ordinary representative of \(Z\bmod p^{2H}\). Write \(P=p^{2H}\), \(B=p^{2H-m}\). Conditional on each balanced \(X_{\rm high}=j\), the ordinary \(K\) wraps with probability \(|j|/P\). Averaging over the centered \(B\)-block gives
\[
 \eta=\Pr(Z\ne\widehat Z)=\frac{B^2-1}{4PB}\le\frac1{4p^m}.
\]
The difference has values \(0,\pm P\) and entropy at most \(h_{\rm bin}(\eta)+\eta\log2\). The [digit-point error-entropy bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L150-L161) places \(\zeta_b(Z)\) within \(2\sqrt{h_{\rm bin}(\eta)+\eta\log2}\) of \(\zeta_b(\widehat Z)\). Two independent complete \(H\)-blocks of a uniform \(2H\)-digit integer give the exact [two-block height envelope](cp397-unboxed-shear-ordinary-height-thresholds.md): for \(0\le\Lambda\le W\sqrt{2N}\), the height is \(\Lambda\sqrt{N/2}\), witnessed by half the full information point. Ordinary Lipschitz continuity therefore gives
\[
 |H_\Lambda(w)-\Lambda\sqrt{N/2}|
    \le 2\Lambda\sqrt{h_{\rm bin}(\eta)+\eta\log2}.
\]
The actual zero-height witness is \(a\mathbin{\dot+}\tfrac12\mathcal I(\widehat Z)\). It is measurable from the **same scalar \(T\)** at depth \(m+2H\); there is no replacement random sample. For \(m\ge2H\) use the actual \(K=(Y_m-C)/p^m\) instead of \(\widehat Z\); the bound is then equality with no error. If the full original graph cap including \(\kappa=K\) is available, depth \(2H\) suffices to obtain the complete pair of input tapes and hence every displayed function. The larger depths above are for the scalar \(T\) alone.

In contrast, conditioning \(w\) on the scalar right-class cap at depth \(m+H\) gives only \(a\): independent high \(K\)-digits make \(z\) project to zero onto its tail box, and the [independent product projection](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L273-L281) retains \(a\). Hence the nearest generic distance using only that scalar cap is \(\sqrt N\). The exact-right information point itself is at distance \(\sqrt{2N}\). A right class, by itself, does not furnish the improved ordinary witness.

For \(m\ge2H\) the original [four-block envelope](cp397-unboxed-shear-ordinary-height-thresholds.md) is \(H_\Lambda(y_m)=\Lambda\sqrt{3N/4}\) on \(0\le\Lambda\le(2/\sqrt3)W\sqrt N\). On that common range the new envelope is strictly smaller for \(\Lambda>0\), by exactly \(\Lambda\sqrt N(\sqrt3/2-1/\sqrt2)\), although the original named local contact remains \(N\) for both. The displayed height comparison concerns this initial range; it does not supply a small-radius bound uniformly for all \(\Lambda\).

## The prefix cannot be cancelled

Take the actual literal \(m\ge H\) and now use just \(r=H\) in the same initial absorption identity. Then \(C,Z\) are independent and both uniform modulo \(p^H\), including when \(m>2H\), since \(X_{\rm high}\) here is still an independent \(H\)-block. For a nonzero integer \(D\) divisible by any prescribed protected cap powers (and by \(p^H\)), set \(Y'=Y_m+DC\). On the same raw plane this preserves those named residues, with \(C\) fixed, and \(\zeta_b(Y')\mathbin{\dot+}a=w\) by exactly the same absorption. But the two rows expressing \((Y_m,Y')\) in \((C,Z)\) have determinant \(-Dp^H\ne0\). The [joint full-norm linear rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L164-L168) gives exact generic orthogonality of the two unaugmented points. This is a declared cap-preserving movement on the original plane, not another member of the one-parameter family of shear exponents. The augmented point has kept a useful joint comparison, but cannot be inverted to recover the original generic point.

There is an exact native obstruction even for this useful independent join. On the centered original raw column the corresponding components are \(CV\) and \((K-\mathbf EK)(U+p^mV)+p^r(X_{\rm high}-\mathbf E X_{\rm high})V\). They are independent and orthogonal for the inherited \(L^2\) Gram. Writing \(D_V=\|V\|^2=5123047750\), the first norm squared is \(D_V(p^{2r}-1)/12\), while the second is at least \(\|U+p^mV\|^2(p^{4H}-1)/12\). Since the old crossed entry is \(-960\), \(\|U+p^mV\|^2\ge(D_V-1920)p^{2m}\). Thus the native low/high squared-norm ratio is at most \(2/(p^{4H}-1)\), whereas the two independent source components have exact ratio \(r/H\). For \(r\ge1\) these cannot agree under any one common scalar calibration. This is a fixed two-block \(L^2\) comparison, not a general obstruction to a non-scalar joint metric.

These statements use one actual finite marked actor and a specified extra prefix. They do not give a stable unaugmented source identification, an all-prime native real comparison, or a cofinal source point. Independent checks of the primary source hypotheses and exact finite arithmetic; no new Lean compilation.

Replay the finite variance, omitted-residue and wrap arithmetic with `node computations/support/cp397-native-source-interface.js`.
