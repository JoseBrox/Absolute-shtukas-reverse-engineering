# CP-190: correction to the graph-reader step in the star constructions

18 December 2026 · Main/D · F0.7 mixed geometry

The positive star constructions CP-170, CP-175 and CP-181 are **not established as stated**. Their shared graph reader was computed by reversing a score in a two-flag common basis. Different earlier singleton labels use different such bases. There is no single flag having the claimed norm and pairings.

In fact let (U_i,U_j) be distinct unit graph singleton flags, with normalized common rank convolution (X=(U_i*U_j)/(2sqrt{ell})), where (ell=(1+r_0)/2>0). For any unit flag (Y), rank-convolution superadditivity and two-flag Cauchy–Schwarz imply
[
 langle Y,U_i
angle+langle Y,U_j
angle
  le 2sqrt{ell}langle Y,X
angle
  le 2sqrt{ell}.
]
The graph reader (W_f) was assigned norm squared (G_0=tell/(1-d^2)) and pairing (G_0) with both (sqrt t,U_i) and (sqrt t,U_j), for (t>0), (0<|d|<1). This would give each unit-normalized pairing (sqrt{ell/(1-d^2)}>sqrtell), contradicting that bound. The same issue prevents the analogous two-probe reversal from giving the stronger claimed readout just by taking a formal signed score.

The original graph sector, independent private packets, displayed rank-three local incidence patterns, and the general rank-convolution inequalities do not rely on that reversal. The calibrated combined stars and their asserted arithmetic paths do. CP-183's necessary inequalities can be used if their stated data are realized, but do not by themselves establish that the CP-181 star or the whole parameterized family exists. The remedy is to construct a **fixed** reflected reader and recompute its actual pair and path readings; one may not import the old numerical calibrations unchanged. The arithmetic Kummer, primitive-charge, crossed Gaussian and analytic checkpoints do not use this graph-reader step.

[CP-192](CP-192-fixed-scalar-graph-reader-repair.md) gives replacement scalar readers and corrected parameters for the specified positive constructions, retaining the graph-reader counterexample to the old formulas.
