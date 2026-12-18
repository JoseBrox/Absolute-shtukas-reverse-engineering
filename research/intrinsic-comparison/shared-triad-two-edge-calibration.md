# A primitive covariance calibration of 22 marked observations on two adjacent edges

This gives an exact counterexample to lifting the [total split-center rigidity](native-total-split-center-rigidity.md) into the frozen-auxiliary [opposite-bias two-edge obstruction](native-antipodal-two-edge-obstruction.md). In the actual rank geometry the split center is exactly the forced \((B_x*J_i)/2\); nevertheless the two adjacent edges have an exact common total covariance table for the **specified 22-mark list**: four scalar bit flags, both edge joints, eight singletons, four split biases and four carried splits. This includes equal opposite-split, same-bit and disjoint-quarter table classes and all comparable and independent pairs within that list. The construction changes the relation between a singleton and the actual split grades. It does not change independent carrying, the bit moments or the entropy normalization. It is for two adjacent edges and their stated covariance tests; it is not a six-edge chart, an identification for arbitrary transports, or a normative equality of mixed prime-depth prices.

## 1. Common flags and the shared triads

Divide by \(h=\log 2\), let \(p=H_{\rm bin}(1/4)/(2h)\), and use scalar independent bit marks \(B_x,B_y,B_z\), each a sign. The two edges are \(f=(x,y)\) and \(g=(x,z)\). Put
\[
 J_f=B_x+B_y,\quad J_g=B_x+B_z,\qquad
 N_f=B_x+B_y/2,\quad N_g=B_x+B_z/2 .
\]
The state scores are diagonal on eight bit slots with 20 basis lines per slot (rank 160). Tensor with an unused fourth independent bit if desired. We give two more simultaneous diagonal score flags \(D_f,D_g\). They have zero conditional mean on every full bit state and satisfy
\[
             \|D_f\|^2=\|D_g\|^2=1/4,\qquad \langle D_f,D_g\rangle=0 .
\]
The explicit ledger is below. In the \(+++\) slot reserve four lines of each type \(i_-,i_+\), with both \(D\)'s respectively \(-1,+1\). In the \(+--\) slot reserve four source lines \(j\), with both \(D\)'s zero. Pair these reservations into four disjoint triads \((i_-,i_+,j)\), each meeting the same \(N_i\) grades on both edges. Each reserved set has normalized mass \(t=1/40\).

| Bit slot | Reserved | both same-sign halves | opposite-sign halves | both zero, unreserved |
|---|---:|---:|---:|---:|
| \(+++\) | 8 targets | 12 | 0 | 0 |
| \(++-\) | 0 | 20 | 0 | 0 |
| \(+-+\) | 0 | 16 | 4 | 0 |
| \(+--\) | 4 sources | 0 | 16 | 0 |
| \(-++\) | 0 | 0 | 20 | 0 |
| \(-+-\) | 0 | 0 | 20 | 0 |
| \(--+\) | 0 | 0 | 20 | 0 |
| \(---\) | 0 | 0 | 0 | 20 |

“Same-sign halves” means equal multiplicities of \((1/2,1/2)\) and \((-1/2,-1/2)\), “opposite-sign halves” means equal multiplicities of \((1/2,-1/2)\) and \((-1/2,1/2)\). Thus each column has variance \(8/160+(48+80)/(4\cdot160)=1/4\), and their cross covariance is \(8/160+(48-80)/(4\cdot160)=0\).

Set \(C_i^\pm=N_i\pm D_i\) in this actual common scalar grid. Each has squared norm \(3/2\), compares with its common bit and unrefined side by \(1,1/2\), and compares with its own joint by \(3/2\). Each own opposite-bias covariance is \(1\), and every adjacent cross split covariance is \(1\). Actual independent carrying is retained: \(L_f^\sigma=C_f^\sigma+B_z\), \(L_g^\tau=C_g^\tau+B_y\), of norm squared \(5/2\) and correct comparable pairings. In particular \(C_f^\sigma\) compares with every \(L_g^\tau\) by \(3/2\) and conversely. The own half sum of \(C_i^+,C_i^-\) is exactly the total center \(N_i=(B_x*J_i)/2\).

## 2. The four initial quarter scores per edge

Let
\[
 \lambda^2=\frac{p(5p-2)}{t(3-64t+256t^2)},\qquad
 j_0=(3-16t)\lambda,\qquad
 E=E_{\rm raw}+4t\lambda(B_y+B_z),
\]
where \(E_{\rm raw}\) is \(-\lambda\) on each target and \(2\lambda\) on each source, zero elsewhere. The correction is the common actual orthogonal subtraction of its \(B_y,B_z\) projections. Thus \(E\) is centered, perpendicular to all three bits and both \(D\)'s (on each bit state the \(D\)'s balance, and the targets have opposite signs), and
\[
 e^2=\|E\|^2=t(6-32t)\lambda^2,\qquad
 t j_0^2-e^2=p(5p-2).
\tag{1}
\]
In each reserved triad, its score on the source exceeds its equal two target scores by \(j_0\).

Tensor with four independent centered unit scalar registers, grouped into two independent two-dimensional scalar factors. In the first choose centered unit coordinates \(F_f,F_g\) with covariance \(r\); in the other choose \(G_f,G_g\) with the same covariance and orthogonal to the first factor. Ordinary coordinates \((1,0),(r,\sqrt{1-r^2})\) on two independent signs realize each pair. They are independent of the bit carrier. The value \(r<0\) needed for the adjacent same-bit table is given below. Let
\[
 b^2=2p-3p^2-e^2 .
\]
On each edge start with the four diagonal scores
\[
 U_{i,1/2}^{\rm raw}=pJ_i+2pD_i+E\pm bF_i,\qquad
 U_{i,3/4}^{\rm raw}=pJ_i-2pD_i+E\pm bG_i .
\tag{2}
\]
Assign the first pair to the two physical labels with common bit \(x=+\), and the second to \(x=-\). Each norm squared is \(2p\), its own bit moments are \(p,p\), the unused bit moment is zero, and its own joint comparison is \(2p\). The raw fine and merged split comparisons are \(2p,p\) on each edge, and every raw singleton/adjacent split comparison is \(p\). The respective carried adjacent comparisons are \(2p\). Direct diagonal dot products give raw same-edge distinct same-group covariance \(6p^2+2e^2-2p\), and every opposite-group covariance within or across the edges is \(p^2+e^2\). The same-bit adjacent comparisons use the correlation correction below.

The constants are legal without numerical approximations. Here \(t(3-64t+256t^2)=39/1000\) and \(e^2=(10/3)p(5p-2)\), so \(b^2=p(26-59p)/3>0\) and \(0<j_0<4p\). For the latter, squaring reduces the upper inequality to \(p<130/319\). The elementary rational entropy bounds \(2/5<p<13/32\) imply all three claims.

## 3. The primitive shears, and what they do not preserve

Modify label 1 on **both** edges by the elementary shear \(j\mapsto j+i_-\) in every reserved triad, sending its raw grading basis by that integral automorphism. Modify label 3 on both edges by \(j\mapsto j+i_+\). Leave labels 2 and 4 unchanged. Carry these shears through each scalar sign cell; their action fixes all scalar fills. Each matrix has a unit inverse.

Every bit, own joint, split and carried split flag used above is preserved by each shear. On the triads each target has score at least the source for each of those diagonal flags: for both edges \(N_i\) has upper target grade \(3/2\) and lower source grade \(1/2\); \(C_i^\sigma\) has a tie at the appropriate target and a strictly bigger grade at the other; the carried bit score is larger on either target. The bit \(x\) is constant and the other bits increase. Thus pairing any modified singleton with any such flag uses its actual sheared basis and leaves the raw values unchanged. This proves the asserted singleton norms, bit and joint comparisons, native fine/merged values, adjacent singleton/split \(p\), and adjacent carried comparables \(2p\). On any of the indicated comparable chains with one singleton, the same basis splits the other diagonal members.

For singleton pairs it suffices to inspect one triad in one scalar sign cell. Dropping a common offset, the plus group orders scores on \((i_+,j,i_-)\), and the minus group on \((i_-,j,i_+)\). The middle-to-bottom jump on both groups is exactly \(j_0\), and \(j_0<4p\) ensures the listed order. Within one group, its original and sheared middle lines are primitive complementary in the remaining plane. Their covariance decreases by exactly \(j_0^2\) per affected triad before normalized division, i.e. by \(t j_0^2\) overall. For any opposite-group pair, even across edges and after either shear, the actual rank-three flags stay opposite. An explicit common basis, in the plus order, is
\[
              i_+,\qquad j+\alpha i_-+\beta i_+,\qquad i_-,
\]
where \(\alpha,\beta\in\{0,1\}\) record the indicated shears for the plus and minus flags. Its determinant is a unit. Thus all opposite-group comparisons are unchanged. By (1) every same-edge distinct singleton comparison and every disjoint adjacent quarter pair is now exactly \(p^2+e^2\), as required by the equal contingency table.

**The same-bit adjacent quartet needs a separate correction.** With independent edge fills, the same-bit adjacent \(2\times2\) covariance matrix (within either common-bit group, ordering the modified label first) has diagonal \(p^2+e^2\) and off-diagonal \(p^2+e^2-T\), where \(T=t j_0^2>0\). All four physical tables here are already equal, so that simpler configuration would not suffice. Use instead \(r=-T/(2b^2)\). The correlated scalar fills add diagonal \(b^2r\) and off-diagonal \(-b^2r\), equalizing all four entries at \(p^2+e^2-T/2\), for both common-bit groups. This correlation is admissible: \(|r|=13(5p-2)/(2(26-59p))<1/10\) by \(p<13/32\). The two sign families remain separate, leaving the disjoint, own-edge, split and carried comparisons unchanged.

What does change is pairing against the **auxiliary** \(D_i\). For example the plus group's label 1 has plus-source score jump \(j_0\) and \(D_i\)-source jump \(1\) from \(i_-\) to \(j\); the shear changes their pair alignment, lowering \(\langle U_{i,1},D_i\rangle\) from \(p/2\) to \(p/2-t j_0\). The total fine covariance remains precisely \(2p\), so subtraction of an auxiliary projection from the total covariance is invalid. The actual \(N_i\)-graded quotient removes the shear and restores the unbalanced raw same-group pairings. This is an exact **four-singleton** counterexample to preserving the equal pair table under that quotient, not a failure of the total-center rigidity itself.

## 4. Exact scope and finite check

The comparison scope is the finite list of 22 marked observations \(B_x,B_y,B_z,B_w,J_f,J_g, C_f^\pm,C_g^\pm,L_f^\pm,L_g^\pm\) and the eight \(U\)'s. The unused \(w\)-bit is independent. The [exact checker](../../computations/check_shared_triad_two_edge.py) separately checks 211 covariance identities, verifies all 16 rank-three pair types by unit minors, and enumerates the **physical** contingency tables for every one of the 253 unordered pairs including diagonals on this list. The resulting 39 classes, up to row/column permutations and transposition, have no covariance conflicts. It also checks all 98 comparable cases (with the correct coarser entropy) and 38 independent cases in this finite enumeration. The table check concerns these observation labels, not all table-equivalent pairs formed using other partitions, new joins, or higher words.

All the displayed comparison bases are integral and unimodular over every prime. Exact covariance uses real score weights; independent tensor repeats give the corresponding Gaussian pair limits by ordinary multivariate CLT on each actual pair grid. These are bivariate readings, not a common Gaussian scalarization of all flags or a common price for arbitrary mixed words. No six-edge extension, arbitrary-alphabet identification, or full integral geometry is proved.


[Exact table checker](../../computations/check_shared_triad_two_edge.py) · [Independent table audit](../../computations/check_shared_triad_named_tables_independent.py).
