# When the old projected reads can themselves paste

Use the [actual 24 labelled states and 96 setwise arrows](all-setwise-marked-compression.md), and the [globally generated nonunital algebra](slot-product-and-marked-pasting.md) \(F_R\), which is [recovered by carrying the long residue](unsplit-long-residue-repair.md). All comparisons are on the selected physical word slots. For a \(T=\mathbb Z[\zeta_{15}][U]/(U^7-6)\)-algebra \(R\), put \(I_k=U^kR\) and \(J_k=2I_{2k}+I_{k+7}\).

## Physical agreement forces exactly the constant sections

In chart order \(00,01,10,11\), the actual old reads reinserted on the graph rows are
\[
 Q_0h=(x_{00},x_{00},x_{10},x_{10}),\qquad
 Q_1h=(x_{01},x_{01},x_{11},x_{11}).
\]
Here agreement compares the two *same physical words* of each edge, and does not apply the site-arrow transport to the source frame first.

For **either read alone** the submodule of \(F_R\) giving agreement on every setwise overlap consists of a single common value \(t\) on all twelve marked input slots, with \(t\in D=I_5\cap(I_7:2)=I_7+3I_5\). Indeed, testing only short arrows, or only long arrows, suffices. For each overlap pair its component is a \(K_{4,4}\), with both orientations of the shared physical pair and both independently chosen orientations of each incident pair of the other weight. For a fixed physical word in the overlap, one orientation gives its own value, and the other gives a copy from the other-weight pair. Varying the incident signs gives both values in that pair on each side. Thus the original overlap values must equal the two values in every incident other-weight pair. The possible incidences are exactly between different complementary-pair names; this \(K_{3,3}\) minus a matching is connected. The equalities force a single value without cancellation.

The weight-five slots ask for \(t\in I_5\), and the totals for \(2t\in I_7\); on a constant tuple all correction residues already agree. The ideal identity follows by \(t=3t-2t\) and \(6I_5\subset I_7\). Both reads fix these sections, which already belong to the original linear equalizer. In particular a single read belongs globally to \(F_R\) precisely on this fixed subalgebra, not on all of \(F_R\).

## Local weighted membership is different

Without requiring physical pasting, the reinserted read is locally weighted on every chart if and only if all twelve input values belong to one coset \(t+I_7\) with \(t\in D\). This holds for either column alone. In a chart the copied short value must lie in \(I_5\) at its long destination, and the two selected row values must sum into \(I_7\). The two output pair totals are equal, so these conditions give membership in the *original* local module \(H\), not merely its generated envelope. Conversely they are necessary even for membership in the envelope. Independent orientations give the sum condition for each physical short value and every value of any differently named long pair. Modulo \(I_7\), all the short classes are one \(\alpha\) and all the long classes are \(-\alpha\) by connectedness. Input pair totals are in \(I_7\), so \(2\alpha=0\) and the two classes agree. A long first value chooses \(t\) without dividing.

Use one long first coordinate as reference, then retain five first-coordinate differences, one base long total, and the independent total corrections. The locally admissible input module inside \(F_R\) has parameters \(D\oplus I_7^6\oplus J_4^3\oplus J_5^2\); inside the original equalizer they are \(D\oplus I_7^6\). The ambient quotient by this condition is the same in both cases:
\[
 (I_5/D)\oplus (I_4/I_7)^3\oplus (I_5/I_7)^2 .
\]
This test does not identify a weighted retraction. On \(N=\texttt{0213}\), the old \(Q_0\) maps \(U^4(c-d)\) to \(-U^4(d+f)\), whose copied long value at \(f\) need not lie in \(I_5\). Conversely, an input with just one short total \(U^{11}\) (or one long total \(U^{12}\)) on the second physical word belongs to \(F_R\) and is locally admissible, but is not in the original global equalizer or the literal paste domain when the correction survives.

## Fixed and transported controls

On the old pointwise graph either read forces just one constant \(\alpha\) on the six short slots and one constant \(\beta\) on the six long slots. On short edges only the copied long values can differ; on long edges only the copied short ones. For \(Q_0\), the named arrows `0123 -> 0213` and `0213 -> 0312` give \(L_b=L_a\) and \(S_d=S_e\); for \(Q_1\) they give \(L_e=L_f\) and \(S_c=S_b\). Permuting sites gives all the adjacency relations of the connected octahedron on the six words at each weight: each named pair of words is two distinct noncomplementary 2-subsets. Transported comparisons over all 96 arrows still allow these two constants, because their raw ordered output rows are the same in each chart. Fixed physical comparison changes this: the actual reversal `0123 -> 1302` interchanges copied and retained sides of literal `cd` and gives \(\alpha=\beta\) for either read. Hence one additional reversal is necessary and sufficient on top of the pointwise graph when the two-constant disparity is nonzero.

Write \(\eta=\alpha-\beta\). The pointwise or site-transport domain in \(F_R\) is \(D\oplus(I_8+3I_4)\) with parameters \(\beta,\eta\). It requires \(\beta\in D\) and \(2\eta\in J_4\); subtracting an element of \(I_8\) reduces the latter to \(2z\in I_{11}=6I_4\) for \(z\in I_4\), equivalent to \(z\in3I_4\) by \(z=3z-2z\). The original equalizer instead gives \(D\oplus(I_4\cap\operatorname{Ann}_R(2))\). The local weighted condition on the two-constant control further restricts \(\eta\) to \(I_8+3I_7\): it is exactly \(\eta\in I_5\cap I_7=I_7\) together with \(2\eta\in J_4\), i.e. \(\eta\in I_7\cap(I_8+3I_4)\). To see the latter ideal identity without cancelling 3, subtract an \(I_8\)-element to obtain \(3z\in I_7\), \(z\in I_4\). Then \(3z=3(3z)-6z\), with \(6z\in I_{11}\subset I_8\). The reverse inclusion is immediate. The comparison recomputes tags, rather than asking to preserve old numerical tag values.

Over \(T\), \(\alpha=U^8,\beta=0\) is a product-enlarged example that passes pointwise but not fixed setwise, and is not in the original equalizer. At dyadic depth one \(\alpha=U^4,\beta=0\) passes pointwise already in the original equalizer, but fails the reversal and has a long copied value outside \(I_5\).

The literal passing domain is the physical image \(I_7+3I_5\) at every depth: at dyadic depth one \(t=U^5\) survives and has integral lift \(3U^5\); at triadic depth one \(D=0\). The extra pointwise-original summand \(I_4\cap\operatorname{Ann}(2)\) has three dyadic monic slots at depth one and seven at every higher depth, all reducing to zero one depth down. It is absent from fixed setwise paste. For the generated algebra the parameter ideals before the quotient test are physical images of the same integral ideals, including the two-constant controls. The local-admissibility quotient has 13 dyadic or 15 triadic monic layers per free coefficient lane at all positive depths and vanishes at good primes, directly from the monic powers \(U^7=6\). No finite old reciprocal is evaluated by dividing by a nilpotent \(U\).

**Reproduction.** [The exact checker](../../computations/check_projected_reads_pasting.py) exhausts the two read graphs on the actual arrow set and checks the named stationary and finite controls. These are copy operators on the declared slots, not weighted tensor multiplications, arbitrary alphabet maps, or real-metric maps.

[Lean verifies the three ideal identities](../../computations/formal/cp375/ProjectedReadIdealIdentities.lean) over any commutative ring with the given monic relation, without assuming cancellation. This certificate does not formalize the placed graph.
