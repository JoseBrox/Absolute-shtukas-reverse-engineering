# Fractional lattice phases distinguish a marked finite reduction

We check a finite slice of the December 15, 36-page
[Ulam proposal](https://www.ulam.ai/archive/arithmetic-shtukas.pdf#page=13)
(Definition 5.1 and Theorem 5.2(d,e), printed pp. 13–14),
in the [corrected CP121 context](completion-boundary.md).
The question is how phasewise specialization interacts with the
actual [CP385 two-mask graph](two-mask-optimizer-gluing.md),
not whether the general completion of Problem 12.6 exists.
There is no use of a global polarization or category-level tensor
extension.

## The actual periodic lattice and its physical read

Localize the marked monic order \(T=O[U]\), \(U^7=6\), at
\(p=2\) or 3. Let \(I_j=U^jT\), with negative exponents in
the rational carrier. The tail flags
\(S_j=\bigoplus_{i\ge j}OU^i\), \(j=0,\ldots,6\), are
primitive and simultaneously split integrally. Assign
\(\beta_j=j/7\). Ulam's literal construction yields
\[
  \Lambda_a=\sum_j p^{\lceil a-\beta_j\rceil}S_j
            =\bigoplus_j p^{\lceil a-j/7\rceil}OU^j
            = I_{\lceil7a\rceil}.
\]
The middle equality follows coefficientwise because the
largest \(\beta_j\) on the \(i\)th lane is \(i/7\).
The last uses \(U^7=6\) and its local unit factor \(6/p\).
Thus the profile is decreasing, left-continuous at its jumps,
and has \(\Lambda_{a+1}=p\Lambda_a\). Multiplying by the
actual \(U^k\) of a typed slot translates its phase by \(k/7\).
The genuine carried return keeps the type \(k\); holding a
word fixed across a weight switch need not do so.

Now **fix** the physical carrier and cut its coordinates by
\(I_N\) with \(N=\lceil7a\rceil\). Thus the physical long image
is \((I_5+I_N)/I_N\), and similarly for the short and total
slots. This physical cutoff differs from replacing every ideal
by its own quotient modulo \(p^h\). At \(a=h\) the old
coordinate-absolute cut is exactly the previous physical one.

## Phasewise purity does not give the intrinsic finite equalizer

On the raw-compatible \(E\) union, the CP385 residual map
\((P,H)\) onto \(I_5^2\) splits using the actual long
\(d_5,f_5\) coordinates and their partners. Its linear section
survives the coordinate cutoff: all changes are sums of actual
coordinates multiplied by integral monic polynomials.
The coherent integral graph \(G=\ker(P,H)\) is a scaled split
subobject in the rational carrier: phasewise
\(G_{\mathbb Q_p}\cap I_NE=I_NG\), by the integral
parameterization. Thus the original periodic lattice
specialization on that split graph is pure. Failure below is
from taking the **intrinsic primitive kernel after the physical
cut**, not a failure of Ulam's theorem on its hypotheses.

In the physical receiver the local primitive conditions are
\(P=0,\ 2H=0\). Relative to reduction of the genuine joint graph,
the extra dyadic module is exactly
\[
  I_{\max(5,N-7)}/I_N
   \quad\text{for }N>5
\]
and zero otherwise; it is zero at 3. In particular at
\(N=5\) the short \(U^4\) is already live but the long ghost
is not; at \(N=6\), or \(a\in(5/7,6/7]\), the long
ghost first appears at \(U^5\). For a named witness take
\(B=0,d_5=H,e_5=-H,b_5=H,c_5=-H\), other slots zero.
The full pairs sum to zero and the remaining primitive residual
is \(2H\); the actual old long \(be\) chart reads \(b\) in
slot 00 with its named long reciprocal, giving 1 on this first
ghost. The fixed short copy of \(be\) instead reads zero;
the genuine return takes the old long \(be\) to long \(cd\),
with the same physical \(H\). Both total tags in this example
are zero; one must keep the marked reciprocal to see the ghost.

The physical ghost length is \(\max(0,\min(7,N-5))\) per
\(O/2\) lane. Under decreasing to \(M\le N\) its image has
length \(\max(0,M-\max(5,N-7))\); in particular one fractional
step can retain six layers, although seven steps kill all
the old ghosts. The phase averages over consecutive unit
intervals starting at zero are \(3/7,\ 39/7,\ 7,\ldots\).
These finite-carrier averages are **not** by themselves the
relative invariant of two periodic families. In the split
residual carrier the actual periodic pair
\(I_N^2\subset I_N\times I_{N-7}\) has constant relative
length seven per lane, with relative log index \(7\log2\)
per residue-degree-one coefficient. Intersecting with the
physical long carrier clips that periodic difference to the
nonperiodic finite receiver above.

At 3 one can instead detect an ambiguity of **selected totals**
even though the intrinsic physical stationarity graph is exact.
Each supplied total error belongs independently to
\(I_{\max(7,N-7)}/I_N\). The absolute long quotient
(\(J_5=I_{10}\)) and coarse quotient (\(J_4=I_8\))
therefore give intervals
\[
 [\max(7,N-7),\min(N,10)),\qquad
 [\max(7,N-7),\min(N,8))
\]
of integer exponents (empty when the endpoints are reversed).
For example at \(N=8\) both widths are one, at \(N=9\)
they are two and one, for \(10\le N\le14\) three and one,
and at \(N=15,16\) only the absolute tag retains respectively
two and one. For \(N\ge17\) both vanish even though selected
total ambiguity can still be present. The conditional absolute
difference over equal coarse information starts at exponent 8
when \(N=9\). This is separate from the dyadic physical ghost.

## The shifted selected graph has a different fractional defect

For the [actual dyadic relative source](relative-twisted-monic-order.md)
\(V^7=6^2,\ V\mapsto U^2\), the native monic coefficient
\(V^j\) inherits phase \(2j/7\), not merely its fractional part.
Write \(2j=7b+r\). Under embedding \(V^j\mapsto6^bU^r\),
so the coefficient cutoff is exactly
\(c_j=\max(0,\lceil(N-2j)/7\rceil)\) at physical phase
\(N=\lceil7a\rceil\). This verifies source-to-embedded
compatibility of the phase maps. Using only the residual phase
without the actual \(6^b\) would give a different clock, in
particular not one on which multiplication by the old
\(\eta=1+V^2\) is automatically the same operator.

The selected-total Bezout graph of CP385 uses the integral
colon \(M_{\rm sel}=I_5\cap(I_7:2)\), not automatically the
intrinsic colon of the reduced images. In the native monic basis
the starting valuations of \(I_5\) are
\((2,2,2,2,2,0,0)\), and those of \(I_7\) are all 2.
In a lane of starting values \(m,n\) and cutoff \(c_j\),
the intrinsic colon has coefficient threshold
\(\max(m,\min(n,c_j)-1)\), while the integral colon
followed by reduction has threshold \(\max(m,n-1)\)
before clipping. They differ by one residue layer exactly
when \(m<c_j<n\).
Thus the extra selected-colon lanes are:
\[
 V^5:\quad 10/7<a\le17/7,\qquad
 V^6:\quad 12/7<a\le19/7 .
\]
They are the same in the native carrier and its physical embedded
image on this inherited phase clock. In saturation the longer
and total ideals are \(I_{10}\) and \(I_{14}\), so
\(I_{10}\cap(I_{14}:2)=I_{10}\), and there is no such
extra selected-colon layer. This disappearance is **not**
the disappearance of the coherent zero-error physical ghost.

For example in the first pulse put \(w=V,z=V^5\), and prescribe
old union total and both selected errors zero in the finite
receiver. Let \(d_4=V^4,\ d_5=3(1+V^2)z-V^6\),
\(f_5=-3(1+V^2)z,\ a_5=-f_5\), and fill the actual partners
with total zero. All other exposed slots can be zero.
The joint residual \(H=3(1+V^2)z\) is killed by 2 and
\(P=0\). The short reciprocal 1 is already visible, while the
long one is read using its actual multiplication annihilator.
The finite selected colon sees \(z\), but its integral reduction
misses it. In saturation \(z=U^{10}\) does satisfy the integral
selected colon; this still does not make the finite coherent
zero-error graph an integral coherent one.

## Relative length, with the periodic families actually specified

Let \(\theta\in(0,1]\). For fixed \(h\) use the ambient
\(J_h(\theta)=\Lambda_{h+\theta}\) and two constant lattices
\(M(\theta)=I_5,\ N(\theta)=I_7\) on this interval, extended
periodically by scaling each of them by \(p\). Here work in the
specified rational carrier for the given order; intersect \(J_h\)
with it when needed. For the coherent top and for the selected
colon, respectively, use the periodic lattice pairs
\[
  2M\cap J_h\supset 2(M\cap J_h),\qquad
  (2M+N)\cap(N+J_h)\supset N+2(M\cap J_h).
\]
These are full periodic lattices by sum/intersection of the
actual real \(p\)-lattices. Their differences are exactly the
physical kernel and colon discrepancies by the snake diagram:
multiply \(M\) by 2 into the ambient \(M/J_h\) or
\((M+N)/(N+J_h)\). This avoids a flat-base-change assertion
for the nonprimitive physical carrier.

The relative length per \(O/2\) lane of the shifted selected-colon
pair is therefore
\[
 (1-|h-10/7|)_++(1-|h-12/7|)_+ .
\]
Each tent measures the overlap of a phase window with the
corresponding one-unit live interval. It has maximum \(12/7\)
for \(10/7\le h\le12/7\); its integer samples give \(6/7,8/7\)
at \(h=1,2\). These are genuine relative lengths of the specified
periodic pairs, not a claim that the *unwrapped clipped* defects
are themselves periodic. On old unshifted dyadic data the first
pair recovers the above phase averages as relative lengths.
For selected triadic absolute or coarse tags the corresponding
periodic pair uses \(X=M_7\cap p^{-1}J_h\), where \(M_7=I_7\)
on the period, and \(Y=X\cap(K+J_h)\), where \(K=I_b\)
there, \(b=10\) or 8, both extended periodically.
Its relative length is
\(\sum_{j=7}^{b-1}(1-|h-j/7|)_+\), the exact finite tag
pulse formula above. The displayed counts are per residue
coefficient lane; using the entire rank-seven monic carrier as
unit divides by seven.

This comparison uses actual finite monic lanes and their marked
primitive maps; direct sums can be taken on the already proven
finite interval blocks. It does not construct local-global
completion, descend arbitrary tensor products in CP121-C, or
make the general Ulam arithmetic-shtuka existence assertion.

In particular the dyadic ghost system is pro-zero across fractional
steps: a shift of seven cutoff ticks kills the image, although
each sufficiently deep individual module has length seven.
It supplies no nonzero compatible tower in the inverse limit.
Conversely a retiming that corrects one physical rail is not
automatically a retiming of the joint graph. For instance
\(U:I_4/I_N\to I_5/I_{N+1}\) is an isomorphism with its cutoff
retimed by one tick, but full-pair totals must then move to \(I_8\).
Scaling only the short coordinates of an old \(B=0\) coherent
row by \(U\), with \(e_4=U^4,e_5=-U^6\) and opposite
\(b\) partners, leaves total zero while its \(P\) becomes
\((U-1)U^6\). It first survives at \(N=7\). This is a proposed
differential scaling, not the genuine carried \((23)\) action.

[Exact finite controls](../../computations/check_cp386.py) check the corresponding marked matrix and phase identities. The limit-rank and periodic specializations use the written proofs.
