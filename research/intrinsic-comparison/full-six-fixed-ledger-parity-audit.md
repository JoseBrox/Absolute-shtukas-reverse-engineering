# Independent audit of the 207-mark atlas and its fixed-ledger parity boundary

The exact all-six checker reruns with 207 marks, 21528 pairs, 257 contingency classes, 3545 comparable and 457 independent checks, no conflict. This audit found no issue in its listed finite table. **Each of the six standalone physical binary-pair parity partitions, however, is incompatible with that particular unchanged atlas and its necessary standalone comparisons.** The no-go is on the fixed row allocation and actual older flags; it does not exclude redesigned full-six ledgers.

## Primitive and carried comparison audit

The six scalar statuses belong to \(\mathbb Z[\zeta_{30}]\). A difference of two nonzero statuses is a root-of-unity unit times \(1-\zeta_{30}^d\), \(1\le d\le4\). The corresponding orders are 30, 15, 10 and 15. For each order \(\Phi_m(1)=1\), so every such difference is a unit in the integral coefficient ring; differences with zero are units as well. The companion determinant computation independently verifies integral inverse pivots. Same-orientation unequal transvection statuses give the common basis consisting of the high target and the two distinct source graphs; the change is a unit pivot on the difference. Same status gives identical appropriate flags. Opposite orientations give the target pair and the common source adjusted by both respective low-target additions, with determinant one and no condition on their sum. These are explicit split bases over the coefficient ring; arbitrary algebra base change preserves their units and actual direct sum statements, including at ramified residue characteristics 2, 3, 5, and after restriction to direct coefficient factors. Neither an inverse on a nonstable arbitrary sublattice nor a saturated lift with unequal root-site grades follows from this.

The four indicated arcs move coordinates 0, 1, 2, 3 respectively and have eight distinct endpoints. Target cells have load \(2(s+t)=.0468\), source cells \(s+t=.0234\), both less than \(1/16\). A mark on an edge disjoint from the packet's moving vertex is constant between source and targets apart from a possible old literal spectator carry, whose score rises by two. It is therefore preserved by the incident packet's low-target graph addition, regardless of multipliers. In an adjacent pair, simultaneous graph action is needed only at its common vertex; carries add constants on that common packet. Own unused spectators are constant on all packets shearing the singleton, so every displayed unused-bit carry is an actual convolution with its literal grades. This independently verifies the primitive and carried hypotheses of the exact census.

## Fixed-ledger obstructions

Use coordinates numbered \(0,1,2,3\). Literal parity rigidity forces any candidate for \(P_{jk}\), with the correct native comparisons to its two bits and their joint, to be a balanced two-level mark whose high space consists of the ++ coordinate block and an invertible graph between its two middle slots. Let \(F\) be an old diagonal score, with upper-cut ranks \(R_1(\lambda),R_2(\lambda)\) on the two tested middle slots \(+-,-+\). Then its paired covariance with any such parity is bounded by
\[
 \langle P_{jk},F\rangle\ \le\ \frac1N\left[
  \deg(F|_{++})-\deg(F|_{--})-
  \int |R_1(\lambda)-R_2(\lambda)|\,d\lambda\right].
\]
Indeed the high rank in the middle graph intersected with an \(F\)-cut is at most the smaller of its two middle ranks; multiplying by positive \(F\)-grade jumps gives the formula. It allows arbitrary graph maps and mixing of the register copies. For each following witness, the physical parity partition and the old mark are independent, so the required covariance is zero:

| Tested pair | Fixed witness | Upper bound |
|---|---|---:|
| 01 | \(C_{23,2}^{+}\) | \(-233/2500\) |
| 02 | \(C_{13,1}^{+}\) | \(-117/1250\) |
| 12 | \(C_{30,3}^{+}\) | \(-1093/10000\) |
| 13 | \(C_{20,2}^{+}\) | \(-117/1250\) |
| 23 | \(C_{10,1}^{+}\) | \(-627/10000\) |

These are native, diagonal split scores on the complementary edge. The extra high tail occurs where its moving vertex has the two tested bits opposite on its selected physical arc; its exceptional residuals are absent from the opposite tested middle slot. The integer checker reconstructs the exact original greedy residual ledger and integrates the grade jumps.

The last pair \(03\) is not detected by a complementary split. Take instead \(U_{01}^{+,+}\). Its active coordinate-0 packet source is literal tested --; any modified source vector has no coordinate in the parity-high graph or ++ slot, so this transvection fixes **any** candidate parity high plane. Its coordinate-1 packet is entirely tested ++, where the shear again preserves parity high. Conjugating away these shears does not change the comparison, so the previous diagonal cut argument applies to the actual singleton after that conjugation. The raw scalar grade includes its two true filler signs \(\pm f\), \(f^2=2p-4p^2-W\); the checker includes both copies in the rank profile, rather than assuming a parity graph preserves filler sectors. Other independent coefficient copies are simply uniform multiplicities. The bound is
\[
 -\frac{12192}{390625}a-\frac{2667}{390625}b
       +\frac{117}{2500}f-\frac{117}{1250}p
 < -.02494 .
\]
A rational enclosure for \(f\) and the original exact \(p,a,b\) box certify every affine score order and the strict bound. Physical independence still applies because the free tested bit 3 is absent from the \(01\) singleton. This finishes all six exclusions without a filler block hypothesis.

Run `python scattering-check/check_full_six_fixed_ledger_parity.py` next to the original full-six checker to reproduce both the old 207 checks and these additional six strict upper bounds.
