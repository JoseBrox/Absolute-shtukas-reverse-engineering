# CP116-P. An all-prime comparison from three moving flags per factor

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-116-ordered-paths.md) · [Limits and applications](ordered-limits.md) · [Separation](ordered-separation.md)

We work with the **original integral labels**. On the opposite flags below one needs only integral decompositions for one step from each flag at a time. The conclusion prices all the levels of the three flags in arbitrary orders, even across interacting factors. The proof uses a different auxiliary decomposition for each order. The arithmetic comparison is on the given lattice for all orders at once.

## 1. Statement

Let $E=\bigotimes_f E_f$ be a tensor product over the integers of finitely many nonzero free lattices of finite rank, $b=\operatorname{rk}E$. On each $E_f$ take up to three increasing flags of primitive sublattices, called colors. Include zero and full and use the primitive intersection for every rational step. We require the following property.

**Triple hypothesis.** For any choice of one step per color on a factor there is an integral direct decomposition into lines with arbitrary zero or full marks and planes on which the three marks are the three lines
$$
                  \mathbf Ze_1,\quad\mathbf Ze_2,\quad
                  \mathbf Z(e_1+e_2)
$$
in some order. Pad missing colors by zero. No compatibility between the decompositions is required. In particular we do not suppose that complete flags admit this splitting.

**Transition hypothesis.** When one color grows from $U$ to the next $U'$ with the other two marks $Y,Z$ fixed, require a simultaneous integral decomposition as follows. On lines the marks are zero or full. On planes $Y,Z$ are the axes and $U,U'$ each range increasingly through zero, diagonal, full. It suffices to check this on the transitions used. Unchanged flags are allowed. **This follows from the triple hypothesis** if for each $W=Y,Z$ one has
$$
                U'\cap W=0\qquad\text{or}\qquad U+W=E_f.         \tag{T}
$$
Sums here are integral. This is the case, after retaining all intermediate word layers, in the flat Gaussian construction. We prove the assertion below.

Take any integral $r$-by-$q$ matrix $B$ of full row rank, $r>0$. Assign each column to a color on one factor, extended by full lattices on the others, or give it just one constant level. Repeated columns assigned to the **same** color on the same factor form a group. Their flags and regradings are synchronous, so at any one threshold the whole group uses the same step. Constant columns can each have their own score. There is no bound on $r,q$, the number of factors, the length of any flag, or the sizes of the entries. Groups on different factors may meet the same output rows.

Give each column $i$ a unimodular adapted basis $c_{ia}$ of $E$. Use the actual columns $M_{ia}=B_i\otimes c_{ia}$ and the optimized values of [CP109-F §§1, 4](filtered-bodies.md). For scores $z$ on the levels, nonincreasing in the order of entry, write
$$
 \Delta_p(z)=b^{-1}\max_{I}\left(\sum_{ia\in I}z_{ia}
                       -\operatorname{ord}_p|\det M_I|\right),
 \qquad J(z)=b^{-1}\max_I\sum_{ia\in I}z_{ia},                     \tag{1}
$$
where $I$ runs through bases. These readings are independent of the adapted bases. They are the maximal positional face of the placed two-site matrix and the local determinant of the actual scaled lattice sum. See also [CP108-W](witt-placed-loss.md) for the integral linear quotients.

Process the levels in **any** total order respecting each group, one whole group level at a time. At each step $j$ let $S_j$ be the rational span of all entries so far, $S_0=0$, and $N_j$ the lattice supplied by this new level (one can include the preceding levels of that group). Put
$$
 d_j=b^{-1}\dim(S_j/S_{j-1}),\quad
 Q_j=\Lambda(S_j)/(\Lambda(S_{j-1})+N_j),\qquad
 \Lambda(S)=S\cap E^r.
$$
Write $d(z)$ for the sum of $d_j$ times the corresponding level scores. On a path satisfying the transition hypothesis refine each group step by any order of its columns within that step and let $s_i$ be the total normalized rank taken from column $i$ in the refinement. In particular $0\le s_i\le1$. These numbers are computed on the original diagram.

**Theorem.** There is one nonnegative transport $w$ supported on $B$, of row sums one and column sums $s_i$, such that, with $h(t)=-t\log t$, $h(0)=0$,
$$
 \begin{aligned}
 \sum_p\log p\ \sup_z\{d(z)-\Delta_p(z)\}
 &= b^{-1}\sum_j\log |Q_j|\\
 &\le C_2(B,w)-\tfrac13\sum_i h(s_i),\\
 C_2(B,w)&=\sum_{ji} w_{ji}\log |B_{ji}|+\tfrac12\sum_{ji}h(w_{ji}).
 \end{aligned}                                                    \tag{2}
$$
Here the index $j$ in $C_2$ labels output rows. Ignore zero entries of $w$ in the log term. Each prime may use a different regrading. If the order reads a given $z$ from high to low then $d(z)=J(z)$ and $s$ is a subgradient under **individual** column shifts, including at ties. The bound with just $C_2$ extends by mixing to all admissible grouped allocations. For one column per color this includes **every** shift subgradient at the given scores, see [CP116-L §1](ordered-limits.md). The coefficient $1/2$ of row entropy cannot be reduced in general. With constant columns and $B$ having rows $(1,1),(1,-1)$ the gap summed over primes is $\log 2$, and the maximum row entropy is $2\log 2$.

The target of Alpöge, Anonymous and Claude in [M64137, w988133.star](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L138-L201) has the full row entropy, a finite prime list and an existential shift subgradient. Our assertion concerns this comparison on the indicated inputs. It does not construct their entire space. The allocation formulation follows [Support H](ulam-heights.md) on Ulam.ai's question. No existence theorem for either programme is an input.

## 2. Two adjacent levels

Here is the integral proof of the sufficient test (T). It uses the elementary type $D$ decompositions of [CP106-D §2](arithmetic-of-one-flag-and-two-subspaces.md) and [CP113-G §1](moving-arms.md), with an important restriction on simultaneous integral splitting.

If $U'$ is disjoint from both marks, decompose the triple at $U'$. On $U'$ itself the part inside $Y+Z$ is exactly the direct sum of the diagonals on the planes. The remaining generators come from lines occupied only by $U'$. Choose a basis of the diagonal part adapted to the intersection with $U$. This is a common unimodular basis change on both sets of plane axes. In the free quotient of $U'$ by this diagonal part the projection of $U$ is primitive. Indeed $U+(Y+Z)$ is primitive by the triple hypothesis at $U$, and intersecting it with $U'$ gives $U+(U'\cap(Y+Z))$. Choose an adapted basis of the quotient and lift the projected generators of $U$ inside $U$. This changes only the free complementary lines and respects $Y,Z$. We now have the required joint decomposition. If $U$ sums to full with both marks, apply this proof to the annihilators in reverse order and dualize. Primitive plane triples remain primitive plane triples under duality.

In the mixed case suppose $U+Y=E_f$ and $U'\cap Z=0$. Then $U'+Z$ is primitive by the triple hypothesis. Apply CP113-G §1 with the first chain just $Y$, middle chain $U,U'$ and last chain just $Z$. Its remaining hypothesis is primitivity of $Y+Z$, also automatic. On a plane of that lemma where one of the outside marks is zero or full the other two proper directions split integrally into coordinates. On the other planes we have the required axes and diagonal. Interchange $Y,Z$ for the other case.

This argument needs **both** ends of the edge. For example, simply projecting several scalar columns onto the two axes and claiming that their diagonal image is primitive inside the two projected images would be invalid. The two maps $(x,y)\mapsto x$ and $(x,y)\mapsto x+2y$ have full separate images and joint image of index two.

## 3. A single model along an order

**Lemma.** For any one interleaving there exist integral flags on auxiliary factors of the same ranks, simultaneously split into fixed lines and planes on each factor, with one direction per color on each plane. At every transition there is an integral isomorphism carrying the old and new marks together to the original ones. The isomorphism may depend on the transition.

**Proof.** Work separately on each factor. At a vertex of the order the multiplicities of line masks (subsets of the three colors) and of the distinct-line plane are intrinsic. The triple intersection counts the all-marked lines, and the pair intersections then count the two-marked lines by subtraction. The dimension of a mark intersected with the sum of the others, less the dimension of the sum of its two pair intersections, counts the planes. Subtract from the individual dimensions to recover the singletons and use total dimension for the empty lines.

For each edge take its joint decomposition. View both ends in the vertex types just counted, splitting any coordinate plane into two lines. Match equal types arbitrarily across consecutive edges. The following are all possibilities.

* A line persists with a mask that only grows.
* A marked plane persists with the same three named lines.
* Two lines with the two different singleton masks $Y,Z$ start a marked plane when $U$ grows from zero to the diagonal.
* When the moving mark goes from a proper line to full, the plane ends with two lines. Each mask contains the moving color and one of the other two colors.
* A jump from zero to full on an axes plane can be split into line jumps.

In particular, no line after the end of a plane can ever help start a new one. Before the start of a plane each entering line has carried at most its specified singleton. Thus each plane together with its earlier and later lines can be realized on **one** integral plane for its entire history. Use the three standard lines named by the colors. Before entry use the two entering colors as axes and after exit use the two remaining proper colors as axes. Either pair is unimodular. A color absent on entry may appear on the diagonal, and a color full on exit stays full on both subsequent lines. This gives nested flags on the same plane even when the entering and exiting colors differ. All histories begin and end on lines because the paths start empty and finish full. Unpaired histories use fixed lines. An isomorphism of an ordered triple of these lines is integral, since any permutation is implemented by a unimodular matrix up to signs. This constructs the required models and proves the lemma.

Take tensor products of the edge isomorphisms, using any matching of the unchanged vertex types on idle factors. They intertwine every scalar column, every primitive span at the two ends and every intermediate subset of columns in a synchronous jump. Thus $Q_j$ itself, all $d_j$ and the refined $s_i$ coincide for this order, without any estimate or replacement of covolumes. This argument never asserts that the auxiliary model agrees at thresholds outside the path.

## 4. The determinant and its price

An ordered basis is one taking exactly $bd_j$ entries at each level. It spans every prefix there. In a unimodular target frame adapted to the primitive prefix spans the corresponding determinant is block triangular. The least possible $p$-order is $\sum_j\operatorname{ord}_p |Q_j|$ by the maximal minors in each successive quotient. Choices on different levels are independent. Using this basis in (1) gives the upper bound for the polar cost. Giving the levels strictly decreasing rewards in the chosen order and sending all gaps to infinity gives equality, since there are finitely many bases. This is the successive-face argument of [CP109-F §5](filtered-bodies.md). The order with columns refined is greedy, so there is also a basis attaining the refined counts, even though its determinant need not have least order. At scores read by the order its counts support the geometric maximum.

Use the auxiliary model only to bound the integer product of the orders. On each plane choose two of the three lines as orthonormal coordinate axes. Choose the **same omitted color on all planes of a factor**. A column's adapted basis can be a union of standard vectors and orthogonal two-dimensional blocks with a primitive high vector of length one or $\sqrt 2$, completed by a coordinate unit vector of determinant $\pm1$. Indeed the column sees only one active factor and we use coordinate bases on all other factors. Even if its flag skips the middle mark on some planes this description works. A constant column uses just coordinates.

Set $t_i=s_i$. In any basis realizing the refined counts, the log volume of the $bt_i$ coefficient vectors in column $i$, divided by $b$, is at most
$$
         \tfrac12\log 2\ \min(t_i,1-t_i)
$$
if its color was omitted and zero otherwise. Only a pair with exactly one vector selected can cost anything. The refined counts are fixed by ranks before choosing coordinates. Averaging the bounds over the three choices per factor shows that a choice exists with total cost at most $\tfrac16\log 2\sum_i\min(t_i,1-t_i)$. A greedy basis exists in every such frame.

Factor out these volumes by orthogonalizing separately inside each group of selected vectors of an individual column. The remaining determinant has normalized log at most
$$
     \sum_{ji} w_{ji}\log |B_{ji}|+
                 \tfrac12\sum_{ji}w_{ji}\log(t_i/w_{ji})
     =C_2(B,w)-\tfrac12\sum_i h(t_i).
$$
Indeed scale those orthonormal frames by $e^{x_i/2}$, bound the squared determinant by the product of the diagonal Gram block determinants and each block by its mean eigenvalue to the power $b$. After division by $2b$ subtract $\sum_i t_i x_i/2$ and minimize, giving the display by row log-sum duality [CP111-D §2](column-degree.md) with squared entries and the factors $t_i$. A nonzero permutation term gives feasibility and the maximum is attained on the closed transport polytope. This is the block estimate of [CP099-D2](parity-powers-and-entropy.md). Finally $h(t)\ge\log 2\min(t,1-t)$ by concavity on the two half intervals. The integer determinant bounds the product of all successive indices by divisibility at every prime. Combining the estimates proves (2).

The proof uses the actual ordered two-site maxima and integral saturation. It has no accumulated factor for the number of levels or tensor positions. It does not bound the volume of the original complete adapted frame in a chosen real metric, nor give a simultaneous auxiliary decomposition for all orders.
