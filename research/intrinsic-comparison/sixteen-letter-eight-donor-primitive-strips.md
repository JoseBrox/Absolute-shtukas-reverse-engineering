# Integral primitive directions and a constraint on fixing their images

**Result.** On the same original allocation as the [eight-donor isomorphism modulo two](sixteen-letter-eight-donor-binary-isomorphism.md), an integral marked projection adds 96 primitive directions to the natural comparison with the first and fourth maps unchanged. This gives rank 1440 out of 1824. A full integral comparison is not obtained this way: fixing all 96 of the displayed pivot images prevents an isomorphism even over the rationals. A specific marked cut identifies 24 pivot images that must be left free.

## Actual support and comparison

Alongside the 24 original E44 pairs take all four paired H24 packets A of decorated type [1,7,2,8], and four paired packets J of type [3,4,9,5], using the following canonical raw coset representatives in paired order:

| A | J |
|--|--|
| [1,7,2,8] | [3,4,9,5] |
| [1,11,2,4] | [3,4,9,6] |
| [1,13,4,2] | [3,4,9,12] |
| [2,14,4,1] | [3,8,5,9] |

The physical coset definition and raw reservation checks are the same as in the paired rank lower proof. The actual original marks and frozen q1,q4 are obtained from the published clean 540 replay on each representative, carried by literal vertex relabeling to the associated coset. The 24 E44 source pairs, with their four original graph charts and coordinate supplies in each sign, remain unchanged. The ambient rank is 1824 per sign, and the required P3→X2 comparison dimension is 1824 across both signs.

The following one typed block correction is transported to each of the four physical pairs. On positive A/J, in raw row-vector coordinates and zero-based indexing, let T:A+→J+ have the twelve entries:

| A raw coordinate | J raw coordinate | coefficient |
|--:|--:|--:|
| 60 | 2 | −1 |
| 57 | 10 | 1 |
| 52 | 18 | 1 |
| 49 | 30 | −1 |
| 42 | 34 | 1 |
| 34 | 42 | 1 |
| 25 | 50 | 1 |
| 17 | 62 | −1 |
| 12 | 66 | −1 |
| 10 | 74 | 1 |
| 4 | 82 | 1 |
| 2 | 94 | 1 |

Add T to the natural q2 block in that direction, and add −T^T from J− to A−. No other new arrows. The executable verifies exact integer commutation with q1 and q4 separately on both actual signed raw blocks, annihilation on the old source q2 image, landing and identity under target q2, and each original K2 carry, where K2={1,4,5,8,9,12,13}. The negative correction is the genuine coupled dual, not a resampled negative mark. The complete added H satisfies H²=0, q2 H=0, Hq2=H in the row-action convention: on each sign only the displayed off-diagonal direction occurs, and each pair is disjoint. Thus q2+H is again an integral retraction with the exact same X2 image and actual K2 carries and commuting with the two frozen heads. Exact conjugacy of raw carriers by class relabeling, rather than count equality, makes the four copies legal simultaneously.

## Primitive strips and honest residual

On A+, natural q2 is zero, and actual P3 is a direct sum of 24 primitive original source chart lines. In the native flattened mark basis the selected indices are [15,14,13,12,10,8,6,4,3,2,1,0] in table order. Their images under T are the twelve positive J coordinate vectors displayed, with coefficient +1 after the signed coordinate functionals are used. The remaining 12 A+ source chart lines are killed by T. The twelve selected lines are in ker(q4) on the literal source. J+ X2 has basis e_(4i+2) for 0≤i<24. Natural q2 sends the twelve J+ P3 lines diagonally with coefficients ±1 onto coordinates [6,14,22,26,38,46,54,58,70,78,86,90], precisely complementary to T. Hence the entire J+ target is split-surjected and the local positive coupled comparison is rectangular rank 24 on source rank 36.

On J−, the natural q2 kernel on P3 has the following 12 primitive basis rows, in the same order, all listed entries equal +1:

```
[0,1,2,3], [8,9,10,11], [16,17,18], [28,30],
[32,33,34,35], [40,41,42,43], [48,49,50], [60,62,63],
[64,65,66,67], [72,73,74,75], [80,82,83], [92,94].
```

They are in the joint identity sector of the actual negative q1 and q4 and their evaluations on the corresponding J+ pivot coordinates give the identity. To see the kernel integral basis, use the primitive splitting J+=X2+⊕ker(q2) furnished by the natural integral projection. The natural projection restricts to an isomorphism from positive P3 onto its rank-12 coordinate image U in X2+, hence is a graph there. The true dual q2 sends its P3 annihilator onto ann(X2+) by extending an arbitrary condition on the complementary summand to solve the graph equations on U; its kernel is exactly the annihilator of U inside X2+^*, rank 12. The listed rows have the identity evaluations on the exact complementary J+ coordinates, so are an integral basis of that kernel and are not merely a rational spanning set.

Under −T^T a listed J− row maps to the appropriately signed single A− coordinate functional. In the target quotient by the natural A− P3 (=ann(A+ P3)), that functional evaluates to −1 on its paired A+ positive source chart line and zero on the 23 other A+ P3 basis lines. This exactly gives twelve independent primitive pivots. A− natural q2 is identity because its positive dual X2 is zero; the negative comparison on A−⊕J− is a primitive injection of all 156 source dimensions into 168 target dimensions. This is equivalent to the saturation calculation above and does not infer a full negative marked return.

Thus each A/J pair creates 24 additional primitive directions, 96 across the permitted eight clean donor packets. On the full allocation, E is unchanged, with natural ranks 7 and 23 per E pair; on A/J the old ranks are 12+144 per physical pair and become 24+156. The combined comparison rank increases by 96 at every residue field relative to the natural ranks (from 1344 to 1440); this is not the final rank 1824. The explicit pivots themselves are unit over the integers and in every residue characteristic and at every depth.

For a **frozen strip completion**, let N⊂P3 span exactly the selected 48 A+ and 48 J− source pivot vectors, M⊂X2 their specified T/−T^T primitive images (natural q2 vanishes on N). For any legal homogeneous correction H' with H'|N=0, preserve the unit restriction N→M. Order bases of source and target by these primitive sublattices. The resulting restriction matrix has a unit upper-left 96×96 block and zero source-pivot to non-pivot-target block, so is an integral unit iff the induced comparison P3/N→X2/M of size 1728 is an integral unit. Nonpivot inputs may still map into M; do not constrain that block to zero. This statement takes quotients only to test determinant on the same legally carried raw matrices, not to reset other marks by arbitrary row moves. It does not assert that the residual admits a legal full unit or that arbitrary finite-prime solutions patch to determinant ±1.

## Sharper residual after cancelling the mandatory common identity

Every admissible second retraction is the identity on the common lattice C=P3∩X2. This is primitive in both compared lattices. It is q4-stable; all seven named labels remain the original marks throughout. Let A0 be the already primitive natural image of P3 under q2. Then C⊂A0 and q2|C is the identity. The selected source strip N is in the natural kernel, and its target M is complementary to A0 on the named donor directions. In particular neither strip intersects C nontrivially. More strongly C+N is primitive in P3 and C+M is primitive in X2: split P3 into its natural kernel and a section of the primitive image A0; the identity preimages C admit a section containing C since C is primitive in A0. The chosen N is primitive in that natural kernel. On the target, take the indicated primitive complements to the old natural image. Thus these are honest lattice quotients, not dimension-only cancellation.

The old true q4 sector counts (source, target, C, natural rank) are (720,720,360,480) in the zero sector and (1104,1104,744,864) in the identity sector. After dividing the mandatory identity on C, the exact comparison therefore has two size-360 sectors, with natural ranks 120 each. The 48 chosen A+ unit strips lie in the zero sector and the 48 J− ones lie in the identity sector, in source and target. In the frozen-strip branch, after canceling the obligatory identity as well, the exact residual comparison is two size-312 blocks; their remaining natural rank is 120 each. An affine correction stays legal on the original raw coefficient matrices first and annihilates the chosen pivot **source vectors** when the strip is frozen; only then take the induced residual. Do not prescribe its nonpivot-to-pivot components, and do not infer that the two residual blocks' allowed parameters are independent. This improves the generic 1728-square Schur description but does not prove a unit on either size-312 block.

## Exact obstruction and safe coordinate-freeze boundary for this strip

The fully frozen branch is impossible, even over Q. Work in the identity sector of q4, and set W=A4∩A9∩A12 within the original raw comparison. Use
`U=(P3∩W∩A1)+(P3∩W∩A5)` and
`V=(X2∩W∩A1)+(X2∩W∩A5)`.
Legal maps send U into V without any extra carry requirement, since each summand is an intersection of actual carried marks. Ranks of the two literal sums, of their intersections with the paired frozen source/target strip (N,M), and of their common-identity intersections are:

| Packet sign | dim U, dim V | dim(U∩N), dim(V∩M) | dim(U∩C), dim(V∩C) |
|--|--|--|--|
| E+ | 9,4 | 0,0 | 3,3 |
| E− | 7,9 | 0,0 | 7,7 |
| A+ | 0,0 | 0,0 | 0,0 |
| A− | 6,30 | 0,12 | 6,6 |
| J+ | 0,0 | 0,0 | 0,0 |
| J− | 24,18 | 6,0 | 10,10 |

The raw split coordinates and annihilator computations reproduce these ranks exactly over Q and separately over F2; all 24 E charts have the same shown reading. Cancelling C simultaneously is harmless for this witness: the two intersections with C+N and C+M have dimensions equal to the sum of the corresponding last two columns, also checked on the actual rows. Before any strip freezes, dim U−dim V = 24·3+4(−24+6)=0. Thus a full marked unit must map U **onto** V. If the whole N→M is frozen, quotienting gives induced source-minus-target rank +24, because 48 negative target pivots lie in V but only 24 corresponding source dimensions lie in U. Hence the total rank under full 96-source-vector freezing is at most 1800, even allowing every nonpivot row to hit M. This cut lies entirely in q4's identity sector. This is an upper bound of 1800 for the frozen case, not an assertion that the bound is sharp.

In fact the visible subset of the twelve J− pivot source vectors, using zero-based indices into the displayed J− list, is exactly `{0,2,6,7,8,10}`. They are independent and give the entire six-dimensional intersection U∩N in that signed block. Every one of the twelve corresponding A− target vectors is in V. Therefore **fixing the specified image of even one of the other six J− coordinate pivot vectors rules out a full unit**: its prescribed image lies in V but its preimage is not in U, contradicting invertibility and the exact tight cut. The 48 positive pivots and at most the 24 visible negative pivots may be frozen as far as this cut goes; no success for that partial branch is inferred here. To use the explicit integral strips as an affine base without this obstruction, leave all 24 invisible negative pivot source images available for correction. The actual integral chart maps and marks are unchanged in this prescription.


## Exact replays

The [independent integral reconstruction](sixteen-letter-eight-donor-primitive-strips.js) checks the marked equations, unit pivots and physical transports, and the [independent subspace and quotient calculation](sixteen-letter-eight-donor-primitive-strips-quotient.js) verifies the obstruction by exact unit elimination in the original coordinates. Both run with Node 18 or later from this directory and take the exceptional and clean source files in this order:

```sh
E=sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js
D=sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js
node sixteen-letter-eight-donor-primitive-strips.js "$E" "$D"
node sixteen-letter-eight-donor-primitive-strips-quotient.js "$E" "$D"
```
