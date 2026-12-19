# The compression cycle on the six marked charts

The [chosen six-chart cover](literal-triangle-marked-cover.md) permits three
different comparisons. Agreement of the literal coordinate drops is weaker
than full site transport. Requiring those drops to land on the strictly
supported lines is another, independent condition. All three are computed here
on the selected arithmetic lane, without cancelling its uniformizing monomial.

## Exact compression sequence

Write $T=\mathbb Z[\zeta_{15}][U]/(U^7-6)$ for the
[original monic order](frozen-named-receiver-obstruction.md), and $I_k=U^kR$
for the **image ideal** in any $T$-algebra $R$. Name the six middle words
$a,b,c,d,e,f$ in lexicographic order. The old positions $00,01,10,11$ in the
six charts are respectively `bcde, acdf, abef, cbed, cafd, bafe`. In that
order the old physical source is
$$
 H_i=\{(-G_i,A_i,B_i-A_i,B_i+G_i):
             A_i\in I_4, G_i\in I_5, B_i\in I_7\}.
$$
These are embedded coordinates; the three entries $A_i,G_i,B_i$ are
uniquely recovered even over a nonreduced base. On either end of the six
successive edges, the ordered word pairs are `cd, af, be, cd, af, be`, of
weights $m_e=4,5,4,5,4,5$. The short and long drops are
$(A_i,B_i-A_i)$ and $(-G_i,B_i+G_i)$. Thus on edge $e$ both drop maps have
target $P_e=\{(x,B-x): x\in I_{m_e},B\in I_7\}$. This target is not the
strictly supported line $D_e=I_{m_e}(1,-1)$.

Take the incidence difference $\Delta$ by subtracting the next chart
from the current chart on each ordered edge, and let $\Sigma$ sum the
two coordinates on all six edges. There is an exact sequence
$$
 0\longrightarrow S_R\longrightarrow\bigoplus_iH_i
  \xrightarrow{\Delta}\bigoplus_eP_e
  \xrightarrow{\Sigma} I_7\longrightarrow0,
 \qquad S_R\simeq I_4^3\oplus I_5^3\oplus I_7.
$$
Indeed, a section has one first coordinate $x_e$ per edge and one common
$B$. Its chart entries are recovered by taking $A_i$ from its short edge
and $-G_i$ from its long edge. For exactness at the edge data, the first
differences can be chosen independently: prescribe the outgoing endpoint
of each edge and set its incoming first coordinate to zero. Differences
of the edge sums are $B_i-B_{i+1}$. These can be assigned arbitrarily
subject to zero total, by recursion around the cycle. Finally an individual
edge sum can be any element of $I_7$.

The image of compatible sections *inside the individually chosen edge
data* has quotient $I_7^5$; this is not the cokernel of $\Delta$ above.
Requiring the two drops of a section to land in the respective lines
$D_e$ amounts to $B=0$, so the strict-drop quotient is exactly $I_7$.
In contrast, requiring each full chart section to be in the images of both
strict **inclusions** gives zero because the two support pairs are disjoint.
Full transport along the old site arrows imposes equality of all three
short first coordinates and of all three long first coordinates: site
permutations carry the four ordered positions to their transported
positions, hence preserve the three chart parameters. The full-transport
submodule is $I_4\oplus I_5\oplus I_7$ and its quotient in $S_R$ is
$I_4^2\oplus I_5^2$. No equality of the two tagged copies of a physical
pair is imposed.

## The old reciprocal marks distinguish the strict condition

For the two old projected read columns $Q_0,Q_1$ with labelled output
rows $A_0,A_1$, the ordered short-edge words belong to $(Q_1,A_0)$
and $(Q_0,A_1)$, both at reciprocal depth $U^{-4}$; the long-edge words
belong to $(Q_0,A_0)$ and $(Q_1,A_1)$ at $U^{-5}$. These are the old
[read positions](two-q-ports-native-ray-router.md), transported with
their reciprocal rows. Align the sign of the second reading. Over
$T$ the marked pair is $(U^{-m_e}x_e,U^{-m_e}(x_e-B))$: each reading
matches its corresponding reading across the edge by the chosen site
move and its contragredient transport. Comparing the two readings
**within** the edge tests a different condition. A common integral
normalization is to scale the old functionals by $U^5$; the difference is
$UB$ on a short edge and $B$ on a long one. The joint test detects $B$
exactly without dividing in $R$.

At $p=2,3$ and integer depth $h\ge 2$, short edges alone miss precisely
the last layer generated over the coefficient ring by $6^{h-1}U^6$.
At depth one the whole physical section is already strict: $U^7=6=0$.
Nevertheless, reducing pre-divided representatives in the full ring
would give $U^3$ and $U^2$ for the zero physical section represented
by $\beta=1$ and $\alpha=\gamma=0$. Intrinsic inverse-normalized values
are classes modulo $\operatorname{Ann}_R(U^{m_e})$, in which both are
zero. An extra stored representative is not a function of the embedded
section.

## Finite depth and the base-change map

In the monic order with Apéry basis $1,U,\ldots,U^6$, write $k=7q+a$,
$0\le a<7$. Multiplication by $U^k$ has image $6^{q+1}$ in slots $j<a$
and $6^q$ in slots $j\ge a$, independently in each coefficient lane.
For a coefficient factor of rank $r$ over $\mathbb Z_p$, the base-$p$
logarithm of $|I_k|$ at integer depth $h$ is
$$
 r\bigl((7-a)(h-q)_++a(h-q-1)_+\bigr)
$$
at $p=2,3$, and $7rh$ at every other prime where $U$ is a unit.
The full coefficient rank is eight; at 2 the two completed factors have
rank four each, and at 3 the single completed factor has rank eight.
These are computations in the specified monic order, not a substitution
of its normalization. In particular the strict-drop quotient first
appears at depth two at both bad primes and has order $p^{7r(h-1)}$.
The asserted short-mark kernel follows from the same slot mask: all
non-wrap coordinates must vanish under multiplication by $U$; in the
wrap coordinate the annihilator of $6$ is $6^{h-1}$.

The abstract tensor $S_T\otimes_T R$ maps onto the embedded $S_R$
with kernel
$\operatorname{Ann}_R(U^4)^3\oplus\operatorname{Ann}_R(U^5)^3
 \oplus\operatorname{Ann}_R(U^7)$ in ideal-generator coordinates.
Indeed each integral ideal $U^kT$ is free on $U^k$ and contributes
exactly its image $I_k$ after applying the embedding. Thus every finite
embedded section lifts, despite the possible nonfaithfulness of
abstract tensor reduction. At bad-prime integer depths the abstract
annihilator modes for these exponents disappear upon one reduction:
a coefficient divisible by $6^h$ in depth $h+1$ maps to zero at depth
$h$. In contrast the physical strict-drop quotients $I_7$ have
surjective transition maps and nonzero inverse limit. The depth-one
vanishing of that quotient is not a transient-ghost phenomenon.

The [exact checker](../../computations/check_six_overlap_cycle.py)
checks the finite slot masks, incidence differences and old read
positions. This gives an integral gluing statement only for the chosen
six charts and their specified compression diagram, not for the
native preselection, arbitrary alphabet changes or real comparison
metrics.
