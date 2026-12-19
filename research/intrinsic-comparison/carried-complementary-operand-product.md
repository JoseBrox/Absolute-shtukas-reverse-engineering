# A product read from complementary cuts of its two operands

Use the [actual carried short arrow](typed-three-way-transport-cycle.md)
\(\texttt{0132}\to\texttt{0312}\), whose short pair is \(be\) and whose
left and right long pairs are \(cd,af\), respectively. The carried
site-\(2\) positive cut sees \(e\) on the short pair; the untransported
site-\(3\) positive cut sees \(b\). Read the first operand only on \(e\)
and the second only on \(b\) on this pair. On each operand separately,
retain the three absolute tags \(X,\ell,r\) through independent caps
\(n_X,n_\ell,n_r\). In particular a short absolute tag \(X\) is **supplied**
here, not inferred from the singleton. Additional literal values on
either of the long pairs do not change the result if they come from
the same one-bit mask: each mask leaves one endpoint of each long pair
free, which can be filled from its prescribed total. We do not allow
a second mask retaining both endpoints of a long pair as extra data.

Use the actual nonunital wordwise product of the
[marked slot algebra](unsplit-long-residue-repair.md). Let \(R\) denote
the old, shifted embedded, or genuinely saturated order,
\(I_k=w^kR\), \(J_4=2I_8+I_{11}\), \(J_5=2I_{10}+I_{12}\), with
\(w=U\) in the old order and \(w=V\mapsto U^p\) for the shifted
comparison. Set \(C=I_7/J_5,\ D=I_7/J_4,\ K=J_4/J_5\).
A physical cap \(N\) retains exponents strictly less than \(N\);
\(F_N\) is the corresponding physical tail intersected with the
declared ring. All finite ideal images below are taken on this same
integral source and at the indicated cutoff. Native coefficient
depths, when used, are stated separately.

## The exact fixed-input problem

Write the short operands in order \((b,e)\) as
\[
             (T-a,a),\qquad (b_0,S-b_0).
\]
Here \(a,b_0\in I_4\) are the independently observed singleton values
and \(T,S\in I_7\) are whole physical totals. Their product has total
\[
                 P=aS+b_0T-2ab_0.
\]
Every long product total lies in \(J_5\) and every short product total
lies in \(J_4\), for operands in either old \(G\) or old \(F\).
The true product-relative tag is thus \(-[P]\in K\). We do not claim
that this determines both literal product words.

For an operand with compatible rectangular tags, put
\(M=\max(n_X,n_\ell,n_r)\). With the given absolute observations, the
possible changes of its whole short total form exactly
\[
  J_5+(J_4\cap F_{n_X})+(I_7\cap F_M).
\]
Indeed the common coarse class must change in \(F_MD\).
Lift this part to \(I_7\cap F_M\) and subtract it diagonally;
the remaining change is in \(J_4\) and invisible in the short
absolute observation. Conversely a diagonal change at \(M\), a
short-only \(J_4\cap F_{n_X}\) change, or a short-only \(J_5\)
change is realized on the original physical words, respecting
even the equality of long tags in \(F\). Fix the retained first
word of each observed pair and fill its complementary endpoint.
Since \(I_4J_4\subset J_5\), only \(I_7\cap F_M\) can affect the
product tag. This eliminates the two other terms *for this
product*, not for an absolute input tag.

Let \(G_a=I_4\cap F_{n_e},\ G_b=I_4\cap F_{n_b}\) for the two
singleton caps. Let \(H_A=I_7\cap F_{M_A}\) and \(H_B=I_7\cap F_{M_B}\)
for the first and second operand's effective tag caps. Choose any
actual lifts of the two inputs. At the independently prescribed
product cap \(N\), the exact possible changes of the product
**total class** are the union over \(\alpha\in G_a,\ \beta\in G_b\)
of the following translates in \(K_N\):
\[
 (S-2b_0)\alpha+(T-2a)\beta-2\alpha\beta
                  +(a+\alpha)H_B+(b_0+\beta)H_A .
\]
Here \(K_N\) is the physical image of \(K\), and all terms are
read modulo \(J_5+F_N\) in \(I_7\). Negate this set for relative
tags. The formula is obtained by independently changing
\(a,b_0,T,S\) by \(\alpha,\beta,h_A,h_B\); every combination of
these changes has a genuine lift. In particular it need not be
an additive subgroup.

The fixed inputs determine the output tag if and only if all
seven images vanish:
\[
 aH_B,\quad b_0H_A,\quad (S-2b_0)G_a,\quad
 (T-2a)G_b,\quad G_aH_B,\quad G_bH_A,\quad 2G_aG_b.
\]
Necessity for the first four follows by making one change at a
time. For each of the last three, compare the simultaneous
perturbation with the two one-at-a-time perturbations. Sufficiency
follows by expansion. This criterion does not depend on the
chosen lifts. It applies to each chosen compatible input fibre
in \(G\) or \(F\); if the same data lift in both, their output
sets coincide. It does not assert that every \(G\) input
rectangle lifts in \(F\).

## Uniform recovery and exact finite clocks

The exact universal span of tag changes, over all admissible
input fibres at the prescribed caps, is the image in \(K_N\) of
\[
    \mathcal E=(I_7+2I_4)(G_a+G_b)+I_4(H_A+H_B).
\]
The product expansion gives the inclusion. For the reverse
inclusion, change a hidden singleton on a signed short pair
and multiply by an opposite signed short row or an old
common total to obtain \(2I_4G\) or \(I_7G\). For \(I_4H\),
change a hidden whole common total and multiply by a signed
row with the opposite singleton retained. In each witness the
specified input observations agree, and all factors can be taken
in old \(E\) (the original common-total sections), hence in \(F\).
These are differences of actual single products; equality of
the **span** does not say that one fibre realizes the span.
Consequently \(K_N/\operatorname{im}\mathcal E\) is the maximal
universal additive output read. The full tag is uniformly
determined exactly when this image is zero. When it is zero,
one can compute using any genuine lifts of the two input
observations.

For the phase calculation let \(s=1\) in the old order and \(s=p\)
in the shifted orders. The supports of \(I_k\) are \(sk+\mathbb
N\) in the old and saturated orders, and \(sk+\langle s,7\rangle\)
in the embedded order. Multiplication by \(2\) adds \(v=7\) at
\(2\) and \(v=0\) at \(3\). For a surviving exponent \(e\) of
\(K\), the last potentially hidden singleton exponent is
\[
 \max\{x:\ x\in\operatorname{supp} I_4,\ 
        e-x\in \operatorname{supp} I_7
         \ \text{or}\ e-x-v\in\operatorname{supp} I_4\}.
\]
The last potentially hidden coarse exponent is
\(\max\{x:\ x\in\operatorname{supp}I_7,\ 
e-x\in\operatorname{supp}I_4\}\) when this set is nonempty.
Products of the two relevant monic terms have unit leading
coefficient after the stated valuation of \(2\); the paired
observations do not permit cancellation of these independent
witnesses. Thus one plus each maximum gives the requisite
cutoff on **both** corresponding inputs. The supports of the
monic ideals and their products can be read one coefficient
basis row at a time; the displayed exponents are filtration
layers, not a split of a higher \(p\)-power coefficient module.

| Order, prime | Output exponent \(e\) | Both singleton caps at least | Both tag maxima at least |
| --- | ---: | ---: | ---: |
| Old, 2 | 11 | 5 | 8 |
| Embedded, 2 | 22, 23, 25 | 9, 9, 11 | 15, –, – |
| Saturated, 2 | 22, 23 | 9, 10 | 15, 16 |
| Old, 3 | 8, 9 | 5, 6 | –, – |
| Embedded, 3 | 24, 27, 31, 34, 38, 41 | 13, 16, 20, 23, 27, 30 | –, –, –, –, –, – |
| Saturated, 3 | 24, 25, 26, 27, 28, 29 | 13, 14, 15, 16, 17, 18 | –, –, –, –, –, – |

A dash means no constraint from that observation; a row matters
only if the output cap is greater than its exponent. At three
there is no dependence on any coarse anchor once the singleton
requirements are met: \(I_4I_7=I_{11}\subset J_5\) as \(2\) is a
unit. Conversely at old two an operand may hide \(T=U^7\) in all
its tag requests through cap 7 and still show its singleton
\(a=0\) exactly. Multiply by a signed row with \(b_0=U^4\).
The resulting tag at cap 12 differs from zero. Raising just
the **independent right** long tag cap to 8, on that operand,
supplies the missing coarse layer without raising the other
two tag caps. The same witness at shifted two uses \(T=w^7\)
at exponent 14. In the actual saturated shifted comparison,
\(a=U^9\) against \(S=U^{14}\), or \(T=U^{15}\) against known
\(b_0=U^8\), are additional witnesses for the changed clock of
the *surviving* exponent 23. Neither hidden input is in the
corresponding embedded ideal. Saturation is therefore not
merely deleting rows of the embedded certainty table.

For **native** depths on the shifted source \(V^7=6^p\), use its
monic basis \(1,V,\ldots,V^6\). A stable embedded support
exponent has unique expression \(e=pj+7d\), \(0\le j<7\);
then it stands for the native coefficient level \(p^dV^j\)
up to a unit. The same tests with maxima of \(d+1\), instead
of physical phase plus one, give the following depths. All
input observations are now by native coefficient reduction,
not by an inherited physical cap.

| Prime | Exponents labelling the native lanes | Native output depth | Both native singleton depths | Both native tag-depth maxima |
| --- | --- | --- | --- | --- |
| 2 | 22, 23, 25 | 3, 4, 4 | 1, 1, 1 | 3, –, – |
| 3 | 24, 27, 31, 34, 38, 41 | 4, 4, 5, 5, 6, 6 | 1, 1, 2, 2, 3, 3 | –, –, –, –, –, – |

For example \(9V^5\) in a hidden signed short operand
against an opposite signed \(V^4\) creates \(2\cdot9V^9\)
(up to sign) in the highest embedded triadic tag. Source
cap 29 hides the former and product cap 42 detects the
latter. One may use any nonzero residue coefficient, including
the nilpotent \(\zeta_3-1\) in \(O/3\). The source ceiling 30
here refers to the **unscaled product of source operands**
where the hidden operand already has coefficient 9. It is
not the [different input clock](all-digit-native-mark-sparsity.md)
for multiplying ordinary operands and scaling the answer by 9.

## A finite fibre which is not an additive coset

In the shifted embedded dyadic order let both singleton caps
be \(8\), put \(T=0,\ S=w^7\), and keep all three input tags of
each operand fixed at these common totals. Use actual \(E\)
factors with arbitrary short entries \(a=w^4\alpha,\ b_0=w^4\beta\).
The retained singleton values are zero for that cap. Let
\(A=O/2\simeq\mathbb F_{16}\times\mathbb F_{16}\);
denote their leading coefficient entries at \(1,w\) by
\(\alpha_0,\alpha_1,\beta_0,\beta_1\) in \(A\). At output cap
\(24\) the relative coordinates at exponents \(22,23\), in the
units \(w^{11},2w^8\), are
\[
       (\alpha_0,\ \alpha_0\beta_0).
\]
(The common signs are immaterial in these residue lanes.)
The image is exactly \(\{(c,d):d\in cA\}\), with \(241^2\)
elements; it is not additively closed. No higher invisible
tag lift creates extra values: at these caps a whole-total
perturbation changing the product cannot begin above the
prescribed full coarse classes. At output cap 26 there is
also the embedded exponent \(25\), with coordinate
\(\alpha_0\beta_1+\alpha_1\beta_0\) in the unit \(2w^9\).
It is freely variable for each feasible pair \((c,d)\),
using \(\beta_1\) wherever \(c\ne0\) and choosing
\(\beta_0\ne0\) wherever \(c=0\), separately on the two
coefficient factors. This is a fixed observation fibre of
actual single products, not a classification of arbitrary
single-product outputs on the full union.

Finally, on these products the true three signed comparisons
are \((- [P],0,-[P])\); the synchronized literal frozen-left
observer reports \((0,[P],-[P])\). For comparisons of one
operand before multiplication the previously established
additive cycle must not be used as a product rule. For the
product, the true-only read at comparison caps \(a,b,c\)
uses tag cap \(\max(a,c)\), the frozen-only read uses \(\max(b,c)\),
and their joint read uses \(\max(a,b,c)\). Mixing just one
frozen comparison has the existing signed defect \(\pm[P]\)
through the common retained cap. These statements keep the
ordered right reference and do not involve the separately
normalized fixed-word swap.

[Exact controls](../../computations/check_carried_complementary_operand_product.py)
verify the actual masks, the monic and native clocks, and the
fixed-fibre calculations.

[Independent coefficient-slot replay](../../computations/check_complementary_product_monic_lanes.py) verifies the distinction between native and inherited depth without identifying the two filtrations.
