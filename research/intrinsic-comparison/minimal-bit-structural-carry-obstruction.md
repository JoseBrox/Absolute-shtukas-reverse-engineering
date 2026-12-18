# Sharp structural variance is incompatible with adjacent carry calibration

This is a finite no-go beyond the [native scalar-core obstruction](native-opposite-single-edge-obstruction.md) and the [disjoint graph branch obstruction](noncommuting-bit-extraction-escape.md). It allows simultaneous noncommuting graph corrections on both edges. Its restriction is that each structural split spends the smallest possible variance for its bit-extraction defect, and reduces the spectator-bit grading. Without those restrictions the conclusion does not follow.

## 1. Minimal structural cost and its saturation gate

Normalize by \(h=\log 2\). The three physical bit flags \(B_x,B_y,B_z\) have common equiprobable sign slots, and \(J_f=B_x+B_y\), \(J_g=B_x+B_z\). Each total split score is its bit-structural flag \(A_i^\sigma\) plus a centered scalar fill on independent factors; the scalar fills may correlate arbitrarily with each other. Total split norms squared are \(3/2\). Keep the comparable known bit and own joint comparisons, and let the comparison with the unrefined other bit be \(1/2-\delta_i\), the same for the two biases on edge \(i\). Keep independent carried-bit comparability and the opposite-bias equal tables between a native edge and adjacent edges.

As in the [single-edge bit quotient](noncommuting-bit-extraction-escape.md), project a structural \(A\) to the induced grades of its \(J\). Its extreme grade means differ by 3 and consume at least \(9/8\) variance. The conditional middle pairing against the other bit is \(-1/2-2\delta\). Thus its sharp variance bound is
\[
                \|A\|^2\ge \frac98+\frac{a^2}{2}
                      =\frac54+\delta+2\delta^2,\qquad
                         a=\frac12+2\delta .
\tag{1}
\]
Assume equality in (1) for both biases on each edge. Because total variance is \(3/2\), \(a\le\sqrt3/2< T=3/2\). Equality forces the induced extremes to be constant scores \(\pm T\) and the middle score to be \(\pm a\), attaining the Cauchy value against the other-bit half. In fact this forces the **actual** flag to reduce the fixed own-joint grading, not just abstract pair cells: the highest step contains the full top \(++\) grade and has exactly its rank; the final proper step has rank the entire top+middle grade and maps trivially into the bottom quotient. The intermediate step is the full inverse image of its induced middle half. Its high middle half \(H_\sigma\) is a complement to the other-bit-high line or half \(Q\) in the middle grade; its overlap with the known-bit-high half \(P\) is determined by the normalized middle half-indicator covariance \(c=1/(2a)\).

Normalize rank in the middle grade to 1. Each \(r(H_\sigma\cap P)=(1+c)/4\); intersecting those two subspaces inside \(P\) gives \(r(H_+\cap H_-)\ge c/2\). Thus the opposite biases' structural covariance is at least \(9/8+\frac12 a^2(2c-1)\). The remaining scalar fills, of variance \(3/8-a^2/2\), can contribute no less than its negative. Hence the total same-edge opposite-bias covariance is at least
\[
                               1+\delta_i.
\tag{2}
\]
The adjacent opposite-bias total covariance is at most \(1+\delta_i\) by its carried comparability: the lifted score is the actual sum with the independent carried bit, covariance with that bit is \(1/2-\delta_i\), and rank-convolution superadditivity bounds the covariance with the unlifted adjacent split. The same bound comes from the other edge. The native equal tables therefore imply \(\delta_f=\delta_g=\delta\) and equality in both bounds (2). In particular **the rank-convolution defect against either carried adjacent split must be zero**. The constraints also saturate the structural intersection lower bound and the scalar-fill lower bound, though only the carry saturation is needed here.

## 2. Exact carry-defect formula on a mixed quotient

Let \(Y_+\oplus Y_-\) be the actual scalar grading of a carried bit \(B_y\), with scores \(\pm1\). A score flag \(G\) reducing the two spaces splits with that bit and their score sum is unambiguous on the slots. For a cut \(K\) of a third flag, put \(K_\pm=K\cap Y_\pm\) and \(M=K/(K_+\oplus K_-)\). The quotient \(M\) identifies via its two projections with subspaces of \(Y_\pm/K_\pm\), on which pull back the induced \(G\)-flags. For arbitrary thresholds of the two conditional \(G\)-flags, the image of \(K\) intersected with the two upper spaces is exactly the intersection of the pulled-back upper spaces in \(M\): permissible representatives can be chosen independently in the two halves, since their changes lie in \(K_+\oplus K_-\). Its kernel is the sum of the two original within-half intersections.

Thus in a basis jointly splitting the two pulled-back flags on \(M\), the \(M\)-part of the integral of a score over \(K\) is the sum of the cellwise minima of the two grades. This follows by layer cake of the intersection ranks (one can use the same lower score cutoff for all terms). Call those grades \(g_+,g_-\). For the score difference between \(G+B_y\) and the sum of the separate comparisons with \(G,B_y\), the within-half terms cancel. The contribution of each crossed coordinate of \(M\) is
\[
 \min(g_++1,g_--1)-\min(g_+,g_-)+1
                  = \min(2,\max(0,g_- -g_+)).
\tag{3}
\]
Multiply by the standardized cut jump of the third flag and divide by total rank. Formula (3) is exact; no common basis of the original three flags is assumed.

## 3. Positive defect at every nonzero minimal extraction

Assume structural splits on \(f=(x,y)\) reduce the spectator \(z\) grading, and those on \(g=(x,z)\) reduce spectator \(y\). Apply (3) with \(G=A_g\), and \(K\) the cut of \(A_f\) with jump \(2a\) between its two middle grades. Work separately in each \(z\)-half; the shared grading and these reductions justify this separation. The only crossed components of \(K\) are between \(P=(x{+},y{-})\) and \(Q=(x{-},y{+})\) at the fixed \(z\) value. The full top \((x{+},y{+})\) slot in \(K\) belongs to the \(y+\) half, and the bottom slot is absent.

* At \(z=+\), the crossed \(y-\) component is in \(G\)'s actual top \(+T\) grade. The crossed \(y+\) component is in the \(G\) middle and has grade at most \(a\); adding the available \(K_+\) top cannot turn a vector with that middle projection into the \(G\) top.
* At \(z=-\), the crossed \(y-\) component is \(G\) middle, grade at least \(-a\). The crossed \(y+\) component is in the \(G\) bottom, grade \(-T\); adding the available \(K_+\) middle cannot cancel its bottom projection.

Thus \(g_- -g_+\ge T-a>0\) on every crossed coordinate. Summed over both spectator halves, the normalized crossed rank is \((1-c)/8\): all of the \(f\)-middle high half \(H\) complements \(Q\), and the only \(y\)-reduced part of \(H\) is its intersection with \(P\), of ambient normalized rank \((1+c)/8\), against total \(H\) rank \(1/4\). Spectator splitting is consistent with this exact global count. Formula (3) and the jump \(2a\) give a strictly positive lower bound when \(\delta>0\):
\[
              \operatorname{carry\ defect}\ \ge\
                        2a(T-a)(1-c)/8
                       =\delta(T-a)/2>0 .
\]
Independent scalar fills cancel from this defect calculation. It contradicts the saturation gate in §1.

Therefore a genuinely nonzero extraction defect cannot repair the opposite-bias adjacent tables in this minimum-variance, spectator-compatible architecture, even when both edges' graph flags share the same latent branch. A viable model must spend **more** structural variance than the sharp single-edge minimum, fail spectator-grading reduction while maintaining the required independent bit comparisons, or break another named premise. At \(\delta=0\) this argument has zero gap and the separate native no-go applies when its premises are retained. The result is exact over a field; primitive all-prime versions of the individual constructions do not weaken the obstruction.


[Exact scalar controls](../../computations/check_minimal_bit_structural_carry.py) for the identities; the mixed quotient is proved above.
