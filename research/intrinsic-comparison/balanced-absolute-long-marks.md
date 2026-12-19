# Balanced absolute marks and the anchored generated defect

Compose the actual [balanced \(d\)-only graph](relative-balanced-half-graph.md)
with the [long-mark repair](unsplit-long-residue-repair.md).
We keep the literal \(d\) at both weights and use the native, embedded
and saturated physical receivers of the [relative change](relative-twisted-monic-order.md).
This is a marked change of source, not a same-ring Frobenius.

Write \(C=I_7/J_5,\ D=I_7/J_4,\ K=J_4/J_5\), with the
appropriately shifted physical ideals in each receiver. Write
\(B=2t\) for the total of an old balanced lift, so for a fixed observed
cut all choices of \(t\) differ by the kernel of multiplication by
\(4(1+w^2)\) on the physical image \(M_h\). Because \(1+w^2\)
is a unit at the two primes, the set of total differences is
\((2M_h)[2]\). In particular, the ambiguity of an absolute tag is its
image \(A_C\) in \(C\), and at a fixed attainable coarse value it
is \(L=\ker(A_C\to D)\). This uses the reduction of the integral
balanced graph, not the extra fresh half choices.

## The images and the fixed-cut clock

At 3, \(2\) is a unit. The global tag images over varying balanced
cuts are all the original shifted absolute and coarse tags (and
conditional tail); at a fixed cut these tags are unique. Neither
statement says the three physical orders have identical full tag
receivers; those are the earlier CP378 comparisons.

At 2 the half condition gives, after removing the baseline
\(V^7=6^2\), the native total ideal \((2,V^5)\).
In the native absolute receiver its balanced image is
\(2\langle1,V,V^2\rangle\); its coarse image is \(2\langle1\rangle\),
and its conditional tail is \(2\langle V,V^2\rangle\).
The three sums describe additive ideal layers, not a claim that the
residue algebra is reduced. In the embedded order the corresponding
exponent lists are
\[
  C_{\rm bal}:[21,23,25],\quad D_{\rm bal}:[21],
  \quad C_{\rm bal}\cap K:[23,25].
\]
All these first appear at depth four. The native-to-embedded map
is an isomorphism on these balanced images, although it is not on
the unrestricted marks: in particular the old native \(V^4\) class
is not balanced.

In saturation, the physical balanced total ideal is \(U^{17}T\),
the two marking ideals are \(U^{24}T,U^{22}T\), and reduction cuts
off exponents at \(7h\). Thus the corresponding exponent lists are
\([17,\ldots,23]\), \([17,\ldots,21]\), \([22,23]\).
At depth three only \([17,\ldots,20]\) in the first two lists
survive. From depth four, embedded-to-saturated absolute transport
hits \([21,23]\) and kills \([25]\); coarse transport hits only
\([21]\) and is injective; conditional-tail transport hits only
\([23]\) and kills \([25]\). These assertions follow by applying
the two monic quotient masks to the actual total images, rather
than cancelling scalars in the finite order.

The fixed-cut ambiguity is stricter than the image. Native and
embedded at 2 have ambiguity only at depth four, where it is all
of the listed balanced layers (absolute/coarse/tail lengths \(3,1,2\)).
For a zero cut, take \(t=V^7,V^8,V^9\) before embedding; all are
killed by 4 at that depth and give the three distinct tags.
In saturation \((2M_h)[2]\) starts at exponent
\(\max(17,7h-7)\), as multiplication by 2 is a unit times \(U^7\).
The resulting absolute ambiguity is \([17,\ldots,20]\) at depth
three, \([21,22,23]\) at depth four, and zero otherwise. At depth
three it maps injectively to the coarse tag, so \(L=0\).
At depth four the coarse ambiguity is \([21]\) and
\(L=[22,23]\). For example \(t=3U^{15}\) has \(4t=0\) at depth
four and its tag at exponent 22 is not obtained from an embedded
balanced lift. In the native/embedded family \(L\) at depth four
has precisely the two embedded layers \([23,25]\).
Transport of \(L\) kills 25, preserves 23 and misses 22.
The source fixed-cut calculation is the same monic computation
on \(M\), where \(4t=0\) requires two more coefficient depths:
the relevant \(V^7,V^8,V^9\) classes therefore vanish from
ambiguity at depths above four.

## A separate generated obstruction survives the balanced anchor

Fix one actual balanced \(E\) lift of the cut. In the locally generated
\(G\), leave all short pairs unchanged, and add independent \(j_i\in J_4\)
to the hidden long words \(a,b,c\) in the \(af,be,cd\) pairs. The
literal \(d\) and its supplied old balanced reference are unchanged.
These are genuine \(G\) sections: in a chart with changed long total
\(B+j_i\), first choose an old chart section of common total \(B+j_i\)
with matching first coordinates. Subtract the pure short second-slot
vector \(j_i(0,1)\) furnished by the two generators of the actual
short correction ideal. This realizes exactly the desired local vector
in the chart's generated algebra. The selected words are changed
in every copy, so the resulting local sections agree on their literal
overlaps. One is not claiming they glue in the old \(E\).

The global generated \(F\) test is the existence of one common
reference modulo \(J_4\) on the short totals and modulo \(J_5\) on
the long totals. Here it is exactly equality of the three
\([j_i]\in K\). Every element of the two-contrast module \(K^2\)
is realized. Thus an additive decoder of the exact obstruction
needs the full \(K^2\) quotient, even with access to the supplied
old balanced tag. A binary yes/no decision need not use that many
labels.

More generally anchor the common coarse \(D\) tag of \(G\) to an
attainable value of the old balanced reference. Individual residuals
\(\kappa_i=[B_i-2t]\in K\) change by a common element of \(L\) as
the old reference changes without changing the observation or coarse
anchor. The exact reference-independent receiver is
\(K^3/\operatorname{diag}L\). The two contrasts remain the \(F\) test: within the relative receiver its \(F\) subgroup is \(\operatorname{diag}K/\operatorname{diag}L\), not generally the zero class.
These individual residuals are CP374's actual short-relative
residues only when the chosen short total agrees with \(2t\)
modulo \(J_5\); without that condition the short reference adds
its own term.

At dyadic depth four, the full embedded \(K\) has layers
\([22,23,25]\), while \(L=[23,25]\); saturated \(K=L=[22,23]\).
The quotient map on the anchored receivers is onto with lengths
\(7\to4\), kernel length three. Two lost contrasts come from 25,
and the additional kernel is represented by the common 22
direction, newly an allowable saturated reference change.
Above depth four \(L=0\) in both receivers; the kernel then consists
of the three 25 directions, with no reference ambiguity argument.
The explicit hidden long correction \(6V^9\mapsto U^{25}\)
to the old zero cut gives \(G\) but not \(F\) in the embedded
order and becomes \(F\) after saturation. No assertion here
identifies this whole anchored family with the smaller
subalgebra generated only by balanced lifts.

## Independent absolute and relative information in the smaller algebra

For clarity, now generate an algebra **only** by balanced lifts.
Write \(s=x_4,\ e=1+w^2\), so \(x_5=4et-w^2s\). The observed
obstruction is \(\varpi=w^2x_4+x_5\bmod4eM\). On a product
of \(n\ge2\) balanced rows it is
\((w^2+(-w^2)^n)\prod s_i\bmod4eM\). Every term containing
a half parameter in the long product is already in \(4eM\).
The three long totals of nonlinear products have absolute tag
zero, as they belong to \(J_5\); the touched short relative
tag is therefore the negative of its short total class.
Products on untouched short pairs also have zero relative
class (\(2\prod t_i\in2I_{10}\subset J_5\)).
These are actual products of global balanced sections.

At 2 the touched short mixed terms with a half parameter are in
\(2MI_4\subset J_5\), in the native mask
\(M=(4,2V^5)\) and in its embedded and saturated counterparts.
Products of degree at least three have zero relative class and
zero \(\varpi\) (\(w^2 I_{12}\subset4M\)).
In degree two the possibly nonzero class is \(-2s_1s_2\),
and \(\varpi=w^2 e s_1s_2\bmod4eM\) detects its relevant
lanes: \(V^8,V^9\) become \(V^{10},V^{11}\) natively;
embedded \(U^{16},U^{18}\) become \(U^{20},U^{22}\);
saturated \(U^{16}\) becomes \(U^{20}\).
The monic cutoffs show detection whenever the relative class lives.
Thus this smaller algebra has a visible relative tag at 2.
In contrast every balanced absolute layer can be hidden on the
*zero* observed cut, even beyond the transient balanced-lift
ambiguity. In the native order take three \(t=0\) factors
with product of their short first entries \(V^{12}c\).
Subtract a balanced row matching the product's two observed
values, with \(t_c=V^{14}(1-V^2)c/4=324(1-V^2)c\)
in \(M\), retaining the actual common half. Its remaining absolute
classes are generated by the normalized \(-18(1-V^2)c\),
which span \(2\langle1,V,V^2\rangle\); this transports to the
embedded layers. In saturation use two \(t=0\) factors with
short first product \(U^{20}c\); the matching balanced subtraction
has \(t_c=U^{24}c/4\in M\), and the hidden absolute images
span \(U^{17}T/U^{24}T\) with the actual depth cutoff.

At 3, \(4\) is a unit. The absolute tag is determined by the
observations as the class of \((w^2x_4+x_5)/(2e)\); nonlinear
products contribute zero to this class since their observed
numerator is in \(I_{10}=J_5\). But the full short-relative
\(K\) can be hidden. Take four times the \(t=0,s=w^4\) square
and subtract an old balanced row with \(s_c=4w^8,t_c=w^{10}\).
The observed pair vanishes while the relative class is
\(-8w^8\bmod J_5\); coefficient variation spans \(K\).
Hence on this specified smaller algebra the faithful extra class
is absolute at 2 and relative at 3. This does not conflate its
smaller visible data with the larger \(K^2\) obstruction in \(G\).

[Exact reproduction](../../computations/check_cp382.py) checks selected scalar, monic and shear identities. It does not simulate the Fontaine ring.
