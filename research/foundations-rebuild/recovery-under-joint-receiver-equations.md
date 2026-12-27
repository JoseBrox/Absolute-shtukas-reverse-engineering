# Recovery under joint receiver equations

**F0.7a / F0.7b. Proposed by @artuskg (AI-assisted research).** Integrated as a scoped marked-recovery note. [Proof base `d743baab`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e).

Can an operation on several labelled receivers be tested one port at a time? Even one involution on two receivers can defeat integral recovery. There are two different reasons. Its joint relation may express addition although every pair of ports is independent. Even when the joint operation just permutes scalar channels in rational coordinates, the **same integral tag lattice** must still work across channels and depths.

We give a finite decision for recovery from reductions of actual reports in a class of jointly constrained networks. For fresh solutions we give an exact local criterion. When two independent signals can be compared, it becomes one rounding test per prime of the specified finite support. We decide this test in all ranks when the channels can be addressed independently. The two-label switch in §8 passes the raw test for every coupling depth $r\ge1$. At the prime $p$ of the coupling, fresh recovery holds for $r=1$ and fails for $r\ge2$. The failure is realized on the marked returns with a fixed scalar observation.

Section 9 compares this with testing just the valuation of one reading. The starting points are the [scalar-unit question](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/PLAN.md), the [partition theorem on main](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md) and the proposal on [changing coordinates, #77](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/afe9153711d28ef11f4b689efdd8b29d3175be6c/research/foundations-rebuild/changing-receiver-coordinates-and-growing-depths.md). The latter treats a single-label invertible rational graph on the tags. We use its ideas of feedback, weighted elimination and rounding, with proofs here for quotient maps and simultaneous lattices. No result of #77 is needed as an accepted theorem. The [switches on original cuts](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/kernel-switches-on-original-terminal-cuts.md) and the [fresh lower-edge test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/intrinsic-earlier-source-change-on-the-original-terminal-target.md) concern specified source windows. Our operations and observations are defined below.

## 1. The class and the questions

### Marked input

Use the fixed [entry-11 signed OR3/K repair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md) with opposite arrows $-N^{\mathsf T}$. We take the following identities from [overlap §§1–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/gluing-overlapping-marked-receivers.md), [the integral kernel and cycle rule §§1,3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/different-receiver-overlaps-and-the-cycle-obstruction.md) and [partition §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md).

* Prescribe both old probes zero at each of the six receivers. This leaves exactly the reductions of the stable readers at every prime power. At two the extra directions pair by $-I_2$ with the probes. The stable lattice has rank 181 and the return $z=H_{\rm fix}r$ has primitive free image $F$ of rank 16 with unit nonzero Smith entries.
* The six positive raw receivers use the same stable rank-16 lattice in the 64 word coordinates. On that lattice $f,a,b$ form a split triple. In the stable ordering of the overlap proof their three unit lifts are $D_4-D_2,D_2-D_6,-D_2$. Write $f_i$ for $f$ at receiver $i$, and $a,b$ without subscripts for the readings at 0. The actual parents are $2a,2b$. No halving in a residue ring is used. At 0 supported differences with zero triple are radical. At $i>0$ vanishing of $f_i$ alone suffices.
* Put
  $$
   y^\circ=(2,9,-37,17,-7,83),\quad q_i=14y^\circ_i\ (0\le i\le5),
   \quad c=f_0-4a,\quad x_i=f_i-2y^\circ_i a\ (i>0).
  $$
  The kernel changes are an arbitrary change of $b$ and independently
  $$
                  \delta a=7g,\qquad \delta f_i=q_i g\quad(0\le i\le5).
                  \tag{1}
  $$
  Both lifts exist integrally. Thus $c,x_i$ are integer readings of the return. Formula (1) also describes the zero-return marks over every prime power, where the parameter $g$ need not be unique. In particular $q_0=28$ is the weight of **$f_0$**, whereas the weight of $a$ is 7.

### Local and joint operations

Fix a finite nonempty set of colours. Colour $s$ has $d_s\ge1$ parallel tags, with rational signal space $V_s=\mathbf Q^{d_s}$. At each vertex use one local type independently on every tag. The same finite menu is available in every colour, including the bare unrestricted type and the bare zero-return type $z=0$. A type imposes fixed homogeneous integral equations on $z$ and private variables. Call them hard equations. It can also specify a finite list of integral scalar forms $\ell_j$ on those variables and $z$. At each vertex impose
$$
                \ell_j=m_j t_j,\qquad
                m_j=\prod_{p\in\mathcal P}p^{k_{jp}},\qquad k_{jp}\ge0.
                \tag{2}
$$
Here $\mathcal P$ is a fixed finite nonempty prime set. The exponents are chosen independently for each form and vertex, the same on all tags there, and the slacks $t_j$ are new and private on each tag. The choice 1 for $m_j$ removes the restriction on the old variables. No other local equations constrain the reader.

A joint operation has a finite list of slots $(s_j,i_j)$ specifying a colour and a receiver label. On the actual raw readers impose the same system in each of the 64 coordinates, with private witnesses per coordinate and occurrence.
$$
                         \sum_j A_j u_j+Cw=0.                    \tag{3}
$$
All matrices are integral. Its **normalized rational relation** is
$$
      R=\{(v_j)\in\textstyle\prod_j V_{s_j}:
                  \exists w,\ \sum_j q_{i_j} A_j v_j+Cw=0\}.
                  \tag{4}
$$
Require each single-slot projection of $R$ to be onto. Such a relation is called subdirect. In particular (4) may be the graph of an invertible matrix on a whole tuple with singular individual blocks. It need not be a graph. Normalization is used only in characteristic zero. Keep (3) with its private witnesses and all nonunit factors.

Use a fixed finite menu of these operations. Include literal sharing of the same raw reader at any label within a colour. Arbitrary finite diagrams are allowed. The slots of any occurrence can be attached independently, including coincidences and repeated use of a port. Equivalently one may group distinct labels of a colour on one unrestricted auxiliary vertex and wire its readers separately by literal sharing. This availability is important. The equations are [integer word operations](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/integral-relations-and-their-determinant-lines.md) on tagged copies. An arbitrary mixing of labels is an additional equation, with no assumption of a physical symmetry or an isometry.

At each stage keep the full returns on a fixed number of ordered distinguished vertices. A fixed observation uses homogeneous integral equations on them, auxiliary variables and external coordinates $(x,y)$ of fixed positive dimensions. Let $L_n$ be the integral report. Clearing denominators of whole witnesses gives its rational span as rational report. Extending that space gives the real report. In $E_h=\mathbf Z/p^h$ the **raw** report reduces $L_n$. The **fresh** report solves all the equations over $E_h$.

A convention has *recovery* if for every sequence of diagrams, exponents and fixed observation, the condition
$$
  \forall p\ \exists F_p\text{ over }\mathbf Z_p\ \forall h\ge1\
  \forall n\text{ sufficiently large for }p,h,\qquad
    \text{report}=\operatorname{graph}(F_p\bmod p^h)
    \text{ on the whole input}                                 \tag{5}
$$
forces $L_n$ eventually to be the full graph of one integer matrix agreeing with all $F_p$. No real convergence is assumed. This uses the convention of [repeated words §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/when-repeated-word-equations-recover-an-integral-graph.md). In the passing cases the scalar input index is eventually one, so both bounds in [rational flags §5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/rational-flags-from-finite-equation-windows.md) follow on menus eventually displaying every prime power.

## 2. Tests and theorem

**Pair projections.** Require each $R$ to consist exactly of the tuples satisfying all its binary projections. This is a rational rank test. Keep every such projection $B\subset V_s\times V_t$, with its slot labels, and its opposite. A proper projection means $B\ne V_s\times V_t$. Call the menu *mixed at 0* if a proper projection joins 0 to a nonzero label.

**Partitions.** Use the [uncapped partition test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md) with one extra restriction. Write
$$
             t_0=a/7,\qquad t_i=f_i/q_i\ (i>0),\qquad
             L=t_0+d_1c,\quad D=t_0+d_2c .                     \tag{6}
$$
Require distinct rational $d_1,d_2$ common to the menu so that each scalar local solution image on $L,D,t_1,\ldots,t_5$ is a partition subspace. This means independent values on equality blocks. **If mixed at 0, require $d_1=1/28$**, so $L=f_0/28$.

For $P$ use the hard menu. For $P^+$ add all hardenings, obtained by setting any subset of optional forms exactly zero, omitting the others. In both tests require a partition on the six labels when $c=0$. For a type with free $c$, choose a point with $c=1,t_0=0$ by (1). The $t_i$ on it must be constant on every block away from 0. Collect the values at nonzero labels in the block of 0 across all free types. Include $1/28$ if mixed at 0. At most two distinct numbers may occur. Use these for (6), filling unused places by distinct rationals. This works because imposing $c=0$ merges just the two virtual blocks in a free type. The slopes on other blocks can be absorbed into the independent values. A type forcing $c=0$ duplicates position 0.

**Subspace lattices.** For every $B$ put $K=\{x:(x,0)\in B\}$ and $K'=\{y:(0,y)\in B\}$. Subdirectness gives an isomorphism
$$
                       V_s/K\longrightarrow V_t/K'.             \tag{7}
$$
Indeed the second coordinate is unique modulo $K'$ at a given first coordinate, and reversing the roles gives the inverse. At each colour generate subspaces $\mathcal L_s$ from $0,V_s$ and the indicated kernels under sums, intersections and all transfers
$$
              A\longmapsto B[A]=\{y:\exists x\in A,\ (x,y)\in B\}.
$$
Use both orientations. Require each $\mathcal L_s$ to be distributive. Thus each triple must satisfy
$$
          (A+C)\cap(B_0+C)=(A\cap B_0)+C .                       \tag{8}
$$
The dual distributive law follows by applying this one twice. Section 3 proves finiteness in the passing case.

**Transport on quotients.** In a passing lattice call a nonzero element $J$ join-irreducible if it is not a sum of two strictly smaller lattice elements. Write $U_J$ for the largest lattice element not containing $J$, and set
$$
                     Q_J=V_s/U_J,\qquad W_J=(J+U_J)/U_J.
$$
Whenever $J\not\subseteq K$, (7) induces an isomorphism $Q_J\to Q_{J'}$ taking $W_J$ to $W_{J'}$ at the corresponding target index, as proved below. Require the group of all closed products on **$Q_J$** to be finite at each index. Testing only $W_J$ can miss a shear.

**Theorem.** Let $A$ mean passage of the pair, lattice and quotient transport tests.

1. Raw recovery holds exactly for $A$ and $P$. This is a finite decision. In particular it tests the full joint operation even when the matrix of a whole step has finite order.
2. Fresh recovery holds exactly for $A$, $P^+$ and the local mapping property of §5 at the finitely many $p\in\mathcal P$. That property is equivalent to a quantified family of finite linear tests. It applies to joint operations of arbitrary arity.
3. Under $A,P^+$, the simultaneous rounding condition of §6 at those primes suffices for fresh recovery. It is also necessary when the menu can compare two independent signals in the sense specified there. A single optional form $x_1$ on an unrestricted type suffices for this hypothesis. Section 7 gives a finite decision for this rounding condition when the generated subspace lattices are Boolean. In rank-one channels the obstructions reduce to three explicit tests, including the exceptional sign at two.
4. With just the optional reading $c$, §9 gives a different finite decision under the Boolean and labelled access hypotheses there. In particular the stronger rounding condition can fail in a passing unary case.

All failures in 1 or 2 admit scalar counterexamples with converging real graphs. No claim of a terminating algorithm for the general mapping property is made.

## 3. Rational splitting and hard systems

### Why the tests terminate

In a distributive subspace lattice in $V$ choose a longest chain $0=C_0<\cdots<C_m=V$. Record for $X$ the indices where $X\cap C_j$ grows from $X\cap C_{j-1}$. There the increase in dimension is exactly $\dim C_j-\dim C_{j-1}$, since $(X\cap C_j)+C_{j-1}$ must then be $C_j$. Equivalently $C_j\subseteq X+C_{j-1}$ by distributivity. Thus intersection of elements gives intersection of records by (8). Comparable elements with equal records have equal dimension, hence coincide. Intersecting two arbitrary elements with equal records proves injectivity. There are at most $2^{\dim V}$ elements. Consequently closure by (7), sums and intersections either stops or exhibits a failed triple after finitely many rounds. A failure in the generated lattice uses only finitely many expressions.

Here is the finite distributive lattice representation needed in this proof. Every element is a sum of join-irreducibles by descent. If $J\subseteq X+Y$, distribute intersection with $J$ to see that $J$ lies in $X$ or $Y$. Thus elements are precisely downsets of the join-irreducibles ordered by inclusion, represented by the indices they contain. In particular $U_J$ omits exactly the indices $\ge J$. Choose in each $J$ a complement of the sum of the strictly smaller elements. These complements split $V$ as a direct sum and split every lattice element. Indeed add them in an order respecting strict inclusion. The intersection of $J$ with the preceding sum is exactly that smaller sum by distributivity.

The intervals above $K,K'$ correspond by (7) since transfers in both directions are included. These intervals are the downset lattices on the surviving indices, those outside the downsets of $K,K'$. Their join-irreducibles, the principal downsets there, correspond in order. If $J$ survives, its entire upper set survives. Thus $U_J$ corresponds to $U_{J'}$, and $J+K$ corresponds to $J'+K'$. This proves the claimed transport on $Q_J,W_J$.

The graph of these indices uses all the transports and their inverses. Tree paths to a root in each component reduce all closed products to a group generated by finitely many based loops. Choose an odd prime avoiding the denominators of the generators and their inverses. Enumerate products from the identity in both directions, keeping one rational matrix per residue. A collision of distinct matrices gives a closed product of infinite order. Indeed their quotient has form $I+p^a D$, $a\ge1$, with integral $p$-adic $D$ having a unit entry. By binomial expansion the minimum valuation of the difference from $I$ rises by exactly one on raising to $p$, and stays unchanged on raising to a power prime to $p$. Otherwise the finite table closes and contains the group. Under passage, the list of all path matrices between any two indices is finite, by the same tree paths.

### Simultaneous splitting

At a root average a rational retraction $Q_J\to W_J$ over the finite group, conjugating on source and target. The result is still the identity on $W_J$. Transport it to the other indices in that component. Invariance makes the resulting retractions $\rho_J$ independent of the path. At colour $s$ put
$$
        S_s:V_s\longrightarrow\bigoplus_{J\in\mathcal L_s\ {\rm join\text{-}irreducible}} W_J,
        \qquad x\longmapsto(\rho_J(x\bmod U_J))_J .             \tag{9}
$$
This is triangular in the chosen complements with isomorphisms on the diagonal. In the $J$ output only inputs indexed by elements $\ge J$ can occur. It still splits every downset. On each $B$ the only requirements in these coordinates are the indicated transports on the surviving $W_J$. Necessity follows from invariance, and they impose exactly $\dim(V_s/K)$ independent equations, the codimension of $B$. By the pair test these describe every joint relation. We call these independent coordinate spaces *channels*.

This explains the level at which finiteness is needed. For example on $\mathbf Q^3$ allow the two binary relations transporting the first two entries by
$$
      \begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
      \begin{pmatrix}1&-1\\0&-1\end{pmatrix}
$$
and leaving both third entries free. Include equality of the second entry alone. The resulting lattice is the chain with proper nonzero members $\langle e_3\rangle,\langle e_1,e_3\rangle$. The individual layers have at most sign changes. The product on the two-dimensional quotient is a nonidentity shear.

### From raw readers to the split equations

Use the partition coordinates (6) at 0. At nonzero receivers take $f_i/q_i$ and fifteen further coordinates on the stable reader. When mixed at 0, use one common change of basis on the rank-16 stable lattice, divided at each label by $q_i$. Its first two covectors are
$$
                         f,\qquad 4a+28d_2(f-4a).
$$
They are independent and give exactly $L,D$ at 0. Complete by $b$ and thirteen other coordinates. At nonzero labels the second and subsequent coordinates are free supported directions. If there is no mixing at 0, proper binary links stay entirely at 0 or entirely among the other labels, so the changes for these two sets may be chosen separately. Indeed the pair test then gives a direct product across the two sets.

The rank-16 coordinates suffice because the stable lattice is the same at every receiver. A common rational basis change in word coordinates takes the rational system to 16 instances of (4), with all remaining endpoint coordinates zero. Private witnesses always exist on the projected relation. The only constraints from a hard vertex on its 96 positions are the local partition, by the kernel lift for $b$ and the free supported radicals. Use independent block values in $V_s$, with one rational section to all local variables and a basis for the kernel over zero blocks. The same analysis works for hardenings when $P^+$ holds.

Apply (9) to each block value. Each connected component of the resulting equations on channels has one root value fixed by the products on its loops. Such a value extends by path transport, and conversely. The fixed spaces, path matrices, local sections and sections giving (3)'s private witnesses come from finite lists. In particular, with boundedly many distinguished vertices there are only finitely many hard integral boundary lattices. Rational generators come from bases of fixed spaces of components meeting the distinguished blocks, and bases of private kernels there. Components missing the boundary and kernels at hidden vertices give zero report. Finitely many lists occur at the boundary. A common denominator realizes multiples of every generator integrally through the whole diagram, since the **products** on paths are from a finite list. The actual lattice is between this integral span and its saturation, a finite-index interval.

### Uniform correction for hard equations

Without (2), an approximate solution at depth $H$ can be made exact over $\mathbf Z_p$ with loss bounded independently of the diagram, also after a fixed observation. Here and below the cost of a fixed rational matrix is the maximum of zero and the negative valuations of its nonzero entries. Use maxima over the listed finite choices, add costs for successive operations, and take empty maxima zero.

1. In stable bases use Smith reduction at each vertex, losing at most the largest valuation of a nonzero local Smith entry. Before this step every projected pair equation on the raw endpoints held to depth $H$ minus a fixed cost. Its rows are rational combinations of (3), since they vanish on its rational kernel. Stable covectors extend to the raw lattice by saturation. After the vertex correction and the fixed changes of coordinates, all channel transports hold with error in $p^{H-O_p(1)}$ in fixed bases.
2. Along paths the errors add after multiplication by path matrices. Only the largest matrix cost is lost by the ultrametric inequality. Average a root value under its loop group to make it fixed, losing at most $\max_{j\le M}v_p(j)$ more digits for $M$ the largest of the finite group orders. Transport the corrected value exactly. Apply the local sections only to the changes.
3. The new endpoint tuples belong to the exact rational joint relations. In (3) the residual with the old witnesses lies in the image of $C$. Correct it by a fixed rational right inverse on that image. For sufficiently large $H$ all changes are integral.
4. For an observation use basis coefficients of the exact hard boundary lattice over $\mathbf Z_p$. Smith form identifies this lattice with the extension of the integer boundary. The observation equations in those coefficients and the observer variables come from a finite list, so one more Smith correction suffices. Lift the changes of coefficients by integer witnesses of the basis vectors.

These losses have finite prime support. This proof uses the integral presentations even when (3) has a proper sublattice as its actual image.

### Raw recovery

Restoring (2) leaves the rational span unchanged and leaves every exact $\mathbf Z_p$ report unchanged outside $\mathcal P$. Discard the hard integral reports occurring only finitely often after observation. By raw (5) every remaining hard report extends at every prime outside $\mathcal P$ to the full graph of $F_p$, by compactness and separation by all finite reductions. One such prime gives a rational graph by ranks, the same for all recurring reports. The actual reports are thus injective over finite-index input lattices with no prime divisors of the index outside $\mathcal P$. At the finitely many other primes use raw (5) at depth one. Eventually the index is one. This proves the raw implication and agreement at every prime.

## 4. Necessity of the hard tests

A zero-return copy serves as a terminal with vector gauge $g$ from (1). For rational realizations choose common prescribed raw readers, linear in $g$. Choose a stable rational reader $d$ with $(f,a,b)=(1,1/4,0)$ and take $q_i d g$ componentwise at receiver $i$. At 0 this has $a=7g,c=0$. The adjustments from an actual kernel lift are supported radicals. This is a **rational** convention, with denominators to be cleared on entire witnesses.

On such terminals each $R$ of (4) is realized exactly over $\mathbf Q$. For necessity apply $f$ to every slot. For sufficiency use the prescribed readers and linear sections for the private witnesses. Extra slots can be existentially filled. Thus any binary projection and any finite diagram made by sharing these terminals have their exact rational meaning, including when different labels are used at different occurrences. To read a difference $g-g'$ at a fixed boundary, let an unrestricted vertex share 1 with one terminal and 0 with the other. Its return reads $x_1=126(g-g')$. These statements about readings hold for every solution in the integral system with gauge variables adjoined by (1). Over finite rings every solution admits such gauges.

### From missing joint data to addition

Suppose some realized rational relation is not determined by its pairs. Choose a smallest set of slots on which its projection still fails, and a tuple satisfying its pair projections but missing from that projection. Its restriction to any proper subset belongs to the corresponding projection. Group the slots into three nonempty tuples and call the projected relation $S$. The missing tuple $(x,y,z)$ belongs to all three grouped pair projections.

Let $K=\{a:(a,0,0)\in S\}$. Take $(x',y,z)\in S$. Then $a=x-x'\notin K$, and subtracting this same tuple from witnesses for the other pairs gives
$$
                         (a,b,0),(a,0,c')\in S .
$$
Choose an integral functional $\lambda$ killing $K$ with $\lambda(a)\ne0$. Use one shared reference $(o,q,r)\in S$. The three instances
$$
            S(X,B,r),\qquad S(Y,q,C'),\qquad S(Z,B,C')
$$
force $Z-X-Y+o\in K$. Conversely with zero reference the values $X=t a,Y=u a,Z=(t+u)a$ work, using $B=t b,C'=u c'$. Thus this adds measured scalars relative to the reference, even when each terminal is a tuple of vectors. It needs no equation pinning a hidden terminal to an absolute zero.

A failure of (8) gives the same construction. Every generated subspace $A$ has a realizable equivalence $x-y\in A$. Use literal signal equality (share 0), the unconstrained relation, and for a pair kernel use two copies with common opposite endpoint. Intersection is conjunction and sum is composition. For transfer take two instances of the pair with their inputs equivalent modulo $A$ and project to their outputs. Subdirectness gives exactly the equivalence modulo $B[A]$. Now take the relation on three signals requiring their cosets modulo $A,B_0,C$ to have a common point. For a difference $z$ in the left but not the right side of (8), $(0,0,z)$ is pairwise possible but has no common point. This argument uses sharing of the full named intermediate terminal.

### The slope exposed by a mixed joint

Ordinary partition failure is covered by [partition §§3–4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md), using just one colour, literal sharing and a single observed tag. The remaining possible failure of $P$ is that two different slopes $d,e$ already occur at nonzero labels tied to position 0 and neither is $1/28$, while a proper mixed pair exists.

Orient that pair from label 0 of colour $s$ to a nonzero label of another or the same colour. Write $K\ne V_s$ for its source kernel. At colour $s$, use hard types exposing the two slopes and sharing 0. Attach zero terminals at the two indicated nonzero labels. Their gauges are
$$
                  U=t_0+d c,\qquad V=t_0+e c .
$$
They are independent. Compare the common 0 to the nonzero end of the mixed pair at a fresh zero terminal. Also compare 0 of a third source terminal $H$ to the nonzero end of a second such pair. Let the two fresh target terminals share **only 0** with each other. Thus their gauges agree, but their nonzero supported radicals are independent. The exact rational relation is
$$
              H-\left(t_0+\frac{c}{28}\right)\in K .            \tag{10}
$$
Indeed the $f$ coordinate gives precisely that condition by (7). For sufficiency, after fixing those $f$ coordinates, each of the other fifteen coordinates at the target nonzero label can be filled independently by subdirectness. Use the same split basis with first coordinate $f$ in doing so. Any other slots of the joint are filled on unrestricted vertices. These temporary terminals need not have the prescribed nonzero readers. Their 0-readers can be the prescribed ones. All external terminals can still use the common rational choices, by the free supported adjustments at the exposed labels.

The expression in parentheses is a combination of $U,V$ with both coefficients nonzero. Hence the three pair projections of (10) are full while (10) is proper. This proves precisely why $1/28$ enters (6).

For the finite check take $d=0,e=1$ with $x_1=0,x_1=126c$ respectively, and the mixed pair $126u_0=28v_1$ on one tag. Then $28H=27U+V$ rationally. With target gauges $T,T'$ the $f$ equations of the two pairs give $126(f_0-28T)=126\cdot28(H-T')=0$ and sharing 0 gives $7(T-T')=0$. The two exposures give $126U=18a$ and $126V=18a+126(f_0-4a)$. Together they kill $126(28H-27U-V)$ over every ring, without cancelling any weights.

### One denominator for a whole circuit

For the preceding addition constructions measure $126\lambda(X-o)$ using the indicated returns, changing sign if needed. Over the rationals the measurements add. There is a fixed positive integer $\Delta$ killing each addition error over every residue ring. Include the gauge equations and the measurement rows in a single cell. The error vanishes on its rational kernel, so clear denominators in its row-space expression. There is also a fixed positive integer $C_0$ such that a circuit evaluated on arbitrary integer scalars has whole integer witnesses with measurements $C_0$ times their intended values. Indeed first use the common rational terminal choices on the line through $a$ and zero reference. Fill each cell by the two fixed linear lifts of its inputs. A single common denominator scales all cells at once. Both assertions persist under arbitrary reuse of signals, with private witnesses per occurrence.

From one input build two positive integer multiples $A,B$ by addition, and measure $u,v$. We have $\Delta(Av-Bu)=0$ by addition of the errors, and actual measurements include $(C_0 A,C_0 B)$. Take
$$
        A=n!+1,\quad B=n!,\qquad C_0 x=u,\qquad y=\Delta v .
$$
The rational slope tends to $\Delta C_0\ne0$. At each fixed prime power eventually $A$ is a unit and $A y=\Delta C_0 B x$ forces zero output. The displayed actual witness already gives full reduced input. This disproves recovery under both readings.

For a failure involving hardenings in $P^+$, choose $p\in\mathcal P$. In the hardened menu build the signal $p^n$ times the input and identify the result with the reference. The input reading $u$ is rationally zero but has a witness $u=C_0$ modulo $p^n$ by the scaled construction. For ordinary partition failures this is exactly the unbounded-loss construction of [partition §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md). Clear a row-space certificate to get an integer $D_n>0$ with $D_nu$ in the integral row span of the hardened network. Replace all newly hardened equalities by (2) with
$$
         m_j=p^{K_n},\qquad K_n\ge\max(n,1+v_p(C_0)+v_p(D_n)).
$$
Use 1 on all unused rows. Write $r=v_p(C_0)$. Every integral solution has $p^{r+1}\mid u$. Observe $p^r x=u+p^{r+1}t,\ y=x$. The actual domain is $p\mathbf Z$, whereas at $p$ the witness for $C_0$ gives the full fresh identity through depth $n$ by scaling. At other primes take $t=x/p$. This proves fresh necessity of $P^+$.

### Infinite transport on a principal quotient

Suppose the first two structural tests on $R$ and the lattices pass but a quotient group is infinite. The collision test gives one infinite-order closed word $T$ on a space $Q_J$. It is essential to realize that word **on the quotient**. For a surviving pair insert the equivalences modulo $U_J,U_{J'}$ on its ends, existentially filling the middle pair. This realizes exactly the pullback of its graph on the two quotients by (7). Compose to get one fixed cell. Choose rational quotient coordinates given by a full-rank integral matrix $P_0$ on the root signal.

Here are the details of the feedback argument adapted from [#77 §4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/afe9153711d28ef11f4b689efdd8b29d3175be6c/research/foundations-rebuild/changing-receiver-coordinates-and-growing-depths.md). Use two parallel chains of the word and read $z=126P_0(g-g')$ at the ends. Rationally $z_{j+1}=Tz_j$. In a fresh solution lift the gauge representatives to $\mathbf Z_p$ and define $z_j$ by this formula at the word boundaries. The measured ends agree with them modulo $p^h$ and
$$
       z_{j+1}=Tz_j+e_j,\qquad \|e_j\|_p\le C_p p^{-h}.
$$
The estimate follows by the fixed cell's rational row identities, including (1). Conversely lift an exact orbit by a fixed rational section of $126P_0$, second chain zero, and rational linear sections of the cell with the prescribed terminal readers. This works because arbitrary representatives of the quotient endpoints are allowed. The costs of both estimates are bounded independently of chain length and zero off a finite set of primes.

Choose strictly increasing $n=n_k$ divisible by $k!$ so all complex eigenvalues of modulus one satisfy $\lambda^{n_k}\to1$ simultaneously. Use the pigeonhole principle on a torus for powers of their tuple raised to a multiple of $k!$ larger than the preceding $n$. At each finite place all unit eigenvalues tend to one under these powers by finiteness of the unit groups at each depth in a splitting field.

Use fixed integral feedback with vector $u$ and matrix $B$,
$$
             z_0+B(z_n-z_0)=D x u,\qquad
             R_n=(I+B(T^n-I))^{-1}.
$$
First take $B=2I$. The inverse exists on a tail by the complex eigenvalue limits. At each $p$, $T^jR_n$ is bounded uniformly for $0\le j\le n$ on a tail. On contracting blocks $R_n\to-I$. On unit blocks $R_n\to I$ and powers are bounded, since in a Jordan block $\binom n i\to0$ $p$-adically for fixed $i>0$. On expanding blocks use $T^{j-n}(2I-T^{-n})^{-1}$. The second factor stays bounded even at two. If $T\in{\rm GL}(\mathbf Z_p)$ then $T^n\to I$ and the bound one works.

Choose a fixed integer $D>0$ so $D x T^jR_nu$ and all its witnesses are integral for $x\in\mathbf Z_p$ on the corresponding tail at each $p$. Only finitely many primes require factors. The fresh error in $z_0$ is a sum of endpoint errors multiplied by fixed matrices and $R_n$, and step errors multiplied by $-R_n B T^{n-1-j}$. The same bounds and the ultrametric inequality give a fixed positive integer $C$ killing every such output discrepancy modulo $p^h$. Use the basis vectors for $u$ on independent chains with the same $x$, and read $C$ times the sum of the corresponding diagonal entries of $z_0$. Thus the rational slope and the two full reduced slopes are given by $CD\,\operatorname{tr}R_n$ on those tails. Full raw input follows from the exact local witnesses by Smith reduction.

The limit at each place is $CD(d_= - d_<)$, counting eigenvalues of absolute value one and less than one with multiplicity. This follows on the complex side directly from the trace, without a bound on the real Jordan powers. Almost all finite limits equal $CD\dim Q_J$. If any absolute value is nonunit anywhere, some limit differs. This contradicts recovery while giving (5).

Otherwise the characteristic polynomials of all powers have integral coefficients by finite integrality and bounded coefficients by the complex absolute values. Thus every eigenvalue is a root of unity. Pass to a nonidentity unipotent power $I+N$. Take primitive integral $u$ with $N^2u=0$, $w=Nu\ne0$, using a length-two segment at the bottom of a nilpotent chain. Choose integral functionals $\alpha,\lambda$ with $\alpha(w)>0,\lambda(u)=1$. For $B=u\alpha$ we have
$$
              R_nu=u/(1+n\alpha(w)).
$$
Indeed the rank-one update has determinant $1+n\alpha(w)$. Take $n=k!$. The powers of the word are bounded at each finite place by the finite binomial expansion, and $R_n\to I$ there. This bounds $R_nBT^{n-1-j}$ directly. The same two integer scalings therefore work with $y=C\lambda(z_0)$. The slope $CD/(1+n\alpha(w))$ tends to zero at infinity and $CD$ at every prime. This completes necessity of $A$. Selecting repetition counts is allowed here. The all-consecutive-powers hypothesis is used in [repeated words](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/when-repeated-word-equations-recover-an-integral-graph.md).

## 5. A local mapping property on the actual presentation

Here is a criterion that does not require splitting. Fix $p\in\mathcal P$. For each type and colour $t$ let $X_t$ be its compact $\mathbf Z_p$-module of hard solutions on all tags, including old variables and reader, without (2). Let $b_t:X_t\to (F\otimes\mathbf Z_p)^{d_s}$ be the tuple of returns. A joint relation on these spaces means **exact integral** existence of the witnesses in (3) over $\mathbf Z_p$. It is closed by compactness. Use all allowed assignments of types to the slots. For a vector of tag readings write $\nu$ for the least valuation, with $\nu(0)=\infty$.

Consider the property $\mathcal C_p$. For each finite set of points of the disjoint union of the $X_t$, there are locally constant set maps $r_t:X_t\to X_t$ satisfying all three conditions.

* They preserve each joint relation, applying the appropriate map separately at each slot.
* At every point $\nu(\ell_j(r_t u))\ge\nu(\ell_j(u))$ for every optional row.
* At the specified points $b_t(r_t u)=b_t(u)$ exactly. The hidden variables of these points may change.

This property is equivalent to the following uniform comparison. For every fixed observation and $h\ge1$ there is $H\ge h$ such that every fresh external report at depth $H$ reduces at $h$ into the raw report, independently of the diagram and all exponents. Moreover if the property fails there is a scalar failure of fresh recovery. These statements still hold without the subdirectness hypothesis.

### Universal finite tests

Use the ambient $p^H$ cells of the $X_t$. Make one vertex for each nonempty cell. Include **every** instance of a joint relation whose tuple of cells meets that exact relation. When a cell is repeated, use independent points in it for this test, then wire the repeated slots to the same vertex. Require each optional valuation at each vertex to be at least its maximum on that cell, with infinity meaning exact zero. The separate maxima need not be attained together.

For all $q,h\ge1$ require that some $H\ge h$ works for every list of at most $q$ vertices. The strengthened diagram must have an exact solution over $\mathbf Z_p$ agreeing on the returns of the list modulo $p^h$ with the given cells. This is a finite test for fixed $q,h,H$. All the cell and membership questions are linear. For a row on a cell the image is a coset of a fixed submodule. Smith form tests whether it contains zero, or gives the greatest depth of intersection with $p^m\mathbf Z_p^{d_s}$ by the same diagonal equations. Infinity is attained by compactness.

Solutions of the strengthened diagram, without return pins, are precisely maps satisfying the first two conditions of $\mathcal C_p$ constant on the chosen cells, with edge witnesses existentially forgotten. Consequently $\mathcal C_p$ implies the tests. For tuples of $q$ points choose such maps fixing the returns. Agreement modulo $p^h$ persists on a neighbourhood. Compactness on the finite union of products gives finitely many choices, all constant at one common finer resolution. Shorter nonempty lists can be padded.

Conversely fix a finite tuple. Its possible output tuples of returns from such maps at resolution $H$ form a $\mathbf Z_p$-submodule. Indeed joint relations are submodules and the valuation bounds on fixed inputs are homogeneous linear divisibilities on outputs. These submodules increase under refinement. They stabilize by Noetherianity in the finite free return space and their union is therefore closed. The tests give the desired return tuple modulo every $p^h$. It belongs to that union. This proves $\mathcal C_p$ with exact pins.

### From maps to fresh solutions

Suppose uniform comparison fails for a fixed observation and $h$, at depths tending to infinity. Lift the fresh variables arbitrarily to $\mathbf Z_p$. Pass to a subsequence with fixed distinguished types and convergent distinguished old variables, observation variables and external coordinates. The limits satisfy their local hard equations and the observation exactly. Use $\mathcal C_p$ fixing the returns of these limiting distinguished points, at one resolution $m$ of constancy.

On a tail every lifted vertex is in an occupied hard cell at resolution $m$, and every joint occurrence gives an allowed tuple of cells there. Indeed there are finitely many possible cell patterns. If an impossible pattern recurred, take one offending instance each time, including local and private edge variables, and pass to a convergent subsequence in this fixed dimension. The limit witnesses that pattern exactly. Likewise each required $k_{jp}$ is at most the corresponding cell maximum on a tail. A violation of a finite maximum $a$ along a subsequence would give a limit of valuation at least $a+1$.

Apply the maps on those cells. Now every local valuation is sufficient, all edge witnesses exist integrally and the limiting observation can be used unchanged. The external values agree with the given ones modulo $p^h$ on a tail. Smith form for the whole integral system identifies this exact local reduction with a raw report. This is the required contradiction.

### From failed tests to a scalar example

If the tests fail, take fixed $q,h$ and arbitrarily large failing $H$. On a subsequence use distinct pins in fixed number and types, with fixed low return tuple $a\bmod p^h$. Use an integral representative $a$ and write $z_*$ for the concatenated pinned returns in integral coordinates. Replace every infinite valuation in each failing diagram by one sufficiently large finite bound $\ge H$ so the required low tuple is still impossible. Otherwise compactness for that finite diagram would give an exact solution with the infinite bounds. Use only powers of $p$ in (2).

At depth $H$ choose any representative of each cell. Every joint occurrence has individual witnesses compatible modulo $p^H$. The optional rows are soluble there since each maximum is attained somewhere in the cell. Impose the fixed observation
$$
                      z_*=a x+p^h t,\qquad y=x.                 \tag{11}
$$
At $p$ the fresh identity holds through depth $H$ by the representatives and scaling. Elsewhere the zero internal assignment works at every depth. All multiples of $p^h$ work integrally. No exact $p$-adic unit input works, by dividing by that unit. Thus the real graph is the identity, the actual domain is proper, and even uniform comparison fails at low depth. This proves the asserted equivalences.

Under $A,P^+$ the hard bound of §3 gives uniform comparison outside $\mathcal P$, since (2) adds no constraint there. At the other primes use $\mathcal C_p$. Applying fresh (5) at sufficiently high depths gives raw (5), as every raw value also has a fresh witness at the same depth. Section 3 now proves recovery. Conversely §§4–5 supply all the failures in part 2.

## 6. Simultaneous rounding on channels

Assume $A,P^+$ and fix the coordinates (9). Write $M_s=S_s\mathbf Z_p^{d_s}$ in channel coordinates. On each channel sum the projections of all the $M_t$ transported to it by **all** paths on surviving channels, including the identity. These are finite sums of lattices by §3. Take their direct sum $\Lambda_s$ at colour $s$. Every channel transport is now a lattice isomorphism on the corresponding factors of $\Lambda$. In particular the following integers are finite. Take $b\ge0$ least with $p^b\Lambda_s\subseteq M_s\subseteq\Lambda_s$ everywhere, $a$ the largest $p$-valuation of a channel loop group order, and $\sigma=\max(1,a+b)$.

Require $R_p$, the existence of locally constant functions $r_s:\Lambda_s\to\Lambda_s$ with

1. $r_s(0)=0$ and $r_s(u)-u\in p^\sigma\Lambda_s$,
2. preservation of every rational pair $B$ in split coordinates on these lattices, meaning $(u,v)\in B$ implies $(r_s(u),r_t(v))\in B$,
3. for $u,v\in\Lambda_s$ and $k\ge0$,
   $$
         u-v\in p^k M_s\quad\Longrightarrow\quad
                   r_s(u)-r_s(v)\in p^k M_s .                  \tag{12}
   $$

At a common resolution $h\ge\max(\sigma,b)$ this is a finite linear feasibility test on outputs indexed by $\Lambda_s/p^h\Lambda_s$. For pairs impose exact output relations whenever the two cells contain a related pair. For (12) use $p^k M_s+p^h\Lambda_s$ on inputs and $p^k M_s$ on outputs for $0\le k<h$. Larger $k$ give identical cells.

### Necessity when a difference can be tested

Suppose there is a fixed scalar arrangement using local vertices and literal sharing, with two zero-return terminals. Call their gauges $U,V$. Require full hard rational projection onto $(U,V)$ and a selection of optional rows $\ell$ for which $\ell=0$ forces $U=V$ rationally. Call this hypothesis $E$. An unrestricted type with optional $x_1$ works immediately by sharing 1 and 0. More generally the two constructions of [#77 §6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/afe9153711d28ef11f4b689efdd8b29d3175be6c/research/foundations-rebuild/changing-receiver-coordinates-and-growing-depths.md) apply. One may use two distinct blocks merged on $c=0$ by hardening, sharing 0 with a zero terminal to impose $c=0$. Or, if hardening merges the virtual pair and both virtual values can already be exposed at nonzero labels, share 0 with the two exposing vertices and attach the terminals there. The menu is common, so the arrangement is available independently on every tag in every colour.

Here is the precision of this arrangement. On its scalar hard solution space over $\mathbf Q_p$, the difference $U-V$ factors through $\ell$. Its values for $\ell$ integral form a nonzero lattice $p^\delta\mathbf Z_p$ for some integer $\delta$. Indeed the image of $\ell$ meets the integral lattice in a full lattice in its span. Thus
$$
         \ell\in p^m\mathbf Z_p^{\,\#\ell}
                 \ \Longrightarrow\ U-V\in p^{m+\delta}\mathbf Z_p.         \tag{13}
$$
This implication uses **arbitrary** terminal readers. A witness attaining $p^\delta$ can also be chosen with the prescribed readers of §4 and $V=0$. Subtract the common gauge assignment with all private local variables zero. Set $b$ to zero at every 0-reader by its independent kernel direction. At each shared label select a common reader with the given marks by supported adjustments, using the prescribed one wherever a terminal occurs. These changes keep $z$ and $\ell$ unchanged. Conversely one can scale this witness and add any common prescribed gauge, whose optional readings are all zero.

Suppose $\mathcal C_p$ holds. We extract (12) and the other conditions from a single choice of its maps. Give the zero terminal at $u\in\Lambda_s$ the prescribed reader for
$$
                             g_s(u)=N S_s^{-1}u
$$
with a fixed positive integer $N$ sufficiently divisible at $p$. In the following applications choose all input points integral before applying the maps.

* For each pair in $B$ use the two prescribed terminals and a fixed rational linear section filling the other slots of (4) by zero terminals and the witnesses of (3). After applying the maps, the resulting gauges $g'_s(u),g'_t(v)$ still satisfy the rational pair relation in original coordinates by application of $f$. Gauges over $\mathbf Z_p$ are unique by (1).
* For $u-v\in p^k M_s$ their original gauge difference belongs to $p^{v_p(N)+k}\mathbf Z_p^{d_s}$. Use (13) with $m=v_p(N)+k-\delta$ and the scaled witness just constructed. The maps preserve all the required lower bounds and sharing. Thus $g'_s(u)-g'_s(v)$ satisfies the same gauge divisibility.
* Take one representative of each class of $\Lambda_s/p^\sigma M_s$. Use unrestricted measurement vertices for the differences from the terminal at 0. Choose the maps to fix the returns of **these** finitely many vertices. The resulting gauge differences there equal the original ones by cancelling 126 in characteristic zero.

All these integrality requirements on $N$ are uniform. The section inputs range over fixed lattices before scaling, and $m$ in the second step is bounded below by $v_p(N)-\delta$. Use this bound to clear the witness cost as well, and take $m\ge0$. The maps chosen for the third step apply simultaneously to every instance in the first two steps.

Set $r_s(u)=S_s(g'_s(u)-g'_s(0))/N$. The pair relations are linear and contain the zero pair, so the subtracted pair also satisfies them. The second step gives (12). Comparing with each representative gives $r_s(u)-u\in p^\sigma M_s$, in particular the outputs lie in $\Lambda_s$. These functions are locally constant by continuity of the prescribed terminal assignment. This proves necessity under $E$.

### Sufficiency without $E$

First apply §3 to a fresh solution at depth $H$ including the fixed observation. For the resulting exact hard solution we have
$$
                  \nu(\ell_j)\ge\min(k_j,H-O_p(1)),\qquad
                         k_j=v_p(m_j).
$$
Use the following weighted elimination from [#77 §5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/afe9153711d28ef11f4b689efdd8b29d3175be6c/research/foundations-rebuild/changing-receiver-coordinates-and-growing-depths.md). On a scalar local solution space let $X$ denote the block values before applying (9). Restrict the optional rows to the kernel over $X=0$. In fixed coordinates of their span choose a basis $I$ of restricted rows maximizing
$$
                        p^{\sum_{i\in I}k_i}|\det I|_p.
$$
The empty basis is allowed. Use $Y_i=\ell_i$, $i\in I$, as independent variables along with $X$, completing by other private coordinates. For the other rows write
$$
               \ell_j=\sum_{i\in I}c_{ji}Y_i+D_j(X).
$$
Exchanging one basis row gives $v_p(c_{ji})\ge k_j-k_i$. All these changes and coefficients are from finite lists. The kernel of $D_j$ is exactly the projection of the hardening $I\cup\{j\}$, since all the $Y_i$ can first be made zero at arbitrary $X$. By $P^+$ this is a coarsening in the **same** coordinates. The extra reader positions remain free. Thus $D_j=0$ or $D_j=\lambda_j(X_u-X_v)$ for two distinct blocks and a nonzero rational $\lambda_j$. A drop of dimension one merges just one pair.

On all tags the exact optional constraints therefore amount to $\nu(Y_i)\ge k_i$ and $\nu(X_u-X_v)\ge k_j-v_p(\lambda_j)$ for the indicated rows. Indeed once the chosen bounds hold, every sum in the last display meets the required precision by basis exchange. Currently these conditions hold with depths truncated at $H-O_p(1)$. Terms for which $k_i$ exceeds the previous truncation cost at most the fixed denominator losses of the coefficients. The finitely many $\lambda_j$ cost at most their largest absolute valuation.

Apply (9) to every $X$ and $Y_i$. Include a fixed zero node per colour to express unary conditions. We have exact channel transports, a fixed-size linear system on boundedly many pinned whole nodes and auxiliary variables, and conditions
$$
                   u-v\in p^kM_s+p^F\Lambda_s,\qquad
                          F=H-O_p(1).                           \tag{14}
$$
The pinned system includes the zero nodes, the observation and all coordinates of the distinguished vertices it uses. Its matrices come from a finite list. The exponents $k$ may be negative. The node values are in the rational $p$-adic spaces and need not be in $\Lambda_s$.

Fix $r_s$ as above, constant at depth $h\ge\max(\sigma,b)$. Record at depth $n$ every triple of two pinned **channel** values and a transport between their indices for which the difference after transport is in $p^n$ times the target channel lattice. Include self-pairs and all path matrices, regardless of which links occur. There are at most $J$ such triples for a fixed $J$. On the solution space of the pinned system every set of these differences admits a right inverse on its image of cost at most $B_*$, in channel lattice bases and fixed bases for the auxiliary variables. This follows from the finite lists.

Take $J+1$ consecutive intervals of length $h+B_*$ ending at $F$. The triple sets decrease, so one interval $[n,n+h+B_*]$ has equal sets at its ends. Make its triples exact, changing the pin solution by elements of depth at least $n+h$ by the right inverse. Use the corrected values as targets.

Take the cells of the **original** channel values at depth $n$ and their translates by all path matrices. Choose centres on each orbit, respecting all transports. If a cell contains a pinned value or its translate, take the corresponding target or translate. Consistency, including invariance under stabilizers, follows from the corrected triples. Otherwise average a representative over the cell stabilizer and transport the result to the other cells. Every point in a cell differs from its centre by at most a loss of $a$ digits from depth $n$, by the stabilizer order. A centre need not lie in the cell.

For a whole node value $u$ of colour $s$, form the tuple $z$ of its channel centres and put
$$
                 \widetilde u=z+p^{n-a}r_s((u-z)/p^{n-a}).       \tag{15}
$$
Every pinned node hits its target, since the normalized input is zero modulo $p^h$ and $r_s(0)=0$. For a pair $B$ only its surviving channels must agree after transport. Their centres agree after transport as well. The normalized pair thus belongs to $B$, so (15) preserves it. This is the step that permits partial links on joint slots.

Changes lie in $p^{n-a+\sigma}\Lambda_s\subseteq p^{n+b}\Lambda_s$. For $k<n$ in (14), the error term already lies in $p^k M_s$ and these changes preserve that condition. For $k\ge n$ the two whole values use identical centres, and the normalized difference belongs to
$$
                 p^{k-n+a}M_s+p^{F-n+a}\Lambda_s .
$$
As $F-n+a\ge h$, use the cell version of (12) when $k-n+a<h$, and equality of rounded outputs otherwise. This proves all the exact constraints.

Recover the old variables by their fixed parametrizations and correct the witnesses of (3) by the right inverses in §3. Since $n\ge F-(J+1)(h+B_*)$, the loss is bounded independently of all sizes and exponents. For large $H$ the old variables are integral and the new slacks exist. There is no proximity requirement on the slacks. This proves uniform comparison and hence sufficiency.

## 7. A finite decision for independent channels

Assume each $\mathcal L_s$ is Boolean, equivalently its join-irreducibles are incomparable. This is a condition on the **generated** lattices. The direct sum (9) alone permits chains.

### Independent functions

In this case the functions in $R_p$ act separately on each channel. To see this, restrict the split relations to $\Lambda$. The equivalences modulo generated subspaces are still generated by the constructions of §4. In fact each is agreement on a subset of the coordinates. Composing equivalences chooses unused coordinates independently. For a pair transfer, each surviving equality uses a lattice isomorphism, so the required lifts in the construction exist in $\Lambda$. Thus $r_s$ preserves agreement on any single channel, by taking its Boolean complement. The pair constraints on these separate functions now say precisely that they commute with transport, since any surviving pair of channel values can be completed to a related pair in $\Lambda$.

Choose a root and tree paths per orbit $\alpha$ of channels. In rational lattice bases write its common lattice as $\mathbf Z_p^{d_\alpha}$. Such bases exist by taking a maximal absolute determinant set of columns from the rational lattice generators. The loop group $\Gamma_\alpha$ acts by rational lattice automorphisms. Identify every channel with its root by the tree path, also moving the $M_s$ accordingly. We need just one function $f_\alpha$ per orbit, equivariant under $\Gamma_\alpha$. Each preserves prefixes in least significant digits. Indeed (12) implies preservation of differences in $p^k$ times each projected $M_s$ by lifting a difference at any origin. By equivariance this holds on every translate, hence on their sum by telescoping, which is the whole $p^k$ root lattice. The value at zero may be subtracted since it is invariant. It suffices to ask for identity modulo $p^\sigma$ before subtraction.

### Simultaneous digit test in arbitrary ranks

For clarity we give the stopping argument. The single-tree calculation is related to [#77 §7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/afe9153711d28ef11f4b689efdd8b29d3175be6c/research/foundations-rebuild/changing-receiver-coordinates-and-growing-depths.md). The new constraint is that the same functions must solve (12) on whole tuples with **independently varying prefixes**. Independent searches for a working tree in each orbit would omit that constraint.

At level $n$ use representatives $u$ and $v$ of an input and its output prefix in $[0,p^n)^{d_\alpha}$. A tail function sends $u+p^n x$ to $v+p^n f(x)$. Keep the following data per orbit of input prefixes under $\Gamma_\alpha$, choosing a representative prefix.

* For every group element $g$, record the translates $u_g=gu\bmod p^n$, $v_g=gv\bmod p^n$ **only through** the stabilizer $K$ of $u$ and the two carries
  $$
                  c_g=(gu-u_g)/p^n,\qquad e_g=(gv-v_g)/p^n .
  $$
  Require $K$ to fix $v$ modulo $p^n$.
* Keep the table of the representative tail through $q=\max(1,b)$ digits on all $q$-digit inputs, preserving prefixes. Obtain each translate table by
  $$
                          f_g(gx+c_g)=g f(x)+e_g                \tag{16}
  $$
  modulo $p^q$. Require agreement for the same translated prefix, including the identity table. Require identity on every table through the first $\min(q,\max(0,\sigma-n))$ digits.

The carries are $p$-integral rationals with denominators dividing a common denominator of the finite matrices and ordinary absolute values bounded by one plus the largest absolute row sum. Store $n$ clipped at $\max(b,\sigma)$. This gives finite data. At a level keep the **set** of these records for each $\alpha$.

For each $s$ choose independently at every channel any occurring table of its orbit, including translates. Allow repeats. On the assembled table check (12) on tail input pairs differing in their first whole digit, with $p^jM_s$ as both input and output bound for
$$
                          -b<j\le0,\qquad j\ge-n .
$$
Here $j=k-n$ at a first difference of full inputs at digit $n$, counting from zero. Positive $j$ are impossible and $j\le-b$ automatic. Membership in the displayed range depends only on $q$ digits. The test is necessary because the coordinates of a whole prefix can be chosen independently, including when two channels have the same orbit. It checks exactly the constraints whose inputs first separate at this level.

A level may terminate when $n\ge\sigma$ and every representative table is constant with residue admitting a lift $z$ satisfying $z=gz+e_g$ for $g\in K$. This is a finite Smith test. Use constant tails, transported by (16). They solve all remaining differences within a common whole prefix.

Otherwise, for each record choose one child record per orbit of first digits under the stabilizer action $t\mapsto gt+c_g\bmod p$ for $g\in K$. Use an actual representative digit $t$, with output digit $w$ from the table. Its new stabilizer consists of the elements of $K$ fixing $t$ in this action. For **all** $g\in\Gamma_\alpha$, the new carries are
$$
           (gt+c_g-[gt+c_g]_p)/p,\qquad
           (gw+e_g-[gw+e_g]_p)/p
$$
with brackets denoting digit representatives. Require that the new stabilizer fix the output digit in the output action. Choose child tables satisfying the record tests and matching the $q-1$ remaining visible digits on every translated child. This checks assembly on every parent table. For repeated copies of a record one may choose different allowed expansions. Take the next sets to be the unions of the child records used.

More precisely, for a finite graph on sets allow **any nonempty subset of allowed expansions** for each present record, and use exactly its union in forming the next sets. Start with a single empty prefix per orbit, full groups, zero carries and any valid tables. Check reachability of a terminating level through passing levels. There are finitely many states and choices. Actual solutions give such a path by taking the records that occur and stopping at a common resolution of constancy. Conversely along any successful path one can choose just one of the indicated expansions at each actual prefix orbit. The occurring records at the next level may then form a subset of the advertised sets. The tests are universal over those sets and survive deletion. The carries and stabilizers are the true ones by induction. From the leaves up, (16) gives full functions on all translated children because choices of transport differ by a child stabilizer. Matching the parent tables gives the required digits. The first-difference checks prove (12) everywhere. This proves a finite decision in arbitrary channel ranks.

### Scalar channels give three explicit obstructions

Suppose now $d_\alpha=1$. The finite loop groups are contained in $\{1,-1\}$, since they are rational. Write $i$ for a channel occurrence at colour $s$, with orbit $\alpha(i)$. In the root coordinates above write
$$
     \operatorname{pr}_i M_s=p^{a_i}\mathbf Z_p,\qquad
     M_s\cap \mathbf Q_p e_i=p^{a_i+b_i}\mathbf Z_p e_i .
$$
Here $0\le a_i\le a_i+b_i\le b$, with minimum $a_i=0$ in each orbit. The following tests are necessary and sufficient for $R_p$.

1. **Thickness.** Every $b_i\le1$. Under this condition normalize each coordinate of $M_s$ by $p^{-a_i}$ and let $U_s$ be the reduction of the resulting lattice modulo $p$. The normalized lattice is the whole inverse image of $U_s$, since it contains $p\mathbf Z_p^{d_s}$.
2. **Relative depths.** Link $i,j$ when they occur together in an inclusion-minimal nonempty support of a vector of $U_s^\perp$. There must be integer potentials $t_\alpha$ on the channel orbits such that
   $$
              t_{\alpha(i)}-a_i=t_{\alpha(j)}-a_j              \tag{17}
   $$
   on every link. Equivalently the implied shifts sum to zero around every closed walk, including self-links.
3. **Sign.** At $p=2$ no orbit meeting a link may have $-1$ in its loop group.

For the proof let $f=f_{\alpha(i)}$ with $f(0)=0$, and put
$$
                         \lambda_\alpha(n)=f_\alpha(p^n)/p^n\bmod p .
$$
Prefix preservation makes this integral. It is one for $0\le n<\sigma$ and eventually zero by local constancy. For $n\ge a_i$ lift the $i$-increment $p^n$ to a vector of $p^{n-a_i}M_s$. Apply (12) at two origins differing only in the $i$-coordinate, one with entry zero and the other with entry $x$. Subtraction isolates a single coordinate since the functions are separate. Thus
$$
              f(x+p^n)-f(x)\equiv f(p^n)\pmod {p^{n+b_i}} .     \tag{18}
$$
If $b_i\ge2$, sum over $p$ steps. Then $\lambda_\alpha(n+1)=\lambda_\alpha(n)$ for every $n\ge a_i$, contradicting the two ends of the sequence since $\sigma\ge a_i+b_i$.

Under test 1 the linked indices are exactly those with $b_i=1$. A coordinate with $b_i=0$ gives a free unit vector. Otherwise some annihilator sees that coordinate and is a sum of minimal-support vectors. Indeed one can subtract a multiple of a smaller-support vector to cancel an entry and induct. No singleton support occurs by the full projections of $U_s$. Equation (18) and prefix preservation give increments at $p^n z$ modulo $p^{n+1}$ by multiplication of the normalized digit of $z$ by $\lambda_\alpha(n)$. To see this, first take $z=0,\ldots,p-1$ by telescoping, then use equal prefixes.

Consequently for every $k\ge0$ the diagonal multipliers $\lambda_{\alpha(i)}(k+a_i)$ preserve $U_s$, since the remaining free coordinates do not affect membership. A diagonal map preserves a subspace exactly when its entries agree along the links. Indeed it must preserve the orthogonal space as well. Each minimal support there carries just one line, by cancellation, so all entries on it agree. Conversely those lines span. Taking the last nonzero digit index of each orbit gives (17), since on each linked incidence this index is at least $\sigma-1\ge a_i$. At two a negative loop requires an odd function in the sense $f(-x)=-f(x)$. In (18) put $x=-2^{n-1}$ for $n\ge\max(1,a_i)$ on a link. It gives $\lambda_\alpha(n)=\lambda_\alpha(n-1)$, again impossible.

Conversely take cutoffs $h_\alpha=t_\alpha+C$ with $C$ large enough that they are at least $\sigma$. On linked orbits round coordinatewise by the residue modulo $p^{h_\alpha}$, using centred representatives for odd $p$ so the functions commute with signs. At two use ordinary representatives on these orbits. On an unlinked orbit the same rules work except for a negative loop at two. There take signed representatives modulo $2^{h_\alpha+1}$ sending the midpoint to zero. This is odd, preserves prefixes and agrees with the identity through $h_\alpha$ digits. Each output difference preserves its projected divisibility. On linked coordinates the first possible normalized digit of a difference in $p^k M_s$ is retained when $k+a_i<h_{\alpha(i)}$ and killed otherwise. Test 2 synchronizes this choice on every link, so the digit vector remains in $U_s$. This proves (12) and the classification.

## 8. Two-label examples and a sharp depth boundary

### A finite-order operation can already fail the raw test

Use one tag. On inputs at labels 1 and 4 and outputs at the same labels take the normalized matrix
$$
                           \begin{pmatrix}3&4\\-2&-3\end{pmatrix}.
$$
It squares to the identity. Implement each row by multiplying the normalized equation by $q_1q_4$. All six pair projections are full since every pair of coordinate forms is independent. The graph has dimension two, so §4 applies. This example uses no optional condition.

### A rationally split switch

Now take one colour with two tags, unrestricted and zero-return vertices, and an unrestricted type with optional $x_1$. Take $\mathcal P=\{p\}$. A common pair for $P^+$ has $d_1=0,d_2=1$, since hardening $x_1$ equates $t_1,t_0$. For an integer $r\ge1$ put
$$
                    \alpha(g)=g_1,\qquad \beta(g)=g_1+p^r g_2.
$$
On the actual four raw slots $(u,v;w,z)$ at $(1,4;1,4)$ impose
$$
       \alpha u=\alpha w,\quad\alpha v=\alpha z,\quad
       q_4\beta u=q_1\beta z,\quad q_1\beta v=q_4\beta w .      \tag{19}
$$
In normalized coordinates this keeps each $\alpha$ and swaps the two $\beta$ values. It is an involution determined by the pairs, with Boolean lattice and trivial loop groups. In the two channels the integral lattice is
$$
                M=\{(x,y)\in\mathbf Z_p^2:y-x\in p^r\mathbf Z_p\}.
$$
Both projection depths are zero, both thicknesses equal $r$. Raw recovery always holds. By §§6–7 fresh recovery holds exactly at $r=1$.

Two variants isolate the other obstructions. In (19) replace $\beta$ by $p g_1+p^2g_2$ and add a binary operation interchanging the two normalized channels at a single nonzero label. Use its rational graph after clearing denominators. There is one orbit, depths $0,1$, and both thicknesses one. The normalized reduction is diagonal, giving a self-link with incompatible shifts. Separately, at $p=2,r=1$ in the original example add just a sign change of $\alpha$ in channel coordinates. The shifts agree, but a linked orbit now has a negative loop. These failures follow from necessity, which includes the nonunit weights.

### Direct witnesses on the marked returns

For the original switch take $p=5$ or $11$, so $q_1=126$ and $q_4=-98$ are units at $p$. On two zero terminals $G,H$ impose (19) using $(G,H;H,G)$ to equate their $\alpha$ readings, or $(G,H;G,H)$ to equate their $\beta$ readings. In any solution the first construction forces $q_1$ and $q_4$ times the $\alpha$ difference to vanish, the second forces $q_1q_4$ times the $\beta$ difference to vanish. Apply $f$ to the raw equations to see this. Conversely these very conditions suffice simultaneously over the integers and every residue ring. Give each terminal the integral kernel lift and adjust at 1 and 4 to the same stable vector with $f=1$ multiplied by $q_i g$. The equations then hold on the actual readers. Use a common 0-reader per terminal. An unrestricted vertex sharing 1 with $V$ and 0 with $U$ tests divisibility of $126(V-U)$ by its optional row.

Fix a zero terminal $O$. In the rest of the example use readings relative to $O$, so zero means the corresponding projection of $O$. For $n\ge1$ take $\alpha$ signals $A_0,\ldots,A_n=0$. A signal is a projection of a named zero terminal. At each $0\le k<n$ use
$$
      a_{k,0}=0,\quad a_{k,1}=A_k,\quad a_{k,p}=A_{k+1}
$$
with fresh intermediate $\alpha$ signals and one $\beta$ signal $D_k$. For each $0\le j<p$ take two fresh zero terminals $U,V$ with the following comparisons and one optional test.
$$
      (\alpha U,\beta U)=(a_{k,j},0),\qquad
      (\alpha V,\beta V)=(a_{k,j+1},D_k),\qquad
                       p^{k+r}\mid126(V-U).                    \tag{20}
$$
Use a separate measurement of $126 A_0$ by sharing 1 with its terminal and 0 with $O$ and reading the first tag of $x_1$. Observe
$$
                      p^r x=126 A_0+p^{r+1}t,\qquad y=x .       \tag{21}
$$
The observation is fixed as $n$ grows.

For $r\ge2$ the integral domain is $p\mathbf Z$ and the fresh domain at $p$ is full **exactly through depth $n+r$**. Indeed over the integers or at depth $H\ge n+r+1$, (20) gives
$$
        a_{k,j+1}-a_{k,j}\equiv D_k\pmod {p^{k+r+2}}
$$
by subtracting $\alpha$ from $\beta$ on the difference and using $k+2r\ge k+r+2$. Taking the first increment and summing all $p$ gives $A_{k+1}\equiv p A_k\bmod p^{k+r+2}$. Thus $0=A_n\equiv p^n A_0\bmod p^{n+r+1}$, forcing $p\mid x$. Zero internal values realize all such inputs.

For the converse at $H\le n+r$ take $O=0$, choose $126z=x$ in the residue ring and use the reductions of
$$
            a_{k,j}=j p^{k+r} z,\qquad D_k=p^{k+r}z .
$$
The last endpoint is zero at this depth. Give the signal terminals their prescribed first coordinates and second coordinate zero. In (20) use
$$
       U=(a_{k,j},-a_{k,j}/p^r),\qquad
       V=(a_{k,j+1},(D_k-a_{k,j+1})/p^r).
$$
The fractions are evaluated before reduction. The second coordinates agree and the first difference is divisible as required. At every other prime use zero internal values and $t=x/p$. Hence all fixed fresh tests eventually give the identity, as does the real graph.

For $r=1$ the same diagram even has whole integer witnesses on every input. Choose $126z\equiv x\bmod p$, use the first row above but reset its final $a_{0,p}$ to zero, and set all later rows to zero. The final second-coordinate difference in the first row is then $pz$, enough for (20). Use $t=(x-126z)/p$. This exhibits the change at one digit directly.

## 9. What changes for just the unary reading $c$?

Here is another finite decision. It separates the role of $E$ from that of the joint operations. Use just the two bare types and an unrestricted type with the single optional reading $c$. Assume $A$ and the Boolean hypothesis of §7. Now $P^+$ always holds. In place of $D$ use the difference coordinate $c$ at 0. At label $i$ take the corresponding coordinate to be $28(f-4a)/q_i$ using the stable covectors on that reader. In particular at 0 this is exactly $c$. Use first coordinate $f/q_i$ everywhere. The $c$ coordinates travel by the same split transports as the first coordinates. At a zero-return vertex only its 0-position among the $c$ coordinates is forced zero. At the other labels they are free.

This time use the graph of **labelled** channel occurrences $(s,i,J)$, with a link for each channel carried by a pair at those actual labels. Use only orbits meeting label 0 in the following test. Take a root per such orbit $\alpha$, tree paths and lattice bases as in §7, using the same lattices $\Lambda_s$ and now the possibly smaller loop groups $\Gamma_\alpha^0$. Move the factors of $M_s$ at label 0 by those paths.

Require the following extra hypothesis for necessity. At each colour allow comparison of the single channel $J$ at 0 between two unrestricted ports without constraining the other channels of that coordinate. Precisely, require the equivalence of agreement on $J$ in the lattice construction of §4 with colours refined to $(s,i)$ and the links at their actual labels. This is a finite test. One can also directly include such a pair. To see the realization, place the desired $c$ coordinate on one slot of an unrestricted vertex with all other reader coordinates zero in the rational basis. Use this same prescription at intermediate ports. The equivalence constructions use only hard links and unrestricted slots. Thus for any labelled path between active 0-positions one can require its transport on the selected channel alone, by inserting the two endpoint equivalences. Other slots are existential. In every solution the same $c$ transport is necessary regardless of the other reader coordinates.

### A finite test on valuation levels

Fix $p$ and the bound $b$ of §6. Write $W=2b+1$. On each root lattice partition the unit vectors (minimum valuation zero) into finitely many cells modulo powers of $p$ of depths at least $W$, respecting $\Gamma_\alpha^0$. Choose one representative per cell equivariantly. To do so start at depth $W$. Use a cell if its stabilizer fixes a point in it, testing by Smith form. Otherwise subdivide. This terminates since on any infinite branch the nested stabilizers become constant, and the limiting point is then fixed. An infinite finitely branching tree would have an infinite branch. Choose fixed points orbit by orbit. This also handles a sign at two without assuming every midpoint has a fixed lift.

A letter assigns to every cell in every active orbit an output in its root lattice modulo $p^W$, equivariantly. Require exact equivariant lifts to the root lattices. Again test on cell stabilizers by Smith form. Write $I$ for the letter sending a cell to $p^b$ times its representative and $O$ for zero.

Ask for a finite word starting with $W$ copies of $I$ and ending with $W$ copies of $O$. For **every** consecutive window of $W$ letters, indexed locally by $0\le j<W$, perform this test at each colour. At each of its 0-channels independently take zero, with output zero, or $p^j u$ with $u$ any chosen representative of the appropriate orbit. Give it output $p^j$ times that cell's entry in letter $j$. Require
$$
              \text{input tuple}\in M_s
                   \quad\Longrightarrow\quad
              \text{output tuple}\in p^b M_s .                  \tag{22}
$$
This is well defined on the residues since $p^W\Lambda_s\subseteq p^b M_s$. It is a finite reachability problem on windows joined by shifts of one letter. Both constant end windows pass.

**Claim.** Passing at every $p\in\mathcal P$ suffices for fresh recovery and, with the extra hypothesis, is necessary.

For necessity use $\mathcal C_p$. Give an unrestricted vertex with optional $c$ the prescribed 0-reader with split $c$ equal to $Nu$ for each $u\in\Lambda_s$. All other coordinates are zero. Choose $N$ sufficiently divisible at $p$ to make these vertices and the finitely many path and equivalence sections integral on all such related inputs, as in §6. For paths choose one for each transport, a finite list. Applying the maps and dividing their output $c$ coordinates by $N$ gives separate functions $f_\alpha$ on the root lattices, initially valued in the rational spaces. They are well defined and equivariant by the one-channel comparisons. They vanish at zero by the optional constraint. They preserve the unary conditions $u\in p^k M_s$ for every $k\ge0$.

For $\nu(x)=n\ge b$, inserting just $x$ and zeros at a 0-position of this orbit gives an input in $p^{n-b} M_s$, so $\nu(f_\alpha(x))\ge n-b$. Choose the maps to fix returns for these single-entry inputs with $x=p^n u$ for every representative and $b\le n<b+W$. This fixes those $c$ entries. At index $n\ge b$ take the letter
$$
                    u\longmapsto p^{b-n} f_\alpha(p^n u)
                                            \bmod p^W .
$$
It has an equivariant lift, starts as required and eventually vanishes by local constancy. The test starting at $n$ follows by multiplying the input by $p^n$ and using the unary condition at $k=n$. This gives the word.

For sufficiency first make the hard system and observation exact as in §3. At every optional vertex the split $c$ value belongs to $p^{\min(k,F)}M_s$, $F=H-O_p(1)$. Let the word have length $L_*$, extend it by zero letters and fix exact equivariant lifts using zero for the zero letter. Start it at a large depth $N$ with $N+L_*\le F$. On each active $c$ channel leave zero and values of valuation below $N$ unchanged. For $x=p^m u$ with $\nu(u)=0$, $m\ge N$, use $p^{m-b}$ times the lift on the cell of $u$ at word index $m-N$, starting the indices at zero.

This respects exact transports. Changes have valuation at least $N+b$ by the initial identity letters and cell depths, and by $m-b\ge N+b$ at higher levels. So all bounds with $k<N$ still hold. For $N\le k\le F$ apply (22) starting at $k$, after dividing the inputs by $p^k$. Replacing units by cell representatives does not change membership. Entries of valuation at least $k+W$ are irrelevant on both sides. The factor $p^b$ in (22) exactly pays for the output scaling. For $k>F$ all entries become zero.

We detail how to retain the observation. In the root parametrization of §3 the hard observation is one of finitely many systems on the roots meeting the distinguished vertices, local private coordinates and observer variables. Include the loop fixed spaces in that parametrization. There is a common cost $C$ for setting any subset of its active $c$ roots to zero by a right inverse on the image of the selected projection restricted to the system's solution space. Choose $N$ within bounded distance below $F-L_*$ so no such pinned root has valuation in
$$
                          [N,N+L_*+b+C).
$$
Use one more disjoint interval than the number of these roots, placing the highest left endpoint at $F-L_*$. Valuations are invariant along transports. The pinned roots being dropped thus already have valuation at least $N+L_*+b+C$. On the **original** observation solution make them zero with changes of valuation at least $N+L_*+b$. Use this corrected solution on the pinned components. Relative to the word outputs the dropped roots remain zero and the other pinned $c$ roots change only at this high precision. That suffices for $k<N+L_*$. For larger $k$ every incident active pinned root was dropped. Unpinned components keep the word outputs. As in §6, lift the changes to the old variables and private edge witnesses with bounded loss. This proves uniform comparison, and proves the claim.

### Binary congruences versus a sum

For scalar channels write $a_i$ for the projection depths as in §7, now at labelled 0-positions. Suppose each $M_s$ after dividing out the projection depths is given by binary congruences
$$
               z_i=\epsilon_{ij}z_j\bmod p^{r_{ij}},\qquad
               \epsilon_{ij}\in\mathbf Z_p^\times,\quad r_{ij}\ge1 ,
$$
with all single projections full. This includes two-channel lattices by the isomorphism of their two cyclic quotients. In this case **only (17)** on the indicated pairs is needed for the word, using the labelled orbits. There is no thickness or sign restriction.

Indeed take $t_\alpha$ to be the last letter index with some unit input giving output of valuation exactly $b$ in that orbit. It is at least $W-1$. At any incident pair, extend such an input at position $i$ to a member of $M_s$ with that coordinate $p^{a_i}$ times the unit. At $j$ the normalized coordinate is a unit too. Apply (22) at window start $t_{\alpha(i)}-a_i$, extending the word by zeros. Use representatives modulo $p^W$ everywhere, ignoring entries of valuation at least $W$. Since $a_i,a_j<b$ for a genuine link (each separate axis needs at least one more digit), the target digit is visible. The normalized congruence forces a nonzero first digit also at $j$, so $t_{\alpha(j)}\ge t_{\alpha(i)}-a_i+a_j$. Reversing gives equality. Conversely at each orbit keep $I$ through its potential plus a common large shift, then switch to $O$. Normalized valuations at the two ends use the same cutoff in any window. If exactly one end is dropped, unequal normalized valuations imply both are at least $r_{ij}$. This proves (22), including with arbitrary signs.

For example use two tags with the readings $\alpha,\beta$ in (19). Allow, for each $\chi=\alpha,\beta$, the mixed pair $q_4\chi u_0=q_0\chi v_4$. Two such pairs with common opposite slot isolate that channel at 0. The unary test passes for **every** $r$, although (12) fails for $r\ge2$. With $\beta=p g_1+p^2g_2$ and an additional channel interchange at 0, the shift is impossible even for the unary test.

Three channels can behave differently even with all projection depths zero. Use the same mixed pairs for the rows of
$$
                       Sg=(g_1,g_2,g_1+g_2+p^r g_3).
$$
The rational pair, lattice and finite transport tests pass as before. At $r=1$ a simultaneous switch from $I$ to $O$ works. At $r\ge2$ suppose the maps from necessity existed. At every $n\ge b$ apply the unary condition to
$$
                       p^n(x,y,x+y),\qquad x,y\in\mathbf Z_p.
$$
After dividing outputs by $p^n$ they are integral by membership. Modulo $p^2$ the third output is the sum of the first two. Setting either variable to zero identifies the three normalized functions modulo $p^2$, so the common function there is additive. Its value at $p$ is $p$ times its value at 1. Thus $p^{-n}f_1(p^n)\bmod p$ is constant from $n=b$ onward. We may pin its initial value to 1 in the map construction, contradicting eventual vanishing. A third participating channel can therefore detect a carry even when the two-channel unary tests pass.

## 10. Exact checks and limits

Use CPython 3.12.16 and the standard library from the repository root.

```sh
python3 -I -B research/foundations-rebuild/check-joint-receiver-recovery.py
```

The [checker](check-joint-receiver-recovery.py) starts at the marked identities in §1. It does not reconstruct the 181-dimensional form or certify the general proofs. Its finite inputs are as follows.

* All invertible two-by-two matrices with entries $-3,\ldots,3$, all permutations of four lines grouped into two slots, the three cosets of the two axes and diagonal through $0,0,e_1$, the first 100 shear powers and the mixed row certificate in §4.
* Modular elimination by a least-valuation pivot in one column. If its unit-normalized entry is $d\mid m$, projecting it away retains $m/d$ times its row on the other variables. Compare to enumeration for every two-by-two system with entries $-2,\ldots,2$ modulo $2,4,5,8,9$, plus the two-step doubling chain modulo $2^h$ for $1\le h\le11$.
* Eight scalar rounding cases at $2,3$ through depth 3 from their respective $\sigma$. In output order these are one and two digits of coupling, a self-shift, a shift between distinct orbits, balanced and unbalanced three-cycles, a linked sign and a free sign. Each orbit also has a free projection. Test the fixed-resolution linear equations. For input size at most four per channel, also enumerate all antecedents and origins. A dash records no pass within the tested range.
* In (19)–(21), $p=5,11$, $r=1,2,3$, $1\le n\le5$, $1\le H\le n+r+2$. Project the marked rows with the original factors and slacks, also modulo $2^5,3^4,7^4$. Substitute separate integer witnesses, and fresh ones at $H=n+r$ when $r>1$.
* For the unary examples use $p=2,3,5$ and $r=1,2,3$. Test the common valuation cutoffs $0,\ldots,r$ on the binary and ternary residue relations. Independently impose the ternary rows on $(j,1,j+1)$ for $0\le j<p$ and their axis comparisons, and the shifted self-link rows, with the first digit pinned and zero from each depth 1 through 6. These restricted systems test the stated obstructions. A separate dyadic search enumerates common output tables on units 1 and 3 modulo 4 and tests reachability from identity to zero. Its output varies arity (two then three) fastest, then $r=1,2$, then the sign requirement (off then on). This is a reduced check of the examples. It does not implement the general algorithm of §9.

Observed output follows.

```text
Rational two-slot graphs | invertible 2112 pair-determined 72 failing involutions 32
Grouped coordinate permutations | pair-determined 24 genuine split switches 16
Coset star | 3 feasible pairs, infeasible triple
Principal quotient | 2 involutions, shear powers 1..100
Mixed 0 | exact 126 (28H - 27U - V) row certificate and 2 scaled lifts
Modular elimination | 3125 brute comparisons and 11 nonunit chains
Rounding p=2 | first passing depth through 3 | 1 - - 3 3 - - 2
Rounding p=3 | first passing depth through 3 | 1 - - 3 3 - 1 1
Digit systems | 37 fixed-resolution tests, 13 full antecedent cross-checks
Marked switch | 30 diagrams, 210 tested depths, 90 other-prime checks
Witnesses | 30 integer, 20 last full fresh depth
Unary tests | 27 residue cutoffs, 9 ternary carry failures, 108 restricted projection systems
Dyadic valuation tables | reachable sizes | 16 16 8 4 4 4 4 2
PASS | finite checks only, conditional on the stated marked inputs
```

**Scope.** The [calibration atlas](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/benchmarks/marked-comparison-atlas.md) is used here for its split, mark and gluing controls. The source consists of actual signed readers with zero old probes, and the target is a fixed linear observation of their primitive returns. The new joint rows are stipulated equations on the same word coordinates. Their rational projections do not license saturation of those rows in fresh solutions. A first-port input ideal and its finite readouts are the arithmetic quantities tested. Real graphs in the counterexamples come from scalar extension of whole witnesses. No Frobenius endpoints, comparison of real norms, tensor price or global degree inequality are supplied by this argument. No claim is made for changing prime support, for hard menus with arbitrary tag coupling or for a restriction on how often a port may be wired.

**Open boundary.** Outside the hypotheses giving the finite tests, §5 leaves an exact question. Is there a computable finite range of tests in $q,h,H$ that decides its mapping property from the menu, or another finite decision procedure? Even under the rational splitting, a channel in a strict chain may depend on all coordinates above it. The independent-prefix step of §7 would need a proof respecting those shared coordinates. Deciding this and identifying which joint equations occur in any particular enlarged native class remain separate tasks. The unrestricted integral comparison and degree questions remain open. Independent mathematical review is pending. No manuscript build or Lean kernel check was performed.

## Integration note

Contribution by **@artuskg**, with the original AI-assistance disclosure above; [PR #79](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/79), reviewed at `6b239be28246718557a2a0408387d77dbec36344`. The accompanying finite controls replayed successfully; this is not a Lean verification or an unrestricted comparison theorem.
The standalone finite examples passed. The two-label switch separates raw recovery from fresh recovery without changing its marked observation. The decision concerns the stated operations on the repaired marked carrier, not arbitrary receiver equations.
