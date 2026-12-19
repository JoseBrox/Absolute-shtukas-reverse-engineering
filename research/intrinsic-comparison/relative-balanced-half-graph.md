# The relative balanced-half graph on a literal nested cut

Take the actual joint positive mask at sites 0 and 3, keeping d in
both weights. Use the [relative monic change](relative-twisted-monic-order.md)
$V^7=6^p,\ V\mapsto U^p$ for $p=2,3$, with native order $S$,
embedded $B=O[U^p]$, and saturated target $T=O[U]$.
Here $O=\mathbb Z[\zeta_{15}]$. This transports the
[declared metric's finite stationary data](real-quotients-on-literal-cuts.md)
to a changed source, not a Frobenius or a finite metric. Write $w=V$
or $U^p$ as appropriate, $I_k=w^kR$, and let $x_4,x_5$ be the
two physical retained entries. The reference-free primitive graph is
$$
 M=I_5\cap(I_7:2),\qquad
 t\in M,\quad B_{\rm tot}=2t,\qquad
 w^2x_4+x_5=4(1+w^2)t.
$$
The condition $t\in I_5$ keeps both untouched weights; the colon
keeps the common total. This form follows by taking the real
two-slot normal equation and choosing the common untouched half
$t$, and uses neither finite division by $w$ nor cancellation of 2.
In particular $w^2x_4+x_5$ is a physical observable even when
normalized representatives are nonunique. If $x_k=w^k a_k$ are
represented by supplied normalized inputs, $P=wa_4+a_5$ itself
is only defined modulo $\operatorname{Ann}(w^5)$ from the physical
data. The weighted ambiguity in $w^2P$ is precisely
$w^2\operatorname{Ann}(w^5)=w^2R_h\cap\operatorname{Ann}(w^3)$.
The identity follows by writing an element of $w^2R_h$ as $w^2a$
and testing $w^5a=0$. Hence multiplication by $w^3$ is an
equivalent test on that *typed* residual, not cancellation in a
finite ring or identification with a supplied normalized representative.
For example at dyadic embedded depth two the actual ambiguity
has layers $8,10,11,12,13$; the ambient annihilator also includes
9. No ambiguity of this kind changes the primitive physical equation.

Work modulo $p^h$ in the native or saturated order, but use the
*image in the saturated reduction* for the embedded order. Let $M_h$
be the physical image of integral $M$. The reduction of the entire
arithmetic optimizer graph has free parameters $(x_4,t)\in I_{4,h}
\oplus M_h$ and $x_5=4(1+w^2)t-w^2x_4$. This is an exact graph
description, not just necessary congruences, since each parameter
lifts independently. Replacing $M_h$ with the intersection of finite
images changes the graph at small depths. At 2 the extra half
lanes are $V^5,V^6$ in the native depth-one graph, and $U^{10},U^{12}$
in the embedded depth-two graph, only. The extra halves are killed by
2, hence do not change attainable cut data; they are not reductions
of integral halves. There are none in saturation or at 3.
Allowing different halves on different untouched pairs would
introduce a different torsion ambiguity.

## Exact indices and early differences

The following lengths are per coefficient lane of $O/p$, i.e. log
cardinalities divided by $\log|O/p|$. Entries are for depths
$1,2,3,4,\ge5$, except that the displayed tail is constant.
Since $1+w^2$ is a unit at both primes and
$(x_4,x_5)\mapsto w^2x_4+x_5$ is onto $I_{5,h}$, the obstruction
is $I_{5,h}/4M_h$.

| prime | native | embedded | saturated |
| --- | --- | --- | --- |
| 2 | 2, 4, 11, 16, 16 | 0, 2, 8, 15, 16 | 0, 4, 11, 14, 14 |
| 3 | 2, 4, 6, 6, 6 | 0, 0, 2, 4, 6 | 0, 0, 6, 6, 6 |

The half and total ambiguities at 3 vanish. At 2 the respective
lengths for the half are $(0,2,9,14,14)$, $(0,0,6,13,14)$,
$(0,4,11,14,14)$. For the common total the lengths are
$(0,0,2,7,7)$, $(0,0,0,6,7)$, $(0,0,4,7,7)$.

Here is the integral monic computation. In native or embedded
basis $w^j$, $j=0,\ldots,6$, the $I_5$ valuations of coefficients
are $(p,p,p,p,p,0,0)$ and $I_7$ has all steps $p$.
At 2, $M$ has masks $(2,2,2,2,2,1,1)$ and $4M$ has
$(4,4,4,4,4,3,3)$. At 3, $M=I_7=4M$. The cutoff at
native depth $h$ is $h$ in each coefficient; in the embedded basis
it is $\max(h-\lfloor pj/7\rfloor,0)$. Saturated $M$ at 2 is
$U^{10}T$ and $4M=U^{24}T$ up to local units; at 3 both
are $U^{21}T$. Saturated truncation cuts exponents at $7h$.
These masks show the finite colon gap stated above. They also
give all the displayed lengths: subtract target ideal lengths for
the obstruction, subtract $4M_h$ from $M_h$ for half ambiguity,
and subtract $4M_h$ from the image $2M_h$ for total ambiguity.

Native-to-embedded is surjective on the arithmetic graph by its
two independent parameters. Its kernel lengths from those parameters
are $(3,5,6,6,6)$ at 2 and $(3,5,5,10,12)$ at 3. Embedded-to-saturated
is injective on the graph; its cokernel is the sum of the missing
short-first and half lanes. These are respectively
$[9,11,13], [10,11,12,13,15]$ at 2 and
$[13,14,16,17,20,23], [22,23,25,26,29,32]$ at 3,
cut at exponent $7h$. In particular the two length sequences
are $(0,7,8,8,8)$ and $(0,1,5,10,12)$. Surjectivity from native
need not hold for *fresh* intrinsic halves in the embedded graph.

## An actual failure clock

One dyadic fixture takes $x_4=0$ and normalized $a_5=(1+V^2)V^7$
so that $x_5$ maps to $(1+U^4)U^{24}$. The saturated half $9U^{10}$
works, but the embedded source misses the needed total, with first
failure at depth four (native depth three). At 3 take $x_4=0$
and $a_5=12(1+V^2)$. The right side maps to
$2(1+U^6)U^{22}$. The saturated half is $U^{22}/2$ and the
total $U^{22}$; the embedded graph first rejects it at depth
four, the native one at depth two. All these are physical-equation
clocks. Before the failing depth a stationary finite fill may use a
different lift; a prescribed normalization or a supplied finite
representative gives a different test.

[Exact reproduction](../../computations/check_relative_halves.py) checks the corresponding finite identities and placed controls.
