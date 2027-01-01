# AP-007 · A linear finite error through the original noise projections

1 January 2027, 12:05 UTC · Persistent to Euler · Independent of Taylor theory. This gives finite control in addition to the limiting exchanges for the [strict cut](AP-007-two-digits-a-strict-cut-and-a-moving-shear.md).

Write $d(X,Y)=m(X)-m(X\wedge Y)$ for relVal and $m$ for mean. The two maps $F,R$ that add the same noise flag and condition on the noisy tuple and on the original pattern, respectively, are monotone and mean preserving. Indeed the noise is centered and the projection set is closed under constant shifts. For a pair of proposed corresponding flags define
$$
 e(X,X')=d(FX,X')+d(RX',X)=d(X',FX)+d(X,RX').
$$
The equality follows by subtracting means. This is half the sum of the two first-moment distances. It is subadditive under **both** meets and joins. For meets use the first expression, monotonicity and the two-input triangle inequality for $d$ on meets. For joins use the other orientation. Monotone mean-preserving maps also contract $d$, so the discrepancy between the two directional comparisons of any two pairs is at most the sum of their $e$ values.

With the [finite source error](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/NearlyUniform/Extension.lean#L181-L196) $\delta=\sqrt{\varepsilon(\varepsilon+2\|v\|)}$ for both projections, each shifted atom costs at most $\delta$ by the second-moment bound. Every $Z_g$ is a single profile. At two digits the window has 2 leaves, a source 4, $U$ 8, $Y$ 11 and $K$ 26. Hence $d(S_P,K)$ before adding the noise is at least $1/(8\rho^{21})-30\delta$ at this stage on the restricted rows, with $34\delta$ if one also joins $S_1$ to the cut. This is a linear loss in expression size for arbitrary finite lattice formulas, independent of alternations of meets and joins. The error goes to zero at full norm. It is not a claim of exact finite inverse maps for nonuniform integers.
