# Hidden sources and the minimum lower-window record

Use the [actual lower common-grade window of CP399](multi-grade-selective-window.md), with all ordered tags and a single absolute grade in $(b-f-D,b+f-D]$. We observe the union of selected physical two-positive words and optional exact singleton prescriptions. Write $E$ for the graph of observed pairs and $C$ for the visible singleton sites. A union of two-positive conjunctions realizes $E$ without leaking any singleton in these active rows. The question is whether one shared linear record reflects each marked intersection **after** applying the visible sum, even when each local image has a different representative. This is stronger than computing the image of one fixed intersection.

## Exact criterion, including arbitrary tag mixing

Apply the integral shear $z_H=H$, $z_L=L-x$ on each origin/arm and ordered tag, where $x$ is that tag's singleton source. In the lower window every actual stage is free or sets the entire tag block of one named deviation port to zero. All four such individual probes are available on every observed word. Write $X_i$ for the source sum, $z_p$ for the sum on one deviation port, and $Y_e=X_i+X_j+\sum_{p\text{ over }e}z_p$ for $e=ij$. Unobserved ports remain independent after the shear.

For a list of stages let $J\subseteq E$ be the set of closed edges, meaning all four ports are pinned for those edges. An open edge has a freely adjustable port. On the closed edges, after the visible source contributions have been subtracted, the true attainable sums are the image of the signless incidence map $Q_J$ from the hidden source coordinates: $x\mapsto(x_i+x_j)_{ij\in J}$ with visible sites set to zero. For arity at most $N$, define
$$
 I_e(N)=\bigcap_{e\in J\subseteq E,\ 4|J|\le N}\{a:a\mathbf e_e\in\operatorname{im}Q_J\},
$$
where $\mathbf e_e$ denotes the coordinate unit vector on $e$ and the empty intersection is the whole ring. Then **the least exact common quotient over the visible read** $\pi=(X_C,Y_E)$ is the image of $(\pi,(z_p\bmod I_e(N))_{p\text{ over }e})$. This holds over any commutative coefficient ring.

For necessity let $k$ lie in the kernel of any candidate common record factoring $\pi$. For a chosen closed $J$ and a port over $e\in J$, form a representative supported on that single raw six-slot deviation, copied from $k$, with all sources zero. It meets every other listed pin, while its translate by $-k$ meets the remaining pin. The apparent isolated error is $z_p(k)\mathbf e_e$, and true attainability forces it into the incidence image. For sufficiency, any common record admits representatives in the separate stages precisely as in the definition. At each pinned port its raw deviation differs from a zero-port representative by some kernel element. On every closed edge the sum of those errors lies in the prescribed coordinate ideal, so their vector lies in the incidence image. Adjust hidden source sums accordingly and then fill one independent port on every open edge. The adjusted vector has the desired visible record and satisfies all the actual pins. These arguments use raw tag blocks in the representatives but only summed errors in the output, and do not assume the shared record acts separately on tags.

The single-$J$ coordinate ideal is also easy to compute without minors: delete $e$ and solve $x_u+x_v=0$ on the other edges, with visible sites anchored at zero. Each unanchored bipartite component gives one free coefficient with alternating signs; an unanchored odd component gives one coefficient in $\operatorname{Ann}(2)$; an anchored component gives none. Evaluate $x_i+x_j$ in this description. For endpoints in the same unanchored bipartite component the ideal is $2R$ for the same color and zero for opposite colors. In the same odd or anchored component it is zero. For distinct components it is the sum of their available endpoint ideals.

## Sharp instances on the actual words

* **Triangle $01,12,02$, no visible singleton.** Through eleven stages, every closed subgraph is a forest, so the raw three sums suffice. At twelve stages the closed image is $Y_{01}+Y_{12}+Y_{02}\in2R$ and all three coordinate ideals are $2R$. The least record is $R^3\oplus(R/2R)^{11}$: twelve port residues and the three $Y$ values obey just the single parity relation, and one residue can be eliminated. It requires fourteen free linear coordinates over the integers for an integral receiver (reduce the saturated kernel modulo two), and fourteen on dyadic scalar chain rings by the minimal number of generators of the least quotient. One integral rank-fourteen realization keeps $X_1-X_0,X_2-X_0$ and all twelve $z_p$, adding $2X_0$ to one chosen port per edge. When two is invertible, the three raw sums remain exact.
* **Square $01,12,23,03$, no visible singleton.** Through fifteen stages raw rank four suffices. At sixteen the closed image is the alternating hyperplane $Y_{01}-Y_{12}+Y_{23}-Y_{03}=0$. Each coordinate ideal is zero. The least record retains sixteen port sums and three independent source-edge sums: free rank nineteen, sharp over every nonzero coefficient ring.
* **Triangle with an anchored attachment.** Keep $01,12,02,03$ and also the exact singleton $3$. Through eleven stages the raw five sums suffice. Through fifteen, the only nonsurjective closure is the triangle, with the same parity supplement. When all sixteen ports are closed, the relation is $Y_{01}-Y_{12}+Y_{02}=2(Y_{03}-X_3)$. The triangle ideals become zero and the four attachment ports have ideal $\operatorname{Ann}(2)$. The minimum quotient is $R^{16}\oplus(R/\operatorname{Ann}(2))^4$, by eliminating one $Y$ with unit coefficient. Its size over $\mathbb Z/2^h$ is $2^{20h-4}$.

The incidence images in these examples follow by successively choosing the source values along a spanning tree, then substituting the last edge. They yield arity counts because each distinct lower-window probe closes just one required port. An explicit real carriage takes the twelve marked probes and the visible triangle together by $(23)$, giving triangle $013$ and the same parity test. If the physical observation stays at triangle $012$ while only the marks move, only edge $01$ is closed: the parity obstruction vanishes. At the [actual upper grade](multi-grade-selective-window.md) the same all-hidden triangle can already fail for a pair of stages: the uncrossed $12\mid03$ quarter $12$, carry $3$, signs $(+,-)$, and the crossed stage with source $1$, mover $2$, quarter $20$, carry $3$, moving minus and outer plus suppress opposite origins of $01$. Each alone leaves a free physical target on every word; their intersection forces $Y_{01}=0$. This last example asserts the first possible failure in the upper window, not a simultaneous rank classification there.


## Upper-window supplement: one observed word

Now keep just one two-positive word \(sr\), with both singleton
sums omitted. In the actual upper window the sharp minimum free
record ranks for up to one, two, three, or four stages are
**1, 2, 10, 14**, respectively. The last record works for every
longer list too. These are counts of aggregate coordinates, not
numbers of original tag slots.

For up to two stages keep the two origin sums. The true two-stage
output is either the whole ring or zero, and it is zero exactly
when the two stages suppress opposite origins. (If some visible
port is unconstrained, it varies freely; the two complementary
internal pins on the same pair can instead leave a free source
sum.) In the zero case each stage separately allows every word
sum. A kernel vector of any exact shared record must have both
origin sums zero: form a same-record pair of representatives
by taking the kernel vector on one endpoint sector and zero on
the other. Opposite crossed suppressors impose rules on disjoint
sectors; each retained origin sum can therefore be exposed alone.

For up to three stages keep four visible port sums, the two
source sums, and the four hidden **high** port sums of the two
endpoints. For an exact finite verification over arbitrary
coefficient rings, reduce each upper stage to its constraints on
these two endpoint sectors (with all fourteen aggregate coordinates
present before taking any record). Each constraint is equality of
two coordinates or equality to zero. This uses the CP399
table for the actual grade. Passage from raw tags to this
calculation is exact: the forward direction sums the copies, and
any solution in the summed coordinates lifts independently by
using the same one tag per endpoint in every stage. For a list of
stages introduce a copy of the fourteen coordinates for each
stage and identify the retained coordinates between copies.
The true intersection instead identifies all fourteen.
Collapse equality components, removing the zero component.
The attainable physical sum is the ideal generated by the
numbers of visible first-copy ports in each remaining component.
Thus equality of the two integer gcds certifies equality over
**every** coefficient ring, including when a component
multiplicity is a nonunit. The [exact upper check](../../computations/check_source_deleted_upper_arity.py)
tests all 45 available two-endpoint signatures, all 1,035 pairs
and all 16,215 triples with repetition. All pairs have gcd 0 or 1
with exactly the suppression rule above, and all triples have
the same gcd from the ten-coordinate record and the full record.

For sharpness let \(k\) lie in the kernel of an arbitrary shared
linear record, and use raw copies below, summing only the final
visible read. A crossed stage \(G_H\) or \(G_L\) can set the
named visible high or low port of origin \(s\) to zero. A
crossed \(F_H\) ties the high port to \(x_s\); a crossed
\(B=F_L^j\) ties the low port to \(x_s\) and zeros both
hidden ports at the chosen third site \(j\). A crossed
suppressor at \(r\) sets both visible ports there to zero,
with any additional tied hidden port in its own sector.
The three stages \(G_H,G_L\) and the opposite suppressor have
true output zero. Place the corresponding raw high (respectively
low) entries of \(k\) in the provisional visible port, keeping
the other coordinates zero; subtract \(k\) at the stage pinning
that chosen port. This forces both named visible port sums of
\(k\) to vanish. Interchange the endpoints for the other two.

For the other triple constraints use the actual internal cut
\(Z\) with matching \(sj\mid rh\), quarter \(sj\), carry
\(h\) and ordered signs \(s+,j-\). It sets both visible
ports of origin \(r\) to zero there and ties \(H_j=x_s\)
in the sector of \(s\). In \(B\cap Z\) this hidden
equality forces \(x_s=L_r=0\). Add \(F_H\):
take \(v\) satisfying \(B,Z\) with all needed entries zero
except \(H_r(v)=H_r(k)-x_s(k)\) at origin \(s\).
Then \(v-k\) satisfies \(F_H\); its apparent common record
must give true sum zero. Since the visible high aggregate of \(k\)
already vanishes, this forces its source aggregate to vanish.
Instead add \(G_H\) and take \(v\) satisfying \(B,G_H\),
with \(x_s(v)=L_r(v)=x_s(k)-H_j(k)\) and hidden \(j\)
ports zero. Set the other sectors to make \(v-k\)
satisfy \(Z\) there, which is possible since \(B,G_H\)
constrain only the \(s\) sector. The unchanged opposite
visible aggregates of \(k\) are zero. The test therefore
forces the hidden high sum of \(k\) to vanish. Relabeling
gives exactly the ten necessary aggregate coordinates.

At arity four use \(B,G_H\), the crossed opposite suppressor,
and a cross with native low port at the hidden \(j\), tying
\(L_j=x_s\) while zeroing the two ports at \(h\).
Their true common output is zero. In the first three take
\(x_s(v)=L_r(v)=x_s(k)-L_j(k)\); the \(j\) ports are
zero and the \(h\) ports copy \(k\). Then \(v-k\)
satisfies the fourth stage. This forces the hidden low
aggregate at \(j\) and, by relabeling, all four hidden low
aggregates. The fourteen endpoints suffice for any list by the
same exact lifting of aggregate coordinates. Every required
list of independent sums has a primitive free section, so the
necessity kernel conditions give the stated sharp free ranks.
This supplement concerns only the single-word target, not a
union of incident words.

[Exact controls](../../computations/check_source_deleted_aggregate_clocks.py).
