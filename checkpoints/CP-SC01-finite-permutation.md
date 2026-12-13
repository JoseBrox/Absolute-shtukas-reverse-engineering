# CP-SC01 — A finite permutation construction from the announced targets

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). The alternative definition starts with [Alpöge’s statement bundle](https://alpo.ge/statements_only.tar.gz), SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, in particular `AbcInequalityRationals.lean`. The earlier project constructions were excluded in developing the initial model. The mathematical article incorporates further proofs of the commutator, all-subspace estimates and determinant descent. Standard inputs are identified in the [references](../references.md#finite-permutation-construction-sc1sc3). No released placeholder is treated as a proof. No source archive is redistributed.

**BN-01/02, F0.5c and D1, proved here for the stated model, subject to independent review.**

1. [SC1.1–2](../research/independent/second-construction/finite.md) compute the modification exponents and bound every quotient of the normalization using the largest local exponents and the discriminant.
2. [SC2.1–2](../research/independent/second-construction/kummer.md) bound all lines of the Kummer trace-dual including mixed characters. An explicit rational iteration forces a loss arbitrarily close to one third of the height in the small-order regime.
3. [SC3.1–4](../research/independent/second-construction/central.md) construct the degree-$N^3$ central cover above an elliptic curve, compute the saturated lattice bounds and control every subspace and quotient of a central block. The norm of its determinant with the absolute inverse different gives a metrized rational power of a line over the starting field. It recovers the reduced radical plus the normalized field discriminant to within $h/N+O(\log(2N))$. The comparison includes primes over $6N$, nonfield fibers and cubic descent.

**Checks and scope.** The proofs use divisor identities, the local inverse different and the product formula. SC3 §6 computes the exact length lost by normalizing each good-prime character. No experimental data, kernel verification, or numerical conjectures enter the estimates. The finite permutation model has a trivial shift on descended rational points and supplies no independent arithmetic derivative or original marked comparison by itself.

1. Produce an independent lower bound for the line in SC3 (11) in terms of the height of the point.
2. Test any proposed map against both the iteration of SC2 and the lost length of SC3 §6. Keep the two lattices distinct at every prime.
