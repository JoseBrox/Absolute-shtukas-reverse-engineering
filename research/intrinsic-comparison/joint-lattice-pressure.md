# CP088-T — Simultaneous native lattice pressure and correlated comparison costs

**F0.7b / F0.5c, independent local theorem on a specified aligned category.** Main D-008, base 46e96f931974e0c58b866f562da6e9ad4ae8eefe. Start from Support's independently proved [Dyn-T1–3](dynamics-pressure-comparison.md) and CP086-G/B. Credit Support for the ordinary single-lattice pressure criterion and polynomial copy overhead; the asymptotic semiring/large-deviation perspective is classical (Strassen and Fritz, [arXiv:1810.08667v6](https://arxiv.org/abs/1810.08667)). We prove an extension with several actual aligned lattice measurements, a bounded clearing charge when required, exact matching, and an application to RA209's two real conormal coordinate maps. This is not a general placed-tensor spectrum, unrestricted marked gauge comparison or adelic local-to-global theorem. No target height inequality or general ATG/ACH assertion is a premise.

## T1. A common anchored comparison of several lattices

Let B be a DVR, uniformizer z, fraction field K. An object consists of a finite-dimensional K-space V with an integral anchor P and q further full B-lattices Q_j in V, on the **same generic space**. This describes, for example, actual generic-isomorphism comparisons from a common source into several specified target lattices after transporting each target lattice back by its actual generic map. Such identifications must actually be supplied. The tensor product is the ordinary common tensor space with the anchor and each labelled output lattice tensored with its corresponding lattice; direct sum likewise.

Define F preceq G if there are K-linear maps a:V_F->V_G and b:V_G->V_F with b a=id, a and b integral on the anchors, and b(Q_{G,j})⊂Q_{F,j} for every j. There is deliberately **one** common b, not one unrelated return at each output. We do not require a(Q_F,j)⊂Q_G,j; this is a one-sided comparison preorder, as in Dyn-T. Equivalently, if the outputs were transported by actual comparisons f_j,g_j, the output maps are f_j b g_j^{-1} and the same anchor map a is used for every f_j. This formulation retains the actual maps and their alignment. It is not necessarily the allowable order on a more structured algebra, gauge, or marked diagram. Additional conditions on those diagrams cannot be inferred from this preorder.

Restrict to an **aligned** object: there is a basis e_i of P for which

$$
Q_j=\bigoplus_i Bz^{-x_{ij}}e_i,\qquad
x_i=(x_{i1},\dots,x_{iq})\in\mathbb Z^q.
$$

There is no general simultaneous-diagonalization assertion for arbitrary lattices. The common profile can be retained as labelled data. The matching proof below in particular shows its independence of the choice of adapted basis. For example, the actual two coordinate maps in RA209 supply such a basis (see T4). For q=1 transporting the target by the comparison gives exactly the signed Smith exponent convention of Dyn-T. The anchor requirement does not change the single-lattice criterion.

**Theorem (exact matching).** For aligned F,G with r and s basis vectors, profiles x_i and y_l, respectively,

$$
F\preceq G\quad\Longleftrightarrow\quad
\text{there exists an injection }\sigma:[r]\to[s]\text{ with }
y_{\sigma(i),j}\le x_{ij}\text{ for every }i,j.
\tag{T1}
$$

Indeed the matrix b in the anchor bases must satisfy

$$
\operatorname{ord}_z b_{il}\ge\max(0,\max_j(y_{lj}-x_{ij})).
$$

Since both maps are integral and ba=1, reduction of b modulo z has full row rank. Some maximal minor is nonzero and hence some permutation in its determinant has all entries nonzero. Its matched entries have y_l<=x_i coordinatewise, which supplies the required injection. Conversely the matched unit coordinate inclusions and projections give a,b with exactly the required integral maps. This constructs a simultaneous comparison, not separate placewise optimizers. The proof includes negative exponents and any residue characteristic. The same argument for two different adapted bases of a *single* object applied both ways shows the profiles agree as multisets: the sizes are equal and coordinatewise dominance in both directions forces equality of coordinate sums, hence equality in each matching.

The natural moments are now joint:

$$
\Phi_{\mathbf t}(F)=\sum_{i=1}^r \exp(-\mathbf t\cdot x_i),
\qquad \mathbf t\in\mathbb R_{\ge0}^q.
\tag{T2}
$$

They are additive on direct sum, multiplicative on tensor product, and monotone for (T1). The logarithm is convex, with gradient minus the mean vector and Hessian its covariance matrix. Thus mixed pressures retain correlation information which separate marginal Smith moments discard.

**Negative control.** The profiles {(0,0),(1,1)} and {(0,1),(1,0)} have identical one-coordinate marginal profiles, but the first has a (0,0) letter and the second none. The first cannot be simulated by any number of copies of any tensor power of the second, even with a common bounded scalar clearing factor: at that word of cost (0,0), every target word has sum of coordinates n. The joint moments distinguish this obstruction, while separate local costs cannot. This is an elementary model of aligned markings, not a reconstruction of the original marked cup.

## T2. Complete joint pressure criterion with bounded clearing

For an integer C>=0, denote by F[C] the object with the *same anchor* and all q output lattices enlarged by z^{-C}. Its profiles are x_i+C*1. An F[C] comparison can be read as a comparison with common scalar z^C clearing on every output. The anchor is never enlarged. This is a genuine allowed bounded-cost operation on the specified ordinary lattice diagram.

**Theorem.** For fixed nonzero aligned F,G the following are equivalent:

1. Phi_t(F)<=Phi_t(G) for all t>=0 coordinatewise.
2. There are C_n=o(n) nonnegative integer common output clearing exponents and positive integers c_n with log c_n=o(n), such that
   F^{tensor n}[C_n] preceq (G^{tensor n})^{direct sum c_n} for every n.

In fact (2) holds with the **constant** C=(s-1) max_j(max_l y_lj-min_l y_lj) and c_n=(n+1)^{5s+r}. If one y_l is simultaneously minimal in every coordinate, C=0 suffices. The constants depend on the actual finite profiles/ranks; there is no assertion of subexponential overhead when they vary arbitrarily with n.

Proof of necessity: apply the monotone moments, obtaining exp(-C_n sum_j t_j) Phi_t(F)^n <= c_n Phi_t(G)^n, then take nth roots. For sufficiency use the entropy for a vector-cost list d=(d_1,...,d_m),

$$
S_d(u)=\max\{H(p):p\text{ a probability vector},\ \sum_i p_i d_i\le u\}
=\inf_{\mathbf t\ge0}(\log\sum_i e^{-\mathbf t\cdot d_i}+\mathbf t\cdot u).
\tag{T3}
$$

Here an infeasible maximum is minus infinity. For completeness the equality also holds at boundary feasible points. The hypograph of the constrained entropy as a function of u is the closed convex set of pairs (v,h) for which v dominates some mean cost of p and h<=H(p). It is closed by compactness of the simplex. A point (u,S_d(u)+eta) is strictly separated from it for eta>0. The upward closure in v and downward closure in h force the separator to be of the form h - t·v <= constant with t>=0 after normalization: the h coefficient is positive because u is feasible. Taking the maximum over p and using the finite Gibbs variational identity proves the reverse inequality as eta tends to zero. If u is infeasible, strict separation from the closed upward convex hull of costs gives an unbounded negative infimum by scaling t. The forward inequality is Gibbs/relative entropy. Hence moment domination implies S_x<=S_y.

For every word of length n in the source alphabet let w be its vector sum. The number of all source words with sum <=w is at most exp(n S_x(w/n)) by exponential Markov in the nonnegative orthant. The optimum p for S_y(w/n) exists. Fix a distinguished letter i0 and round n p_i down for i≠i0, assigning the remaining counts to i0. The new total costs in each coordinate exceed the old total by at most

$$
\sum_{i\ne i0}(y_{i0,j}-y_{ij})_+\le C.
$$

If the distinguished letter is a common minimum the increase is nonpositive. The coordinate deviations in the type are at most 1/n away from i0 and at most (s-1)/n at i0. The entropy estimate from Dyn-T2 gives n loss <=2(s-1)(1+log n); the multinomial count of that type is >=exp(n H(type))/(n+1)^s (under the multinomial law of its type it is a mode, and there are at most (n+1)^s types). Consequently

$$
\#\{\text{source words of sum }w\}
\le(n+1)^{5s}\#\{\text{target words of sum }\le w+C\mathbf1\}.
$$

There are at most (n+1)^r distinct source types, hence at most that many distinct vector sums. Allocate a separate block of (n+1)^{5s} copies of the target tensor alphabet to each distinct source sum. Inside that block inject the source words of that sum into allowable target words. This construction guarantees a *single* matching, avoiding the false inference of a Hall condition merely from lower-orthant counts on a multidimensional partially ordered set. T1 implements it integrally, proving the theorem. For one coordinate a common minimal letter always exists and the total order allows reusing the cumulative counts directly, recovering the sharper Dyn-T2 overhead (n+1)^{5s}.

**Why clearing is not optional in general.** Take F with single cost (1,1), and G with letters (0,2),(2,0). By AM-GM all joint moment inequalities hold. At odd n every G word has even coordinates with total 2n; no word has both coordinates <=n. No number of copies suffices with C=0 at those n. A single uniformizer clearing C=1 suffices. Thus an unrestricted no-clearing multivariate generalization of Dyn-T2 is false even with fixed ranks and integral costs. The obstruction is an actual simultaneous lattice-matching obstruction, not a failure of the real entropy identity.

## T3. Native grading and further constraints

For a root DVR B=A[z]/(z^N-pi) use genuine homogeneous aligned bases. Each lattice is graded, and all labelled output comparisons and anchor maps are interpreted in their actual graded generic spaces. Tensor both diagrams with the fixed regular-character module R_N, carrying identity on all its output lattices. As in Dyn-T3, each old position has each possible source grade once. Choose every T1 match in the same source grade and project/insert with coefficient one, after the common scalar output enlargement. This is a degree-zero integral factorization of the actual graded lattice diagrams. The rank N catalyst is explicit, not free when N varies. Root refinement scales the signed exponents and clearing by its actual index, so normalized costs divide by N exactly as in CP086-G. No split geometric character array or Fourier denominator is introduced.

This theorem applies to already aligned families of lattices with one permitted anchor map and return. It does NOT prove that arbitrary actual two marked maps or their homotopies can be expressed in that family. The support phase and Ext information of CP087-P/O, AP203–204 and S12 is independent. A useful next test is to construct a comparison whose allowable native maps preserve the required actual relation or additional filtration, and determine whether a joint profile theorem survives on that smaller domain. In particular do not use T2 for arbitrary global multi-place factorizations or claim that the Archimedean norm cost has been paid.

## T4. Application to an actual pair of conormal coordinate comparisons

Use E30's actual high inverse-factor graph in [RA209](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b451b7b81582e9791f10f3729f857fc4219301ca/research/relative-addition-geometry/93-native-monic-packet-graph-and-balanced-cost.md). At fixed geometric M=5^n, original high row ell=2M-1, v=d(2M-1), A_*=v+n-2d, g|M, L=M/g, its raw conormal column after the indicated genuine invariant unit operations is (5^{A_*}X,0,5^v). The two nonzero coordinate maps are generic isomorphisms from the same free rank-M H_g to its two actual copies. Transport each of those two target lattices back to the common source anchor H_g by its own generic comparison; here X multiplies the X-power basis by a cyclic shift with precisely the indicated monic wrap. Both pullback lattices are diagonal in the SAME homogeneous source power basis. The resulting joint cost vectors in r-valuation units (r^M=5) are exactly

$$
(M A_*, Mv)\text{ of multiplicity }M-L,\qquad
(M A_*+d g,Mv)\text{ of multiplicity }L .
\tag{T4}
$$

Retain the actual W-root and splitting basis by their common finite free multipliers. This is an aligned pair of the actual conormal projections, not the two original marked cup maps. Its joint moment is

$$
M e^{-t_1 M A_*-t_2 Mv}
  \left(1-\frac{1-e^{-t_1dg}}{g}\right).
\tag{T5}
$$

At fixed M,d both mean coordinate costs are independent of g, but the profile changes. If g|G and G>g, the factor in parentheses increases with g, since 1-q^{G/g}<= (G/g)(1-q) for q=e^{-t_1 dg} in (0,1]. Thus the finer packet's joint moments are dominated by the coarser packet's. The coarser has the common minimal vector (M A_*,Mv) when G>1. T2 therefore gives a simultaneous **zero-extra-clearing** asymptotic matching of these two actual coordinate lattice comparisons from finer to coarser packet, with polynomial copy multiplicity for fixed ranks. Use R_M to make it genuine graded if necessary. This compares the specified ordinary free lattice diagrams with their common anchors; it is not an algebra homomorphism of packet orders or a map on the original supported two-mark fiber.

The absolute costs in (T4) are still large. They cannot be removed by this comparison, and RA209's raw direction vanishes at the required output coefficient precision. The theorem orders actual costs without manufacturing the missing nonzero cup. The derivative of the logarithm in t_1 at zero confirms the common mean MA_*+d; the second derivative is d^2(g-1), increasing with g. Thus the spread, and not only its signed average, is visible. This is a concrete internal application of the pressure method, no invented global positivity hypothesis.

## Verification and publication scope

[Exact checker](../../computations/CP-088/check_joint_pressure.js), executed in ECMAScript: 6561 pairs of two-dimensional two-letter profiles, 104976 binary matrix rank/matching cases, 806 tensor-word comparisons in exact Jensen families, 760 cumulative threshold checks, 378 common-minimum checks, 7 parity-obstruction cases, 510 exact rational tests of (T5). The checker also contains the separate precision-schedule tests of CP088-O. These are finite diagnostic checks; the general theorem is the proof above. No floating-point pressure sampling is used as a proof of a universal moment inequality. No actual general higher gauge or global simultaneous factorization is established.

This is a candidate for a standalone restricted native comparison note, with originating Dyn-T credit and a literature review of asymptotic orders and simultaneous filtration comparisons before a novelty claim. It is not a general new asymptotic spectrum theorem.
