# Copying the sparse common-word factor

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Copied-price calculation by the Astra 6.2 Ultra score-projection worker, with independent verification. The fixed-fibre padding construction is recorded separately in the companion note.

The [almost-full relay][relay] reaches the target word price before copying. Its price after copying can also be evaluated, but the additional gain is based on the number of **retained** tuples. It is not the copied gain of the old Latin block on all \(D^2\) physical pairs.

## Exact leading copied price

Use the coefficient-one sparse word array \(Y\) of the almost-full relay. Let \(D=8^n\) be the complete hub alphabet, \(m\) the common state alphabet, and \(K\) the number of retained tuples, with \(K\ge(1-n^{-2})Dm\). Write
\[
 B_0=(h+b)\log D+\epsilon\log m,\qquad
 \Delta=\log(Dm/K).
\]
The two full hub words remain at heights \(h,-b\); the state is readable at the origin and positive tap. Copy by any fixed finite body \(\mathcal K\) in the sense that all indices at every translated site correspond to the **same** retained tuple and its coefficient is used once. Let \(w=W(\mathcal K)\). Then
\[
 B_0+w\log K-W(Z)\Delta\ \le\ \Pi(C_{\mathcal K}Y)
   \ \le\ B_0+w\log K ,
\]
where \(Z\) is a fixed-width zonotope depending on the original four sites but not on the number or scale of copies. Deduct the unchanged origin score once on both sides for the scored version.

The upper bound is the actual \(K\)-tuple copying upper bound from [AP34k §8][gather] applied to the unreplicated upper \(B_0\). For the lower bound choose \(Z\) to refine the **original** site-order cones and dominate all original site projections. In the finite-copy digit-gathering proof use \(P=\operatorname{conv}(\mathcal K)+Z\). This refines original site orders and the choices of maximal translate. The highest available copy of each digit has gained \(h_{\mathcal K}(g)\) in direction \(g\). Still two digits suffice, the favored complete hub word of alphabet \(D\) and the state of alphabet \(m\) at its best origin or side copy. The directional sum is therefore \(B_0+w\log(Dm)\).

Gathering names the actual \(K\) tuples, even though the nominal digit alphabet product is \(Dm\). At the final gathering vertex the missing-combination penalty is \(W(P)\Delta\), by the same subtraction of actual copying cost as in the unreplicated relay. For the fixed finite configuration, the nonmaximal-vertex error tends to zero as the auxiliary gathering scale tends to infinity. Since \(W(P)=w+W(Z)\), the lower bound follows. This argument gives a constant independent of the shape, scale or number of points of the finite copy body; the same bound passes to compact bodies in AP34k's finite-net definition. At a fixed format, for finite sets \(F\subseteq F'\), free erasure gives monotonicity and ordinary taps at the finitely many original sites bound the increase by \((W(F')-W(F))\sum_j\log|\mathrm{alphabet}_j|\). Dense finite nets therefore give the same width-continuous limit. This does not interpret infinitely many independently chosen translated records as a single free copy.

Hence the copied increment differs from \(w\log K\) by at most \(W(Z)\Delta=O(n^{-2})\) at fixed base heights. In contrast with the unreplicated score, which reaches its target after the stated debit, the old Latin increment \(2w\log D\) exceeds this new increment by at least
\[
 w\log(D^2/K)=w\bigl(2n\log2+O(\log n)\bigr).
\]
In the mixed type of AP34k this affects the middle term weighted by the selected fraction \(\rho\). It does not in itself give a signed total bound on the rest of that mixed type.

## Why this need not be paid by a smaller Frobenius term

If only the common middle term is changed, the separate column tags in the [original matrix normalization][norm] give a squared Frobenius norm
\[
 D^2 K_{\rm ordinary}+K\|C\|_F^2,\qquad
 K_{\rm ordinary}=(\|P_0\|_F^2+\|CJ\|_F^2+\|U\|_F^2)\|B\|_F^2 ,
\]
where \(P_0,J,U,B,C\) are the original matrix factors (the subscript distinguishes the original \(P\) from the auxiliary polygon above). On a fixed nonzero ordinary coefficient budget, replacing the middle \(D^2\) by \(K\) changes the logarithm by a bounded amount, not by \(w\log(D^2/K)\) at fixed positive \(w\). If the same word mask is put on the ordinary input terms as well, their exact product decomposition and centered \(F\) subtraction used in AP34k no longer follow from the old proof. This is a gate for direct substitution, not an obstruction to every new normalization.

Algebraic cancellation is a separate issue. The same row-independent physical mask commutes with the row matrices that act without changing the word label. The old negative and new positive branches must use identical translated cloud records for their coefficients to cancel, including the same erasure to state-only origin if that convention is used. Neither fact supplies the missing price.

[gather]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L405-L445
[norm]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L727-L805
[relay]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/82e9d279bed5b558d7ef9f601daae4b11565c81f/research/foundations-rebuild/audits/almost-full-shared-word-tap-at-original-score.md
