# All-digit sparsity on the short and long marked rails

Keep the [CP389 actual full short pairs and short singleton](retimed-generated-operation.md)
and their [CP374 relative marks](unsplit-long-residue-repair.md).
Write \(I_i=w^iR,\ J_4=2I_8+I_{11},\ J_5=2I_{10}+I_{12}\),
\(K=J_4/J_5\). Work at \(p=2,3\) in the old order, the actual
[CP378 changed-source and its embedded image](relative-twisted-monic-order.md),
and their specified saturated comparison. Here \(w=U\) in the old order
and \(w=V\mapsto U^p\) in the actual shifted order. The physical
exponent step of \(w\) is \(s=1\) or \(s=p\), respectively.
A cap \(M\) retains exponents strictly less than \(M\). Source
coefficient-depth reduction and this inherited physical cap
are different. The coefficient map at three still keeps the
specified ramified coefficient, not its absolute Frobenius.
These are ordinary integer polynomial operations on actual
word slots; no same-ring Frobenius lift is used.

## Universal sparsity and transport

The ghost of digit index \(n\) is
\[
          G_n(x)=\sum_{i=0}^n p^i x_i^{p^{n-i}} .
\]
For completeness, in the universal polynomial ring let \(\sigma\)
raise every variable to its \(p\)-th power and fix the integer
coefficients. The binomial congruence implies
\(F^{p^k}\equiv \sigma(F)^{p^{k-1}}\pmod {p^k}\) for \(k\ge1\).
The input ghosts satisfy \(G_n\equiv\sigma(G_{n-1})\pmod{p^n}\)
and this congruence is preserved on sums and products of ghost
sequences. If digits through \(n-1\) have already been constructed,
then their contribution to the \(n\)-th ghost equals
\(\sigma(G_{n-1})\pmod{p^n}\). The subtraction giving digit \(n\)
is thus divisible by \(p^n\) coefficientwise. This proves existence
and uniqueness of the universal integer polynomials inductively.
We never divide in a finite coefficient ring.

Consider their **ordinary polynomial degree** in the input digits.
All sum digits have linear part \(x_n+y_n\); all product digits
have ordinary degree at least two. Reducing the recursion modulo
ordinary degree at least three, a lower sum digit matters only
if its ghost exponent is two: that is \(p=2\) and \(i=n-1\).
Its quadratic contribution then comes just from its linear part.
The product ghost has only \(p^{2n}x_ny_n\) in degree two
and every earlier product digit raised to a further \(p\)-power
has degree at least four. Thus
\[
 \begin{split}
 S_n&\equiv x_n+y_n-\mathbf1_{p=2}x_{n-1}y_{n-1} \quad(n\ge1),\\
 P_n&\equiv p^n x_ny_n \quad(n\ge0)
 \end{split}
 \qquad \pmod{\text{ordinary degree}\ge3}.
\]
The direct sum digit \(S_0\) is linear. Dividing the coefficient
identities in the torsion-free universal ring is legitimate;
the resulting integer polynomials are evaluated unchanged in
finite orders. Their weighted degrees are \(p^n\) for addition
(with digit \(i\) of weight \(p^i\)), and \(p^n\) *in each factor*
for products. On the marked rails a monomial of ordinary degree
at least three already lies in \(I_{12}\) wordwise on short rails,
and in \(I_{15}\) wordwise on long rails. On a full short pair
its **total** lies in \(I_{15}\): degree three cancels on the
two leading signed words and replacing any factor by the
common total increases the exponent by three, while degree
at least four starts in \(I_{16}\). These are CP389 pair
statements, not assertions about reducing an absent word.

It follows that the new short relative carry contribution
for a sum is \(+[\,\text{short total of }x_{n-1}y_{n-1}\,]\)
at two, and zero at three. The linear part retains its usual
relative and long tags. The product short tag is
\(-p^n[\,\text{short total of }x_n y_n\,]\), and the new long
absolute and coarse tags vanish. The accessible product tag
span is exactly \(p^nK\) per full short pair by the genuine
CP389 quadratic products, independently in their linear span.
For the shifted embedded order at three this gives
\[
 \begin{array}{c|l}
 n&\text{physical tag exponents}\\\hline
 0&24,27,31,34,38,41\\
 1&31,34,38,41\\
 2&38,41\\
 n\ge3&\varnothing .
 \end{array}
\]
Old and saturated triadic tags vanish for \(n\ge1\).
All dyadic product tags vanish for \(n\ge1\). In contrast,
dyadic addition can detect the preceding actual digit for
**every** \(n\ge1\) at zero short budget.
When the declared actual inputs have positive short budget,
weighted degree shifts these tags by \(w^{p^n a}\) for sums,
or \(w^{p^n(a+c)}\) for products. In the fixed \(J_5\)
mark all these positive-budget tags for \(n\ge1\) vanish.
Carrying an already formed output a single \(w\)-tick or also
translating the mark ideal is a different operation.
All polynomial operations commute with the genuine shifted
ring map and the corresponding finite typed reductions.

## Numerator clocks at every digit

The unscaled computed tag and the assembled ghost numerator
are distinct observations. For dyadic addition, put
\(\Gamma_n=x_n+y_n-S_n\) and read \(2^n\Gamma_n\), excluding
the separately known linear contribution. With \(r\) a
fixed shift applied to the already formed output, the quadratic
span is \((u,u+v)\) with \(u\in w^rI_8,\ v\in w^rI_{11}\).
With both numerator words the precise blind tag submodule is
the image of
\[
 2(w^rI_8\cap F_{M-7n})+(w^rI_{11}\cap F_{M-7n})
\]
in \(K\). With only their sum it is the image of
\(w^rJ_4\cap F_{M-7n}\). The higher terms cannot alter the
needed probes: they start at \(12s+rs+7n\) wordwise and
\(15s+rs+7n\) in the sum. All necessary caps in the table
are at most these respective bounds. Exactness on the
quadratic span is witnessed by using just the predecessor
digit; no arbitrary nonlinear-fiber statement is needed.

| Order | Tag exponent | Two numerator words, first cap | Numerator sum, first cap |
| --- | ---: | ---: | ---: |
| Old | 11 | \(12+7n\) | \(12+7n\) |
| Shifted embedded | 22 | \(23+7n\) | \(23+7n\) |
| Shifted embedded | 23 | \(17+7n\) | \(24+7n\) |
| Shifted embedded | 25 | \(19+7n\) | \(26+7n\) |
| Shifted saturated | 22 | \(23+7n\) | \(23+7n\) |
| Shifted saturated | 23 | \(24+7n\) | \(24+7n\) |

These are shift zero. The largest caps also determine the whole
assembled prefix through \(n\), since each preceding cap grows by
seven per digit. One carried short tick leaves only
embedded exponent 25 with the same caps; larger carried shifts
leave nothing. These formulas specialize to the [third-digit
clocks](third-digit-graded-receiver.md) at \(n=2\).
They do not require division by \(2^n\) from a truncated
read: the table specifies when those lost layers reappear.

For the shifted dyadic tag 22, the actual signed row
and the actual common-total row produce the pair
\((0,\pm V^{11})\). Its numerator \(2^n V^{11}=2^n36 V^4\)
first survives in the native \(p^h\) quotient at \(h=n+3\);
the embedded \(2^n U^{22}=2^n6^3 U\) first survives at
\(h=n+4\). This one-depth gap holds for every \(n\).
For embedded tags 23 and 25 the native and actual embedded
whole-depth caps agree: first \(h=n+3\) with the two words
and \(h=n+4\) for the sum. The two latter numerator witnesses
have normalized monic \(V\)-indices 1 and 2, which add no
coefficient wrap on embedding. The distinction at exponent
22 comes from index 4, not from an incorrectly normalized digit.

At shifted embedded three each product tag exponent \(e\)
in the table first has output cap \(e+1\), and first numerator
cap \(e+7n+1\) with either the two full words or their sum.
The higher terms are in \(3^n J_5\) after assembly, so they
cannot contaminate these marked coefficient lanes. Here
\(I_{11}\subset J_5\) and 2 is a unit. The raw input-word
cap determining such an exponent is \(e-7n-12+1\):
the signed product with one leading word of exponent 12
detects the last missing complementary coefficient sharply.
Terms involving a total do not add an earlier extra requirement:
their products are already in \(J_5\). First visibility and
first control from raw input are thus distinct from assembly.

## A clipped exact linear supplement at three

In the shifted embedded triadic order, for \(n=0,1,2\)
the short product tag module \(L_n=3^nK\) is, via its
actual generator \(3^nw^8\),
\[
 L_n \simeq (O/3^{3-n})[w]/(w^2).
\]
Indeed \(J_4=w^8 B,\ J_5=w^{10}B\) for \(B=O[U^3]\)
at three, and \(w^7=6^3\). Take the finite tag output
cap \(N\) and the possibly different assembled input
cap \(M\). The kept coefficient lanes are the points
\[
 (i,j),\quad 0\le i\le1,\quad 0\le j\le2-n,\qquad
       e=24+7n+3i+7j<N .
\]
Multiplication by \(w\) or 3 moves right or up if the new
lane survives. The blind subset \(D\) consists of the
surviving points with \(e+7n\ge M\). A conditional
record of the actual coefficients on \(D\) is enough.
A **fixed \(B\)-linear** supplement on the product span,
with either assembled observation, has sharp image size
\[
             |O/3|^{\,|\downarrow D|},
\]
where the downward closure is inside this clipped rectangle.
The coordinates outside the downward closure span a
\(B\)-stable submodule, so quotienting the tag module by them
attains the bound: equality of the assembled record already
fixes the tags outside \(D\).

For necessity use signed \(be\) products with other digits
zero and short diagonal values \(3^nw^8(a+bw)\) in both
words. Any such product exists, since one actual short
input may be \(w^4(e-b)\) and the other can carry \(a+bw\).
Choose representatives with the initial coefficient
digits in \(\downarrow D\) in each of the two monic columns;
there are \(|O/3|^{|\downarrow D|}\) choices. A difference of
distinct representatives has smallest physical exponent \(e\)
in \(\downarrow D\). Some \(w^\epsilon3^k\) takes this leading
lane to a point \(e'\in D\). This scalar multiplies one actual
signed input, so it remains in the same product span. It raises
every higher exponent above \(e'\); both assembled words are
then invisible at \(M\), but the leading tag at \(e'<N\) is not
zero. Equal supplement values on the original representatives
would contradict recovery by linearity. The representative
choices lift in the declared monic order, and all multiplications
descend because each physical cutoff is an ideal. This also
proves the bound after the finite output reduction, including
partially visible rectangles. Whenever a kept layer is numerator-blind
we have \(M<N+7n\), so the assembled read also descends from the finite
product image at \(N\); no discarded coordinate can contribute.
For a stable output cap
\(N\ge42\), any remaining blind lane gives the whole rectangle
as its downward closure, so the fixed linear supplement must
keep the full tag until the last assembled lane becomes visible.
Nothing here imposes that cost on an arbitrary nonlinear label.

## Why earlier digits cannot replace the predecessor read

At two and zero short budget fix any \(n\ge1\).
Use the actual signed short \(be\) row \(x=w^4(e-b)\)
and the actual old common-total row \(y\) with second-slot
value \(w^7\) and the inherited long reference. Put them
at digit \(n-1\), with all other slots zero, and compare
the two addends \((x,y)\) to \((0,x+y)\) at that digit.
All individual input digits through \(n-2\) and all summed
digits through \(n-1\), including the **entire** linear
sum \(x+y\), are identical. Nevertheless \(\Gamma_n\)
differs by the genuine product \(xy=(0,\pm w^{11})\)
on the short pair. That tag is nonzero at old exponent 11
or shifted exponent 22. For \(n\ge2\) even the lower
product *tags* agree, since \(2K=0\) at the predecessor
and earlier digits are zero. Supplying the individual
predecessor inputs, or data sufficient to recover their
product tag, avoids this obstruction; supplying only
their lower sum does not.

Later assembled carry observations at a common cap cannot
repair the example before the current numerator first
appears. With only input digit \(n-1\) nonzero, a sum
digit at index \(j>n\) is homogeneous of ordinary degree
\(2^{j-n+1}\ge4\) by its Witt weight. Its assembled short
words start no earlier than \(16s+7j\), strictly after
the missed coefficient at the needed cap. This is a
statement about these assembled carry reads, not about
receiving unassembled input powers at a higher cap.

[Exact controls](../../computations/check_all_digit_native_mark_sparsity.py)
test the ordinary-degree truncation at multiple digit indices,
the monic budget and precision tables, the clipped leading-lane
certificates and a high-digit actual native/embedded witness.
