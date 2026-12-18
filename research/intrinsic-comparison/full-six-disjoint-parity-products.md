# 224 marks: the two disjoint parity groups with literal and singleton products

The [209-mark two-parity atlas](full-six-two-disjoint-standalone-parities.md) has a further exact extension on the same row lattice, with no reallocation: add all eight complementary-edge singleton parity carries, all six parities carried with a nonempty subset of their two complementary literal bits, and the independent product of the two parities. This gives **224 marks, 25,200 pairs, 270 contingency classes, 3751 comparable checks, and 808 independent checks, with zero conflicts**. It keeps the original 207 marks, both split orientations on all six edges, all 12 literal incidence axes, all old coordinate carries, and both standalone parities. It does **not** give closure under all refinement or convolution operations: each of the eight native complementary **split** parity carries is individually obstructed.

Write \(A=\{0,1\}\), \(B=\{2,3\}\), and \(P_A,P_B\) for the two disjoint graph parities. Each new carry or product uses the actual convolution; its input physical labels are independent and its listed real normalized variance is additive. We use \(\langle\cdot,\cdot\rangle\) for normalized pair covariance of real grades after primitive rank splitting, not a pairing on a hypothesized joint Hilbert embedding.

## Singleton parity carries

For an endpoint edge \(e=A\) or \(B\), let \(f\) be the other edge and \(R_e=U_e*P_f\) for any one of its four singleton labels. In an active packet of \(U_e\), the opposite parity \(P_f\) is constant on all three rows, so actual convolution simply adds the fixed grade there. On paired middle rows for \(P_f\), \(U_e^{\rm raw}\) has exactly the same grade (including signed incidence residual, \(E\) contribution and scalar fill), so its flag is scalar on each two-row block. These observations realize \(R_e\) in an integral paired basis, not merely a formula for its moments.

When comparing \(R_e\) to an arbitrary old mark \(W\), an old shear of \(W\) at a tested site of \(P_f\) preserves \(P_f\) and also preserves \(U_e\)'s flag: \(U_e\) is constant on that packet. Thus it preserves the convolution and may be undone in this pair calculation. On packets at \(e\), the parity stays constant and the old primitive \(U_e,W\) comparison is unchanged. On the remaining middle graph, \(U_e\) is constant on each matched pair, so the primitive parity versus coordinate ordering used in the 209 proof can compare \(P_f\) with \(W\) in the same adapted basis. If \(c_j,c_k\) are the old bit coefficients at \(f=\{j,k\}\), the exact result is
\[
 \langle R_e,W\rangle=\langle U_e,W\rangle+\min(c_j,c_k).
\]
Parity-vs-parity computations with this carry give \(\langle R_e,P_f\rangle=1\) and \(\langle R_e,P_e\rangle=p\).

Two carries for the same edge \(e\) use their old relative comparison on the active packets and a common parity basis on the ordinary middle rows; their pairing is the old singleton covariance plus 1. For two carries on distinct complementary edges, both selected groups of transvections can be undone simultaneously: their supports are disjoint, and each preserves the other carry because that carry's base singleton is constant on the packet while its parity-high plane is invariant. In the resulting raw flags, **both** singleton scores are unchanged along **both** parity-middle swaps. On one's own swap the sources' \(E\) contributions are matched in each fixed complementary word; on its spectator swap no own active packet contributes unmatched raw \(E\) there. In both swaps the \(D\) and scalar fill grades match. Thus the tensor product of the two folded parity bases at each index actually co-splits the two raws and the parities. The old disjoint singleton covariance is zero; each raw singleton pairs with its own parity as \(p\), and the two parities are independent. This gives \(\langle R_A,R_B\rangle=2p\).

## Pure parity and literal-bit products

Write a requested pure product as \(Q=\sum_{g\in\mathcal P}P_g+\sum_{j\in S}B_j\) in its adapted basis: \(\mathcal P=\{g\}\) with \(S\) a subset of the complementary bits, or \(\mathcal P=\{A,B\}\) and \(S=\varnothing\). Include the standalone parity when \(S\) is empty. Their pair arithmetic is obtained by tensoring adapted bases of the two disjoint physical pairs. Against another such product \(Q'=(\mathcal P',S')\), the covariance is
\[
 |\mathcal P\cap\mathcal P'|+|S\cap S'|
       +\sum_{g\in\mathcal P}\mathbf1_{g\subseteq S'}
       +\sum_{g\in\mathcal P'}\mathbf1_{g\subseteq S}.
\]
This uses the exact pairing 1 of a parity with the joint of its two tested physical bits, and its two individual pairings zero.

Against an old mark \(W\) of structural bit coefficients \(c_j\), these pure products give exactly
\[
 \langle Q,W\rangle=\sum_{j\in S}c_j+
      \sum_{g=\{j,k\}\in\mathcal P}\min(c_j,c_k).
\]
For a singleton \(W\), a tested-site transvection preserves the parity-high space and the complementary literal carried grades, while a complementary-site transvection is in a constant parity packet and only moves an old literal grade upward. Hence it preserves the relevant pure product filtration and can be undone. In a singly-middle ordinary block, only one parity has a graph, and the established grade ordering gives the minimum term. In a **double-middle** block no active or source packet occurs; the four ordinary rows have identical residual/filler grades and the remaining parts of \(W\) are an additive sum of the two physical-pair scores. The two adapted rank-two pair bases then tensor, proving the formula for \(P_A*P_B\) as an actual product, not a general bilinearity assertion for noncommuting flags. The common \(E\)-projection terms are literal bit addends, and neither they nor the singly-middle source shifts invert the relevant old structural ordering, as verified in the 209 chart.

Against \(R_e=U_e*P_f\), the formula is the same comparison with \(U_e\) plus the pure product pairing with \(P_f\): add \(\mathbf1_{f\in\mathcal P}+\mathbf1_{f\subseteq S}\). To verify rather than assume additivity, undo the \(U_e\) active shear, which preserves this pure product, as above. The raw singleton grades are constant on the relevant paired middle coordinates at both physical pairs. A basis for parity against a literal complementary coordinate then splits the raw singleton as well; if both factors are parity, use the common tensor parity basis instead. This provides primitive comparisons for every added pure product against all eight singleton carries.

## The missing split carries remain genuinely impossible on this extension

Let \(F\) be either native split orientation on \(e=\{i,l\}\) (split coordinate \(i\)), with either bias. For the complementary parity \(P_{jk}\) choose the old singleton \(U\) on \(\{i,j\}\) with its native \(i\)-sign equal to the split bias. The fixed \(224\) list contains \(U*B_k\) and \(U*B_l\). The physical tables
\[
 (U*B_k,F*P_{jk})\qquad\text{and}\qquad (U*B_l,F*P_{jk})
\]
are isomorphic, as the exact checker confirms for all eight cases. The carried-spectator projection argument bounds the first value by
\(\langle U*B_k,F*B_j\rangle=2p\): the old singleton splits that unused spectator \(k\). The second is at least \(\langle U*B_l,F\rangle=p+1/2\) by superadditivity and native independence of \(U*B_l\) with \(P_{jk}\) (free tested bit \(k\)). Their nonzero gap is at least \(1/2-p\). Thus no one of those eight split carries can be appended while retaining these old marks, even though all the analogous singleton carries do work. The overlapping-standalone-parity capacity bound remains as in the 209 proof.

Reproduce with `python computations/check_full_six_disjoint_parity_products.py` next to the original CP267 checker. It rechecks the old 207 and new placement, all 224 pair labels, the physical equal tables and primitive rank formulas established here, and all eight explicitly obstructed split carries. This is a fixed marked finite atlas; additional tensor, native weighted or algebraic operations require separate verification.
