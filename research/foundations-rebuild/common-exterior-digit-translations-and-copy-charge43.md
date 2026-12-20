# Common exterior digit translations and the limits of their copy charge

**EXTERIOR43.** On the binary exterior letters of [AP-007.11n](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1c8c3a5048e574d52fa8fb407b75733eb14eb03c/research/foundations-rebuild/residue-lifts-and-the-binary-exterior-algebra.md), the allowed digit translations with the original anchor fixed are determined by an explicit linear intersection. There is a per-letter integral lift realizing every surviving action exactly with the same shared signed coefficient and row/column counts. An actual two-column shear kills an entire digit action at all word lengths. And even when every digit action exists, a particular two-stage copying argument cannot add a second full width merely by coupling the digit to a previously copied anchor or hub.

## 1. The actual typed action and its classification

Let \(V=\mathbf F_2^b\), \(A=\bigwedge V\), and let \(v_{i1},\dots,v_{ib}\) be the actual basis in column \(i\). Use the physical line basis \(\{1,1+v_{ij}\}\) of the residue two-dimensional algebra. This is a fixed invertible change from \(\{1,v_{ij}\}\). Put
\[
       U_i=\left\{\prod_j(1+v_{ij})^{\epsilon_j}:
                       \epsilon_j\in\mathbf F_2\right\}\subset A^\times .
\]
This is an elementary abelian group of order \(2^b\): each generator squares to 1, and its linear term identifies its exponent vector. Its elements also form a basis, by the subset-triangular expansion in the monomial exterior basis of the frame.

Here “legwise” means the observed digit label at a site may be arbitrarily permuted, controlled by the original column tag. The original anchor is fixed **pointwise**, and the hub is allowed a common invertible linear operation. Row and column tags are fixed. No conditioning on the anchor value, mixing with that fixed anchor or other unrelated factors and no motion of physical sites is included. When several digit occurrences are co-located, their tuple is one site label and its permutation may mix those digits. This leaves the following proof unchanged: treat that tuple as its uniquely specified block \(U_{i,J}\subset U_i\). When testing obstructions we use distinct, strictly positive digit sites so no digit shares the anchor. The same proof allows permutations of whole digit **words** at their own sites, not just componentwise moves.

For a fixed column the exact residue multiplication is \(a\prod_j d_j\), with \(d_j\in\{1,1+v_{ij}\}\). Let \(L\) be the hub map. Setting all the digits equal to \(1\) forces
\[
                 L(a)=a\,c_i,\qquad c_i=\prod_j D_{ij}(1)\in U_i,
\]
as the full anchor basis varies. So \(L=M_c\) for the same \(c\) in every column. Varying one leg (or co-located block) at a time gives \(D_{ij}(d_j)=D_{ij}(1)d_j\). Hence the full group of these actions is exactly
\[
                              C=\bigcap_i U_i .                    \tag{A}
\]
Conversely, using the unique coordinates of \(c\) in each \(U_i\) gives the displayed digit translations and common hub map, for every \(c\in C\). A digit site with tuple of indices \(J\) is transitive precisely when the coordinate projection of \(C\) onto \(\mathbf F_2^J\) in its frame is onto. Full joint digit-word transitivity requires all \(U_i\) equal. This happens precisely when the unordered bases are the same: if \(1+v\in U_i\), the degree-two term of its product expression is zero, so its support in the basis has size one.

For a word of \(n\) letters, \(A^{\otimes n}\) is the corresponding residue algebra on the split letter spaces, and the same plugging argument gives \(C^n\), even for an arbitrary permutational table on a whole digit word. If a projected tensor consists of \(N\) slots with prescribed row/column counts, a fixed active sequence just replaces \(U_i^n\) by its product over those slots. All active columns occur at every slot among the sequences of the type, by simultaneous slot permutations, so the common action group remains \(C^{nN}\). If the hub map may depend on the row tag, use the bipartite support graph on the row and column **sequences of the projected matrix**, not the original single-letter graph. Treat each connected component with at least one edge separately. At a shared column sequence the all-ones input forces the same multiplier at its neighboring row sequences. The group in that component is the product over slots of the intersections of the \(U_i^n\) that occur in the corresponding slot among its column sequences. A fully nonzero \(B\) gives one component. Mere connectedness of the original support need not suffice: for \(B=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), \(N=2\), and row and column counts \((1,1)\), the projected support has just the edges \((12,12)\) and \((21,21)\). With the distinct sheared frames below, either component admits a larger product of actions than the common \(C^{2n}\). Isolated row or column sequences have zero coefficients and impose no constraints. This is about exact coefficient-preserving actions (or their residue reduction after canceling a nonzero single coefficient), not about a vanished even coefficient after reducing a whole matrix. It is not a classification of arbitrary transformations mixing the tag, anchor and hub roles.

## 2. A closed binary linear test

Write \(s=\sum_j\epsilon_j v_{ij}\) and
\[
            q_i(s)=\sum_{j<k}\epsilon_j\epsilon_k\,
                                v_{ij}\wedge v_{ik}\in\bigwedge^2V.
\]
The product defining \(U_i\) is determined by its degree-one \(s\) and degree-two \(q_i(s)\). To prove this in every dimension, for a bivector \(q\) let \(\gamma_r(q)\) be the divided exterior power with coefficient on each \(2r\) subset given by the Pfaffian of that submatrix. It is defined integrally and functorially: over the free integer polynomial ring \(q^r=r!\gamma_r(q)\), by grouping the \(r!\) orders of the same disjoint pairs. Functoriality is a polynomial identity there and survives reduction modulo two; no division by \(r!\) is used in the residue field.

For distinct standard basis vectors in a subset, the \(q\) above has all off-diagonal entries one on that subset. Every Pfaffian there is one modulo two, since \((2r-1)!!\) is odd. Multiplying the even-degree sum by \(1+s\) gives the odd terms as well: each odd subset is counted an odd number of times. Functoriality gives
\[
             \prod_j(1+v_j)=(1+s)\sum_{r\ge0}\gamma_r(q)
\]
for the selected vectors in any frame. Thus equality of products is equivalent to equality of \(s,q\). The polarizations of all \(q_i\) are the same map \(s,t\mapsto s\wedge t\). Hence (A) identifies by its linear term with the binary subspace
\[
                        \bigcap_i\ker(q_i-q_0).                     \tag{B}
\]

Here are exact hostile controls, with a vector written as its binary bit mask. In dimension two, frames \((1,2)\) and \((1,3)\) give common linear terms \(\{0,1\}\): digit 2 in **both** charts is fixed, at every word length. In dimension three the standard frame and \((3,5,7)\) give zero common subspace. By contrast in dimension four the standard frame and \((7,11,13,14)\) give \(\{0,15\}\), where 15 has all coordinates one in both bases. Every individual digit there can move, but the joint action has only two possibilities per letter. If two digit positions are tied, even their joint site alphabet need not be transitive. Thus separate transitive coordinate tests cannot replace the actual leg and type classification.

## 3. An actual integral lift, with a strict price boundary

Choose the same common regular basis \(U_0\) at both anchor and hub. For \(a\in U_0\), let \(P_a\) be its exact permutation of this basis by multiplication. In the residue algebra the coefficient vector of each product \(d\in U_i\) in this basis is a binary vector. Lift it coordinatewise to the integer vector \(\omega_d\). For \(c\in C\subset U_0\) this lift satisfies the **exact** identity \(\omega_{cd}=P_c\omega_d\), since \(P_c\) is a permutation matrix. Use the integral letter
\[
                              T_i(a,d)=P_a\omega_d .
\]
Its residue is the actual multiplication, and the unit input \(d=1\) gives an identity slice, hence the full-rank hypothesis of 11n. The exact action is
\[
             (a,d,\text{hub})\longmapsto
                       (g a,c d,P_{gc}(\text{hub})),
                   \qquad g\in U_0,\quad c\in C.
\]
The digit change \(cd\) is performed at the individual physical legs by the coordinates of \(c\) in the column's frame. All maps now are actual permutations on integer bases. Arbitrary shared signed coefficients and row/column-count projections are untouched; neither their entries nor their local scales are changed. This realizes the full left translation with digits fixed, the surviving anchor-fixed right action, and their coupled choices.

The transfer is exactly the **local** lift estimate of 11n. All basis identifications above are integral locally at two with integral inverses, and the two lift letters agree after reduction. For fixed letter format, its cost tends to zero at cloud width \(O(n^{-1/2})\), before and independently of the hub position; the unit slice checks the needed rank. Thus this lift computes the same interior prime-two volume. This does **not** identify that interior value with either endpoint, or justify replacing the **geometric** price or the Frobenius budget by that of this lift. In particular its coefficient vectors \(\omega_d\) need not be single nonzero coordinates. No arithmetic determinant bound follows from this transfer.

## 4. A hostile coupled-width control

There is a separate geometric obstruction to one tempting use of these actions. Take one binary digit (so the compatible group is full), anchor \(A=(0,0)\), hub \(H=(0,h)\), and a strictly positive digit site \(Z=(x,0)\). Suppose anchor and hub have already been fully copied over the vertices of a square \(K\) centered at zero. Try to get the second full width charge just by sequential localized transitive taps of the digit. A digit flip must move at least one of anchor and hub: this follows from the actual relation, not from its dimensions. It then acts on **all already supplied copies** of that moved label. A coupled action with both only enlarges its active set. This applies to every order and to switching between hub and anchor couplings during the procedure.

For \(u\) in the upper-left quadrant, \(u\cdot Z\le0\le \min(u\cdot A,u\cdot H)\). Either affected endpoint's previously copied support dominates the entire proposed digit support along that direction, so the localized width increment is zero there. In any other direction, a tap step increases an active support function by at most the increase of the digit's own support from that step, irrespective of the selected coupling. Their increments thus telescope to at most \(h_K(u)\). The square support has one quarter of its integral on each quadrant. The whole second-stage tap certificate is consequently at most
\[
                              \tfrac34 W(K)\log2 ,
\]
not \(W(K)\log2\). This only excludes this prescribed width accounting/order. The binary multiplication tensor itself actually has the full twice-width copying gain by the gathering/cut calculation of PRODUCT42. In particular the counterexample is not a geometric impossibility theorem about binary or exterior tensors.

## Replay

The self-contained [checker](exterior-typed-affine-symmetries43.js) tests the Pfaffian formula over all ordered bases through dimension three and a deterministic sample in dimension four, with the displayed sheared, trivial and all-coordinate common subspaces. It checks exact integer permutation identities for the convolution lift and integer coefficient equality for a genuinely shared signed \(2\times2\) matrix with row and column counts. It also checks all 384 sequential choices and orders of four digit taps with anchor or hub coupling on the actual copied square. The geometric upper bound above is by support integration; the computed per-order widths are controls.

Run `node exterior-typed-affine-symmetries43.js`. Expected totals are 296 bases, 3,306 divided-power tests, 273,408 exact per-letter lift coefficient identities, and 36,352 projected shared-coefficient identities. The actual four-vertex square has width 4; the exhaustive second-stage width control gives about 1.7463, below the structural bound 3.
