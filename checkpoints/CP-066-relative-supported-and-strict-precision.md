# CP-066 — Relative supported coefficients and strict precision

**Base:** main CP-065, 8e22d607f60d6191ca8baee9c9725e9c9425dec7. Tracks F0.5c-D/A/C and F0.7. Issue #10, [scope comment](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/10#issuecomment-7554077835).

## Results

1. **FL7 (outstanding obstruction, precise scope).** Extend GT40 to *every* strict thick-support contraction \(k<N\), not just \(pk\le N\), using a torsion-safe delta recurrence and a primitive separator at each precision. Determine the exact threshold \(kp^r\ge N\) for the universal Frobenius-semilinear test. Below that threshold even a bounded multiplier cannot work uniformly. These are tests of the normalized arrow, not a construction of an extraordinary counit.
2. **FL8 (substantial relative progress).** Construct the actual semilinear boundary pullback on the stabilized thick dyadic support, with \(fg=F^r\). The unit is preserved but the positive horizontal point class is multiplied by \(p^{rk}\). Also extend the **base-pushed** AP126 map to both layers of the horizontal multiplication-torsor/vertical-root bar diagram. Under AP125–126's named flat-test comparison hypotheses and naturality, this keeps both Frobenius endpoints, fixed marked transgression and cup data, and the prescribed generic arrow. AP110–121 give the actual horizontal torsor and gauge inputs. The deduction does not independently re-prove those inputs or descend the construction before the good-field extension. A vertically varying marked label is not a pulled-back fixed horizontal class.
3. **FL9–10 (substantial local results).** At good odd primes the actual rigidified order-two line gives the split marked log-crystalline transport and exact symmetric filtration leakage. At the six active primes of the marked test fiber, construct a common local Kummer 1-motive with two distinct top directions and common bottom. The Tate-square pairs have free Smith factors \((1,1)\) at each odd prime and \((2,4)\) at two. The common symmetric coefficient has rank \(2k+1\) and its rational degree-one relations are exactly those from the shared bottom. No ordinary equal-weight generic identification is inferred. Exceptional-prime torsion allowances are explicit (including the order-two invariants of odd cyclotomic powers at two).
4. **FL11 (useful exact exclusion).** Squaring the fractional entropy metric removes the lattice-rounding defect. It does not remove the deficit-sized optimal scalar comparison expense. Finite rationally acyclic derived determinant corrections have an exact signed torsion-length charge; canceling the contact layers by these corrections sacrifices independent degree. This rules out that scalar shortcut, not a higher object with new rational cohomology and independently controlled geometry.
5. **CB86 (substantial strict-precision result).** The A185 order-eight root of 119 first admits a strict representative modulo 128, not 64. Combined with the earlier fine-group structure and the 714 root, this fixes the short factors of the higher strict groups and reduces the first loss at 64 or 128 to the next strict division of the long 714 direction. If both succeed, the earlier bound forces a loss at 256. The actual long divisions, loss hyperplane, rank, and integral marked scalar remain unresolved.
6. **CB87 (substantial same-family refinement).** Reach the borderline \(3/5\) prime exponent with logarithmic gain: on the calibrated positive-deficit families, bound contact mass for primes and precursor orders through \(h^{3/5}(\log h)^3/\log\log h\) by \(O(h/\log\log h)\). Choose the odd transfer exponent with \(O(\log h)\) divisors and group cyclotomic factors exactly. This retains both prescribed CB82 dyadic calibrations, separately, but trades A204's fixed positive surplus coefficient for the smaller guaranteed positive surplus \(\gg z/\log z\). Remaining high-order mass is open; this is not an unrestricted weighted-prime theorem.

Proofs: [FL7–10](../research/grh-comparison/70-relative-supported-coefficients.md), [CB86–87 and FL11](../research/grh-comparison/71-strict-precision-prime-range-and-entropy.md).

## Verification

Run from the repository root:

```sh
python3 research/grh-comparison/check_relative_supported.py
python3 research/grh-comparison/check_fine_119.py
```

Both were executed with Python 3.13.5, standard library only. The first checked 15 delta recurrence identities, 6,000 separator exponent cases, 60 semilinear truncated thick charts, 637,560 marked symmetric filtration crossing coefficients, the six Tate-nome Smith matrices, and 15,162 totient divisor grouping cases. The second computed the following counts of allowed tame tests at the minimal inclusion multiplier:

| Place | Multiplier : count |
|---|---|
| 3 | 2 : 16 |
| 5 | 2 : 32 |
| 7 | 2 : 16 |
| 17 | 16 : 32 |
| 43 | 2 : 16 |

The exact script blobs match the executed files: 822bf53762600b215453925b35d336b751dc8c28 and 2af49f2fb02d24c3db8b25832c3ad49ec0aa7817. Finite checks are not a computation of the full prismatic stack, a proof of all the geometric comparison hypotheses, or a fresh reproduction of all the earlier specialist certificates. The strict positive witness is taken from A185; the invariant negative test at 17 is given in CB86. No Lean certificate or independent specialist proof review is asserted.

## Specialist review and coordination

- C27: d340a8eb83fe68ee64e425bede4d2173e919942d. AP125–128 are the input comparison and obstruction; no change to the original hypotheses.
- A34: 8c54eacc765d165a630ab9e9120aa53bb85bcec2 (through A204). CB86 retains the pinned strict certificates, CB87 refines the calibrated construction.
- E17: 234d431e1c86f5fed7f0e99bda665047a3a566e2. **RAG has its own Support handoff.** Keep it in E's workstream. Reviewed E17's checkpoint and the proof of RA142–144: common primitive squarefree Kummer frame with sublinear support, actual reduced graph with both original marks and controlled additional tame conductor, and primitive auxiliary dual. RA144's dual vanishes on the original pure elliptic coefficient; its scalar extraction incurs height-sized expense. These results do not meet RAG-P1 by themselves. RA145–148 were inspected at checkpoint scope, not independently re-proved or rerun. Record the pin and coordinate the interface, not a merge or promotion.
- F01: 20a5fcbc9129d543831461940afce7990f11a1ed, unchanged.

## Next bounded tasks

1. Highest: remove the remaining good-base/flat-test restriction in FL8 with a **genuine** pre-good-field, non-strict supported comparison, including the vertically varying marked label, actual source ideal, both Frobenius endpoints and norm compatibility. FL7 and FL8 prohibit substituting a normalized ordinary linear map or an uncharged Frobenius pullback.
2. Relate the FL10 local two-top extension to the actual higher theta/moment and cup data. Construct an across-place relative coefficient, not just independent local Tate pairs. Coordinate with E's separate handoff without replacing its own task sequence.
3. Seek a genuinely new rational relative realization and independent same-object lower bound; FL11 shows why tensor rounding and finite acyclic correction alone cannot supply it.
4. In parallel, calculate the next strict divisions of 714 and canonical lost digit; evaluate the integral marked scalar. Extend CB87 beyond the remaining high precursor orders with the same calibrated family and adequate surplus.

**Proof gates unchanged:** AP4, RAG-P1, GP, ULS-P1 and the central same-object lower bound remain open. No foundational promotion of enriched F_1 is made.
