# Robust repinning of a parity with literal bit flags

The exact singleton gap in the [literal full-six parity boundary](all-six-one-arc-parity-boundary.md) persists under approximate parity pinning, with the literal two-level bit flags fixed. This statement concerns finite rank spaces (also arbitrary direct sums of the fixed chart); it does not replace the bit flags by Gaussianized or newly rotated flags.

## Metric convention and rounding

Use normalized dimension \(1/n\) as rank and the actual pair-grid metric
\[
 d(A,B)^2=\|A\|^2+\|B\|^2-2\langle A,B\rangle .
\]
This is the CAT(0) filtration metric of [Cornut, Proposition 2.6](https://www.numdam.org/articles/10.5802/cml.49/). For any fixed flag \(Z\) one has the useful Lipschitz inequality
\[
 |\langle A,Z\rangle-\langle B,Z\rangle|\le \|Z\|d(A,B).
\]
For \(Z\ne0\), compare distances to \(rZ\), let \(r\to+\infty\), and use
\(d(A,rZ)=r\|Z\|-\langle A,Z\rangle/\|Z\|+o(1)\)
from the pair-metric formula and positive homogeneity.

Let \(B_1,B_2\) be the two literal balanced sign bits with their four quarter cells, \(J=B_1+B_2\), and \(P\) a centered rank flag satisfying
\[
   |\|P\|^2-1|\le \epsilon,\quad
   |\langle P,J\rangle-1|\le\epsilon,\qquad
   |\langle P,B_i\rangle|\le\epsilon\quad(i=1,2).
\]
Round the sorted grades of \(P\) in an adapted basis to the balanced sign spectrum, obtaining a rank flag \(Q\) with top half \(K\). The parity layer-cake bound from the previous note says that its spectral dot product with \(P\) is at least
\(\langle P,J\rangle-\tfrac12(\langle P,B_1\rangle+\langle P,B_2\rangle)\ge1-2\epsilon\). Therefore
\[
            d(P,Q)\le a:=\sqrt{5\epsilon}.
\]
In particular, with \(L:=\epsilon+\sqrt2\,a\), the joint deficit of \(Q\) is at most \(L\), and each of its two bit errors is at most \(\epsilon+a\).

## Linear repair to an exact middle graph

Put \(C=V_{++}, H=V_{++}\oplus V_{+-}\oplus V_{-+}\), let \(m=n/2\), \(r=n/4\), and write \(a_0=\dim(K\cap C)\), \(e_0=m-\dim(K\cap H)\). The literal joint grade jumps give \(\langle Q,J\rangle=4(a_0-e_0)/n\), so
\((r-a_0)+e_0\le nL/4\). Start at \((K\cap H)+C\), then add or delete a complement inside \(H\) to obtain an \(m\)-space \(K_0\) containing \(C\) and contained in \(H\). One can take this so that
\[
     m-\dim(K\cap K_0)\le (r-a_0)+e_0\le nL/4.
\]
Indeed if the starting space has dimension \(m-e_0+(r-a_0)\) then, on shrinking, one can retain at least \(m-e_0-\max(0,r-a_0-e_0)\) of the original \(K\cap H\); extending preserves that intersection. Thus each bit test of the balanced flag \(Q_0\) on \(K_0\) changes by at most \(L\): an intersection with the fixed bit upper half changes rank by at most \(m-\dim(K\cap K_0)\), and each two-level bit pairing is 4 times this normalized variable rank plus a constant.

In the \(++\)-quotient, let \(L_0=K_0/C\) be the middle \(r\)-plane, and let \(b,c\) be the ranks of its intersections with the two mixed coordinate summands. The separate bit-pairings of \(Q_0\) are \(4b/n,4c/n\). Hence \(b+c\le n(\epsilon+a+L)/2\). Choose a complement of the sum of the two pure intersections in \(L_0\); both coordinate projections are injective on it. It is the graph of an isomorphism of rank \(r-b-c\) subspaces, and any linear extension along complements gives a full rank-\(r\) graph. Adjoin \(C\) to it, keep grades \(\pm1\), and call the resulting exact middle-graph parity \(P_*\).

For balanced half-space flags, the squared pair distance is \(8/n\) times the Grassmannian rank loss \(m-\dim(K_1\cap K_2)\). That rank loss obeys the triangle inequality. Therefore
\[
     d(Q,P_*)^2\le 2L+4(\epsilon+a+L),\qquad
     d(P,P_*)\le \sqrt{5\epsilon}+
             \sqrt{10\epsilon+(6\sqrt{10}+4\sqrt5)\sqrt\epsilon}.
\]
All constructions use generic rank flags over any field. They do not assert that the repaired graph and chosen complements descend integrally: the original exact no-go already works over the generic field, so this is sufficient for the obstruction.

## Consequence for the fixed six-edge carrier

Each exact pinned \(P_*\) misses at least one of the four native own singleton targets by more than \(1/5100\), independently of the number of identical direct-sum copies of the fixed atlas or a graph mixing them. Each tested singleton has norm \(\sqrt{2p}<1\). If the four own comparisons of \(P\) are also within \(\epsilon\) of \(p\), then the corresponding errors of \(P_*\) are bounded by \(\epsilon+d(P,P_*)\). This tends to zero, contradicting the exact gap if all pinning and comparison errors tend to zero. For an explicit sufficient tolerance implying contradiction, \(\epsilon=10^{-20}\) works: \(\sqrt5<9/4\), \(\sqrt{10}<16/5\) give
\(\epsilon+d(P,P_*)<1/5100\) by rational squaring. No asymptotic sampling approximation or exact residue-rank identification is used in this deduction.

[Exact checker](../../computations/check_robust_literal_parity_pin.py).
