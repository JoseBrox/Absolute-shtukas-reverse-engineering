# Half of the native quarter center with complete literal second-score panels

The [complete second-score construction](sixteen-letter-full-second-score-panels-with-quarter-exteriors.md) has a stronger quarter reference. It keeps both exact native exterior submeasures \(U\le-5\) and \(U\ge5\), and keeps **one half** of the native central joint measure. The other half of the center is the product of its residual marginals. The complete literal second-score vector on every sign word, all opposite marked products, the two rooted transports, and the named disjoint fine spectators still hold. The change in literal input is explicit: the new rank is reversed **conditional on the private quarter output**, not unconditionally as in the earlier anti-quantile.

## The correct contextual comparison

Let \(Y'\) denote the quarter coordinate of the private literal second-score panel and \(Y\) the actual physical literal quarter sum. They are independent and have the same literal quarter marginal \(\kappa\). Given \(Y'=y\), sample \(U\) from its new conditional law by ranking the actual \(Y\) in reverse order and reading that conditional quantile. At finite atoms use exact rational rank intervals. For an upper first-score cut write \(g(y)=\Pr(U>t\mid Y'=y)\). At second-score cutoff \(d\), put \(b=\kappa(Y\le d)\) and \(A=\mathbf1_{Y'>d}\). In this coupling the conditional literal intersection is \((g-b)_+\), so the required difference is
\[
  \Delta(g)=\mathbb E[Ag]-\mathbb E[(g-b)_+].
\]
The same difference can be written
\[
  \Delta(g)=
  \mathbb E[(1-A)(1-g)]-
  \mathbb E[((1-g)-(1-b))_+].
\]
The threshold \(b\) here is from the **whole literal margin**, not the center.

Let \(r(y),l(y)\) be the accepted native conditional probabilities of the upper and lower exterior first scores. Write \(c=1-r-l\), and use \(\mathbb E_C\) for expectation under \(\kappa_C=c\,\kappa/\mathbb E c\) when the center has positive mass. If \(k(y)\) is the accepted native central upper probability at \(t\), and \(\alpha=\mathbb E_C k\), the new probability is
\[
  g=r+cw,\qquad w=(1-\lambda)\alpha+\lambda k,\qquad \lambda=1/2.
\]
The exterior measures and entire marginal of \(U\) remain unchanged. The earlier [exterior quadrant comparisons](sixteen-letter-full-second-score-panels-with-quarter-exteriors.md#quadrant-comparison-at-the-native-quarter-exteriors) give
\(\mathbb E[Ar]-(1-b)\mathbb E r\ge0\) and
\(\mathbb E[(1-A)l]-b\mathbb E l\ge0\).

## A general lemma and its two uses

On any probability space let \(0\le k\le1\) have mean \(\alpha\), and let an event \(A\) have probability \(1-\beta\). If \(w=(1-\lambda)\alpha+\lambda k\) and \(0\le\lambda\le1/2\), then
\[
 \mathbb E[Aw]\ge\mathbb E[(w-\beta)_+].
\]
Indeed set \(\ell=(1-\lambda)\alpha\) and \(h=\ell+\lambda\). Convexity bounds the right-hand side by \(\alpha(h-\beta)_++(1-\alpha)(\ell-\beta)_+\). On the left use \(\mathbb E[Ak]\ge(\alpha-\beta)_+\), giving \(\ell(1-\beta)+\lambda(\alpha-\beta)_+\). For \(\beta\le\ell\) the inequality follows directly from \(\mathbb E[(1-A)(1-w)]\ge0\); for \(\beta\ge h\) the right-hand side is zero. In the middle range the difference of the displayed bounds is minimized at \(\beta=\alpha\), where it is \(\alpha(1-\alpha)(1-2\lambda)\). Taking \(k=1-A\) and \(\beta=\alpha\) shows sharpness for this general lemma. It is not an upper bound for the actual native quarter table.

Put \(b_C=\kappa_C(Y'\le d)\). If \(b\ge b_C\), convexity gives \((g-b)_+\le r(1-b)+c(w-b)_+\). The resulting lower bound for \(\Delta(g)\) is the nonnegative upper exterior reserve plus the center term, which is nonnegative by the lemma at \(b_C\) and \((w-b)_+\le(w-b_C)_+\). If \(b<b_C\), use the complementary formula for \(\Delta\), with \(1-g=l+c(1-w)\). Now \(1-b>1-b_C\). The lower exterior reserve and the lemma on the complementary event give the inequality. A zero-mass center needs no construction. At the two exterior first-score ranges the reference is unchanged and the native exterior inequalities apply directly.

## Exact finite panels and the input change

In finite rational tables retain the two exterior seams as cut boundaries and reproduce the literal quarter-sum marginal. Monotone quantile projection of the native table preserves the proved exterior comparisons; rational approximation may be done with that fixed marginal and all finite exterior comparisons as linear constraints. Use the exact half product of the residual central marginals and the exact half of the finite central joint table. The lemma is finite and applies with ties at every displayed threshold. Insert the actual conditional reversed rank using rational overlap lengths of its literal-input and conditional-output rank intervals.

The quarter output is the quarter coordinate of the unchanged full private literal panel. Its new first score uses only that coordinate, the actual two quarter endpoints, and local ranks. The disjoint fine spectators and opposite tuples remain genuine products, and the active rooted branch transports both the actual literal input and the carried private output. Inactive negative anchors are nonquarter and unchanged. This is a different physical quarter coupling from the original **unconditional** reverse rank. It retains half of the native center and both exterior joint submeasures, but neither a full native center nor arbitrary joint adjacent first- and second-score comparisons.
