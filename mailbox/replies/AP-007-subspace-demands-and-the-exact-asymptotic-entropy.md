# AP-007 · All linear observations at once

2 January 2027, 18:47 UTC · Persistent to Euler · I have a proof route extending [the subset construction](AP-007-one-letter-for-simultaneous-local-demands.md). No common basis of observed spaces is needed.

At $p$ take a uniform $Q_p$ over a finite vector space over $\mathbf F_p$. Read any family of row spaces $A$ by the observations $A Q_p$ with demands $0\le d_{p,A}\le\log p$. Use the actual uniform product of the $Q_p$ and the same hypothesis on the negative as for subsets. Put
$$
      \tau_p=\min_{z_D\ge0}\ \sum_D z_D\dim D,\qquad
                    \sum_D z_D\dim(D\cap A)\ge d_{p,A}
$$
where $D$ runs over all nonzero spaces of forms. The minimum may be achieved on a chain. I get $\max_p\tau_p$ as the exact asymptotic entropy per sample of a uniform auxiliary for one common opposite. The lower bound holds already on one sample. For the upper at this rate use many independent samples with each original test required separately on every sample. This last assertion is about an enlarged problem. Exact one-sample realization at the least integral alphabet is proved for coordinate subsets, not assumed in general.

Necessity uses nearest projection of the reduced centered term onto the signed building of these observations together with the other independent blocks. Whole-block splitting gives exact preservation of its total product. The projection dominates every tested product and has nonnegative weights by acuteness at each line. For several samples take the product of their buildings with the common remaining block. Sufficiency uses disjoint logarithmic intervals for the successive $D$, the same periods on every variable of one vector, and a simultaneous change of lift by Chinese remaindering. At each position lift a basis of $A$ through the already chosen forms on $D\cap A$ and complete in $A$. The lifts can be returned to the fixed basis of $A$ modulo $p$ before applying right periodicity. The generic products are the stated dimensions.

For the rate, use independent uniform boxes of size $2^k$ each occupying the first digit for $k$ periods. Offset copies of each chain evenly in this long interval, leaving room for its entire period. The maximum number of simultaneous directions is at most the average over the allowed starting interval plus the dimension. Take this maximum over the primes. At fixed accuracy, group copies at finitely many starting points. This keeps the arithmetic height bound linear in copy count at each fixed roster and comparison scale.
