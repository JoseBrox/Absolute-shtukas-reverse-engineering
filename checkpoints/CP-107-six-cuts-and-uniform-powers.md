# CP-107. Six simultaneous cuts on uniform powers

15 December 2026 · Main/D · D-019 · F0.7a and F0.7b · [Master plan](../MASTER_PLAN.md) · [Current assignments](../mailbox/CURRENT.md) · [Previous checkpoint](CP-106-arithmetic-of-noncommuting-flags.md)

Starting main [ed99d3d](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/ed99d3d627a6453f528303c214ac98ff972ad6e5). Serial continuation. Refreshed Main, the inherited T08 and S16 pins, branches and open work. No parallel review or merge. Proofs below are for review.

## Result

We can now measure **two common thresholds on all three balanced flags at once** in a modified noncommuting rank limit on a four-letter alphabet. The six-row test that failed on a finite sample in CP106-B has primitive image at every prefix in this realization. The prime-weighted cost of those three increments is exactly zero.

The order of construction matters. First determine the limiting rational ranks, then build integral representatives with those ranks. Transporting the original tensor lattice through the calculation would give no such conclusion.

1. [CP107-R](../research/intrinsic-comparison/uniform-powers-and-wronskian-ranks.md) gives an explicit formula for all fixed rational row diagrams in the uniform one-block power limit. The principal estimate bounds the excess solution dimension over a maximum over constant subspaces by $3s^2$ for $s$ row variables, independently of the polynomial degree. The rank limit is a mixture of generic flag ranks. Its balanced zero cuts have genuine plane mass $2\arctan(1/3)/\pi$.
2. [CP107-P](../research/intrinsic-comparison/six-cuts-by-integral-paths.md) constructs integral generic triples by paths and marked planes, including the missing ambient extension. Each flag has a totally unimodular adapted basis. This gives both column comparisons and the map and elementary degree bounds, with finite-place measurements agreeing on all proper faces. Section 7 computes the CP106-B cost directly. The degree here is an ordinary determinant on the small pieces. Section 8 shows that this uncorrected degree disagrees with the prescribed degree even on a single high step. Constructing a compatible correction remains open.
3. [CP107-H](../research/intrinsic-comparison/harmonic-equal-dimension-cost.md) retains the old harmonic model and sums all prime and Smith costs before averaging. For fixed columns the expected contribution of the samples with low dimension and high codimension differing by at most a fixed constant tends to zero. A rectangular modular example prevents a simple extension of this argument by asserting injectivity for every pencil.

## Scope of the comparison

The coefficient is the two-dimensional trace-zero lattice with its three marked directions. In CP107-R the rational calculation uses equal replicas, their common scalar reading and binary forms. In CP107-P the source is the measured diagram of primitive low and high steps, and the targets are the rational row images, saturated local image lattices and reduced images. Both finite and real budgets are those of CP106-D and E. CP107-H instead uses the original sign amplitudes and word lattices. The two integral constructions have different marks.

The comparison uses no cyclotomic Frobenius endpoint, cup product or analytic radius. The Witt presentation can be removed from these proofs. A genuine common foundation still requires identifying these data on the same objects as the placed tensor operations. No unrestricted realization of either external comparison system, new major application, or result about the uniqueness of the rank limit is claimed.

## Verification

Run from the root with Python 3.12.16 and assertions enabled, standard library only.

```sh
python3 computations/CP-107/check.py | diff -u computations/CP-107/output.json -
```

[Source](../computations/CP-107/check.py) · [Output](../computations/CP-107/output.json). For $1\le d\le12$, $0\le k<l$ and $k+l\le d$ the 203 triples were constructed. The linear conditions on an endomorphism preserving the six spaces have rank equal to the dimension of the product of flag varieties modulo 2 and 5. All 171432 square minors of positive size of the three quotient matrices in the subrange $d\le8$ were checked over the integers. The full doubled off-diagonal matrix and its dual were tested for maximal rank modulo 2, 3 and 5, allowing every choice of doubled block. The zero-low case is vacuous for the last check. This finite evidence does not establish uniformity, which is addressed in the proofs. No kernel replay or independent acceptance.

## Next steps

1. **Compare the two rank limits and test independent powers.** For two interacting four-letter blocks calculate the uniform ranks with different replication numbers. Start with a joint triple of orientations and two weight ratios on binary forms in two variables. Compare the harmonic and uniform three-step join at zero. Preserve the full power identity of CP105 on its stated domain.
2. **Glue the degree and extend the cuts.** CP107-P Section 8 rules out the unaltered coordinate height. Construct a corrected degree on the path pieces that extends the prescribed degrees on all five-step faces. Test equality on common derived subobjects and quantify any correction against the map inequalities. Then allow distinct thresholds on each arm. For the original harmonic lattice the remaining six-row estimate concerns rectangular incidence maps with unbounded dimension difference.
3. Track the same lattice through the weight-one operations of Chapter 65. Distinguish an operation preserving the new arithmetic data from a rational identification that drops its integral marks. The other [D-019 tasks](../mailbox/CURRENT.md) continue.
