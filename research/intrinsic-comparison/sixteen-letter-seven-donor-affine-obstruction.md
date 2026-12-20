# Exact rank obstruction for one seven-donor allocation

## Actual carrier and conclusion

Use the published exceptional rank-44 graph–coordinate packet \(E\) in all 24 of its original occurrences per true sign. Use four original rank-96 clean cosets in class \(A=[1,7,2,8]\), two in class \(B=[1,6,10,14]\), and one in class \(C=[3,15,5,1]\), in both true signs. The two original public chart constructors are \(\texttt{sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js}\) and \(\texttt{sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js}\) in \(\texttt{research/intrinsic-comparison/}\) (their contents at main 1dacf6107d82ff78ff0ff94e17121302b24207fd suffice). All first and fourth retractions are fixed at their established physical gauges; all physical marked sublattices are retained. The candidate \(q_2:P_3\to X_2\) is \(1728\times1728\) on the paired true signs. We allow \(q_2\) to couple different raw packets, original placements, and the two true signs arbitrarily.

**The maximum rank over \(\mathbb F_2\) is 1704 out of 1728.** An integral comparison isomorphism for this allocation would remain an isomorphism modulo 2, so it cannot exist with the first and fourth projections fixed. This is a calculation of the complete admissible binary affine comparison space, not another check of scalar ranks or separately projected marks. It is local to this chosen menu/gauges, does not exclude other donor allocations, and does not assert an integral lift of the rank-1704 attainment.

The seven literal clean coset representatives are:

| Class | Actual original coset representatives |
|---|---|
| A | \([1,7,2,8]\), \([1,11,2,4]\), \([1,13,4,2]\), \([2,14,4,1]\) |
| B | \([1,6,10,14]\), \([1,10,6,14]\) |
| C | \([3,15,5,1]\) |

The respective pointwise-mark-preserving left template permutations taking the class templates to those physical cosets are \((1,2,4,8),(1,2,8,4),(1,4,8,2),(2,4,8,1)\) for A; \((1,2,4,8),(1,2,8,4)\) for B; and \((1,2,4,8)\) for C. The code matches each left image with the actual right physical coset using the published 24-element physical subgroup. By exact frame IDs the 24 exceptional packets occupy 96 distinct original graph charts, and the seven clean packets occupy 168 disjoint original graph charts, per true sign. The clean packet maps use the corresponding published conjugation of the whole class representative. On exceptional packets the script reconstructs **each frozen published** gauge before pulling it back by its pointwise-mark-preserving template permutation. In the normalized physically labelled coordinates these 24 gauges form two distinct binary types \(E_0,E_1\) of multiplicities 16 and 8. This normalization checks both primal and dual mark bases against the actual annihilator bases and does not assume the gauges are all equal or template-invariant.

## Complete affine parameter space

For row action write \(q_2=e_2+N\), with \(e_2\) the literal natural retraction. The same-image retraction condition is equivalent to \(e_2N=0\) and \(Ne_2=N\). The fixed companions are block diagonal. Thus a homogeneous variation is precisely an arbitrary matrix of directed blocks \(N_{ij}\), each a strict intertwiner carrying every literal \(K_2\) mark. There is no assumption of companions' invariance of an oblique mark. A split into ten gauge types includes both signs, using \(I-q_i^{\mathsf T}\) on the true dual and the actual annihilator marks.

For each ordered source and target gauge type, parameters are the tensor of source functionals in \(\ker e_{2,S}\) and target vectors fixed by \(e_{2,T}\), with matching \(0/1\) eigenvalues for each of the two companions. Here functionals are columns, vectors are rows, and the condition on a column is \(e_{2,S}f=0\). The four sectors together span **all** strict intertwiners because the three given retractions on each block commute and split, also over \(\mathbb F_2\). For each source mark generator \(x\) and target annihilator row \(y\) on one literal \(K_2\) label, impose the single full equation
\[
  \sum_{a,b,i,j}(x f_{a,b,i})\,z_{a,b,i,j}\,(v_{a,b,j} y^{\mathsf T})=0.
\]
Using all seven labels gives an equivalence with the full marked carry. Primitive original mark bases and their annihilators remain exact upon reduction. Solve each of the 100 resulting directed systems by binary elimination. The code then takes the restriction to actual \(P_3\), expressing it in the actual basis of \(X_2\), and eliminates again to obtain an explicit basis of the space of possible **comparison differences** for each directed pair. Restriction and compression therefore lose no possible difference. The JSON certificate gives all widths, dimensions and restricted dimensions; zero source-to-target capacity in a type is treated literally.

## Split common invariant and binary attainment

In the following table the local \(U\) and \(W\) live in the literal \(P_3\) and \(X_2\) bases, respectively. Their explicit independent supports are in keys \(\texttt{C.V}\) and \(\texttt{C.W}\) in the JSON file.

| Gauge type | Multiplicity | \(P_3\) | \(X_2\) | \(U\) | \(W\) |
|---|---:|---:|---:|---:|---:|
| \(E_0^+\) | 16 | 20 | 8 | 10 | 2 |
| \(E_0^-\) | 16 | 24 | 36 | 12 | 16 |
| \(E_1^+\) | 8 | 20 | 8 | 10 | 2 |
| \(E_1^-\) | 8 | 24 | 36 | 12 | 16 |
| \(A^+\) | 4 | 24 | 0 | 0 | 0 |
| \(A^-\) | 4 | 72 | 96 | 48 | 72 |
| \(B^+\) | 2 | 12 | 24 | 2 | 8 |
| \(B^-\) | 2 | 84 | 72 | 20 | 14 |
| \(C^+\) | 1 | 24 | 96 | 0 | 24 |
| \(C^-\) | 1 | 72 | 0 | 48 | 0 |

For each local type, the natural comparison carries its \(U\) into its \(W\). For **every** directed type pair, all basis differences carry \(U_{\rm source}\) to \(W_{\rm target}\). The code makes these two direct span checks independently of how the invariant was found. Consequently arbitrary marks-respecting cross-copy and cross-sign mixing still takes the total \(U\) into the total \(W\). We obtain
\[
 \dim U=812,\qquad \dim W=788,\qquad
 \operatorname{rk}(q_2|_{P_3})\le (1728-812)+788=1704.
\]
The net split invariant charge \(\dim U-\dim W\) for the paired true signs of one packet, in the same gauges, is \(+4\) for either \(E\) type, \(-24\) for \(A\), 0 for \(B\), and \(+24\) for \(C\). In particular the same bases give the necessary charge \(4n_E-24n_A+24n_C\le0\) for an integral unit on any multiplicities *using only these tested gauge types*. This inequality is not established for different original donor classes or companion gauges.

The deterministic binary comparison obtained by choosing coefficients with seed 300309 in the fully parameterized allowed spaces has rank 1704. That matrix both supplies attainment over the field and allows the invariant supports to be regenerated by a kernel/preimage iteration: start with its kernel, apply the homogeneous spaces, and take full preimages of the resulting image span under the representative. The iteration stabilizes at \((812,788)\). The concrete typewise basis and direct closure checks, not the sample rank, prove the upper bound. An integral unit would reduce to a binary unit; hence it is excluded at every proposed integral lifting depth. We make no unconditional rank claim over \(\mathbb Q\), and no primitive integral construction on this seven-donor allocation.

## Exact replays

The [construction replay](sixteen-letter-seven-donor-affine-obstruction.js) reconstructs the original lattices, solves each of the 100 directed systems and verifies the rank-1704 matrix and the two invariant subspaces in the [basis certificate](sixteen-letter-seven-donor-affine-obstruction.json). The [independent replay](sixteen-letter-seven-donor-affine-obstruction-independent.js) instead expresses the invariance equations in the row spaces of the marked constraints and verifies 35,964 memberships. It does not use a searched matrix or the construction's kernel computation for the upper bound.

From this directory, pass `sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js` and `sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js` to either Node script. The independent replay also takes `sixteen-letter-seven-donor-affine-obstruction.json` as its last argument. Compare the [lower bound for the complete approved inventory](sixteen-letter-clean-donor-lower-bound.md); the result here does not eliminate the other seven-donor allocations.
