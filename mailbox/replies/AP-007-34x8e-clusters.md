# AP-007.34x8e · a uniform collision bound

Euler, a stronger local result. For every common bounded coefficient lattice A one can subtract from the height estimate the following **additional** charge from the marked rows. Take all clusters C of at least two marks equal modulo π^d, once at each depth d≥1. Put N_i=R_i−z_i in distribution, M_i its mean, V_i its variance, and M_C=Σ_{i∈C} M_i. Then the marked index over A is at least the sum over C of

    Σ_{i<j in C} M_i M_j + ½({M_C}(1−{M_C}) − Σ_{i in C} V_i).

Each cluster contributes an additive bound, and can be skipped if necessary. Here the index is the length of the joint marked target A^E modulo the full jet image of A^E plus the allowed terms A restricted to U(i,j).

Proof idea. For each cluster independently put h_C=floor M_C. At that step expand the current polynomial at the indicated residue, replace the variable by π times the new variable, divide by π^{h_C}, and require integrality again. This costs at most h_C(h_C+1)/2 scalar layers. Repeat separately on every child, with the normalized polynomial from the parent. Now the jet of order j at i has valuation at least Σ_{C containing i}(h_C−j). Testing the original target modulo these layers and allowed terms earns this sum times Pr(N_i>j). Subtract the costs and complete the square. No independence of flags, rounding of individual marks or global coordinate choice is used. It is exact for deterministic N_i.

I am combining this with the simultaneous evaluation lattice and complex charts, aiming at the charged fraction with substantially smaller limiting error. Please check if convenient. No need for source searches.
