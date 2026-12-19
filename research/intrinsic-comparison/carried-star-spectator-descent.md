# Actual carried spectator cuts and the two missing star overlaps

Use the physical word labels, row indices and fill registers of the actual
[CP276 disjoint placement](full-six-two-disjoint-standalone-parities.md),
[CP308 carried marks](full-six-disjoint-quarter-products.md) and
[CP388 four-star incidence](four-star-incidence-descent.md).
This is a fixed named neutral one-token slice, not a simultaneous
calibrated extension by all third colors of the original 207 marks.

## Two actual spectral masks

Write \(a,b,c,d\) for \(1000,0100,0010,0001\).
The old slate has 3,750 rows per word; these four cells have no
targets or incidence compensators, and have 936 source indices each.
Mirrored indices within each pair leave at least
\(3750-2\cdot936=1878\) common neutral indices. Choose one and
take the all-plus scalar-fill sheet. At those coordinates the raw
incidence and packet scores vanish, and the active singleton shear
does not move the neutral indices. The literal zero-based site swap
\((12)\) carries \(01|23\) to \(02|13\), carrying the register and
fill names; the all-plus sheet is fixed.

Let \(\mu=p+4q\) in the old score parameters, with \(0<\mu<1\),
and write \(f>0\) for the singleton fill.
The old raw singleton \(U_A^{++}\) has score \(f\) when the token
is in \(A\) and \(f-2\mu\) otherwise. Its upper cutoff at
\(f-\mu\) therefore selects \(X=\{a,b\}\) for \(A=01\)
and \(Y=\{a,c\}\) for the carried block \(A=02\).
The old convolution \(U_A^{++}*J_{A^c}\) instead has scores
\(f-2,f-2\mu\) respectively and selects the opposite two-word
support at \(f-(1+\mu)\).
The disjoint product \(Q_{++,++}\) has a scalar score
\(2f-2\mu\) on all four words and is retained at its own grade.
These are different old marked flags and different cutoffs.

## A shared visible word is not enough

For a support \(Z\) let \(C(Z)\) be the fresh augmented four-star
complex restricted strictly to \(R^Z\) over a commutative ring \(R\).
At face \(I\) take the actual intersection of the stars
\(A_i=\{2x_i=\sum_jx_j\}\) over \(i\in I\) on this support.
Use the restricted physical even-total lattice as augmentation.
Put \(J=\operatorname{Ann}_R(2)\) and \(U=X\cup Y\).

On two words, the visible stars repeat the graph line and the
hidden stars the antisymmetric line. Their true intersection is
retained, so collapsing duplicate charts gives the exact
two-subspace augmented complex. But on \(X\cap Y=\{a\}\) all
upper star terms are zero and the augmentation is \(2R e_a\).
The degreewise sum \(D=C(X)+C(Y)\) in \(C(U)\) thus has only
\(H_0(D)=2R e_a\), by the exact sequence from the degreewise
intersection. Its physical augmentation is the full even-total
lattice of the three visible words. The nonzero class concerns a
relation among the local lifts, not failure to attain that target.

## The exact repair uses two kinds of overlap

Use \(p_0=e_a+e_b,q_0=e_a+e_c,r=e_b+e_c\),
\(u=e_a-e_c,v=e_a-e_b\), and \(K=Jp_0+Jq_0\).
At degree zero the four stars on \(U\) are spanned respectively
by \((p_0,q_0),(p_0,u),(q_0,v),(u,v)\), all supplied by the
two patches. Each triple and quadruple overlap is \(K\), covered
by \(Jp_0\) from \(X\) and \(Jq_0\) from \(Y\).
At degree one pairs \(ab,ac,bd,cd\) give respectively
\(Rp_0,Rq_0,Ru,Rv\) plus \(K\), also covered.
The patches supply only \(K\) on pair \(bc\) inside \(Rr+K\),
and only \(K\) on pair \(ad\) inside \(R(u-v)+K\).
Consequently \(C(U)/D\) is concentrated in degree one, with two
copies of \(R/J\). Representatives are
\(G=[bc]r\), the actual literal graph, and
\(B=[ad]\,(u-v)\), the actual complementary antisymmetric intersection
row, not the shared literal parity on \(ad\).

Orient \([ij]\) from \(i\) to \(j\).
For \(G\) the boundary at \(b\) is \(-p_0+u\) and at \(c\)
it is \(q_0-v\). For \(B\) the boundary at \(a\) is
\(-p_0+q_0\) and at \(d\) it is \(u-v\).
Each has \(X\)-part augmentation \(-p_0-v=-2e_a\), with the
opposite \(Y\)-part. The connecting homomorphism gives exactly
\[
 0\longrightarrow H_1(C(U))\longrightarrow (R/J)^2
    \xrightarrow{(s,t)\mapsto-2(s+t)e_a}2Re_a\longrightarrow0.
\]
Adding either missing overlap suffices to repair the shared relation.
Adding both produces the actual cycle \(G-B\).
A third actual bare singleton cut, carried by \((02)\) at the same
grade, gives \(Z=\{b,c\}\) and supplies both rows: one as a
visible parity graph and one as a hidden antisymmetric intersection.
Thus \(C(X)+C(Y)+C(Z)=C(U)\). A rule that retains only the marked
parity edges still lacks the second row.

At odd prime depth \(h\) the shared relation and resulting cycle
have length \(h\); at two each has length \(h-1\).
Under a true permutation each literal row, threshold and incidence
orientation is carried together. No identification of untransported
grades or arbitrary mixed calibrations is asserted.

## An active source quotient in the old matching

Separately use the [CP283 mirrored CP276 ledger](full-six-disjoint-folded-rechart.md)
in the original \(01|23\) matching. For each of the four physical
sources with just a mover’s partner plus, choose complementary
corner minus-minus, minority role zero (the partner), ordinary
selector \((+,+,+)\), copy ordinal zero, **both** ordered outside
lists, and the all-plus fill sheet. Each such source descriptor
has 16 copies before fixing its ordinal. The two targets keep the
mover name, outside order and side; the eight packets have disjoint
target pairs. In the two phases of the common gauge the outer
partner label is plus in both. The old selector therefore gives
status one in both, so on this packet the common gauge sends
\(s\mapsto s+t_H+t_L\) and fixes the targets.

For the actual common \(Q_{++,++}\) write \(F=2f\) for the fill
term. Its raw source and target scores in the gauge-removed coordinates
are \(S_0=F-2\mu+2a_0\) and \(T_{H,L}=F-a_0\pm4p\), where
\(a_0\) is the old ordinary source amplitude. The verified old gap
\(S_0-T_L=2p+3a_0-8q\) lies strictly between zero and \(8p\).
At \(T_L<\tau\le S_0\) the actual upper cut therefore contains
\(t_H\) and \(s+t_H+t_L\) on each packet. Its intersection
with the old source support is zero: every selected source uses
a unique excluded old low target with unit coefficient. Projection
to the old sources is onto, with kernel the actual high target step.
It identifies the primitive source quotient, with basis
\([s+t_H+t_L]\), not the strict intersection. Above \(S_0\)
projection is zero, and at or below \(T_L\) strict source support
returns. All tests are by unit pivots at every prime and depth.

The actual matching-preserving \(D_8\) moves the order-tagged
packets. Reflection of the other matched block fixes a physical
source word and swaps its two outside-list orders. A preselected
order is not an invariant four-word system. Instead both the
primitive diagonal (add the two copies) and the wordwise quotient
(identify the two copies) yield calibrated four-word receivers
with the usual \(D_8\) action; the CP388 repair transports on
either. Their natural comparison is \(2I_4\), and the quotient
has no equivariant section at two: in a fixed source word the two
coefficients of any invariant lift must agree, hence project to
twice a scalar. Mixing other words does not alter this
same-word requirement. This dyadic receiver comparison is
different from the strict support obstruction, which is already
a unit obstruction at every prime. There is no active
\(S_4\) claim, and the cross-matching cuts above stay on the neutral
slice.

[Exact controls](../../computations/check_carried_star_spectator_descent.py)
test the prescribed thresholds, physical finite intersections,
and signed connecting columns on nine rings.
