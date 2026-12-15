# CP114-X. A mixed product move on sixteen letters

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-114-random-flags-flat-triples.md) · [Earlier obstruction](quarter-corrections.md) · [Arithmetic on the balanced arms](flat-triples.md)

We realize the actual change of alphabet in [CP113-Q §4](quarter-corrections.md) between two subdiagrams of one integral model. It carries an additional bit as well as both product partitions. All ranks and integral indices on those subdiagrams agree, even before taking the limit. The construction also gives one common system on the three frames, with two versions of the Gaussian limit. The move is local to the specified diagrams. A separate disjoint-quarter obstruction in §5 rules out a global permutation action retaining all these readings.

## 1. Random subspaces in place of fractional scores

Use the four bits $x,y,z,w$ and the three pairings of [CP113-X §1](sixteen-letters.md). In the lattice $L=\mathbf Z^4$ let $B_i$ denote the corresponding coordinate line and $B_{ij}$ the line of $e_i-e_j$ for parity of bits $i,j$. These are the edges of the graph with a common vertex 0. The associated letter functions are over $\mathbf F_2$. Any pair of flags of edge spans splits integrally by the forest and rectangle argument there.

Set $h=\log2$, $u=H_{\rm bin}(1/4)/h=2-\frac34\log_2 3$. In particular $4/5<u<5/6$. On **each tensor position** sample a type with probabilities
$$
      \Pr(+)=\Pr(-)=f=2u-\tfrac32,\qquad
      \Pr(*)=\tau=4(1-u).
$$
They are positive and sum to one. In type $*$ also sample a uniform four-bit letter $m$. Use these same data for all marks and frames on the position.

Each partition on a two-bit factor gets a primitive subspace of its plane. Give its subspace score one and the quotient score zero. Empty information, a balanced bit and discrete information always get zero space, the corresponding line and the full plane. Use $U_i$ for the singleton $i$ against the other three and $C_{ij}$ for the partition with singleton classes $i,j$. Let $B(i,j)$ be the balanced bit with $\{i,j\}$ as one of its two fibers. Use the projection of $m$ to this factor in the table.

| Type | $U_i$ | $C_{ij}$ |
| --- | --- | --- |
| $+$ | full plane | full plane |
| $-$ | zero | $B(i,j)$ |
| $*$ | zero if $i=m$, otherwise $B(i,m)$ | $B(i,j)$ if $m\in\{i,j\}$, otherwise full plane |

Each inclusion under refinement holds on every position. In particular if $U_i<C_{ij}$ and $C_{ij}$ is only a line, then $U_i$ is zero or that same line. Expected dimensions for $U_i,C_{ij}$ are $2f+3\tau/4=u$ and $1+f+\tau/2=3/2$. Multiplication by $h$ gives exactly the entropies. Products use direct sums in the two planes.

A partition that is a product for two different pairings retains just a subset of the four individual bits, by projection of its equivalence relation. Its subspace is therefore independent of presentation. If two product partitions in different frames are comparable, insert between them the product of individual bit relations obtained by projecting the finer relation to the four bits. This is a separator since projecting to a pair of the other frame gives the product of those two projections. Every retained bit lies in the finer subspace and the coarser one is contained in the retained span. Thus **every comparable list gives an actual integral chain** at each position. This is also why the new choices can be used without the mixed comparable-pair error of CP113-Q §3.

For a signed chain give successive subquotients the inverse-profile levels, in decreasing order, including a signed last level. Equivalently sum the partition indicators with their nonnegative drops and add the last level on the entire support. Use zero levels on unused coordinates. Flags of product chains are formed by the union of the two scored plane bases. All upper steps are edge spans. No scalar residual attached to a singleton or a three-class partition is used.

## 2. Two Gaussian limits

For a profile on a single position write $t_1,\ldots,t_4$ for the scores in an adapted basis and $\bar t$ for their mean. At $n$ positions use independent samples of §1 and take tensor convolution on $L^{\otimes n}$. The scores on position $l$ are
$$
       2\sqrt h\,a_l V_l(t_j-\bar t).
$$
Add the scalar shift $2\sqrt h\sum_l a_l G_l\bar t_l$ with independent standard normals $G_l$, common to the profiles and independent of the masks and $V_l$. Use either of the following laws.

* **Flat.** $a_l=1/\sqrt n$, $V_l=1$.
* **Harmonic.** $a_l=1/\sqrt{lH_n}$, $H_n=\sum_{l\le n}1/l$, $V_l=|Z_l|$ with independent standard normals $Z_l$.

Use the same law for every mark in a diagram. In either version the limiting pair law is Gaussian with covariance
$$
                     h\,\mathbb E\sum_{j=1}^4 t_j t'_j             \tag{1}
$$
where scores are paired in a simultaneous integral splitting of the two coefficient flags on one position. Indeed take an independent uniform index in each such basis. The covariance of the centered terms plus the scalar contribution is (1) after summing the squared weights. Every fixed linear combination before weighting has bounded third absolute moment. Expansion of its characteristic function to second order has total error bounded by a constant times $\sum_l a_l^3\le\max a_l\to0$, proving the assertion including singular pairs. For compatible lists, summing the expected dimensions of successive subquotients gives the prescribed inverse-profile integral. In particular a nonzero norm gives continuous marginals. A zero norm means zero scores almost surely, with the exact closed-cut convention.

The limits are rank constructions with actual common lattices. Use expected rank divided by $4^n$ and a common free ultralimit for arbitrary joint lists. Use primitive intersections before reduction and the contractions of [CP111-D §1](column-degree.md). The same paired splittings work after reduction. Rank completion, disjoint addition and shifts on the stated coordinate supports work as in [CP113-X §§3–4](sixteen-letters.md). In detail, on disjoint supported factors the scores and their means add in a common splitting, so the upper steps are the convolution at finite stages. A bounded finite grid with a threshold buffer gives the same operation in the limit by the marginal laws. On a common coordinate support adding a level adds a scalar there and zero outside in a paired basis, preserving the squared distance. Bit flips and permutations act on the masks and lattice simultaneously. The global type is invariant and the letter is uniformly permuted. A local permutation within a two-bit alphabet permutes its three lines integrally on that frame, by the three-vertex action.

In the harmonic version, whole-alphabet replication with fixed nonnegative multipliers of squared sum one preserves all generated joint ranks and fixed-modulus costs. Sort the multiplied weights and match to the padded original list by [CP111-R (1)](replicated-degree.md), coupling the entire mask and both normal samples at each matched position. In each profile's own splitting the mean squared error is its variance times the squared weight discrepancy, which tends to zero. Use the same threshold buffer and rank contractions. This does not identify the two versions on unrestricted joint lists. In the flat version the three-cut laws and their replication are computed separately in [CP114-G](flat-triples.md).

### 2.1. A flat system with simultaneous subdivision

For the flat version we can make the choice of stage lengths precise on one space, even before imposing the three-cut condition. Use bounded half-open intervals $I\subset [0,\infty)$ of positive length as labels for independent whole alphabets. At a given precision $t$ take positions $k e^{-t}$ for integers $k\ge0$, with independent copies of §1 and the scalar normals there. On $I$ use weight $1/\sqrt{e^t |I|}$ at each position of $I$, zero elsewhere. For each finite diagram work on an encompassing bounded interval, padding by full factors when enlarging it. Use expected normalized readings averaged over $0\le t\le R$ with measure $dt/R$, then a common free ultralimit as positive integers $R$ tend to infinity. These are measurable finite-diagram readings. Every bounded initial precision range is negligible. The sum of squared weights on an interval tends to one, so the pair law just proved is unchanged there.

Every single interval gives the same joint rank and fixed-modulus law. For $[0,a)$ the number of positions and normalization agree with $[0,1)$ at precision $t+\log a$. Translation of the averaging range changes a bounded average by a quantity tending to zero. A change of left endpoint changes the count by at most one. After matching slots and padding, the mean squared score discrepancy in a profile's own basis tends to zero. The continuous marginal and the contractions prove the assertion, including for all generated expressions. The same proof gives invariance under simultaneous dilation of a finite interval diagram, or rearrangement of disjoint pieces of equal lengths.

If $I$ is partitioned into subintervals $I_j$, put $c_j=\sqrt{|I_j|/|I|}$. Summing the copied profiles on these pieces with multipliers $c_j$ gives **exactly** the original score on every position, including the scalar part. This is an identity of filtrations at every precision by tensor convolution, common to every row. It respects further subdivisions and can be done separately on disjoint parents. Common relabelings as in §2 can be undone simultaneously on each piece. Any fixed nonnegative multipliers of squared sum one occur, omitting zero pieces. Thus this version uses actual copies of the same single-interval rank law with independent slot samples given the precision. The bound at each fixed modulus passes to the supremum after the limit.

The lengths are part of the presentation. We have not proved that changing the **relative** lengths of unrelated intervals in a mixed diagram preserves every joint reading. The simultaneous subdivision identity does not authorize independently changing lengths while keeping the old multipliers. Nor does it imply that a mixture over the common precision is a product of the limiting laws for arbitrary nonconvergent joint readings. On the fixed triple templates of CP114-G the relevant limits exist, and independent disjoint packets there have product laws.

## 3. A literal permutation with an integral transport

Write $C(i,j)$ for reporting bit $i$ and also bit $j$ when $i=0$. Consider
$$
 X=(\mathbf1_{\{x=y=0\}},z),\qquad
 Y=(x+z,C(y,w)),\qquad Y'=(C(x,z),y+w).
$$
Here and in the following permutation, addition of bits is modulo two. The change $(x,y,z,w)\mapsto(x',y',z',w')$ is
$$
 x'=y,\qquad z'=z+(x\lor y),\qquad
 (y',w')=
 \begin{cases}
     (x,x+w),& y=0,\\
     (w,x+z+w),& y=1 .
 \end{cases}                                                     \tag{2}
$$
For $x'=0$ recover $x=y'$, then $z$ and $w$. For $x'=1$ recover $z=z'+1$, $w=y'$ and $x=w'+z+w$. Thus (2) is bijective. It preserves the partition $X$, flipping $z$ on its larger two classes. It sends $B_y$ to $B_x$. For $y=0$ the two additional target readings are $z'=x+z$ and $y'+w'=w$. For $y=1$ the only additional reading is $y'+w'=x+z$. Thus it sends $Y$ to $Y'$.

**Integral assertion.** The two flags $0<B_y<Y<L$ and $0<X<L$ are simultaneously isomorphic to $0<B_x<Y'<L$ and $0<X<L$ at each matched position, allowing repeated subspaces. In the target interchange $m_x,m_y$ while retaining the type. This is a measure-preserving coupling of coefficient samples. It need not be the permutation (2) of the physical letters.

Write $U$ for the source singleton subspace in the $xy$ plane. Its target is obtained by interchanging the two axes. The two $X$ spaces have dimension $1+\dim U$ and their intersections with the indicated first bits agree in dimension. The two $Y$ dimensions also agree, since the decision for $C(y,w)$ uses the same side as the target $C(x,z)$ under this coupling. In the source the projection of $Y$ from the $xyz$ coordinates onto $xy$ identifies its two generators $e_x-e_z,e_y$ with a basis, with a possible additional independent $e_w$ outside. Thus $\dim(X\cap Y)=\dim U$.

In the target $Y'$ contains $e_x,e_y-e_w$ and optionally $e_z$. Its intersection with $X$ has dimension
$$
 \dim(U\cap B_y)+\mathbf1_{\{C(x,z)\text{ is full in the target}\}}.
$$
This is $\dim U$. In types $+,-$ it is immediate. In type $*$, when $m_y=1$ the second term is one and $U$ is a line different from $B_y$. When $m_y=0$ the second term is zero and $U\subset B_y$. This proves all rectangle dimensions agree. Both pairs of flags are integrally split, so matching their rectangle bases gives a unimodular transport. Choices can be fixed on the finite sample set.

Tensor these transports. All scores, means and scalar shifts are carried over, so the result holds for arbitrary thresholds and signed levels on the two indicated chains. It also holds for every rational row expression in their steps, with scalar matrices unchanged, including primitive saturation, every finite group of successive indices and every prime reduction. In particular the covariance on each side is $hu$, exactly closing the former gap $(h-H_{\rm bin}(1/4))/2$. Bit symmetries give the conjugate moves. This is stronger than matching one covariance, though it does not supply a coherent action for arbitrary products of local moves on the entire family.

## 4. The balanced arithmetic in these geometries

The three signed balanced directions on one plane have scores $(1,-1)$ there and zero on the other plane after choice of units. Their mean is zero, independent of the masks in §1. Split the tensor into the summands given by assigning each position to one plane or the other. Under dimension weighting these assignments are independent fair bits. In each summand the active packet is a tensor of planes with uniform absolute amplitudes in the flat version. Its number of factors divided by $n$ tends to $1/2$ in probability by the variance bound. More generally one may use the same magnitude on both planes, with any simultaneous permutation of directions per plane. Thus the flat theorem applies on the actual subdiagrams of this model. In the harmonic version the same thinning and sorting calculation as CP113-X §4 recovers the original harmonic balanced rank and fixed-modulus laws. Changing the unbalanced marks has not proved any new equality between flat and harmonic three-arm laws.

## 5. A remaining test and a bound on this approach

Take two disjoint singleton events on one bit pair. Their normalized covariance divided by $h$ is $2f$, since in type $*$ nonzero different singleton lines are distinct. For overlapping bit pairs with contradictory values on their common bit it is $f$. In type $*$ containment of the common line would require agreement with the sampled value on that bit for both. In type $+$ the two planes intersect in one line. Thus the new construction fails a different permutation test. In particular it must not be used as if it were the second correction of CP113-Q.

Here is a restriction on improving this construction just by changing the sampling. Retain the three frames, zero-one scores, the three balanced lines and only zero, those lines or full for each singleton. Allow **any** joint randomization with bit symmetry, all nested inclusions, and symmetry of the local distribution on each four-letter factor under its own permutations. Require the product equality of §3 in covariance. Then no such sampling can give all disjoint-quarter pair equalities.

Indeed $\dim(X\cap Y)=\dim U$ still holds. The other intersection has expected dimension $\mathbb E\dim(U\cap B_x)+1/2$. Thus the probability that a given singleton line or plane projects nontrivially modulo any one balanced line is $1/2$. By inclusion, for either singleton of $C_{ij}$ that projection modulo $B(i,j)$ can occur only when $C_{ij}$ is full, an event of the same probability. Hence the events coincide almost surely.

Draw a graph on the four labels with edge $ij$ when $C_{ij}$ is full. A vertex of degree zero has zero subspace, a vertex of degree two has the line to its missing neighbor, and one of degree three has a full plane. These are all possibilities. The nonempty graphs are a triangle, a four-cycle, a complete graph missing an edge and the complete graph. Write $t,z,d,q$ for their probabilities. The probabilities of a full singleton and of a line are respectively
$$
 q+d/2=f,\qquad 3t/4+z+d/2=3(1-u).
$$
These follow by counting and solving the equations for mean rank and nonzero projection probability. Two distinct singletons in the same factor have mean intersection
$$
                         z+7d/6+2q .
$$
For a bit and one of its two values let $a$ be the fraction of the two labels with that value whose subspace contains the bit line. Its mean square is
$$
                      \mathbb E a^2=t/8+z/3+d/2+q.
$$
For example a triangle gives one retaining label out of four for any bit, while a four-cycle retains all labels for just one bit. In a graph missing one edge all labels retain its bit and half on each side retain either other bit. Across adjacent factors with conflicting values, averaging over the other two label bits gives an expected intersection bounded by this mean square by Cauchy–Schwarz. The discrepancy is therefore at least
$$
            2z/3+2d/3+q-t/8\ \ge\ f-\tfrac12(1-u)
                 =\tfrac52u-2>0 .
$$
This explains why the remaining quarter test needs more than a better coupling of the same four-dimensional zero-one subspaces. It is not a no-go result for general rank filtrations.
