# A partition test for changing receiver networks

**F0.7a / F0.7b. Proposed by @artuskg (AI-assisted research).** Proposed paper proof, pending independent review. [Proof base 091ed144](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/091ed1441f69e57d5cc9edb9990906d3ccf07a8b). The relative source links below refer to that revision except for two later comparisons explicitly pinned in §2.

When can a growing number of hidden copies change the arithmetic seen at a fixed number of returns? On one repaired OR3/K carrier there is a finite test. It uses only rational images of the allowed **local** equations. Passing gives finitely many integral and finite boundary behaviours together, even for networks of unbounded size. Failure permits arbitrary real and local scalar limits. It also permits a prescribed **stationary rational** slope with arbitrary fresh local graphs, at a raw input index within a fixed factor of the necessary minimum.

The unrestricted return and the zero return together pass. Adding just the choice to impose

$$
                    f_1-18a=f_4+14a
$$

on a copy suffices for failure. Both sides are integer readings of its return. This example works even with only pairwise sharing. The coefficient 14 in the resulting finite equation matters (§6).

The [weighted cycle test](different-receiver-overlaps-and-the-cycle-obstruction.md) decides a given pattern with all returns prescribed. [Effective clocks](effective-clocks-for-overlapping-receiver-flags.md) and [fresh predecessors §3](fresh-and-saturated-marked-predecessors.md) treat flag restrictions, including an unbounded lag when a preceding line varies. [Repeated word equations §§1,7–8](when-repeated-word-equations-recover-an-integral-graph.md) treat one relation repeated, and a recurrence condition for changing invertible words. Here the local menu stays fixed, intermediate returns are existential and the pattern can change arbitrarily. No ordering, repetition or recurrence is imposed. This answers the [scalar-unit test](PLAN.md) for the following specified class.

## 1. Exact objects and test

### Marks

Use the fixed entry-11 [signed repair](../intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md) with the actual opposite arrows $-N^{\mathsf T}$. The following inputs are [overlap §§1–3](gluing-overlapping-marked-receivers.md) and [varying overlaps §§1,3](different-receiver-overlaps-and-the-cycle-obstruction.md). In particular the latter gives a literal kernel lift. We use their integer and finite marked identities. The checker below starts **after** these inputs.

* The stable reader lattice $L$ has rank $3\cdot25+6\cdot16+5\cdot2=181$ in physical order. Write $H_{\rm fix}:L\to F$ for its return onto the primitive free image of rank 16. All nonzero Smith factors are one. Use both original probes at every receiver and prescribe zero throughout. This leaves precisely the reduction of the stable readers at every prime power. The only additional finite reader directions occur at two, paired by $-I_2$ with the probes.
* At receiver $i=0,\dots,5$ use the signed $f_i$ of the overlap proof. At 0 also use the integral stable readings $a,b$. The installed rows remain $2a,2b$. These readings use no division modulo two. Set

  $$
     y=(2,9,-37,17,-7,83),\quad w_0=7,\quad w_i=14y_i\quad(1\le i\le5),
     \qquad c=f_0-4a.
  $$

  The changes of marks by a kernel witness are exactly an arbitrary change of $b$ and, independently,

  $$
       \delta a=7g,\qquad \delta c=0,\qquad \delta f_i=w_i g\quad(i>0).
       \tag{1}
  $$

  Both changes are attained integrally. Thus $c$ and $x_i=f_i-2y_i a$ for $i>0$ descend to integer forms on $F$. A supported $D_4$ at $i>0$ has return $X_i$ with $x_j(X_i)=\delta_{ij}$ and $a=b=f_0=0$ on that witness.
* Sharing label $i$ means equality of the **same raw 64-coordinate positive reader** there. Each label has its own equivalence classes of copies. After (1), it suffices to match $(a,c)$ for label 0 and $f_i$ for the other labels. Adjust $b$ to equality in each 0-class by its independent kernel lift. At each label a difference supported there with vanishing marks is radical. Replace all readers of that class by one representative, without changing any return. The physical receiver groups are disjoint. The stable local reader lattices are saturated, being kernels of integer equations, so congruence of stable raw readers implies congruence of their integral stable marks.

In particular, fix an integral section of the return. One may use its marks at $z\in F$ together with **one existential $g$ per copy** in (1) and match just the indicated marks. This is exact over $\mathbf Z,\mathbf Q,\mathbf R,\mathbf Z_p$ and $E_h=\mathbf Z/p^h$. Unit Smith factors give the kernel reduction, and the preceding adjustments prove the converse. The gauge parameter need not be unique at finite depth.

### Networks and reports

Fix a finite menu of local types $S$. Each uses one copy, its return $z=H_{\rm fix}r$ and a fixed finite system of homogeneous integral linear equations in $z$ and private auxiliary variables. Include the zero-return type $z=0$. No further equations may constrain the raw reader $r$. All copies use the same ring and depth. Across copies the only operation inside a network is the sharing above. The **stable system** has variables $(r,z,\text{auxiliaries})$ at every vertex in integral bases, the local equations including the return equation, and raw equality rows within classes. A tree of equalities per class suffices.

Allow arbitrary finite networks. Optionally cap the size of a class at receiver 0 by $r_0\ge1$. Use $r_0=\infty$ for no cap. At each other receiver allow arbitrary classes or impose any fixed cap at least two. Keep the returns at a fixed number $m$ of distinct distinguished vertices. A fixed observation may impose any fixed finite homogeneous integral linear system on these ordered returns, further variables and external coordinates $(x,y)$ of fixed positive dimensions. Everything outside the network is fixed as the stage varies.

The **raw** reading reduces the actual integral report $L_n$ at stage $n$. The **fresh** reading solves the full equations anew over $E_h$. It contains the raw reading. Clearing denominators in entire witnesses gives the rational report $L_n\otimes\mathbf Q$ and its scalar extension gives the real report. As in [repeated word equations (2)](when-repeated-word-equations-recover-an-integral-graph.md), in either convention assume when specified that

$$
 \forall p\ \exists F_p\text{ over }\mathbf Z_p\ \forall h\ge1\
 \forall n\text{ sufficiently large for }p,h,\qquad
 \text{reading}=\operatorname{graph}(F_p\bmod p^h)
 \tag{2}
$$

on the **whole** input. A finite observation menu $N$ specifies the readings at $p^h\parallel N$. Our examples attain the specified graphs also at all smaller depths.

### A rational calculation

A partition subspace on a finite set of positions consists of all vectors constant on each block of some partition, with the block values independent. Equivalently its dimension equals the number of distinct coordinate forms on it. Indeed the subspace lies in the equality space of those forms.

For each type take the image $W_S$ of the rational local solutions in

$$
       (t_0,t_1,\ldots,t_5,c)=(a/7,f_1/w_1,\ldots,f_5/w_5,c).
$$

It contains the common translation line $(1,\ldots,1,0)$ by (1). These divided coordinates are used **only over characteristic zero**. Apply the following test.

* If $r_0=1$, simply require that the projection to $t_1,\ldots,t_5$ of each $W_S$ be a partition subspace.
* If $r_0\ge2$, take any set of at most $r_0$ types. Require two distinct rationals $d,e$, common to this set, such that for each of these types its space in the coordinates

  $$
              t_0+d c,\quad t_0+e c,\quad t_1,\ldots,t_5       \tag{3}
  $$

  is a partition subspace. The first two positions together retain exactly the rational sharing at 0.

Here is a finite implementation for $r_0\ge2$.

1. At $c=0$ require a partition on the six labels. Write $B(i)$ for the block of $i$.
2. In a type allowing $c\ne0$, choose a point $(s,1)$ with $s_0=0$ by translation. Then $t_i=h_{B(i)}+s_i c$ with all $h_B,c$ independent. Require the $s_i$ to be constant in every block away from $B(0)$. Such a constant can be absorbed in $h_B$.
3. For each such type collect $s_i$ at $i>0$ in $B(0)$. In any permitted set of types the union must have size at most two. Types forcing $c=0$ contribute nothing.

Indeed the two virtual positions in (3) coincide when $c=0$. For free $c$ their blocks must be distinct. Setting them equal merges just those blocks and leaves every other block independent. This gives all three requirements, with slopes on the merged block equal to $d$ or $e$ at the nonzero labels. Conversely use the collected slopes for $d,e$ and fill unused slots by distinct rationals. A type forcing $c=0$ just duplicates position 0. This proves equivalence and independence of the choices. Three types suffice to witness any failure, so caps of three and higher give the same test.

For example the unrestricted type passes by the unit marks, and the zero type passes by (1). Three types with $t_1=t_0+s c$ for $s=0,1,2$ separately, other $t_i$ free, pass every pair but fail together. These are the integral return restrictions $x_1=126s c$ by the same unit marks. On $c=0$ and a line of returns $\sum_{i>0}u_i X_i$ with variable multiplier, the six-label test just says that all nonzero $u_i/w_i$ coincide.

## 2. The dichotomy and the positive direction

**Theorem.** For the menu and caps of §1 the following are equivalent.

1. The partition test passes.
2. There is a positive integer divisible by every nonzero Smith factor of every stable system. It may depend on the menu. Even a bound on the valuations at **one** prime, uniform over networks, suffices for the converse.
3. For each fixed $m$ only finitely many boundary profiles occur. A profile consists of the actual integral lattice on the $m$ returns together with **all** their fresh images at all primes and depths.
4. For every changing sequence and fixed observation, (2) forces, on a tail, $L_n$ to be the full graph of **one integer matrix** $F$ with $F=F_p$ over each $\mathbf Z_p$. Either the raw or the fresh convention alone gives an equivalent test.

There is no real convergence assumption in 4. On scalar ports the actual first-port index $c_n$ is then eventually one, giving both bounds of [rational flags §5 (9)](rational-flags-from-finite-equation-windows.md) on menus eventually containing each prime power.

### A depth bound independent of the graph

Assume 1. For each receiver-0 class choose the same pair (3) throughout the class, from a fixed finite list indexed by the **set** of types present. If $r_0=1$, omit both virtual positions throughout. At each vertex replace identical forms by one block value. Equalities at shared labels connect these blocks, using both corresponding positions for each 0-edge when present. Rationally the only restrictions are equality on connected components. Indeed each local image is a full partition subspace, and matching the actual readers follows by the last adjustment in §1.

Fix $p$. In integral coordinates let

* $\sigma_p$ be the largest valuation of a nonzero local Smith entry, including the return equation,
* $\tau_p$ the largest denominator exponent in the rational block readings on the local variables, using the indicated forms for all positions,
* $\rho_p$ the largest denominator exponent in chosen rational sections from the block values to **entire local solutions**.

Use zero for empty maxima, and nonnegative denominator exponents throughout. Set $d_p=\sigma_p+\tau_p+\rho_p$. These constants have finite prime support since the choices are finite.

Take any solution modulo $p^H$, $H\ge d_p$. Lift representatives to $\mathbf Z_p$ and solve the local equations exactly by Smith reduction. Setting constrained Smith coordinates to zero changes each local vector by a multiple of $p^{H-\sigma_p}$. Before this correction, shared raw differences were divisible by $p^H$, hence so were their differences in integral stable coordinates by saturation. Across each edge the corresponding rational forms now agree modulo $p^{H-\sigma_p-\tau_p}\mathbf Z_p$. They agree exactly within each local block. Along a component the same precision holds by addition of differences, regardless of length.

Select one of these values per component. The values themselves can have denominators. Apply the local sections only to the **changes** needed to reach the chosen values. This costs at most $\rho_p$ digits, giving exact integral local solutions congruent to the initial lifts modulo $p^{H-d_p}$. At a shared 0 the two rational equalities imply equality of $a,c$ exactly. Now equalize $b$ and replace raw class representatives as in §1. The remaining differences are already divisible by $p^{H-d_p}$ in stable coordinates, so these integral operations preserve that congruence. This gives an exact $\mathbf Z_p$ solution of the full stable system.

A nonzero Smith factor of valuation greater than $d_p$ would allow value one in its constrained coordinate at depth $d_p+1$, impossible for an exact solution even modulo $p$. Thus 2 holds with the product of $p^{d_p}$.

### Finitely many profiles

At fixed $m$ the rational boundary has generators of two forms. Assign one to a component meeting an observed block and zero to the others, then use the sections. Or take a basis vector of a local solution kernel over zero block values at one distinguished vertex. Each choice extends by the adjustments of §1, which preserve returns. These span because the hidden local kernels and the components missing all distinguished vertices have zero report. Only finitely many lists of projected generators can occur. They use the types and section choices at the distinguished vertices and the partition induced on at most $7m$ positions.

A single common denominator for the sections and the chosen local kernel bases realizes multiples of all these generators integrally, including at every hidden vertex. One can clear it before the integral adjustments. For each list the actual boundary lattice therefore lies between that integral span and its saturation, a finite-index interval. There are finitely many such lattices.

Let $L_\partial$ be one actual integral boundary lattice, $B_H$ the fresh boundary at this prime, and $B_0=0$. The lifting argument gives, for $H\ge d_p$,

$$
        B_H=(L_\partial\bmod p^H)+p^{H-d_p}B_{d_p}.             \tag{4}
$$

Here multiplication sends residues of depth $d_p$ to depth $H$. Subtract an exact lift agreeing to depth $H-d_p$ on **all** variables and divide the remainder by $p^{H-d_p}$. The converse follows by scaling any witness. Reduction of an exact $\mathbf Z_p$ report equals reduction of the integral report by Smith form. Thus the finitely many low-depth tables at finitely many primes, together with $L_\partial$, suffice. This proves 3 from 1.

The Smith bound also persists after any fixed observation, with a possibly larger constant. First correct the network as above. Write its exact boundary in a fixed integral basis of $L_\partial$ extended to $\mathbf Z_p$. The observation in these basis coefficients and its other variables is satisfied to depth $H-d_p$. There are only finitely many such observation matrices. Pay their maximum Smith exponent once to correct them exactly at this prime, taking $H$ at least the sum of the two losses. Lift the changes in coefficients by exact network witnesses for the basis vectors. This loses no further digits.

### From profiles to full graphs

A fixed observation sends each profile to a single integral report and a single family of finite reports, by existential elimination over the corresponding rings. Discard profiles occurring only finitely often. By (2) a recurring profile gives the required graph at **every** prime and depth in the chosen convention.

Fix a stage with that profile. For a prescribed $p$-adic input, the sets of witnesses satisfying the full equations modulo $p^h$ with that input are nonempty, nested and compact in a fixed power of $\mathbf Z_p$. This holds also with raw (2) by reduction of actual witnesses. Their intersection gives an exact witness. Every exact output agrees with $F_p$ by reduction, using Smith form for raw readings. Thus $L_n\otimes\mathbf Z_p$ is the full graph of $F_p$. One prime gives a rational graph by ranks. The integral input projection has finite index divisible by no prime, hence index one. The integer matrix is the same for all recurring profiles by equality at a single prime. This proves 4 from 3.

### An implication for unequal depths

Compare the [two-clock example](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a7332ef9198feb759929c5b0bf082de2e759692/research/foundations-rebuild/unequal-receiver-depths-and-grade-reductions.md) and the [three-pole cycle](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a7332ef9198feb759929c5b0bf082de2e759692/research/foundations-rebuild/consecutive-grades-on-a-three-pole-cycle.md) at the later revision `9a7332ef`. Here we retain a single fixed carrier. Suppose all local and observation equations are solved at ambient depth $H$, with literal raw equalities allowed at depths between $\ell$ and $H$. For a passing menu, let $d'_p$ include the fixed observation loss above. At every depth $1\le h\le \ell-d'_p$ the **direct reduction** of this mixed report is exactly the raw report. Reduce first to common depth $\ell$ and use the full Smith bound. The reverse inclusion uses integral witnesses. Thus if $\ell$ tends to infinity at each prime and these direct reductions satisfy (2), conclusion 4 holds. The relevant lower bound is on the minimum tested depth, independent of the number of edges.

One persistently shallow edge can spoil the conclusion even for the passing unrestricted and zero types. Fix a prime $p$ and $k\ge1$. Share 1 and 4 between these two copies. On the unrestricted copy prescribe $z=p^k(x-p t)X_1$ by the observation, with $t$ existential, and set $y=x$. Integrally the receiver-4 equality forces equality of the gauges since $-98$ is nonzero. Receiver 1 then forces $x=p t$. At $p$ keep only receiver 1 at depth $k$ as $H\ge k$ grows. Equal zero gauges work for every input, using the supported reader itself. At all other primes take $t=x/p$ at full depth. Every mixed reading is the full identity graph while the integer input domain is $p\mathbf Z$.

## 3. What a failure can express

### A three-terminal relation

A zero-return copy serves as a terminal. In the integral gauge presentation of §1 take the zero section value there. Over $\mathbf Q$ its $t_i$ are all the same signal and $c=0$. At finite depth we always use its gauge in (1), even if distinct gauges give identical marks. First describe a construction with one such copy per signal. We give the pairwise implementation below.

Any failure produces a fixed arrangement with terminal signals $U,V,H$ whose rational image is **exactly**

$$
                       V=H+q(U-H),\qquad q>1.                 \tag{5}
$$

Only $q$ is a rational constant here. All the actual equations are integral. Attaching a position to a terminal always means sharing that very label with a zero-return copy.

* **Dependent distinct coordinate forms.** For $r_0=1$ use the projection on five positions. For $r_0\ge2$ use the slice $c=0$ on six. The distinct coordinate forms have a minimal linear dependence with nonzero coefficients $\alpha_i$ summing to zero, by common translation. There are at least three forms since distinct forms taking value one on the translation cannot be proportional. Choose one label per form in the dependence. Projection to those labels is the entire hyperplane of the dependence, by minimality. Choose two indices $i,j$ of the same sign and assign them $V,H$ respectively. Assign every remaining circuit label $U$. This gives (5) with $q=(\alpha_i+\alpha_j)/\alpha_i$. In the slice test, sharing label 0 with a terminal enforces $c=0$. If that label is unused, attach it to a private free zero-return copy. In the five-position test leave 0 untouched.
* **Unequal slopes in a block away from 0.** Take two copies of that type sharing 0. Their $t_0,c$ are common. For two positions $j,k$ of the block with $s_j\ne s_k$, use values $(H,U)$ on one copy and $(U,V)$ on the other. The differences are both $(s_k-s_j)c$, giving $q=2$. Conversely solve for $c$ and choose the two independent block values.
* **Three slopes in the blocks of 0.** Choose $d_1<d_2<d_3$ exposed by a permitted set of types. Take one copy of each needed type sharing 0, using at most three copies in this class. Expose $H,U,V$ respectively at nonzero labels with those slopes. Two or three exposures can be in the same copy. They read $t_0+d_i c$, giving $q=(d_3-d_1)/(d_2-d_1)$. Conversely $H,U$ determine $t_0,c$ and the remaining blocks are free.

In each case there is an **integer reading on a fixed number of returns** equalling $M(U-H)$ rationally for some positive $M$. Indeed within one copy or copies sharing 0 we can subtract the displayed positions relative to the same $t_0$. Use $M(t_i-t_0)=M x_i/w_i$ for $i>0$ and zero for position 0, taking a common multiple of the needed $|w_i|$. This works also in the five-position case because both positions are in one copy.

### Addition with a uniform integral cost

Choose a reference terminal $O$. Work relative to it by subtracting its gauge from **every** gauge, a translation preserving the reduced equations in §1 over every ring. This sets $O=0$ without prescribing a raw witness. Let $A(U,V,H)$ denote (5). Three instances

$$
            A(P,X,O),\qquad A(O,Y,Q),\qquad A(P,Z,Q)
$$

express precisely $Z=X+Y$ rationally. Indeed $P=X/q,\ Q=Y/(1-q)$. A further instance $A(S,V,O)$ with $V$ free measures $u=M S$. Realizing linear expressions by existential addition is classical. Compare [Bodirsky, Jonsson and von Oertzen, Lemma 2.11](https://arxiv.org/pdf/1210.0420#page=6) for rational affine equations over the reals with addition and a named constant. Here the issue is the integral and finite cost of deriving the operations from the allowed sharings.

There are positive integers $D,\Delta_0$ for these two fixed arrangements.

* Assigning $DX,DY,D(X+Y)$ at addition terminals, or $DS$ at a measurement with output $MDS$, works over the integers for arbitrary integer arguments. Clear denominators of rational solution sections for the two arrangements with reference zero.
* Every solution over any of our rings satisfies

  $$
             \Delta_0(Z-X-Y)=0,\qquad \Delta_0(u-MS)=0
  $$

  in the respective arrangements. In the integral gauge systems with reference zero these linear forms vanish on the rational kernels. Clear denominators in their expressions in the rational row spaces.

A circuit uses fresh copies for each instance. A sum with output $O$ implements negation. Repeated doubling and addition suffice for any integer multiple. The same $D$ works **once** for the entire circuit by assigning all signals their intended values times $D$ before filling in the private witnesses. Likewise the same $\Delta_0$ kills all errors in sums of signals. These errors add, even through repeated doublings. No successive cancellation of nonunits occurs.

### Keeping each wire pairwise

For each use of a logical terminal at a label, use a separate zero-return copy. Join the copies of that signal along a path. Choose each link label in $1,\ldots,5$ avoiding the two endpoint attachment labels and the preceding link label. At least two choices remain. Every label on each of these copies is then used at most once. The only larger class needed anywhere is the explicit sharing at 0 in the three-slope case. Rationally the path identifies the signals. All scaled integer witnesses above work unchanged by copying the gauge. This also works for a modular witness if the intended gauges already coincide modulo the modulus.

For an arbitrary fresh solution, on a link of label $j$ the gauge difference is killed by $w_j$. Thus $W=\operatorname{lcm}_{j>0}|w_j|$ kills differences along a whole path. After multiplying a solution in the gauge presentation by $W$, the terminal gauges coincide exactly along each path and we have a solution for the single-copy-per-signal description. Set $\Delta=W\Delta_0$ with paths, or $\Delta=\Delta_0$ if using one zero copy per signal without caps. Use one implementation throughout.

Consequently, with $C=MD$ and $G=C\Delta$, given any integers $A,B$ we can measure $u,v$ on signals $At,Bt$ from one free signal $t$. Rationally these are $MAt,MBt$. Integrally they include $(CA,CB)$ and over every ring we have

$$
       \Delta(u-MAt)=\Delta(v-MBt)=0,\qquad
       \Delta(Av-Bu)=0.                                        \tag{6}
$$

The integers $D,M,\Delta$ are fixed for the failed test and implementation. The integers $A,B$ enter **only through the pattern**. All measurements are on a bounded number of distinguished returns.

### Unbounded depth loss at every prime

Build the signal $p^n t$ and use the same terminal for its output and $O$. Measure the input. Rationally $t=0$, so the reading is zero. Modulo $p^n$ the scaled witnesses with $t=D$ still work after the identification, giving reading $C$. At $n>v_p(C)$ this is nonzero even at depth $v_p(C)+1$. These are boundary readings before any extra equations from an observer. Thus the largest Smith valuation of the stable system is at least $n-v_p(C)$, since a smaller bound would lift this many initial digits to an exact $p$-adic solution by Smith reduction. This refutes 2 at every prime.

## 4. Arbitrary compatible graphs

Fix any $\tau\in\mathbf R$ and any family $\beta_p\in\mathbf Z_p$. With $G$ from §3 choose $0\le k<G$ satisfying $k\equiv\beta_p\bmod p^{v_p(G)}$ at the primes dividing $G$. Then $\gamma_p=(\beta_p-k)/G$ is integral at every prime. Put $\rho=(\tau-k)/G$.

For $N_n=n!$ choose strictly increasing primes $A_n>n^2N_n G$. Use the Chinese remainder theorem to choose $B_n\equiv A_n\gamma_p\bmod p^h$ for $p^h\parallel N_n$, with

$$
                  |B_n-\rho A_n|\le N_n,\qquad A_n\nmid B_n.
$$

Take two consecutive points of the progression bracketing the target, including one neighbour if equality holds. They differ by $N_n$, so at most one is excluded.

Use (6) and the **fixed** observation

$$
                         Cx=u,\qquad y=kx+\Delta v.              \tag{7}
$$

The rational graph has slope $k+G B_n/A_n$ tending to $\tau$. The actual report contains $(A_n,k A_n+G B_n)$, a primitive pair, so is the entire integer line generated by that pair. At every displayed prime power $A_n$ is a unit. The last equality of (6) forces the claimed slope $\beta_p$ in (7) at that depth, and raw reductions already supply every input. Both readings are therefore the same full graph, also at each smaller depth.

This disproves 4, for example with $\tau=0,\ \beta_p=1$ everywhere. It also disproves 3, since finitely many profiles would give only finitely many integral reports under the fixed observation. This completes the theorem. For each failed menu the observations here come from a fixed finite list indexed by $k$. The local digits in [the consecutive-port test](rational-flags-from-finite-equation-windows.md) are all visible since $c_n=A_n$ is coprime to $N_n$. The overlap ratio is $A_nA_{n+1}/N_n$ and tends to infinity.

The [weak product construction](zero-isolation-for-marked-scalar-graphs.md) already obtains arbitrary limits with varying primitive equations. The point here is to obtain them inside **every failing menu** from the same sharing operation and fixed external equations. For fixed matrix sizes one may also run these scalar systems independently for each entry, share the corresponding inputs and add outputs by a fixed observation. At a stage the product of the finitely many $A_n$ for its entries, coprime to $N_n$, times each input basis vector lifts integrally. This gives the same full-domain conclusion.

## 5. The arithmetic cost with a stationary rational slope

There is an independent obstruction to visible depth, even when the real slope never changes. We give a sharp divisibility bound up to a **fixed factor**, including at primes dividing $G$.

Fix coprime integers $a_\star,b_\star$ with $b_\star>0$ and rational slope $a_\star/b_\star$. Fix local scalars $\beta_p\in\mathbf Z_p$. For a menu $N\ge1$ let $\beta^{(N)}$ be their common residue by the Chinese remainder theorem. Write

$$
       Q_N=\gcd(N,b_\star\beta^{(N)}-a_\star),\qquad e(N)=N/Q_N .
$$

For any integral presentation with this rational graph whose fresh graph on $N$ is the specified one, the actual report is $\mathbf Z\,s(b_\star,a_\star)$, $s>0$. Hence its first-port index $c_N=b_\stars$ satisfies

$$
                          b_\star e(N)\mid c_N .
$$

Indeed reduction of the raw generator gives $N\mid s(b_\star\beta^{(N)}-a_\star)$. This lower bound uses only containment of the raw report in the prescribed graph.

**Cost theorem.** For every failed test there is one fixed observation for these targets and networks for **every** $N$ with this stationary rational graph, the full prescribed fresh graphs on $N$, and

$$
                      b_\star e(N)\mid c_N\mid b_\star G e(N) .           \tag{8}
$$

Use $k,\gamma_p$ from §4. Choose $B\equiv\gamma_p\bmod p^h$ on the menu. Take (6) with $A=1$. Add two independent circuits of §3 with the following observed ideals over a ring $R$.

* Measure $v_N$ on the signal $Nt$ and let $J$ consist of the values $\Delta v_N$. Then $GN R\subseteq J\subseteq N R$ by the scaled witnesses and (6).
* Identify the output of $Nt$ with the reference and measure $u_0$ at its input. Use the fixed equation $Gz=\Delta u_0$ and call the possible $z$ the ideal $K$. Over $\mathbf Q$ and $\mathbf Z$ the closure forces $Nt=0$, hence $t=u_0=0$ and $K=0$. Over any finite ring it contains $\operatorname{ann}(N)$, since for $Nz=0$ one may use the scaled input $Dz$ with output $DNz=0$ and $u_0=Cz$.

Use the observation

$$
             Cx=u,\qquad y-kx-\Delta v\in J,\qquad
             b_\stary-a_\starx\in K .                                   \tag{9}
$$

Membership means the indicated equations on the independent measurements. On every displayed ring $J=0,\ K=R$. Formula (6) gives $y=(k+GB)x$, and scaled witnesses give every input. No cancellation of $G$ in a finite ring occurs. Rationally $K=0,\ J=\mathbf Q$, giving exactly the required slope. Integrally put $(x,y)=G e(N)(b_\star,a_\star)$ and use the scaled input $Dx$ in the first circuit. Then

$$
          y-kx-\Delta v=G e(N)(a_\star-b_\star(k+GB))\in GN\mathbf Z,
$$

since the parenthesis is a multiple of $Q_N$. This proves the upper divisibility in (8).

In particular for $p^h\parallel N$ set $s_p=v_p(b_\star\beta_p-a_\star)$, allowing infinity. In (8) the number $h-v_p(c_N)$ is between

$$
     \min(h,s_p)-v_p(b_\starG)\quad\text{and}\quad
     \min(h,s_p)-v_p(b_\star).
$$

For menus eventually divisible by every fixed prime power, the visible depth in (8) tends to infinity at $p$ exactly when $b_\star\beta_p=a_\star$. A mismatch has a finite ceiling, attained within bounded loss. This also explains why these fresh graphs need not be full raw graphs.

### Exactly when bounded consecutive overlap is possible

Consider sequences $N_n$ eventually divisible by every fixed prime power. For the stationary rational target and the given local slopes, the bound

$$
        \sup_n\frac{\operatorname{lcm}(c_{N_n},c_{N_{n+1}})}
                         {\gcd(N_n,N_{n+1})}<\infty              \tag{10}
$$

is possible for **some such sequence** with fresh graphs in any failed local menu **if and only if** $Q_N$ is unbounded over $N$. Equivalently, either some $s_p=\infty$ or infinitely many $s_p\ge1$, by $v_p(Q_N)=\min(v_p(N),s_p)$. For a **prescribed** sequence, (8) says exactly that the same bound must hold with $e(N_n)$ in place of $c_{N_n}$, and conversely that bound suffices.

For necessity suppose $Q_N\le Q$ everywhere. Write $c_n=c_{N_n}$. The lower bound and (10) give

$$
           c_{n+1}/\gcd(c_n,c_{n+1})\le \mathrm{const}\, N_n/c_n
                                      \le \mathrm{const}\,Q/b_\star .
$$

Thus only finitely many primes could ever divide the $c_n$, whereas $e(N_n)$ must eventually be divisible by each fixed prime. This argument applies to **any** presentations with the specified reductions.

For sufficiency choose a divisibility chain $T_n\ge n^2$ with $Q_{T_n}=T_n$. Such divisors are closed under least common multiple and unbounded by hypothesis. Take $N_n=n! T_n$. Then $e(N_n)$ divides $n!$ and (8) bounds the ratio by $b_\starG(n+1)/T_n$, tending to zero. For example $a_\star=-1,\ b_\star=1,\ \beta_p=p-1$ gives bounded overlap although **no** local graph agrees with the rational one and each $s_p=1$. Every prime loses visible precision. Conversely taking all $\beta_p=1$ with this same rational slope forces unbounded overlap, since $Q_N\le2$.

## 6. One equation on the actual returns

Permit the zero type and the type $x_1=x_4$ with all other return data free. On $c=0$ this is exactly $9t_1+7t_4=16t_0$ with the other $t_i$ free, by the unit marks. Hence the test fails as soon as two copies can share 0. With 0 unshared the projection onto the other labels is full rationally, so the very same menu passes. This example needs only one extra return equation in addition to zero and unrestricted types.

Attach 1, 4 and 0 of the equality type to terminals $U,V,H$, respectively. The exact condition in every ring is

$$
           B(U,V,H):\quad 14(9U+7V-16H)=0.                    \tag{11}
$$

Indeed $a=7H,\ c=0$, and the common return read must be $126(U-H)=-98(V-H)$. Conversely take that common value times $X_1+X_4$ and apply the kernel shift $H$. Adjustment of $b$ and supported radicals completes the sharing. This keeps the full factor 14 even at 2 and 7.

For the implementation with one zero copy per signal, use

$$
             B(P,O,X),\qquad B(O,Q,Y),\qquad B(P,Q,Z).
$$

Adding the first two rows and subtracting the third kills the addition error by 224. For $X=63x,\ Y=63y$ take $P=112x,\ Q=144y,\ Z=63(x+y)$. The measurement $B(S,V,O)$ reads $x_1=126S$, with $S=63s,\ V=-81s$ sufficient integrally. Thus

$$
            D=63,\quad M=126,\quad \Delta=224,\quad
            C=7938,\quad G=1778112
$$

work without caps. For the pairwise implementation §3 gives the extra fixed factor $W$ in $\Delta$.

### A path with an exact index

Here is also a direct example without caps. Take $n+1$ copies of the equality type, $n\ge1$, all sharing 0 with a common zero-return anchor. At each consecutive pair share 4 on the first and 1 on the second with the corresponding labels of a new interposed zero-return copy. Translate the anchor gauge to zero. On the common reads of successive copies the exact relation is

$$
                       (-98t,126t),\qquad t\in R.
$$

Indeed $a=c=0$ at each copy and the two exposed reads are the respective marks. Conversely equal reads within a copy are realized by that multiple of $X_1+X_4$.

The endpoint relation after $n$ steps is exactly

$$
                      14\big((-7)^n,9^n\big)R .                 \tag{12}
$$

Work first on $R/\operatorname{ann}(14)$, identified with $14R$ as a module by multiplication by 14. With $u=-7,v=9$ each step gives $v x=u y$, hence $v^n x=u^n y$ at the ends. Write $A u^n+B v^n=1$. Then $t=Ax+By$ gives $(x,y)=(u^nt,v^nt)$ and the intermediate states $u^{n-i}v^i t$ work. Returning to $14R$ proves (12) even when it vanishes.

Let $J_n$ be the terminal image and $K_n$ the initial inputs reaching zero. Over $\mathbf Z$ and the finite prime-power rings,

$$
       \{z:14z\in J_n\}=9^n R,\qquad K_n=\operatorname{ann}(9^n).
$$

For the first identity use coprimality of $14$ and $9^n$ to absorb $\operatorname{ann}(14)$ into $9^nR$. For the second, (12) gives the inclusion in the annihilator. Multiplication by $14(-7)^n$ is invertible on that annihilator by Bézout, giving the reverse inclusion.

On two independent paths impose $14(y-x)\in J_n,\ y+x\in K_n$. This is the two-sign observation of [repeated word equations §2](when-repeated-word-equations-recover-an-integral-graph.md) with both ideals obtained here from sharing. The integer report is $9^n\mathbf Z(1,-1)$. Freshly one has $y=-x$ off 3 and $y=x$ at 3 for $h\le2n$. For $h>2n$ at 3 the requirements are $y-x\in 3^{2n}E_h,\ y+x\in3^{h-2n}E_h$, so the domain is proper. With $N_n=9^n(n!)_{3'}$, where the subscript removes powers of 3, the overlap ratio is $9/(n!)_{3'}$ while $h_{n,3}-v_3(c_n)=0$.

## 7. Replay, dependencies and boundary

Run the [standalone checker](check-changing-receiver-networks.py) with assertions enabled from the repository root. It uses the Python standard library. CPython 3.12.16 gave

```text
python3 -I -B research/foundations-rebuild/check-changing-receiver-networks.py
free c [14919, 33000, 1410] primitive lines [(10, 232), (10, 2872)] circuits 572
diagonal controls 3750
partition networks 203 prime checks 1421
cell triples 727145 addition triples 44529 paths 90 full signs 88
closed outputs 30
changing circuits 14 fresh menus 38 max variables 373
terminal paths 1296 nontrivial endpoint errors 6384
fixed slopes 64 fresh menus 112 max variables 195
index / minimum [64, 1008, 2016, 3024, 4032, 7056, 9072, 14112, 36288, 42336, 49392, 84672, 127008, 254016, 296352, 592704, 889056, 1778112]
free-mark pair networks 729 tables 5832 strict fresh excesses 1296 triple tests 157509
OK
```

* The rational controls use all 203 partitions of six positions and all $3^5$ slope lists with entries $0,1,2$ after $s_0=0$. Counts separate pass, drift away from 0 and three slopes at 0. They include the joint failure of three individually admissible restrictions, primitive lines in $[-1,1]^5$ and $[-2,2]^5$, and minimal hyperplane circuits of sizes 3 through 6 with nonzero coefficients of absolute value at most two summing to zero.
* Modular elimination is checked against all two-variable, two-row systems with entries in $[-2,2]$ at moduli $2,4,8,3,9,5$. The 203 deterministic networks of `balanced()` use 2 through 7 vertices on the $c=0$ slice, block multipliers in $\{1,2,3,7\}$ and primes $2,3,5,7,17,37,83$. Here a nonzero block away from 0 stores one parameter times its primitive vector of weights times the multiplier. The displayed test bound uses the maximum weight valuation plus maximum multiplier valuation, by dividing marks to read block values and multiplying the differences by the block gcd divided by its multiplier to lift them.
* For moduli $q=2,3,4,5,7,8,9,11,14,16,25,27,32,49,81$ the checker enumerates (11) from the two reads, composes the addition cells, and checks (12) with both ideals through six steps. Closed outputs use $p=2,3,5,7,11$ and $v_p(C)<n\le v_p(C)+6$. Separate four-use paths test every attachment list and the uniform multiplier at $q=2,4,9,25,49,83,98$.
* For §4 the checker uses $2\le n\le8$, both $\rho=\pm\sqrt2$ by integer squares, $k=17$ and $\gamma_p=p+1$. For §5 it uses the four pairs of real and local slopes $(-1,1),(-1,p-1),(1/2,1/2),(3/5,3/5+p^2)$ with the last two local rules replaced by 0 at 2 and $-2$ at 5 respectively. Menus are $2,3,4,7,8,9,14,25,27,32,49,81,210,720,5040,40320$. It checks the entire reduced cell matrices without caps, using integer kernel bases for (8) and separate modular elimination for full fresh graphs. The factors printed are $c_N/(b_\stare(N))$.

* With $c$ free, `free_mark()` cycles three pairs joined at 0 within each pair, sharing 1 from each pair to the next. It tests all $3^6$ choices of $x_1=126s c$ from §1. On the two observed $c$ values it checks (4) by integer kernel projection and equality of subgroups via full minors, at $p=2,3,5,7$ and depths $d+1,d+3$ for $d=v_p(126)+v_p(2)$. This bound uses the shared read $18a+126s c$ and the possible slope differences 1 and 2. A single triple at 0 with slopes $0,1,2$ instead gives $126(V-2U+H)=0$ on three zero terminals at 1. Indeed take $a=7H,c=U-H$ for sufficiency and subtract the two consecutive differences for necessity. This is checked exhaustively for $q=2,3,4,5,7,8,9,14,25,27,49$.

These are finite controls on the stated reductions. No new computation of the native 181-coordinate form, independent proof review, manuscript build or Lean check is claimed. The proof uses the pinned signed kernel, probes, primitive marks and supported radicals of §1. The flag and word results specify earlier tests and comparisons. The logical arguments above do not need a determinant inequality.

**Scope.** This is an obstruction and a sufficient condition for one fixed native carrier under the stated return equations and literal sharing. External scalar ports are ordinary integral equation variables. There is no identification with a different K-packet carrier. The finite budget is (4) or the obstruction in §3, with the scalar cost (8). The real datum is the scalar extension of the very same report. Beyond the minimum-depth implication in §2, general mixed-clock flags are outside the result. No real operator or determinant bound, Frobenius transport, change of pole, prescribed nonzero probes or tensor comparison is supplied. The unrestricted common comparison remains open.

**Next test.** For a proposed family of marked operations, exhibit a factorization into this network class with a fixed boundary observation and check the local spaces. If one of the failures occurs, decide whether the family really allows the terminal copies, independent hidden returns and changes of pattern used in §3. A failing local test alone says nothing negative about a smaller class of diagrams forbidding those constructions.
