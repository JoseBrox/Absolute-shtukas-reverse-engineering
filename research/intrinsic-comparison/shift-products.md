# CP120-X. Interacting products with a distinguished packet

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-120-all-primes-and-new-flags.md) · [Local matrices](shift-flags.md) · [Arithmetic theorem](shift-prices.md)

## 1. Two product theorems

Use independent packets of [CP120-S](shift-flags.md) in the actual tensor lattice. One distinguished packet carries any finite number of flags with unrestricted thresholds. Each further packet carries **a flag and two individual subspaces** from two other colors. These two cuts can be at arbitrary, unrelated thresholds, fixed on that packet throughout the named system. Different packets can have different data. Use any finite number of packets from a countable supply. The scalar matrices can mix the packets across the same output rows.

1. **Ordered comparison.** Let each input column of $B$ use one packet, with the other factors full. The flag on a further packet can be used at all its levels, the other two subspaces there as two-level flags. Every column has its own regrading. Then the entire assertion of [CP120-V (1)](shift-prices.md) holds with the subtraction $\frac13\sum_i h(s_i)$ in place of $\frac12\sum_i h(s_i)$. Here $h(x)=-x\log x$. A single transport works for all prime tests, for each feasible allocation. This includes arbitrary shifts within a color.
2. **Ordinary comparison with several active packets per row.** A row uses one color of the distinguished packet. At its mass coordinate $t$ take a tensor product of steps $R_f(t)$ of the further packets, each from one of the indicated flags on that factor. Use a decreasing family by inclusion as $t$ increases, initially a finite staircase. Thus the row is the direct sum in an adapted basis of the distinguished factor of its layer vectors tensored with $\bigotimes_f R_f(t)$. A full or empty section is allowed. The choices of colors, functions and supports may differ across rows. The [CP111-D (2)](column-degree.md) estimate holds for arbitrary successive columns with $\gamma=2$ and initial allowance
$$
                   \sum_j\left(\tfrac16 h(u_j)+\tfrac12 h(1-u_j)\right)
                      \ \le\ \tfrac12\sum_j H_{\rm bin}(u_j).             \tag{1}
$$
This gives one degree with exact projection cuts on the generated system. In particular a row may compare a sum of scores on two packets to an arbitrary threshold when the second score uses its available flag. It can also require simultaneous inequalities involving the same distinguished score with many separate other packets, provided each fiber is a product as above.

The ordinary theorem allows rank limits of the indicated staircases. Use common finite subdiagrams for all readings. No realization-independent arithmetic structure is substituted for the integral labels.

## 2. Passing from the actual secondary lattices to small summands

Restrict one additional packet to finitely many levels $F_i$ of its flag and the other marks $A,B$. Include zero and full. Over any field [CP106-D §2](arithmetic-of-one-flag-and-two-subspaces.md) splits this diagram into lines with a mask and jump, and planes with $A,B$ the coordinate axes and $F$ jumping first to the diagonal at $i$, then to full at $j>i$. We recall that the decomposition follows by splitting off the part beyond $A+B$ and the common intersection, then adapting two flags on each axis in the remaining complementary pair. Multiplicities are intrinsic by the intersection formulas there.

The following point is needed here. **For any fixed prime, the actual integral system agrees in normalized rank and fixed precision with this simulation.** A field decomposition alone would not prove it. Use as sources all the finitely many standard line and plane diagrams $D$. A homomorphism sends each named subspace of its source into the corresponding one of the target.

For a line the image is in an intersection of $F_i$ and the required subset of $A,B$. For a plane it is a pair
$$
                  x\in A,\quad y\in B,\quad x+y\in F_i,\quad x\in F_j.
$$
The condition $y\in F_j$ follows. These dimensions of homomorphisms are kernel dimensions of fixed scalar column problems. For the plane use $x+y-z=0,\ x-w=0$, with $z\in F_i,w\in F_j$. For a triple intersection use $x-y=x-z=0$. In scalar dimension two the nonzero columns in these tests lie on at most three pairwise distinct lines with the same incidences in every characteristic. The $F$ coordinates in the plane test use independent scalar directions. The minima in CP120-S (4) are therefore identical over the rationals and every prime field, since only zero, the whole space and the indicated lines need be tested. The same holds for the simpler intersections. In particular reduction of the module of integral homomorphisms over $\mathbf Z_p$ has codimension $o(b_f)$ in each residue homomorphism space, where $b_f$ is the factor dimension. Indeed it is the kernel of integral equations using free quotients by the target marks, hence primitive and of the rational rank.

Split the residue diagram, and for each type consider the space spanned by the inclusions of its different copies. Intersect with the reduction of the integral homomorphism module. This loses only $o(b_f)$ copies in total. Changing the multiplicity basis gives a residue direct summand whose inclusions all lift. The lifted vectors are part of an ambient integral basis by independence modulo $p$. On each mark they carry the corresponding standard submodule into the actual one, with rank discrepancy $o(b_f)$ and with primitive inclusion by the same independence. This constructs a simultaneous comparison in a single ambient frame. No compatibility of the auxiliary frames across primes is needed.

For clarity, the normalized multiplicities have the same limits as over the rationals. A lifted direct sum occupies all but $o(b_f)$ coordinates in characteristic zero, with each mark agreeing there up to that discrepancy. Apply the finite intersection formulas in CP106-D, which are continuous for rank distance. The rational multiplicities themselves converge. In fact the ranks of the expressions there are determined by the homomorphism tests above. For example in the notation $I=A\cap B,\ T=A+B$ of that note,
$$
   \dim P_i=\dim(F_i\cap T)-\dim(F_i\cap B)
$$
because the projection to $A/I$ has kernel $F_i\cap B$ on $F_i\cap T$. For $i\le j$ the plane homomorphism dimension is
$$
              \dim(P_i\cap R_j)+\dim(F_j\cap I)+\dim(F_i\cap B).
$$
Indeed $x$ ranges through $(F_j\cap A)\cap(F_i+B)$, projecting onto $P_i\cap R_j$ with kernel $F_j\cap I$, and the choices of $y$ differ by $F_i\cap B$. The remaining ranks use only pair or triple intersections and sums. For $F_i\cap T$ subtract the sum rank of $F_i,A,B$ from $\dim F_i+\dim T$. All these have limits by CP120-S.

Tensoring an $o(b_f)$ discrepancy with the remaining factors preserves its vanishing normalized size. For an ordered price on a fixed grid use integer rewards first. The image is a sum of scaled lattices of the prefix steps, since rewards are ordered. Replacing such a step by a common primitive substep of negligible codimension changes its contribution modulo a fixed lower lattice by negligible normalized length. A fixed lower lattice is supplied by the full frames, the least reward and any scalar basis of $B$, and a fixed upper lattice by the largest reward. Thus the determinant reading agrees in the limit. Use common rounding from CP120-V §2 for real rewards. Rational ranks follow by ordinary rank distance. For the ordinary calculation one may likewise use the bounded priority tests of [CP111-P §§2–3](priority-rays.md). This proves the claimed use of the simulation at fixed precision. Disjoint sums are averaged by dimension. The simulation has finitely many product types for fixed secondary grids.

## 3. Ordered columns

Fix one product cell of secondary lines and planes of dimension $D$. In this cell expand the output rows by those $D$ coordinates. For a distinguished column use $v_i$ tensored with each coordinate basis vector of the cell and the original distinguished flag. For a secondary column use an adapted basis on its one active secondary factor and coordinate vectors elsewhere. These $D$ columns are **constant** on the distinguished packet with their prescribed, possibly different, rewards. Use one common constant color as in CP120-V §1. It is legitimate to use the same frame on the distinguished factor for all constants since the reward is constant across that entire factor.

Take a greedy order of the original levels and refine ties within it by expanded columns. Write $s_i$ for the total rank taken in each original column divided by $D$ in this cell. The totals depend only on original prefix ranks. They are unchanged by changing the adapted frames, including a change of axes on a secondary plane. Use the scalar selection of [CP120-V §3](shift-prices.md) and its **volume** bound (6) divided by $D$. Give the expanded output orthogonal row lengths $x_l$ on each of the $D$ coordinates of row $l$.

On every secondary plane choose two of the three named lines as unit coordinate axes. The third is generated by a vector with both coordinates units up to sign. Use either axis as its complement. Consider a selected subset in a constant-color atom of the selection lemma. Bound its volume by the product of volumes within the original columns by orthogonal projection. For $k$ selected out of the $D$ vectors of a secondary column the factor beyond $\|v_i\|_x^k$ is at most
$$
                     2^{\min(k,D-k)/2}
$$
if that column uses the omitted line, and one otherwise. Indeed a whole pair has determinant one in absolute value. Only a singly selected member of a pair can cost anything. Integrating across subatoms and dividing by $D$ costs at most $\tfrac12\log 2\,\min(s_i,1-s_i)$ for such a column by concavity. Distinguished columns need only the ordinary column norm. Average the upper bounds over the three choices of omitted line on each plane. The original totals are fixed, so some choice gives a total extra cost at most $\tfrac16\log 2\sum_i\min(s_i,1-s_i)$.

The remaining bound $\sum_i s_i\log\|v_i\|_x-\sum_l\log x_l$ optimizes as in CP120-V. Since $h(s)\ge\log 2\min(s,1-s)$, the resulting subtraction is at least $\tfrac13\sum h(s_i)$. For mixing cells and paths use the concavity of
$$
 C_2(B,w)-\tfrac13\sum_i h(s_i)
 =\sum w_{li}\log |B_{li}|+\tfrac12\sum w_{li}\log(s_i/w_{li})
                       +\tfrac16\sum_i h(s_i).
$$
The grid and allocation argument in CP120-V §5 now applies to the actual model by §2. Endpoints of the additional marks may first be taken at rational masses and then approximated. On the fixed finite grids all rank and bounded-price errors tend to zero by the same band comparison. This proves the ordered theorem.

## 4. Staircases, actual successive charges and a common degree

Fix a cell and use an adapted basis for each row on the secondary factors, compatible with all the product sections in that row. The elementary starting subspace is primitive, since it is a coordinate subset in that row's tensor frame. Its presentation is independent of the choice of adapted lifts on the distinguished factor by nesting of the sections. After expansion in the secondary basis the starting columns are $e_j$ tensored with the secondary vectors, each using its indicated initial segment of the distinguished flag. These thresholds can all differ. Next add the original successive columns tensored with every coordinate of the cell, constant on the distinguished packet. Append emergency coordinate columns.

Use a path in CP120-V taking the starting segments first, then the successive groups in order, then the emergency group, then unused segments. Within a group take any consistent refinement. The finite priority prices with starting reward $(m+1)k$, successive rewards $mk,\ldots,k$, emergency zero and unused entries negative give $d(z)=J(z)$ in the limit. Here $m$ is the number of successive groups. For each fixed prime, [CP111-P §3](priority-rays.md) bounds the sum of the normalized lengths of the actual successive groups truncated at depth $k$ by this limiting gap. To see the direction, scale the packet matrix in a primitive basis adapted to its successive rational spans, by the difference of the creating row and column priorities. Modulo $p^k$ only diagonal priority blocks survive, giving exactly the successive quotients at that depth. The normalized full index of the scaled matrix is the gap. Unused vectors of negative reward can be replaced using the emergency columns. No single-emergency limit or convergence of total determinants is required.

In the volume bound (6) every vector of the starting segments is selected on its entire mass, since these inputs are independent. If the section on row $j$ at mass coordinate $t$ in a cell has relative size $s_j(t)$, this is zero or $2^{-l}$ for $l$ active proper plane lines. The logarithm of its primitive volume in the coordinate metric divided by $D$ has expectation at most $s_j(t)l\log 2/6=h(s_j(t))/6$ over choices of omitted lines. Indeed the tensor basis on the section uses a vector of length $\sqrt2$ on each omitted active line and orthonormal coordinates on all full factors. Grouping by rows in the selected wedges proves the bound, since all starting vectors of a row in that atom occur together. Integrate and average over cells to get at most $h(u_j)/6$ by concavity, where $u_j$ is the limiting starting mass. The other contributions, after averaging and using common row prices, are
$$
               \sum_i d_i\log\|v_i\|_x-\sum_j(1-u_j)\log x_j .
$$
Here $d_i$ are the successive normalized increments. Emergency columns have zero limiting mass on termination. Optimization gives the transport term with coefficient $1/2$ and residual correction
$$
                  \tfrac12\sum_j h(1-u_j)-\tfrac12\sum_i h(d_i).
$$
Discarding the last subtraction proves (1) with the transport from CP111-D (2). The bound holds on any finite set of primes with separate depths, hence for the full ordinary cost by taking the supremum last.

For rank limits approximate with finite staircases on common grids. Appending coordinate columns ensures finite-stage termination, with their limiting masses tending to zero. Ranks and fixed-modulus charges converge by CP111-D §1, and the feasible transports have compact limits. The bound is continuous in the masses. Thus the same inequality holds after taking the supremum. The exact-cut construction of [CP111-D](column-degree.md) applies with the reduced elementary cap in (1). For independent nonnegative replication of entire named packets use [CP120-S §4](shift-flags.md). Regard each refined presentation as the image of the same named generated system. It preserves distances and every truncated charge on that system, so the common degree transports to it. This does not assign a degree to an arbitrary enlarged language that simultaneously exposes the pieces of every possible refinement.

**Boundary.** The current proof can distinguish any one packet as the unrestricted one, but requires the indicated secondary flags on all others in a common test. It does not cover two independently unrestricted packets, general monotone regions in many secondary variables or a permutation mixing arbitrary alphabet factors. The local argument is the type $D$ splitting of CP106-D and the frame estimate of [CP116-P §4](ordered-paths.md). The new input is the lift on the actual shift lattices and the ordered comparison with unequal shifts, which also allows the distinguished packet to occur inside each of the products.
