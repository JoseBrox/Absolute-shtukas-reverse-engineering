# An integral marked isomorphism with eight donor pairs

Keep the original signed marks, the second projection's original image \(X_2=A_2\), and the already installed first and fourth retractions. Use all 24 exceptional packet pairs of rank 44 per sign, four original clean packet pairs of class \(A=[1,7,2,8]\), and four of class \(J=[3,4,9,5]\), both annihilator signs of each packet. There is an integral marked second-head retraction commuting with the first and fourth, whose \(\left.q_2\right|_{P_3}\), \(P_3=A_3\), is an integral isomorphism of rank 1824. This uses precisely the physical menu already verified for the binary construction. It imposes no extra symmetry identifying the mixed two-sign retraction with its own complementary transpose. That stronger condition, other unallocated chart classes, and the full sixteen-letter comparison are not consequences.


For the explicit map, use the [small-coefficient construction](sixteen-letter-eight-donor-small-integral-isomorphism.md), whose full projection has entries of absolute value at most 9 in the original bases. The determinant argument below explains the construction on this allocation.

## A group of six exceptional pairs and two donor pairs

The 24 actual exceptional frozen gauges, pulled back by their literal graph-chart coordinate permutations, have ten different integral matrix triples. Original mark-preserving diagonal sign conjugations carry them into two classes \(E_0,E_1\) of multiplicities 16,8; the same identification works on their actual annihilator signs. The two representatives are \([3,5,9,14]\) and \([5,3,10,13]\). One group has normalized ordered types \(E_0^+,E_0^-,E_1^+,E_1^-,A^+,A^-,J^+,J^-\) with multiplicities \([4,4,2,2,1,1,1,1]\). Its comparison is a square matrix of size \(456\).

Work in the original integer rows. Write \(e_2\) for the natural second retraction and \(q_2=e_2+N\). The identities \(e_2 N=0\) and \(Ne_2=N\) imply \(N^2=0\), \(q_2^2=q_2\), and the literal image and identity on \(X_2\) remain unchanged. For commutation we require \(q_jN=Nq_j\), \(j=1,4\). For the marks \(A_l\) at \(l\in K_2=\{1,4,5,8,9,12,13\}\), impose \(A_lN\subseteq A_l\). The original graph-chart marks are zero, full, a primitive edge line, or its annihilator; exceptional scalar coordinates give 0/full marks. Consequently all these lattices are primitive, and the raw literal annihilator tests are exact over the integers. No splitting of the oblique marks by companion eigenvalues is assumed.

Start with the [explicit odd-determinant map](sixteen-letter-eight-donor-local-integral-comparison.md) at seed 2195225099, on one group. The independent reassembly takes its raw coefficient rows, makes each actual arrow as a sum of the explicitly chosen integral outer products, and checks strictness, both commutators and all actual carried marks by direct multiplication. It checks 210 raw nonzero arrows and 904,430 original mark/annihilator pairings, then independently computes binary comparison rank 456 from the reassembled integral map. The seed itself does not give a unit: it only supplies the integral starting matrix for the next operation.

## Four exact rank-one corrections reduce the two determinants to units

Both \(P_3\) and \(X_2\) split integrally under the frozen fourth idempotent. In each sector the common lattice \(I=P_3\cap X_2\) is primitive inside both marks, and every admissible \(q_2\) acts identically on it. Extend a basis of \(I\) separately in the source and target by primitive integral complements. The determinant test reduces to the induced matrices \(B_-,B_+\) on the quotient by \(I\). Each is 90 square. The starting exact determinants are
\[
 d_-=535720389489175595,\qquad d_+=-39162565623879974937.
\]
The checks use integer row Hermite operations and integral quotient sections; they do not choose a rational complement and assume its determinant is a unit.

For each of two selected pencils in each sector use a source functional \(u\) that kills the natural head image and belongs to the stipulated common first/fourth eigenspace. For each of its target rows \(w\) require the positive natural-head eigenspace, the same first/fourth signs, and each target mark on which \(u\) is nonzero on the corresponding source mark. These are homogeneous integral constraints. Such a raw outer product \(u w\) satisfies strictness, both exact frozen commutators and all carried marks. Adding several target rows for a fixed \(u\) still gives a single rank-one update after passage to the quotient. The [four explicit corrections](sixteen-letter-eight-donor-integral-isomorphism-corrections.json) give the sparse source functionals and target vectors, Bézout coefficients and final multipliers. All start at source slot 0 of the 16 signed quarter slots in this normalization.

Let \(g_i=w_i\operatorname{adj}(B)u_i\) for the two combined pencil terms in a sector. The actual values are:

| fourth sector | \(d=\det B\) | \(g_1\) | \(g_2\) | \(t_1=(g_1-d)/g_1\) | \(t_2=(g_2-d)/g_2\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 535720389489175595 | 10135 | 52858449875597 | −52858449875596 | −10134 |
| 1 | −39162565623879974937 | 57777 | 677822760335081 | 677822760335082 | 57778 |

In sector 0 the pairing \(w_2\operatorname{adj}(B)u_1\) is exactly zero; in sector 1 it is \(w_1\operatorname{adj}(B)u_2\). The rank-two determinant lemma therefore gives
\[
 \det(B+t_1u_1w_1+t_2u_2w_2)
 =\frac{(d+t_1g_1)(d+t_2g_2)}{d}
 =\frac{g_1g_2}{d}.
\]
In each sector \(g_1g_2=|d|\), so the answers are \(+1,-1\). This abstract identity is backed by a second, direct arithmetic check: reassemble the full updated quarter in the original marked bases, reconstruct its two integral quotient matrices, and recompute the two 90 by 90 determinants by fraction-free exact elimination. Both units agree. The added terms consolidate to 5 directed raw correction blocks, with 19,232 full integral mark/annihilator tests and the exact strictness/commutator checks. Since the old common lattice in each sector is acted on identically, the size-456 comparison is an integral isomorphism. In particular every prime-power reduction is a unit, not just the previously checked fields.

## Exact fourfold transport, with no new chart, scalar slot or gauge

Group the 16 actual original \(E_0\) positions in template-permutation order into four groups of four, and the 8 \(E_1\) into four groups of two. Pair them, in order, with these actual clean cosets:

| quarter | \(A\) representative in this position | \(J\) representative in this position |
| --- | --- | --- |
| 1 | [1,7,2,8] | [3,4,9,5] |
| 2 | [1,11,2,4] | [3,4,9,6] |
| 3 | [1,13,4,2] | [3,4,9,12] |
| 4 | [2,14,4,1] | [3,8,5,9] |

Transport each quarter through the actual original-mark coordinate identifications, using diagonal integral conjugations for the exceptional gauges and the published whole-comparison template transport for each clean position. Conjugation leaves the actual installed first and fourth retractions in place: it is the new second-head operator that is carried. Both true signs are present in each position. The program checks the original clean transported marks and natural projections and the nonoverlap of the literal charts. The physical supports are 96 exceptional and 192 clean original graph charts per sign, disjoint, with the original exceptional scalar slots retained and no other scalar draw. Their direct sum gives the required 1824 integral unit. Combined with the separate certified seven-donor lower bound, eight is exactly the minimum within that fixed pool and frozen companion condition, not a global minimum for other gauges or template inventories.

The independent verification applies the four updates together on the full $456\times456$ comparison without assuming that permissible changes in different fourth sectors decouple. It obtains determinant $-1$ by 363 unit pivots and exact fraction-free elimination of the remaining $93\times93$ matrix. The natural comparison had rank 1344 on the full allocation; the construction realizes all 1824 directions integrally. It uses 288 original degree-one graph charts per sign and the original exceptional scalar slots. This is a fixed marked comparison, not the entire degree-one carrier or a real comparison.

## Replays

The [construction replay](sixteen-letter-eight-donor-integral-isomorphism.js) reconstructs the exact smaller starting map, checks the four corrections and the two final 90-dimensional determinants, and prints the four original groups. The [independent replay](sixteen-letter-eight-donor-integral-isomorphism-independent.js) checks the marked equations on all corrected raw blocks, uses the [explicit integral transports](sixteen-letter-eight-donor-integral-isomorphism-transports.json), and directly computes the full smaller determinant. From this directory use Node 18 or later:

```sh
E=sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js
D=sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js
node sixteen-letter-eight-donor-integral-isomorphism.js "$E" "$D"
node sixteen-letter-eight-donor-integral-isomorphism-independent.js "$E" "$D" \
  sixteen-letter-eight-donor-local-integral-comparison.js \
  sixteen-letter-eight-donor-integral-isomorphism-corrections.json sixteen-letter-eight-donor-integral-isomorphism-transports.json
```

The witness here uses both signs but does not satisfy the fixed complementary-transpose identity. A [separate integral construction](sixteen-letter-eight-donor-complementary-transpose.md) does satisfy it on the same allocation, with entries bounded by 11.
