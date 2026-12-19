# The literal triangle of three matching frames

Use the actual CP-274 site permutations on one annotated word
lane, and the [selected arithmetic presentation](two-cycle-selected-branch-atlas.md)
of [the two-matching comparison](two-physical-matchings-marked-overlap.md).
This is a marked arithmetic result, not a simultaneous calibration
of all original numerical observations.

## The three edges

Write $(a,b,c,d,e,f)=(0011,0101,0110,1001,1010,1100)$, and
$T=\mathcal O[U]/(U^7-6)$. In the order $E_{00},E_{01},E_{10},E_{11}$,
the matching charts $M=01|23$, $N=02|13$, $K=03|12$ have words
$(b,c,d,e),(a,c,d,f),(a,b,e,f)$, respectively.
The transporting site maps from $M$ are the identity, $(1\ 2)$
and $(1\ 3\ 2)$, with the coefficient tuples moved too.
In each chart the selected source is
$$
 (-U^5\gamma,\ U^4\alpha,\ -U^4\alpha+U^7\beta,\
 U^7\beta+U^5\gamma).
$$
Zeroing the omitted coordinates gives $U^4(E_{01}-E_{10})$ on the
off-diagonal pair and $U^5(E_{00}-E_{11})$ on the diagonal pair,
without cancelling any $U$. The full common lines are therefore
$U^4(c-d)$ on $MN$, $U^5(a-f)$ on $NK$, and $U^5(b-e)$ on $KM$.
The corresponding drop-row compression also retains $U^7$ on the
second word. The triple literal support is empty.

Write $Q_r=q_B b_r^\vee$ for the read of $b_r$ along $b_{1-r}$.
On a diagonal difference the two read outputs have signs
$(+e_0,-e_1)$; on an off-diagonal difference they are $(-e_1,+e_0)$.
The original projected reciprocals give units on the normalized
common generator on $MN$ and $NK$. On $KM$, matching by contributing
word and aligning signs still yields $1$ on the longer $M$ side
and $U$ on the shorter $K$ side. One layer must be added to the
short-side reciprocal (from $U^{-4}$ to $U^{-5}$) for a full common
evaluation. Keeping its whole original short-side input then
requires exactly $U^{-1}T$. Each vertex has one short and one long
incident edge; having all three edge weights match would require
an even number of short incidences. Thus one mismatch is unavoidable
and the displayed comparison attains one.

## Two different loop obstructions

A site permutation carrying one matching to the next while
preserving their common literal two-word set fixes the third
matching: the equal-bit blocks of either word determine that
third matching. Its induced matching permutation is a transposition
and it is odd (the kernel of $S_4\to S_3$ is even). Three such moves
have odd return. The pointwise-fixing choices $(1\ 2),(2\ 3),(1\ 3)$
return by $(2\ 3)$, exchanging actual read/tuple positions.
For the original tuple $(3,0,3,0)$ the permutations preserving its
two value-classes and the original matching are the identity and
$(0\ 2)(1\ 3)$, both even. The edge-preserving loop therefore cannot
even preserve the coefficient tuple. The canonical inverse return
does close the transported charts, but it does not fix that last
literal overlap.

Separately, use the actual supported retractions, zero outside their
own middle. Start on the named $N$ $b_0$ output
$g=Q_{N,0}(U^4(c-d))=-U^4(d+f)$. The ordered loop
$K$ $b_1$, $M$ $b_1$, $N$ $b_0$ gives successively
$-U^4(e+f),-U^4(d+e),g$. Reversing the two neighbour reads, with the
same final $N$ return, kills $g$ on the first step. The actual
reciprocal on the returned $N$ read gives a unit difference; the
intermediate widened $M$ read evaluates to $-U^{-1}$ against its
old reciprocal. This is projection order, not permutation parity.

## Least stationary supports and dual prices

The six named graph outputs are the sums
$(b+c,d+e),(a+c,d+f),(a+b,e+f)$.
Starting with $U^4(c-d)$, the four $M,N$ reads force their sums,
and the two $K$ reads of those outputs force its two sums.
Their differences, together with $c-d$, span the zero-sum submodule
by a unit-pivot spanning tree. One graph sum has total 2. Hence
the least stable support is $U^4$ times the six-coordinate parity
lattice (coordinate sum in $2T$). All three original inputs lie
in it, and every read output is in it. The literal $M$ mask sends
$a+c$ to $c$; retaining the masks therefore forces the full
$U^4T^6$. Over $T$ the extra quotient is $T/2T$; in reduced images
it is $U^4T_{p,h}/2U^4T_{p,h}$, not an expression obtained by
cancelling $U^4$. On the dyadic monic branch its length is 3
at depth one and 7 thereafter, per coefficient residue lane,
and it is zero at odd primes.

The old projected reciprocals require $U^{-1}T$ on the widened
profiles. By contrast the dual of the parity hull is
$U^{-4}(T^6+\tfrac12T\sum e_i^\vee)$, obtained from the basis of
differences and one doubled column. Keeping that new dual after
adding the masks needs precisely $\tfrac12T$ evaluation. For
example the half-total functional on the masked $a+c$ yields
$1/2$. These are two different evaluation comparisons; neither
is fractional division in a nilpotent finite ring.

The [exact loop checker](../../computations/check_three_matching_triangle.py)
uses the six literal words, actual source orders and named reads.
