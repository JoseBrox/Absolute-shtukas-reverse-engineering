# Changing receiver coordinates and growing depths

**F0.7a / F0.7b. Proposed by @artuskg (AI-assisted research).** Integrated as a scoped marked-recovery note; the contributor's original proof is preserved below. [Proof base `d501bb78`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/d501bb784cb5e7bae7558ad3ce51b5cb048677d1). The source links below are pinned to that revision.

At the [scalar unit](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/PLAN.md), when do compatible full graphs at each fixed precision determine one actual integer graph? The [partition test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md) answers this for a fixed local menu and literal sharing. Here two changes are allowed together.

* Put several tagged copies at each vertex. A receiver can be compared by an integral system whose rational relation on the tags is the graph of an invertible matrix. The system, including its witnesses, is retained at finite depth.
* Require selected return equations to hold to independently chosen depths at a fixed finite set of primes. These depths have no upper bound. Even the integral problem now changes with the depths.

There is a decision procedure in this class. For reductions of actual reports, test the original partition and finiteness of the products around closed paths. For fresh solutions one must also test the partition after imposing optional rows exactly. A further local test arises when a varying depth can compare two independent signals. It asks for **one locally constant rounding map** preserving a finite family of lattices and all their scalar shifts. A finite recursion decides its existence.

This last condition matters even for split integer arrows with identity around every loop. In §8 all the partition tests pass, the real graph is always the identity and the integral input domain is always $p\mathbf Z$. Freshly the full identity survives through depth $n+2$, then loses exactly one input digit. The example uses two tags.

## 1. Objects and conventions

### Marked input

Use the fixed entry-11 [signed OR3/K repair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md), with the actual opposite arrows $-N^{\mathsf T}$. We use [overlap §§1–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/gluing-overlapping-marked-receivers.md), [varying overlaps §§1,3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/different-receiver-overlaps-and-the-cycle-obstruction.md) and [partition §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md). Here are the precise inputs.

* Prescribe both old probes zero at all six receivers. At every prime power the remaining readers are exactly the reduction of the stable lattice of rank 181. At two the two extra directions in each receiver pair by $-I_2$ with the probes. The signed return $z=H_{\rm fix}r$ maps onto its primitive rank-16 image $F$ with unit nonzero Smith entries.
* Each receiver is a positive 64-coordinate raw reader with a saturated rank-16 stable lattice. At 0 the stable marks $(a,f_0,b)$ split integrally, and elsewhere $f_i$ does. The installed half-port parents are $2a,2b$. All readings are defined on the stable lattice before reduction. Write
  $$
     y^\circ=(2,9,-37,17,-7,83),\quad w_0=7,\quad w_i=14y^\circ_i\ (i>0),
     \quad c=f_0-4a,\quad x_i=f_i-2y^\circ_i a\ (i>0).
  $$
  A supported difference with zero indicated marks is radical. The changes of marks in the return kernel are an arbitrary change of $b$ and, independently,
  $$
           \delta a=7g,\qquad \delta c=0,\qquad
           \delta f_i=w_i g\quad(i>0).                         \tag{1}
  $$
  Both are attained integrally. Hence $c,x_i$ are integral readings of the return. The same kernel description holds after reduction, including primes dividing the weights. A parameter $g$ need not be unique there.
* We can always put a zero-return vertex with gauge $g$ in a fixed form linear in $g$. Take the integral kernel lift, set $b=0$ and use fixed supported sections for the raw receivers, changing only radicals. We call these the chosen terminal readers. At an unrestricted vertex the six stable raw receivers can be chosen independently, with the return then determined.

The analysis uses only these marked identities. One may separately use the **relative short-weight** four-pole comparison. First pull the physical registers, marked stable bases and returns to one chart by its actual integral maps. [Raw gluing §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/raw-receiver-gluing-around-three-poles-at-unequal-depths.md) gives the marked inputs in that model and [the four-pole comparison §§1–2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/a-common-marked-or3-k-comparison-on-all-four-poles.md) gives all six direct transports, the triangles and the split signed graph. This gives the same calculation there when the scalar local types are transported too. It supplies no identification between the packed repair and the short-weight repair. Below the matrices on **tags** are additional equations, separate from every physical transport.

### Operations

Fix a positive tag count $d$ and a nonempty finite set of colours. A colour records where an equation can be used. Every vertex has one colour and $d$ copies of the carrier. All colours have the same nonempty finite menu of scalar types $S$, including the unrestricted type and $z=0$. Use the same type independently on each tag. A type has fixed homogeneous integral equations on $z$ and private variables, called hard equations. It can also have a finite list of integral scalar forms $\ell_j$ on those variables and $z$. At each vertex choose, separately for each form,
$$
         \ell_j=m_j t_j,\qquad
         m_j=\prod_{p\in\mathcal P}p^{k_{jp}},\qquad k_{jp}\ge0,             \tag{2}
$$
with a new private slack $t_j$ per tag. Here $\mathcal P$ is a fixed finite nonempty prime set. Use the same $m_j$ on all tags at that vertex. The choice 1 puts no restriction on the old variables. No further local equations act on the raw readers.

An edge has a specified source colour, target colour and receiver label $i$. On the two raw readers at that label impose, independently in each of the 64 corresponding coordinates,
$$
              A_e u+B_e v+C_e w=0,\qquad u,v\in R^d.                        \tag{3}
$$
All matrices are integral and all $w$ are private. Require that the rational projection to $(u,v)$ be **exactly** $v=T_eu$ with $T_e\in{\rm GL}_d(\mathbf Q)$. Use a fixed finite list, allowing each equation also with endpoints exchanged. Include literal sharing within each colour at every label. Networks are arbitrary finite diagrams, including parallel edges and unlimited sharing. The labels on consecutive edges can differ. These are [word equations §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/integral-relations-and-their-determinant-lines.md) between tagged copies as in [repeated words §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/when-repeated-word-equations-recover-an-integral-graph.md). Exchanging ends is the opposite relation. It imposes no assumption that the signed dual, the inverse matrix and the physical reversal coincide.

Keep the full returns at a fixed number of ordered distinguished vertices. A fixed observation consists of homogeneous integral equations on those returns, further variables and external coordinates $(x,y)$ of fixed positive dimensions. Only the finite network, its types and (2) vary with stage $n$. Keep actual images throughout. Let $L_n$ be the integral report on $(x,y)$. Its rational span and real extension are the rational and real reports by clearing denominators in whole witnesses and extending scalars. At $E_h=\mathbf Z/p^h$ the **raw** report reduces $L_n$, and the **fresh** report solves the system over $E_h$.

Say that a convention gives *recovery* if, for every sequence and fixed observation, the hypothesis
$$
 \forall p\ \exists F_p\text{ over }\mathbf Z_p\ \forall h\ge1\
 \forall n\text{ sufficiently large for }p,h,\quad
 \text{report}=\operatorname{graph}(F_p\bmod p^h)
 \text{ on the whole input}                                      \tag{4}
$$
implies that eventually $L_n$ is the full graph of a single integer matrix agreeing with all $F_p$. No real convergence assumption is imposed.

## 2. The tests and the result

**Partitions $P$ and $P^+$.** In $P$ ignore (2). In $P^+$ use the enlarged menu obtained by also imposing any subset of its forms exactly, $\ell_j=0$, as hard equations. Call such a choice a hardening. In each test require a pair of distinct rational numbers $d_1,d_2$ common to the entire menu in that test. Require each type’s rational solution image to be a partition subspace on the seven positions below, meaning that its equality blocks have independent values.
$$
       L=t_0+d_1 c,\quad R=t_0+d_2 c,\quad t_1,\ldots,t_5,
       \qquad t_0=a/7,\quad t_i=f_i/w_i\ (i>0).                 \tag{5}
$$
The divided readings are used in characteristic zero only. Use [partition §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md) without caps. Briefly, on $c=0$ require a partition on the six labels. If $c$ is free, take a point with $c=1,t_0=0$ by (1). Require equal slopes $t_i$ on each block away from 0. At nonzero labels in the block of 0 collect the slopes over all these types and require at most two. Use those values as $d_1,d_2$ and fill unused slots arbitrarily with distinct rationals. Indeed $c=0$ merges precisely the two virtual positions when they are distinct on the space. Slopes in other blocks can be absorbed into their independent values.

**Exposure $E$.** After $P^+$ passes, use its common pair. Compare the original hard types with their hardenings. Say $E$ holds in either of the following cases.

1. Some hardening changes the six-label partition on $c=0$.
2. Some hardening changes the seven-position partition, and among the original hard types with $c$ free, **both** $L$ and $R$ occur tied to nonzero labels, possibly in different types.

A hardening can only coarsen a partition, since its space is contained in the old one. If case 1 is absent, every proper change merges just the blocks of $L,R$. In particular the test is independent of any unused slope chosen above.

**Closed paths $G$.** Form the graph of colours with the matrices $T_e$, retaining all edges and their inverses. Ignore the receiver labels in composing paths here. At a root of each connected component require the group $\Gamma$ of all closed path products to be finite. Equivalently the list of all path products, including open ones, is finite. Indeed choose tree paths to the root and insert them and their inverses at successive vertices. The resulting finitely many based edge loops generate $\Gamma$.

For a finite decision choose an odd prime at which the generators and their inverses are integral. Enumerate products starting at the identity and extending by the generators and their inverses. Keep one rational matrix per residue modulo this prime. A collision of distinct matrices gives a nonidentity quotient $I+p^a D$, $a\ge1$, with a unit entry in $D$. It has infinite order. The binomial expansion leaves the minimum valuation of the difference from $I$ unchanged under powers prime to $p$ and increases it by exactly one on raising to $p$. Here the prime is odd. Otherwise the finite residue table closes with all products accounted for.

**Rounding $R_p$.** Assume $G$. For a component and $p\in\mathcal P$ work at its root in $V=\mathbf Q_p^d$. List the lattices
$$
       M_i=P_i\mathbf Z_p^d\quad(P_i\text{ any path to the root}),
       \qquad \Lambda=\sum_i M_i,\qquad
       p^b\Lambda\subseteq M_i\subseteq\Lambda .
$$
Use the smallest common $b\ge0$. The group $\Gamma$ permutes the list. Set $a=v_p(|\Gamma|)$ and $s=\max(1,a+b)$. Require that for **some** $h\ge s$ there be a map
$$
        r:\Lambda/p^h\Lambda\longrightarrow\Lambda,\quad
        r(0)=0,\quad r(g u)=g r(u)\quad(g\in\Gamma),\quad
        r(u)\equiv u\pmod{p^s\Lambda},
$$
such that for every $i$ and $0\le k<h$
$$
  u-v\in p^k M_i+p^h\Lambda
      \ \Longrightarrow\ r(u)-r(v)\in p^k M_i.                 \tag{6}
$$
Use arbitrary representatives on the left. This is a map of sets. Requiring an additive section would already fail in dimension one. Changing the root transports the whole test. Section 7 gives a finite decision, including at primes dividing $|\Gamma|$.

**Theorem.** In the class of §1 the following tests are exact.

| Reading | Necessary and sufficient for recovery |
| --- | --- |
| Raw | $P$ and $G$ |
| Fresh | $P^+$ and $G$, and if $E$ holds, $R_p$ in every component at every $p\in\mathcal P$ |

In particular the rounding condition is automatic for $d=1$ or when every $T_e$ takes $\mathbf Z_p^d$ onto a scalar multiple of itself at the tested prime. Literal physical transports alone, after the specified pullback, pass $G$ and all $R_p$. The distinction between $P$ and $P^+$ remains even with literal sharing.

When the fresh test passes, for each fixed observation there are nonnegative losses $D_p$, zero off finitely many primes, independent of the network and all $m_j$. From a fresh solution at depth $H>D_p$ one obtains an exact $\mathbf Z_p$ solution agreeing modulo $p^{H-D_p}$ on **all variables except the new slacks in (2)**. Already $0=p^k t$ shows why the exception is needed. This corrects high solutions to lower precision. It does not lift every low solution, as illustrated by the distinct question about [unequal-depth grades](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/stable-grades-without-uniform-lifting.md).

In either passing case (4) forces eventual input index one, hence both scalar bounds of [rational flags §5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/rational-flags-from-finite-equation-windows.md) on menus eventually containing each prime power. All failures below can be seen on scalar external ports with converging real graphs.

## 3. Fixed equations and the raw conclusion

Assume $P,G$ and first omit (2). Work in stable integral bases. At each receiver extend the split marks by coordinates on the supported radical. Over $\mathbf Q$ replace $(a,c)$ by the two positions (5). This gives $7+1+13+5\cdot15=96$ receiver positions including $b$ and the complementary coordinates. Beyond the seven positions these are all independent by the $b$ lift and the supported radicals. Use the same splittings everywhere. Collapse identical positions within each local partition and write $X$ for the resulting independent block values, each a vector on the $d$ tags. Take a rational section from $X$ to the entire local solution. Its remaining freedom is the local solution kernel over zero blocks.

An edge acts on **each** corresponding position at its label by $T_e$, including both virtual positions at 0. This follows by commuting the scalar change of receiver basis with the tag matrix. Conversely these transported positions suffice rationally by (3). Thus there is a graph on blocks with equations $X_v=T_e X_u$. In each connected component choose a root block. Its value lies in the common fixed subspace of the products around loops in that component, and every such value works by path transport. All path matrices come from the finite list of $G$, so only finitely many fixed subspaces and transport choices arise.

### Two bounds for the hard system

At a fixed number of distinguished returns only finitely many actual boundary lattices occur. Indeed assign a basis of the fixed space to a component meeting those vertices, with zero on the other components, and use the local sections. Also take a basis for each local kernel at a distinguished vertex. These choices generate the rational boundary. Components missing the distinguished vertices and other local kernels can contribute nothing further. Only finitely many lists of projected generators occur, since there are boundedly many distinguished blocks. A common denominator realizes multiples of all the generators integrally, even through all hidden vertices. One uses only finitely many matrices for paths, bases, local sections and sections giving the witnesses of (3) from admissible endpoint pairs. Clear denominators **after** forming the path products. The actual lattice lies between each such integral span and its saturation, a finite-index interval.

There is also a uniform loss for correcting the whole system at $p$. We detail the argument since (3) can have nonprimitive integral image. A fixed rational linear map costs at most the maximum of zero and the negative valuations of its nonzero entries. Every finite menu below takes the maximum of the indicated costs, using zero for an empty list. Add costs for consecutive applications. Costs therefore vanish off finitely many primes.

1. Lift representatives of a solution at depth $H$ to $\mathbf Z_p$. Solve each hard local system exactly by Smith form, losing at most the largest valuation of a nonzero local Smith entry. Before this correction the endpoint errors $v-T_eu$ in raw coordinates had precision at least $H$ minus a fixed cost. Indeed these rows vanish on the rational kernel of (3), so are fixed rational combinations of its equations. After correction they still have precision $H-O_p(1)$, also in block coordinates. Here and below $O_p(1)$ denotes a bounded digit loss computed from fixed choices, independent of network size.
2. Transport the value of a root block along paths. The accumulated errors are sums of single-edge errors multiplied by **path** matrices, so lose only the maximum cost of one path matrix by the ultrametric inequality. Every loop therefore fixes the root to this precision. Replace it by its average under the finite loop group of the block component. This costs at most $\max_{1\le j\le|\Gamma|}v_p(j)$ more digits. Transport exactly from this corrected value. Apply local sections to the **changes** of block values.
3. The new endpoint pairs lie on the exact rational graphs. For (3) the residual of the old $w$ now lies in the image of $C_e$ and still has precision $H-O_p(1)$. Subtract a lift by a fixed rational right inverse on that image. All changes are integral when $H$ exceeds the sum of losses.
4. In the presence of the fixed observation write the now exact boundary in basis coefficients of its actual lattice over $\mathbf Z_p$. This is possible by Smith reduction, which commutes with forming kernels and their projected images over $\mathbf Z_p$. Correct the observation equations in these coefficients and its other variables by Smith form. There are only finitely many such matrices by the first bound. Lift coefficient changes using actual integer network witnesses for the basis. This last lift loses no digits regardless of the size of the witnesses.

### Recovering the graph

Restore (2). It leaves the rational report unchanged. At $p\notin\mathcal P$ it also leaves the exact $\mathbf Z_p$ report unchanged, since every $m_j$ is a unit there. Equivalently any hard integer witness multiplied by the least common multiple of its $m_j$ now works integrally.

There are finitely many actual *hard* reports after the observation, by the boundary bound. Discard those occurring just finitely often. Under raw (4) every recurring hard report gives the required graph at every depth at every $p\notin\mathcal P$. Its $\mathbf Z_p$ extension is that full graph by compactness of the lattice image and separation by the reductions. One such prime gives a rational graph by ranks and shows that all recurring rational graphs agree. The actual integral reports of the enlarged systems on this tail thus project injectively onto finite-index input lattices. No prime outside $\mathcal P$ divides their indices. At the finitely many remaining primes raw (4) at depth one excludes all such divisors eventually. The resulting common graph is integral and agrees with every $F_p$ by (4).

For the fresh implication it suffices to prove the correction bound stated in §2. At each $p,h$, use fresh (4) at $h+D_p$ to realize every input modulo $p^h$ by an exact $p$-adic witness at the lower precision. Its report reduces from the integer lattice by Smith form. Containment in the fresh graph at $h$ gives raw (4). Outside $\mathcal P$ the bound is already proved.

## 4. Why the partition and closed-path conditions are necessary

### Partitions

If $P$ fails, use just literal sharings in one colour, $m_j=1$, and read the first tag. [Partition §§3–4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md) gives counterexamples to both conventions, including real limit zero and every local limit one. Other tags can be set to zero.

If $P^+$ fails, fix $p\in\mathcal P$. Apply the unbounded-loss construction of [partition §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md) to the finite menu of hardenings. For each $n$ there is a network with a fixed reading $u$ on boundedly many returns which is rationally zero, yet has a witness giving one fixed nonzero integer $C$ modulo $p^n$. Put $r=v_p(C)$. Replace all the newly hardened rows by (2) with $m_j=p^{K_n}$. Use 1 for the others. Since $u$ was in the rational row span, clearing denominators gives an integer $D_n>0$ with $D_n u$ in the integer row span. Choose
$$
                     K_n\ge\max(n,r+1+v_p(D_n)).
$$
Thus every integer witness has $u\in p^{r+1}\mathbf Z$. Observe $p^r x=u+p^{r+1}t,\ y=x$. The actual graph is the identity on $p\mathbf Z$, using all-zero network witnesses for the reverse inclusion. Freshly the scaled witness for $C$ supplies the full identity at $p$ through depth $n$ since $C/p^r$ is a unit. Elsewhere use $t=x/p$. The real graph is always the identity.

### From an infinite group to a single loop

If $G$ fails, its collision test supplies a closed word $T$ of infinite order. We may repeat this word a chosen number $n$ of times. This freedom to use a subsequence is essential when comparing with the all-stages result of [repeated words §§1,7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/when-repeated-word-equations-recover-an-integral-graph.md).

Use a chain of zero-return vertices following the letters at their actual labels, and a second such chain in parallel. At the start and finish attach an unrestricted vertex reading label 1 from the first chain and 0 from the second by literal sharing. Its return reads
$$
                        z=x_1=126(g-g')
$$
in terms of the two terminal gauges. Use this expression also at intermediate word boundaries for the proof. Rationally $z_{j+1}=Tz_j$. Indeed at label 0 the gauge is read with weight 7 and at every other label with nonzero weight $w_i$. This explains why no label restriction was put on composable colour paths.

Two uniform estimates retain the actual equations.

* For a fresh witness choose integral $p$-adic lifts of the two gauges at each vertex by (1). The endpoint readings agree modulo $p^h$ with the displayed expressions. At every word step,
  $$
         z_{j+1}=Tz_j+e_j,\qquad \|e_j\|_p\le C_p p^{-h}.
  $$
  Apply the stable mark to the endpoint errors in §3. It extends integrally to the raw coordinates by saturation. Divide by the fixed nonzero weight only in $\mathbf Q_p$ and compose through the fixed word. Thus $C_p=1$ suffices off a finite set. No nonunit is canceled in $E_h$.
* Conversely a rational or $p$-adic exact orbit can use $g=z/126,\ g'=0$, filling intermediate letters and using the chosen terminal readers. At the two measurement vertices use the prescribed raw readers and zero elsewhere. The fixed rational sections for (3) fill each letter. The cost from the orbit to all variables is bounded at each prime and zero off finitely many. It is paid only once on any bounded family of exact orbits.

### Fixed feedback

Choose strictly increasing $n=n_k$ divisible by $k!$ so that every complex eigenvalue of $T$ of modulus one has $\lambda^{n_k}\to1$. For each $k$, simultaneous returns arbitrarily close to one follow by the pigeonhole principle on a finite subdivision of the torus for the powers of the tuple $(\lambda^{k!})_\lambda$. To ensure growth one may use powers of a further common multiple greater than $n_{k-1}$. At every fixed finite place the unit eigenvalues tend to one under these powers as well, by the finite unit groups modulo each depth in a splitting field.

With a fixed integral matrix $B$, vector $u$ and positive integers $D,C$ use
$$
      z_0+B(z_n-z_0)=D x u,\qquad
      R_n=(I+B(T^n-I))^{-1}.                                   \tag{7}
$$
Use a fixed integral linear reading of the initial values times $C$ as $y$. First take $B=2I$. For all sufficiently large selected $n$ the inverse exists, since expanding eigenvalues escape, contracting ones approach zero and the remaining powers approach one at the complex place.

At each fixed $p$ the matrices $T^j R_n$ for $0\le j\le n$ are uniformly bounded on a tail. To check this, split into generalized eigenspaces over a finite extension.

* Contracting powers are bounded and $R_n\to-I$ there.
* Unit powers are bounded and $T^n\to I$ there. In a Jordan block the positive-degree binomial coefficients $\binom n i$ for fixed $i>0$ tend to zero $p$-adically.
* On expanding blocks use $T^{j-n}(2I-T^{-n})^{-1}$. Inverse powers contract, and the second factor tends to $\frac12 I$, including at two.

At every prime with $T\in{\rm GL}_d(\mathbf Z_p)$ the bound one works on a tail by $T^n\to I$. Choose $D$ once so that the exact orbit $D x T^j R_nu$ and all its witnesses are integral at each $p$ for all $x\in\mathbf Z_p$ on the corresponding tail. Only finitely many primes require a factor. For a fresh solution the discrepancy in $z_0$ from this formula is a sum of endpoint errors multiplied by $R_n$ and step errors multiplied by $-R_n B T^{n-1-j}$. The same bounds apply since $B=2I$. The ultrametric inequality allows a single integer $C$ to kill the output discrepancy modulo $p^h$ for all $h$ on those tails. Thus both conventions give the same full reduction of the rational slope. Full raw input follows from the exact $\mathbf Z_p$ witnesses and Smith form.

Take $d$ independent pairs of chains with $u$ the successive basis vectors and sum the corresponding diagonal readings. The slope is $CD\,\operatorname{tr} R_n$. At each place its limit is
$$
                   CD\,(d_{=}-d_{<}),
$$
where the counts use absolute value one and less than one, with multiplicity. At all good finite primes it is $CDd$. If some eigenvalue has nonunit absolute value anywhere, the limit there differs. This rules out one eventual integral graph, and the finite limits give (4).

If all eigenvalues are units everywhere, the characteristic polynomials of all positive powers have integer coefficients by finite integrality and bounded coefficients by the complex absolute values. Only finitely many occur, so each eigenvalue is a root of unity. Replace the word by a nonidentity unipotent power $T=I+N$. Choose a primitive integral $u$ with $N^2u=0$, $w=Nu\ne0$ by taking a length-two segment at the bottom of a nilpotent chain and scaling. Choose integral functionals $\alpha,\lambda$ with $\alpha(w)>0$, $\lambda(u)=1$. Take $B=u\alpha$. Now
$$
            R_nu=\frac{u}{1+n\alpha(w)},\qquad y=C\lambda(z_0).
$$
Indeed the rank-one update has determinant $1+n\alpha(w)$. At each $p$ all $T^j$ for $j\ge0$ are bounded by the finite binomial expansion, and $R_n\to I$. This bounds $R_n B T^{n-1-j}$ directly, without commutation. Use the same choice procedure for $D,C$ on $n=k!$. The slope $CD/(1+n\alpha(w))$ tends to zero over the reals and $CD$ at every prime. This completes the necessity of $G$ in both conventions.

## 5. Reducing arbitrary depths to differences

Assume $P^+,G$ and fix $p\in\mathcal P$. Write $k_j=v_p(m_j)$. Start at depth $H$ and apply §3 to the hard equations, all edges and the fixed observation. All old variables now solve those equations exactly, and
$$
                     \ell_j\in p^{\min(k_j,h)}\mathbf Z_p^d,\qquad
                     h=H-O_p(1).                               \tag{8}
$$
We work with these corrected values. All rational choices of coordinates and their inverses below come from finite lists independent of the depths.

### Eliminate private directions first

In the scalar local solution space restrict the $\ell_j$ to the kernel over zero block values $X$. In a fixed basis of the span of those restricted forms choose a basis $J$ from the rows maximizing
$$
                    p^{\sum_{i\in J} k_i}\,|\det J|_p .          \tag{9}
$$
Use the empty basis in rank zero. Use $Y_i=\ell_i$, $i\in J$, as independent coordinates in addition to $X$, completing with other private coordinates. This is possible since $J$ is independent on the kernel. For $j\notin J$ write
$$
                \ell_j=\sum_{i\in J} c_{ji}Y_i+D_j(X).
$$
One basis exchange in (9) gives $v_p(c_{ji})\ge k_j-k_i$ whenever $c_{ji}\ne0$. The coefficients themselves come from a finite list.

The kernel of $D_j$ on block values is precisely the projection of the hardening $J\cup\{j\}$, since we can first set all $Y_i=0$ at arbitrary $X$. That projection is a coarsening of the original partition. Thus $D_j=0$ or
$$
                            D_j=\lambda_j(X_u-X_v)              \tag{10}
$$
for a fixed nonzero rational coefficient and two distinct blocks. Indeed a single new independent equation merges only two blocks. The extra radical positions and $b$ remain free. This use of **all** hardenings avoids assuming that a rational projection after separately imposing each row commutes with imposing them together.

Apply this change on all $d$ tags. Exact solvability of (2) on the old variables is equivalent to
$$
       Y_i\in p^{k_i}\mathbf Z_p^d,\qquad
       X_u-X_v\in p^{\,k_j-v_p(\lambda_j)}\mathbf Z_p^d         \tag{11}
$$
for the indicated rows. The exchange inequality gives both directions once the selected coordinates satisfy their conditions. The current values satisfy the same conditions with the exponents truncated at $h-O_p(1)$. In fact a term with $k_i\le h$ already contributes at precision $k_j$. The other terms have precision at least $h$ minus the maximum denominator cost of the coefficients. Account also for the maximum absolute valuation of the nonzero $\lambda_j$. Negative exponents are allowed in these rational coordinates.

### When no comparison is exposed

If $E$ fails and there is a proper change, every (10) is proportional to $c$. Across all original types with $c$ free, at most one of the two virtual positions is ever tied to a nonzero label. Call that position $L$, choosing either if necessary. Use $L,c$ at 0 in place of $L,R$. At a type forcing $c=0$ keep the corresponding zero constraint. The coordinate $c$ is now independent from all other positions wherever free. It is transported exactly on 0-edges and subjected only to unary depth conditions, apart from the fixed observation. If there is no proper change all $D_j$ vanish and no such replacement is needed.

Collapse each exact block component to its transported root value as in §3, using zero for a $c$ component meeting a forced zero. For $Y_i$ there is simply one independent vector. The fixed observation involves only boundedly many of these parameters, together with boundedly many local private coordinates and its own variables. Treat this part as one system and every remaining component or unary vector separately. The parameter spaces and exact observation equations come from finite lists. The unary conditions transported to a root are scalar divisibilities in a finite list of rows, since all path matrices are in a finite list. For repeats of a row keep the largest exponent.

On each resulting solution space use (9) again, now on the scalar rows restricted to that space and with their current exponents. The selected forms are independent. Set those with exponent above the common truncation to zero, keeping the others unchanged. A fixed section on the selected forms makes the changes with bounded loss, and the exchange inequality gives every remaining condition. This proves the required bound in this case.

### When comparisons can occur

For each colour fix a path to its component root and use its matrix to move every $X,Y$ there. In a common root space the remaining equations consist of

* exact transports $x_v=g x_u$, $g\in\Gamma$,
* differences $x_v-x_u\in p^k M_i$, using a fixed zero node for unary conditions,
* one of finitely many rational homogeneous linear systems at a bounded number of nodes, called pins, and a bounded number of other variables.

Here lower-case $x_v$ denotes a block or selected private vector, distinct from the external input $x$. The last system includes any fixed zero nodes, the observation, all private coordinates it uses and the external variables. Its size is bounded since the distinguished vertices are bounded in number. The first and last systems hold exactly, and the differences lie in
$$
                              p^k M_i+p^F\Lambda,\qquad F=H-O_p(1).          \tag{12}
$$
Indeed truncation at $F$ implies this inclusion. We next correct (12), preserving the other equations.

In either case, after correction recover the old variables by the local linear parametrizations and adjust the original witnesses of (3) by the right inverses of §3. Their old equations were exact, so only the small endpoint changes need lifting. Take $H$ larger than the total loss so that the resulting old variables stay integral. The new slacks then exist by (11). This last step places no proximity requirement on those slacks.

## 6. Why a single rounding map is exact

### Sufficiency with arbitrary fixed pins

Assume $R_p$. In each root space take one such map and depth $h$, using $h_*$ for the maximum depth. We may regard $r$ as a map on $\Lambda$ constant modulo $p^h\Lambda$ in its input.

At level $n$ record all triples of pins and group elements in the same root space for which
$$
                  x_v-g x_u\in p^n\Lambda.
$$
Include a pin paired with itself. These finite sets decrease with $n$ and have size at most $J=q^2\max|\Gamma|$ for $q$ pins altogether. There is a uniform nonnegative cost $B$ for making any one set of triples exact on the solution space of the pin equations. Indeed apply a right inverse on the image of the triple-difference map restricted to that solution space. Only finitely many matrices occur. Measure root vectors in lattice bases of $\Lambda$ and the other variables in fixed bases.

Take $J+1$ successive intervals of length $h_*+B$, ending at $F$. At least one interval $[n,n+h_*+B]$ has the same triple set at both ends. Thus $n\ge F-(J+1)(h_*+B)$. Correct all its triples exactly, changing the pins and other variables by multiples of $p^{n+h_*}$ in those bases. Retain these as targets. Use the **original** node values in the rounding below.

In each root space consider the occupied cells modulo $p^n\Lambda$ and their translates by $\Gamma$. Choose centres $z$ equivariantly on each orbit of cells.

* If a cell contains a pin or a group translate of one, use its corresponding corrected target or translate. All choices agree by the triples, including the stabilizer conditions.
* Otherwise average a representative over the stabilizer of the cell and transport it to the other cells of the orbit. This fixes the centre under the stabilizer. Every point of the cell differs from the centre by an element of $p^{n-a}\Lambda$, since the stabilizer order divides $|\Gamma|$.

For a value $u$ in that cell use
$$
                      \widetilde u=z+p^{n-a}r((u-z)/p^{n-a}).
$$
This commutes with the group and hits all prescribed targets since $r(0)=0$. Its change lies in $p^{n-a+s}\Lambda\subseteq p^{n+b}\Lambda$. For $k<n$ in (12) the condition already holds exactly and is preserved, since $F\ge n+h_*$ and we may take $h_*\ge b$ in every component. For $k\ge n$ the endpoints lie in the same cell. Their normalized difference lies in
$$
                  p^{k-n+a} M_i+p^{F-n+a}\Lambda .
$$
Use (6) if $k-n+a<h$. Otherwise the inputs coincide modulo $p^h\Lambda$. This gives the exact difference in either case, at a loss bounded independently of the number of cells and the exponents. Together with §5 this proves fresh sufficiency.

### Making an actual two-terminal test when $E$ holds

Work now in one colour and first with scalar tags. Use zero-return terminals with prescribed gauges. We need a fixed arrangement with two terminal values $U,V$ whose hard rational projection is the full pair and in which setting a fixed list of optional forms to zero forces $U=V$.

In case 1 of $E$, take two labels in different old blocks on $c=0$ which become equal there. Share their raw readers with the respective terminals at those labels. Force $c=0$ by sharing 0 with a zero-return copy, using the indicated terminal if 0 is one of the chosen labels and a private free terminal otherwise. The old partition supplies arbitrary values and the hardening gives equality.

In case 2 with case 1 absent, take a vertex where hardening merges $L,R$. Share its 0 with two further vertices of types exposing $L,R$ respectively at nonzero labels. Attach the respective terminals there. In the hard system the two virtual values are independent. The hardening on the first vertex makes them equal. In both constructions equal marks lift to common actual readers by the independent $b$ choice and supported radical adjustments. Equal terminal gauges can always be realized with **all** selected forms zero by giving every vertex the same chosen kernel witness and zero private variables.

Write $l$ for the vector of selected forms. On the scalar hard solution space over $\mathbf Q_p$, $U-V$ factors linearly through $l$, by the zero implication. Its image on the preimage of $\mathbf Z_p^r$ for $r$ selected forms is $p^\delta\mathbf Z_p$ for a fixed integer $\delta$. Indeed the image space of $l$ intersects the integral lattice in a full lattice there, and the induced functional is nonzero. Take one witness attaining $p^\delta$, translating both terminals so that the second is zero by the common kernel assignment. Consequently
$$
        l\in p^m\mathbf Z_p^r\ \Longrightarrow\
        U-V\in p^{m+\delta}\mathbf Z_p.                          \tag{13}
$$
Every such difference has a rational $p$-adic witness obtained by multiplying the chosen one by $p^m$ times an integral scalar, then adding the common terminal assignment. Here the other variables are initially allowed in $\mathbf Q_p$. Large $m$ and integral common gauges make the whole witness integral. Use the same arrangement on the $d$ tags independently.

### Failure of (6) with a bounded observation

Suppose $R_p$ fails in a component. Write $\Lambda=B_0\mathbf Z_p^d$ with $B_0$ rational, for example by taking $d$ columns of largest absolute determinant among the path generators of the lattice. For each $h>s$ make one zero-return vertex of root colour per $u\in\Lambda/p^h\Lambda$ with gauge $G_u$.

Choose a fixed positive integer $N$ sufficiently divisible at $p$ as detailed below, also clearing the denominators of $B_0$. Impose the following conditions internally.

1. For every $g\in\Gamma$ use its fixed closed path on zero vertices to relate $G_u$ to $G_{gu}$. The exact rational consequence is $G_{gu}=gG_u$ by (1) and the nonzero weights.
2. For each instance of the antecedent of (6), transport both terminals back along the inverse of $P_i$ to its starting colour, with fresh intermediate zero vertices. Use (13) there with all selected moduli $p^m$, where $m=v_p(N)+k-\delta$. All other optional moduli are 1. The exact consequence on integral witnesses is
   $$
                      G_u-G_v\in N p^k M_i.                     \tag{14}
   $$

For the bounded observation take $t$ ranging over the $p^{ds}$ vectors of digits $0\le t_j<p^s$, with $u_t=B_0t\bmod p^h\Lambda$. Read $126(G_{u_t}-G_0)$ by the unrestricted two-label measurement of §4. Impose
$$
           126(G_{u_t}-G_0)=126 N B_0(t x+p^s z_t),\qquad y=x,              \tag{15}
$$
with independent $z_t$. Only the return readings on the left enter the observation.

If an actual input $x$ were a $p$-adic unit, set $r(u)=(G_u-G_0)/(Nx)$. This is equivariant and satisfies (6) by (14). It takes values in $\Lambda$ and preserves congruences modulo $p^s\Lambda$. Indeed for $k=0,s$ any difference in $p^k\Lambda$ is a sum of differences in $p^k M_i$, and all intermediate residues are vertices. Now (15) gives the required agreement on representatives and hence everywhere. This contradicts failure. All multiples of $p^s$ work integrally by zero internal witnesses, so the real graph is the identity. At every prime other than $p$ the same zero choice with $z_t=-t x/p^s$ works at all depths.

At $p$ there is a fresh witness for $x=1$ at depth $h$. Lift the residues to $\Lambda$, using $B_0t$ at the distinguished representatives and zero at 0. Use $N$ times the lifts as gauges with the chosen terminal readers. Along each group path the predicted unscaled end differs from the specified lift by $p^h\Lambda$. For each (14) the two unscaled lifts differ by an element of $p^k M_i+p^h\Lambda$. Adjust one locally by an element of $p^h\Lambda$ to make this a genuine $p^k M_i$ difference. After inverse transport and scaling by $N$, use the witness just constructed for (13). Each path or arrangement uses private variables, so the local adjustments need agree with the common terminal readers only modulo $p^h$.

For clarity, choose $v_p(N)$ large enough that $N\Lambda$ and its images along every prefix of the finitely many chosen paths, including the inverse paths, give integral gauges, chosen readers and integral edge witnesses by the fixed sections of (3). Require also $v_p(N)-\delta\ge0$ and large enough to clear the denominator cost of the single witness for (13). These are finite bounds, independent of $h,k$. The same linear choices make all the scaled $p^h\Lambda$ errors vanish at depth $h$ on the terminal readers. This proves the fresh claim, including when $126$ is a nonunit. Scaling gives every input. Letting $h$ increase proves (4) without recovery, completing necessity.

## 7. A finite decision for rounding

Here is a self-contained stopping test. It can be very large. Work in the rational basis $B_0$ of §6 so that $\Lambda=\mathbf Z_p^d$. The matrices of $\Gamma$ are rational and $p$-integral in this basis. Use least significant digits first, in the alphabet $\mathcal D=\{0,\ldots,p-1\}^d$.

Equivalently ask for a locally constant function on $\Lambda$, equivariant under $\Gamma$, equal to the identity modulo $p^s$, preserving differences in every $p^k M_i$ for $k\ge0$. In fact compactness gives a common depth of constancy $h\ge s$. If the antecedent of (6) holds, change one input by $p^h\Lambda$ to apply the exact difference rule. Conversely (6) suffices, since $k\ge h$ already implies equal inputs modulo $p^h\Lambda$. The value at zero can be subtracted, since it is fixed and in $p^s\Lambda$. Every such function preserves equal prefixes since a difference in $p^k\Lambda$ splits as a sum from the $p^k M_i$.

### Finite data at a digit node

At an input prefix $u$ of length $n$, let $v$ be its output prefix. Use representatives in $[0,p^n)^d$. The tail function $f$ sends $u+p^n x$ to $v+p^n f(x)$. The subgroup $K$ stabilizing $u\bmod p^n$ also fixes $v\bmod p^n$. Equivariance on this node requires
$$
 f(gx+c_g)=g f(x)+e_g,\qquad
 c_g=(gu-u)/p^n,\quad e_g=(gv-v)/p^n\quad(g\in K).              \tag{16}
$$
The state records

* $K$ and the two lists of carries in (16),
* $n$ clipped above at $\max(s,b)$,
* the table of the first $q=\max(1,b)$ output digits on all $q$-digit inputs to $f$.

There are finitely many states. The carries are $p$-integral rationals with denominator dividing a common denominator for $\Gamma$ and ordinary absolute value bounded coordinatewise by $1+\max_g\|g\|_\infty$, using the maximum absolute row sum. Thus the carry bound is independent of depth. One can generate states from the root by the child rule below, allowing all candidate tables and discarding inconsistent choices.

Require that the table preserve equal prefixes and intertwine (16) modulo $p^q$. Require identity through the first $\min(q,\max(0,s-n))$ digits. Until depth $s$ the input and output prefixes coincide, so the two carries agree there. In the tail the desired lattice tests have exponents $j\ge -n$. For two inputs differing in their **first** digit, no $j>0$ applies. All $j\le-b$ are automatic and for $-b<j\le0$ membership is determined by $q$ digits since $p^q\Lambda\subseteq p^j M_i$. Check these implications on the table for such pairs and $j\ge-n$. Pairs with equal first digit pass to the child, with exponent $j-1$.

### Stopping and recursion

A state can stop if $n\ge s$, the table is constant and that constant residue lifts to some $z\in\Lambda$ satisfying $z=gz+e_g$ for all $g\in K$. This is a finite Smith calculation including the residue constraint. Such a constant tail works.

For an internal node, take one child per orbit of first digits under $x\mapsto gx+c_g$ modulo $p$. The output digit $w$ for a chosen input digit $t$ is known from the table. Pass to the stabilizer of $t$ in $K$, increase the clipped depth, and on this stabilizer use carries
$$
               (g t+c_g-t)/p,\qquad (g w+e_g-w)/p .
$$
Choose any child table matching the visible $q-1$ tail digits. Transport the child to the other digits of its orbit by (16), checking the assembled top table. For full child functions this is well defined because two choices of transport differ by a stabilizer element, for which the child satisfies exactly the induced equation. The affine transformations preserve equal prefixes and their linear parts permute the lattices. Before the required identity depth the two actions coincide. Thus a working child gives working children on its orbit, with the same remaining identity constraint.

Start with stopping states. Repeatedly include every state whose required representative children can be chosen among states already included. Stop when no new state is added. Accept if any root state ($K=\Gamma$, carries zero, $n=0$) is included. Induction on the round constructs a finite tree of functions for every included reachable state. The cross-child checks and the exponent shift prove the difference rules on the entire tree. Conversely any locally constant solution gives such a tree by stopping at a common depth of constancy at least $s$. Induction from its leaves puts the root in the computed set. This proves termination and both implications without an assumed depth cutoff.

### Useful positive cases

If every $M_i$ is homothetic to $\Lambda$, it suffices to preserve ordinary prefixes. At level $j\ge s$ call a cell good if it contains a point fixed by its stabilizer. Along a branch write $K_j$ for those stabilizers. If $K_j=K_{j+a}$, average a point of the deeper cell over $K_j$. The loss is at most $a$ digits, giving a fixed point of the level-$j$ cell. If $a=0$ this works at once. Otherwise the subgroup can strictly shrink at most $\lfloor\log_2|\Gamma|\rfloor$ times, so each branch meets a good cell by $s+a\lfloor\log_2|\Gamma|\rfloor$. Stop at the first one, choose a fixed representative equivariantly on each orbit, and use it throughout the cell. The map preserves every prefix since it changes no digit before stopping and is constant thereafter. This proves the automatic cases of §2.

The same proof works whenever for each $i$ there is a $j$ with $p^{j+1}\Lambda\subseteq M_i\subseteq p^j\Lambda$. Indeed inputs which stop together have equal outputs. Otherwise their first differing digit occurs before either stops and is unchanged on both. That digit and its position decide every required congruence in this case.

If $p$ does not divide $|\Gamma|$, one may omit equivariance in searching for the map and then average $g^{-1}r(g u)$ over $\Gamma$. Each summand preserves the required congruences and division by the group order is integral. In particular a common lattice basis diagonalizing all $M_i$ suffices then, by coordinate truncation. At a divisor of the group order the conclusion can fail even with such a basis (§8).

## 8. Changing depths on the marked returns

Use $n\ge1$ throughout. In finite readings write $R=E_h$ or $E_H$ at the specified depth.

### One optional row, one tag

Use $\mathcal P=\{3\}$ and add the optional form $x_1-x_4$ to an unrestricted type. Ignoring it passes $P$. Hardening it on $c=0$ gives $9t_1+7t_4=16t_0$, failing $P^+$. On the path of [partition §6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md), $n+1$ such vertices share 0 with one zero anchor. Between each consecutive pair insert a zero vertex sharing 4 with the first and 1 with the second. Use modulus $3^{2n+1}$ throughout and set the last $x_4=0$ by the observation. Write $u$ for the first $x_1$ and observe $x=u+3t,\ y=x$.

Relative to the anchor the consecutive reads are $(-98v_i,126v_i)$ for the interposed gauges. Thus at 3 the first value $u$ propagates by the factor $-9/7$ at each of $n$ steps, with the final value zero, all modulo $3^{\min(h,2n+1)}$. Supported sections independently realize the two reads at each unrestricted vertex, so this exhausts the restrictions. The actual domain is $3\mathbf Z$ and the fresh one at 3 is full exactly for $h\le2n$. Elsewhere take $t=x/3$.

### Every loop trivial, every hardening a partition

Take $p=5$ or $11$, $\mathcal P=\{p\}$, two tags and four colours, with root 0. Use
$$
 S_0=\begin{pmatrix}p^2&0\\-p&1\end{pmatrix},\qquad
 S_2=\begin{pmatrix}p^2&0\\0&1\end{pmatrix},\qquad
 S_1=S_0 J,\quad S_3=S_2 J,
$$
where $J$ swaps the two coordinates. Allow the arrows from 0 to $j$ at each label
$$
           G_0=I,\qquad G_j=p^2 S_j S_0^{-1}\quad (1\le j\le3)
$$
as literal integral graphs, with their opposite relations and within-colour identities. Each graph is split by projection to the source. Every path from $i$ to $j$ has rational product $G_jG_i^{-1}$. Include both required basic types in every colour. On an additional unrestricted type allow the two optional forms
$$
      U=w_4 x_1,\qquad U-V,\qquad V=w_1 x_4,\qquad
      \omega=w_1w_4=126(-98).
$$
In (5) choose $d_1=0,d_2=1$. These forms are $\omega(t_1-t_0)$ and $\omega(t_1-t_4)$. Hence every hardening is a partition and $E$ holds.

Take $n+1$ zero vertices at the root with two-component gauges $g_0,\ldots,g_n$, using $g_n$ as anchor. For $0\le i<n$ use two unrestricted test vertices.

* At colour $j=i\bmod2$ receive 0 from $g_n$ and 1 from $g_i$ via $G_j$. Impose the divisibility on $U$.
* At colour $j=2+(i\bmod2)$ receive those same labels via $G_j$ and also 4 from $g_{i+1}$. Impose the divisibility on $U-V$.

In each test use the single modulus $p^{\,i+2+2[ j\ne0 ]}$ and 1 for the other row. The indicated results are $\omega G_j(g_i-g_n)$ and $\omega G_j(g_i-g_{i+1})$, respectively. These identities are exact on the raw graphs, with converse by chosen terminal readers. On the first test at $i=0$ observe
$$
                         p^2 x=(U_0)_1+p^3 t,\qquad y=x,       \tag{17}
$$
where the subscript 1 after parentheses is the first tag.

For integer solutions, or integral representatives of gauges from a fresh solution at $h\ge n+3$, set $u_i=S_0^{-1}(g_i-g_n)$, $u_n=0$. All displayed moduli are now visible. Working over $\mathbf Q_p$ with the divisibilities and using that $\omega$ is a unit gives, with $\epsilon=i\bmod2$,
$$
       S_\epsilon u_i,\quad S_{2+\epsilon}(u_i-u_{i+1})
                 \quad\in p^{i+2}\mathbf Z_p^2 .
$$
The first says that in the order given by $J^\epsilon$ the coordinates of $u_i$ are
$$
                         p^i(s_i,\ p s_i+p^2 r_i),\qquad s_i,r_i\in\mathbf Z_p .
$$
Comparing the second coordinate in that same order in the difference condition gives $s_i\equiv s_{i+1}\pmod p$, ending at $s_n=0$. Now $(U_0)_1=\omega p^2 s_0$ and (17) forces $p\mid x$. All multiples of $p$ work with zero gauges.

For $h\le n+2$ take $g_n=0$, $g_i=S_0u_i$ with $J^\epsilon u_i=p^i(s,ps)$ for $i<n$, and $\omega s\equiv x\bmod p^h$. The first tests hold. For every nonterminal difference the second coordinate cancels and the first has the required divisibility. In the last difference the second coordinate has the factor $p^n$ before the factor $p^2$ of the arrow, so it vanishes at the tested depth. Equation (17) works with $t=0$. Thus the full identity occurs freshly through precisely $n+2$ digits. At every other prime take zero gauges and $t=x/p$. This separates the rounding condition from the other two tests even with primitive graph presentations and stationary rational graph.

### Why equivariance matters even with a common diagonal basis

There is a second obstruction with **one colour**, two tags and $\mathcal P=\{2\}$. Use just $x_1$ as an optional form on an unrestricted type, so $P^+$ passes and $E$ holds. At label 0 use
$$
 T=\frac13\begin{pmatrix}-5&16\\-1&5\end{pmatrix},\qquad
 W=\begin{pmatrix}0&4\\1/4&0\end{pmatrix},\qquad -I .
$$
Impose $3v=(3T)u$, respectively $v_1=4u_2,\ u_1=4v_2$, and $v=-u$. The two involutions anticommute, so their group has order eight and contains $-I$. In coordinates changed by $S=\operatorname{diag}(1,4)$, $W$ swaps the axes and $T$ becomes
$$
                Z=\tfrac13\begin{pmatrix}-5&4\\-4&5\end{pmatrix}.
$$
The orbit of $S\mathbf Z_2^2$ consists of just $M_0=\mathbf Z_2\oplus4\mathbf Z_2$ and $M_1=4\mathbf Z_2\oplus\mathbf Z_2$, since $Z$ preserves both. Coordinate truncation preserves all their congruences.

No equivariant locally constant rounding agrees even modulo two. Indeed consider $v_i=2^i J^i(1,2)^{\mathsf T}$ with $J$ the swap. These points are fixed alternately by $Z$ and $-Z$. Hence the rounded values lie on the indicated lines. Starting with an odd multiplier at $v_0$, a rounded value $2^i a_i J^i(1,2)^{\mathsf T}$ with $a_i$ odd forces the analogous form at $i+1$ since the difference lies in $2^i M_{i\bmod 2}$, fixing the second coordinate in that order modulo $2^{i+2}$. This prevents the rounded values from becoming zero as $v_i\to0$.

Here is the direct reading before the change by $S$. Use $n+1$ zero vertices of gauges $g_i$, $0\le i\le n$. At label 0 impose the $T$ loop on each and also the $-I$ loop at the last. A loop may use a duplicate linked by literal sharing. At two the weight 7 is a unit, so the loops give
$$
                   g_i=(2s_i,s_i)^{\mathsf T},\qquad 2s_n=0 .
$$
For $i<n$ use a $W$ edge from $g_{i+1}$ to a new zero vertex with gauge $h_i$. On an unrestricted vertex take 1 from $g_i$ and 0 from $h_i$ by literal sharing. Impose
$$
           x_1=126(g_i-h_i)\in 2^{i+2}R^2 .
$$
Use a further unrestricted measurement with 1 from $g_0$ and 0 from $g_n$ to impose $2x=126(s_0-s_n)+4t,\ y=x$ by the second tag. The displayed gauge equations suffice, by the chosen terminal readers.

At depth $H\ge n+2$, $2s_{i+1}=4(h_i)_2$ modulo $2^H$. The optional form gives $(h_i)_2\equiv s_i\bmod 2^{i+1}$. Therefore
$$
       s_{i+1}\equiv2s_i\bmod 2^{i+2},\qquad
       0\equiv s_n\equiv 2^n s_0\bmod 2^{n+1}.
$$
The input must be even, and all such inputs work with zero gauges. This holds integrally as well. At depth $H\le n+1$ take $s_i=2^i s$ and $h_i=(8s_i,s_i)^{\mathsf T}$. The optional form has first component $-6\cdot126s_i$ and second component zero. The final loop holds at that depth, and $63(1-2^n)$ is odd, giving every input for $n\ge1$. Elsewhere use zero gauges and $t=x/2$. The full fresh identity survives through precisely $n+1$ digits.

The extra digit in the modulus matters. With $2^{i+1}$ instead, take $s_0=1$, all other gauges zero except $g_0=(2,1)^{\mathsf T}$. This works integrally and gives an odd input. Thus that weaker construction would give no obstruction.

### Why fix the prime support?

With a single tag and literal sharing, require just $x_1=m t$ on an unrestricted vertex and observe $x=x_1,\ y=x$. The form hardens to $t_1=t_0$, a partition with $d_1=0$. Take $m$ through distinct primes. The actual domain is $m\mathbf Z$ by the supported unit reading. Both conventions give the full identity eventually at each fixed prime power. Thus allowing the prime support itself to escape invalidates even the raw implication.

## 9. Verification and boundaries

Use the accompanying [exact checker](check-receiver-coordinates-and-depths.py) from the repository root with assertions enabled.

```sh
python3 -I -B research/foundations-rebuild/check-receiver-coordinates-and-depths.py
```

The only dependency is the Python standard library. The recorded run used CPython 3.12.16.

* The solver intersects integer kernels by unimodular column operations. A separate modular elimination retains the annihilator of each nonunit pivot. For all $2$ by $2$ matrices with entries from $-2$ to $2$ it compares the modular answer to exhaustive enumeration modulo $2,4,8,9,5$ and checks the integer kernel rank and primitivity in rank one.
* Five generator lists at $3,7,11$ check group enumeration or a nonidentity collision and two valuation jumps. Three feedback calculations use $3v=2u$, the product of two integral involutions giving a shear, and the relation $(P^\top z,Pz)$ of [repeated words §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/foundations-rebuild/when-repeated-word-equations-recover-an-integral-graph.md), with $P=\left(\begin{smallmatrix}2&-1\\1&2\end{smallmatrix}\right)$. At the signal level the predicted slopes are $3^n/(2^{n+1}-3^n)$, $1/(1+n)$ and $2(a^2-3b^2)/(a^2+9b^2)$ with $a+bi=(2+i)^n$. Test integer lines for $1\le n\le12$, and fresh graphs at displayed **unit denominators** at $2,3,5,7,11$ and depths $1,2,4$. Test the three formula residues additionally at those primes and $1\le h\le7$, $n=12!\,p^h$.
* Five weighted differences on two private and three visible coordinates exercise (9) at $2,3,5$, with each exponent from 0 through 3. Section 8 uses lengths $1$ through $16$ at 3 and $1$ through $10$ at 5 and 11, testing every depth through $2n+3$ and $n+5$ respectively. Controls for the four colours use $2,3,7$ away from the chosen prime or replace arrows by identities. The additional dyadic calculation uses $1\le n\le16$ through depth $n+4$, tests $3,5,7$ at depth three and includes the failed lower modulus as an integral control.
* A small implementation of §7 takes trivial group, $p=2$ and lattices $\{u:S_j u\in4\mathbf Z_2^2\}$ from §8. Their sum in each tested family is $\mathbf Z_2^2$. Since $b=2$, each parent needs only the possible first-digit maps of each child to check cross-child differences at relative exponents $-1,0$. Start from the four constants. After the first two prescribed digits the test is whether the identity first-digit map is reached. The full four-lattice family fails, each three-lattice subfamily passes. This is a separate lattice control at two, without any cancellation of $\omega$ on the carrier.
* For the two-dimensional integral action of $S_3$ test the good-cell construction on every residue through the stated stopping bound at $2,3,5$. A separate check on weighted cycles with two observed equations compares the image from five extra digits with the actual image by indices of both groups and their sum. It uses $2\le n\le9$, $p=2,3,5$ and depths $1,2,4,6$. Five digits is a test parameter only.

```text
small systems 3125
finite enumerations 9 infinite witnesses 6
loop reports 36 full reductions 480 tail residues 105
weighted basis choices 3072
one optional row 16 depths 320
four charts 20 moving depths 210 controls 100
dyadic chains 16 depths 200 controls 64
digit maps (0, 1, 2, 3) [4] False
digit maps (0, 1, 2) [4, 8, 16] True
digit maps (0, 1, 3) [4, 8, 16] True
digit maps (0, 2, 3) [4, 8, 16] True
digit maps (1, 2, 3) [4, 8, 16] True
digit maps (2, 3) [4, 16] True
equivariant S3 rounding inputs 818
pinned comparisons at loss five 96
```

These checks begin with the cited marked identities. They do not reconstruct the native matrices, implement the general decision procedure, or verify the infinite quantifiers. Independent mathematical review, a manuscript build and a Lean kernel check remain unperformed.

For the [typed comparison record](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d501bb784cb5e7bae7558ad3ce51b5cb048677d1/research/benchmarks/marked-comparison-atlas.md), the source and target are the indicated marked reader presentations, with zero old probes, actual integral images, full fresh equations and real extension of the same rational report. No Frobenius comparison, metric transport for arbitrary tag matrices, tensor price or determinant inequality follows. The next question is whether a proposed larger diagram admits the factorization in §1, particularly a common scalar type on the tags and independent private witnesses. The theorem does not decide recovery for arbitrary relations on several different receiver labels at once.

## Integration note

Contribution by **@artuskg**, with the original AI-assistance disclosure above; [PR #77](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/77), reviewed at `afe9153711d28ef11f4b689efdd8b29d3175be6c`. The accompanying finite controls replayed successfully; this is not a Lean verification or an unrestricted comparison theorem.
Before applying §6 to the coordinates of §5, multiply node values and pins by a common \(p^C\) to put them in the integral lattice. The fixed finite coordinate and path menus bound \(C\). Shift the difference exponents and the requested precision by \(C\), and divide the correction by \(p^C\) at the end. Exact homogeneous transports are unchanged, and the extra precision loss is uniform.
