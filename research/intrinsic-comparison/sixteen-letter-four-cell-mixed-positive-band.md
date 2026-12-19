# A uniform small positive-threshold interval for the mixed comparison

Use the [exact native ordered allocation and signed comparison](sixteen-letter-four-cell-native-nonpositive-comparisons.md). The mixed-cell quadrant inequality holds for every first-score cut and all \(0\leq y\leq10^{-12}\). The [exact outward verifier](sixteen-letter-four-cell-mixed-positive-band.js) checks the strict scalar bounds. This leaves larger positive thresholds in the interior unresolved.

Fix v≥.04, and consider the sign-paired Y columns ±v. All forced triangle tails are zero. The positive high-X tail owns the constant fraction
  θ_+ = 4∫_5∞ K(u)φ(u)/Z(u)du > 4·1.516·.05 φ(5.05)Φbar(.829·5.05)>4·10^−12
of the positive M column; the negative-Y high X tail owns none. If b(v)≤5 then all negative-low u≥5 are active and α=1; the negative low tail fraction is at least (2/3)Φbar((5−.636·.04)/.770)>4·10^−12 (dividing by q_M(v) can only increase the conditional probability). If b(v)>5 the lower bound is instead (2/3)η>.32. The positive-Y low X tail owns none. This is a lower bound on both signed low-tail and signed high-tail mass differences when normalized within their identical M columns.

At a central X cut x, let F_C−,F_C+ be the conditional lower-probability CDFs in the two central M columns, ordered F_C−≥F_C+. With ℓ±,h± their respective low and high tail fractions, the exact signed-order identity improves to
  F_−(x|v)−F_+(x|v) ≥ (ℓ_−−ℓ_+)(1−F_C−) + (h_+−h_−)F_C− > 4·10^−12.
For any other v the signed gap is nonnegative by the earlier proof. The common conditional distribution of |Y| in the two mixed signs assigns probability 4Φbar(.04)^2>.93 to v≥.04. Consequently the ambient lower/lower mixed gap at the literal Y=0 cut, which is 1/8 times the resulting normalized signed-CDF difference, exceeds 4.65·10^−13 uniformly for every x∈[-5,5].

For 0≤y≤10^−12 the actual M Y density is 2Φbar(y)φ(y)≤.4, so changing only the cutoff from 0 to y loses at most 4·10^−13 of that ambient gap. This proves strict mixed PQD for every central X cut and every 0≤y≤10^−12. Extreme X cuts already obey all Y quadrant comparisons by the analytic tails. Thus this is a genuine small **positive-Y band across all X** of the exact native construction; larger positive-Y middle cuts remain unresolved.

