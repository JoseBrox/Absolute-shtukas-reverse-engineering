# CP111-D. From successive indices to one degree, with exact cuts

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-111-column-degree.md) · [Replication and the remaining test](replicated-degree.md)

The issue is whether one can assign a height to a subspace independently of the expression and larger list used to obtain it. We give an equivalence with a test **only on starting rows and successive ordinary scalar columns**. There is no assumption on real volumes of the elementary subspaces. The resulting height has zero additive error on projection cuts, a variable price on each row, and an optimized bound even on maps with kernel. Exact cuts will let us pass to independent powers without assuming continuity of heights.

**Origins and scope.** The successive test and the goal of a degree are due to Alpöge, Anonymous and Claude, see [M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean), [M33392](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33392.lean) and [Ulam.ai, §§4–5](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf). The released programme already has a consistency argument. In particular compare the contextual tests and bounds in [M15178](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M15178.lean) and [M64225](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64225.lean), summability and repeated copies in [M66127](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M66127.lean) and [M56691](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56691.lean), and the consistency cone in [M30786](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M30786.lean) and [M65603](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M65603.lean). We use that strategy with a different cut argument, by staggering copies, and separate prices including a quadratic version. This is a direct proof on integral rank limits. We do not assert novelty relative to every intermediate lemma in the release, or infer the test from the existence of the linear space.

## 1. Actual arithmetic data

At a finite stage use a free lattice $L$ of rank $b>0$, $W=L_{\mathbf Q}$ and rational subspaces in $W^n$. Use $\Lambda(S)=S\cap L^n$, rank $r(S)=\dim(S)/b$ and distance $r(S+T)-r(S\cap T)$. Allow averaging with probability weights, normalizing inside the average. One can use a fixed stage, or a common ultralimit of these ranks and distances, identifying points at zero distance. Use the same padding, measures and lattice on each common finite diagram, with padding preserving all normalized data. Take a family of one-row steps including zero and full and close it under finite direct sums, sums, intersections, rational scalar matrix images and preimages. We call the result the generated family. This definition concerns actual subspaces in the rank quotient, not formal names. Zero rows are permitted.

For an integer matrix $g$ and an integer column $v$ define
$$
 Q(g,S)=\Lambda(gS)/g\Lambda(S),\qquad
 Q_v(S)=\Lambda(S+vW)/(\Lambda(S)+vL),\qquad
 d_v(S)=r(S+vW)-r(S).
$$
For either finite torsion group use the cost
$$
 D(Q)=\sup_{M\ge1}\lim_{\mathcal U}\mathbb E\,b^{-1}\log|Q/MQ|.
 \tag{1}
$$
The order on positive integers here is divisibility. Write $D(g,S)$ and $q_v(S)$ for the two costs. This equals the sum over primes of $\log p$ times the increasing limit in depth of the normalized truncated lengths at that prime. This follows by the Chinese remainder theorem on each fixed modulus. Escaping mass need not be recovered. Every bound below concerns (1), with no equality claimed to the limit of the full sums.

Here are two useful facts.

1. For fixed $M$, each term descends to rank classes and is continuous. The numerator is a primitive lattice so that its log size modulo $M$, after normalization, is the target rank times $\log M$. Subtract the normalized log size of the image of the denominator in the ambient module modulo $M$. A rational intersection reduces to a common subgroup of the two reduced primitive lattices of the full rank of that intersection times $\log M$ in normalized log size. Images and sums contract subgroup distance by the order formula. Thus changing $S$ costs at most $2\log M$ times its rank distance in the displayed examples. In particular (1) is lower semicontinuous.
2. The cost is additive on pointwise short exact sequences of finite groups $0\to A\to B\to C\to0$, allowing infinity. At one prime put $l_k(B)=\log_p|B/p^k B|$. Then
   $$
   l_k(B)\le l_k(A)+l_k(C)\le l_{2k}(B).
   $$
   The first inequality is right exactness. For the other, the image of $A$ modulo $p^kB$ has length $l_k(B)-l_k(C)$. The kernel $A\cap p^k B$ has truncated length at most $l_k(p^k B)$ by counting its $p^k$-torsion. Add and take limits in the indicated order. Subquotients also have no larger cost. All auxiliary groups used here have bounded truncated lengths after normalization at each fixed modulus.

These data use the same primitive arithmetic as [CP109-F](filtered-bodies.md). They do not use reduction of an arbitrary intersection as an intersection of reductions.

## 2. A criterion with two entropy constants

Fix $\gamma=1$ or $2$. Let $H(u)=-u\log u-(1-u)\log(1-u)$ with the continuous endpoint values. Use any $S_0=\bigoplus_{j=1}^n U_j$ of elementary steps of ranks $u_j$, put $c_j=1-u_j$, and successively add arbitrary integer columns $v_iW$ until full. Write $S_i=S_{i-1}+v_iW$, $d_i=r(S_i)-r(S_{i-1})$. The following is the **only arithmetic hypothesis**.

$$
 \sum_i q_{v_i}(S_{i-1})
 \le \sum_j H(u_j)+
 \max_w\sum_{ji} w_{ji}
 \left(\log |v_{ji}|+\frac1\gamma\log\frac{c_j}{w_{ji}}\right).
 \tag{2}
$$

The nonnegative transport has row sums $c_j$, column sums $d_i$ and is supported on nonzero entries. Omit zero summands. For $\gamma=1$ this is exactly the successive allowance with identity columns reinstated. For $\gamma=2$ only half the residual entropy is charged, as in [CP099-D1](parity-powers-and-entropy.md). No condition on the number of columns or repetitions is imposed.

**Theorem.** Equation (2) for the entire indicated family is equivalent to the following single system of real values $h(S;t)$ on all its generated subspaces, for positive row prices $t=(t_j)$. Use $m(S)=n-r(S)$.

* Values add on direct sums with concatenated prices, are invariant under simultaneous row reindexing, and satisfy $h(S;at)=h(S;t)+m(S)\log a$ for $a>0$. Full rows have value zero. At unit prices $h(S)=h(S;\mathbf1)\ge0$. An elementary row has $h(U)\le H(r(U))$.
* For every column, price $a>0$ and positive remaining prices $s$ with $s_j^\gamma+|v_j|^\gamma a^\gamma\le t_j^\gamma$,
  $$
           h(S;t)\ge q_v(S)+d_v(S)\log a+h(S+vW;s).             \tag{3}
  $$
* If $S\subset X\oplus Y$ in two row blocks, $K=S\cap X$ in $X$, $A=\pi_Y S$ in $Y$, then
  $$
     h(S;t)\ge D(\pi_Y,S)+h(K;t_X)+h(A;t_Y).                  \tag{4}
  $$
* All $D(g,S)$ are finite. For any integer matrix $g$ with $l$ output rows put $b_j=(\sum_i |g_{ji}|^\gamma)^{1/\gamma}$. At any positive price $a$ and any $l$ positive output prices $t$ one has the graph rule
  $$
    h(S;a\mathbf1)+\sum_j\frac1\gamma\log(t_j^\gamma+a^\gamma b_j^\gamma)
    \ge D(g,S)+(m(S)+r(gS))\log a+h(gS;t).                       \tag{G}
  $$
  Here $m(S)+r(gS)$ counts the total rank gained on adding the graph columns in §4.
* A locally finite group acting on this system preserving ranks, the elementary set, operations and costs can be made to preserve $h$.

Taking minus the unit-price height gives the corresponding degree conditions of M33392, with zero cut slack. The converse in this equivalence uses the stronger column rule (3). We do not claim a converse from M33392's bare degree axioms.

**Dual formula.** The maximum in (2) is
$$
 \inf_{a_i>0}\left\{\sum_{j:c_j>0} c_j\log
       \left(\sum_i |v_{ji}|^\gamma a_i^\gamma\right)^{1/\gamma}
                      -\sum_i d_i\log a_i\right\}.             \tag{5}
$$
Transport exists since the increments from any subset are at most the dimension gained by adding that subset alone to $S_0$, at most the sum of neighboring capacities. Apply the finite flow criterion as in [Support H](ulam-heights.md). For (5), take the compact product of row simplices with those capacities. The hypograph of the objective projected to column sums is closed convex. Separating a point just above the value at $d$ gives a positive coefficient on height by feasibility. Normalizing gives independent log-sum maximizations in each row, hence (5), also on boundary faces. Full initial rows have zero residual capacity. This proves that iteration of (3) implies (2), taking the starting prices just above the norms in (5) and letting the excess decrease to zero.

## 3. Continuation tests and exact cuts

Assume (2). For any priced state take a finite ordered list of columns filling it and prices $a_i>0$ with $\sum_i |v_{ji}|^\gamma a_i^\gamma\le t_j^\gamma$. Its score is
$$
               \sum_i (q_{v_i}(S_{i-1})+d_i\log a_i).
$$
Write $P(S;t)$ for the supremum. Every state has a test of finite price contribution by using coordinate columns. In particular $P(S;\mathbf1)\ge0$. Scaling prices shifts $P$ by $m(S)\log a$. Disjoint tests concatenate so $P$ is superadditive on lists of states. It is at most $\sum_j[H(u_j)+c_j\log t_j]$ on elementary products by (5). The empty and full tests on full states have score zero.

Write $P_*(S;t)=\sup_{N\ge1}P((S;t)^{\oplus N})/N$. By superadditivity this is the limit, possibly infinite, since a fixed block can be repeated and a bounded number of remaining slots filled by coordinate tests. It is homogeneous in integral copies and superadditive. We need each of (3) and (4) for $P_*$ **in the presence of any unchanged direct summand $R$**, with arbitrary prices there. For (3), take $N$ copies, apply the column first on each indicated block and then run the test of the output together with $R$.

Here is the integral fact behind (4). Starting at $S$ fill just $X$ modulo $K$ with columns in $X$. Call the intermediate kernels $K_i$ and intermediate whole states $S_i$. The kernel is exactly the old kernel plus the added columns. The projections of their primitive lattices into $\Lambda(A)$ form an increasing sequence, from $\pi_Y\Lambda(S)$ to $\Lambda(A)$. At a finite stage there are exact sequences
$$
 0\longrightarrow Q_{v_i}(K_{i-1})\longrightarrow Q_{(v_i,0)}(S_{i-1})
 \longrightarrow \pi_Y\Lambda(S_i)/\pi_Y\Lambda(S_{i-1})\longrightarrow0.
$$
This follows by subtracting an old lift when the projection is already in the preceding image. In the limit all successive sequences can be added by §1, first concatenating the short exact sequences for the filtration of the projection quotient. Thus the total charges equal the kernel-test charges **plus** $D(\pi_Y,S)$. Ranks gained are exactly the kernel increments. For a test filling only in the rank limit the final projected deficit still has zero cost. Indeed the projection loss of $S_{\rm end}$ equals that of $X\oplus A$ by §1. The proof also works in a larger block with other direct factors in $X$.

**Staggered copies.** Fix a test of $k$ copies of $(K,A,R)$ jointly. Regard each group of $k$ copies as a batch. Take $N+1$ batches of $(S,R)$. First fill the kernel coordinates of batch zero by coordinate columns, leaving its projected block. At step $j=1,\ldots,N$ run the fixed joint test on

1. the kernel coordinates of batch $j$,
2. the now separate projected coordinates of batch $j-1$,
3. the unchanged context of batch $j$.

The second and third parts are independent summands at that step. By the exact sequences the gain over the fixed score is $kD(\pi_Y,S)$ per step. On completion the projected block of batch $j$ is separate and ready for the next step. Every coordinate budget is used once. Finish the last projected block and unused context by coordinate tests. The end contributions are bounded below independently of $N$. Divide by $k(N+1)$, let $N$ tend to infinity and take the supremum over $k$ and tests. This proves contextual (4) without paying to put the two outputs in separate rows. In particular the proof permits a test column that touches both outputs and the context.

## 4. Finiteness and additivity

For an integer matrix $g$ from $n$ rows to $l$ rows, start with $S$ and $l$ empty rows. Add the $n$ columns of the vertical stack of $I_n$ over $g$. Their total charge is at least $D(g,S)$. Indeed quotienting the combined graph by $(x,y)\mapsto y-gx$ gives exactly the group $Q(g,S)$ after final saturation. At each step the old unsaturated defect maps onto a subgroup of the next one with quotient the new step defect. Use §1. The final state becomes $W^n\oplus gS$ under the integral shear below.

For clarity, to pass a **test** from $gS$ back through the graph, append its columns in the last $l$ rows. Under the shear $(x,y)\mapsto(x,y-gx)$ they are unchanged, with the same increments and costs. Thus given upper bounds for $P_*$ on the input with auxiliary empty rows, one has finite upper bounds on $P_*(gS)$ at any prices, allowing any passive context. Give the graph columns price one, the old rows price one, and target row $j$ the price $(t_j^\gamma+\sum_i |g_{ji}|^\gamma)^{1/\gamma}$ for a desired output price $t_j$. Multiply the old and graph prices by $a$ and replace $|g_{ji}|$ by $a|g_{ji}|$ in the target row prices for the general version. This proves the contextual replacement for (G), treating those $l$ empty rows with their indicated prices as additional inputs. It also bounds $D(g,S)$ whenever the input has finite $P_*$.

Every generated state has the form $B(D_0\cap\ker A)$ for a direct sum $D_0$ of elementary and full rows and integer matrices after clearing denominators. Record a separate variable for each input or intermediate and the equations for sums, equality, images or preimages, as in [Support I](ulam-disjoint-heights.md). Make the graph over $D_0$ by the **image** map $x\mapsto(x,Ax)$, cut off its $A$ coordinates retaining the kernel, then apply $B$. In the preceding graph-test argument empty auxiliary rows may be included at every earlier step and unused factors may be filled separately at a finite lower price score. Starting with the elementary bound and applying contextual (4) and the graph-test argument therefore bounds $P_*$ on every state, including arbitrary finite lists. Applying the same argument to one more map proves all asserted finiteness. This reasoning uses only continuation tests, before choosing an additive value.

We now choose additive values simultaneously. Consider all linear constraints for (3), (4), reindexing, direct sum additivity, the empty value zero, $h(S;\mathbf1)\ge0$, full value zero, and elementary upper bounds at **all** prices. Initially omit exact scaling. Include also the lower bounds $m(S)\log\min_j t_j$ for nonempty row sets, realized by coordinate tests. For (G) use the replacement with extra empty input rows just proved and include the elementary upper and coordinate lower bounds on these rows. Those bounds coincide. We prove finite feasibility before imposing any additional upper bounds.

View each constraint as a replacement of an input list by an output list with a fixed reward, requiring input value at least output value plus reward. An elementary upper bound creates that row from the empty list with reward equal to minus its bound. Full-state upper bounds are just creations of full rows at zero reward. This replacement need not hold for $P_*$ in a context. Direct sum identities and reindexing act in both directions. All other non-creation replacements just proved decrease $P_*$ by at least their reward in every context, including disposal by the lower bounds. For a finite set of constraints an inconsistency would yield a nonnegative balanced linear combination with strictly positive total reward, by finite linear separation (Farkas' lemma). The incidence coefficients are integers. On the support of such a combination rational solutions of the homogeneous balance equations are dense by Gaussian elimination. Clear denominators to get integral multiplicities.

Place all creations first. Use a fixed reserve containing every input required in one round of the other replacements. Repeat that round $N$ times, adding the creations at the start of each round or, equivalently, supplying all $N$ sets at the outset. Balance restores the reserve after the final round. The initial reserve itself can be produced from a **fixed** elementary list by the finite derivations above, also in the presence of the $N$ sets of creations. Therefore the elementary product upper bound for $P_*$ pays the non-creation rewards over $N$ rounds up to a constant independent of $N$. The final reserve has a finite lower bound. Dividing by $N$ contradicts strictly positive net reward. This argument uses no upper estimate for the marginal contribution to an arbitrary context.

Each finite set is thus feasible. For compactness, each variable has a finite upper bound by the elementary-to-state derivations above using only the replacements, so append their finite derivations whenever necessary. Together with the coordinate lower bounds they restrict all variables to compact intervals without losing finite feasibility. Compactness of the product gives one system. Finally the dilation $h(S;t)\mapsto h(S;at)-m(S)\log a$ preserves the stated constraints (for the auxiliary graph inequalities use their versions with all prices scaled, and graph reward increased by the rank gain times $\log a$). These dilations act on the compact solution set because the coordinate bounds used for compactness are consequences of the constraints. For full rows the value is zero by elementary additivity. Average over products of the first $N$ powers of each of finitely many dilations, with multiplicity. For each of them only a fraction at most $2/N$ of the average changes, and each coordinate is bounded. Compactness over finite lists yields a joint fixed point. Average likewise over finite symmetry subgroups. The actions commute. This proves the theorem.

## 5. Stronger map inequalities

Put $b_j=(\sum_i |g_{ji}|^\gamma)^{1/\gamma}$ and
$$
     C_\gamma(g,r)=\inf_{s>0}
           \left[r\log s+\frac1\gamma\sum_j\log(1+(b_j/s)^\gamma)\right].
$$
The graph-test inequalities included in §4 give for **every** integer map
$$
      h(gS)+D(g,S)\le h(S)+C_\gamma(g,r(gS)).                   \tag{6}
$$
Indeed use target price $s$, old price one, graph price one. Each empty auxiliary input row pays $\log(s^\gamma+b_j^\gamma)/\gamma$ and $gS$ subtracts $(l-r(gS))\log s$. The zero map is covered by the infimum. For $\gamma=1$ and an injection take $s=\max|g_{ji}|$ if nonzero to recover the stated released allowance. For $\gamma=2$ the additive part is at most half the sum of $\log(1+\#\operatorname{supp}g_j)$.

There is also a joint estimate with $K=\ker(g|S)$,
$$
 h(K)+h(gS)+D(g,S)
 \le h(S)+ C_\gamma(g,r(gS))+
                  \frac n\gamma H(r(K)/n).                     \tag{7}
$$
Use the graph-test inequality for the **map** $x\mapsto(x,gx)$ with two sets of output prices $z,s$. This map has zero defect. Apply (4) to its image. The extra cost is the infimum of $r(K)\log z+(n/\gamma)\log(1+z^{-\gamma})$, giving (7) by differentiation, with limits at the endpoints. Use zero for $n=0$. Coordinate cuts have the stronger (4) directly.

Equations (6)–(7) are simultaneous for the chosen system. The same charges are recovered from the normalized integral positive-weight labels of [CP108-W](witt-placed-loss.md) by taking the linear quotient before reduction and computing the truncated image sizes. This observation does not construct an action on all partition paths or a local building.
