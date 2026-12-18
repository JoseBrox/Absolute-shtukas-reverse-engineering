# A primitive calibration of 37 marked observations on a three-edge star

This extends the [22-mark adjacent two-edge calibration](shared-triad-two-edge-calibration.md) to the three coordinate edges with common bit \(x\). The new ingredient is a sign-dependent score *on the shared physical triad carrier*. It is not an independent scalar fill, and does not contradict the obstruction to extending the symmetric triad using only independent fills. On the specified 37 observations, every comparable pair and every independent pair has its required covariance, and every equal physical contingency table has equal total covariance. No pair claimed outside this finite list is inferred; no disjoint opposite edges, six-edge realization or summed prime-depth price is obtained.

## 1. A single shared lattice and its conditional signs

Normalize by \(h_{\rm ent}=\log 2\), \(p=H_{\rm bin}(1/4)/(2h_{\rm ent})\). Write the four bit coordinates as \(x,y_1,y_2,y_3\) and use their centered scalar sign flags. For edge \(i=(x,y_i)\) let \(J_i=B_x+B_{y_i}\), \(N_i=B_x+B_{y_i}/2\). Start with rank 400, namely 25 coordinate lines for each of the sixteen bit states.

Set \(t=9/400\). In the all-plus state reserve nine target lines of each kind \(i_-,i_+\). Give them respectively all three \(D\) values \(-1,+1\). In the state \(x=+,\ y_1=y_2=y_3=-\) reserve nine source lines \(j\), with all \(D\)'s zero. Pair these into nine triads. To specify all remaining simultaneous \(D\)-scores, use:
* 14 opposite pairs of the all-same sign vector \((1,1,1)\);
* 50 opposite pairs of **each** sign vector \((-1,1,1),(1,-1,1),(1,1,-1)\).

Each opposite pair gives two lines with the indicated three scores divided by 2 and their negatives. Allocate these pairs in the stated order: visit physical bit states in decreasing lexicographic order, after reserving their triad lines; take as many pairs of the current type as fit, then continue to the next type, leaving any unfilled line at zero. This is possible since all pair capacities together exceed the 164 required opposite pairs; explicitly the sum of the integer capacities is \(3+8+14\cdot12=179\). Conditional score means are zero in each bit state. There are 18 target lines of absolute \(D_i\)-score 1, and 328 unreserved active lines of absolute score \(1/2\). Thus
\[
 \|D_i\|^2=\frac{18+328/4}{400}=\frac14,\qquad
 \langle D_i,D_j\rangle=\frac{18+(28-100)/4}{400}=0\quad(i\ne j).
\]
In the second identity, among the three minority types exactly one agrees for each given pair of coordinates. The total splits \(C_i^\sigma=N_i+\sigma D_i\) (\(\sigma=\pm1\)) and each actual carried split \(L_{i,j}^\sigma=C_i^\sigma+B_{y_j}\), \(j\ne i\), are diagonal on these coordinates. In particular \((C_i^+*C_i^-)/2=N_i=(B_x*J_i)/2\); no carried covariance rule is changed.

## 2. A carrier-odd amendment to the shared reader

Take \(\zeta=1/50\), \(v=24t\), \(L=3-v\), \(Q=1-2/L\), and \(\Delta=p(5p-2)\). Let \(g_0\) be the positive root of
\[
          Qg_0^2+2\zeta g_0-
                     \left(\frac6{1-v}-1\right)\zeta^2=\Delta/t
\]
and put \(h=g_0/L\), \(g=g_0+\zeta\). Define the centered common score \(E=E_{\rm raw}+4th(B_{y_1}+B_{y_2}+B_{y_3})\) with raw score \(-h\) on each target, \(2h\) on each source, zero elsewhere. Its squared norm is \(e^2=2tLh^2\) and it is orthogonal to all bits and to all \(D_i\).

The essential extra score is
\[
 K=K_{\rm raw}-8t\lambda(D_1+D_2+D_3), \qquad
 \lambda=\frac{\zeta}{1-v},
\]
where \(K_{\rm raw}\) has value \(\pm\lambda\) on the target with that \(D\)-sign, and zero elsewhere. It is centered, orthogonal to all bits, \(E\) and each \(D_i\), and has variance \(k^2=2t\zeta^2/(1-v)\). On the triad carrier its exact values are \(-\zeta,+\zeta,0\) on \(i_-,i_+,j\). The structural raw singleton quartet on edge \(i\) now reads
\[
 U_{i,1/2}^{\rm raw}=pJ_i+2pD_i+E+K\ \pm bF_i,\qquad
 U_{i,3/4}^{\rm raw}=pJ_i-2pD_i+E-K\ \pm bG_i,
 \qquad b^2=2p-3p^2-e^2-k^2 .
\tag{1}
\]
The \(F_i\) are ordinary centered unit scalar directions on independent-of-carrier scalar registers with constant mutual covariance \(r=-t g^2/(2b^2)\), as are the \(G_i\) in a separate independent register. The two \(3\times3\) equicorrelation matrices are positive definite: the exact bounds give \(b^2>t g^2>0\), so \(-1/2<r<0\). The defining equation for \(g_0\) is precisely
\[
                              t g^2=\Delta+e^2+3k^2 .
\tag{2}
\]
The same rational entropy bounds used in the checker give \(1.54<g_0<1.57\) and \(0<g<4p+2\zeta\). The new score \(K\) raises a group's other-target separation by \(2\zeta\) and supplies \(\zeta\) extra middle-to-own-target jump; it is tied to the carrier, not neutral on it.

## 3. Pair splittings and comparison ledger

On all three edges apply the shear \(j\mapsto j+i_-\) to label 1 and \(j\mapsto j+i_+\) to label 3 in each triad, leaving labels 2 and 4 diagonal. In each scalar register cell these are unit elementary shears. Every bit, joint, split and carried split preserves them: on a triad a target score for any such flag is at least the source's, with the specified split tie when relevant. Thus the raw bit comparisons of each singleton (\(p\) on its own bits, zero on the other two), joint comparison \(2p\), own split readings \(2p\) fine and \(p\) merged, and adjacent split comparisons \(p\) all survive. A carried comparison with \(U_i\) is \(2p\) if the adjacent lift carries \(y_i\), and \(p\) if it only carries the remaining outer bit. Comparable carries of split flags use their actual diagonal sums.

In a reserved triad the two plus scores have order \((i_+,j,i_-)\), with jump \(g\) from middle to low, and the minus scores have reverse order. In each group one mark is sheared and the other not, so the within-group covariance drops by \(T=t g^2\). Every comparison between opposite groups, including across distinct edges, stays opposite on the triad: the common unit basis in the plus order is \(i_+,\ j+\alpha i_-+\beta i_+,\ i_-\), where \(\alpha,\beta\in\{0,1\}\) describe the two shears. Its covariance remains \(p^2+e^2-k^2\). The within-group one-edge covariance is
\[
             6p^2+2e^2+2k^2-2p-T=p^2+e^2-k^2
\]
by (2). Thus all distinct own singleton pairs and all disjoint adjacent singleton pairs have the same covariance. For the same common-bit group across two edges the raw covariance is \(p^2+e^2+k^2\), decreased by \(T\) exactly when the shear statuses differ. The scalar correlation \(r\) adds \(-T/2\) at equal statuses and \(+T/2\) at differing statuses, so those four comparisons also equalize. Every split pair and every carry comparison can be read in the fixed original diagonal grid. All cut-pair ranks used with singleton shears have unimodular common bases; the exact checker verifies the unit minors on the triads, and preserves the exact same calculation over every prime.

## 4. Exhaustive finite scope

The list being tested is the four bit flags, three edge joints, six split flags, twelve quarter singletons, and twelve carried flags \(L_{i,j}^\sigma\) for \(i\ne j\). The [standalone checker](../../computations/check_shared_triad_three_edge.py) gives the 400-line slot assignment and enumerates exactly these 37 physical observations. Over all 703 unordered pairs including diagonals it finds 46 contingency-table classes (up to row/column permutations and transposition), with zero covariance conflicts; it also checks 223 comparable and 60 independent cases. All comparisons are exact in the entropy parameter and the quadratic root defining \(h\), not floating approximations. Independent tensor repetition gives the corresponding bivariate Gaussian score limits from the actual pair splittings. Arbitrary additional table-equivalent observations, joint multi-flag data, other carry words, disjoint edge matchings and the full six-edge geometry are outside this claim.

**A tested failure beyond the list.** In particular this calibration is **not closed under independent carrying of singleton marks**. Fix one edge and a free spectator bit \(B_{y_j}\). If \(P_\ell=(U_{i,\ell},B_{y_j})\) is added with compatible entropy and independence, it is forced to be the actual pair convolution \(U_{i,\ell}*B_{y_j}\) by [independent carry saturation](noncommuting-bit-extraction-escape.md). In the reserved triad the added bit is \(+1\) on targets and \(-1\) on source, so the previous modified source's jump over its target changes from \(g>0\) to \(g-2<0\). The shear now preserves the **raw product flag**. It follows that all those carried-singleton pairings regain the diagonal raw values. The pairs \((P_1,P_2)\) and \((P_1,P_3)\) have exactly the same physical table (two spectator-diagonal copies of the quarter-disjoint table), but their actual covariances differ by \(T=t g^2>0\). The checker tests this outside-list conflict for all six choices of edge and spectator, separately from the 37-mark ledger. This is a concrete failure of the next compound test, not just an untested closure question.
