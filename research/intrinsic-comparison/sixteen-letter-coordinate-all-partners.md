# All signed partner comparisons on the original coordinate components

On the three coordinate rows of the [original sixteen-letter calibration](sixteen-letter-balanced-product.md), fix a physical four-bit frame with independent labels \(1,2,4,8\). There is **one** integral marked retraction \(q_i\) for each head \(i\), and all four commute. For each of the seven other partner labels \(p\) having positive \(i\)-th bit, \(q_i\) restricts to an integral isomorphism \(A_p\to A_i\). It preserves every carried cut at a label in \(K_i\), the nonzero forms with zero \(i\)-th bit. The same operators work for different choices of partner; a retraction is not replaced when a partner is changed. No original mark, multiplicity or positive weight changes.

## The row associated to pairs of labels

Use the sparse sign, dual to the decoration mask \(32764\). Its basis is indexed by the 105 unordered pairs of distinct nonzero labels, each appearing with equal multiplicity in the original orbit. Let \(V\) be free on \(e_\ell\) for the fifteen labels. Identify the row with \(\Lambda^2V\) and its mark \(A_\ell\) with \(e_\ell\wedge V\). If \(\alpha_i\) extracts the \(i\)-th bit, define \(r_i(e_\ell)=\alpha_i(\ell)e_i\). These retractions commute, with \(r_i r_j=0\) for distinct heads. Put
\[
 q_i=1-\Lambda^2(1-r_i).
\]
Its image is \(e_i\wedge V\). For any carried label \(\ell\), \(r_i(e_\ell)=0\), so the formula preserves \(e_\ell\wedge V\). It gives commuting retractions by functoriality. If \(\alpha_i(p)=1\), then both \(e_i\) and \(e_p\) generate complements to \(\ker r_i\); hence \(e_i\wedge V\) and \(e_p\wedge V\) are both integral complements to \(\Lambda^2\ker r_i\). The restriction from the partner is therefore a unit.

## The row associated to triangles of labels

Use the sparse sign, dual to mask \(32760\). Let \(e_L\) be the basis indexed by the 35 two-dimensional binary subspaces \(L\) of the physical label space. The marked sublattice \(A_\ell\) is spanned by the \(e_L\) with \(\ell\in L\). Define \(q_i(e_L)=0\) if \(L\subset K_i\cup\{0\}\); otherwise set
\[
  q_i(e_L)=e_{\langle i,k\rangle},\qquad \{0,k\}=L\cap (K_i\cup\{0\}).
\]
It fixes the basis vectors of \(A_i\). If a nonzero carried label lies in \(L\) and the image is nonzero, that label is exactly \(k\), so the map preserves its mark. For any partner \(p\) outside \(K_i\), this formula bijects the seven planes containing \(p\) with the seven planes containing \(i\), using their common line in \(K_i\). For commutation, restrict the two head-bit functionals to \(L\). If either is zero, or the two are equal, both compositions give zero. If they are independent, both compositions give \(e_{\langle i,j\rangle}\). Thus the maps commute in each case.

## The original integral coordinate rows

The constant coordinate template is immediate. The actual annihilator dual of each retraction is \(1-q_i^*\). Both literal partner and head sublattices are integral complements to \(\ker q_i\), so the annihilator complements give a unit restriction on the actual dual partners. Commutation and each carried condition also dualize. The physical linear orbit has 20,160 elements, hence generates 192 copies of each pair and 576 copies of each triangle in each sign, before the common rank normalization. The construction uses exactly those original repetitions.

The [exact replay](sixteen-letter-coordinate-all-partners.js) checks all four idempotencies, all six commutators, the declared images, and all actual carried marks. It checks all 56 partner determinants on each nonconstant template, counting both signs. The partner ranks on the sparse pair and triangle rows are respectively 14 and 7, and on their duals they are 91 and 28.

This solves the simultaneous signed comparisons for these three coordinate templates, including two reciprocal pairs sharing a head. It does not construct analogous operators for the other five original templates or prove the full signed sixteen-letter comparison.
