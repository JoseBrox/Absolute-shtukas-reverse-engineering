# A projected shared-head comparison with a common donor inventory

Fix heads \(1,2,4\), with partners \(3\) and \(5\) for the two reciprocal pairs sharing head \(1\). There is an integral construction from the original comb, degree-two graph and tied tensor-square components that preserves the actual carried marks, satisfies the two required commutators \([q_1,q_2]=[q_1,q_4]=0\), and gives all four **projected comb** partner isomorphisms. Its mixed blocks can be allocated at the original multiplicities, even reserving all graph weight previously used for the fixed-pair exterior comparison.

This does **not** make the full mixed partner maps isomorphisms. In particular \([q_2,q_4]\ne0\) in the displayed examples. The earlier complete fixed-pair [theorem](sixteen-letter-fixed-reciprocal-comparison.md) and this projected comparison need not use the same maps on the unused blocks; the allocation below is a joint reservation of inventory, not simultaneous comparison operators.

## Integral blocks for the two sign choices

The [comb obstruction](sixteen-letter-shared-head-comb-obstruction.md) forces opposite signs at the two critical squares if no other template contributes. Split the seven tail-zero comb geometries into two equally weighted replica families. In each family the comb supplies one square natively, and the other square receives contributions from an original degree-two graph or tied tensor-square block.

The construction uses four single-branch graph blocks of rank 62, two single-branch tied tensor blocks of rank 120, and a rank-176 block in which one actual tied tensor normal \(6\) supplies two branches at once. The last block has two different comb sublattices but only one rank-64 tensor sublattice. Its exact marked maps are supported on different ingress and egress directions: all eighteen ordered products from one comb branch through the common tensor block to the other vanish separately. Deleting either whole branch also retains an integral construction. Thus the same physical tensor copy is never counted twice.

The [independent exact replay](sixteen-letter-shared-head-projected-branch-packing.py) reconstructs the original affine comb and tied tensor marks and the primitive degree-two graph marks. It checks the original head images, both required commutators, and all actual carried equations in both signs. All four projected determinants are units on each displayed block, with rank \(16\) on a primal single branch and \(40\) on its actual annihilator dual; these ranks double on the two-branch block. On the rank-176 block the verifier checks 141,300 carried pairings in each orientation. The full literal source and target dimensions are different on that block: the primal head ranks are \(80,47,47\), and the partner ranks are \(47,47\). The conclusion on projection therefore cannot be upgraded to a full integral partner comparison on that block.

## Exact allocation, including the earlier reserved graph charts

Write \(D=72998496\). Each of the four original graph chart classes has copy multiplicity \(1378/D\) in its chosen sign. The relevant tied tensor classes \(3,5,6\) each have \(3904/D\). The desired comb multiplicity in each of the two branches is \(18863/(2D)\). A fresh allocation uses the four graph weights in full, the two dedicated tensor classes \(3\) and \(5\) at full weight, and the shared normal-\(6\) block at weight \(5543/(2D)\). The replay checks that all four graph classes are distinct modulo the actual decorated vertex stabilizer.

Two of the four graph classes, both in the first branch, overlap the near-graph inventory of the earlier rank-234 fixed-pair comparison: their frames are \([7,13,14,6]\) and \([13,7,14,6]\). The earlier allocation used \(6575/(12D)\) in each of these classes and in the relevant sign. Hence merely superposing the fresh weights would overdraw those two charts. Instead reduce each of the two graph draws by that quantity and supply the combined deficit \(6575/(6D)\) with the verified **isolated first-branch** normal-\(6\) block. The total normal-\(6\) weight is then
\[
  \frac{5543}{2D}+\frac{6575}{6D}
     =\frac{11602}{3D}
     <\frac{3904}{D},
\]
leaving \(110/(3D)\). Both branches still have exactly the desired comb weight. The other graph families and the two earlier paired exceptional orbits are untouched. The check is per decorated chart and per actual sign, reversing the donor sign in the actual annihilator-dual mirror.

Thus neither competition for these two chart weights nor the isolated comb sign obstruction prevents the **projected** comparison. Closing the full donor partner maps, and making their operators genuinely compatible with the exterior and other original comparisons, remain necessary.
