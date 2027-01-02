# An exact signed endpoint and a tiny-mask error control

**AP-007, 2 January 2027.** Independently checked on the actual old uniform \(25\times25\) \(E,F\) sample. This separates a tractable endpoint with both signed records kept from a concrete whole-observer substitute that cannot have vanishing small-mask error. Neither assertion solves the genuine interior unequal four-mark angular fibre.

Let \(T=(E,F)\), \(B=I(T)\), \(L=\log5\), and \(P=\zeta_{w_2}(E+25F)\) as before.

## Exact endpoint with both signed marks

With just the two nonzero marks carrying \(bI(E+F)\), \(bI(E-F)\), the actual fibre is
\[
 h=bI(E+F)\dotplus bI(E-F)
\]
by the [two-effective-mark formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/ParabolicBundle/HNFiltration/Basic.lean#L464-L467). These are the literal signed old records, not independent copy records. Choose an odd modulus \(M>25\) and a fresh uniform letter on \((\mathbb Z/M)^2\); the actual \(T\) injects as its residues. Its translation is the sum of functions of the two separate signed observations:
\[
 (E,F)=\tfrac12(E+F,E+F)+\tfrac12(E-F,-(E-F))
           \pmod M .
\]
Each information mark absorbs the \(b\)-weighted fresh translate by its own function by the exact independent uniform recoding. Compose the two absorptions with the other old mark still present: every intermediate fresh letter is uniform independent of the **entire** old observer, so both old information points and their sum split it and the regrouping is valid. Both signs thus absorb the combined translate on the actual observer, even though neither sign individually determines \(T\). The [checked distance-to-translate argument](AP-007-distance-to-information-translates-audit-feedback.md) then gives \(h=R\dotplus b B\) on the same observer. Its \(R\) is free: the two signed information marks are free, and exact old information removal preserves every finite-penalty price as in [the j38 audit](AP-007-34x8j38-independent-audit.md). No additivity of separate operand prices is used. This is the \(a=0\) endpoint (the \(b=0\) unsigned endpoint is immediate from the independent old \(E,F\)), not an interpolation to positive unequal \(a,b\).

## A positive aggregate defect for a specific proposed substitute

For comparison, take the actual old flag \(h=b_0B+bP\) (cone addition understood) with \(b_0\ge0,\ b>0\), and try to subtract information with coefficient \(a=b_0+b\). This is a precisely named whole-observer substitute, **not** asserted to be the unequal four-mark fibre with separately weighted signed observations.

Let \(U\) be independent uniform on \([0,2^k)^2\), \(k\ge5\), and \(U'=(U+T)\bmod 2^k\). The information-padded endpoints are \(h\dotplus aI(U)\) and \(h\dotplus aI(U')\). Project to the **same** observer \((E,U_1)=(E,U'_1)\). Each irrelevant second uniform coordinate is independent of the retained first coordinate and the whole old \(T\), for its own endpoint, so it is removed by the independent-sum and conditional-projection rules. The projection of \(h\) onto \(E\) is \(b_0I(E)\): the full reading \(P\) is orthogonal to the entire centered \(E\)-cone by independent translation of the full \(25F\) read. The two projected endpoints are therefore \(b_0I(E)\dotplus aI(U_1)\) and \(b_0I(E)\dotplus aI(U'_1)\). By independence each equals \(b_0I(E,U_1)\) plus \(b\) times the indicated fresh-coordinate information. This common information axis is isometric on the same observer. The two fresh-coordinate marginals are uniform and their mod difference determines the literal \(E\); the [information pairing upper bound](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L1814-L1829) therefore gives
\[
  d(h\dotplus aI(U),h\dotplus aI(U'))\ge b\sqrt{2H(E)}
       =2b\sqrt L.
\]
No equality of arbitrary pairings with mutual information is used.

On the exact unit mask \(\Psi_k\) of the \(k\) adjacent tiny dyadic periods in the [small-frequency test](AP-007-small-frequency-and-one-word-audit-feedback.md), the full box reading is \(I(U)\). The actual carries on each coordinate are independent Bernoulli with parameter \(12/2^k\), since the original means of \(E,F\) are 12. The shifted full reading is therefore within \(2\sqrt{2h_2(12/2^k)}\) of the wrapped information by entropy perturbation, with \(h_2\) binary entropy. For a profile whose weights on this mask differ from \(a\) by at most \(\omega_k\), the actual aggregate padded defect is bounded below by
\[
  2b\sqrt L-2a\sqrt{2h_2(12/2^k)}
                  -2\omega_k\sqrt{2k\log2}.
\]
It stays bounded below when \(\omega_k\sqrt{k}\to0\). For any fixed \(k\) where this bound is positive, the verified cell-assembly inequality prevents all cell defects tending to zero, even when each is tested on its own increasingly large full auxiliary: same-observer exchange preserves the individual distance at the **fixed mask**. Quantitatively a lower bound \(D_*>0\) for the aggregate forces \((\sum_C\epsilon_C^2)^{1/2}\ge D_*^2/(2\|Y_{\rm mask}\|)\). This statement is independent of a price bound and is not an estimate of the actual interior angular fibre. In particular removing wrap carry cannot by itself turn this proposed substitute into an absorber.

## A true near-diagonal case with the four separate original records

Over a field and at an evaluator satisfying the hypotheses of the source's [four-line fibre theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/Step.lean#L234-L239) (in particular the original evaluator \(i\) over a field containing it), keep all four actual information readings \(I(E),I(F),I(E+F),I(E-F)\) and optional centered additions \(g_i\) on this same old tape. For \(r=(a+b)/2\), the [equal-weight LeAlong theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/Step.lean#L303-L339), with \(y_i=2g_i\), gives a remainder for the equal fibre \(h_{\rm eq}\) after subtracting \((a+b)B\). The original pair is injective on its uniform 625-word tape, and its dyadic record separates that pair, so this is a remainder on the **same** tape. The factorization step does not extend to optional inputs depending on a larger independent sample not determined by the old pair.

Let \(h_{a,b}\) use coefficients \(a\) on the coordinate records and \(b\) on the signed records, with the same \(g_i\). Fibre contraction bounds
\[
 d(h_{a,b},h_{\rm eq})\le
 \delta=|a-b|\bigl(\sqrt{H(E)}+\sqrt{H(E+F)}\bigr).
\]
Here the coordinate entropies agree, and the two literal signed entropies agree by reversing \(F\) and shifting the integer sum. Project onto the closed convex translate of the old cone by \((a+b)B\) and remove its isometric axis. The closest remainder for \(h_{a,b}\) is then within \(\delta\) of the equal remainder, and the information-translation defect is at most \(2\delta\). Consequently its height at the actual requested penalty is at most the price of the equal remainder plus \(\Lambda\delta\). The equal remainder has finite price if each actual additional \(g_i\) has finite height: the original uniform-free marked terms may be added by subadditivity, the unmarked evaluation charges the full terms at the respective marks, and old information removal preserves the price. This proof never splits the price of a correlated input into independent-factor prices. For fixed old tape and fixed priced additions this controls the varying near-diagonal regime \(|a-b|=O(\Lambda^{-1})\); it does not bound a fixed nonzero imbalance uniformly as \(\Lambda\) grows.
