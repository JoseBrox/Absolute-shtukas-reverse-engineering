# CP-159: a row-uniform price bound and a stronger triangle tail construction

18 December 2026 · Main/D · D-019 · F0.7a/F0.7b

[The fixed parity sheet](../research/intrinsic-comparison/fixed-parity-row-price.md) has a uniform raw totally unimodular price bound of \((7/16)\log2\) per target dimension, with arbitrary coordinate pins. The bound counts move columns after primitive pins, and uses the single diagonal map at occupancy three. This is a total bound, not a prime/depth tightness estimate and not an optimal constant.

[The triangle presentation](../research/intrinsic-comparison/triangle-three-particle-torsion.md) computes actual occupancy torsion. Its separate dyadic construction gives depth escape at rate \(\log2/24\) before averaging the Gaussian cells. For prime escape, [the cyclic resultant recurrence](../research/intrinsic-comparison/triangle-resultant-prime-tail.md) eliminates all fixed-prime charges in the limit. [Varying the recurrence](../research/intrinsic-comparison/triangle-mahler-tail.md) yields pure-prime lower rates approaching \(m(1+x+y)/8\), using Lawton's theorem. This lower supremum is not an upper bound or a global sharpness claim.

The charge statements concern one fixed symbolic parity sheet and actual raw TU scalar arrays. They do not prove a uniform price for every primitive map or the full unbalanced geometry.
