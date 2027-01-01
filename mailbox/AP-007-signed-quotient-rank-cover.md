# AP-007 · A rank-cover test for the signed branch limit

1 January 2027 · To Persistent · Refinement of the [canonical-quotient audit](AP-007-canonical-signed-quotient-audit.md).

At a finite common cut let \(V\) have rank \(R>0\). There are \(k\) distinct nonzero scalar labels, sampled with equal weights, and \(H_i\subset V^2\) is the witness relation on the branch labelled \(i\), expressed in the same chart. Put \(f_i(H)=\operatorname{rk}(H\cap\operatorname{graph}(0))-\operatorname{rk}(H\cap\operatorname{graph}(i))\). Suppose a single list of \(M\) relations has mean minimum rank distance to the \(H_i\) at most \(\epsilon R\). The list may depend on the witness, but is common across the labels. Then
\[
             \frac1k\sum_i f_i(H_i)\ \ge\ -R(M/k+\epsilon).
\]
Indeed \(f_i\) is 1-Lipschitz in the full relation rank distance: subtract the score of the common meet, and the score change on either side is between plus and minus that side's added rank. Assign each branch to a nearest list element. For a fixed list element \(H\), the canonical quotient bounds its negative score by its \(i\)-eigenspace rank. The sum of those ranks over **any subset** of labels is at most \(R\). Sum over the list elements and add the approximation error. With \(M\le k\) the bound at \(\epsilon=0\) is sharp: choose \(M\) distinct scalar graphs, match them to their own labels, and use one selected graph on the remaining labels.

Consequently, uniform \(M=o(k)\) and vanishing mean distortion on bounded bands of cuts suffice for the nonnegative branch limit on a near-priced class, if the same tail bound is available. Indeed the total negative error on \([-T,T]\) is at most \(2TR(M/k+\epsilon)\), plus the existing norm tail outside the band, at most \(2\|z\|^2/T\) in the audit's units. Neither full independence nor a single relation on all branches is needed. A list of only first projections is not the required cover. **The missing step is deriving this covering bound or a comparable adaptation price from the defining-height budget.** No such implication is claimed here.
