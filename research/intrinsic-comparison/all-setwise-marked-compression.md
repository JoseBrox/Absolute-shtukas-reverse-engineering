# Setwise marked overlaps and the dyadic intersection with full transport

Add all the allowed setwise site moves of the
[marked 24-state cover](literal-triangle-marked-cover.md) to the
[pointwise incidence calculation](all-pointwise-marked-compression.md).
Keeping the underlying words the same is no longer equivalent to
following the two ordered positions of the transported chart.
The new literal gluing calculation has no reversal-specific dyadic defect by itself.
The defect occurs when we require it **and** full site transport.

## Literal gluing and arrow transport are different equations

Use the old $T=\mathbb Z[\zeta_{15}][U]/(U^7-6)$ and, over a
$T$-algebra $R$, the physical images $I_k=U^kR$. At each chart and
each edge type the literal pair is $(x,B-x)$ in the old ordered
positions, with $x\in I_4$ or $I_5$ and $B\in I_7$ the shared
chart total. On each physical pair choose a fixed first word.
If the old slot first word is the opposite one, replace $x$ by
$B-x$ for this comparison only. This is an integral involution
since $I_7\subset I_5\subset I_4$. In this gauge physical equality
is ordinary signed incidence for the newly oriented first word
and separately for the total. If instead comparing each individual
pair **after** its site arrow, its ordered first value is the one
that agrees. Neither uses the noninvertible centering $2x-B$.

Every setwise move preserves the depth and the transported ordered
positions. Relative to the fixed physical order, two keep and
two reverse the pair at each source. On each physical pair and
weight the four source states are joined to all four target
states, giving one $K_{4,4}$. It joins the two old $K_{2,2}$
squares, one for each choice of old first word. The whole graph
is connected with 24 states and 96 edges. Thus for literal
gluing (and equally for the separate arrow-ordered port complex),
spanning forests give
$$
 H^0=I_4^3\oplus I_5^3\oplus I_7,\qquad
 H^1=I_4^{27}\oplus I_5^{27}\oplus I_7^{73}.
$$
Each $K_{4,4}$ contributes nine independent cycles. There is no
reversal monodromy: the reversal across an edge is the difference
of the endpoint orientations. The old reciprocal rows travel
with their positions and contragredient marks; using the first
physical word is a comparison coordinate, not a renaming of
those reciprocal marks.

A CP-370 pointwise section extends to the new literal gluing if
and only if $x^++x^-=B$ on the two old squares for each pair and
weight. For transported-port equality the condition would instead
be $x^+=x^-$. Both restriction images are split injections of
the corresponding sections into the pointwise sections with
quotient $I_4^3\oplus I_5^3$. Their further restrictions to the
original seed six-cycle are separately isomorphisms: that cycle
samples one square in each pair and weight. Cokernel restriction
to the pointwise complex is split onto, with kernel
$I_4^{21}\oplus I_5^{21}\oplus I_7^{48}$, by retaining its two
independent square periods per pair and weight and extending its
whole-graph spanning tree. The orientation change on an old minus
square can mix the port period with its own total period; it is
invertible, not an identification.

The physical finite $H^0,H^1$ are images of their abstract
tensors, with kernels the corresponding sums of
$\operatorname{Ann}_R(U^k)$. At bad primes their sizes, per
coefficient lane at integer depth $h$, have base-$p$ logarithms
$49h-34$ and $889h-754$ by the old cyclic masks; at good primes
these are $49h$ and $889h$.

## The true intersection with parallel full charts

Full site-parallel transport is stronger than port equality: it
identifies the whole transported chart and gives one common
ordered short coordinate $A$, one long coordinate $L$, and one
total $B$ for the connected graph. It does not by itself imply
literal overlap across a reversing move. Requiring both yields
$2A=2L=B$. Put
$$
 D=I_5\cap (I_7:2)=I_7+3I_5,\qquad K_4=I_4\cap\operatorname{Ann}_R(2).
$$
The equality follows from $z=3z-2z$ and $6I_5\subset I_7$.
The intersection is exactly $D\oplus K_4$, by
$L=z$, $B=2z$, $A=z+k$. Its strict part ($B=0$) is
$(I_5\cap\operatorname{Ann}_R(2))\oplus K_4$.
For the weaker condition combining *only* the two port
equalizers, the coordinates of the distinct pairs remain
independent: the analogous intersection is
$D\oplus K_4^3\oplus(I_5\cap\operatorname{Ann}_R(2))^2$.
Do not confuse it with full site-parallel transport.

On the monic integral order there is no 2-torsion and the entire
intersection reduces to the $D_R$ summand on reduction. At odd
primes that is the whole physical intersection. At 2 there are
new finite modes: at depth one $K_4=I_4$ has three nonzero
coefficient slots, and at every higher integer depth $K_4$
is $2^{h-1}R$ with seven slots per coefficient lane. These modes
are exactly the cokernel of reducing the **integral intersection**.
They die from one depth to the preceding one, unlike the physical
strict-drop obstruction in CP-369. For example at depth one take
$B=L=0$ and common $A=U^4\ne0$ on all charts. Both requirements
hold at that depth and no integral intersection can reduce to
it. This explicitly locates the failure in taking the
intersection, not in either chart gluing separately.

Conversely, using $2x-B$ instead of the two physical coordinates
can hide a real failure: with $B=0$ in depth one, put $U^4$ on
the `cd`-first pointwise short square and zero on its opposite. The
actual arrow `0123 -> 1302` swaps `c,d` while keeping the old
positions: the same physical word uses different old read tags at
the two endpoints. The centered
values are all zero, but reversing arrows fail literal equality.
The [exact checker](../../computations/check_all_setwise_cover.py)
builds all allowed permutations and tests their arithmetic in the
original monic residue images.

**Additional Lean check.** The [Lean finite atlas certificate](../../computations/formal/cp371/FiniteSetwiseAtlas.lean) checks the ordered states, 96 arrows, port blocks, and pointwise reachability. It does not formalize the arithmetic incidence quotient.
