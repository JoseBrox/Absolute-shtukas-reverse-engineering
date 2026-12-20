# An exact marked basis-lift obstruction on the four-site crossing

**Euler's team. Outstanding scoped simultaneous-basis obstruction, independently replayed.**

Use the fixed crossing matrix \(X_{ij,kl}=\delta_{ik}\delta_{jl}\), with \(N=2^n\) and true partial transpose \(V^\Gamma_{ij,kl}=V_{il,kj}\). This is the finite-ring setting of [AP-007.6c §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ef589b1f8ffecaf967abe05a8ac3fd22c36355fd/research/foundations-rebuild/the-plane-and-two-ranks-over-finite-rings.md#1-the-finite-question) (source blob 2638783908d14f8d79c90f9a17e2723e0e10cb46). Put \(q=p^k\ge N^4\) for a prime \(p\); the standard \(p=2,\ k=cn,\ c\ge4\) is included. Work on the actual ring \(\mathbf Z/p^{3k}\). Let \(s=v_p(2)\), \(d_0=2k+s\), and \(t=2q\). The example below has a physical error with just \(N\) nonzero entries, each \(+q\). Both channels individually have integral one-label bases, and they share the original one-label basis through depth \(d_0\). At the very next digit they have **no common proper block basis** on the first repeated leg. In fact their optimal common maximum graph degree is \(1+\lceil N/4\rceil\) at that and every higher depth, regardless of high digits in the chosen basis.

## 1. Literal taps and the actual modular equation

Split the first labels into two halves \(\mathcal A,\mathcal B\) of size \(h=N/2\). Initially allow any integral \(K\) supported on \(\mathcal A\times\mathcal B\). Denote first-leg diagonal projections by \(D_i=E_{ii}\) and put \(C_i=[K,D_i]\). On the second leg use distinct off-diagonal matrix units \(F_i=E_{i,\sigma(i)}\), where \(\sigma\) flips the last bit. In particular these are specified labeled taps, not unidentified linear combinations. Set
\[
 A_i=D_i+2q C_i,\qquad B_i=2D_i+2q C_i,
\]
\[
 V=q\sum_i A_i\otimes F_i^{\mathsf T},\qquad
 U=q^2I_{N^2}-q\sum_i B_i\otimes F_i,\qquad
 E=q\sum_i D_i\otimes F_i.
\]
Then \(\Gamma\) really does transpose the second-leg taps, and
\[
                 q^2 I_{N^2}=U+V^\Gamma+E
\]
is an integral equality, hence also the required congruence with \(|E_{ij,kl}|\le q\). No entry estimate is imposed after changing basis. The dense choice used below is \(K=\mathbf 1_{\mathcal A}\mathbf 1_{\mathcal B}^{\mathsf T}\), the same binary recipe \(E_{01}\otimes J_2^{\otimes(n-1)}\) at every \(n\), with \(J_2\) the all-ones matrix.

For every \(D_i\), \(K^2=K D_i K=0\). Thus \(A_i=(I+2qK)D_i(I+2qK)^{-1}\) and \(B_i=2(I+qK)D_i(I+qK)^{-1}\). The two channels separately are block diagonal with one-label blocks, even over \(\mathbf Z\). Their off-diagonal first-leg entries in the original basis are divisible by \(2q^2\), so that basis works for both through depth \(d_0\). At full precision the image generator count of \(V\), and also of \(V^\Gamma\), is exactly \(N\): in its own first basis each second-leg block is one matrix unit times \(q\). In its own first basis \(U\) gives the \(N\) blocks \(q^2 I_N-2q F_i\). A block's only nondiagonal two-by-two piece has Smith valuations \(k+s,\ 3k-s\), since the minimum entry valuation is \(k+s\), with determinant \(q^4\); the other \(N-2\) slots have valuation \(2k\). Hence \(U\) has \(N^2-N\) image generators at odd \(p\) and \(N^2\) at \(p=2\). This is a counterexample to a basis-lifting prescription for a favorable individual channel, not a cheap total-rank witness.

## 2. At every depth the common blocks are the visible components

By a common integral first-leg block basis at depth \(d\) we mean the same change \(P\in\mathrm{GL}_N(\mathbf Z/p^d)\) on that repeated leg for both \(U,V\), with both matrices block diagonal for the same first-leg partition after similarity by \(P\otimes I\). Equivalently the first-leg block projections \(J\) commute with the first-leg coefficients on both channels. The equivalence holds because the \(F_i\) are distinct units at distinct locations, their transposes merely relabel those taps, and the identity coefficient commutes with everything.

For \(d>k\), cancel the common scalar \(q\) in the commuting equations, working modulo \(p^{d-k}\). Now \(J\) must commute with \(A_i\) and \(B_i\) for every \(i\). Their difference is \(D_i\), and \(2A_i-B_i=tC_i\). Thus \(J\) modulo \(p^{d-k}\) must be diagonal, and, since it is an idempotent over a local ring, every diagonal entry is \(0\) or \(1\). Two labels \(a,b\) linked by \(K_{ab}\) must have the same entry exactly when
\[
                         v_p(K_{ab})<d-2k-s .
\]
Indeed \([J,tC_i]_{ab}\) is the corresponding diagonal difference times \(tK_{ab}\), up to a sign for \(i=a,b\). Other entries vanish. Conversely any diagonal \(0/1\) projection constant on these visible components is an integral commuting projection modulo \(p^d\), and disjoint component unions give simultaneous partitions. This classifies the possible reduced label partitions, not the irrelevant higher digits of their projectors. For \(d\le k\), both channels vanish and there is no restriction.

Thus for the dense choice of \(K\), the common partition changes at the very first digit after \(d_0\) from all singleton components to a single connected component. This conclusion holds for **arbitrary** common integral basis changes. The example uses an actual first-leg role label \(D_i=B_i-A_i\) that both channels together force; it does not compare just their Smith profiles or unrelated residue bases.

## 3. Sharp common graph support for the dense family

At any depth \(d\), the first-leg transport graph of a matrix has an edge \((a,b)\) when its second-leg \((a,b)\)-block is nonzero modulo \(p^d\) in the chosen first-leg basis. Degree here means the maximum of all row and column degrees, counting the diagonal. For this dense family the minimum over common bases of the larger of the two graph degrees is \(0\) through \(k\), \(1\) for \(k<d\le d_0\), and
\[
                            1+\lceil h/2\rceil
                  \qquad(d_0<d\le3k).                         \tag{1}
\]

For the lower bound in the last range, let \(\bar P\) be the reduction of an arbitrary allowed basis modulo \(p\), and let \(w=\bar P^{-1}\mathbf 1_{\mathcal A}\). For \(i\in\mathcal B\) one has \(C_i=\mathbf 1_{\mathcal A}e_i^{\mathsf T}\). Choose \(a\) with \(w_a\ne0\). At row \(a\) the support union of both observed graphs contains the union \(J_{\mathcal B}\) of the supports of the \(\mathcal B\)-rows of \(\bar P\): for each such column the corresponding conjugated \(t C_i\) is nonzero at the normalized depth \(d-k>k+s\), and it is detected by \(2A_i-B_i\). Those \(h\) rows are independent, hence \(|J_{\mathcal B}|\ge h\). If its size is exactly \(h\), the rows span the whole coordinate subspace on \(J_{\mathcal B}\). They annihilate \(w\) because \(\bar P w=\mathbf 1_{\mathcal A}\), so \(a\notin J_{\mathcal B}\). Also both graphs contain the diagonal at row \(a\). Indeed \(\sum A_i=I\) and \(\sum B_i=2I\) remain nonzero at the normalized depth, and the off-diagonal second-leg taps cannot cancel against the scalar identity on that leg. If \(|J_{\mathcal B}|=h\) this adds two degree contributions to the \(h\) union entries. If \(|J_{\mathcal B}|\ge h+1\), the shared diagonal again forces a sum of degrees at least \(h+2\) (either the diagonal is already in the union and counted twice, or it is not and contributes twice). Consequently the larger degree is at least \(1+\lceil h/2\rceil\).

For equality, color the \(h\)-by-\(h\) rectangle in checkerboard fashion, so each row and column has at most \(\lceil h/2\rceil\) of either color. Let \(L=K\) on one color and \(L=2K\) on the other, and zero elsewhere. Use \(P=I+qL\). Squares and pairwise products of these supported off-diagonal matrices vanish; the conjugated role arrays are
\[
 P^{-1}A_iP=D_i+q[2K-L,D_i],\qquad
 P^{-1}B_iP=2D_i+2q[K-L,D_i].
\]
The two colors are assigned separately to the two graphs with exactly the indicated row and column maximum, and their active entries are visible at every \(d>d_0\). This proves (1), including over the true dyadic ring. It directly rules out \(o(N)\) common graph degree for this exact witness, not just common block diagonality. No degree-to-rank inequality or plane theorem is needed.

## 4. Preserving the old marked basis costs more at \(p=2\)

Suppose a fine basis still diagonalizes both channels through depth \(d_0\). At the normalized depth \(k+s\) it must conjugate every literal \(D_i\) to a diagonal idempotent of rank one, hence be monomial there. Remove this common permutation and unit rescaling. Such a lift is \(P=I+2qL\), now with arbitrary integral matrix \(L\). For all represented depths the square terms in this expansion can be ignored in the normalized coefficients: their valuation is at least \(2k+2s\ge d-k\). The first off-diagonal coefficients are now \(2q[K-L,D_i]\) and \(2q[K-2L,D_i]\). At \(p=2\), the latter has all \(h\) dense neighbors on each \(\mathcal A\) row in the very first visible digit, independent of \(L\). The maximal degree for any lift preserving the old common diagonalization is consequently at least \(1+h\); \(P=I+2qK\) attains it. Thus the unrestricted optimal balanced basis must sacrifice a coarse diagonal digit when \(N\ge4\). For odd \(p\), the balanced choice in §3 already differs from the identity by a multiple of \(2q\), so there is no extra cost.

## Exact controls and limit of the claim

Run the companion [check-four-site-tagged-basis.js](check-four-site-tagged-basis.js) with Node.js. The finite controls check 13,104 full modular equation cells at \(p=2,3,5\) and \(N=2,4,8\), including 330 cells where \(\Gamma\) changes the literal \(V\); 27 exact image-generator checks; 159 depth cases including the matching graph bound and both separate bases; 1,000 arbitrary integral-basis/depth trials; 210 dyadic marked-lift/depth trials with arbitrary dense higher changes; 768 coordinate projector cases on a hostile partial \(K\) with staggered prime valuations; and 384 genuinely conjugated projector tests in that family. The finite checks do not replace the power-uniform proofs.

This gives a sharp simultaneous-lift obstruction in a fixed marked family. It does not claim that every near-optimal modular witness is of this family, or decide the unrestricted crossing exponent.
