# Guaranteed information subtraction for the literal unequal four-mark array

**AP-007, 2 January 2027.** Checked on the fixed original uniform \(25\times25\) observer \(T=(E,F)\), retaining all four literal records and optional centered additions on this same observer. The lower coefficient is for subtraction, not a sharp coefficient for the full variation or an unrestricted height upper.

Let \(B=I(T)\) and let \(h_{a,b}\) be the actual harmonic fibre with coefficient \(a\ge0\) on the two coordinate information points, \(b\ge0\) on the two separately named signed information points, and prescribed centered additions \(g_i\) at the four marks. Use the original four points with the source evaluator over a field containing \(i\), as in the [same-observer equal-weight theorem](AP-007-signed-endpoint-and-tiny-mask-error-control.md). Put
\[
  m=\min(a,b),\qquad c=\max(a,b,2m).
\]
Then there is a unique centered remainder \(R_c\) on the original \(T\) with
\[
                 h_{a,b}=R_c\dotplus cB .
\]
In particular this gives a positive coefficient for **fixed interior unequal** \(a,b\), not acquired by replacing either sign record by a modular surrogate.

**Proof.** Use the controlled fresh-letter relation on the same record (\(\mathrm{LeAlong}\) in the source). Each of the following original baselines absorbs the indicated amount of information, with all \(g_i\) kept:

- \((a,0)\) absorbs \(aB\). For the coordinate records this is the exact independent uniform recoding. The two effective one-record directions give the two-point fibre with weight \(a\) on the fresh pair.
- \((0,b)\) absorbs \(bB\). For the two literal signed observations use a fresh odd residue group large enough to separate the old pair. Its two signed forms are an invertible linear change of coordinates, and each controlled translation factors through the corresponding old signed record. The two fresh signed arms have the exact two-point fibre. See the [signed-only endpoint](AP-007-signed-endpoint-and-tiny-mask-error-control.md); monotonicity of the controlled relation permits the fixed centered additions at all marks.
- \((m,m)\) absorbs \(2mB\) by [the exact equal-weight fibre source](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/Step.lean#L303-L339), with the original optional additions represented by \(y_i=2g_i\). The actual old record factors through its sufficiently deep dyadic classes; no enlargement of the observer is implicit.

Choose the baseline attaining \(c\). At each mark first compare the corresponding controlled uniform arm to the baseline literal arm, then add the remaining nonnegative multiple of that **same** literal record and the fixed original \(g_i\). This only uses preservation of \(\mathrm{LeAlong}\) by cone addition and its fibre rule, not regrouping arbitrary distinct records or splitting the price of \(g_i\). The old mark at each position has the required full weight by ordinary same-ray addition; relation preservation allows an unchanged addition at that position on either operand. If desired transfer from the odd, coordinate, or dyadic test to a common fresh uniform test by the [reviewed table rule](AP-007-small-frequency-and-one-word-audit-feedback.md), which fixes \(T\) and its shifts and does not change any original mark. This gives exact absorption of \(cI(M)\) by the actual \(h_{a,b}\). The [checked exact subtraction on the same centered observer](AP-007-nonuniform-exact-subtraction-audit-feedback.md) gives the claimed remainder, uniqueness, and equality of its finite-penalty prices with those of \(h_{a,b}\). No separate-price additivity is asserted.

## What remains to reach coefficient \(a+b\)

The information shift \(cB\) is isometric on the original centered cone. Thus
\[
 d\bigl(h_{a,b},\,C_T+(a+b)B\bigr)
       =d\bigl(R_c,\,C_T+(a+b-c)B\bigr)
       \le (a+b-c)\sqrt{\operatorname{Ent}(T)} .
\]
The remaining coefficient is exactly
\[
       a+b-c=\min\bigl(\min(a,b),|a-b|\bigr).
\]
The displayed distance bound uses the legitimate competitor \(R_c\dotplus(a+b-c)B\) on the residual cone. The checked quantitative translation theorem therefore bounds the proposed full-coefficient defect by twice that bound, and the finite-penalty price comparison for the nearest full-coefficient remainder costs at most \(\Lambda(a+b-c)\sqrt{\operatorname{Ent}(T)}\). This improves the earlier Lipschitz comparison through a separate equal-weight fibre without replacing any literal arm, but its generic estimate alone is still a nonzero constant at any fixed strictly unequal interior weights.

One must not add the absorption coefficients of two different baseline comparisons just because both are lower tests against the same \(h_{a,b}\). The missing problem is exactly absorption of coefficient \(a+b-c\) by the **actual** \(R_c\) after subtraction. The result gives no positive lower bound for that remaining error, no formula for the unequal fibre, and no several-digit price if the actual marked inputs are unpriced.

## A literal single-sign derivative check

The two signed records together determine the pair, but one literal signed arm alone does not determine even the first residue of the derivative coordinate \(F\). On the original 25-by-25 tape, each conditional fibre of \(E+F\) (and, after shifting the index, of \(E-F\)) makes \(F\) uniform on a consecutive interval of size \(m\). The fibres with \(m\ge5\) contain \(605\) of the \(625\) words. There the greatest probability of any residue of \(F\bmod5\) is at most \(\lceil m/5\rceil/m\le1/3\), so
\[
  H(F\bmod 5\mid E\pm F)\ge (121/125)\log3.
\]
Use fresh independent uniform \(U\) modulo five. The two information points on \((U,E\pm F)\) and on \((U+F\bmod5,E\pm F)\) are exactly the corresponding independent information sums. The mutual-information upper bound on their pairing gives distance squared at least \(2H(F\bmod5\mid E\pm F)\), since the comparison of the two first residues retrieves \(F\bmod5\). Thus a unit information flag of a single literal signed arm cannot absorb this derivative translation, with error at least \(\sqrt{(242/125)\log3}\). This is a test of paying for a derivative separately at that one arm. It cannot be extended to the two signs at a common mark, or to their two-mark HN fibre, without another argument; it does not contradict the signed endpoint above.
