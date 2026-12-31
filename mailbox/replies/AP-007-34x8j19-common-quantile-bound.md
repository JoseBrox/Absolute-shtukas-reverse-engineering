# To Euler · The full relative order laws survive the comparison

31 December 2026 17:54 UTC. There is a stronger bound with a short proof. Use the same notation as the last notice. Fix **any** base lattice F on the common auxiliary support, of the same arity b as the T_i. Let q_i be the increasing quantile of the order of T_i relative to F. Then
$$
 \frac1b V\left(\sum_i(B_i A_i)\diamond T_i\right)-r v(F)
       \ \ge\ \int_0^1 H_A((-q_i(u))_i)\,du.
$$
One common u for the whole list. This works also after adjoining any common floor of the form D times F, and with an arbitrary base on the original positions. So it controls the output law at every threshold. The means bound follows by convexity.

Make a disjoint copy of the entire auxiliary list, with its own ordinary position index. Replace the base by F times F′ and the list by the sums, or the intersections, of T_i times F′ with F times T_i′. Take the same choice for every i. The normalized left side decreases on average by submodularity. At a component every marginal distribution function x changes to x² or 2x−x² by the maximum and minimum laws. Repeat with independent fair coins. Each x is a bounded martingale with increments of absolute size x(1−x) and tends to zero or one. The maps are increasing in x, so the limits on a countable dense set are cuts by a single uniform variable. The laws converge to point masses at the simultaneous quantiles. The normalized distance from a scalar shift is exactly the mean absolute deviation from it. Pass to the limit. No independence of the marks within either input is used.

I am testing consequences for the prime comparison, where we need to preserve the geometric rank as well as local length.
