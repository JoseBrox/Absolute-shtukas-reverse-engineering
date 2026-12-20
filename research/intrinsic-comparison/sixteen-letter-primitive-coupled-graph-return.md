# Four primitive coupled return directions on the original complement

This is a constructive step on the original paired degree-one graph inventory with its exact frozen first and fourth companions. It leaves the [entry-bound-nine integral comparison](sixteen-letter-eight-donor-small-integral-isomorphism.md) \(A:P_S\to X_S\) on the solved packet unchanged. It realizes one primitive Schur return per solved quarter from an unused original \(J^-\) coset of class \(J=[3,4,9,5]\) into a different unused original \(K^-\) coset of class \(K=[1,7,8,2]\). Both genuine signs of each packet remain in the physical allocation; the new arrows touch only the indicated negative sign on the complement. This does not construct an integral unit on the enlarged complement or establish the rest of the original sixteen-letter comparison.

## The actual induced quotient map

Use row action and the existing quarter order \(E_0^+,E_0^-,E_1^+,E_1^-,A^+,A^-,J^+,J^-\) with counts \(4,4,2,2,1,1,1,1\). On this quarter \(P_S,X_S\) have rank 456. Use \(U=A_1\cap A_5\cap A_{13}\). The primitive outgoing defect is \(L/(P_S\cap U)\) with \(L=A^{-1}(X_S\cap U)\), of rank 38; all legal natural scalar outgoing functionals annihilate a primitive rank-12 sublattice there.

The [sparse integer data](sixteen-letter-primitive-coupled-graph-return.json) specify:
- a literal integer row \(y\in P_{J^-}\cap U\);
- a strict marked incoming block \(C:J^-\to S\), using the nine zero-based solved quarter slots 0 through 8;
- a strict marked outgoing block \(B:S\to K^-\), supported in solved slots 0 and 1.

Each sparse matrix row stores pairs of zero-based column index and integer string. Companion matrices use the actual published graph-chart coordinate order. The direct verifier checks \(e_2N=0,\ Ne_2=N\), both exact companion intertwining equations and all seven literal \(K_2\) carries on every new block. It executes 110,560 actual source-generator/target-annihilator products. There is no assumption of markedness of any rank-one summand. In fact the two raw outgoing blocks have exact ranks 4 and 3. Their coupled carry equations, not individually legal rank-one terms, are what make the output possible.

The check directly evaluates \(C(y)\) in the original \(X_S\)-coordinates and verifies it belongs to \(X_S\cap U\). It independently multiplies the given full literal \(P_S\)-row \(p\) by the installed full \(456\)-square comparison and checks \(pA=C(y)\). So \(p\) is the actual frozen inverse image, not a reconstruction in a rational or approximate flag. It tests all 334 exact common-eigenfunctional rows for the six exhaustive natural-scalar mask families and finds them zero on \(p\). This proves \(p\) projects into the actual scalar-blind lattice, independently of any choice of rational basis for that lattice.

The output \(pB\) is computed in the raw target chart and expressed in the exact primitive quotient \(X_{K^-}/(X_{K^-}\cap U)\), of rank \(96-25=71\). With the natural second retraction on the complement, the component of \(D\) there is zero on this \(U\)-input. The Schur comparison \(D-CA^{-1}B\) on \(y\), modulo the target \(U\)-cut, therefore has the explicit row with entries \(-1\) at zero-based quotient coordinates 11 and 14 and all other entries zero. The row is primitive. In particular the detected blind class is nonzero and primitive, and the witness controls the **coupled** Schur return, not just independent spans for \(B\) and \(C\). No other \(U\)-directions or any \(W\)-simultaneous comparison are certified here.

## Exact allocation on original slots

The available clean \(J\) and \(K\) class multiplicities outside the solved allocation are eight and twenty-four. The following complete \(H_{24}\) cosets use distinct original graph charts and the original weights:

| solved quarter | unused input \(J\) coset | unused output \(K\) coset |
|---|---|---|
| 1 | [5,2,9,3] | [1,7,8,2] |
| 2 | [3,8,6,10] | [1,11,4,2] |
| 3 | [6,1,10,3] | [1,7,8,4] |
| 4 | [5,2,12,6] | [1,13,2,4] |

The corresponding left template permutations on J are \([1,4,2,8],[2,1,8,4],[2,4,1,8],[4,1,2,8]\), and on K they are \([1,2,4,8],[1,2,8,4],[1,4,2,8],[1,4,8,2]\). The verifier checks the transported actual literal marks and natural projections on all these graph charts, and checks that their 192 graph charts per sign are disjoint from one another and from the 288 solved graph charts per sign. The frozen companion maps are the published transports of each whole original class, without a new gauge. Thus four copies of the witnessed primitive return fit simultaneously at the original multiplicities and produce four independent certified Schur directions, one in each actual quarter. This does not use or alter any scalar coordinate slot.

## Exact replays

The [raw replay](sixteen-letter-primitive-coupled-graph-return.js) checks the marked equations before taking the quotient, the exact inverse preimage, and the final primitive row. An independent raw calculation verified the same row and the scalar annihilation; the [independent physical allocation check](sixteen-letter-primitive-coupled-graph-return-allocation.js) enumerates the unused original chart placements separately. From this directory use Node 18 or later:

```sh
E=sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js
D=sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js
node sixteen-letter-primitive-coupled-graph-return.js "$E" "$D" \
  sixteen-letter-eight-donor-small-integral-isomorphism.json sixteen-letter-primitive-coupled-graph-return.json
node sixteen-letter-primitive-coupled-graph-return-allocation.js "$E" "$D"
```
