# A shared projected branch for two physical tensor matchings

This is a marked arithmetic comparison on one existing neutral row
of the [CP-274 word coordinates](all-six-coordinate-restrictions.md),
not a simultaneous recalibration of the original real grades. We
place the [selected branch of CP-364](two-cycle-selected-branch-atlas.md)
as a declared mark and transport its coefficient tuple with the
actual site relabeling. Keep the two projections' names and
reciprocal maps, not just their images.

## A literal overlap and its reciprocal

Let $M=01|23$, $N=02|13$, and use the actual site move
$\sigma=(1\ 2)$ on the common indexed word and transported fill
labels. It sends site shifts $(3,0,3,0)$ to $(3,3,0,0)$, so the
selected phases remain $(0,3,3,6)$. Keeping the shifts fixed while
changing the matching would give a different arithmetic construction.
In matching order the four middle words have the old coefficients
$$
 (-U^5g,\ U^4a,\ -U^4a+U^7b,\ U^7b+U^5g),
 \qquad U^7=6 .
$$
The two literal middle supports share exactly
$w=0110$ and $\bar w=1001$, fixed individually by $\sigma$.
Write $d=w-\bar w$, and let $T$ be the original marked branch
order. Intersecting both sources with their common literal support
gives exactly $D=U^4Td$: vanishing of the first and fourth
coordinates forces $U^5g=U^7b=0$, without cancellation. Compressing
each source first instead produces $U^4Td+U^7T\bar w$. Neither true
graph section lies nontrivially on the shared two words, because
neither full graph row is contained there.

Use $Q_{q_B|b_1}=q_Bb_0^\vee$ for the read of $b_0$ with complementary
kernel $b_1$, and $Q_{q_B|b_0}=q_Bb_1^\vee$ for the other. These are
the named maps of the [two projected receivers](two-q-ports-native-ray-router.md).
On $D$ the two reads identify its generator with the corresponding
signed $U^4$ generator of a projected row. Restricting the two
old reciprocal coordinate reads gives the signed copies of
$U^{-4}(w^\vee|_D)$, evaluating to $1$ on $U^4d$ up to the indicated
read sign. The other coordinate reads restrict to zero. This is
a common projected branch with exact same-tag evaluation. At finite
depth retain the normalized reciprocal presentation; no inversion
of a nilpotent branch parameter is intended.

## Stationary projections need a larger support

In the two middle supports write
$$
 (m_0,w,\bar w,m_1)=(0101,0110,1001,1010),\qquad
 (n_0,w,\bar w,n_1)=(0011,0110,1001,1100).
$$
The four supported maps project to the particular middle, apply
its actual named graph retraction, and reinclude. They do not act
as the identity on the discarded words. For the $b_0^\vee$ reads,
the composition in order $N\circ M$ minus $M\circ N$ takes $U^4d$
to $U^4(m_1-n_1)$. For the $b_1^\vee$ reads it gives
$U^4(n_0-m_0)$. These are primitive order defects on the actual
word labels at all positive dyadic and triadic depths.

The least support containing the old inputs and stable for the
four read maps is $U^4T$ times the span of
$$
 d,\quad w+m_0,\quad\bar w+m_1,\quad w+n_0,\quad\bar w+n_1.
$$
Applying the four reads to $d$ produces the four signed sums;
they have five unit pivots together with $d$. Every read takes a
displayed generator to zero or to another one with its sign,
and both old inputs lie in this span (for example
$m_1-m_0=(\bar w+m_1)-(w+m_0)+d$). If the two original literal
middle masks must remain stationary too, the $N$ mask sends
$w+m_0$ to $w$; subtraction now isolates all six individual words.
Thus the least support with both masks and all reads is $U^4T^6$.
The old literal bit selector gives the same obstruction by sending
$d$ to one word.

The original separate receiver profiles are $(5,4)$ and $(4,5)$
in branch powers; applying the four supported maps widens each to
$(4,4)$. Pairing the enlarged profile with its named original
reciprocal requires exactly $U^{-1}T$, one layer at both 2 and 3.
For example apply the $M$ $b_1^\vee$ read to the first commutator
and evaluate that $U^4$ coordinate against its old $U^{-5}$ read.
This price is forced by the literal maps, not a rescaling of the
unchanged common line. The proof does not identify this stationary
hull with an old full real frame.

**Check.** The [exact word and lattice checker](../../computations/check_two_physical_matchings.py)
tests both named orders, the support spans and the finite
monic branch reductions.
