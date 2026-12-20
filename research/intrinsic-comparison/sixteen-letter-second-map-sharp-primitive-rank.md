# Sharp primitive ranks for the original signed second comparison

The largest primitive ranks on the specified two packets are 74 out of 80 and 54 out of 60 in their two true dual orientations. These bounds are attained integrally. Across all twelve disjoint placements, allowing maps between different placements with the first and fourth projections fixed does not improve the corresponding totals, 888 out of 960 and 648 out of 720. Neither claim bounds characteristic-zero rank without the primitivity condition or closes the original sixteen-letter comparison.

This refines the [six-cross-arrow construction](sixteen-letter-second-map-disjoint-rank-improvement.md), on the same integral packets at main 1dacf6107d82ff78ff0ff94e17121302b24207fd and the same frozen companion maps. No change of physical marks, source or target, integral basis, chart multiplicity, or companion gauge is made. Write \(E=E^+\) for the exceptional rank-44 primal packet at \([3,5,9,14]\) and \(D=D^-\) for the actual annihilator sign of the clean rank-96 packet at \([3,5,9,2]\). Denote the fixed actual first and fourth retractions by \(q_1,q_4\), and the natural second by \(e_2\). The complete second-head comparison is \(q_2:P_3=A_3\to X_2=A_2\), of size \(80\times80\). The reverse true-dual comparison is \(60\times60\).

## Exact integral attainment

In addition to the 118 original entries of the six cross modes \(E\to D\), add the following **two** entries in the \(E\to E\) block, with zero-based row action:
\[
 (24,21,1),\qquad (25,21,1).
\]
The complete correction \(N\) has 120 nonzero entries, all of absolute value one. On the literal matrices, \(e_2N=0\), \(Ne_2=N\), \([N,q_1]=[N,q_4]=0\), and \(N\) carries all seven \(K_2\) marks. Thus \(q_2=e_2+N\) has the same image and is a retraction commuting with the two fixed companions. On the true dual use \(1-q_i^{\mathsf T}\), so the assertion about the correction is complementary transpose of the whole operator.

Exact unit elimination and its zero residual give
\[
  \operatorname{Smith}(q_2|P_3)=(1^{74},0^6),\qquad
  \operatorname{Smith}(q_2^\vee|P_3^\vee)=(1^{54},0^6).
\]
The natural baseline ranks are 67 and 47. As in the preceding proof, ambient raw-target elimination computes these Smith factors in the literal head lattice because its inclusion is primitive. The independent E/D permutation table in the preceding proof still works: the exact script reconstructs the frozen published companion matrices, and verifies all actual marks, the three commutators and four companion units, and the complete two new Smith computations on all twelve disjoint placements. The raw chart allocation remains \(48+288\) per paired sign placement family, with no new scalar draw. At the original weight \(b=w_G/161280\) the rank gain is \(12\cdot7b=w_G/1920\) in each orientation family and \(w_G/960\) combined. No claim is made that this can share the same exceptional slots with other alternatives.

## A complete characteristic-two bound

This is a bound for **every** second-head retraction onto the same \(X_2\) on this representative mixed packet, retaining the actual \(q_1,q_4\) and carrying the actual \(K_2\) marks. It is not a bound for a rank-one ansatz, a particular transport, or sampled coefficients. Work over \(k=\mathbb F_2\). Since two retractions onto the same subspace agree on that subspace, a candidate is uniquely \(e_2+N\) satisfying \(e_2N=0\), \(Ne_2=N\). Conversely these two conditions ensure image \(X_2\) and retraction, since they force \(N^2=0\). The actual frozen q1,q4 are block diagonal, so the four directed \(E,D\) blocks of \(N\) can be treated separately, before imposing the physical comparison.

For a source block \(S\) and target block \(T\), use the common \(q_1,q_4\) eigenvalues \(a,b\in\{0,1\}\). The four sectors give the entire linear space of strict intertwiners: the source functionals \(f\) solve \(e_{2,S}f=0,\ q_{1,S}f=af,\ q_{4,S}f=bf\), and the target rows \(v\) solve \(ve_{2,T}=v,\ vq_{1,T}=av,\ vq_{4,T}=bv\). Choose bases of these genuine kernels over \(k\); the outer products \(fv\) give the full strict intertwiner basis before the carries. Completeness follows from simultaneous splitting under the three commuting idempotents, valid also in characteristic two. Equivalently, writing in the joint eigenspace direct sums, every strict commuting block goes from second-negative to second-positive and preserves both other eigenvalues. In particular it need not be a single outer product.

For each actual carry \(\ell\in K_2\), take a generator \(x\) of the physical source \(A_\ell\) and a generator \(y\) of the physical target annihilator \(A_\ell^\perp\). There is **one** equation
\[
   \sum_{a,b,i,j} (x f_{a,b,i})\,z_{a,b,i,j}\,(v_{a,b,j} y^{\mathsf T})=0.
\]
It is formed with the same full generator and annihilator across all sectors. This is equivalent to carrying the mark, and does not split oblique marks by signed coordinates. Annihilator tests remain complete over \(k\) because these original marks are primitive (each local root edge or scalar mark gives an honest split sublattice). Binary elimination in the four directed blocks gives:

| Directed block | Variables by sectors (00,01,10,11) | Variables | Carry rank | Full solution dimension |
|---|---|---:|---:|---:|
| \(E\to E\) | (36,8,8,24) | 76 | 46 | 30 |
| \(E\to D\) | (96,192,192,128) | 608 | 458 | 150 |
| \(D\to E\) | (0,4,4,48) | 56 | 24 | 32 |
| \(D\to D\) | (0,96,96,256) | 448 | 448 | 0 |

Restrict the complete homogeneous basis to the actual \(P_3\); 182 basis vectors have nonzero comparison, without implying independence or an equality of dimensions on that image. Choose \(A=(e_2+N)|_{P_3}\) from the exact integral witness above, reduced modulo 2. Hence \(\operatorname{rank}A=74\). Viewing the physical \(P_3\) in the order of its actual chart bases and \(X_2\) inside the 140 raw ambient rows, the supplied certificate gives:
- \(U\subseteq P_3\) of dimension 44 and \(W\subseteq X_2\) of dimension 38;
- \(A(U)\subseteq W\), and \(H(U)\subseteq W\) for each homogeneous basis comparison \(H\).

The explicit bit supports of the two bases are in the JSON certificate. To generate them, start with \(\ker A\), add all images under the homogeneous basis to \(W\), and take their full preimages under \(A\). Every enlarged \(W\) in the calculation lies in \(A(P_3)\). The successive \((\dim U,\dim W)\) are \((24,18),(44,38),(44,38)\), with direct verification of both image containments at the end. The program performs a separate independence check on the supplied-basis construction for \(U\); \(W\) is stored in binary row echelon form. This gives
\[
  \operatorname{rank} (A+H)\le (\dim P_3-\dim U)+\dim W=36+38=74
\]
for the full affine comparison space, not just for specially chosen values of the coefficients. Ranks of the affine representative and of the literal carry systems are computed by elimination over \(\mathbb F_2\); the bound on each map follows from the common containment, not from optimality of the representative search.

The true dual characteristic-two maximum is 54: for a retraction onto \(X\) on an ambient \(n\)-space and a marked domain \(P\), the rank of the complementary transpose on \(P^\perp\) is \(n-\dim P-\dim X+\operatorname{rank}(q|P)\), using \(\ker((I-q^{\mathsf T})|_{P^\perp})=(P+\ker q)^\perp\). Here \(n=140\) and \(\dim P=\dim X=80\). Reduction of every integral admissible comparison is among those just tested, so an integral comparison with **primitive image** has rank at most 74 (54 in the true dual). The exact attained Smith factors make these bounds sharp over \(\mathbb Z\) with the primitivity requirement, and the attained unit Smith blocks remain unit blocks after every prime-power reduction. The upper bound by reduction does not exclude higher characteristic-zero rank with nonunit even Smith factors.


## Sharpness when maps mix the twelve placements

Keep the same original physical frames and the same frozen companion maps verified in the sharp primitive construction. This theorem concerns one orientation family \(E^+\oplus D^-\) across all twelve approved disjoint placements, or the true dual family \(E^-\oplus D^+\) separately. It permits arbitrary off-diagonal second-head arrows between placements. It does not assert a bound for joint mixing of both true orientation families together, for unallocated chart classes, or if the first/fourth maps change.

The binary invariant given as explicit bases in the sharp primitive proof admits an actual split:
\[
 U=U_E\oplus U_D,\quad (\dim U_E,\dim U_D)=(16,28),\qquad
 W=W_E\oplus W_D,\quad (\dim W_E,\dim W_D)=(6,32).
\]
Here \(U_E,U_D\) are the projections of the 44-dimensional \(U\) to the literal \(P_3\) coordinates of the two packets; their ranks are 16 and 28, so \(U\) is their direct sum. The target certificate basis is already block-pure, giving the split of \(W\). Normalize the 12 clean gauges by transporting the whole comparison, and express the 12 exceptional gauges in the representative raw chart coordinates using the exact independent E/D permutation table. This keeps all literal marks and head images unchanged in the normalized coordinates; it does not identify their chosen first/fourth matrices.

The standalone checker below forms **every** directed marked Hom between these 13 gauge types. Each homogeneous solution imposes the same coupled actual carry equations as in the main proof. Across all 144 ordered \(E_i\to E_j\) pairs, the variable width and solution dimension are \((76,30)\); across all twelve \(E_i\to D\), \((608,150)\); across all twelve \(D\to E_i\), \((56,32)\); and for \(D\to D\), \((448,0)\). For every basis solution \(H\) in each of these systems, the code checks \(H(U_{\rm source})\subseteq W_{\rm target}\) by pairing the physical \(P_3\) vectors of the source \(U\) with all actual ambient annihilators of target \(W\). It also checks the natural \(e_2(U_{\rm source})\subseteq W_{\rm source}\) on each actual gauge. There are no necessary-only relaxations in these Hom systems.

For \(m\) exceptional slots and \(n\) clean slots in this normalization, the resulting common \(U\)-rank is \(16m+28n\), and common \(W\)-rank is \(6m+32n\). Because the companions are block diagonal, every candidate second-head variation decomposes into the tested directed Hom constraints on each ordered source/target pair even if it is not itself block diagonal. Thus its comparison rank modulo 2 is at most \(10m+64n\), or the smaller trivial source/target ranks if applicable. This is also the bound for a primitive integral image. The dual rank formula gives the corresponding bound \(26m+28n\) under true annihilator duality. In the full balanced twelve-placement allocation the bounds are \(888/960\) and \(648/720\), sharp by the already verified integral direct sum of the twelve maps of rank \(74\) and \(54\) respectively.

## Exact replays

The [integral and binary representative replay](sixteen-letter-second-map-sharp-primitive-rank.js) checks the marked equations and exact Smith reductions. The [binary subspace certificate](sixteen-letter-second-map-sharp-primitive-rank.json) lists bases for the common source and target subspaces. The [cross-placement replay](sixteen-letter-second-map-sharp-primitive-rank-cross-placement.js) checks all 169 directed pairs of the actual fixed projection systems. Each script takes the two source replays listed in the [original construction](sixteen-letter-second-map-disjoint-rank-improvement.md). The independent audit checked the implications by row-space membership directly rather than using the construction's basis for the homogeneous solutions.
