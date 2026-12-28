# Sharp single-letter benchmark for the four-reading Latin obstruction

For the four readings of [AP-007.34k, §17](../print/equations-on-copied-words.tex#L814), the minimum of the total conditional entropy for one three-bit letter is exactly \(h_2(3/8)\) bits. The same per-letter minimum holds for products of independent coordinatewise Latin operations. This is not a sharp result for arbitrary Latin operations on whole words.

Let \(X,Y\) be independent uniform three-bit letters and \(Z=X*Y\) for any Latin operation. For each balanced reading \(f\), the three bits \(f(X),f(Y),f(Z)\) are fair and pairwise independent. Any binary law with those pair marginals is determined by the bias of their XOR: the probability of a triple depends only on its parity. Thus the optimal conditional prediction of \(f(Z)\) is \(f(X)+f(Y)+s_f\) modulo two for a fixed \(s_f\), with error probability \(\epsilon_f\le 1/2\) independent of the two conditioning bits. Its conditional entropy is \(h_2(\epsilon_f)\).

The predictions for \(a,b,c,e\) can all be right only when they satisfy \(e=c+ab\). Their discrepancy is
\[
 a(X)b(Y)+a(Y)b(X)+\text{an affine function of }a(X),a(Y),b(X),b(Y).
\]
The two cross terms are a nonsingular bilinear pairing between two independent fair two-bit strings. Summing the parity sign over one string leaves just one value of the other string, so its bias has absolute value \(1/4\), even after the affine shift. Therefore the four predictions disagree with the required relation with probability at least \(3/8\), and \(\sum_f\epsilon_f\ge3/8\). Choose \(u_f\le\epsilon_f\) summing to \(3/8\). Monotonicity on \([0,1/2]\) and the chord bound \(h_2(u_f)\ge (8u_f/3)h_2(3/8)\) give the lower bound. Bitwise XOR has zero errors for \(a,b,c\); for \(e\) the crossed terms disagree with probability \(3/8\), giving equality. Conditional entropies add for product operations, since the independent input letters and their output readings then form a product law.

The unrestricted whole-word law need not be a product, so this argument does not replace the author's uniform \(>n/14\) result in that setting. The benchmark concerns this Latin compatibility requirement only, not all implementations of the equations.

## A stronger uniform whole-word constant

The mask-information part of AP34k gives, with \(s=\delta_a+\delta_b+\delta_c+\delta_e\), \(d_0=\delta_a+\delta_b\), and \(\delta_a\le\delta_b\),
\[
 \frac1n\sum_j\mathbb E h_2(p_j)\ge\tfrac12-s/(2n),
 \qquad
 \frac1n\sum_j\mathbb E F(p_j)\le (s+d_0)/n\le 2s/n
\]
for the author's scalar function \(F\) and actual conditional probabilities \(p_j\). Improve the scalar step by using \(F\circ h_2^{-1}\) on \(0\le p\le1/2\), and symmetry on the other half. It is increasing and convex. Indeed, write \(t=p(1-p)\); differentiating gives
\[
  \frac{-F''(p)}{-h_2''(p)}=\frac{t(11+t)}{(2+t)^2}.
\]
This increases with \(t\), and hence with \(p\) up to \(1/2\), since its derivative in \(t\) is \((22-7t)/(2+t)^3>0\). As both first derivatives vanish at \(1/2\), \(F'/h_2'\) is the \(-h_2''\)-weighted average of this ratio over \([p,1/2]\). It is nonnegative and increases with \(p\), giving the asserted convexity; extend to the endpoints by continuity.

If \(s\le3n/40\), the mean entropy is at least \(37/80\). But at \(p_*=979/10000\) we have \(h_2(p_*)<37/80\) and \(F(p_*)>3/20\). These strict comparisons follow, respectively, from
\[
10000^{10000}<2^{4625}979^{979}9021^{9021},
\qquad
10979^{979}19021^{9021}<2^{8500}10000^{10000},
\]
both checked by exact integer arithmetic. Jensen's inequality gives mean \(F>3/20\), contradicting the second mask bound. Thus every whole-word Latin operation in the original theorem has total entropy strictly greater than \(3n/40\) bits. The sharp coordinatewise benchmark above is a separate statement inside the same entropy family. The one-letter lower bound and the unrestricted whole-word lower bound use only pairwise independence and uniformity of the full input–output words, as in the original chain argument; they therefore hold also for randomized couplings with these marginals.

### Weighted refinement

The same argument gives the stricter whole-word bound \(0.07619n\).
Weight the binary-entropy deficit in the variational step by
\(\lambda=3/4\). Minimizing \(qz+\lambda(1-h_2(q))\) over \(q\) gives
\(\lambda[1-\log_2(1+2^{-z/\lambda})]\).
The resulting inequality is
\[
  \delta_c+\delta_e+(1+\lambda)d_0
      \ge \sum_j\mathbb E F_\lambda(p_j),\qquad
  F_\lambda(p)=\lambda[1-p\log_2(1+p^{1/\lambda})
                      -(1-p)\log_2(1+(1-p)^{1/\lambda})].
\]
The Hessian ratio is \(p(1-p)[r(p)+r(1-p)]\), where
\(r(u)=u^{1/3}(7/3+u^{4/3})/(1+u^{4/3})^2\).
Writing \(y=u^{4/3}\), direct differentiation gives
\[
 r''(u)=\frac{y^{-5/4}(-14-166y+286y^2+54y^3)}{27(1+y)^4}<2.
\]
For the bound, the numerator polynomial is convex, hence bounded above
on \([0,1/2],[1/2,3/5],[3/5,1]\) by its respective endpoint maxima,
which are negative, \(1.024\), and \(160\). On the second interval
\(y^{-5/4}<3\) and on the third \(y^{-5/4}<2\), giving the asserted
strict inequality. Also \(r(1-p)\ge 2^{-1/3}(5/6)>5/8\) for
\(p\le1/2\). The derivative of the Hessian ratio is consequently at
least \((1-2p)[r(p)+r(1-p)-2p(1-p)]\ge0\), by integrating \(r''<2\)
between \(p\) and \(1-p\). The same weighted-average proof as above
gives convexity after composing with \(h_2^{-1}\).

At \(p=3911/40000\), one has \(h_2(p)<0.461905\) and
\(F_{3/4}(p)>0.1333325\). For reproducible rational bounds, use
\(4504401552637/10^{14}\) and \(87180591086327/10^{14}\) as upper
bounds for \(p^{4/3}\) and \((1-p)^{4/3}\) (cube and compare).
Bound natural logarithms for \(x\ge1\) by the first 100 terms of
\(2\sum_{j\ge0} t^{2j+1}/(2j+1)\), \(t=(x-1)/(x+1)\), with upper
remainder \(2t^{201}/(201(1-t^2))\). Using the lower bound for
\(\log 2\) in the two denominators certifies both strict comparisons.
If \(s\le0.07619n\), the mean entropy is at least \(0.461905\);
Jensen then forces a mean \(F_{3/4}\) above \(0.1333325\), while the
left side divided by \(n\) is at most \((7/4)s/n\le0.1333325\).
