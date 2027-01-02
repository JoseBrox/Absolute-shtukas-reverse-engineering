# Guaranteed information subtraction for the literal unequal four-mark array

**AP-007, 2 January 2027.** The partial coefficient and fixed-cell results below are superseded for the whole information shift by the [arbitrary odd-wall theorem](AP-007-odd-wall-full-unequal-information-subtraction.md). Checked on the fixed original uniform \(25\times25\) observer \(T=(E,F)\), retaining all four literal records and optional centered additions on this same observer. The lower coefficient is for subtraction, not a sharp coefficient for the full variation or an unrestricted height upper.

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

## Unequal odd pullbacks give genuinely tiny pairing cells, not blanket coverage

There is a useful fixed-unequal pairing test, although it does not yet give shear absorption. On the literal four old marks with \(g_i=0\) use the [odd pullback of unequal orders](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/OddPullback.lean#L51-L67). Its orders are odd \(M\ge N\) at the coordinate and signed marks respectively, with degree \(M+N-1\). The evaluator is \(i\) itself when \(M\equiv N\pmod4\); the other phase changes the evaluator and cannot be identified on the fixed observer. The source [local interlaced pencil condition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Pencil/Pairs.lean#L61-L79), on a fixed compact cell \(J\), uses two value digits and one derivative digit, i.e. profiles \((1,1)\) and \((1,0)\). Here the literal old \(E,F\) box is full modulo \(25\), and the cell is covered by one five-period repeated twice. Take weights \(a/M,b/N\) before pullback. With \(\nu=d\mu/\mu\) the local lower per arm is \(t\,\nu(J)+\int_J\min(t,\mu)\,d\nu\) at those weights. Multiply by the pullback orders and subtract the degree times the local gap integral \(\int_J\mu\,d\nu\). This gives an actual lower pairing on the same \(E+iF,F\) test of
\[
  \int_J\bigl[3(a+b)+\mu-|a-M\mu|-|b-N\mu|\bigr]\,d\nu .
\]
This is a numerical marked pairing estimate, not the norm saturation required for translation absorption.

For the literal interior choice \(a=5,\ b=1\), take \(N\) odd, \(M=5N\). At the same evaluator \(i\), on the fixed cell \(J_N=[6/(6N+1),\,6/(6N-1)]\) the bound exceeds \(3(a+b)\nu(J_N)\) by at least
\[
             -6\log(1-(6N)^{-2})>0 .
\]
Indeed integrate the two linear pieces of \(\mu-6|1-N\mu|\) against \(d\mu/\mu\). This exhibits arbitrarily small genuine cells for fixed unequal weights. Each cell and its multiplicities are fixed before any auxiliary-box limit.

But this family of same-evaluator lower certificates does not cover every small frequency. For this ratio put \(x=1/\mu=N+e\) with \(N\) nearest odd and \(|e|\le1\); a valid wall inequality forces such a nearest odd, up to endpoints of measure zero. Write \(M=5N+4j\). The condition is \(|5e-4j|+|e|\le1\), which holds exactly on
\[
 [-5/6,-3/4]\ \cup\ [-1/6,1/6]\ \cup\ [3/4,5/6].
\]
This has total length \(1/2\) per unit pair of width 2 in \(x\), hence asymptotic logarithmic measure fraction \(1/4\) as \(\mu\) tends to zero (use \(d\mu/\mu=-dx/x\)). Uncovered cells are a limitation of this explicit **family of certificates**, not counterexamples to a different wall or to the actual fibre's absorption. The other phase is not interchangeable with this fixed evaluator. No combined-cell estimate, optional-addition claim in this pullback calculation, or height upper follows.

## A genuine exact unequal absorption cell, with attenuated amplitude

For fixed \(a>b>0\), there is also an exact cell absorption statement, stronger than a pairing test but with a different amplitude from the desired constant mask. Take a fixed compact interval \(J\subset(0,a]\), \(t=\sup J\), and put \(q=\min(b/t,a/t-1)\ge0\). Give either the first digit alone or the first **two** digits of the full auxiliary weight \(\gamma_j(\mu)=\mu\mathbf1_J(\mu)\), with later digits zero. Retain the source evaluator and all four original marks. On an independent full two-coordinate auxiliary the [wall theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/Wall.lean#L347-L361) applies to axis profiles \((q+1)\gamma\) and signed profiles \(q\gamma\). The [four-line proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/FourLines.lean#L245-L299) uses \(\gamma\le\mu\) and \(\int\gamma\mu\,d\nu=\|\gamma\|^2\) on each occupied digit. For two digits take the single stair \(N=(\mu,0,\ldots)\) on \(J\); \((\gamma+N,N)=(2\mu,\mu;\mu,0)\) interlaces and has gaps \(\mu\). With \(I_J=\int_J\mu^2\,d\nu\), the corrected line and plane squared norms are \(6I_J,20I_J\), and the orbit degree is \(2I_J=2(6I_J)-20I_J/2\). Take the auxiliary full on this two-digit support (a sufficiently large prime period repeated twice suffices). The stair is removed by the wall's semistability removal lemma in the common full chart, where the original line has half the plane's squared norm as its pairing with the plane, **not** by a formal subtraction in the cone. The exact auxiliary fibre is \((2q+1)X_U(\gamma)\).

At each mark the translated auxiliary line uses the corresponding **literal** old read. Its profile height is at most that old information coefficient, since \((q+1)\sup\gamma\le a\) and \(q\sup\gamma\le b\). Exact independent-translation absorption at that mark therefore identifies the two padded inputs before taking the fibre, with all prescribed old centered additions left on the same observer. To separate the auxiliary and old fibres after translation, do **not** assume the arithmetic variable \(U+(E,F)\) is probabilistically independent of the old tape. Use the [simultaneous common-difference exchange](../research/foundations-rebuild/print/lifting-digit-filtrations-on-arbitrary-finite-samples.tex#L467-L533) to the actual independent auxiliary chart, where the disjoint product is legitimate. The [fibre transport rule under these exchanges](../research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L1501-L1521) transports the original marked input systems and output together. Exchange back, fixing the old observer and the named coefficients. This gives
\[
 h\dotplus (2q+1)X_U(\gamma)
      =h\dotplus (2q+1)X_{U+(E,F)}(\gamma)
\]
on the same original angular data.

The absorbed amplitude on the fixed interval is \((2q+1)\mu\), not the uniform \(a+b\) sought on the tiny-frequency mask. Optimizing at the cell's top frequency gives \(\min(2b+t,2a-t)\), which reaches \(a+b\) at \(t=a-b\) but tends only to \(2b\) as \(t\) tends to zero for fixed unequal weights; at fixed \(q\) the amplitude tends to zero. Thus this exact fixed-cell statement does not combine with the odd-pullback pairing estimates to prove constant-amplitude angular absorption on all cells. Each cell profile is fixed before the large auxiliary limit. No uniform price for the resulting whole cut is asserted.
