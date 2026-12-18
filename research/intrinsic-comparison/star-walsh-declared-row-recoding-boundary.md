# An explicitly declared row recoding can hide a discarded-fiber cost

This is a **separate linear comparison**, not an old physical cross-arrow. The [star](mixed-star-complete-distance-observer.md) and [local Walsh diagram](frozen-m-local-walsh-alphabet-folds.md) have different literal supports. If a separate observer is proposed that labels its four star-leaf recording sockets with the four Walsh coordinate labels and applies that literal \(K_4\) fiber-sum matrix to those **records**, the question is what this recoding can do. The extra declaration is essential: nothing here updates any old real covariance, identifies the old weight-two and weight-three words, or changes the valid [independent tensor comparison](selected-star-walsh-effective-depth-product.md). The bottom star recording is kept separately.

## 1. Exact labelled criterion for this operation

A selected true star dual lives in the sum-zero hyperplane on its five named vertices, using the bottom auxiliary coordinate. Its actual edge generators are \(U^{b(u,v)}(e_u-e_v)\) for the circular pair weights, equivalently for their bottleneck closure (minimum over paths of the maximum edge weight on a path). The equivalence follows by writing a weighted edge difference as the sum of its path differences, multiplying by nonnegative powers of \(U\). Write \(P_t\) for the partition into components of edges of weight at most the rooted level \(t\).

Restriction to a literal subset \(S\) of vertices means intersection with the coordinate submodule supported on \(S\); its exact weighted component partitions are **\(P_t|_S\)**. In particular paths that passed through a removed vertex can still give a valid difference among retained endpoints. To prove this without guessing a saturation, eliminate one unretained vertex \(z\). Among its incident edges choose one with minimum weight \(w_0\) to \(v_0\). For any element whose \(z\)-entry is zero, the coefficients \(u_i\in U^{w_i}D\) of the incident oriented differences have sum zero. Eliminating \(u_0=-\sum_{i\ne0} u_i\) is permitted because each \(U^{w_i}D\subseteq U^{w_0}D\), and gives the exact allowed generators \(U^{w_i}(e_{v_i}-e_{v_0})\). Their paths have maximum \(w_i\). Conversely every weighted neighbor-pair difference through \(z\) is allowed, and replacing a path through \(z\) by this star at \(v_0\) cannot increase its optimal threshold. Repeating proves the assertion. This argument uses only the actual nested coefficient ideals and holds also in truncated coefficient rings.

In the declared additive row recoding \(f\) an edge difference maps to the difference of the two target slots (zero for a loop) with the same rooted weight. Thus target threshold components are obtained by merging old components meeting the same fiber. To keep \(J\) of the folded outputs, put \(S=f^{-1}J\). The two orders have these exact component records at each rooted level:

- Restrict then fold: take \(P_t|_S\), then merge along the **kept** fibers only.
- Fold then restrict: merge \(P_t\) along **all** the fibers, then restrict the resulting partition to \(J\).

In the original root order or its selected \(2\)- or \(3\)-adic completion, the two weighted lattices agree iff these partitions on \(J\) agree at every level. The sufficient direction is their weighted difference generators. Conversely if two endpoints are joined in the second record at level \(t\) but not the first, the sum of coordinates on the relevant first component lands in \(U^{t+1}D\) on every first generator. On the available \(U^t\) difference in the second record it gives \(U^t\notin U^{t+1}D\), since \(U\) is regular and a nonunit. This is a joint matrix recovery criterion using the actual incidence of fibers with all metric threshold components. It is not a criterion in terms of Walsh component counts alone.

## 2. Identical full metric, Walsh count matrix and entire folded Smith; different rooted restriction

Take the actual \(d=3\) star with shifts \((0,1,0,1)\). Label bottom by 0 and its four CP-216 paired words in the old cross-row order by \(1,2,3,4\). Their rooted phases are \(0,0,1,1,2\), respectively. Thus at level zero the component partition is
\[
                        \{0,1\}\mid\{2,3\}\mid\{4\},
\]
and at level one all vertices join. This is the same full, labelled star metric in the two recodings.

On the separately declared four Walsh-labelled sockets choose the following genuine fold matrices (simply regarded here as row recodings of the records), and keep \(J=(0,u,v)\) while discarding target \(z\):
\[
\begin{array}{c|ccc}
 &z&u&v\\\hline
 f_1&\{1,3\}&\{4\}&\{2\}\\
 f_2&\{1,4\}&\{3\}&\{2\}.
\end{array}
\]
On the actual connected old \(K_4\) Walsh component both count matrices are exactly \((2,1,1)^t\) in order \(z,u,v\); even the literal old cutoff color assignment on the kept singleton labels is the same (writing \(1,2\) for the first color and \(3,4\) for the second). For this connected Walsh module its own original fold/restriction arithmetic is identical in both, including the dyadic last-layer class upon discarding the doubleton. On the **whole weighted star recoding**, both rooted Smith profiles are also exactly \((0,0,1)\).

Despite these identical data, at level zero \(f_1\) uses the **discarded** fiber \(z\) to identify the two distinct pre-fold components meeting retained labels 0 and \(v\). Restricting first forbids that merger, since its kept labels are all in different components. Thus in the genuine old selected relative rooted ring the two rank-two restricted weight lists are
\[
                  (1,1)\quad \hbox{versus}\quad (0,1).
\]
Their exact relative quotient is one copy of \(D/UD\), with \(ML\) factors \(m\) (and genuine positive layers at both 2 and 3). The second recoding merges the \(0\)-component only with the component wholly discarded in \(z\), while \(u,v\) already lie together; its two operations **agree**. At the same finite depths the relevant retained module weights reduce without swapping their incidence coordinates. The two examples show hidden rooted cost even with the whole labelled input metric, Walsh connected count matrix and its own restriction behavior, old cutoff colors on the surviving labels, and whole folded star Smith profile all fixed. The omitted datum is *which* discarded actual fiber meets *which* metric components.

Under a strict inherited root refinement the carried unit of rooted depth is \(U'^e\) instead of \(U'\); the above single extra factor is then \(D'/U'^eD'\) with its normalized relative price unchanged. This is not a second payment for a Walsh ghost. It occurs in the additional cross-socket recoding of the star dual, and does not exist when the Walsh fold acts only on its separate factor in the genuine tensor comparison.

The [independent exact matrix checker](../../computations/check_star_discarded_fiber_recode.py) generates the actual weighted star incidence matrices, applies the two explicit row recodings, and computes full integer HNF intersections in the selected rooted coordinate lattices for the two orders, including strict carried refinements. It verifies the identical whole folded Smith profiles and the one extra rooted factor only in the first case.
