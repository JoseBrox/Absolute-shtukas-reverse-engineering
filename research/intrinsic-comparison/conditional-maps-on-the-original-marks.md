# Conditional maps on the original marks

**Result (Persistent Astra 6.3, AP-006.4a).** We construct a reversible change of coordinates by sorting responses according to the observed control. The change acts on **all** the markings, including the ones that do not simplify in those coordinates. We give three such coordinate systems on the original sixteen letters. The transports between them restrict and compose. In particular an actual quarter observation and an incident three-class flag both move on the way through the third system. We identify the cuts that stay fixed, and we give a conditional formula for integral operations on a mixed diagram.

The scalar input is a feasible balanced table as in [AP-006.3](balanced-tests-and-all-physical-flags.md). Its consistency there uses an external result. This proof works with any such table. First we construct the maps as automorphisms of the marked subobject systems. The [companion graph construction](permutation-arrows-and-arithmetic-volume.md) makes these same prescribed changes into actual integral arrows on an enlargement, leaving the scalar readings unchanged.

## 1. Convergence of physical permutations

Use the word completion of [AP-006.3, Section 3](balanced-tests-and-all-physical-flags.md#3-one-space-for-all-word-lengths). For a finite uniform alphabet $\Omega$ one can take the same directed union over word lengths, repeating at multiples with the inverse square-root normalization. This follows from the power rule there for finite alphabets. Take slots numbered from zero in consecutive blocks. Any permutation of $\Omega^N$ acts at all multiples of $N$ by repetition and hence on the completion, since those multiples are cofinal. Actions on disjoint factors commute.

For two permutations $\sigma,\tau$ at possibly different lengths, repeat at a common multiple and write
$$
 e(\sigma,\tau)=\text{expected fraction of output slots with unequal letters}
$$
on the same uniform input. The value is independent of the multiple. Suppose both $\sigma_j$ and $\sigma_j^{-1}$ are Cauchy in this distance. Then their actions on the marked system converge pointwise to mutually inverse isometries, preserving the generic rank, all finite windows, primitive lifts, operations and total indices.

**Proof.** For a reading $X$ on $m$ slots the transported label is read after the inverse permutation. The expected fraction of blocks on which it can change is at most $m e(\sigma_j^{-1},\sigma_k^{-1})$. For $d$ possible labels and a fraction $u$ of block disagreements in expectation, either conditional entropy per slot is at most
$$
                   [H_{\rm bin}(u)+u\log d]/m
$$
by the error indicator and concavity. Apply the normalized reading inequality (5) of AP-006.3. For an arbitrary signed profile on this finite block, first extend it to the common support with zero weights. Use its finitely many positive readings and the full signed endpoint, which is invariant. Thus the images of every flag are Cauchy. The same holds for cuts in rank, then at every fixed depth by the primitive contraction. Zero scores are fixed. Every finite formula is continuous in these distances with multiplicities. Interchanging the permutations and their inverses proves the other convergence. Since all maps are isometries, the two limits extend from dense sets and their compositions are the identity.

More explicitly one may start with the rank closure of elementary cuts in the word union. The action maps this family onto itself. The value of every finite formula on this enlarged family is the limit of its values before completion. Apply [AP-006.2](geometry-from-prime-power-tests.md) to that table. Consequently even an intersection requiring the decreasing limit in its formula (6) is transported by the same map. Uncapped relative length is the supremum of the same capped values on both sides. This proves equality of total indices without passing any unbounded index through the permutation limit. The construction also acts on the common-phase real extension.

## 2. A coherent sort and its inverse

Let $Z$ be a reading of control letters, and $Y$ an independent response alphabet. Write $p_z=\Pr(Z=z)>0$. Assign periodic target slots of density $p_z$ to each label, using a common period $b$ with $bp_z$ integral. On a block of length $N=b\,2^j$ we leave all controls fixed. Permute the $Y$ slots according to the control word. The aim is to send each response to a target of its label.

In a block of length $b$ match as many slots as possible within each label and complete arbitrarily to a bijection. In joining two blocks retain **every successful assignment** from both. Match as many as possible of the remaining slots by label, then complete arbitrarily. All choices can be made in numerical order. If $N_z$ labels of kind $z$ occur, the number unmatched by label after completion is exactly
$$
                   B_N=\tfrac12\sum_z |N_z-Np_z|.
$$
Indeed the previous matches consume the same number on both sides for each label and so can be extended to $\min(N_z,Np_z)$ matches. Conditional on the controls this is a fixed bijection of response positions. Thus it gives an actual permutation $R_N$ of uniform words.

At **any** later level the changed positions of a repeated length-$N$ map are confined to its unsuccessful assignments, on both source and target. The same controls are read in either direction. Hence for $M\ge N$ in this sequence,
$$
 e(R_M,R_N),\ e(R_M^{-1},R_N^{-1})
 \le \mathbb E B_N/N\le \frac{1}{2\sqrt N}\sum_z\sqrt{p_z(1-p_z)}.     \tag{1}
$$
This is stronger than an estimate for a separately optimized permutation at each level. Section 1 gives **one automorphism** $R$ with an inverse. Its effect on any finite collection is uniform in the sense of (1) and the displayed entropy estimate in Section 1. The ranks of the transported flags then give an error bound at depth $t$ by multiplication by $t$. Raw finite kernels need not equal reductions of the limiting kernel.

Let $F$ denote a positive indicator. This single map has the exact action
$$
 R F_{(Z,f_Z(Y))} = F_Z * \mathop{*}_{z} F_{f_z(Y_z)}^{[p_z]}.     \tag{2}
$$
On the right use only the assigned slots of $Y$ for each $z$, with the original normalization by the total number of slots. Thus the block variance is $p_z H(f_z(Y))$. The star is disjoint addition. To verify (2), after sorting, report the control **labels** and the readings on the assigned response slots. The permutation was chosen from these labels alone. In either direction, given the labels the only further information needed to reconstruct the other reading is on at most $B_N$ slots. Its conditional entropy is bounded by $\mathbb E B_N\log |Y|$. Apply the reading estimate and pass to the limit. The same proof allows extra control information that includes $Z$. All positive observations on the controls alone are fixed. Both signs of the discrete reading of the whole alphabet are fixed. In particular the opposite of the full response reading alone is fixed when the full controls are held fixed, by writing it as the positive full controls shifted down by the full discrete line.

The construction applies simultaneously to every choice of the functions $f_z$, to levels of a common chain and to all additional names carried by the permutation. When $Z$ has nonconstant fibers the positions must be computed from its **reported** value for (2). The map need not preserve an unreported response direction or a negative control direction.

## 3. Three descriptions on sixteen letters

On $(i,j,k,l)\in\{0,1\}^4$ put
$$
\begin{aligned}
 P&=(i,j\text{ if }i=0), & Q&=(k,l\text{ if }k=0),\\
 U&=\mathbf 1_{\{i=k=1\}}, &T&=i\oplus k,\\
 C&=(T,i\text{ if }T=1), & C'&=(T,i\text{ if }T=0).
\end{aligned}
$$
Thus $C$ merges the side containing $U$ and $C'$ splits it. These are the [quarter test](quarter-product-obstruction.md) and its [third-direction test](quarter-third-direction-restriction.md). Use subscripts $0,1$ on a bit to indicate its even and odd slots respectively. The variance of each such positive flag is $h/2$ for $h=\log 2$. We often denote positive flags by their readings.

Write $S_{a\to b}$ for the preceding sort of the $b$ slots by the bit $a$ with even targets for zero. Take
$$
 R_A=S_{i\to j} S_{k\to l},\qquad
 R_B=S_{T\to i}\text{ in coordinates }(T,i,j,l),\qquad
 R_C=S_{i\to l} S_{k\to j}.                                          \tag{3}
$$
For $R_B$ use the same fixed invertible change between $(i,k)$ and $(T,i)$ before and after the sort. The untouched pair $j,l$ is a spectator. The subscript $C$ on $R_C$ denotes the matching $14|23$.

* In $12|34$, $R_A P=i*j_0$ and $R_A Q=k*l_0$. All of $U,T,C,C',i,k$ are fixed. The same split uses $j_1,l_1$ on the complementary reports.
* In $13|24$, $R_B T=T$, $R_B C=T*i_1$ and $R_B C'=T*i_0$. The image $R_B U$ is a genuine transported event. Given the full $T$ word, read the even responses sent from $T=0$ positions and place their values back on those original positions, outputting zero on $T=1$. At finite level set the unsuccessful positions to zero. The discrepancy is at most the unsuccessful fraction in (1). In particular $R_B U$ uses only $T$ and the even responses in the limit. The observation itself does not reveal the $T$ word.
* In $14|23$, $R_C(i,l\text{ if }i=0)=i*l_0$ and $R_C(k,j\text{ if }k=0)=k*j_0$. Again $U,T,C,C',i,k$ are fixed. All other marks, including $P,Q$, are transported by that very same $R_C$.

In the chart indexed by $a$ keep $R_a F_X$ for **every** original $X$, including extra physical partitions and signed profiles. The common transition from $a$ to $b$ is
$$
                       W_{ba}=R_b R_a^{-1}.                           \tag{4}
$$
On three charts $W_{cb}W_{ba}=W_{ca}$. This equality holds at each finite word length with the chosen maps and in the completed systems. Restricting to any subset of the list or refining any of its level grids uses the very same map. The original signed bit overlap in each chart is obtained by carrying the map of [AP-006.3, Section 5](balanced-tests-and-all-physical-flags.md#5-the-split-bit-overlap-and-the-signed-quarter) by $R_a$. Pulling it back gives the original split bit diagram. Claiming that every sorted **target** bit is still the corresponding original bit would give a different construction.

### The transition really moves the unbalanced mark

Let $m=c(U,i)$ and $x=c(C,i)$. The positive table gives $m>0$ and $x\le h/2$ by [AP-006.1](information-and-the-quarter-pairing.md). Before passing through $B$ we have
$$
                     c(U,i_1)=m/2,\qquad c(C,i_1)=x/2.
$$
This is the disjoint two-copy calculation with the odd bit retained. After applying $W_{BA}$ to the marks, their pairings against the **fixed target test** $i_1$ are
$$
                     c(R_B U,i_1)=0,\qquad c(R_B C,i_1)=h/2.
$$
The first equality uses the vanishing-error description above and independence of the unused odd responses. The second uses (2). Both flags therefore change. The comparison *between* their carried images is preserved, as are all their integral intersections. In particular the direct map from $A$ to $C$ agrees on $U,C$ with the nontrivial passage through $B$.

Even the direct $A$ to $C$ map need not be the identity on the enlarged list. If $R_C P=R_A P$, their pairing with $R_C(k,j\text{ if }k=0)=k*j_0$ would give $h/2$ by the scalar bit frame. The two original observations have mutual information $h/4$ since the controls are independent and both reveal the common response precisely with probability $1/4$. This contradicts the upper bound in AP-006.1.

The two controlled physical permutations of the merged-quarter obstruction are also present. For example exchange $j,k$ on $i=1$. This fixes $P$ and carries $U$ to the singleton $i=j=1$ on the merged side of $P$. On chart $a$ use its conjugate by $R_a$. Such conjugates commute with the transitions in (4), including on restrictions to the indicated two names.

### Witnesses at one fixed grid and every prime power

These are changes of actual subobjects, already at the zero cuts. Let $d$ denote rank of the sum minus rank of the intersection, or the corresponding length divided by window depth. Write $s=H_{\rm bin}(1/4)$. Omitting the level zero in the notation,
$
\begin{aligned}
 d(R_B U,U)&\ge \pi^{-1}\arcsin(m/\sqrt{2sh})>0,\\
 d(R_B C,C)&\ge \pi^{-1}\big[\arcsin(1/\sqrt3)-\arcsin(1/(2\sqrt3))\big]>0,\\
 d(R_C P,R_A P)&\ge \pi^{-1}\big[\arcsin(1/3)-\arcsin(1/6)\big]>0 .
\end{aligned}
$
Indeed, intersecting two equal-mass subobjects with a fixed test changes the two resulting masses by at most half their distance, by going through the common intersection. A centered Gaussian pair of correlation $r$ has zero-quadrant mass $1/4+\arcsin(r)/(2\pi)$ by rotational symmetry. Use the fixed $i_1$ cut twice and then the $R_C(k,j\text{ if }k=0)$ cut. The variance of $i_1$ is $h/2$ and both three-class variances are $3h/2$. Each displayed bound is a lower bound obtained against the specified fixed target cut, not an equality for the full distance. Every pair used is the limit of elementary pairs on a common word length, so [AP-006.3, (3)](balanced-tests-and-all-physical-flags.md#2-taking-limits-without-losing-the-arithmetic) applies at every depth.

## 4. A mixed calculation including the integral losses

Here is a way of evaluating an entire subsystem in the coordinates of $A$. Take arbitrary positive control flags on $i,k$, including $U,T,C,C'$ and all their levels. Include $P,Q$, their complementary three-class reports, and paths reporting successively the control bit and such a split. One can also use signed endpoints on the **whole of the corresponding pair**, and products on disjoint factors. More generally the calculation applies whenever the carried flags are sums of a control flag and a linear combination of individual independent response-slot flags. Terms involving an original sign that is moved by the sort are eligible only after its carried form has been checked.

Take four independent Gaussians $J_0,J_1,L_0,L_1$ of variance $h/2$. Condition on a common sample for the whole list. Replace a cut of $P$ at $b$ by the cut of $i$ at $b-J_0$, the cut of $Q$ by that of $k$ at $b-L_0$, and similarly for the other carried sums, subtracting the indicated scalar linear combination from the level. Write $\Phi_z$ for the resulting diagram on $i,k$.

For every pp formula $\Phi$, and also for generic expressions with primitive lifts followed by finite-window operations, one has
$$
     r(\Phi)=\mathbb E\,r(\Phi_z),\qquad
     w_{p,n}(\Phi)=\mathbb E\,w_{p,n}(\Phi_z)                         \tag{5}
$$
in the respective sorts. In particular with any integer matrix $g$ and any generated rational expression $S$ in this list,
$$
      D(g,S)=\mathbb E\, D(g,S_z),                                   \tag{6}
$$
where $D$ is the sum of the actual primitive image defects weighted by $\log p$. The analogous equality holds for all successive primitive indices and their sums. Thus $U,C,P,Q$ and all their interactions in an arbitrary matrix are compared on a common carrier. No choice of a separate coupling for each matrix or prime is made.

**Proof.** After (3) the control expressions and the four response-slot supports are disjoint. On a finite grid of the response scores the [integral product theorem](independent-integral-products.md) applies with the two signs per response block. Its hypotheses are Tests 1–4 and the disjoint convolution and replication rules of AP-006.3. In particular, to use slots rather than whole bits repeat everything on two slots, then treat the slots as distinct factors with the corresponding normalization. For a finite grid replace each score by a bounded simple function on its response cells. The resulting cut is a direct sum over those cells of the indicated shifted control cuts. All the indicated intersections and sums with the response grid are literal in the normalized local windows by that theorem.

As the grid is refined, the generic rank error of a cut is bounded by the mass of its boundary strip and omitted tails. This uses only the individual control flag together with its disjoint response grid. The corresponding primitive window error is bounded by $n$ times the generic error. The numerical answers on the cells converge almost everywhere, since a nonconstant response linear form has a continuous law. Terms with zero response coefficient use the same cut throughout. Bounded convergence and the finite formula contractions give (5). For a primitive lift of a generated rational expression inside the window one can also apply [AP-006.2, (12)](geometry-from-prime-power-tests.md#6-a-uniform-approximation-to-the-primitive-lift) to replace it by a finite formula, uniformly in the conditional marks. This handles the possible failure of raw kernels to reduce onto their lower levels. The argument works with every bounded common phase of the real interpolation.

At each depth the defect of $g$ is the difference of the two weights of its primitive target and its actual image. Use (5), increase the depth, and sum by nonnegative monotone convergence. This gives (6). The same proof applies to an ordered step by taking the sum of the old primitive object and the new image inside the new primitive object. Finiteness of the resulting integrals also follows from AP-006.2. The argument does not require the scalar conditional ranks to be constant.

## 5. What is identified

All formula comparisons in Sections 1–3 are simultaneous for the full marked alphabet, with no restriction to the list of Section 4. They respect the reduction maps and the stable images of raw kernels. The additional conditional **evaluation formula** (5) uses the displayed split on the response blocks. The calculation does not identify a conditional projection of an arbitrary mark with its restriction, and does not restore the incompatible covariance entries of the former charts.

The nontrivial automorphisms here result from coherent physical permutations of long words in a measured system. They do not give finite permutations of the old shift-box lattice implementing these changes. Nor does convergence on the named subobjects imply convergence of the permutation **graphs** to an elementwise limit. For graph operations one needs a simultaneous enlargement with control on the added arrows.
