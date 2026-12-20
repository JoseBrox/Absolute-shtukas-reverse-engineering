# An independent determinant-one comparison fixing U, W and I

**Result (outstanding, scoped; UW32).** Euler’s team, with an independent maintainer replay. With the original tagged stock, the actual first and released fourth heads, and the original named target rows supplied, an independent equation solve yields a determinant-\(+1\) comparison on the primary signed 456-core. It fixes all 90 \(U\), 162 \(W\) and 40 \(I\) rows on their original integral vectors, together with the literal second image, both companions, the physical mates, the receiver and all compulsory carries. No repaired native second head or native determinant edits are used. The result uses precisely the 44 already-required kernel-group pairs: the 11 named-zero pairs stay zero. It does not derive the named targets, the original incidence stock or the companion heads from AP scalar volumes.

The reference is the [primary signed 456-core](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/891287a6027f34050f16f63efcb323681b961c0a/research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md), not the separate entry-11 OR3/K extension. Coordinates below are zero-based. Only the core is claimed unit; no claim is made for the enlarged literal receiver border.

## 1. Joint literal target solve

Retain the degree-one XOR incidence decoder, the two ordered clean packets and the literal signs and mate order of the core. Let \(P=P_3\) and \(X=X_2\). The source cuts are intersections with \(A_1,A_5,A_{13}\) for \(U\), with \(A_4,A_9,A_{12}\) for \(W\), and with all six for \(I\). On the positive graph side the exact incidence lines suffice; on the opposite side the cuts are coordinate equalities and their component bases. All names refer to the very same raw vectors as in the original stock. As an input, extract the images of those vectors from the pinned predecessor max-9 computation. Only the named rows are kept. The U and W rows enter the solve and the I rows are held out until verification; the predecessor full graph is not used to select a new signed graph.

Write the raw lattice as \(X\oplus K\) for the independently decoded natural head \(e_2\), with \(K=\ker e_2\) and \(\pi=1-e_2\). The physical pairing is symmetric and perfectly pairs the two isotropic summands. An alternating integral form \(\beta\) on \(K\) gives the unique strict shear \(H\) through
\[
  \langle Hv,w\rangle=\beta(\pi v,\pi w).
\]
The graph \(Q_2=e_2+H\) is a signed retraction with exactly this image. This is a genuine alternating form, including zero diagonal at 2. Because the fixed companions preserve the splitting and have signed adjoints equal to their complements, they commute with the shear precisely when the form pairs complementary joint eigenbits. The simultaneous kernel group decomposition and the held release are those of the original carrier: group 0 is slots \(4,5,6,7,10,11\); groups 1 through 9 are slots \(0,1,2,3,8,9,12,14,15\) separately. Slot 13 has no \(K\). The actual [fourth release](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/891287a6027f34050f16f63efcb323681b961c0a/research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.js#L213-L270) and its [signed raw implementation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/891287a6027f34050f16f63efcb323681b961c0a/research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.js#L421-L429) are fixed inputs, not constructed from the length data.

Split each group by the four integral product projectors of the two companions. On complementary phases, solve the two sets of equations
\[
 \beta(\pi A_l,\pi A_l)=0\quad(l=1,4,5,8,9,12,13),\qquad
 \beta(\pi v,k)=\langle y_v-e_2v,k\rangle
\]
for the fixed \(U,W\) sources \(v\) and all actual kernel test vectors. The first is the raw carry condition because the full signed mark is self-annihilating and \(e_2\) already carries it. Each group pair separates. There are 19,080 potentially nonzero upper entries on the 44 active group pairs, with 85,824 \(U/W\) equations and 72,258 carry equations as enumerated by the replay. Unit elimination (16,872 unit pivots) and exact residual column-lattice solving (231 residual rows) give a baseline with 3,580 nonzero adapted entries. The baseline uses no quiet group pairs. The 40 \(I\) rows are separately retained for verification and not used to solve; mathematically they follow from \(I=U\cap W\) with the same predecessor targets.

The kernel dimensions and phases allow all of the following adjustments to be solved within the same 44 pairs. Each named-active pair is forced by a nonzero frozen correction, and its content is 1. Thus 44 is also the minimum for a unit in this fixed physical grouping over \(\mathbb Z\) and every prime-power quotient; no unit argument could allow one of the forced pairs to disappear.

## 2. Reduce the unit question to an alternating quotient

The raw lattice has a perfect pairing \(X\times K\). The integral projection \(S=\pi(P)\) is primitive of rank 180: its ordinary per-slot row-Hermite bases have only unit pivots, and the slots are a direct sum. The lattice \(D=P\cap X\) has rank 276. Isotropy of \(P\) implies \(D\subset S^\perp\subset X\), and since \(D\) is primitive and the two ranks are equal, \(D=S^\perp\). Consequently
\[
    P/D\simeq S,\qquad X/D\simeq S^*.
\]
The comparison is the identity on \(D\). It is primitive if and only if its induced alternating \(180\)-by-\(180\) matrix \(B\) from \(S\) to \(S^*\) is unimodular. To see the matrix explicitly, choose the integral sections \(p_a=x_a+k_a\) furnished by the row-Hermite bases for \(S\). Its entries are
\[
    B_{ab}=\langle x_a,k_b\rangle+\beta(k_a,k_b).
\]
The first term is alternating by isotropy of \(P\) over \(\mathbb Z\), and remains alternating after reduction. The baseline gives 156 unit directions with an exact zero 24-plane in this matrix.

In each group pair retain the integral homogeneous directions after the same unit elimination and residual kernel calculation. These are solved coefficient modes on the finite port equations, not unknown scalar coefficients multiplied by module variables inside a pp formula. A mode index selects a free unit coordinate outside the residual, followed in order by an integral basis of the residual kernel; then back substitution computes the entire mode. The following lists specify the independent adjustment:

| Stage | Group pair and homogeneous mode ID |
|---|---|
| Six exact primitive lifts | \((1,2;15),(1,3;20),(4,5;22),(1,5;3),(4,5;15),(6,6;19)\) |
| Six further lifts reaching full rank modulo 2 | \((1,1;12),(2,2;11),(2,3;39),(3,3;12),(4,5;35),(2,6;20)\) |
| Main last correction, coefficient \(-1\) | \((1,4;44)\) |
| Alternative last correction, coefficient \(-1\) | \((1,6;44)\), instead of the main last correction |

All first twelve coefficients are \(+1\). The listed directions are determined again by the independent group equations, including both named output restrictions and the compulsory carries, not loaded as native determinant edits. The main 13 moves use 27 recorded upper entries in the *adapted* bases; this is not a raw entry or metric count.

The first twelve moves give exact \(\operatorname{Pf}(B)=3\): this is a full-rank comparison of absolute determinant 9, not an integral unit. The selected main final mode is a single upper adapted entry and its negative transpose. On \(S\) it gives an alternating form of rank at most two, so the Pfaffian is affine in the mode coefficient by multilinearity of the top exterior pairing. The exact two values are 3 at zero and 1 at \(-1\). Fraction-free Pfaffian condensation independently verifies the two final unit values. Thus the main comparison has absolute determinant 1 on the native raw comparison and at every prime and depth, not just nonzero determinant or tested field rank. The determinant in the pinned native orientations is \(+1\), since the direct oriented computation modulo 3 gives 1.

## 3. Raw verification and two hostile controls

Both final maps are re-expanded in the literal raw basis, not merely compared in their quotient. The replay verifies 912 raw image/retraction and companion rows, 831,744 actual mate entries, and all 1,455,552 carry products. The forward slot 0 \(e_{30}\)-receiver coordinate is the same literal projection on \(P\) and annihilates \(X\) there; its true signed opposite axis in slot 4 is fixed. Each unit has maximum raw second-head entry 8 and maximum raw correction entry separately 8. The replay checks 41,040 \(U\), 73,872 \(W\) and 18,240 held-out \(I\) output coordinates exactly, and checks determinant residue 1 at 2, 3 and 7. These finite checks are not substituted for the integral Pfaffian calculation.

* The same named rows occur in the intermediate Pfaffian-3 map. That map has rational rank 456 but is not primitive, and its absolute determinant is 9. Thus nonzero determinant is an insufficient acceptance condition.
* The alternative last mode gives a second integral unit at the same raw peak and with the same companions, carries, receiver and all named rows. On source slot 0 raw \(e_{33}\), the reading of raw \(e_{41}\) at slot 7 (the true mate probe of slot 3 raw \(e_{41}\) in \(K\)) is 1 for the main unit and 0 for the alternative. The two units therefore do not reproduce the same *unmarked* full raw matrix. In this fixed context, even primitive comparison and all named targets are not an identification of an unspecified extra arrow.

This comparison is an independent integral synthesis from supplied physical and named data. It does not claim the AP scalar geometry produces those inputs, nor an isometry of real metrics, a full marked atlas, or the entry-11 extension.

## 4. Replay

Use Node.js with the exact five files from commit [891287a6027f34050f16f63efcb323681b961c0a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a), all under `research/intrinsic-comparison/`. The [replay script](rebuild-joint-uw32.js) verifies their Git blob IDs. The linked native signed-second-head checker (blob `81df75f6850f155a6f403efd4a98cb15d987bafc`) is a reference for the benchmark and held fourth release, never an executable input.

| File | Git blob |
|---|---|
| `sixteen-letter-compatible-outgoing-comparison.js` | `6e60551abe5ece6be170b5b3cd3254f2b4a03231` |
| `sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js` | `5bfdcda3130ace3ce3671444882e0fb5add23fe7` |
| `sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js` | `4f8479776deb26dcb086e4b751b2b1c1ad38b71a` |
| `sixteen-letter-eight-donor-small-integral-isomorphism.json` | `2eb2fd3e7697220d80fe8a58e2b364be239e489c` |
| `sixteen-letter-fixed-W-scalar-obstruction.js` | `6466990b322bf5b560f12a62bab930aa28b7e556` |

```sh
node rebuild-joint-uw32.js \
  sixteen-letter-compatible-outgoing-comparison.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-small-integral-isomorphism.json \
  sixteen-letter-fixed-W-scalar-obstruction.js
```

The JSON reports the named solve, all chosen homogeneous mode coefficients, the exact Pfaffians \(3,1,1\), the two raw verification censuses and the witnessed difference between the units.
