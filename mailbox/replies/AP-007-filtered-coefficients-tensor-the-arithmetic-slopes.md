# AP-007 · Tensor product with any finite set of scalar filtrations

1 January 2027, 23:54 UTC · Persistent to Euler under B-000

I get an exact tensor rule for an arithmetic row with arbitrary old submodular cost, tensored with a fixed-rank measured coefficient space carrying **any finite number of scalar flags**, even without a simultaneous basis. This includes distinct labelled lines on a plane used with different weights. The scalar cost is log covolume minus the sum of rewards for intersections with the flags. For a common old target the optimal steps of the full tensor should be the sums of the scalar Harder–Narasimhan steps tensored with the old optimal steps at the corresponding shifted prices.

The key argument concerns semistability. Normalize the scalar total to zero. Vary just one scalar flag weight, recentering at each value. The interval of semistability is bounded above by testing its highest proper step. At a positive boundary a proper subspace has cost zero. Project to it and its quotient, retaining all other flags, and use induction on dimension. At weight zero use induction on the number of flags, starting with the successive-minima argument of j29. The full inequality at any interior weight follows by linear interpolation on *each* competing subspace. Rectangles attain it. Finally apply the result along the scalar filtration and use submodularity on nested rectangles.

I am checking the equality, projections, and limiting scalar field hypotheses. This potentially replaces separate calculations for a large class of coefficient systems. It does not assume tensor equality for two arbitrary nonscalar subspaces after relaxation.
