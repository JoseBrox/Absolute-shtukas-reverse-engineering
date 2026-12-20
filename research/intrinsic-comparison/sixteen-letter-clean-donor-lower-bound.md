# A seven-donor lower bound for the original signed comparison

With the original fourth projection fixed, a full marked second comparison for all 24 exceptional matched-sign pairs requires at least seven matched-sign pairs from the 46 approved clean classes. Five suffice for the unprojected rank tests, but the projected sums eliminate both such choices, and an intersection with the kernel of the fourth projection eliminates the last six-donor choices. The result does not construct an isomorphism with seven donors or rule out other original inventories, unmatched signs, or changes to the earlier projections.


[With both the first and fourth projections fixed](sixteen-letter-eight-donor-lower-bound.md), the complete marked comparison excludes all seven-donor allocations as well. The bound below needs only the fourth projection.

## 1. Objects, original inventory, and carries

Write `P=A3`, `X=A2`, and `K={1,4,5,8,9,12,13}`. For each set of labels S in K, `P_S=P∩⋂_(i in S) A_i` and `X_S` analogously. In each actual signed packet define `Δ(S)=dim P_S−dim X_S`, add across opposite signs, and write `W={4,9,12}`. A second comparison isomorphism means that the integral projection q2 restricts to an isomorphism P→X, preserves each actual named K mark on the ambient carrier, and commutes with the already fixed q4. In particular P and X are q4-invariant, since indices 2 and 3 belong to the fourth head's literal carried list. Restricted q4 images are therefore precisely P∩A4 and X∩A4. This proves the mandatory equality `Δ({4})=0` on any standalone unit packet. No inverse carrying all other intersections is assumed.

E is the existing E44 packet of exceptional type [3,5,9,14] with its genuine graph and scalar-coordinate reserve, not a replaced decoration. There are 24 original E H4 quartets in each sign; each E positive/negative pair has the same ranks below. The clean donor menu is exactly the 46 approved decorated H24 classes, 660 original 24-chart cosets per sign, from the three disjoint verified covers (41 class representatives of total 540 from the first source, one [1,2,4,9] of count 24 from the second, and four of total 96 from the third). The source documents and pinned machine inputs under `research/intrinsic-comparison/` are:

- `sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.md` and `.js`: actual exceptional E44, scalar masks, maps, and all 24 original quartets.
- `sixteen-letter-degree-one-clean-orbit-fourth-head-unit.md` and `.js`: first 41 approved H24 types and their original chart data.
- `sixteen-letter-degree-one-clean-orbit-sharp-boundary.md`: additional [1,2,4,9] and multiplicity.
- `sixteen-letter-degree-one-joint-first-fourth-conjugation.md` and `.js`: further four 96-orbit classes and their actual fourth-head retractions.
- `sixteen-letter-mixed-five-graph-pairs-full-two-head-comparison.md`: three original graph decorations used by the rank-296 alternative.

The H24 physical block consists of right composition by the maps with columns `(a xor p,2,d xor q,8)`, where a,d are distinct in {1,4,5} and p,q are in {0,2}. Left relabelings permute {1,2,4,8}, the four nonzero vertex labels of the standard five-vertex root chart. Canonical frames are the lexicographically least frames of actual right cosets. For A=[1,7,2,8], the four actual cosets are [1,7,2,8], [1,11,2,4], [1,13,4,2], [2,14,4,1]. For B=[1,15,2,4] and B'=[1,15,2,7] there are 12 each; the replay prints all, and the canonical named representative may be used for a single B or B'. A, B and B' are disjoint as actual raw frame sets; they avoid all 96 exceptional E underlying graph charts, the previously used D=[3,5,9,2] class, the named H140/H236 clean reserve classes [1,3,12,4], [1,3,12,7], [1,2,12,5], and the three original 296 graph decorations [3,5,12,11], [3,5,12,14], [3,7,12,9] under left vertex relabeling. This is a claim for these named source reservations, not unrelated subsequent allocations. Original scalar masks can be kept exactly as in E; the new donors are graph-only. The lower bound allows all 660 approved cosets even if reserved, so excluding additional allocated classes cannot invalidate it.

## 2. Carrying sums of two meet cuts gives a new necessary condition

For masks S,T, a unit must inject P_S+P_T into X_S+X_T. The signed charge is
`C(S,T)=Δ(S)+Δ(T)−Δ(S∪T)`,
since `P_S∩P_T=P_(S∪T)` and likewise for X. Thus `C≤0` for all 8,256 unordered selections of two masks including repetition. The ranks are field-independent: on the positive graph blocks each mark is whole, zero, or a primitive root line in the edge lattice on five vertices. Distinct edge roots are independent over any residue field; the dimension of their arbitrary sum is the rank of the corresponding forest, whose integral incidence spans a primitive sublattice. On the true negative chart, an intersection is the annihilator of the corresponding sum of positive marks. On the authenticated scalar-coordinate blocks the statements are rank-one full/empty. For the grouped sum-of-two cuts one needs no additional field-independence assertion, since the rank difference is exactly the formula above. The replay evaluates the same rank lists over F2 on the original raw colored blocks. The unit test is necessary already over that field.

For example, 12 E plus one A has `Δ({4})=Δ(W)=0` and passes all 128 pure meet inequalities; it fails the sum of the relative `W∩A1` and `W∩A5` cuts. Exact (source,target) in E+ is (9,4), E− (7,9), A+ (0,0), A− (6,30). Total paired charge 12×3−24=12. The same charge is entirely inside im q4 because both summands lie in A4. Among all paired single clean donors with negative A4 charge and supporting integral E counts, the same test is strictly positive once A4 is balanced. Thus no one-donor menu used here passes the two-meet test.

## 3. Five is exactly optimal for the unprojected relative two-meet tests

Take `C_*=C({4,5,9,12},{1,4,9,12,13})`. Using the specified K ordering, bit masks are 54 and 115. The integer linear combination `−11Δ({4})+18C_*` has value 32 on an E pair and is at least −168 on every clean donor pair. See the exact table below. On a feasible unit `Δ({4})=0` and `C_*≤0`, hence for alpha E and t donors necessarily `32 alpha ≤168t`. For alpha=24, at least five donors. This bound allows any nonnegative combination of classes, including positive A4 charge types; it is not derived by considering only favorable signs.

The actual physical choice 24 E + four A + one B passes `Δ({4})=0` (48−96+48=0) and all 8,256 unprojected sum tests; 192 of these give equality and the maximum is zero. The respective W charge is 48−96+24=−24. B' is another five-donor choice passing these tests. Thus five is exactly the minimum for this explicit rank relaxation, not the actual marked problem.

For exhaustiveness at five: subtract −168 from each donor score. Nonnegative excesses must sum to at most `5×168−24×32=72`. Enumerate multisets of five with this exact budget, A4 balance and per-class original count upper bounds. Ten survive before the remaining sum tests; exactly two survive after those tests: four A and either B or B'. The replay checks every combination and test using integer arithmetic only.

## 4. Both five-donor menus fail an actual projected sum; at least six are necessary

Let `U_P=(P∩A1∩A12)+(P∩A4∩A5∩A12)` and replace P by X to define `U_X`. Commutation with the fixed q4 forces the second-head unit to inject `q4(U_P)→q4(U_X)`. This test is **image under q4 of the sum**, not intersection with im q4, nor the sum-of-two formula with q4 applied to the individual dimension-table terms. In general `q4(U∩V)≠q4(U)∩q4(V)`. Intersection with im q4 simply appends label 4 in a meet test. Intersection with ker q4 adds kernel equations; image q4(U) instead has dimension dim U − dim(U∩ker q4). The rank replay actually applies the literal projection matrices to the two cut carriers and takes the span. On the negative chart the map is the true complementary transpose `I−q4^T`; this calculation applies to row-vector coordinates and is valid at residue 2 without dividing by 2.

Over F2 the projected (source,target) pairs are:
   
| Packet | Positive | True negative | Paired charge |
|:--|:--:|:--:|--:|
| E, each original quartet | 9,4 | 10,13 | 2 |
| A | 0,0 | 24,48 | −24 |
| B | 0,0 | 52,0 | 52 |
| B' | 0,0 | 52,0 | 52 |

Thus both five-donor menus have strict charge `24×2+4×(−24)+52=4`. No integral marked unit with the stated frozen q4 exists with at most five paired clean donors for all 24 E pairs. Our fixed classes allow witnessing this at depth one, which obstructs any integral all-depth realization. The case B is also independently replayed at p=3,5,7 and 101 with identical projection ranks, but F2 suffices for the theorem. No assertion is made for different choices of q4 on the B or B' original charts. A is natural q4 there; B and B' use the exact published integral corrected fourth projections. The conjugacy over the saved class applies actual vertex permutations, preserves raw marks, and carries the chosen projection; it is not an assertion about arbitrary same-rank gauge changes.

## 5. Full clean census and dual certificate scores

A4 and W values below are paired signed source rank minus target rank. The certificate column is `−11A4+18C_*`. Classes may be omitted as already used without weakening the six lower bound.

| Decorated representative | Actual H24 cosets per sign | A4 | W | Certificate |
|:--|--:|--:|--:|--:|
| 1,2,4,8 | 12 | 4 | 4 | 28 |
| 1,2,4,10 | 12 | 4 | 0 | -44 |
| 1,2,4,11 | 24 | 4 | 3 | 10 |
| 1,2,4,13 | 12 | 4 | 4 | 28 |
| 1,2,4,15 | 12 | 4 | 4 | 28 |
| 1,3,4,8 | 12 | 4 | 4 | 28 |
| 1,3,4,9 | 24 | 4 | 3 | 10 |
| 1,3,4,11 | 12 | 4 | 0 | -44 |
| 1,3,4,12 | 12 | 4 | 4 | 28 |
| 1,3,4,13 | 24 | 4 | 3 | 10 |
| 1,3,4,15 | 12 | 4 | 4 | 28 |
| 1,3,12,4 | 12 | -4 | 4 | 116 |
| 1,3,12,7 | 12 | -4 | 0 | 44 |
| 1,6,10,2 | 24 | 12 | 7 | -6 |
| 1,6,10,3 | 24 | 12 | 9 | 30 |
| 1,6,10,8 | 12 | 12 | 10 | 48 |
| 1,6,10,9 | 12 | 12 | 12 | 84 |
| 1,6,10,14 | 12 | 12 | 6 | -24 |
| 1,6,10,15 | 12 | 12 | 12 | 84 |
| 1,7,2,8 | 4 | -24 | -24 | -168 |
| 1,7,2,9 | 12 | -24 | -16 | -24 |
| 1,7,2,11 | 12 | -24 | -16 | -24 |
| 1,7,2,15 | 4 | -24 | -24 | -168 |
| 1,7,8,2 | 24 | -20 | -19 | -104 |
| 1,7,10,3 | 24 | -16 | -13 | -58 |
| 1,7,10,8 | 12 | -16 | -16 | -112 |
| 1,7,10,9 | 12 | -16 | -10 | -4 |
| 1,7,10,14 | 12 | -16 | -10 | -4 |
| 1,7,10,15 | 12 | -16 | -16 | -112 |
| 1,15,2,4 | 12 | 48 | 24 | -168 |
| 1,15,2,5 | 24 | 48 | 32 | -24 |
| 1,15,2,7 | 12 | 48 | 24 | -96 |
| 3,4,9,1 | 12 | 12 | 10 | 48 |
| 3,4,9,5 | 12 | 12 | 6 | -24 |
| 3,4,9,11 | 4 | 12 | 12 | 84 |
| 3,4,9,15 | 4 | 12 | 12 | 84 |
| 3,5,9,1 | 12 | -4 | -6 | 8 |
| 3,5,9,2 | 12 | -4 | -2 | 44 |
| 3,5,9,7 | 12 | -4 | -6 | 8 |
| 3,15,5,1 | 4 | 24 | 24 | -156 |
| 3,15,5,7 | 4 | 24 | 24 | -156 |
| 1,2,4,9 | 24 | 4 | 3 | 10 |
| 1,2,12,5 | 24 | 0 | 5 | 90 |
| 1,2,12,7 | 24 | 0 | 5 | 90 |
| 1,2,12,4 | 24 | 0 | 5 | 90 |
| 1,2,12,6 | 24 | 0 | 1 | 18 |

## The exact six-donor census and genuine fourth-head image tests

Let P=A3, X=A2. Keep the notation and score of the five-donor analysis above. The mandatory A4 balance and score excess are exact integer tests. On six slots, the excess above six minimum scores is bounded by 6·168−24·32=240. Enforcing this with the exact class capacities and A4 equality leaves 91 multisets. Checking all 8,256 relative two-meet sums leaves 11.

For a marked relative subspace S_P and its counterpart S_X, fourth-head commutation makes an actual second-head unit inject q4(S_P) into q4(S_X). Apply this to these two words (replace P by X on the target):

- S_P=(P∩A1∩A12)+(P∩A4∩A5∩A12).
- S′_P=(P∩A1∩A9∩A12)+(P∩A4∩A5∩A9∩A12).

The actual image ranks use q4 in the primal and I−q4ᵗ in the genuine dual. The first test alone leaves five menus including one with charges −2,+6 in the two tests. Both tests together leave precisely the following four physical multisets, with zero charge in both tests:
  
- Four A=[1,7,2,8], and any two types from J=[3,15,5,1], J′=[3,15,5,7] (three multisets);
- Three A, one A′=[1,7,2,15], and two J.

The actual capacities are four cosets each of A,A′,J,J′, so these four candidates are not artifacts of unlimited duplicate weights. All 46 classes were included (660 original clean cosets per sign, pairwise disjoint and avoiding the 96 original exceptional graph frames). Omitting a previously reserved clean slot cannot undo this lower bound.

## The terminal kernel test, and why it is not a complementary-image calculation

Put U_P=(P∩A1∩A4)+(P∩A12), and similarly U_X. The desired unit must inject U_P∩ker(q4) into U_X∩ker(q4). This follows by forward carry on all named K₂ marks and commutation with fixed q4. It does not require U_P or U_X to be q4-invariant. In particular use the **true intersection with ker(q4)**, not (I−q4)(U_P), which is generally a different space.

The two exact kernel ranks in each sign, found from the raw equations, are:

| Packet | Primal source→target | True dual source→target | Paired charge |
|---|---:|---:|---:|
| each of the 24 accepted E gauges | 1→0 | 6→8 | −1 |
| A or A′ | 0→0 | 24→24 | 0 |
| J or J′ | 0→0 | 24→0 | +24 |

For each row, use the actual word basis obtained from root-difference lines or component indicators in the true dual. The independent computation finds the kernel twice. First, over F2, it forms the synchronized row reduction on pairs (u,q4u), starting with an actual basis of U; every row with zero second coordinate yields an explicit independent kernel vector in U, which is tested against the actual q4. Second, over the integers, the sum generator matrix is primitively reduced to an integer basis of U by unit row operations. These operations are tracked. Apply actual q4 to this basis, and do unit-pivot row elimination on the image matrix while carrying the same integral operations on the basis of U. The zero-image residual vectors in U are the exact kernel basis; all are checked to be annihilated by q4 and to generate a primitive lattice. The nonzero Smith invariants of the image are all 1, with zero integer Schur block. This holds not only on the four final menus, but for all three tested word operations on each E raw gauge and all 12 participating clean types, in both signs.

For each positive chart, the relative intersections are zero, an edge line, or the whole block. A spanning forest proves primitivity of sums of edge lines. On the true dual, the relative intersections have bases of component indicators, omitting the component containing the base vertex. For a sum from two partitions, negate the second set of indicator columns. Each row has at most one +1 and one −1, so a square minor is 0 or ±1: expand along a row of support at most one, or use the zero row sums when all rows have both entries. This proves primitivity, and the same partition equations describe the actual relative intersections after reduction. Thus the original U basis reduces to the actual sum of the reduced relative cuts. Since q4(U) is primitive and the tracked unit elimination exhibits U→q4(U) as an identity block and zeros, the kernel of this restriction also commutes with reduction at every prime and every depth. Its capped length is h times the displayed rank. The same applies to the two earlier image tests, by their own exact integral certificates. Thus all eliminations of the six-donor menus hold over Q, over every residue field, and on literal finite-length marked comparisons at every prime and depth h>0. The final strict charge on each of the four menus is 24·(−1)+2·24=24, or excess source length 24h at depth h. Consequently **at least seven** whole paired approved clean donors are necessary for the fixed 24 E pairs. No positive comparison on seven is inferred.

## Replay

Run the [exact replay](sixteen-letter-clean-donor-lower-bound.js) from this directory with Node 18 or later. It reconstructs the raw rank tables and projected sums from the three existing source replays, rather than reading the table printed above.

```sh
node sixteen-letter-clean-donor-lower-bound.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-degree-one-joint-first-fourth-conjugation.js
```

The [independent integral replay](sixteen-letter-clean-donor-lower-bound-independent.js) additionally checks primitive image and kernel bases in the original coordinates. It takes the same inputs, with `sixteen-letter-degree-one-clean-orbit-sharp-boundary.js` inserted before the joint-conjugation script. It verifies the projected discrepancies (4h) and (24h) at every prime-power depth (h) through integral unit pivots and zero residual matrices.
