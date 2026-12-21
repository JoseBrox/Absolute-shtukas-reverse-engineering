# The word metric reverses the fixed short orientation

**Scope.** Keep the declared four-K \(A/B\) family of the [repair robustness calculation](retuning-the-two-or3-landings42.md), the actual old relative return, and the same 181 stable readers. There are two different positive energies one might reasonably assign to this family. The raw-arrow energy, summed on an arrow and its true signed mate, does not orient the best short placement. The **induced word energy of the full stable alternating return** does, but in the opposite direction to the original short routing. This is a counterexample to using that otherwise natural metric selection to recover the incumbent routing, not to the arithmetic rigidity for fixed coefficients.

More precisely, at the smallest feasible \(B\)-only cap, \(4\), the active minimizer of the stable return is \((r(0),r(4))=(10,4)\), uniquely with the weights below. With only the original total raw cap \(590\), the active minimizer is \((7,5)\) instead. Passive routings still tie once the active pair and its weights are fixed. These statements compare finite pointed word geometries and do not assert that any of these minimizations is prescribed by AP-007. They use the admissible arithmetic weight family, not the extra optional restriction that the raw repair agree coefficient by coefficient with the short incumbent modulo 7.

## 1. The metric is a word metric, not a routing score chosen to fit

Use the counting Euclidean metric on the actual finite word basis. For a five-vertex graph component the original positive rooted basis \(e_v-e_0\) has Gram \(I+\mathbf1\mathbf1^\top\); the true negative quotient by constants has the reciprocal Gram. This is the independently specified word metric used in the [primary signed-chart comparison](word-metric-selection-in-six-signed-scalar-modes.md). Apply the same construction to the actual rooted K components. For OR3 the two horizontal word indices give the ordinary orthonormal tensor-word basis, with one unit of measure per word and no averaging factor. The counting prescription and finite pointed word realization are supplied geometry; the Gram restrictions and reciprocal mate Grams are forced only **after** making that choice. Neither the bare relative equations, the abstract incidence ranks nor the ordinary terminal volumes determine the positive word metric or a minimization rule. The stable reader metric is the **restriction** of these metrics to its actual raw row basis; in particular independent reader coordinates are not declared orthonormal.

In an actual K copy the \(A\) shape is supported on physical graph frames 20, 22 and 23; \(B\) is on 16 and 19. These are disjoint, and the two stable K roots are on different graph frames and both have squared length 2. Pole changes transport the actual words and rooted lattice bases, not numerical addresses. All copies of OR3 carry the same word metric and the same local constraints. Different physical copies and graph components are orthogonal. The fixed, uncorrected 77 left readers may also be given any fixed positive block metric orthogonal to the eight corrected K roots; it does not affect the comparisons below.

For the raw \(K\)-to-OR3 arrow, the inverse Gram of a rooted source block is \(I-\tfrac15\mathbf1\mathbf1^\top\). There is only one supported row per such block for the \(A/B\) shapes. The three \(A\) raw row squared lengths are \(9,33,12\); the two \(B\) raw row squared lengths are \(9,9\). The squared Hilbert–Schmidt norms of the shapes in the word realizations are therefore \(216/5\) and \(72/5\), and their inner product is zero. The true signed mate has exactly the same Hilbert–Schmidt norm using the dual metrics. Thus the raw correction and mate energy is a constant \(A\) cost plus
\[
  \frac{144}{5}\sum_i(\beta_i^2+\gamma_i^2).
\]
Its active optimum has coefficient cost 39 and ties \((4,10)\) with \((10,4)\), both at cap 4 and at cap 590. In fact the symmetry survives any positive orthogonal-by-physical-frame metrics with reciprocal mate metrics and identical receiver word metrics: the disjoint \(A/B\) source-frame supports give no mixed term, and exchanging the two \(B\) lists leaves their cost unchanged. This raw-arrow energy is not the energy of the full stable return after old core mediation.

## 2. The exact stable energy

Let \(D\) be the actual 16-row integral stable reader basis at an OR3 receiver, as rows of the 64 orthonormal tensor words. The reader Gram is \(G=DD^\top\). Let \(F=D f_3^\top\) and \(P=D A_{83}^\top\) be the two actual right cotangent columns. Their cotangent inner products are
\[
 s=\langle F,F\rangle_{G^{-1}}=124/315,\qquad
 t=\langle F,P\rangle_{G^{-1}}=124/315,\qquad
 u=\langle P,P\rangle_{G^{-1}}=509/315.
\]
Exact checks compute these in two ways: by inverse Gram contraction, and by projecting the two covectors to the actual stable subspace in the 64 raw words and taking their Euclidean word products. The four physical charts give the same numbers, and their six integral word edges are isometries of the induced positive reader Grams.

Write \(H_r\) for the actual stable alternating matrix for one repaired route. Use squared word Hilbert–Schmidt energy of the form, \(\operatorname{tr}(\mathscr G^{-1}H_r\mathscr G^{-1}H_r^\top)\), where \(\mathscr G\) is the positive reader Gram above. This convention counts both cross blocks of the alternating form. A convention counting each unordered pair once divides every score below by two and leaves the selection unchanged. The unrepaired energy \(E_0\) is identical for all routings because their unrepaired return matrices differ by permuting the six isometric receiver coordinates, while their fixed left block is identical. If a permutation fixes receivers 0 and 4, it fixes the correction as well: the direct \(\phi\)-ports vanish on the stable readers, and all other dependences on the six names in this form are precisely the old catalogue columns. Thus the passive rearrangements yield exact isometries of the full stable energy with its actual metric, not equality of named matrices. The checker verifies every passive rearrangement of the four explicit test forms on the actual labelled coordinates. The same isometry holds at each of the four physical poles because their physical reader edges preserve \(DD^\top\).

Let \(C_i^A(v),C_i^B(v)\) be the actual old left-to-right coefficients at the two corrected K roots in copy \(i\), with catalogue destination \(v\). Put \(a=r(0)\), \(b=r(4)\), and let \(U\) be the fixed four-vector of \(A\) weights. Before the repair, the right covectors in those entries are the corresponding \(C\,F\). The \(A\) addition at receiver 0 is \(U_iP\); the two \(B\) additions are \(2\beta_iF\) and \(2\gamma_iF\). Expanding the induced norms gives exactly
\[
 \begin{split}
 E(H_r)-E_0={}&u\sum_i U_i^2 + 2t\sum_iU_i C_i^A(a) \\
 &+4s\sum_i\big(\beta_i^2+\gamma_i^2+C_i^B(a)\beta_i+C_i^B(b)\gamma_i\big).
 \end{split}
\]
The two signed alternating cross blocks contribute a factor two, which is canceled by the inverse squared length \(1/2\) of each corrected K root. There is no \(A/B\) mixed term on the left. The linear terms here come from the **entire actual old return**, not from fitted weights, cost on named target labels, or prescribed calibration values.

Swapping the active targets and swapping the two \(B\) lists preserves all their exact weight equations, the raw bounds and every \(B\)-energy term. The only possible change above is the old \(A\)-row coupling. In target order \(4,5,6,7,10,11\) its vector is
\[
\big(\sum_i U_i C_i^A(v)\big)_v
=(-3554394,\ 32060931,\ -1908044,\ -39241512,\ -11915183,\ 48466679).
\]
Thus changing \((4,10)\) to \((10,4)\) by this swap changes the stable energy by
\[
  (248/315)(-11915183+3554394)
   = -2073475672/315 .
\]
This sign is independent of the original admissible \(B\) weights. In particular swapping the short \(B\) lists is already a lower-energy lawful alternative, even without reoptimizing them.

## 3. Exact discrete minimization at the two natural caps

The actual response equation in one corrected K copy is \(Y_a\beta+Y_b\gamma=T_i\), with indexed \(Y,T\) from the robustness calculation. For fixed ordered pair \(a,b\), all integer solutions are
\[
  (\beta,\gamma)=(\beta_0,\gamma_0)+n(Y_b,-Y_a),\qquad n\in\mathbb Z .
\]
A common cap on \(|\beta|,|\gamma|\) intersects this line in an explicit finite integer interval. The \((\beta,\gamma)\)-dependent energy in that row is a quadratic with positive leading coefficient \(Y_a^2+Y_b^2\). Its exact minimum lies at one of the two integers around its rational stationary point, clipped to that interval. Comparing the two neighboring signed differences certifies the optimum; an independent finite walk on the one-dimensional progression checks each certificate. The four rows separate, so no search over their product or over the passive labels is needed.

At cap 3 there is no feasible ordered pair. At cap 4 there are six, with the following exact best energy differences from \(E_0\), displayed with a common denominator:

| Active pair \((a,b)\) | \(315(E-E_0)\) |
|---|---:|
| \((10,4)\) | \(-2936492266\) |
| \((10,5)\) | \(-2920915386\) |
| \((4,5)\) | \(-945624402\) |
| \((4,10)\) | \(-863016594\) |
| \((5,4)\) | \(7886976198\) |
| \((5,10)\) | \(7985160886\) |

The unique winning active pair and \(B\) weights are \((10,4)\) with
\[
 ((-2,1),(2,2),(-3,-4),(4,0)).
\]
The gap to the second active pair is \(3115376/63\). The passive assignments are still free for this energy. At cap 590 the same exact clipped method compares the 30 active pairs. The winning active pair \((7,5)\) has
\[
 ((-304,576),(307,-581),(-310,587),(307,-583))
\]
and energy difference \(-9366557518/45\); the gap to the next active pair is \(947819792/45\). These larger \(B\) weights still leave the raw peak 590. The cap-4 statement is therefore not a disguised optimization over the entire 590-budget set.

## 4. Unclipped versus clipped, pair by pair

With no \(B\) cap, the best active pair is \((7,11)\), not either of the clipped winners. Its optimal \(B\)-only height is \(31{,}847\), so that solution does not obey the original raw cap. In fact the cap 590 clips **all** 30 ordered pairs. The following table gives the exact comparison for each of them, compressed into opposite orientations of an unordered pair. All energy entries (including each clipping penalty relative to the unconstrained optimum in the same orientation) are multiplied by 315; the energies are based at \(E_0\). The penalty is the same for the reverse orientation because the anchored \(A\) term has no \(B\) weights; the unclipped bound and its reverse exchange the two lists. A dash means no admissible cap-4 solution.

| \(a<b\) | Unclipped \(B\) peak | Unclipped \(315(E_{a,b}-E_0)\) | Unclipped \(315(E_{b,a}-E_0)\) | Cap-590 penalty | Cap-4 penalty |
|---|---:|---:|---:|---:|---:|
| (4,5) | 6871 | -51505567922 | -42672967322 | 39727142320 | 50559943520 |
| (4,6) | 2474 | -7004722210 | -6596427410 | 2954644224 | — |
| (4,7) | 702 | -1244447042 | -10094852306 | 7902272 | — |
| (4,10) | 4342 | -21694328642 | -23767804314 | 14025588912 | 20831312048 |
| (4,11) | 3149 | -11184927378 | 1716298726 | 6075357184 | — |
| (5,6) | 20125 | -431032150922 | -439456456722 | 406258181840 | — |
| (5,7) | 27866 | -1007681865002 | -1025364870866 | 959798968240 | — |
| (5,10) | 5477 | -41215235722 | -52121311994 | 36090511984 | 49200396608 |
| (5,11) | 17883 | -322809585546 | -318740960042 | 304763449744 | — |
| (6,7) | 22367 | -619499277490 | -628757977554 | 577022525536 | — |
| (6,10) | 7523 | -60481533602 | -62963304074 | 48563584192 | — |
| (6,11) | 11115 | -151112935202 | -138620003898 | 131048270608 | — |
| (7,10) | 16200 | -323634808770 | -316857879178 | 284720190928 | — |
| (7,11) | 31847 | -1090492473266 | -1068740841898 | 1031561309184 | — |
| (10,11) | 5266 | -31268744858 | -16294043082 | 20981560368 | — |

## 5. Replay and scope

The replay recomputes the actual old response, both Gram computations, the full cross-block energies of the manufactured signed forms, and the row-by-row integer certificates. It checks the original short comparison and a concrete routing for each of the two winning repairs on all four actual charts, including the true signed carries, the primitive all-prime stable return, the unchanged old 85-reader block, and the exact six physical edges. Both winning candidate matrices retain the local unsaturated dyadic tester equations. None of the three named routing calibration reads is used.

Run `node rebuild-or3-word-energy43.js ../intrinsic-comparison` from the rebuild folder, with the released `rebuild-or3-routing41.js` and `rebuild-or3-repair-robustness42.js` beside it. They may also be given explicitly as the next two arguments, in that order. The replay validates the previous fixed routing checker (blob `4005dc3175af88dd566d20477c1164f832d1f42c`) and blind repair robustness checker (blob `0dd8ba279b30ea019bf526e14f6d821315482851`). The end-to-end checked cases use 1,179,396 paired-form entries on physical edges, 603,648 signed graph carries, 1,179,648 signed repair carries, and 589,824 raw correction entries. The earlier primary word-metric prescription is pinned by blob `6899df710c324ef718d99fb4c4f46c3d484cec31`. The two uses of the same word metric already give different answers to the orientation question; none supplies a canonical preference between those objectives or a transfer theorem from the unpointed tensor model.
