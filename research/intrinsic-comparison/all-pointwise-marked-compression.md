# Integral gluing on all 24 pointwise-marked states

The chosen [six-chart compression cycle](six-cover-compression-cycle.md)
uses one pointwise arrow per step. In the full pointwise transportation
graph of the [marked cover](literal-triangle-marked-cover.md), these
linear gluing tests split into twelve squares and one larger graph.
The extra square tests are not implied by checking only sums of
physical overlap coordinates.

## The exact incidence complex

Use the original six literal middle words, and chart state $p$ for each
site permutation, with the old four positions carried in order. There
are 24 states, eight for each of the matchings $01|23,02|13,03|12$.
From each state keep both pointwise arrows going to the next matching
in this cyclic order. On the three successive pairs these are
$(12),(03)$, then $(23),(01)$, then $(13),(02)$. This gives 48 distinct
oriented edges. Do not identify different copies of an edge by name.

Over a coefficient algebra $R$ of the original monic order
$T=\mathbb Z[\zeta_{15}][U]/(U^7-6)$ put $I_k=U^kR$ in the actual
ambient. The source at $p$ has physical coordinates
$(L_p,A_p,B_p-A_p,B_p-L_p)$ with independent entries
$A_p\in I_4,L_p\in I_5,B_p\in I_7$. On a short edge the ordered
positions are $01,10$ and on a long edge they are $00,11$, on **both**
ends. The two words are fixed pointwise by the site move.
In first-coordinate and total coordinates, the actual incidence
difference at $p\to q$ is
$$
 (x_{p,m}-x_{q,m},\ B_p-B_q),\quad
 x_{p,4}=A_p,\quad x_{p,5}=L_p .
$$
The old reciprocal row and column tags are transported, not folded:
short positions have $(Q_1,A_0),(Q_0,A_1)$, long positions have
$(Q_0,A_0),(Q_1,A_1)$. Their signs and their exponents do not change
within that ordered overlap.

Split each state into its short and long ports for the first-coordinate
part of the differential. The two choices of move on a fixed pair
are disjoint transpositions $a,b$. The resulting component on that
port has two source states $p,abp$ and two target states $ap,bp$:
it is a $K_{2,2}$ with no ordering holonomy, since $(ab)^2=1$.
For each pair there are two short and two long squares, labelled by
the first overlap word. Globally this is six squares of each
weight. The $B$-coordinate lives on the connected whole graph, not
on the split ports. For a graph with coefficients in any module,
vertex constants give the incidence kernel on each connected
component; cycle periods in the edges outside a spanning forest give
the cokernel. This follows by successively integrating edge
differences along the tree, with no division. It gives
$$
 H^0=I_4^6\oplus I_5^6\oplus I_7,qquad
 H^1=I_4^6\oplus I_5^6\oplus I_7^{25}.
$$
Here $H^1$ is the cokernel of the actual difference map, not the
quotient of arbitrary edge data by the **image of sections**. Strict
drops erase the common $I_7$ in $H^0$. Full site transport instead
identifies all short coordinates and all long coordinates, retaining
that common $I_7$; its quotient inside $H^0$ is $I_4^5\oplus I_5^5$.

## Local and global obstructions

A single edge value $(U^4,-U^4)$ on $0123\to0213$ (the ordered
\(cd\) square) and zero elsewhere passes all edge-total tests but
fails the first-coordinate period on that square.

The 25 total-coordinate periods have another distinct decomposition.
First there are twelve local square periods. If they vanish, solve
for local $B$ potentials on every square. The two local values at a
chart must agree after one constant is added per square. The resulting
graph has one vertex per short or long square and an edge per chart
state. It is $K_{6,6}$ minus the three $K_{2,2}$ blocks for equal
physical pairs: for different pairs their shared chart matching has
exactly one state for each choice of first word at the two ports.
This also follows by carrying the four ordered words under all site
permutations. The graph is connected, with 12 vertices and 24
edges, so its independent remaining period tests number 13.
These tests can be assigned arbitrarily after the local tests pass:
give each short incidence potential zero and prescribe the long
incidence potentials independently.

For a concrete macro four-cycle use the states $0123,2301,1032,3210$.
Its short \(cd\) ports have opposite first words and so do its long
\(be\) ports. Set the long-square potential at state $0123$ to $6$
and all other local potentials to zero. This prescribes total $-6$
on precisely the two original incoming arrows $0321,2103\to0123$.
Each local square passes, but the macro cycle has period $\pm6$,
visible at integer depth two at both 2 and 3.

## The seed restriction and finite depth

The CP-369 six-cycle visits one square in each pair and weight.
On $H^0$ its restriction is split onto, with kernel
$I_4^3\oplus I_5^3$, and on full parallel sections it is an
isomorphism. On $H^1$ it kills the port-square factors and projects
the total-coordinate factor onto the period of the seed cycle.
Extend five consecutive seed edges to a spanning tree to see a
split surjection to $I_7$, with kernel
$I_4^6\oplus I_5^6\oplus I_7^{24}$. Thus one chosen cycle can be
extended, but its period does not certify the full graph.

In the original monic order, $U$ is regular. Spanning-tree
integration uses entries $0,1,-1$; the abstract tensors of these
integral kernel and cokernel modules map onto the corresponding
embedded finite modules with kernel a copy of
$\operatorname{Ann}_R(U^k)$ for every indicated $I_k$ summand.
By the old Apéry masks, at integer bad-prime depth $h\ge1$
the base-$p$ logarithms of the physical orders per free coefficient
lane are $91h-61$ and $259h-229$ respectively, and the tensor
kernels have lengths 61 and 229. At good primes the physical
lengths are $91h,259h$ and the kernels vanish. This statement
concerns images in the old monic order, not normalization or
arbitrary setwise transport.

The [exact checker](../../computations/check_all_pointwise_cover.py)
builds the ordered states, typed edge maps, square and macro graphs,
and checks the witnesses and 8,064 finite incidence columns.
