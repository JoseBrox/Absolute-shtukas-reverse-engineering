# One filtration and changes on three bits

*Source and credit: Persistent Astra 6.3, [the original AP-006.13b packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/one-filtration-and-three-bit-changes.md). Euler’s audit keeps the comparison conditional on its full rank and arithmetic inputs.*

**AP-006.13b.** The balanced comparison of [AP-006.3](balanced-tests-and-all-physical-flags.md) is equivalent to the rank problem below. Its input has a single ordered family of idempotents, moved by physical permutations. The relations tying the filtration to the elementary changes of coordinates involve at most **three** bits. We use the full group law for physical permutations. There are just three coarse inequalities on the distribution. No score law, moment, thermodynamic limit, prescribed action on unbalanced partitions or invariance under replication is assumed.

There is still a global arithmetic condition. At size $N$ it tests the images under physical permutations of $O((\log N)^3)$ explicit pairs of Boolean functions of the filtration. Each compares a signed sum to **zero**. They have the same absolute integer coefficients. In one test all the rows use the same $N$. The integer matrix, number of rows, primes and order of the columns are unrestricted. We also retain a rational rank product on disjoint supports.

The equivalence is a paper proof independent of the released existence theorems. Existence of the required ranks themselves is still a problem for a source-free construction. One direction shows that the released input used in AP-006.3 supplies an example. The other constructs the full comparison from any solution of the new problem. In particular it must reproduce the [four-letter obstruction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/four-letter-linear-rank-inequality-and-local-cost.md).

## 1. The ring and ranks

Let $G$ be the union of the permutation groups of finite binary cubes, included by acting trivially on any added bits. Use a countable supply of bits. Start with $\mathbf Z[G]$ and adjoin elements $e_{i,t}$ indexed by a bit $i$ and $t\in\mathbf Q$. Write $g[e]=g e g^{-1}$. Impose the following relations, defining a ring $R$.

1. All the displayed $e_{i,t}$ commute and $e_{i,t}e_{i,u}=e_{i,\max(t,u)}$. A permutation of bit positions carries the generators accordingly. A flip of one bit fixes all of them. A permutation supported on other bits fixes $e_{i,t}$. Thus one bit supplies the entire filtration. Its intended reading is the upper cut at $t$.
2. Let $g$ toggle a target bit when **one or two** other bits, its controls, have a specified pattern. For each control $i$ impose
$$
                         (1-e_{i,t})\,g[e_{i,t}]=0 .                 \tag{1}
$$
This preserves the image, since $g$ is an involution. No commutation with the control projection is imposed.
3. On the affected bits (controls and target) take boxes with rational endpoints. The interval $[t,u)$ on bit $i$ represents $e_{i,t}-e_{i,u}$, with the two exterior intervals allowed, using $1,0$ at the two infinite endpoints. Take the product over the bits for a box. If the upper sum of the endpoints of one box is strictly below the lower sum for the other, impose
$$
                                P g Q=0                             \tag{2}
$$
for their products $P,Q$, in both orders. Use finite bounds on the two sides being compared. This separates the levels of the sum, without an assumption about tails.

These are relations for the elementary changes and for relabeling. Products of differently transported filtrations need not commute. The quantifiers on all permutations supported away from $i$ in rule 1 can equally be restricted to the generating operations of `4 away from $i$.

Use Sylvester matrix ranks $r$ on $R_{\mathbf Q}$ and $w_{p,n}$ on $R/p^nR$, with normalizations $1,n$ respectively. The axioms and the passage to linear equations are given in [AP-006.12c ``1,4](sylvester-ranks-and-finite-pp-windows.md). In particular a positive primitive (pp) formula $\exists z: Ax+Bz=0$ on $d$ free rows has weight
$$
                   d\,\rho(1)-\rho([A\ B])+\rho(B)                  \tag{3}
$$
for the corresponding rank $\rho$. An image constraint uses an extra witness. We use ordinary column variables with left multiplication. Require
$$
    w_{p,n}(p^{n-k}\widetilde A)=w_{p,k}(A),\qquad 1\le k\le n        \tag{4}
$$
for any lift, and
$$
   w_{p,1}(E)=r(E)\quad
     (E=e_{1,t}\ \text{or}\ e_{1,t}e_{2,t},\quad t\in\mathbf Q).     \tag{5}
$$
The only calibration of the filtration is
$$
\begin{gathered}
   r(1-e_{1,-1})+r(e_{1,1})\le 1/100,\\
          r(1-e_{1,-1/100})\ge 1/10,\qquad r(e_{1,1/100})\ge 1/10 .  \tag{6}
\end{gathered}
$$

For a finite set $I$ use the subalgebra generated over $\mathbf Q$ by $g[e_{i,t}]$ with $i\in I$ and $g$ supported on $I$. For pp expressions $S,T$ over these subalgebras on disjoint sets require
$$
                         r(S\boxtimes T)=r(S)r(T).                   \tag{7}
$$
The rectangle on the left imposes $S$ on every column and $T$ on every row, with its own witnesses for each condition. This requirement concerns only the transported projections and rational scalars. It places no product requirement on words involving the group elements as additional operators. Section 2 finishes the input.

## 2. A family of arithmetic tests with one list of coefficients

Let $N\ge16$, $d=\lfloor\log_2 N\rfloor$, $B=\lfloor N/16\rfloor$ and
$$
                 m_h=\lfloor\sqrt{N/h}\rfloor,\quad
                 L_N=\left(\sum_{h=1}^N m_h^2\right)^{1/2}.
$$
For each integer $0\le j\le d$ and integer $-d^2\le k\le d^2$ form a sign list. On $h\le B$ take a plus when $\lfloor hj/d\rfloor$ increases from the preceding index and a minus otherwise. On the remaining indices use a prefix of pluses followed by minuses, choosing the prefix length that makes $\sum_h\epsilon_h m_h$ nearest to $k L_N/d$. Break ties by the shorter prefix. This is a finite integer comparison, by comparing with the midpoint of two consecutive choices and squaring when the signs permit it.

Grid each of the $N$ bits at multiples of $1/N$ in $[-N,N]$, with the two tails. In the first $N$ positions form lower and upper Boolean bounds for
$$
                    \sum_{h=1}^N\epsilon_h m_h(1000+x_h)\ge0.        \tag{8}
$$
Add the cell idempotents for the boxes on which the lower bound is nonnegative, respectively those on which the upper bound is nonnegative. Exclude every box meeting a tail cell from the lower list and include it in the upper list. The result is a pair $E^-\le E^+$ of commuting idempotents for each list. Also allow $(0,0)$ and $(1,1)$. Transport any pair by a common $g\in G$, independently for each row.

Here are the inequalities to test. First write them for single idempotents $E_i$, then apply the bracket rule below. In $a$ rows start with $D=\operatorname{diag}(E_i)$. Take any integer matrix $V=(v_1,\ldots,v_l)$ with $a$ rows, ending in the full coordinate basis. Put
$$
 R_i=r([D\ v_1\ \ldots\ v_i]),\quad R_0=r(D),\quad
       b_i=\sum_{j<i}t_j,\qquad T=\sum_jt_j>0
$$
for nonnegative integer durations $t_j$. Set
$$
 \delta_p=\sum_{i=1}^l t_i R_i-
    w_{p,T}([D\ p^{b_1}v_1\ \ldots\ p^{b_l}v_l]).
$$
Use all positive rational $x_i,z_i$ of the indicated sizes and all finite sets $F$ of primes. Test
$$
\begin{aligned}
 \delta_p&\ge0,\\
 2\sum_{p\in F}\log p\,\delta_p+
   \sum_{i=1}^a r(E_i)\log x_i+\sum_{i=1}^l(R_i-R_{i-1})\log z_i
       &\le\log\det(\operatorname{diag}(x)+V\operatorname{diag}(z)V^t),\\
            w_{p,n}([E_1\ E_2])&=n\,r([E_1\ E_2]).
\end{aligned}                                                       \tag{9}
$$
The last equality is a separate test on any two transported pairs at the same $N$.

**Bracket rule.** Write each inequality as a sum of nonnegative multiples of ranks on the left bounded by a constant and a sum of nonnegative multiples of ranks on the right. Use both directions of an equality. Each rank displayed above is monotone in the images of the inputs. On the left evaluate all those ranks on lower idempotents and on the right on upper idempotents. For example $w_{p,n}([E_1^-\ E_2^-])\le n r([E_1^+\ E_2^+])$. This is an ordinary linear test on matrix ranks. Coefficients from the logarithms can be grouped by formal rank occurrence before taking signs, using the order of rational numbers for logarithms of rational products.

**Theorem.** Conditions (1)–(9) on this ring, including the defining relations, are necessary and sufficient for existence of the balanced comparison of AP-006.3. In the sufficient direction it is enough to use (9) on any common unbounded subsequence of sizes $N$.

## 3. From ranks to an unspecified one-bit score

All finite calculations can be made with (3), which is monotone on universal inclusions, modular and satisfies rank-nullity. Equivalently realize the formulas by the witnessing construction of [AP-006.2 `4](geometry-from-prime-power-tests.md#4-elements-saturation-and-the-generic-point), at a single base at a time with the given coefficient maps. The construction uses the same fiber products and coordinate projections. In particular every relation of $R$ acts in rank. The [finite-depth pullback calculation](sylvester-ranks-and-finite-pp-windows.md#finite-depth-pullbacks) applies to the full unit. Idempotents and their complementary idempotents divide the unit at all levels, so (4) makes the weight of an idempotent lifted from $R$ at depth $n$ equal to $n$ times its weight at depth one. Indeed each successive $p$-layer of its image is the idempotent summand of that layer on the full object and multiplication identifies the latter with the first layer.

Take the law $\mu$ of the descending chain $e_{1,t}$ on the extended real line by differences of ranks. One can first use Boolean variables for the countable rational cuts, whose joint distribution exists from the consistent finite split probabilities. Nestedness gives an extended real value, with a possible choice of which side includes a rational atom. The ranks in (6) imply that at most $1/100$ lies outside $[-1,1]$ and at least $1/10$ on each of $[-\infty,-1/100]$ and $[1/100,\infty]$.

The coordinate splittings have the independent product law at the generic point by (7). **This holds at every local level too.** For a fixed finite set of rational thresholds the commuting grid probabilities are exchangeable under bit permutations. The empirical frequency of any threshold among $b$ bits has variance at most $1/(4b)$, by (5), (7) and the idempotent layer formula. Thus all the finitely many cell frequencies converge in mean square to their prescribed values. By exchangeability the probability of a fixed list of cells is the expectation of the corresponding sample without replacement. Replacing it by a sample with replacement costs at most $\binom{l}{2}/b$ for a list of length $l$. Letting $b$ grow proves the assertion. This argument also retains the convention at rational atoms.

In each finite shared grid the value of every scalar pp diagram is the grid average of its ordinary scalar value on a single row. The reason is that the cell idempotents split every equation and predicate. On a cell the only maps needed are scalar matrices. Smith reduction, with the layer formula at a finite level, gives the ordinary scalar lengths times the cell mass. The same splitting calculation gives rational ranks.

## 4. Physical flags from the local relations

Choose the convention that $g$ transports a coordinate reading to the reading after $g^{-1}$. Each change on the unit acts on all rows, preserving the weights of scalar calculations. In any fixed triple of bits, complete a nonzero binary linear form to an ordered basis and transport its positive cuts by this rule. The images are independent of the completion. For the first coordinate, the stabilizer in the binary linear group is generated by basis changes of the last two coordinates and additions of the first to either of them. These operations preserve the image by rule 1 and (1). Relabeling gives the assertion for any coordinate. In the split of a basis the positive images have the independent law by `3. Changing one of the forms by adding another gives precisely the two-coordinate rule of [AP-006.13a](three-bits-force-exponential-tails.md) by (2). Conjugate the rule by the given basis change. A coordinate not involved keeps its splitting.

Consequently, by the three-bit theorem applied at the rational point, a score $X$ of law $\mu$ satisfies
$$
          \mathbb E e^{|X|/10^4}\le1.04,\quad
          |m|=|\mathbb E X|\le400,\qquad
          0<\sigma^2=\operatorname{Var}X<\infty .                    \tag{10}
$$
The strict lower bound follows from (6). In particular $1000+m>0$. By `3 these conclusions hold for the split laws at every base. We now use completed split events in finite coordinates, approximating them by unions of rational grid cells in measure. They have compatible images at every level. The estimates on formulas under approximation follow by adding the input errors with multiplicity, as in [AP-006.3 `2](balanced-tests-and-all-physical-flags.md#2-taking-limits-without-losing-the-arithmetic).

For each finite set $P$ of bits let $D_P$ denote the score $\sum_{i\in P} X_i$ in the common splitting. Rule (2) implies that the corresponding toggle commutes with the split sum over its affected bits, by separated bands as in AP-006.13a `1. It also commutes with the split sum over any larger set containing the affected bits. We need the following two facts.

* Every permutation acting on $P$ alone commutes with the **split** $D_P$.
* Every permutation preserving the partition by $P$ preserves the positive upper images of $D_P$.

To prove them, any toggle with a finite list of controls can be built from those in the definition and flips, using additional bits which it restores, with no restriction on their starting values. For more than two controls take a fresh bit $c$, let $f$ toggle $c$ on the condition on all but the last control, and let $g$ toggle the target on $c=1$ and the remaining condition. The product $fgfg$ implements the desired operation. Recursion gives the claim, using fresh bits. Toggles with all other bits specified exchange the ends of the edges of the cube. Edge transpositions generate all permutations by connectivity.

For a permutation on $P$ the construction preserves the split total on $P$ and all additional bits together. The final group element fixes each additional bit splitting. Subtraction in their joint splitting proves the first fact. A permutation preserving the partition by $P$ is a permutation on $P$ followed by permutations of the other bits conditional on $P$. For the latter, use edge transpositions within each fiber. In the recursion every target can be kept outside $P$, so (1) preserves all positive coordinate images on $P$. The upper image of the sum is built from them by intersections, sums and limits. This proves the second fact. The same proof justifies the generating version of rule 1 by choosing every additional bit away from the fixed coordinate.

To read a frame, sort its weights $a_1\ge\cdots\ge a_b$ and denote by $P_i$ its first $i$ bits. The score is
$$
                    a_b D_{P_b}+\sum_{i<b}(a_i-a_{i+1})D_{P_i}.      \tag{11}
$$
The split total allows either sign in the first term. All other coefficients are nonnegative. Hence the upper image depends only on the physical flag of the weighted partition path. Indeed the numbers of bits reported at each parameter, given by the base-two logarithms of the cell counts, determine the sorted weights. Work on a common finite physical support containing the recodings, with zero weights on unused positions, and sort on that support. The transition preserves the required prefix partitions wherever the weight drops. In (11) use the total of this whole support for the potentially signed last term: a physical permutation on that support preserves its split total, so both upper and lower events are preserved. For the other terms only the upper events are needed. Preserving a smaller prefix as a partition gives upper-image transport there, not lower-image transport by complement subtraction. An open upper cut on the sum is the increasing limit of finite unions of intersections of open upper cuts on the terms with rational lower bounds summing to more than the cut. For a closed upper cut take a decreasing limit. These descriptions inside the common splitting prove invariance even at atoms. Extra zero weights implement padding and the same proof applies to centered and equally rescaled coordinates.

## 5. Replication and the Gaussian law

For each of the physical bits allocate $N$ independent positions. Use the same allocations on all occurrences. Write $c_{N,h}=m_h/L_N$ and $H_N=\sum_{h\le N}1/h$. We have
$$
 L_N^2=N H_N+O(N),\qquad \max_h c_{N,h}\to0,\qquad
        \sum_{h\le N}\left(c_{N,h}-\frac1{\sqrt{h H_N}}\right)^2\to0 .
                                                                    \tag{12}
$$
The first estimate follows by summing $2\sqrt{N/h}$ to bound the rounding errors. The last follows also by bounding the Euclidean rounding error by $\sqrt N$ before normalizing.

In a frame on $b$ bits do the physical recoding in parallel at each position $h$. In its splitting read the score
$$
          Y_N(a)=\sqrt{\log 2}\sum_{i=1}^b a_i
                  \sum_{h=1}^N c_{N,h}\,(X_{i,h}-m)/\sigma .        \tag{13}
$$
Use its cuts, with a constant score read literally. In any one frame the $b$ sums with the factor $\sqrt{\log 2}$ converge jointly to independent $N(0,\log 2)$ variables by (10), (12) and the elementary triangular array central limit theorem. For instance the sum of absolute third moments of the normalized summands in a coordinate is $O(\max_h c_{N,h})$. A nonconstant limiting score has no atom at its threshold. Thus `3 gives exactly the desired one-frame calculation in the limit on any finite list, with all scalar equations and existential witnesses.

We recall the matching argument of [AP-006.6 `2](integral-refinements-and-fields-of-flags.md). In decreasing order the $q$ copies of the list $c_{N,h}/\sqrt q$ differ from $c_{N,h}$ padded with zeros by $o(1)$ in Euclidean norm for each fixed $q$. By (12) use $1/\sqrt{hH_N}$. The $i$th entry in the repeated list is $1/\sqrt{q\lceil i/q\rceil H_N}$, giving the assertion by comparing for large $i$ and using $\sum_{N<i\le qN}1/i=O_q(1)$.

For any finite list acting blockwise use that same permutation of positions throughout each block, independently for its prescribed $q$. It is a physical permutation. After permuting, each column is compared in its own common splitting, extending the recoding arbitrarily at positions with zero weights. By independence and centering the mean square difference of its two expressions is $o(1)$. The limiting Gaussian boundary estimate gives rank error $o(1)$ for the cut, and length error $o(1)$ at each fixed depth. The comparison works for mixed diagrams because only the separate input distances are used. It proves all block replication identities simultaneously in a limit. Physical equality, relabeling and padding follow already from `4 and the simultaneous transport of all rows.

Take a common subsequence or ultralimit in $N$ of the rational and local weights, using the allowed sizes for (9). The tests on pp formulas, tower, elementary purity and elementary lengths pass to the limit. The elementary cuts are images of split idempotents in completion at each stage. The identity (7) persists because each disjoint calculation may be approximated before taking the limit by finite expressions in the respective transported coordinate projections. This proves the physical tests of AP-006.3 except for the two-cut length condition. We still have to prove that (9) applies to these limiting cuts and that the rational point is the one recovered from the local lengths.

## 6. Approximating all columns by the same coefficient list

Fix a nonzero $a$, a threshold $t$ for (13) and set
$$
 A=\|a\|_2,\qquad P=\sum_{a_i>0}a_i^2/A^2,\qquad
       \theta=-\frac{\sigma t}{(1000+m)\sqrt{\log 2}\,A}.
$$
Choose $j/d\to P$, $k/d\to\theta$ in `2. For the resulting signs
$$
                 \sum_h\epsilon_h m_h/L_N\longrightarrow\theta .     \tag{14}
$$
Indeed the first $B$ terms have absolute sum at most $2\sqrt{NB}\le N/2$. The remaining terms have absolute sum at least $15N/16$, and each is at most four. The target $kL_N/d$ is $o(N)$. Varying the last prefix from empty to full therefore comes within eight of it for large $N$.

There is an assignment of these $N$ coefficients to distinct slots in the $bN$ slots of the recoded frame such that, filling the others by zeros,
$$
      \left\|(\epsilon_h c_{N,h})_{\rm assigned}
                  -\big((a_i/A)c_{N,h}\big)_{i,h}\right\|_2\to0 .     \tag{15}
$$
Here are details. Use (12) throughout. The tail after $B$ costs $o(1)$ in norm. Among the first $B$ indices, the count of pluses up to $l$ is $(j/d)l+O(1)$. If $P>0$, the $s$th positive magnitude is therefore asymptotic to $\sqrt{P/(s H_N)}$ uniformly as $s,N$ grow with $s\le\eta N$ for sufficiently small fixed $\eta>0$. On the target side the number of positive magnitudes whose square times $H_N$ is at least $x$ is
$\sum_{a_i>0}\min(N,\lfloor (a_i/A)^2/x\rfloor)$. For those same $s$ there is no truncation near $x=P/s$ upon choosing $\eta$ small enough. This gives the same asymptotic. The finitely many first entries and both tails after $\eta N$ contribute $o(1)$ squared norm. If $P=0$, take $j=0$ and ignore the vanishing positive mass. Apply the same proof to the negatives, taking $j=d$ when $P=1$. Match the two sorted lists for each sign as far as possible and complete the assignment arbitrarily among the leftover slots. All unmatched nonzero entries together have squared norm $o(1)$, proving (15).

The assignment followed by the frame recoding is allowed by the independent transports in `2. In (8) divide by $\sigma L_N$ and center the random part. By (14) the resulting threshold for that part tends to $t/(\sqrt{\log 2}\,A)$. By (15) the centered random part differs from $Y_N(a)/(\sqrt{\log 2}\,A)$ by $o(1)$ in mean square. Thus the sign test agrees with the desired cut up to a set of vanishing mass. The probability of any tail cell is $o(1)$ by (10) and the union bound. Away from the tail cells the entire interval of ambiguity in the normalized sum has width at most
$$
             \frac{\sum_h m_h}{N\sigma L_N}\le\frac{2}{\sigma L_N}.
$$
It therefore also has vanishing mass. The two idempotent images in the bracket both converge in rank distance to the desired cuts in the sense of these comparisons, and the same holds at every fixed depth. No relations among different columns' assignments are needed. This is why a change of the parameter $t$ can be absorbed in the coefficients of small squared mass without changing the linear input to the limiting flag.

## 7. Recovering the determinant tests

In the limit all of (9) holds without brackets. Each rank used there changes by at most the sum of the input distances, in the respective normalizations. In particular we have the two-cut condition. To obtain the weighted tests for **filtered** columns of [AP-006.2 `2](geometry-from-prime-power-tests.md#2-coupling-different-primes), use the graph construction of [AP-003.1 `4](ordered-determinant-and-filtered-columns.md#4-a-graph-construction-for-the-filtered-case). We give the precise finite-depth argument to avoid assuming a primitive lift in advance.

For $V$ of size $a$ by $l$ and input cuts $U_i$ of ranks $u_i$ start with $\bigoplus_i U_i$ above $a$ empty rows and add the full graph columns $(e_i,v_i)^t$, here $e_i$ denoting a coordinate vector. Assume the filtered columns end with the full coordinate basis on full names, and append an ordinary basis on all the enlarged rows with duration zero. Write $r_i$ for the original filtered prefix ranks and $d_i=r_i-r_{i-1}$. The new prefix ranks are
$$
              \sum_{j=1}^l u_j+\sum_{j\le i}(1-u_j)+r_i
$$
for prefix $i$. This follows by shearing away the processed upper coordinates. Modulo $p^T$ project the weighted graph image to the upper rows. Its image is $\bigoplus_i(U_i+p^{b_i}M)$ there, of length $\sum_i(Tu_i+(T-b_i)(1-u_i))$, using the local ambient module for $M$. The kernel in the lower rows is exactly $\sum_i v_i p^{b_i} U_i$ by purity $U_i\cap p^{b_i}M=p^{b_i}U_i$. Thus the added contributions cancel from the deficit, leaving precisely the weighted deficit of AP-006.2. The graph additions fill at the rational point, so the appended prices can go to zero.

For completeness let the upper identity prices be $x_i$, the graph prices $z_i$, and let the lower identity prices decrease to zero. The determinant becomes
$$
       \prod_i(x_i+z_i)\ \det\!\left(V\operatorname{diag}
                  \left(\frac{x_i z_i}{x_i+z_i}\right)V^t\right).
$$
With $w_i=x_i z_i/(x_i+z_i)$ and $\alpha_i=x_i/(x_i+z_i)$, subtracting the rank terms leaves, in addition to the last log determinant,
$$
 \sum_i\left[-d_i\log w_i-(u_i-d_i)\log\alpha_i
                             -(1-u_i)\log(1-\alpha_i)\right].
$$
Minimizing gives exactly twice the budget of AP-006.2 (4). Here the prices extend from rational to real by continuity. The auxiliary rational image ranks thus agree with the generic ranks recovered by AP-006.2 (5). They determine the rational scalar pp weights as well, by putting every membership into (3) as a witness on that input cut. This identifies the rank product already proved with the required one. All four balanced tests now hold. The construction of AP-006.3 gives the signed physical flags, and [AP-006.4a](conditional-maps-on-the-original-marks.md), [AP-006.4b](permutation-arrows-and-arithmetic-volume.md) and [AP-006.5](metric-degree-and-the-ordered-comparison.md) apply for the common maps and degree.

## 8. Necessity

In an AP-006.3 solution take a bit score divided by ten for $X$, using its positive cut and the complementary opposite cut to define each projection. This scaling satisfies (6) by the ordinary normal law. The projections in a frame split by the one-frame test. They fix the prescribed positive images under the controlled changes, and both signs of the uniform total over affected coordinates are invariant under those changes. The latter fact gives the box relations (2). Flips and unused operations fix the split coordinate. All these statements hold both rationally and at every finite level.

To realize the conjugations by group elements, exhaust $G$ by finite subgroups. On each use the [regular enlargement](permutation-arrows-and-arithmetic-volume.md#2-the-finite-enlargement) on all scalar data. Each projection is given by the graph of its image and complementary kernel, carried on every summand. Conjugation by the permutation matrix gives the transported projection. Normalize by the group order and take a common limit. Any required finite calculation occurs eventually and the relations hold in rank, which suffices to factor the matrix ranks through $R$ by the rank bound on sums and products. On expressions in the conjugated projections alone this leaves the original scalar pp weights unchanged. In fact the graph of every such operation is defined by the signed cuts and its conjugates by their transports. In particular (4)–(5) and (7) hold, with disjoint supports in (7) preserved in the underlying scalar expressions.

The exact event (8) is an elementary cut of a signed frame with rational threshold on the original scores. Its two Boolean bounds sandwich it in that frame. The first two inequalities in (9) for the exact events are the ordered test of AP-006.2 with the initial identity columns given duration zero. Their increments are their input ranks, and all later inputs are full, so every extra conditional entropy term vanishes. The last equality is the elementary pair condition. Monotonicity gives (9) with brackets. This completes necessity.

**What remains.** The problem has moved to constructing compatible ranks on an explicit integer algebra. The reduction does not make the arithmetic comparison a consequence of three-bit equations. The use of all finite physical changes on the Boolean functions in (9), as well as (7), matters.
