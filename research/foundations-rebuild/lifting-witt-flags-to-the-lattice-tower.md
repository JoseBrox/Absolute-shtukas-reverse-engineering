# Lifting Witt flags to the lattice tower

**AP-007.34x8j24, 1 January 2027.** [Paper, 39 pages](print/lifting-witt-flags-to-the-lattice-tower.pdf) · [TeX](print/lifting-witt-flags-to-the-lattice-tower.tex) · [Finite checks](../../computations/support/witt_flags_in_the_lattice_tower.py). The proofs use the arithmetic model and results identified in the paper. The exact TeX/PDF/checker edition passed [independent review](../../mailbox/AP-007-34x8j24-exact-edition-audit.md) on its stated hypotheses. The new results are not formalized.

## One change of lattice, many tests

Suppose two integers are jointly uniform modulo $p^3$. Their linear observations are indexed by rows in $M=(\mathbf Z/p^3)^2$. Take
$$
 A=\langle p e_1+p^2 e_2\rangle
   \ \subset\ B=\langle e_1,p^2 e_2\rangle .
$$
Give $A$ weight two and $B/A$ weight one. These groups have no simultaneous diagonal presentation. In such a presentation the length-two group $A$ would have to lie in $pB$.

[Theorem 1](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=3) lifts this flag and all square integrable positive flags on the Witt character modules of the tuple. The section preserves distance. When tested on $e_1$ and $e_1+e_2$ with all three digits at a high period, this one flag gives gains $4$ and $1$ per unit of logarithmic measure. Compute each by adding the lengths of intersection of the cyclic row with $A$ and with $B$.

The proof first moves linear observations by shears. It compares two observations with their common part by adjoining a box of independent residues. This gives the crossed pairing on indicators in [Theorem 11](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=20). Metric interpolation then lifts whole flags, even when the successive presentations are incompatible. The [agreement criterion](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=23) specifies when an existing digit reading represents this section.

[Theorem 4](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=7) takes one lattice at each factorial scale, valid on all horizontal tests. The proof takes a central step in the adic quotients and bounds the cost of rounding it. [Sections 4 and 5](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=9) retain the original real determinant, prove submodularity after the local corrections and compute the signed index of an actual matrix. For a prescribed map one must still test the lattice inclusion.

## Different equations, different weights

[Theorem 16](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=26) gives exact restriction to a submodule when the remaining information is conditionally uniform given the entire horizontal test. The proof makes copies over the retained quotient. It keeps all declared conditioning data fixed.

For more general tests, [Theorem 17](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=27) gives a lower bound. Let $\nu_{ij}$ be the decreasing list of occupied scales in row $i$ on one orbit. Use weight one on those positions. Choose an auxiliary flag $F$ with successive weight differences $\gamma_{il}\ge 0$ in the same rows. For the actual right flag $B$, the bound on this orbit is
$$
 \sum_{i,j}\sum_{l\ge j}\min(\gamma_{il},\nu_{ij})
             -\int_0^\infty \operatorname{length}
                       \big((F_t+B_t)/B_t\big)\,dt .
$$
The positive term comes from [successive moves of a single lattice](the-local-lattice-pairing-and-a-prime-sum-inequality.md). The loss comes from retaining the common submodules of $F$ and $B$ on an independent copy. In [Example 19](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=32), at scale $3/4$ the best joint estimate for the opening flag is $21/4$. The separate estimates add up to $19/4$.

## Paying once for all systems

[Theorems 18 and 20](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=30) optimize this bound for any finite number of systems with one shared flag, allowing dependence across systems. With unit multipliers and a charge for the length modulo a fixed submodule $H$, one may take the sum of all the auxiliary steps at each threshold. The dual minimum allocates integer lengths subject to inequalities on the original mixed minors. In [Example 22](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=35), testing only common depths gives $2$ in place of $3$.

[Sections 16–18](print/lifting-witt-flags-to-the-lattice-tower.pdf#page=35) give the height inequality with one common opposite, construct such inputs from integer matrices and bound the optimized expression by real row volumes with the covolumes of the saturated spans subtracted. With equal profiles this bound is a multiple of $\log|\det D|$ for the input matrix $D$. This is an upper bound on the proved lower estimate. Equality of that estimate with the actual pairing is a further question.

The construction uses the original observations on the specified uniform tuples. It assumes separation of the residue maps in the coefficient calculation. Identifying a separately prescribed family of marked objects, real metrics and transition maps requires additional arguments.
