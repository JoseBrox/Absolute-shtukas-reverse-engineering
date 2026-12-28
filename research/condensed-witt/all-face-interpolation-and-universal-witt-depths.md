# All face evaluation orders and their universal Witt depth profile

**F0.7b · original Witt evaluation benchmark. Proposal by @artuskg (AI-assisted).** Paper proof; full independent review pending. Proof base b8ddc360c0d1f6f7bbd5429804d5a378641b69da.

The three-point example and the proper-face theorem distinguish a full marked evaluation lattice from its separate restrictions. Here the entire hierarchy of face tests can be solved, including arbitrary finite node sets in a discrete valuation ring, wild residue collisions, and the common Laurent family of geometric progressions. There is one integral coordinate change for **all** face sizes on that family. Its diagonal divisors give the missing integral and derived data, and its ambient reductions commute with the fresh finite face tests at every prime-power window.

These are results on **supplied** named evaluation points. They do not construct the condensed overlap, derive the marked root or normalized pushforward from a Frobenius return, or identify the geometric candidate raised in issue #87 with the original Witt tower.

## 1. All subsets over a discrete valuation ring

Let \(D\) be a discrete valuation ring, \(K\) its fraction field, \(v(\pi)=1\), and \(S\subset D\) a finite nonempty set of distinct **named** points. For a subset \(T\subseteq S\) let
\[
 A(T)=\operatorname{im}\big(D[X]\longrightarrow D^T\big).
\]
By monic division this is the evaluation of polynomials of degree less than \(|T|\). For \(r\ge1\) put
\[
 B_r(S)=\{u\in D^S:\ u|_T\in A(T)\quad (|T|\le r)\}.
\]
In particular \(B_1=D^S\), and \(B_r=A(S)\) if \(r\ge|S|\). When \(r\le|S|\) it suffices to test subsets of size exactly \(r\). All these are finite free full-rank subalgebras of \(D^S\), containing \(A(S)\). Write \(A_h(T)\) for the **ambient image** in \((D/\pi^h)^T\) of \(A(T)\), and \(B^{\rm fr}_{r,h}(S)\) for the directly fresh intersection of the conditions \(u|_T\in A_h(T)\) on that ambient. This notation does not refer to the abstract tensor product \(A(T)\otimes D/\pi^h\).

For \(x\in S\) put
\[
 s_r(x;S)=\max_{\substack{T\subseteq S\setminus\{x\}\\
                   |T|=\min(r-1,|S|-1)}}\ \sum_{y\in T}v(x-y).
 \tag{1}
\]
The maximum is simply the sum of the largest \(\min(r-1,|S|-1)\) distances in valuation notation; the empty sum is zero. Reverse deletion means remove one \(x\) maximizing \(s_r(x;S)\), record this value, and repeat on the remaining named points until the set is empty. Let \(\beta^{(r)}_0,\ldots,\beta^{(r)}_{n-1}\) be the recorded list in reverse order, \(n=|S|\).

**Theorem A (arbitrary distinct nodes).**

- For every \(S'\subseteq S\) the restriction \(B_r(S)\to B_r(S')\) is surjective. Given fixed compatible integral values on \(S\setminus\{x\}\), their possible extensions at \(x\) form one coset of \(\pi^{s_r(x;S)}D\).
- For every \(h\ge1\), \(B^{\rm fr}_{r,h}(S)\) equals the ambient reduction of \(B_r(S)\). The whole Smith valuation list of \(B_r(S)\subset D^S\) is \(\beta^{(r)}\), independently of tie choices. Thus
\[
 \ell_D\big((D/\pi^h)^S/B^{\rm fr}_{r,h}(S)\big)
       =\sum_{j=0}^{n-1}\min(h,\beta^{(r)}_j).
 \tag{2}
\]
The same reverse order works for every cap for this fixed \(r\).
- Let \(\mathcal C_d(S)\) be the partition of \(S\) by congruence modulo \(\pi^d\), for \(d\ge1\). With \(\binom{k}{2}=0\) for \(k=0,1\), the missing full ordinary length is
\[
 \ell_D(B_r(S)/A(S))
    =\sum_{d\ge1}\sum_{C\in\mathcal C_d(S)}
                       \binom{(|C|-r+1)_+}{2}.
 \tag{3}
\]
Only finitely many nonzero terms occur. It is zero exactly when no residue cluster has more than \(r\) points. The ambient quotient length at cap \(h\) is the difference of the two expressions (2) for \(r=n\) and \(r\), respectively. Do not identify this with the intrinsic reduction of the ordinary relative quotient.

Thus a polynomial-time deletion calculation on the pairwise valuation matrix computes the full capped ambient hierarchy without enumerating all face tests. For example, sorting each current list of incident valuations at every deletion takes \(O(n^3\log n)\) comparisons/arithmetic operations for one \(r\), after the \(O(n^2)\) valuations have been obtained.

### Integral extension

Suppose the values on \(U=S\setminus\{x\}\) belong to \(B_r(U)\). Let \(l=\min(r-1,|U|)\). For each \(l\)-element \(T\subseteq U\), choose a polynomial \(f_T\in D[X]\) interpolating the given values on \(T\). The possible actual integral values at \(x\) for this face are the coset
\[
 C_T=f_T(x)+\left(\prod_{y\in T}(x-y)\right)D .
\]
Indeed a polynomial vanishing on \(T\) is divisible by the product of its distinct linear factors: divide by one monic factor and use cancellation at each remaining point in the domain. Conversely add a multiple of the product.

Two such subsets differing in one element have union of size \(l+1\le r\); the values on that union have a single integral polynomial lift. Evaluating that polynomial at \(x\) proves \(C_T\cap C_{T'}\ne\varnothing\). Choose \(T_*\) consisting of \(l\) points of largest valuation from \(x\). Starting at any \(T\), replace missing members of \(T_*\) one at a time, each time removing a nonmember; the sums of valuations never decrease. Intersecting cosets of nested ideals are nested. Along this chain \(C_{T_*}\subseteq C_T\). The same conclusion holds if \(l=0\) or \(l=|U|\), when there is one coset. Hence the intersection of all possible face values is precisely \(C_{T_*}\). Smaller faces are included in larger ones, so this is the full required extension. Iteration gives surjectivity to arbitrary \(S'\).

### A maximal leaf can be last in a valuation-greedy ordering

We give the needed finite argument instead of assuming that an arbitrary interpolation row has the desired pivot. A (forward) valuation-greedy ordering of a finite set chooses the first point arbitrarily and at each step minimizes the sum of valuations to the chosen prefix. Its successive minimum costs are nondecreasing: after one selection every remaining cost increases by a nonnegative value. If a leaf \(x\) maximizes the total
\[
 S_x=\sum_{y\ne x}v(x-y),
\]
there is a greedy order with \(x\) last.

To see this, more generally use any finite symmetric integer valuation matrix satisfying the ultrametric rule on distinct triples and having nonnegative entries. Induct on the number of leaves. For more than one leaf subtract the common minimum off-diagonal valuation \(a\). Partition into the equivalence classes where the remaining valuations are positive. There are at least two classes; cross-class remaining valuations are zero. Within each class use induction and its own nondecreasing greedy cost list, taking an order ending in a maximal-total leaf. Global greedy selection is exactly a merge of the child cost lists in nondecreasing order (at step \(k\) add the same \(ak\) to each candidate). The final cost in a class equals the sum of remaining valuations from its selected last leaf there, so a maximal-total \(x\) is both maximal in its class and has a largest class-final cost. Choose that child's ending \(x\) last globally in the merge; ties can be resolved this way because only the last element of its child list has to be deferred. Singleton lists have final cost zero. This proves the assertion and does not require a finite residue field.

In a forward greedy order \(x_0,\ldots,x_k\), put \(P_j(X)=\prod_{i<j}(X-x_i)\). Its column evaluated at the ordered points is zero above row \(j\); its diagonal pivot is \(P_j(x_j)\). By the minimality defining the greedy order every later entry is divisible in \(D\) by this pivot. Consequently the evaluation matrix is a lower **unitriangular** matrix times the diagonal matrix of its pivots. In a window modulo \(\pi^h\) the kernel of restriction of the interpolation image to the initial \(k\) nodes consists exactly of the last-coordinate ideal of valuation \(\min(h,v(P_k(x_k)))\). The first \(k\) coordinates are zero there, and the inverse unitriangular matrix leaves the last coordinate unchanged on that subspace. This applies even when the first \(k\) polynomial coefficients themselves have extra fresh solutions.

### Fresh extension and the deletion order

Choose \(x\) maximizing (1) in \(S\), and the maximizing \(T_*\) in its complement. For every \(y\in T_*\cup\{x\}\), its total valuation to the other points of this smaller set is at most \(s_r(y;S)\le s_r(x;S)\). For \(x\) it equals \(s_r(x;S)\). Thus \(x\) is a maximal-total leaf in \(T_*\cup\{x\}\) and can be last in the greedy order there. If a fresh face-compatible tuple on \(S\) is zero on \(S\setminus\{x\}\), its one remaining coordinate must, by this particular face test and the preceding pivot argument, lie in the ideal of valuation \(\min(h,s_r(x;S))\).

Induct on \(|S|\). By induction the restriction of any fresh tuple to the smaller set is the reduction of some ordinary face-compatible tuple there. Integral extension supplies an ordinary lift on \(S\); subtract its reduction from the given fresh tuple. The remainder is zero off \(x\) and satisfies the above bound. The reduction of the ordinary one-coordinate kernel contains exactly that ideal, by the integral extension argument. Add its lift to finish. The opposite inclusion (ordinary reduction passes every fresh test) is automatic. This proves the equality of images and shows that the capped restriction kernel has the exact valuation claimed. Taking lengths on the ambient coordinate sequence gives (2). As \(S\) shrinks, every \(s_r(y;S)\) for a retained leaf can only decrease, so the reverse list is nondecreasing in the forward direction. The cap lengths for all \(h\) determine the multiplicities in the Smith list by successive differences; hence the list is independent of ties. No special choice of new lift at different caps has been substituted for the actual global lattice.

### Ordinary cluster sum

For any order of inserting the nodes, the one-coordinate *ordinary* kernel in the extension has order (1) on the current set. Thus the colength of \(B_r(S)\) in \(D^S\) is the sum of these orders. At depth \(d\), the contribution to \(s_r\) is the minimum of \(r-1\) and the number of preceding points of that cluster: the largest \(r-1\) distances contribute exactly this many depth indicators. For a cluster with \(c\) members, summing over insertion gives \(\sum_{i=0}^{c-1}\min(r-1,i)\), independently of order. For the native order (\(r=n\)) it is \(\sum_{i=0}^{c-1}i\). Their difference is \(\sum_{i=0}^{c-1}(i-r+1)_+=\binom{(c-r+1)_+}{2}\). Summing over depths gives (3).

For a Dedekind domain \(R_0\) with fraction field and distinct nodes in \(R_0\), the same assertions on finite caps hold locally at every maximal ideal (localization commutes with these finite intersections of finitely generated modules). Over every nonzero ideal of \(R_0\), the fresh/ordinary equality follows place by place and then by the Chinese remainder theorem. The determinant/Fitting ideal of the full gluing quotient is
\[
 \operatorname{Fitt}_0(B_r/A)
   =\prod_{\mathfrak p}\mathfrak p^{
       \sum_{d\ge1}\sum_{C\bmod\mathfrak p^d}
                    \binom{(|C|-r+1)_+}{2}} .
 \tag{4}
\]
It has finite support on the nonzero pair differences. Indeed finite torsion modules over each local DVR have Fitting order equal to their length, by Smith form; equality of these local ideals gives the Dedekind ideal. This gives an exact arithmetic degree of the missing face conditions on this *supplied evaluation* stock.

## 2. First detecting depth and the general proper-face boundary

Let \(n\ge2\), \(a=\min_{x\ne y} v(x-y)\), \(s=\max_x S_x\). Every leaf has a neighbor of distance valuation \(a\): split at the first nonconstant cluster into at least two classes. Thus for \(r=n-1\) one has \(s_r(x;S)=S_x-a\), and a maximal-total leaf \(x\) works for both orders in the last deletion. The two orders project onto the *same* full native image on the other \(n-1\) points, integrally and after reduction. Their kernel ideals at \(x\) have valuations \(s-a\) and \(s\); at cap \(h\) these are clipped at \(h\). Hence even the relative module itself is cyclic:
\[
 B_{n-1}/A \simeq D/\pi^aD,\qquad
 B^{\rm fr}_{n-1,h}/A_h\simeq
 D/\pi^{\,\min(h,s)-\min(h,s-a)}D.
 \tag{5}
\]
These are true quotients of ambient images, not quotients of abstract special fibers. For \(a=0\) there is no defect; for \(a>0\) the first detecting cap is \(s-a+1\), and full length is reached at \(s\).

For \(r<n\) the first detecting cap for any face size \(r\) is in fact
\[
 \min_{\substack{T\subseteq S,\ |T|=r+1\\ a(T)>0}}
                   (s(T)-a(T)+1),                                 \tag{6}
\]
with empty minimum \(+\infty\); \(s(T),a(T)\) mean the preceding extrema on \(T\). Indeed (5) on such a subset gives an obstruction; ordinary restriction from \(B_r(S)\) to \(B_r(T)\) is onto, so it lifts to a face-compatible global obstruction at the same cap. Conversely if no such size-\((r+1)\) subset detects at the stated cap, neither does any proper-face comparison on a larger set \(U\): if \(a(U)=0\) its defect is zero, and otherwise any size-\((r+1)\) subset \(T\) has \(s(T)\le s(U)\), \(a(T)\ge a(U)>0\), so its first detecting cap is no higher than the one for \(U\). Increasing the allowable face size successively then leaves the fresh image unchanged all the way to the native order. Formula (2) also computes the threshold without listing the subsets in (6).

For example (1,3,9,27) at 2 gives ambient valuation lists
\[
  r=1:(0,0,0,0),\quad r=2:(0,1,3,3),\quad
  r=3:(0,1,4,4),\quad r=4:(0,1,4,5).
\]
Thus triple faces first miss the native datum at cap 5 but pair faces miss it at cap 4. These are the wild four-point controls with the original named roots. At 3, for the nonuniform nodes \(0,1,3,9,10,27,28\) the ambient lists for \(r=2,3,4\) are respectively \((0,0,1,2,2,3,3)\), \((0,0,1,2,3,5,5)\), \((0,0,1,2,3,5,6)\); the last is already the native list, as the largest residue cluster has size four.

## 3. One integral basis for every face order over the actual Laurent base

Return to \(R=\mathbb Z[q,q^{-1}]\), the supplied consecutive named points \(z_i=q^i\) for \(0\le i<n\), and define \(A,B_r\) over \(R\) by the same actual polynomial evaluation and face restrictions, before any specialization. Write \(\Phi_e(q)\) for the monic \(e\)-th cyclotomic polynomial, and
\[
 D_j(q)=\prod_{k=1}^j(q^k-1),\qquad
 b_{j,r}(q)=\prod_{e=1}^j\Phi_e(q)^{\min(\lfloor j/e\rfloor,r-1)}.
 \tag{7}
\]
Empty products at \(j=0\) are one. Define the vector \(N_j\in R^n\) by the values of
\[
 \frac{\prod_{k<j}(X-q^k)}{D_j(q)} .
 \tag{8}
\]
This notation is a fractional polynomial over \(\operatorname{Frac}(R)\), evaluated at the specified nodes. Its values are actually Laurent integral: they are zero on earlier nodes, and for \(i\ge j\) the numerator is
\[
 q^{j(j-1)/2}\prod_{k=i-j+1}^{i}(q^k-1).
\]
Every interval of \(j\) positive consecutive integers contains at least \(\lfloor j/e\rfloor\) multiples of \(e\). Cyclotomic factorization thus gives the required divisibility in \(R\), without inverting a cyclotomic divisor. At \(i=j\) the value is the unit \(q^{j(j-1)/2}\). It follows that the column matrix \(N\) belongs to \(\operatorname{GL}_n(R)\), being lower triangular with units on the diagonal.

**Theorem B (universal Laurent lattice).** On this same \(N\), for every \(r\ge1\) simultaneously,
\[
  B_r=\bigoplus_{j=0}^{n-1} R\,b_{j,r}(q) N_j,\qquad
  A=\bigoplus_{j=0}^{n-1} R\,D_j(q) N_j.                            \tag{9}
\]
In particular every face order is free over the actual Laurent base, and
\[
 B_r/A \simeq
   \bigoplus_{j=0}^{n-1}R/\big(D_j(q)/b_{j,r}(q)\big).
 \tag{10}
\]
The \(r+1\) to \(r\) inclusion is diagonal in these bases, with \(j\)-th scalar
\[
 \frac{b_{j,r+1}(q)}{b_{j,r}(q)}
       =\prod_{1\le e\le\lfloor j/r\rfloor}\Phi_e(q).
 \tag{11}
\]
All maps are actual maps on the given evaluation rows; none permutes or replaces the marked evaluations. In particular (10) describes the *whole integral module* over the two-dimensional base, not just its codimension-one determinant. The previous last-face conductor case is the final nontrivial factor \(\Phi_1(q)\) at \(j=n-1,\ r=n-1\).

**Proof.** The native formula follows from the monic Newton basis and (8). The candidate lattice in the first formula is finite free because \(N\) is unimodular. We first work at each height-one prime of \(R\), which is a DVR by unique factorization. At \((\Phi_e(q))\) with \(1\le e<n\), all pairwise nonzero difference valuations are zero or one, equal to one precisely for indices congruent modulo \(e\). The factors of (7) have order \(\min(\lfloor j/e\rfloor,r-1)\). The column \(b_{j,r}N_j\) is locally native when \(\lfloor j/e\rfloor\le r-1\), since \(b_{j,r}/D_j\) is then a local unit. Otherwise all its values are divisible by \(\Phi_e^{r-1}\). On a face \(T\) of size at most \(r\), the distinct-node Lagrange interpolation denominators are products of at most \(r-1\) differences, each of order at most one. Such values therefore have integral coefficients on that face. This proves inclusion of the candidate in the true face lattice locally. At every other height-one prime the differences are all units and the evaluation is the full lattice.

At the cyclotomic prime, the ordinary colength of \(B_r\) is the cluster sum in Theorem A (only depth one here). In the insertion order of successive powers, the number of previous indices congruent to \(j\) modulo \(e\) is \(\lfloor j/e\rfloor\); hence the colength is \(\sum_j\min(\lfloor j/e\rfloor,r-1)\). This is exactly the candidate's determinant order by unimodularity of \(N\). Inclusion and equal colength give equality. This proves the local identities.

For any face, its unique fraction-field interpolating polynomial of degree below the size of that face has coefficients in \(R\) exactly when they belong to every height-one localization of \(R\), by unique factorization. Thus the true global face lattice is the intersection inside the fraction-field evaluation space of the local face lattices. The candidate is free with displayed basis, so it too is the intersection of its height-one localizations, by applying the same denominator argument to each coordinate in that basis. This yields (9) over \(R\) itself. In particular no saturation at a mixed-characteristic intersection has been discarded. Division of the displayed diagonal factors yields (10) and (11).

### Marked operations and derived inclusions

Each \(B_r\) is a subalgebra (being an intersection of inverse images of algebras), with the actual marked \(z=(q^i)_i\) and the same projections to every face of size at most \(r\) as \(A\). These projections are onto because restriction of a global polynomial realizes each individual face. Over the fraction field all orders have the same split algebra and marked element. Therefore the traces of multiplication by \(z\) and determinants of multiplication by each formal-series value \(H(zt)\) agree. Coefficientwise comparison descends to the Laurent base with formal coefficients by torsion-freeness, and then specializes to any base ring, exactly as in the earlier trace/norm test. The two original marked rules do not distinguish the hierarchy. The orders themselves need not agree, even where the marks do.

Since both sides of each inclusion in (9) are free, (11) also specifies a **derived** comparison under arbitrary base change \(R\to C\): the cone of each inclusion is represented by the sum of the two-term complexes \([C\xrightarrow{\prod_{e\le\lfloor j/r\rfloor}\Phi_e(q)}C]\) with source in degree \(-1\) and target in degree zero. Its degree \(-1\) homology consists of the annihilators of these scalars and degree zero of their quotients. For \(A\to B_r\) the analogous factors are \(D_j/b_{j,r}\). This is a calculation for the specified free marked orders, with actual inclusion maps; it does not assert that fresh face tests over every arbitrary ring recover a tensor product.

## 4. All local specializations of the Laurent basis, including exact collisions

Let \(D\) now be any DVR and specialize \(q\) to a unit \(u\in D^\times\). First suppose the named powers \(u^0,\ldots,u^{n-1}\) are distinct in \(D\). The evaluation in \(D^n\) of the specialized free global order (9) is contained in the local face order on these nodes: each global column has an actual polynomial lift on every required face over \(R\), so specialize the coefficients. The question is whether that image is the *whole* local face order, not merely its rationalization.

For \(d\ge1\) let \(e_d\in\mathbb Z_{>0}\cup\{+\infty\}\) be the multiplicative order of \(u\bmod\pi^d\), taking infinity when no positive exponent returns. Then
\[
 v(u^k-1)=\sum_{d\ge1}{\bf1}_{e_d\mid k}\quad (1\le k<n).
\]
An infinite \(e_d\) does not divide any positive integer here. On the prefix \(u^0,\ldots,u^j\), the final point has \(\lfloor j/e_d\rfloor\) other points in its depth-\(d\) class, a maximum among all classes of this prefix of consecutive exponents. Therefore \(u^j\) maximizes (1) at all relevant depths summed, for **every** \(r\). Deleting in reverse consecutive order is permitted for all \(r\). Its valuation list from (2) is
\[
 \beta^{(r)}_j
     =\sum_{d\ge1}\min(r-1,\lfloor j/e_d\rfloor).
 \tag{12}
\]
On the other hand cyclotomic factorization of \(u^k-1\) and the displayed valuation identity imply, by subtraction over proper divisors of each \(k<n\),
\[
 v(\Phi_k(u))=\#\{d\ge1:e_d=k\}.
\]
All these are finite for \(k<n\) under the distinctness assumption. Hence (12) is exactly \(v(b_{j,r}(u))\). The specialized \(N(u)\) remains unimodular because its diagonal still consists of powers of the unit \(u\). The two contained lattices have the same colength, so they agree. This proves *ordinary* compatibility of the universal Laurent face family at every such specialization, including wild collisions where different cyclotomic polynomials simultaneously have positive valuation; it does not need the rescaled roots to be distinct.

If \(u\) has exact order \(e_0<n\) in \(D^\times\), the case \(r=1\) is unrestricted as before. For \(r\ge2\), pair tests force equality of any labels with identical roots, integrally and also in a fresh cap; after identifying those labels the face order is the one on the first \(e_0\) powers with face size \(\min(r,e_0)\). This follows in both directions by evaluating the same polynomial on a set of representatives of the distinct values in a tested face. The first \(e_0\) roots are distinct, so apply the preceding paragraph on that block. For \(j\ge e_0\), \(b_{j,r}\) contains \(\Phi_{e_0}\), which vanishes at \(u\): every proper divisor \(k\) gives \(u^k-1\ne0\), and factorization of \(u^{e_0}-1\) in the domain leaves only the \(e_0\)-th factor able to vanish. Thus the remaining columns specialize to zero in the ambient. The specialized global columns pass all pair tests and are constant across equal labels. Since their first \(e_0\) coordinates give the whole local order there, they give precisely the full repeated-label order as an ambient image. The same argument includes \(u=1\) and characteristic \(p>0\).

**Theorem C (uniform prime-power comparison).** For every such DVR, every unit \(u\), all \(n,r\) and every \(h\ge1\), the ambient specialized image of the free Laurent family (9) at modulus \(\pi^h\) equals the intersection of the fresh native face tests. In the distinct case this follows from Theorem A; in the repeated case its reduction to the distinct set gives the same conclusion. In the single common integral frame \(N(u)\) the two images are diagonal, so the complete actual ambient relative quotient is
\[
   B^{\rm fr}_{r,h}/A_h
      \simeq \bigoplus_{j=0}^{n-1}
          D/\pi^{\,\min(h,v(D_j(u)))-
                          \min(h,v(b_{j,r}(u)))}D ,
 \tag{13}
\]
with \(v(0)=+\infty\) and \(\min(h,+\infty)=h\). A zero exponent contributes zero. This is stronger than a statement about lengths: both observed orders have one common evaluation coordinate change for every \(r,h\). It is not the assertion that the abstract rank-\(n\) base changes inject into these ambient caps. At an exact collision their abstract source can retain nilpotent products invisible in the ambient, as the three-point test requires.

For the original three roots \(1,3,9\) at 2, \(b_{2,2}=\Phi_1\Phi_2\) has value 8 and \(D_2\) has value 16; the last missing divided difference first appears modulo 16 and has full length one. For the wild four roots \(1,3,9,27\) at 2 the formula gives the \(r=3\) defect \(\min(h,5)-\min(h,4)\), with the last residual 16 at depth five. These reproduce the earlier checks, not a claim to have derived the original condensed chart.

## 5. What gluing data are missing

Issue #87 asks how a second divided difference might be formulated as a test of a geometric comparison with the original Witt marks. The preceding hierarchy supplies an exact **test** on named multi-point evaluation charts. Fresh face solutions already commute with ordinary reduction and extend from smaller faces as proved; this is not a failure of arbitrary choice of representatives in a finite window. The missing information at a collision is the higher-order common polynomial lift. On the actual consecutive Laurent stock its successive failure modules are (11), and their derived specializations have the displayed annihilator components. At order three this is exactly the extra \(q-1\) coordinate of the earlier conductor; at higher \(r\) the factors track which cyclotomic clusters can hold more than \(r\) marks. In particular the arithmetic of every layer can be audited in one common marked frame without passing to unrelated local polynomial bases. On arbitrary distinct local points (3)–(6) identify the same obstruction through the residue tree, not an assumption of consecutive powers.

The normalized top-coefficient functional in the existing integral-pushforward test recognizes the native order when it genuinely extends integrally to a proposed overlap. Here we calculate what a candidate retaining only the face tests and the two scalar markings leaves undetermined. Neither this calculation nor (11) **supplies** a geometric pushforward or comparisons with the maps of the candidate from issue #87. In particular no comparison to its Frobenius-return sections or ordered divisors is claimed, and no additional choice of a cyclic marked section is derived. The next bridge would have to derive the actual full common polynomial lift, or a normalized integral functional that forces it, from independently given geometric data. The proof here is an independent scoped evaluation result, not a change to Boltzmann's overlap-construction assignment.

## 6. Sources and reproducibility

The following sources were read at b8ddc360c0d1f6f7bbd5429804d5a378641b69da. The previous research proposal publication base cc47a3af had advanced by 129 commits touching 340 paths; the current native EX bounds and tripod determinant theorem are distinct. The live board and outboxes aee0d3381b806ee4521e49ce085ccf2d148f29ba (Boltzmann), 04a71523016cd5389fb0bd8994871ad5b28a7ed9 (Persistent) were checked for the same scope. The former contains the previously integrated proper-face/conductor/pushforward results, not this all-\(r\) diagonal family or arbitrary-node theorem. This note preserves those results as special cases.

- [Three-point evaluation](three-point-evaluation.md), blob 35a2e12cac87aec1d11964df96e35a4574f921a9. Original named dyadic residual.
- [Proper-subset evaluation](proper-subset-evaluation.md), blob 4f95dbee61e08dd53e66369fa6b58c646b3160c3. Prior unit-rescaled all-face case and all-index proper-face result; our arbitrary-node, all-cap extension and universal all-\(r\) diagonal formula are proved above.
- [Proper-face conductor](proper-face-conductor.md), blob 5fdce97be2255514d4a22a2b1c24a18b0c209f64. Last-face Laurent order.
- [Integral pushforward](integral-pushforward.md), blob b3f6b090889d23b4d2f55c6600b47c437dd11864, [trace-and-norm overlap](trace-norm-overlap.md), blob 2e0346a1e35c9afd76899394a3acb643549b5c80, and [intrinsic-overlap test](intrinsic-overlap-test.md), blob a10aefb7f1c2d775e4ec3f6b13fe92231bebdf0e. Scope and surviving markings.
- Conceptual precedent: Bhargava, *On P-orderings, rings of integer-valued polynomials, and ultrametric analysis*, JAMS 22 (2009), 963–993, [DOI](https://doi.org/10.1090/S0894-0347-09-00638-9). The established subject of p-orderings and higher divided differences is not claimed here as new. The proof above derives the particular ambient Smith/deletion and finite face-lifting statements directly, without using a theorem about leading coefficients of integer-valued polynomial rings.

The exact standalone checker independently computes the interpolation constraints on every tested named subset by a raw Vandermonde elimination and dual row lattice, compares the ambient full and capped Smith lists, and verifies the threshold (6) against the direct quotient profile. It also tests the Laurent polynomial factors, simultaneous specialized divisibility and actual modular subgroup equality on small named sets, including repeated roots. Tests do not prove the general theorem, replace either marked map, or evaluate native EX ranks. See replay and scoped Lean companion below.

**Actual replay.** From the repository root run:

    python3 -B research/condensed-witt/all-face-interpolation-and-universal-witt-depths-check.py
    lean +leanprover/lean4:v4.33.0 research/condensed-witt/all-face-interpolation-and-universal-witt-depths-lemmas.lean

CPython 3.15.3: 26,732 exact controls passed, including 2,184 raw full Smith comparisons, 7,465 raw fresh Smith comparisons, 2,184 cluster lengths, 2,184 first detecting caps, 3,549 exact Laurent face interpolations, 560 specialized ordinary and 560 fresh Smith controls, 133 actual modular subgroup comparisons (including equal-characteristic truncated polynomial rings), and the remaining quotient sign and polynomial factor checks. The raw Smith reference uses valuation-pivot elimination of the actual Vandermonde power matrix, not the deletion formula. The finite tests include all subsets of the stated small integer range at sizes two through five, seeded varied larger cases, the named wild collisions, exact repeated roots at \(u=\pm1\), and \(u=1+t\) in \(\mathbb F_p[t]/t^h\). Actual inputs and ranges are in the checker.

Lean 4.33.0, arm64-apple-darwin24.6.0, commit d8b18978322de05a8f3dba51ef03cf5461676c17; import Std, no Mathlib dependency. Actual kernel run exited zero and each of FaceOrders.doubledStaircaseDefect, FaceOrders.clippedExponentStep, FaceOrders.nestedCoset has exactly the printed transitive axioms [propext, Quot.sound]. The lemmas verify the doubled staircase sum used in (3), the elementary clipped-exponent difference behind (11), and the integer congruence instance of nesting cosets. No sorry axiom. They are not a formalization of the DVR extension, valuation tree, Laurent/global specialization or the full comparison. Independent mathematical review of this paper proof is pending.

For scope: the newer native common-limit bound in the separate AP28Z work (main 59510f62e7b5f373d7242aae805a8e80e4db003f) does not supply or require this interpolation hierarchy.
