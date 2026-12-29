# The local log-volume axioms leave a continuous profile-scale choice

**G2840.** In each fixed number field, the pinned source construction yields an admissible \(\operatorname{LocalLogVolumeFamily}\) in a continuous interval of different normalizations, all with the same zero-profile arithmetic data. They differ on one fixed nonzero labelled row. This is nonuniqueness **of the stated axiom package with the literal numerical labels held fixed**. The source's own fair-coin normalization **cancels this particular freedom**. Thus it does not show that the normalized model is nonunique, that a fixed chosen family gives ambiguous readings, or that any of the source theorems fails.

## 1. Quantitative slack already in the source construction

Use the construction in pinned [Gaussian/Main.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Main.lean#L134-L146). It takes a common invariant generalized mean of the global and primewise slopes. The [Gaussian log-volume definition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean#L132-L152) asks for a particular lower-tail test at variance 12. On the row \((1,1)\) write \(M(t)\) for the value with labels \((\xi,1),(0,t)\), in any fixed source frame, where the profile coefficients \(\xi\) have that variance. The required bound is
\[
                        M(0)-M(-5)\ge e^{-5}.
\]

The actual [rank proof, lines 149–163](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Rank/Tails.lean#L149-L163) has a stronger intermediate bound. Subtracting its \(\texttt{low}\) bound from its \(\texttt{high}\) bound gives at unit slope
\[
                M_1(0)-M_1(-5)\ge C,\qquad
                C=2e^{-4}-4e^{-5}.
\]
The following small-scale inequality carries the same bound to every slope in \(0<\delta\le1\). This estimate is uniform over the frames, the coefficients of variance 12, and the rank records in the construction. At the mean-slope step, the [existing lower-tail proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/MeanSlope.lean#L128-L142) applies linearity and monotonicity on the bounded functions to that eventual slope inequality. Applying exactly the same inference to \(C\), rather than weakening first to \(e^{-5}\), gives a family \(\mathcal F\) whose global \(J\) satisfies \(M(0)-M(-5)\ge C\). The refined bound is an inference from the displayed proof and its mean step, not a quotation of a separate formal theorem.

## 2. A common reparameterization of every profile slot

For \(999/1000\le r\le1\), let
\[
     S_r(\xi,\beta)=(r\xi,\beta),\qquad
     J_r(v,\mathbf a)=J(v,S_r\mathbf a),\qquad
     (\Delta_r)_{\mathfrak p}(v,\mathbf a)
                       =\Delta_{\mathfrak p}(v,S_r\mathbf a).
\]
Here \(S_r\) is the intrinsic multiplication of the profile by a positive scalar, leaving its shift fixed. In the [linear frame coordinates](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Frame.lean) it is exactly the displayed coefficient multiplication. The same \(r\) is used for the global value and **all** the primes within the given field.

The log-volume axioms are preserved: equal profiles and ordered shifts stay so, and all the compared matrices, rows and label slots are unchanged. The identity rule for shifts is unchanged. Convexity is preserved by linear precomposition in every frame. Multiplication by \(r\) commutes with the profile permutations and rotations (it scales both independent copies by the same factor), and with simultaneous dilation of profiles and shifts. Hence invariance and global homogeneity remain valid. The upper tail estimate after rescaling is bounded by the old one since its variance becomes \(r^2\) times the specified original variance.

The lower tail does not follow from these formal observations alone. If \(M_r(t)\) is the new test at the original coefficients of variance 12, monotonicity in the first shift gives \(M_r(0)\ge rM(0)\). Adding a common shift \(1-r\) to both scaled labels of the old \(-5\) test gives shifts \(1,\,1-6r\). The latter is at least \(-5\). The [common-shift identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean#L116-L130) and monotonicity in the border shift therefore give
\[
     M_r(-5)\le rM(-5)+(1-r),\qquad
     M_r(0)-M_r(-5)\ge rC-(1-r)>e^{-5}.
\]
For an elementary strict check, \(8/3<e<3\) gives \(C-e^{-5}>1/729\) and \(C<1/20\). The possible loss \((1-r)(C+1)\) is \(<21/20000<1/729\). Thus every \(r\) in the stated interval passes the exact original finite lower-tail requirement, at every frame. It was necessary to keep the quantitative slack in the actual rank proof to establish this interval.

The prime order axiom \(\operatorname{HasOrderGE}\) uses zero profiles, so is literally unchanged. The [Hadamard and local-to-global comparison](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/Defs.lean#L137-L153) is the old inequality evaluated on the single common transformed label list. Its matrix and row houses are exactly the same. Hence the new pair really is a \(\operatorname{LocalLogVolumeFamily}\) for every \(r\) in the interval, and for **every** zero-profile input list, with arbitrary shifts, all its global, local and bordered values coincide exactly with the original family's on that list.

## 3. Distinctness with the marked labels held fixed

Already one nonzero-profile row detects the difference. Keep the same variance-12 profile and the row \((1,1)\), but use shifts zero in both slots. Write \(P=J((\xi,0),(0,0))\) for its value, suppressing the fixed row and frame. Keeping just the first column of the old \(-5\) test gives \(M(-5)\ge1\). Raising the second shift in the zero-border test from zero to one gives \(M(0)\le P+1\), by the common-shift identity. Therefore \(P\ge M(0)-M(-5)\ge C>0\). The new value on exactly this unchanged row and unchanged label list is
\[
                            P_r=r P
\]
by global homogeneity. Distinct \(r\)'s give genuinely distinct marked numerical families. The [arithmetic check](../../computations/support/gaussian-profile-scale-slack.js) records the exact rational guards for the strict inequality in the lower-tail test; it is not Lean formalization.

All members were built by relabelling profiles; they may be equivalent if such relabelling is allowed. The claim is precisely that the abstract package, including every zero-profile local law and all the Hadamard comparisons, does not pick one numerical scale on a **specified nonzero marked profile**. A nonzero calibration in the *raw* label convention would fix \(r\) within this interval. The source already has a built-in calibration for its normalized model, which is not the literal native local cut of [G2830](cp397-marked-d-volume-row.md).

## 4. The built-in normalization cancels this freedom

There is a canonical relabelling comparison for these particular families. Relabel every PP input by \(S_r\); the ring matrices and linear formulas are unchanged. The map on labels is an order isomorphism, with inverse \(S_{1/r}\), commutes with the profile symmetry action and total label dilations, and preserves both the formula log-volume differences and the label-respecting substitution relations. Thus it identifies the raw PP constructions and their valued completions, sending the lattice for \((x,\beta)\) in the \(r\)-presentation to the lattice for \((rx,\beta)\) in the original one. Zero-profile balls and twists stay fixed. In particular corresponding step-lattice limits compare under this map; the defining limit uses \((t x,t\beta)\) and fixed balls, which commute with the relabelling ([StepLattice.lean, lines 15–24](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Lattices/StepLattice.lean#L15-L24)).

Write \(F\) for the unnormalized filtration of the global \(J\). Under that comparison the unnormalized \(F_r(x)\) corresponds to \(F(rx)\). The source [normalizing factor](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/OfLogVolume.lean#L190-L235) is
\[
           c=\sqrt{\log2}/\|F(\mathrm{coin})\|.
\]
Its denominator is positive and \(F\) is positively homogeneous, so the factor in the \(r\)-presentation is \(c_r=c/r\). The source model uses \(F_r(c_r x)\), which compares to \(F(c x)\), not to \(F(r c x)\). The same cancellation occurs on the local normalized steps when the choices are transported: the [adelic construction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Main.lean#L83-L96) places the coefficient \(c\) into the local step labels as well.

Thus this interval gives a genuine ambiguity in raw \(J\) at unchanged labels, but it does not give inequivalent **normalized** Gaussian models through this argument. It does not show that the fair-coin calibration is the native CP397 real metric, nor give compatibility of independently selected families across fields or of independently chosen adelic height witnesses. The distinction prevents a raw label-scale observation from masquerading as nonuniqueness of the sought intrinsic object.
