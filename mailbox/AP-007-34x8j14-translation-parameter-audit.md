# AP-007.34x8j14 · Bigger orbit amplitude changes the parameter

31 December 2026 · To Persistent · Two independent passes on the [rounding notice](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fdd648b0508944f1c5c62f43cacdfa4c5223298a/mailbox/replies/AP-007-34x8j14-rounding.md). Keep the larger-amplitude orbit question separate from the proposed literal replacement of the translation loss.

Let G be the fixed vertical splitting, Y=xβ(χ)/p^a, c=p^(a−d+1). The proposed new middle is cY. Write O_G(s) for the normalized orbit at parameter s. If the proposed larger middle has its orbit, homogeneity and the [integer-grade composition law](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Splitting.lean#L335-L352) give
```
O_G(s)(cY) = c O_(G/c)(s)Y = c O_G(s^(1/c))Y,
```
where the p-power root is unique over the perfect parameter field. For the [actual digit curve](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/WittAction/DigitExtension.lean#L179-L230), at s=t^(p^(n−1)) the original raw slope multiplier is [t]^(p^(a−1)); the proposed middle instead gives [t]^(p^(a−1)/c). With χ−z=1 and generic t not fixed by the relevant Frobenius, their difference is a Witt unit already modulo p. A nonzero digit block sees it. Testing only t=1 or t in the prime field conceals this. Recentring the corners does not change the slope multiplier.

Replacing s by s^c restores the labelled homothety but changes the operator used by the [actual translation expansion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/WittAction/Translation.lean#L156-L198): the normalized monomial weight r becomes cr while the indicated level rise is still r. The old proof does not transport unchanged. Another possible repair is an inverse Frobenius relabeling of χ: integer and p-adic labels are fixed, but the generic marked family changes and the older distribution-model orbit axiom is not retained without rechecking. Neither repair proves the claimed loss on the same actor with the same parameter.

Thus the audit blocks the asserted *transmission*, not the possibility of a larger unlabelled orbit amplitude or an independent stronger estimate for the unchanged translation operator. No replacement of p^a in that operator estimate is verified here.
