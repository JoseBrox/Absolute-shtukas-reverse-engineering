# An exact operator test for a tagged zero-amplitude descendant

Main c583f80e834c540811c7a98020dd43fa714f54e7. Sources: AP006.4a, conditional-maps-on-the-original-marks.md §3 (actual controlled exchange); AP006.4b, permutation-arrows-and-arithmetic-volume.md §6 (regular coefficients on a stabilized cut); AP006.6, integral-refinements-and-fields-of-flags.md (3)–(4) (allow zero amplitude and retain descendant maps); AP006.7, elliptic-arithmetic-system-and-moving-primes.md (2), (5), (6) (real windows). A downstream test, not a proposed arithmetic tensor construction.

## 1. Original graph word on a precisely specified refinement

Use the original actual controlled permutation \(g\) on the sixteen letters that exchanges j and k if i=1 and is the identity if i=0. It is a nonidentity involution; its two transpositions are on the i=1, j≠k words, one per value of l. It fixes the **actual** reported reading \(P=(i,j\text{ if }i=0)\) and thus every cut of its flag setwise. This is the named AP006.4 physical word motion and its existing regular arrow, not an operator inferred from a covariance.

Take a partition of [0,1] into two positive-measure tagged cells E and Z. At the target chart, give both cells their normalized indicator amplitudes. Give the single coarse cell the amplitude \(u_{\rm coarse}=u_E\), zero on Z. This is exactly condition (3) with weights 1 and 0, not a null Z-cell. At the fine chart put
\[
 A=W_E(g),\qquad C=W_Z(g).
\]
These are the two old involutions on distinct actual copies, and generate \(C_2\times C_2\) in the enlarged coefficient group. Let \(R=T W_{\rm coarse}(g)T^{-1}\), using the single actual refinement T. Equation (4) gives \(R=AC=CA\) as actual maps, including the zero-amplitude descendant. A proposed erasure giving \(R'=A\) agrees on the images of **all** coarse scalar flags, since these are supported on E and C fixes them setwise. This is not a categorical equality of R and R'. Keep the individually tagged E-arrow A as a named operator in both comparisons.

Let \(U\) be the actual P zero-cut on the positive child E. Its mass is \(a=1/2\), and both fine involutions fix it setwise (A by the physical identity for P; C by disjointness). All the calculations below also hold on the full unit, with \(a=1\). On a regular right coset of the four-element subgroup there are two transposition pairs for each nonidentity involution. Since U is setwise fixed, AP006.4b §6 evaluates these as ordinary two-copy Smith blocks, normalized by subgroup order and multiplied by a. In particular \(2-R\) and \(2-R'\) have **identical** individual Smith profiles (1,1,3,3) on that regular block. The joint coefficient sees more:
\[
 2-AR = 2-C,\qquad 2-AR'=1.
\]
At raw \(p^n\) the former image length on U is \(\frac a2[n+(n-v_p(3))_+]\), and the latter \(an\). Thus the first-scale lost 3-adic length is \(a/2=1/4\) already at depth one, the corresponding total price is \(a\log3/2\), and there is no loss at any other prime. The raw image of \(1-AR=1-C\) has length \(an/2\) at **every** prime and depth, using the Smith pair (1,0) on each swap orbit; for erasure the image is zero. This also distinguishes the bare directed graph from the erased one by its difference map with the tagged A. It is a requirement on actual graph operations (addition, composition and image), not on equal scalar flag values.

## 2. What the AP006.7 rescaling keeps

A fixed torsion price \(a\log3/2\) disappears when divided by the diverging height scale \(s_j\). That does **not** make the maps identical: the raw image equality test of \(1-AR\) has positive free-rank density, and in an AP006.7 real window of width t with one fixed prime, its normalized length is \(at/2\), exactly at each scale. Indeed at integer depth n the image length is \(an/2\); phase interpolation and division by the place rate e gives \(a(et)/(2e)\). Under erasure it remains zero. This is already a fixed-coefficient scaled graph gate.

There is also a varying-coefficient **intersection** gate in the exact AP006.7 test language. Let \(m_j\ge1\) be integers tending to infinity, use the same arithmetic system and k_j=1, and take
\[
 B_j=(2-AR)^{m_j}=
       \frac{3^{m_j}+1}{2}I+\frac{1-3^{m_j}}2 C.
\]
This is a stage-dependent **integral** polynomial in the same fixed old wires; the coefficients are integers. On each transposition pair its matrix has first row (u,v), second row (v,u), with u+v=1 and u−v=\(3^{m_j}\). Add column two to column one, subtract row one from row two, then clear the second entry in row one. This gives exact Smith (1,\(3^{m_j}\)) over \(\mathbb Z\), not just an eigenvalue calculation. On the four-row regular block the profile is (1,1,\(3^{m_j},3^{m_j}\)). In the erased system the same expression is the identity at every stage.

Take the pair \(S_j=\{(x,B_jx):x\in U\}\) and \(Q_j=U\oplus0\) in two ambient copies. The graph primitive lift is exactly the graph on \(\Lambda_pU\), by the integral lower shear with identity diagonal; it is not the primitive enlargement of an unrelated raw kernel. \(B_j\) is invertible over \(\mathbb Q[C]\) (its two rational spectral components are 1 and \(3^{m_j}\)), so generically \(S_j\cap Q_j=0\) and \(S_j+Q_j=U^2\). At raw p^n their actual intersection is the graph with zero output of \(\ker((B_j)_n|U_n)\). Its length is \(\frac a2\min(n,m_j)\) at p=3 and zero otherwise. Equivalently this is the length of the primitive target \(U^2\) modulo the lifted sum at the indicated cap, since projection to the second row on the quotient by \(U\oplus0\) is the map \(B_j\). This is exactly \(d_{j3}(n)\) in AP006.7 (5); no inference that the raw kernel reduces to the generic kernel is used.

Set \(s_j=m_j\log3\). Use one measured place of weight one with only p=3, probability one, rate \(e_{j3}=m_j\). Its budget is exactly (2), since \(1/m_j=\log3/s_j\). The piecewise-linear interpolation of the exact integer deficiency is still \(a\min(n,m_j)/2\) at every real n. Therefore at width t the scaled intersection excess in AP006.7 (6) is
\[
 \Delta(t)=\frac a2\min(t,1),
\]
versus zero for the erased version. This is stagewise exact under the common-phase interpolation. The pair is an admissible sequence of generated graph/axis objects. We make no claim to the varying sequence's precise real height or to extension of a previously selected averaging mean.

## 3. Relation to an external tensor claim

A construction claiming to preserve these tagged refinements and the admitted old graph operations has to carry the square \(T W_{\rm coarse}(g)=AC T\) with the **same** named child A, not choose independent graph representatives by equal scalar action. It can be tested by \(1-AR\) (both scales), \(2-AR\) (first-scale torsion), or the actual two-object intersection above (scaled prime-window torsion). This tests only the stipulated graph-rich domain. It is not a no-go for a deliberate quotient that forgets zero-amplitude factors, for a tensor defined solely on flags, or for an external construction providing an explicit separate graph stabilization. It is not a new H42 closure or a new metric degree.

The [exact replay](../../computations/zero-amplitude-tagged-refinement-test.js) checks all 16 physical words, 256 ordered two-child words, and 48 exact modular (p,n,m) windows with 549,108 coefficient pairs. The Smith identities prove all omitted values without sampling.
