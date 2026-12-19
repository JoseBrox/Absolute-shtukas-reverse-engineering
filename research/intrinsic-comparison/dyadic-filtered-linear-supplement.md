# Exact fixed linear supplements for the dyadic assembled carry

Keep the [CP389 actual full short pairs](retimed-generated-operation.md)
\(af,be\) and their [CP374 relative marks](unsplit-long-residue-repair.md).
Work locally at two: \(O=\mathbb Z_{(2)}[\zeta_{15}]\),
\(T=O[U]/(U^7-6)\), and \(B=O[U^2]\subset T\).
In the native shifted order \(V^7=36\) and the typed map
sends \(V\) to \(U^2\); use its actual finite embedded image
rather than abstract reduction of the source at the same
integer depth. The saturated comparison extends shifted
ideals to \(T\). The old unshifted order uses \(w=U\);
the two shifted carriers in \(T\) use \(w=U^2\).
Put \(I_i=w^iR,\ J_4=2I_8+I_{11},\
J_5=2I_{10}+I_{12}\). Write \(A=O/2\).
A physical cutoff \(N\) retains exponents strictly less than \(N\).

On one full pair use coordinates \((u,z)=(u,u+v)\) in the
[CP394 all-digit dyadic quadratic span](all-digit-native-mark-sparsity.md),
with \(u\in w^rI_8,\ v\in w^rI_{11}\).
Here \(r\) is a shift of the **already formed carry**, not an
input budget. Its tag is represented by \(u+z=2u+v\) modulo
\(J_5\), clipped at cap \(N\). At digit index \(n\ge1\)
read either the two assembled words \(2^n u,2^n z\) to
physical caps \(M_1,M_2\), or their genuine sum to cap \(M\).
Set \(d_i=M_i-7n\) or \(d=M-7n\), respectively.
The separately known linear digit is excluded. We determine
the minimum cardinality of the **standalone image** of a
fixed linear supplement, given that its value together
with the assembled read must recover the clipped tag.
The quotient allowing an optimum need not be a free module.
An arbitrary nonlinear label is not subject to this lower bound.

These are results on the actual quadratic span, not just
a formal polynomial module. On any one full pair its elements
are realized by the genuine single product of a signed
\((w^4,-w^4)\) row and a row with first value \(u/w^4\) and
second value \(-(u+v)/w^4\) before the shift \(r\). The common
total of that second row lies in \(I_7\) and is carried on the
other short and long pairs. This description uses integral
representatives before taking images, not division in a
finite ring. Equivalently give the signed product one extra
factor \(w^r\) for the shifted span. Both full pairs are
independent in the **linear span**. For the lower bounds the
earlier Witt digits can be zero, so the pure quadratic
carry is an actual witness. The higher terms of a general
carry are invisible at the indicated first needed word or
sum probes by CP394. This does not claim that every nonlinear
fiber of a full raw digit history is a coset of this span.

## Blind coefficients, including unequal word caps

Use a monic coordinate \(U^j\), \(0\le j<7\).
The \(u\) and \(v\) rails have coefficient ideals \(2^aO\)
and \(2^bO\), with \(b\ge a\) since \(w^rI_{11}\subset w^rI_8\).
The two-word read kernel has \(u\in2^xO,\ z\in2^yO\),
\(u-z\in2^bO\), where
\[
  x=\max(a,\lceil(d_1-j)/7\rceil),\qquad
  y=\max(a,\lceil(d_2-j)/7\rceil).
\]
Its generators are the diagonal of coefficient exponent
\(\max(x,y)\) and the two one-word generators of exponents
\(\max(x,b),\max(y,b)\), respectively. To see the spanning claim,
first subtract the diagonal of the more divisible word and
then use the one-word generator. The tag \(u+z\) consequently
has blind coefficient ideal of exponent
\[
    \min\{1+\max(x,y),\ \max(x,b),\ \max(y,b)\}
\]
in that monic lane, before taking its clipped image modulo \(J_5\).
For a genuine sum-only observation the blind image is instead
that of \(w^rJ_4\cap F_d\). These computations take place in the
actual lattice; if a tag is blind, the indicated exponent really
has a kernel lift.

In the table a coefficient is known precisely at or above
the stated effective cap. Always discard entries with \(e\ge N\).

| Input span and output tag | Tag exponent \(e\) | Two words, first effective cap | Sum, first effective cap |
| --- | ---: | --- | ---: |
| Old | 11 | \(\min(d_1,d_2)\ge12\) | 12 |
| Embedded \(\to\) embedded | 22 | \(\min(d_1,d_2)\ge23\) | 23 |
| Embedded \(\to\) embedded | 23 | \(\max(d_1,d_2)\ge17\) | 24 |
| Embedded \(\to\) embedded | 25 | \(\max(d_1,d_2)\ge19\) | 26 |
| Saturated \(\to\) saturated | 22 | \(\min(d_1,d_2)\ge23\) | 23 |
| Saturated \(\to\) saturated | 23 | \(\min(d_1,d_2)\ge24\) | 24 |
| Embedded \(\to\) saturated | 22 | \(\min(d_1,d_2)\ge23\) | 23 |
| Embedded \(\to\) saturated | 23 | \(\max(d_1,d_2)\ge17\) | 24 |

These are shift zero. At \(r=1\) only embedded-to-embedded
exponent 25 survives, with the same clocks; larger carried
shifts leave no tag. Positive genuine input budgets also
remove the carry from this *fixed* old mark, as in CP394.
For the table one can see the distinction directly. At exponent
22 in the shifted orders the contribution comes from \(v\)
and both words must distinguish it. If only one word sees
that exponent, put the entire contribution on the other word
using the diagonal freedom in \(u\). In the embedded order
the contributions at 23 and 25 come solely from \(2u\),
at raw exponents 16 and 18, where \(v\) is absent.
Either word seeing that raw coefficient suffices.
Saturation introduces a new \(v\) at exponent 23 and makes
both words necessary there. Applying a saturated *tag* to
the embedded span does not create that new raw \(v\):
in the hybrid comparison the faster clock of 17 remains.

The clipped output can be shallower than some numerator
word. In the nontrivial argument lift the integral rows and
read them at their respective prescribed precisions. If a
discarded subquotient is supposed to determine an entire
deeper numerator on its own, that is an extra claim we do
not make. All needed tag witnesses lift before reduction.
Any \(O\)-linear supplement has sharp image size \(|A|^b\),
where \(b\) is the number of blind kept coefficients in one
pair. The blind submodule has exactly that size and admits
kernel lifts; any recovery supplement must distinguish them.
Recording those particular coefficient residues attains the
bound by \(O\)-linearity. The conditional fiber cost is also
\(|A|^b\), since the assembled observation already fixes
the other coefficients.

When both unequal word caps and an independently measured sum
cap are supplied, a kept lane is blind exactly when it is blind
under both tests. Coefficientwise the image of the word-read
kernel under the sum map is the displayed monic ideal.
Adding the sum cutoff intersects this image with its physical
filtration; each element of that intersection still has an
actual kernel lift. The predecessor argument below applies
unchanged: a necessary extra head is a known head whose tip is
blind under every supplied read. The head and multiplied tip
witnesses satisfy these two constraints independently.

## When fixed scalar-linearity makes the supplement larger

There is only one possible predecessor link in each of the
two nontrivial comparison types:

* In the **embedded** tag module, multiplication by \(w=U^2\)
  takes lane 23 to 25 and kills 22 and 25. For a fixed \(B\)-linear
  supplement add one known coefficient to the cost, precisely
  when 25 is kept and blind and 23 is kept and known. In the
  full-word case this is \(\max(d_1,d_2)=17\) or 18 and
  \(N\ge26\); with the sum it is \(d=24\) or 25 and \(N\ge26\).
* In the **saturated** tag module, \(U\) takes 22 to 23 and
  \(U^2\) kills both. A fixed \(B\)-linear supplement costs
  exactly the conditional size. A fixed ambient \(T\)-linear
  supplement adds the known coefficient 22 when 23 is kept and
  blind and 22 is known: \(\min(d_1,d_2)=23\) in the two-word
  case or \(d=23\) for the sum, with \(N\ge24\).

Otherwise in these classes the sharp standalone cost is
\(|A|^b\). In particular a finite output cut deleting the tip
kills the constraint even when a corresponding untruncated
calculation has a predecessor link. In the hybrid comparison
\(B\)-linearity adds no cost; imposing ambient \(T\)-linearity
on the stable embedded input span is ill-typed.
For example \(U\) sends the genuine pure \(v=U^{22}\) to
\(U^{23}\), which is absent from \(U^{22}B\). More generally
preservation of the full stable pure \(v\) rail forces an
ambient scalar to lie in \(B\), by cancellation of \(U^{22}\)
before reduction. This is not a classification of scalars on
every very shallow clipped raw image.

For sufficiency, quotient the clipped tag module killing
the unneeded coefficients. A coefficient made necessary by a
predecessor link is retained. The killed part is stable under
the declared scalar ring, so this is a fixed linear
supplement; adding back the assembled read recovers the tag.
For necessity on the embedded surcharge interval, take the
head from \((u,v)=(U^{16},0)\). Multiplying it by \(w\) gives
\(u=U^{18}\) and produces lane 25 in the actual kernel of the
assembled read. Select representatives for all blind lanes
in the kernel. Any nonzero head discrepancy in a collision
of supplement values, after multiplying by \(w\), gives a
nonzero 25 tag, whereas all blind tags are killed by \(w\).
The entire multiplied difference is assembled-blind,
so recovery contradicts the collision. Thus the image has
at least \(|A|^b\) distinct values coming from blind tags and
\(|A|\) distinct head cosets. This proves sharpness even if
the supplement does not factor through the tag map.

For the saturated surcharge choose a genuine \(v=U^{22}\)
head, placed on the **less precise physical word** by the
diagonal freedom. Multiplying by \(U\) shifts that word to
exponent 23, still invisible there; the other word remains
zero. For the sum reader this same multiplication makes
the head sum invisible. The preceding collision argument
then applies to the actual saturated rail with resulting
tag at 23. The two words of the embedded head did not
require such a placement because both are hidden at the
tip in that case. Multiplication by any stated scalar
preserves the output and read kernels where used, as the
physical cutoffs are ideals.

At equal whole coefficient-depth reads the two exponents
of each linked chain cross together, so there is no
surcharge. In the native dyadic order the shifted lane 22
from \(V^{11}\) becomes visible once \(h-n\ge3\), one depth
ahead of its actual embedding, but its lane is isolated.
The embedded lanes 23 and 25 have the same threshold
\(h-n=3\) for both words and 4 for the sum. In the native
unequal-depth case use the minimum of the two depth bounds
for lane 22 and the maximum for the two pure \(2u\) lanes.
Here again the linked pair has one common threshold.

## An intermediate scalar order has a partial coefficient cost

On the saturated comparison let \(B\subset C\subset T\).
Modulo \(U^2\) the image of \(C\) has all constants in \(A\)
and terms \(\beta U\) with \(\beta\) in an ideal \(J\subset A\):
subtract a lift of the constant term, and multiply by the
available constants. This reduction is genuine since \(6\)
vanishes modulo \(U^2\), and 3 is invertible. It describes the
whole action on \(K\), because \(U^2K=0\). The residue ring
is
\[
 A=\mathbb F_2[X]/(\Phi_{15}(X))
    \simeq\mathbb F_{16}\times\mathbb F_{16},
 \qquad
 \Phi_{15}(X)=(X^4+X+1)(X^4+X^3+1)\pmod2 .
\]
Thus \(J=eA\) for an idempotent \(e\), possibly zero or one.
At the saturated surcharge interval the exact fixed
\(C\)-linear supplement size is
\[
                       |A|\, |J|.
\]
There is one full blind lane 23, and only the component
\(J\) of the known lane 22 may be needed. Quotient the tag
module by the complementary \((1-e)A\) head; this is
\(C\)-stable and attains the cost. Conversely choose
blind 23 coefficients in \(A\) and head representatives
with coefficients in \(J\) supported on the less precise
word. If two such representatives have a nonzero head
discrepancy with equal supplement, multiply by an element
of \(C\) reducing to \(eU\), after subtracting its constant
lift. Its physical exponent is at least one, so the product
is assembled-blind. It kills blind tags but sends the
head discrepancy injectively into the corresponding
component at 23. This is a contradiction. This argument
does not require a coefficient-field section in the
integral order.

To realize the strict intermediate cost, choose any
\(e_0\in O\) lifting one CRT factor's idempotent and take
\(C=B+e_0UB\); this is a ring because \(U^2\in B\).
Its \(J\) is exactly one \(\mathbb F_{16}\) component,
so the cost is \(256\cdot16\), strictly between \(256\)
for \(B\) and \(256^2\) for \(T\). Outside the interval
the sharp cost is the conditional size. This interpolation
is for the actual saturated scalar action, not an
extension of ambient action to the embedded rails.

For both full pairs the same result multiplies the cardinalities
on their independent product-span components (also with
different word caps). The collision tests move each active
head into its own blind tip; no mixing with the other pair
can cancel a nonzero output on that pair. The combined
observation \((\text{assembled read},\text{supplement})\)
has optimal fiber size \(|A|^b\) over the assembled read
even in surcharge cases; it is the standalone image of
the fixed supplement that needs the extra known component.

[Exact controls](../../computations/check_dyadic_filtered_linear_supplement.py)
check the monic unequal-cap generators, all clipped clock and
surcharge profiles, the CRT coefficient action, and genuine
embedded/saturated head and tip witnesses.
