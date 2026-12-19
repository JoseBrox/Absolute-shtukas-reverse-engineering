# Three partner isomorphisms on the original degree-one graph component

On \(209/210\) of the original degree-one graph component in each sign, a single retraction \(q_1\) gives the three isomorphisms
\[
  q_1:P_3\longrightarrow X_1,\qquad
  q_1:P_5\longrightarrow X_1,\qquad
  q_1:P_7\longrightarrow X_1
\]
over \(\mathbb Z\), while commuting with both unchanged natural retractions \(q_2,q_4\). It preserves the literal carried sublattices. The construction uses the original charts, flags, and calibrated weights. This is a joint statement about three restrictions of the *same* \(q_1\), not three separate choices of maps. It does not assert partner isomorphisms for \(q_2\) or \(q_4\), nor a comparison on all the original components.

## The physical chart orbits

The template is the root lattice of the complete graph on the five affine vertices \(0,1,2,4,8\). Each edge gives its original active root line. Among the inactive labels only \(15\) is full; the other inactive cuts are zero. In either sign there are \(20{,}160\) uniformly weighted raw linear pullbacks over \(\mathbb F_2\). The charts fall into \(5{,}040\) free orbits of size four by the physical shears \(1\mapsto1+v\), \(v\in\langle2,4\rangle\). Within such an orbit the four labels \(1,3,5,7\) are translated by \(v\). The shears fix all labels in the original carried hyperplane \(K_1\).

Write \(\phi\) for the integral vertex potential at the first physical coordinate. It is the same on the four charts. Its kernel is the direct sum \(V_0=V_{0,0}\oplus V_{0,1}\) of the two within-fiber root lattices. The active carried root lines lie in those lattices and are the same in all four copies. Choose an integral splitting vector \(u_\sigma\) with \(\phi(u_\sigma)=1\) on each chart \(\sigma\), by subtracting the natural projections for the active companions from a crossing root. For active head \(1\) take its own normalized root. These splittings are companion invariant, and the companions act by the same scalars on the \(u_\sigma\) coordinates.

For an active companion \(h\) with root in fiber \(r_h\), changing its shear bit changes the sign of its map from \(V_{0,1-r_h}\) into its head root line; the within-fiber part of its normalized projection is unchanged. This follows by taking differences of the literal vertex bits: the bit flips only in the second fiber and normalization removes the sign on the head's own fiber. Call this cross-fiber map effective if it is nonzero. An inactive companion is a fixed scalar on these charts.

## The retraction on the admitted orbits

On the scalar splitting coordinates, let \(H\subset\mathbb F_2^2\) consist of the charts where head \(1\) is active or full. Each partner has the translated occupancy \(H+v\). Retract the four scalar coordinates to \(H\) as follows: for \(|H|=1\) send all coordinates to its only coordinate; for \(|H|=3\) send the missing coordinate to the sum of the three; for \(|H|=2\) match the two coordinates outside \(H\) bijectively to the two in \(H\). On \(H\) use the identity. The cases \(|H|=0,4\) are trivial. These maps give unit minors on every translate of \(H\).

In the kernel \(V_0\), the head contains a full copy in at most one chart. If it contains none, set the map on every \(V_0\) copy to zero. Otherwise require at most one effective companion. Conjugate each copy by the sign on its second fiber specified by that companion's shear, which intertwines both companions with their actions in the full-head chart. Sum the resulting copies into that chart, normalizing the sign to give the identity there. It carries the actual root lines, which lie within individual fibers. Each partner with a full slot maps its single \(V_0\) copy to that of the head by an integral isomorphism. The scalar and \(V_0\) maps together make each full partner comparison triangular with unit diagonal blocks, even when an active partner root has a nonzero component in \(V_0\).

On the annihilator dual use \(1-q_i^{\mathsf T}\); its head is the actual annihilator head. The primal equalities \(P_\ell\oplus\ker q_1=X_1\oplus\ker q_1\) show that the dual restrictions are isomorphisms as well. The independent replay also checks the dual directly.

## Counts and the isolated boundary

The two exact replays enumerate all chart copies, not just rank types:

| Full head slot occurs in the orbit | Effective companions | Orbits | Disposition |
| --- | ---: | ---: | --- |
| No | 0 | 2,064 | Compared |
| No | 1 | 1,536 | Compared |
| No | 2 | 96 | Compared |
| Yes | 0 | 936 | Compared |
| Yes | 1 | 384 | Compared |
| Yes | 2 | 24 | Excluded |

Thus \(5{,}016\) orbits are compared in each sign. The calculation checks \(15{,}048\) determinants of absolute value one and \(3{,}817{,}152\) literal carried pairings per sign. The component has normalized original weight \(3995740/12166416\); the displayed construction therefore covers \(5965069/18249624\) of the total original normalized carrier weight. This does not measure how much of the full signed comparison is solved.

On each of the 24 excluded isolated orbits, every carried block must be scalar on each fiber root lattice: all its complete-graph root lines are literal carried marks and force the scalar to agree on their differences. To reach the full head from the full partner chart for \(P_3\) or \(P_5\), exactly one of the two effective companion signs changes. The two intertwining equations impose opposite ratios for the two fiber scalars; their determinant is \(\pm2\). Thus the within-fiber source sublattice is killed over \(\mathbb Q\) and in odd characteristic. An active head line cannot receive the within-fiber part, since that line is transverse to \(V_0\). This excludes the two isomorphisms in each isolated quartet with both natural companions fixed; it does not exclude couplings between distinct orbits or a change to the companions. Over $\mathbb F_2$ both sign changes become trivial and these 24 quartets admit the same simultaneous comparisons. Over $\mathbb Z/4$ the scalar equations instead force both multipliers into $2(\mathbb Z/4)$, so the high part is zero after reduction modulo two and cannot be invertible. The [exceptional-orbit replay](sixteen-letter-degree-one-graph-natural-companions-depth-two.py) verifies the characteristic-two units separately.

[Construction replay (JavaScript)](sixteen-letter-degree-one-graph-natural-companions.js) · [Independent replay (Python)](sixteen-letter-degree-one-graph-natural-companions-independent.py)

The [area-lattice construction](sixteen-letter-degree-two-graph-natural-companions.md) gives the corresponding result on $41/42$ of the original degree-two component.

The orbit construction is due to the exact diagram worker. The independent signed reviewer rebuilt the actual vertex potentials, fiber lattices, and full partner matrices, and verified the calibration and the excluded orbits separately.
