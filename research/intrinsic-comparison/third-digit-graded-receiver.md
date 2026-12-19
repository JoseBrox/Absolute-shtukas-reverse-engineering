# The third Witt digit on the actual short and long marks

Use the full short pairs \(af,be\), their separate long partners, and the
single visible \(d\) at each width on the [CP389 literal union](retimed-generated-operation.md).
The [CP374 relative tag](unsplit-long-residue-repair.md) is the
actual long reference modulo \(J_5\) minus the short pair total there.
Write \(I_i=w^iR,\ J_4=2I_8+I_{11},\ J_5=2I_{10}+I_{12}\), and
\(K=J_4/J_5\), all in the indicated carrier. On the old monic order
\(w=U\); on the changed source \(w=V\) and its actual embedded
image has \(w=U^p\). We use the [CP378 ring map](relative-twisted-monic-order.md)
with its actual coefficient automorphism, not an ordinary Frobenius
lift. The saturated comparison extends these ideals to the ambient
\(U\)-order. A physical cap \(N\) retains exponents strictly less than
\(N\); abstract reduction of the changed source modulo \(p^h\) is
recorded separately. No finite division by a nonunit is used.

## Universal formulas and the actual tags

Index digits \(0,1,2\), and put \(W_p(u,v)=((u+v)^p-u^p-v^p)/p\)
as an integer polynomial. The third ghost is
\(G(x)=x_0^{p^2}+p x_1^p+p^2 x_2\). For sums set
\[
 s_0=x_0+y_0,\quad s_1=x_1+y_1-W_p(x_0,y_0),\qquad
 s_2=x_2+y_2-\Gamma,
\]
where
\[
 p^2\Gamma=s_0^{p^2}-x_0^{p^2}-y_0^{p^2}
                      +p(s_1^p-x_1^p-y_1^p).
\]
Indeed \(s_0^{p^2}\equiv(x_0^p+y_0^p)^p\bmod p^2\) by the binomial
formula, and \(W_p(x_0^p,y_0^p)\equiv W_p(x_0,y_0)^p\bmod p\).
These congruences cancel the numerator modulo \(p^2\) coefficientwise.
After separating \(W_p(x_1,y_1)\) the remaining ordinary degree is at
least \(\min(p^2,2p-1)\ge3\). Consequently the new carry has short
total congruent to that of \(W_p(x_1,y_1)\) modulo \(J_5\) and its
long total lies in \(J_5\). This leaves the dyadic quadratic relative
tag, but no triadic additive tag. The pass-through \(x_2+y_2\)
retains its own old linear tags.

For products use \(m_0=x_0y_0,\ m_1=x_0^p y_1+y_0^p x_1+px_1y_1\).
Then
\[
\begin{split}
 m_2={}&p^2 x_2y_2+x_0^{p^2}y_2+y_0^{p^2}x_2
                   +p x_1^p y_2+p y_1^p x_2+H,\\
 H={}&x_1^p y_1^p+
       \frac{(x_0^p y_1)^p+(y_0^p x_1)^p-m_1^p}{p}.
\end{split}
\]
The displayed quotient in \(H\) is integral by the binomial
formula; its ordinary degree is at least \(2p\).
Every term other than \(p^2x_2y_2\) has at least three input factors,
so its short *words* are in \(I_{12}\subset J_5\). The precise
short relative product tag is therefore \(-p^2[2u+v]\), where
\((u,u+v)\) is the slot product on the digit-two pair:
\(u\in I_8,\ v\in I_{11}\). Long and coarse product tags are zero.
The span of these short products is the actual CP389 span,
independently on the two full pairs. Each polynomial commutes
with the actual changed-source map and with reduction at its
corresponding physical cut. None defines a global Witt carrier
for unrelated marks or a same-ring Frobenius on the old order.

## Dyadic third additive numerator

Here
\(\Gamma=x_1y_1-(x_1+y_1)x_0y_0+x_0y_0(x_0+y_0)^2\).
The latter two terms have short words in \(I_{12}\) and total
in \(I_{15}\): the leading cubic terms on a signed pair have
opposite signs, and inserting a common total in \(I_7\) gives the
first possible total in \(I_{15}\). The quartic word already lies
in \(I_{16}\). Thus the extra terms do not interfere with the needed
early short-word probes or the short sum probes in the table.
We read the *assembled* \(4\Gamma\), excluding the separately
known linear third-digit contribution.

For the quadratic CP389 span \((u,u+v)\) at carry-output shift \(r\),
\(u\in w^rI_8,\ v\in w^rI_{11}\). The two words of the numerator
detect \(u,v\) to cap \(M-14\). If given only their sum, one gets
\(2u+v\) to that cap. The exact universal blind tag submodules are
therefore the images in \(K\) of
\[
 2(w^r I_8\cap F_{M-14})+(w^r I_{11}\cap F_{M-14}),
 \qquad
 w^rJ_4\cap F_{M-14},
\]
respectively. These are exact on the quadratic span, with witnesses
using \(x_0=y_0=0\). They are not statements about knowing separate
ghost summands or about every nonlinear fiber. The first caps are:

| Order | Tag exponent | Two words of \(4\Gamma\) | Sum only | Actual digit-one input words |
| --- | ---: | ---: | ---: | ---: |
| Old | 11 | 26 | 26 | 8 |
| Shifted embedded | 22 | 37 | 37 | 15 |
| Shifted embedded | 23 | 31 | 38 | 9 |
| Shifted embedded | 25 | 33 | 40 | 11 |
| Shifted saturated | 22 | 37 | 37 | 15 |
| Shifted saturated | 23 | 38 | 38 | 16 |

The table is at output shift zero; carrying the already formed
output one short \(w\)-tick retains only embedded exponent 25,
with caps 33 and 40. Adding the two actual shifted inputs in
their Witt grade does not produce this carried comparison:
digit two has budget \(p^2\) times the digit-zero budget, so a
positive short input budget shifts the carry out of the fixed
mark. Likewise simultaneous translation of the mark ideal changes
the question and need not kill an old tag.

For the last column the actual CP389 input uncertainty is
\(2I_4G_4+I_7G_4+I_4G_7\), \(G_j=I_j\cap F_N\), before reading
the tag. This differs from numerator uncertainty. In particular
the genuine short product \((0,-V^{11})\) is obtained from a
signed short \(be\) row and a common total \(V^7\). Its assembled
numerator is visible in the native shifted order modulo \(2^5\):
\(4V^{11}=4\cdot36 V^4\) has coefficient order four. The embedded
\(4U^{22}=4\cdot6^3 U\) vanishes at the same numerical depth and
first appears at depth six. This uses exactly the old common
short/long reference on the input supplying the common total.

## Triadic third product: two exact residual layers

For \(p=3\) the stable shifted embedded \(9K\) has exponents
\(38,41\); the old and saturated \(9K\) vanish. At two all
\(4K\) vanish. At three the \(9v\) term dies in \(J_5\), and
in the embedded order the two nonzero tag lanes are read by
\[
 (a_0,a_1),(b_0,b_1)\longmapsto
           2(a_0 b_0,\ a_0 b_1+a_1 b_0)
\]
up to the relative-tag minus sign, in the basis \(9V^8,9V^9\).
Here \(x_2=w^4 a\), \(y_2=w^4 b\), and the coefficients are
reduced modulo three. Contributions from higher coefficients
or a common long reference vanish in these two lanes. The
first output caps are 39 and 42. A signed \(be\) short row
\(V^4(e-b)\) in both digit-two factors realizes \(18V^8\);
replacing one by \(V^5(e-b)\) realizes \(18V^9\). The unused
digits and all totals can be zero, so these are actual old
marked-section inputs in the changed source. A one-tick carry of
the already formed output leaves exponent 41; any positive
combined short input budget for digit two
shifts the output by at least nine \(w\)-ticks and kills both
tags in the fixed \(J_5\) mark. Saturation kills them from the start.

For the *assembled product numerator* \(9m_2\), its homogeneous
higher terms are in \(9J_5\) wordwise, and the two tag lanes have
their first caps **53 and 56**, whether the two words or only
their sum are supplied. These caps follow by translating both
tag exponents by 14; the signed witnesses have both words
invisible below the stated cap. Both product tags are already
visible by depth six in the native and actual embedded carrier,
and their assembled numerator first appears at depth eight
when measured by whole coefficient-depth levels. The arbitrary
physical input caps determining the first and second tag lanes
are **13 and 16**, respectively, from the leading two embedded
short coefficients. The same signed witnesses with only the
discarded first or second coefficient changed prove sharpness.

A finer conditional statement is possible over the actual
coefficient ring \(A=O/3\).
For a physical input cap 13–15 we know \(a_0,b_0\).
The exact possible differences on the second output lane are
the ideal \((a_0,b_0)\) of \(A\): vary \(a_1,b_1\) independently
on signed inputs. Since \(\Phi_{15}\bmod3=\Phi_5^2\) and
\(\Phi_5\) is irreducible of degree four there, these yield
1, 81, or 6561 possible values when the ideal is zero,
the nonzero nilpotent ideal, or all of \(A\), respectively.
This includes the ramified coefficient, not just its residual field.

There is also a fixed linear-versus-conditional distinction
on the triadic product output carrier at assembled caps 53–55.
A conditional read adds the single missing coefficient. If a
fixed \(B=O[U^3]\)-linear supplement recovers the tag together
with the assembled read, it needs two residue coefficient
lanes. On the signed-pair product span let \(e\) give the first
tag at 38, so \(we\) gives the second at 41. The blind
submodule \(D\) of the assembled read has only the second
tag and multiplication by \(w\) kills its tag. If the supplement
of \(ce\) lay in the supplement of \(D\) for \(c\notin3O\),
multiply a witnessing difference by \(w\). The resulting
element is assembled-blind and supplement-blind but has
nonzero tag \(c[we]\), impossible. Its image therefore has
at least \(|A|\) elements already on \(D\) and at least
\(|A|\) distinct cosets outside; the full two-lane \(9K\)-valued
read attains this. This lower bound is for fixed \(B\)-linearity
on the physical product span (or one input with the other a
fixed signed primitive row), not a claim about arbitrary nonlinear
summaries or a change of the coefficient module.

[Exact controls](../../computations/check_third_digit_graded_receiver.py)
verify all three ghost levels as integer polynomial identities, the
six monic profiles, the numerator and input clocks, and the actual
nilpotent coefficient counts.
