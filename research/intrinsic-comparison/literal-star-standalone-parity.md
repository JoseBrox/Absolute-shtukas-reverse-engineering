# Three standalone outer-parity marks over the literal-bit star

## Statement and limitation

The literal fixed-bit three-edge construction extends from 87 to **90 marks**: add the three physical parity partitions of the outer pairs \(yz,yw,zw\), assigning each an integral graph filtration. All original coordinate flags and scores remain literal. On these 90 marks there are 4095 unordered pairs including the diagonal, 182 physical contingency classes up to unordered row/column relabeling, 890 oriented comparable checks and 277 independent checks, with no conflict. The claim is about the normalized **pairwise** Gaussian limits (including all two-mark cut probabilities) and primitive two-flag arithmetic. It does not assert realization by a common scalar model for all 90 marks. In particular the parity filtrations are not literal coordinate parity cuts, and these marked tables are not closed under adjoining all parity carries.

Here explicitly, if \(P_e\) denotes parity of the two outer bits other than \(e\), then
\[
 ( C_y^+*P_y,\; C_z^+*P_z ),\qquad
 ( C_w^+*B_z,\; C_w^+*P_w )
\]
have isomorphic physical contingency tables, but normalized pairing **\(5/4\)** and **\(3/2\)** respectively. These are actual independent convolution carries in the construction, not separately assigned surrogate scores.

## One integral lattice

Enlarge the literal star to 800 row-index labels per physical word (total rank 12800); put \(t=1/100\). At \(x=+1\), \(y=z=w=+1\), use row labels 0 through 127 as the negative targets, 128 through 255 as the positive targets, with all three \(D_e=\mp2\) respectively. At \(x=-1,y=z=w=+1\) use labels 0 through 127 as sources with \(D_e=0\). Pair the source with the two targets at corresponding indices, for 128 primitive shear triads. Take every other \(D_e\) zero at indices below 256. On indices starting at 256 place **the same** vector \(D=(D_y,D_z,D_w)\) in every physical word: for each unordered pair of axes, use 32 indices of each sign of its coordinate difference, then one index for each of the eight cube signs, then zeros. All per-word \(D_e\) sums vanish. The \(D\)-Gram contribution is \(.08\,\mathbf1\mathbf1^\top\) from targets, diagonal .16/off-diagonal \(-.08\) from coordinate differences, and .01 times the identity from cube signs. Thus the final Gram is \(I/4\). As in the literal star, put \(E=E_{\rm raw}+4th B_x\), with raw values \(-h\) on targets and \(2h\) on sources. All old formulas, weights, exact shear comparisons and literal bit grading identities persist exactly. The usual additional scalar filler tensor, with the same within- and cross-edge Gram, is untouched.

For the parity \(P_e\), at each fixed \(x\), unused outer bit \(e\) and index, let \(e_{++},e_{+-},e_{-+},e_{--}\) be its four coordinate basis vectors. Give grade +1 to the plane \(\langle e_{++},e_{+-}+e_{-+}\rangle\); give grade -1 to a complementary pair in its displayed basis (for example \(e_{+-},e_{--}\)). The result is a marked graph filtration of variance 1, not the even-parity physical coordinate plane \(\langle e_{++},e_{--}\rangle\). The original literal physical parity partition is used when forming contingency tables. The literal scalar parity cannot substitute: its pairing with the two-bit joint \(B_j+B_k\) is zero, while comparability requires 1. The literal coordinate **bit** marks have not moved.

Triads lie completely in the all-positive outer slot, where every new parity grade is +1 and all parity bases restrict to the untouched coordinate rank. Outside triads, matched middle rows in each graph have identical \(D\), \(E\) and all spectator grades except the two displayed literal bits. This is why distributing the original filler row ledger independently across physical words would not suffice here.

## Rank and pairing checks

Two parity bases split integrally against one another. On each common fixed \(x\) and row index their graph columns have two unit entries and flip the common bit of their pair supports. Multiplying row signs by that bit converts them into oriented edge incidence columns; all other basis columns have one unit entry. Every nonzero minor is then a unit: expand in a column with at most one nonzero entry, or use zero row sum across each entire selected column if all columns still have two entries. This also proves primitive comparison with diagonal old flags outside triads. Inside triads use the already verified primitive rank-three pair comparisons; every \(P_e\) grade is constant there. The filler scalar tensor is common to all markings and does not change primitivity.

If an old mark \(W\) has structural coefficients \(a_j,a_k\) on the two literal outer bits tested by \(P_e\), then its pairing with \(P_e\) is exactly \(\min(a_j,a_k)\). These coefficients can be \(0,p,1/2,1\), with \(0<p<1/2\) and the symbols as in the literal star. On the middle two-plane the two old grades have difference \(2|a_j-a_k|\) after subtracting their shared grade, and the graph line is opposite to whichever coordinate is higher. The full four-slot contribution is \((a_j+a_k-|a_j-a_k|)/2\). All exceptional corrections vanish: the \(D\)-targets have opposite signs inside parity +, \(E_{\rm raw}\) cancels between two targets and the source, the remaining \(x\)-correction is orthogonal by word balance, and parity grade is constant along each triad. The pairings of distinct \(P_e,P_f\) are zero. One may compute them and, more generally,
\[
 \big\langle P_e+uB_e,\;P_f+vB_f\big\rangle=uv
 \quad(e\ne f,\quad 0\le u,v<1)
\]
from eight-atom basis ranks; e.g. first fix order at \(u=v=1/2\), which works on \(0<u,v<1\); the resulting bilinear identity extends to the tied endpoints. The checker computes this identity symbolically for each pair from ranks of every prefix union, using the incidence-component rank rule. The old pairings and all new-vs-old coefficients suffice to exhaust the 90 table classes; central-limit passage is pairwise in an exact simultaneous pair basis and does not require a simultaneous all-mark basis.

## Actual carried-parity failure

Each \(C_e^+*P_e\) is the actual convolution of \(C_e^+\) and the graph filtration \(P_e\): on each complement parity fibre the old structural \(C_e^+\) score is shared, and on shear triads \(P_e=+1\). The carry is native-independent in the physical contingency and the two scores have zero pairing. In a pair of distinct such carries, all grades involving \(D,E\) remain constant on each nonexception eight-atom row index and \(x\); on exception indices separate the all-positive coordinates from the other words, and the shear correction is unchanged. Thus the sole change from the original cross-edge \(C\)-pairing 1 is the displayed \(uv\) term with \(u=v=1/2\), yielding \(5/4\). The matching same-edge comparison has base norm-squared \(3/2\) and carries \(B_z,P_w\) with pairing zero; both share the same structural split score. Its pairing is \(3/2\).

Both physical tables have a single \(2\times2\) all-2 component and two \(2\times2\) all-1 components: explicit full \(6\times6\) arrays are printed by the checker. Hence the two distinct pairings disprove closure under these parity carries in this architecture.

## Why multiple score levels do not fix this

This rigidity holds on any real-scored finite lattice at \(n=4r\) with a balanced literal pair of bits, and does not assume any a priori splitting compatibility for the unknown parity \(P\). Write \(A,B\) for the coordinate high halves, \(C=A\cap B\), \(H=A+B\), and \(J=B_j*B_k\). Suppose
\[
 \|P\|^2=1,\qquad \langle P,J\rangle=1,\qquad
 \langle P,B_j\rangle=\langle P,B_k\rangle=0.
\]
For each upper cut \(K\) of \(P\) write \(k=\dim K\), \(a=\dim(K\cap C)\), \(b=\dim(K\cap A)-a\), \(c=\dim(K\cap B)-a\),
\[
 d=\dim(K\cap H)-(a+b+c),\qquad e=k-\dim(K\cap H).
\]
The sum \((K\cap A)+(K\cap B)\) is contained in \(K\cap H\), so \(d\ge0\). Projection to \(H/B\) shows \(b+d\le r\), and to \(H/A\) gives \(c+d\le r\). With \(\Delta P\) the positive successive grade jumps,
\[
 \langle P,J\rangle-\frac{\langle P,B_j\rangle+\langle P,B_k\rangle}{2}
 =\frac1n\sum_K \Delta P\,(a-e+d).
\]
Indeed the respective unnormalized contributions are \(2(a-e)\) and \(a-e-d\). Since \(k=a+b+c+d+e\), one has \(a-e+d\le k\), and \(a-e+d+k=2a+b+c+2d\le4r\). Thus the right side is at most the dot product of the sorted spectrum of \(P\) with the sorted balanced two-level spectrum \((+1)^{2r},(-1)^{2r}\), divided by \(n\). By Cauchy this is at most 1. Equality forces exactly that spectrum and no additional levels. At the one nontrivial cut, \(\langle P,J\rangle=(a-e)/r=1\) forces \(a=r,e=0\): its upper half contains the whole ++ slot and lies in \(H\). Each coordinate pairing then forces its middle high space to meet the two middle coordinate spaces trivially. It is therefore a graph of an invertible map between them (unimodular if the relevant splittings are primitive at all primes). This last argument was independently obtained by the Restrictions review.

Even changing the unimodular maps within each fixed-index/filler-grade spectator sheet does not repair the example in this note. For two distinct parity supports, their middle graph links on each three-vertex outer Hamming level form a two-edge tree. Independently change coordinate bases at the vertices along the tree to make both maps identities, preserving the literal scores and all externally fixed grades on these sheets. Therefore the exact pair covariance and the \(1/4\) compound mismatch are invariant within the stated class. Maps coupling different old grade sheets are not analyzed by that tree argument; no no-go for all higher compound markings is asserted.

## Reproduction

Run `python scattering-check/check_literal_star_parity.py` beside `check_literal_flat_spectator_star.py`. The exact companion checker verifies the enlarged word ledger, ranks of the eight-atom pair flags, 90-mark table equalities and the explicit 6-by-6 countertest. The decimal Gram contributions in the proof are exact terminating rationals. This note builds on the literal flat-spectator three-edge chart rather than changing the existing parity-unmarked result.
