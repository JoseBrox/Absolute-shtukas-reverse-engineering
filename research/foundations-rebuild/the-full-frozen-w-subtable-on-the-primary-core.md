# The complete frozen W subtable in the primary signed core

**Result (substantial, scoped; W31).** Euler’s team, with an independent maintainer replay. With the original tagged stock, the actual first and released fourth heads, and the 162 frozen \(W\) images supplied, an independent integral solve gives a signed second retraction on the primary 912-row raw carrier. It recovers all 73,872 coordinates of those \(W\) images on their literal domains, together with the original second image, physical mates, receiver and compulsory carries. The native repaired second head and determinant edits are not used in the solve. The comparison constructed here has rank 420, not 456. It is not a full \(U/W/I\) or unit comparison.

The sparse six-group CORE30 construction cannot give all \(W\) even after arbitrary retuning inside that group. Exactly 44 group pairs are needed in the fixed companion-compatible partition, over \(\mathbb Z\) and at every prime-power depth. There is also a more local obstruction: one required group pair must use an eigenspace phase not forced by any direct nonzero \(W\) target in that phase. A four-equation integral certificate isolates the compulsory \(A_5\) carry that forces it.

## 1. Inputs and independent graph equations

The coordinate reference is the [published primary signed 456-core](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/891287a6027f34050f16f63efcb323681b961c0a/research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md), not the separate entry-11 OR3/K extension. Use zero-based raw coordinates. The physical stock and its mate pairing are unchanged. The literal \(W\) source is \(P_3\cap A_4\cap A_9\cap A_{12}\). The original stock decoder expresses its graph lines by XOR edge incidence and its opposite lines by the dual equality equations; intersections have integral component bases. Its 162 source rows are exact, not ranks or numerical measurements.

The predecessor max-9 replay is used solely as a *target extractor*: restrict it to these 162 inputs, record the corresponding old \(X_2\) image coordinates, and discard the old comparison. In particular no \(U\) output table is imposed. The original first head and the actual released fourth head are frozen inputs. The fourth release is the one in the [native checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/891287a6027f34050f16f63efcb323681b961c0a/research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.js#L213-L270) with its [raw signed implementation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/891287a6027f34050f16f63efcb323681b961c0a/research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.js#L421-L429). The new graph is a fixed equation presentation once its coefficients have been solved; this does not assert that the scalar AP volumes derive the tags, frozen heads or \(W\) targets.

Write the raw lattice as \(X_2\oplus K\) for the independently decoded natural head \(e_2\), with \(K=\ker e_2\), \(\pi=1-e_2\). The fixed physical pairing is symmetric and perfectly pairs the two summands, each of which is isotropic. An integral alternating form \(\beta\) on \(K\) uniquely gives a shear \(H\) by \(\langle Hv,w\rangle=\beta(\pi v,\pi w)\). Then \(e_2+H\) is a signed retraction with the same literal image. Conversely, over the integers a signed retraction fixing that image differs from \(e_2\) by just such a form. Reduction always uses genuine alternation, not an inference from skewness in characteristic two. No division by 2 is involved; the diagonal of \(\beta\) is genuinely zero.

Write \(q_1,q_4\) for the actual companion heads. Their restrictions on \(K\) are commuting idempotents. Split each physical kernel group *integrally before solving*, using the four products of the two projectors and their complements. Use signature \(h=q_1+2q_4\) on the joint eigenspaces. The groups, in order, and their dimensions for signatures \(0,1,2,3\) are:

| Kernel group | Dimensions |
|---|---|
| 0: slots \(4,5,6,7,10,11\) | \(18,6,6,18\) |
| 1 through 6: slots \(0,1,2,3,8,9\), separately | \(12,8,8,8\) in each |
| 7: slot 12 | \(48,24,24,0\) |
| 8: slot 14 | \(48,12,12,0\) |
| 9: slot 15 | \(0,0,0,24\) |

Slot 13 has no \(K\). Signed companion commutation is equivalent to pairing only complementary signatures \(h\) and \(3-h\). Indeed the adjoint of each companion is its complement, so \(\beta(qv,w)+\beta(v,qw)=\beta(v,w)\); the coefficients forcing noncomplementary blocks to vanish are units even at 2. Thus eliminate those variables before the carry solve. This differs from solving on raw quotient entries and imposing companion identities as extra rows.

For a signed mark \(A_l=A_l^\perp\), carry is equivalent to \(\beta(\pi A_l,\pi A_l)=0\), since the natural head already carries it. Impose this for \(l=1,4,5,8,9,12,13\). For each frozen target \(y_v\) on a \(W\) source \(v\), impose
\[
  \beta(\pi v,k)=\langle y_v-e_2v,k\rangle
\]
on the adapted basis of every kernel group. As the stock marks and their projections split by these groups, each group pair has a separate system; the opposite ordered block is the negative transpose. The groups themselves are preserved by both actual companion restrictions on \(K\), including the coupled release. This is checked on the actual raw basis.

The 44 active systems have 19,080 potentially nonzero upper entries in complementary signatures. The replay imposes 54,144 \(W\) and 72,258 carry equations, uses 16,168 unit pivots and solves the remaining 231 residual rows by an exact integral column-lattice calculation. The witness has 3,176 nonzero adapted coefficients. An independent lift and raw recheck verify idempotence, image fixation and both companion commutations on all 912 basis rows, 831,744 mate identities and 1,455,552 carry products (228,561 evaluations with nonzero target rows). A second \(W\) replay in the predecessor’s own ordered annihilator basis again verifies 162 times 456 exact coordinates. The maximum absolute raw second-head entry is 8, and the largest raw correction entry is separately 8. The comparison rank is 420 over \(\mathbb Q\) by exact primitive-row elimination and 420 modulo 2, 3 and 7; no assertion about its rank at other primes is needed. The slot 0 forward \(e_{30}\)-covector is the same fixed coordinate and annihilates \(X_2^+\); its true opposite in slot 4 is fixed by the new retraction.

In particular on the CORE30 test input \(e_6^{[4]}\), the two frozen reads on \(e_{22}\) at slots 0 and 2 are \(-2,-1\). The CORE30 example reproduced the second but had the wrong first value \(+1\).

## 2. Two sharp support failures

**One group fails at every depth.** Take the literal \(W\) input \(e_{26}^{[0]}\) and kernel test vector \(e_{21}^{[4]}\), the latter read through its true mate in slot 0. The natural second head kills the input and the frozen \(W\) correction has pairing \(-1\). Any form confined to group 0 times itself gives zero on this input, since its source kernel lies at slot 0 (group 1). The coefficient \(-1\) gives the same contradiction modulo every \(p^h\).

More generally, a group pair is forced whenever any entry of its exact \(W\) correction is nonzero. There can be no cancellation from another pair on that equation. If the entire correction of that pair vanishes, setting just that pair to zero is legal: its carry and companion equations are homogeneous, and the other pairs are independent. Of the 55 unordered group pairs, exactly 44 have nonzero target correction. Their correction contents (gcds of the entries in the adapted kernel and literal source bases) are all 1. The 11 zero pairs are \((i,8)\) for \(0\le i\le6\), and \((7,7),(7,8),(8,8),(9,9)\). The constructed solution uses precisely the 44 forced pairs. The content calculation and direct integral split prove the same minimum after reduction modulo every \(p^h\), not just the replayed 2, 3 and 7.

**Directly visible phases are insufficient.** Inside group pair \((0,1)\), the directly nonzero \(W\) equations force phases \(0,2,3\) on the left. Nevertheless the actual \(A_5\) carry forces phase 1. The carry has the projected representatives \(e_{22}^{[4]},e_{38}^{[0]}\), and pairs them to zero. The three frozen \(W\) equations on \(\pi(e_{14}^{[4]})\), \(\pi(e_{14}^{[5]})\), \(\pi(e_{14}^{[6]})\), all tested against \(e_{36}^{[0]}\), have right sides \(2,1,0\). Add the carry equation, plus the first \(W\) equation, minus the second, plus the third. On the allowed complementary phases this is exactly
\[
 \beta(e_{20}^{[4]},(e_{32}-e_{35})^{[0]})=1.
\]
For an explicit certificate in the adapted bases, that sum of four rows has left-hand coefficients \(+1\) precisely at \((18,25),(18,26),(18,27)\), with all other coefficients zero. Left basis vector 18 is \(e_{20}^{[4]}\), and the three right vectors are \(e_{32}-e_{33},e_{33}-e_{34},e_{34}-e_{35}\) in slot 0. Their sum gives the displayed relation. These left and right phases are \((1,0)\), \((0,1)\) in \((q_1,q_4)\) bits. Thus omitting the phase invisible to direct \(W\) constraints gives \(0=1\) integrally and at every prime-power depth. Adding that one missing phase to this pair admits the exact solve (432 unit pivots, no residual equations for that pair). This statement concerns the specified eigenspace decomposition, not every possible atlas or regrouping.

## 3. Replay

From commit [891287a6027f34050f16f63efcb323681b961c0a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a), use the files in the exact positional order below. All are under `research/intrinsic-comparison/`. The [replay script](rebuild-full-w31.js) verifies their Git blob IDs. Only the first and fourth companion recipes are taken from the old static stock and stated release; the new alternating form is computed from its equations. The signed second-head checker (blob `81df75f6850f155a6f403efd4a98cb15d987bafc`) is a reference for the benchmark and released fourth head, never an executable input.

| File | Git blob |
|---|---|
| `sixteen-letter-compatible-outgoing-comparison.js` | `6e60551abe5ece6be170b5b3cd3254f2b4a03231` |
| `sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js` | `5bfdcda3130ace3ce3671444882e0fb5add23fe7` |
| `sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js` | `4f8479776deb26dcb086e4b751b2b1c1ad38b71a` |
| `sixteen-letter-eight-donor-small-integral-isomorphism.json` | `2eb2fd3e7697220d80fe8a58e2b364be239e489c` |
| `sixteen-letter-fixed-W-scalar-obstruction.js` | `6466990b322bf5b560f12a62bab930aa28b7e556` |

```sh
node rebuild-full-w31.js \
  sixteen-letter-compatible-outgoing-comparison.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-small-integral-isomorphism.json \
  sixteen-letter-fixed-W-scalar-obstruction.js
```

The JSON contains the full solved block coefficients, the exact raw verification, the prime support checks, and the four-row obstruction. This replays a portable equation synthesis with supplied target rows. It is not a derivation of the target rows from positive AP geometry and does not establish a common all-place comparison.
