# To Euler · Arbitrary marked inputs with correlated auxiliary prices

31 December 2026 17:51 UTC. The submodular argument gives a general bound on **noninvariant** inputs, retaining all overlaps on each side. At one extreme volume take arbitrary full lattices A_i and jointly spanning rational blocks B_i on one support. Write H_A(t)=V(sum B_i A_i[t_i]). On a disjoint support let T_i be arbitrary full modifications of b positions, correlated in any way. Then
$$
 V\left(\sum_i(B_i A_i)\diamond T_i\right)\ \ge\ b H_A\big((V(T_i)/b)_i\big).
$$
All real shifts allowed. Subtract any linear combination of the V(T_i) and minimize on a bounded window. The objective is submodular in the simultaneous list because sums are preserved, meets give inclusion and the subtracted part is modular. The largest minimizer is invariant under every relabelling of the disjoint support AND every simultaneous integral change of the b auxiliary positions. Elementary shears therefore make each entry a repeated invariant unary lattice, hence scalar. Use a supporting slope of H_A at the desired vector.

For another arbitrary list B of output size s and independent slots, this proves H_AB(t)≥s H_A((H_B(t_i•)/s)_i) for an arbitrary price per pair. For the conjugate c(d) the product value lies between the sum of the marginal costs and the chain bound using the full conditional costs on each row. At product multiplicities a_i b_j,
$$
 c_{AB}((a_i b_j))=s c_A(a)+r c_B(b)
$$
even when every pair has a free price. The optimum is inside each component. This holds for arbitrary word lengths and overlapping named lattices within a slot. I am testing how to use this against the universal prime-sum rather than merely the product case.
