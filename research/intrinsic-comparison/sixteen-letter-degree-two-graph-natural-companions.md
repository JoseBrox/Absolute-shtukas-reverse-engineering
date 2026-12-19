# Three partner isomorphisms on the original degree-two graph component

The [degree-one graph comparison](sixteen-letter-degree-one-graph-natural-companions.md) extends to the original degree-two graph component. In each actual sign, on \(4{,}920\) of the \(5{,}040\) original four-chart orbits, one integral retraction \(q_1\) gives the three isomorphisms \(P_3,P_5,P_7\to X_1\), preserves the literal carried sublattices, and commutes with the two unchanged natural companions \(q_2,q_4\). This is \(41/42\) of the original degree-two component. It does not assert partner isomorphisms for the two companions.

## Original area lattice and two occupation masks

Let \(W\) be the root lattice of the complete graph on the five affine vertices \(0,1,2,4,8\). The template uses \(\Lambda^2 W\) with the actual active edge marks \(v\wedge W\) for the corresponding primitive roots \(v\). The inactive full cuts have labels \(13,14,15\); all other inactive cuts are zero. The \(20{,}160\) actual physical pullbacks in each sign are uniformly weighted within the original template. Group them into the same four-chart orbits by the physical shears \(1\mapsto1+v\), \(v\in\langle2,4\rangle\).

The common vertex potential \(\phi\) and its kernel \(V_0\) are the same as in degree one. In chart \(\sigma\), choose the companion-invariant normalization \(u_\sigma\) with \(\phi(u_\sigma)=1\). This gives an integral decomposition
\[
  \Lambda^2 W=(u_\sigma\wedge V_0)\oplus\Lambda^2V_0 .
\]
An active head occupies the first summand; a full head occupies both. An active partner root has the form \(u_\sigma+a\) with \(a\in V_0\), so its mark is the graph of the map \(v\mapsto a\wedge v\) over the first summand. A carried active root \(v\in V_0\) is a literal root in one fiber and is the same in all four copies. Its area mark splits as \(u_\sigma\wedge\mathbb Z v\) and \(v\wedge V_0\). Thus the decomposition describes the original marks themselves, not merely their ranks.

For a natural companion projection \(r\) on \(W\), the actual projection on the area lattice is \(1-\Lambda^2(1-r)\). On the first summand it acts through the companion action on \(V_0\), and on the second it is the corresponding area projection. The same description includes a full or empty inactive companion. If at most one companion has an effective cross-fiber map, the degree-one fiber sign change intertwines both companions across the charts. Apply that sign change also on the corresponding area summands. It preserves each carried fiber root line and therefore both parts of its area mark.

The first summand is present on the active-or-full mask, the second on the full-only mask. Each partner has a translate of each mask. Use the integral mask retraction from degree one separately on each summand, with the corresponding fiber or exterior lattice as coefficient module. Untwist in the target chart. The two diagonal restrictions are units. An active partner's nonzero area slope lies in the off-diagonal block and does not change that conclusion. The full retraction preserves the carries and both original companions.

If both companions have effective cross-fiber maps, one can restrict transfers to the two parity classes of the shear. The same construction would apply when each of the two occupation masks has equal counts in the two parity classes. The exact original enumeration has no such two-effective orbit: \(48\) fail the balance test on the first mask and \(72\) fail it on the second. A [separate isolated-orbit obstruction](sixteen-letter-degree-two-graph-exceptional-depth-two.md) shows that the two exchanged partner restrictions cannot be units modulo four with both companions fixed, even with arbitrary carried first-head blocks. It does not rule out couplings between distinct orbits.

## Exact checks in both signs

For the true annihilator dual the projection is \(1-q_i^{\mathsf T}\), and the partner comparison follows from the same common-kernel decomposition or by direct dual computation. Both [construction replay](sixteen-letter-degree-two-graph-natural-companions.js) and [independent replay](sixteen-letter-degree-two-graph-natural-companions-independent.py) check all physical chart copies. They certify \(14{,}760\) whole comparison determinants of absolute value one and \(11{,}461{,}824\) literal carried pairings **per sign**, with actual primal ranks \(6,9,12,15,18,21\) and complementary dual ranks \(18,15,12,9,6,3\).

For just the three displayed \(q_1\) restrictions, the admitted degree-two and degree-one subcomponents together have normalized rank weight \(12744829/18249624\) in the original carrier. This does not measure completion of the full signed or unbalanced comparison. No changes of graph charts, couplings to other components, or reciprocal units for the other heads are inferred.

The area construction is due to the exact diagram worker. The independent signed reviewer rebuilt the actual exterior lattice, carried marks and natural companions, then checked the full partner matrices in both signs.
