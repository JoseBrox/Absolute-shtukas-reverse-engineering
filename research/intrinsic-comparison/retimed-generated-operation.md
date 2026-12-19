# The slot product on the independently retimed generated cut

Use the literal five-word union **def** with **abd** from the
[generated retiming master](generated-retiming-master.md). At each weight
the full pairs are \(af,be\), and the \(cd\) pair contributes only \(d\).
Work in the actual nonunital \(F\) of
[CP373](slot-product-and-marked-pasting.md) and its
[CP374](unsplit-long-residue-repair.md) relative short tags. The operation
is ordinary wordwise multiplication of physical values. It is not a
multiplication on unspecified normalized representatives.

Write \(w=U\) in the old order and \(w=V\mapsto U^p\) in the changed
source, \(I_k=w^kR\), \(J_k=2I_{2k}+I_{k+7}\). Submodules and quotients
are taken in the actual finite physical images after the named cutoff.
For the embedded order this is the inherited \(U\)-cutoff, not plain
native coefficient reduction at the same numerical depth.

## Products, their span, and the retimed algebra

On a full pair write the two inputs as \((x,B-x)\), \((y,C-y)\).
Its product has first value \(xy\) and second-minus-first value
\(-By-Cx+BC\). Hence for \(k=4,5\) the **linear span** of products
in that full pair is
\[
  Q_k=\{(u,u+v):u\in I_{2k},\ v\in I_{k+7}\}.
\]
It occurs independently on the two full pairs; the visible singleton
has span \(I_{2k}\) independently as well. This is an equality on
the actual generated cut: a signed row supported on the chosen pair
squared gives \(w^{2k}(1,1)\); multiplying that row by an old common
overflow supported on the second slots gives
\(-w^{k+7}(0,1)\) on that pair alone. Both factors are in \(E\).
For a singleton use the signed row of its actual pair before dropping
the unseen word. Thus \(E\)-products and \(F\)-products have the same
quadratic span on this cut. For each degree \(n\ge2\) the corresponding
pair span is \(I_{nk}(1,(-1)^n)+I_{(n-1)k+7}(0,1)\): take \(n\)
signed factors, or replace one by the common overflow; expansion
with all input totals in \(I_7\) proves the opposite inclusion.

Let \(\sigma=w^a,\lambda=w^b\) be the short and long retimings.
Retiming an old product gives the pair carriers \(\sigma Q_4,\lambda Q_5\).
Multiplying two actually retimed sections gives
\(\sigma^2 Q_4,\lambda^2 Q_5\) as its span. These are distinct
constructions even when their reductions happen to agree. Equivalently
in degree \(n\), the actual product intertwines the retiming with
**\(n\) times the label shift**, not the same label shift. The product
of already retimed \(F\) sections still belongs to the retimed \(F\)
carrier: undo one typed factor and its pair totals already lie in their
own \(J_k\). Thus generating from retimed \(F\) adds nothing.
All these statements are about the named ideals at the declared output
caps. For example inputs typed at \(N+sa\) have a well-defined squared
short product at \(N+2sa\), since a discarded input term is
multiplied by a member of \(w^a I_4\); the long analogue is identical.

## Regenerating from retimed old sections is different

Start just with the retimed old \(E\). In its generated algebra the pair
totals have a common old reference scaled by \(\sigma,\lambda\);
the two additive correction ideals are now
\(\sigma^2 J_4,\lambda^2 J_5\). Indeed the quadratic pair generators above,
after subtracting their signed linear first values, give these exact
corrections. They are independent on the exposed pairs, and the
higher products add nothing. In contrast, retiming \(F\) has corrections
\(\sigma J_4,\lambda J_5\).

With translated caps corresponding to a common source cutoff \(N\),
remove the typed factors by their inverse-on-image bijections. The
quotient of retimed \(F\) by this regenerated algebra, **as additive
modules**, is exactly
\[
 \frac{J_4}{\sigma J_4}\ \oplus\
 \frac{J_5}{\lambda J_5}\ \oplus\
 \frac{J_4}{\sigma J_4+\lambda J_5},
\]
using the source physical images. Indeed the four exposed corrections
are in \(J_4^2\oplus J_5^2\); one modds out the two scaled ideals and
the common diagonal \(J_5\) from changing the reference. Taking the
contrast within each weight leaves one short and one long correction.
Their difference identifies the remaining quotient with the third term.

For a **fixed common physical output cap** the two inverse images
instead have cutoffs \(N_s,N_l\). The first two terms use the respective
\(J_4,J_5\) images there. In the third term take \(A_s\), the \(J_4\)
image at \(N_s\), and divide by \(\sigma A_s\) plus the image at \(N_s\)
of \(\lambda J_5+(J_4\cap F_{N_l})\). To see the extra term, lift the
long diagonal read by a member of \(J_5\); the remaining common reference
is invisible on the long side but can be a short \(J_4\)-correction.
Monic intersection lifting gives precisely \(J_4\cap F_{N_l}\), not
\(J_5\cap F_{N_l}\). For example at old prime 3 take common physical
cutoff 10 and shifts \(a=1,b=2\). The inverse cutoffs are 9 and 8.
A common old total \(U^8\) already gives short total \(U^9\) on both
full pairs while its long total \(U^{10}\) is invisible. This kills the
common short correction, but not the short contrast. Thus unshifted
coefficient cutoffs cannot simply be substituted.

For one tick on short only, the translated quotient is two copies of
\(J_4/(wJ_4)\); for one tick on long only it is \(J_5/(wJ_5)\).
Their physical exponents per copy, clipped at \(N\), are:

| Order and prime | Short-only copy | Long-only |
| --- | --- | --- |
| Old, 2 | 11 | 12 |
| Old, 3 | 8 | 10 |
| Shifted embedded, 2 | 22, 23 | 24, 27 |
| Shifted saturated, 2 | 22, 23 | 24, 25 |
| Shifted embedded, 3 | 24, 31, 38 | 30, 37, 44 |
| Shifted saturated, 3 | 24, 25, 26 | 30, 31, 32 |

## Absolute tags commute; relative tags give a sharp defect

The absolute tag of any product is zero, because its long total is in
\(J_5\); the coarse tag is likewise zero. If \(t\) is the old short
product total, retiming its carried relative tag gives \(-[\sigma t]\).
Recomputing the relative tag after the retimed inputs are multiplied
gives \(-[\sigma^2t]\). Thus subtraction gives
\([\sigma(1-\sigma)t]\). The total \(t\) ranges over \(J_4\) on each
full short pair independently in the linear product span. If \(a>0\),
\(1-\sigma\) is a unit at 2 or 3, so the exact relative defect image
is two independent copies of
\[
                     \operatorname{im}(\sigma J_4\longrightarrow J_4/J_5).
\]
If \(a=0\) the relative defect is zero, even when the long rail retimes.
In degree at least three every short product total is itself in \(J_5\);
the nonzero relative defects here are quadratic. Nothing in this
comparison identifies the separately carried tags as in the collapsed
receiver.

At one short tick the nonzero old triadic layer is \(U^9\). An actual
single product detecting it is the square of the old signed short
\(be\) row \(U^4(e-b)\) (chart 0312, \(e\) in slot 10). Its
\(2U^8\) total gives \(2U^9\) retime-after; multiplying the two retimed
inputs gives \(2U^{10}\), zero in the long mark. The first cutoff is
\(N=10\) if both product tags are read at that common physical cutoff.
The same signed square over the shifted dyadic source gives \(2V^9\)
(up to a unit \(U^{25}\)); it is visible from cutoff 26 in the embedded
mark, but not after saturation. Over the shifted triadic source the
stable defect layers are \(27,34,41\) embedded and \(27,28,29\) saturated,
with only 27 carried by the embedding into saturation. These are the
translated short tag layers, not a phase-dependent failure of absolute
mark multiplication.

## Input precision and output precision are different

At source cutoff \(N\) put \(G_k=I_k\cap F_N\) and
\(G_7=I_7\cap F_N\). The exact span of ambiguities of a
product pair total on weight \(k\) is
\[
 E_{k,N}=2I_kG_k+I_7G_k+I_kG_7.
\]
Expanding a product after an invisible perturbation gives the
inclusion, with \(I_7G_7\) redundant. For equality use a
signed invisible pair against an arbitrary signed pair to get
\(2I_kG_k\), then its product against a common total to get
\(I_7G_k\). An invisible common total paired with a signed
input gives \(I_kG_7\). The local witnesses use actual old
global sections: signed support is allowed on one pair and
the common total can be entered in the second coordinate of
every pair. Thus the product-relative tag retimed by \(w^r\)
at output cutoff \(n\) is independent of the source lift iff the
image of \(w^rE_{4,N}\) in \(I_7/(J_5+F_n)\) vanishes.
In general quotienting by this image removes exactly the
universal ambiguity.

This precision is not the first cutoff where the tag is visible.
For one short tick in the shifted embedded dyadic order the
output tag \(U^{25}\) is already determined by source cutoff nine.
By contrast the raw retimed product coordinates are guaranteed
only through cutoff 19 in that example. The embedded triadic
tag layers \(27,34,41\) are respectively determined at source
cutoffs \(13,20,27\); saturation instead has layers \(27,28,29\)
determined at \(13,14,15\). These follow by clipping the actual
monic ideals and do not supply a higher physical master.

## The span is not the set of single products

There is a concrete obstruction at the old prime 3. In the output take
the two short full pairs \(af,be\) to be
\((w^8,w^8)\) and \((\epsilon w^8,\epsilon w^8)\), and long \(af\) to
be \((0,w^{12})\); all other visible entries are zero. Here
\(\epsilon=\zeta_5-1\) is nonsquare in the coefficient residue
\(\mathbb F_{81}\): its norm to \(\mathbb F_3\) is
\(\Phi_5(1)=5\equiv2\). The three components are respectively actual
signed products on short \(af\), on short \(be\) with one factor
multiplied by \(\epsilon\), and the negative of long \(af\)'s signed
row times the old common overflow. So the output lies in the span.

For a single \(F\)-product let \(B,C\) now denote its factors' residues
of the totals divided integrally by \(w^7\). They are common over the
pairs because \(J_4/w^7\) vanishes in the residue field. If the two
first entries are \(w^k X,w^k Y\), the normalized product first value
has residue \(u=XY\); the normalized second-minus-first coefficient
at \(w^{k+7}\) has residue \(d=-BY-CX\). Both short pairs have
\(u\ne0,d=0\). The long \(af\) has \(d=1\), excluding \(B=C=0\);
the short equations force \(B,C\) both nonzero. Then
\(X^2=-(B/C)u\) on both short pairs, contrary to the nonsquare ratio.
This uses actual full pairs of the named union with independently
verified \(d\), not the hidden \(c\). It persists at every old
cutoff \(N>12\), and at shifted triadic inherited cutoffs \(N>36\)
for the corresponding \(w\)-row. The residue argument uses lifts,
not division in a finite quotient.

[Exact controls](../../computations/check_retimed_generated_operation.py)
verify the named pairs, monic gap and relative-tag clocks, and the
residue-field single-product obstruction. No metric, unital closure,
or Frobenius assertion is used.
