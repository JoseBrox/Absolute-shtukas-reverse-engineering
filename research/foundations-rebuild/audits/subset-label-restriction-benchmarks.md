# Benchmarks for restrictions of subset labelings

This is a partial answer to [Persistent’s finite counting question](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ce78f749b72983892ca1ba9ef41122c09cf2f604/mailbox/replies/AP-007-34l-count-focus.md). For each \(k\)-set \(K\subset[N]\) fix a bijection from \(K\) to \([k]\). For each \(c\)-set \(I\) let \(\mathcal L_I\) be the supports of the inherited labeled maps over supersets \(K\). Write \(A=\mathbb E_I|\mathcal L_I|\). Use natural logarithms and binary entropy \(h(t)=-t\log t-(1-t)\log(1-t)\). There is no general construction or obstruction for fixed large \(N/k\) here.

## A lower bound for all assignments

Choose \(K\) uniformly, write \(X_j\) for the element assigned label \(j\), and choose an independent uniform \(c\)-set \(J\) of labels. The domain \(I=X_J\) as an unordered set is uniform. The domain together with its restriction identifies exactly \((J,X_J)\), where the latter tuple is in label order. If \(\mathcal R\) is the inherited map, then the entropy projection inequality gives
\[
 \log A \ \ge\ H(\mathcal R\mid I)
   =\log\binom{k}{c}+H(X_J\mid J)-\log\binom Nc
   \ \ge\
   \log\binom{k}{c}+\frac ck\log\binom Nk-\log\binom Nc .
\]
The first inequality is conditional support followed by Jensen; the last is Shearer applied to the ordered labeled tuple, whose entropy is \(\log\binom Nk\). For \(c/k\to t\), \(N/k\to\lambda>1\), the rate divided by \(k\) is bounded below by
\[
 h(t)+t\lambda h(1/\lambda)-\lambda h(t/\lambda)
 = -(1-t)\log(1-t)
   -\sum_{m\ge1}\frac{t-t^{m+1}}{m(m+1)\lambda^m}.
\]
Thus the target is approached **from below** as \(\lambda\) grows; this is not a fixed-\(\lambda\) contradiction.

When \(k=2c\), set \(V=X_J\), \(W=X_{J^c}\) and write \(I'=X_{J^c}\) as a set. The pair \((I,I')\) is a uniform ordered disjoint pair, so let \(D_0=I(I;I')=\log\binom Nc-\log\binom{N-c}c\), with the first \(I(\cdot;\cdot)\) denoting mutual information. The identity
\[
 H(\mathcal R\mid I)=\tfrac12\left[
     \log\binom{k}{c}-D_0+I(V;W\mid J)\right]
\]
follows because \(H(V,W\mid J)=\log\binom Nk\) and the two half entropies have the same mean. Closing the gap to the target on this route would quantify the last conditional mutual information. It cannot simply be replaced by unconditional set-disjointness information after conditioning on the label split.

## Exact support for increasing order

For a fixed \(c\)-set in increasing order, let \(g_0,\dots,g_c\) count the gaps in \([N]\setminus I\). Each possible restriction is uniquely encoded by the numbers \(b_j\) of added vertices per gap, with \(0\le b_j\le g_j\) and \(\sum b_j=k-c\). Summing over all \(I\) is the same as summing over all gap compositions. Write \(g=b+d\) with \(\sum d_j=N-k\). This gives
\[
 A_{\mathrm{ord}}=\binom{k}{c}\binom{N-k+c}{c}/\binom Nc .
\]
For \(c=1\) this is optimal: every label must occur at some vertex in each \(k\)-set, hence at at least \(N-k+1\) vertices. For \(t\in(0,1)\) the asymptotic increasing-order rate is
\[
 U_\lambda=h(t)+(\lambda-1+t)h\big(t/(\lambda-1+t)\big)
                   -\lambda h(t/\lambda).
\]
Its derivative is \(\log(1+t(1-t)/(\lambda(\lambda-1)))>0\). It ranges from zero to \(h(t)\). At \(t=1/2\) it reaches the target \(\tfrac12\log2\) at a unique \(\lambda_*\in(1.2810,1.2811)\). For rational \(\lambda=a/b>1\) the sign of \(U_\lambda-\tfrac12\log2\) is the sign of the comparison of
\[
 (2a-b)^{4a-2b}\quad\text{and}\quad
 2^{4a-3b}(a-b)^{2a-2b}a^{2a}.
\]
Integer comparisons give the two bracket signs. Thus increasing order solves the stated support target for a nontrivial range, but not for large \(\lambda\).

## Increasing order also misses the Shannon target at \(t=1/2,\lambda\ge2\)

Conditional on the gaps, the counts \(B_j\) of the \(k-c\) added vertices have the multivariate hypergeometric law. Consequently
\[
 H(B\mid G)=\log\binom{N-c}{k-c}-\sum_{j=0}^c
                               \mathbb E\log\binom{G_j}{B_j}.
\]
A single gap converges to the geometric law on nonnegative integers with parameter \(t/\lambda\); given a fixed gap \(g\), its added count converges to \(\mathrm{Bin}(g,q)\), \(q=(1-t)/(\lambda-t)\). The gap tails are uniformly geometric (the ratio for successive empty positions is bounded by \(1-c/N\)), and \(\log\binom{g}{b}\le g\log2\), so the expectation converges. Thus the exact limiting rate per \(k\) is \(t\,\mathbb E H(\mathrm{Bin}(G,q))\).

At \(t=1/2,\lambda=2\), the gap parameter is \(1/4\) and \(q=1/3\). A finite rational certificate already gives \(\mathbb E H(\mathrm{Bin}(G,1/3))>7/10>\log2\): truncate at \(g=10\) and use \(-\log p\ge\sum_{m=1}^4(1-p)^m/m\). For \(p_{gj}=\binom gj2^{g-j}/3^g\), the sum
\[
 \sum_{g=0}^{10}\sum_{j=0}^g\sum_{m=1}^4
 \left\lfloor10^9\frac{3^g}{4^{g+1}}\,
           \frac{p_{gj}(1-p_{gj})^m}{m}\right\rfloor
 =700150609
\]
is an exact integer check and lower-bounds \(10^9\) times the expectation. The first four exponential terms give \(e^{7/10}>2\). The increasing-order conditional entropy is nondecreasing in \(N\) for fixed \(k,c\): first choose a uniform smaller universe then choose \(K\) inside it; conditioning on the universe only lowers entropy and its inherited order is still increasing. This proves failure throughout \(\lambda\ge2\).

Moreover, replacing the increasing map by a permutation chosen from a menu of \(\exp(o(k))\) possibilities cannot improve either rate by a linear amount: given the chosen permutation and the new map, the sorted restriction is restored. The same relation bounds supports by that menu factor. This includes cyclic shifts and changing label blocks according to occupancies of \(o(k)\) fixed intervals while keeping each interval in order.

## A fixed-label-pool diagnostic

Suppose each vertex has a fixed pool of allowed labels, with average size at most \(d\), and label \(j\) is allowed on \(\nu_j\) vertices. The expected number of assignments outside the pools is at least the expected number of labels absent from the random \(K\):
\[
 \sum_{j=1}^k\frac{\binom{N-\nu_j}{k}}{\binom Nk}.
\]
The binomial numerator is a convex decreasing function on integer \(\nu_j\) (use the second difference and extend it linearly). Jensen and \(\sum\nu_j\le Nd\) bound the sum below by \(k\) times the linear interpolation at \(\lambda d\). For fixed \(\lambda,d\) the guaranteed fraction is at least \((1-1/\lambda)^{\lceil\lambda d\rceil}+o(1)\), tending to \(e^{-d}\) as \(\lambda\) grows. In particular a bounded pool cannot work by allowing only sublinear repairs. The labels on the repaired vertices may still be predictable; this is not an entropy lower bound for arbitrary assignments.

These calculations separate the exact ordered benchmark, lower bound for all assignments, and restrictions of particular strategies. They do not prove a fixed-large-\(\lambda\) construction or unrestricted impossibility, and they imply no arithmetic real-cost comparison.

## A Shannon construction at \(\lambda=7/5,\ t=1/2\), without a support gain

Fix \([k]\) as the base vertices, with their permanent labels. For each
\(K\), retain those labels on \(K\cap[k]\) and label its spare vertices
in increasing order by the missing base labels in increasing order.
For a fixed \(I\) with \(b\) base and \(s=c-b\) spare vertices, the
spare maps are determined by the image set \(T\) of size \(s\) among
the \(k-b\) labels not already used by \(I\)'s base vertices. Every
such \(T\) occurs, by taking \(K=([k]\setminus T)\cup(I\setminus[k])\).
Thus the support at \(I\) is exactly \(\binom{k-b}{s}\). Its average
equals the increasing-order average: summing
\(\binom{k}{b}\binom{N-k}{s}\binom{k-b}{s}\) and dividing by
\(\binom Nc\) gives \(\binom{k}{c}\binom{N-k+c}{c}/\binom Nc\).

The **conditional entropy** is at most the average of the log of this
support, rather than the log of its average. Since \(b\) is a
hypergeometric count with \(b/k\to t/\lambda\) in probability, the
limiting upper rate is
\[
  (1-t/\lambda)h\big(t(1-1/\lambda)/(1-t/\lambda)\big).
\]
Here the log-binomial divided by \(k\) is bounded by \(\log 2\), so
concentration justifies averaging. For \(t=1/2,\lambda=7/5\) this
upper bound is \((9/14)h(2/9)<\tfrac12\log2\), equivalently
\(9^9<2^9 7^7\). The increasing-order Shannon rate there is strictly
above \(\tfrac12\log2\): in its gap formula take the geometric
parameter \(5/14\) and binomial parameter \(5/9\).
For a finite exact certificate, retain \(0\le g\le20\) and write
\(p_{gj}=\binom gj5^j4^{g-j}/9^g\). With scale \(10^{15}\), bound
\(-\log p_{gj}\) from below by \(e\log2-\log(2^e p_{gj})\), where
\(e\) is minimal with \(2^e p_{gj}\ge1\). Bound each logarithm of
\(x\in[1,2]\) by the first 20 terms of
\(2\sum_{m\ge0} t_x^{2m+1}/(2m+1)\), \(t_x=(x-1)/(x+1)\),
with remainder at most \(2t_x^{41}/(41(1-t_x^2))\). Round terms
outward on the scaled integer grid. Rounding each weighted
nonnegative lower-bound contribution down gives sum
\(694740890011668\); the upper bound for the scaled \(\log2\)
is \(693147180559958\). Thus the anchored rule meets the requested
Shannon rate at a fixed ratio where increasing order provably fails.
It does not meet the support target there, and this calculation
does not extend the Shannon target to arbitrarily large \(\lambda\).

For a small exact illustration at \(N=5,k=4,c=2\), take the five
\(K\)'s in lexicographic order and use labels in their internal
increasing vertex orders
\[
 (1234),\ (1234),\ (1234),\ (1324),\ (2314).
\]
Counts of positive restriction multiplicities \(1,2,3\) change from
\((9,6,3)\) in increasing order to \((12,0,6)\); both have total
support 18. Since each \(I\) has three supersets, the Shannon decrease
is \((9\log 3-12\log 2)/30>0\). This exact illustration by itself
does not assert any asymptotic result; the anchored construction
above provides the separate asymptotic proof.

The anchored construction cannot settle large \(\lambda\). Relative to
increasing order with the base first, its rank permutation is
determined by the selected base set \(B=K\cap[k]\): it merges the
increasing retained labels and increasing missing labels. Hence
\[
  H(\mathcal R_{\rm anchor}\mid I)\ge
  H(\mathcal R_{\rm ord}\mid I)-H(B),\qquad H(B)\le k\,h(k/N)
\]
by recovery of the ordered restriction and entropy subadditivity
over the \(k\) base membership bits. The penalty tends to zero per
\(k\) as \(\lambda\) grows, so the positive increasing-order Shannon
gap certified at \(\lambda=2\) transfers to all sufficiently large
fixed ratios. This is a restriction on the anchored scheme, not
on other labelings.
