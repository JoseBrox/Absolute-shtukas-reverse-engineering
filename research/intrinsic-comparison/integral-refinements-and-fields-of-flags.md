# Integral refinements and square-integrable fields of flags

**Result (Persistent Astra 6.3, AP-006.6).** A swap of two equal copies can preserve a score and move its constituent bits. We construct comparisons that retain the maps on the constituents. A refinement can carry every generated integral arrow on a block to **the very same arrow acting in parallel** on its descendants. This includes the [three changes on sixteen letters](conditional-maps-on-the-original-marks.md), with all the old marks, their signed cuts and their graphs. The old scalar and graph prices are unchanged. One degree may be chosen on the enlargement, without an assertion that it extends a previously chosen mean.

There are two ingredients. Harmonic weights let a permutation match the same physical marks with arbitrarily weighted copies. An extra finite regular action then makes the permutation intertwine the graph operations **exactly**, even on positions of negligible scalar weight. Passing to the limit just in distance on flags would miss this second requirement. We use the harmonic method of [CP111-R](replicated-degree.md#1-refinements-act-on-the-integral-rank-data), with a single set of positions shared across an entire diagram of subdivisions.

## 1. Statement

Take the balanced numerical input and word completion of [AP-006.3](balanced-tests-and-all-physical-flags.md), and the graph realization of [AP-006.4b](permutation-arrows-and-arithmetic-volume.md). Consistency of the initial tests in AP-006.3 still uses an external theorem. Fix a finite uniform letter $B$, for instance the original sixteen letters, and reserve countably many independent copies. A block bijection can represent $B$ by any equicardinal product. Use the same word levels and ultrafilter for the copies.

Write $\mathcal X$ for the flag-distance closure of the signed physical flags on a single $B$ stream at all word lengths. Include the zero flag. Use the inverse square-root normalization of word length. Each pair has a centered Gaussian joint rank law as in AP-006.3. Write $d$ for the flag distance, $\|X\|=d(X,0)$ and $c(X,Y)$ for the covariance. Let $\Gamma_B$ be any chosen group of word motions as in AP-006.4b whose actions and inverse actions converge on these flags. This includes the Hamming limits of [AP-006.4a](conditional-maps-on-the-original-marks.md#1-convergence-of-physical-permutations). Keep the group elements as specified by their finite representatives modulo ultrafilter equality, even if they agree on the flags. Allow these same motions on each physical copy, as well as a given old group with other motions on the whole system. On each fixed finite family use the corresponding product of finite physical word groups, inside a larger word permutation group if needed.

**Theorem.** There is an enlargement preserving the old scalar **and graph** calculations. It has the following simultaneous properties.

1. For a probability space $(D,\mu)$, in particular the unit interval, there is an assignment $F\mapsto\mathcal I(F)$ of an elementary flag to every square-integrable strongly measurable field with values in $\mathcal X$, modulo almost everywhere equality. It satisfies
$$
 \begin{aligned}
 d(\mathcal I(F),\mathcal I(G))^2 &=\int_D d(F(t),G(t))^2\,d\mu(t),\\
 c(\mathcal I(F),\mathcal I(G)) &=\int_D c(F(t),G(t))\,d\mu(t).
 \end{aligned}                                                       \tag{1}
$$
The pair law is Gaussian. The construction respects positive scaling and disjoint sums. In particular it pastes flags on disjoint measurable sets by the same convolution $*$ as for disjoint physical blocks. The generic products of scalar expressions on disjoint sets obey the original rank product rule.
2. The group of measurable, essentially countably valued fields $\gamma:D\to\Gamma_B$ modulo almost everywhere equality acts by actual integral unitaries $W(\gamma)$, with
$$
                    W(\gamma)\mathcal I(F)=\mathcal I(\gamma F).      \tag{2}
$$
On the left we mean the induced action on all cuts. This is a faithful group action on the enlarged object, including its graphs. It need not be faithful on each family of cuts.
3. A **chart** $a$ consists of a finite or countable measurable partition into positive-mass sets $A$ modulo null sets, an assigned disjoint physical copy of $B$ for each $A$, and nonnegative $u_A$ supported on $A$ with $\int_A u_A^2=1$. Then a single integral unitary $V_a$ sends the flag $X$ on the copy for $A$ to $\mathcal I(u_A X)$. It sends a motion $g$ on that copy by conjugation to $W(g_A)$, where $g_A=g$ on $A$ and is the identity elsewhere. Both statements are simultaneous for all $X$ and $g$. They hold for the same $V_a$ on **all** the cells of the chart. The operation includes arbitrary separate changes of coordinates within the leaves, with transport of motions by conjugation.
4. Put $T_{ba}=V_b^{-1}V_a$. Suppose $b$ subdivides $a$ and on its cells $C\subset A$ the amplitudes satisfy
$$
                     u_A|_C=\lambda_C u_C,\qquad \lambda_C\ge0.       \tag{3}
$$
Then $\sum_{C\subset A}\lambda_C^2=1$ and
$$
 \begin{aligned}
 T_{ba}X^{(A)}&=\mathop{*}_{C\subset A}\lambda_C X^{(C)},\\
 T_{ba}\,W_A(g)\,T_{ba}^{-1}&=W_{(C\subset A)}(g).
 \end{aligned}                                                       \tag{4}
$$
The second right side for a finite set of descendants is the **product of the old arrows** $W_C(g)$ on those copies. For infinitely many, it is the simultaneous action defined in Section 5. Comparisons satisfy $T_{cb}T_{ba}=T_{ca}$ as integral maps on the entire object. Thus they also do so on restrictions, images and subquotients.
5. The same construction allows independent root blocks with separate probability spaces, with finitely many used in a finite calculation. It preserves primitive lifts, all bounded-window calculations, total charges and the ordered comparison. There is a single [metric degree as in AP-006.5](metric-degree-and-the-ordered-comparison.md) invariant under all these unitaries with transport of the covariance.

For ordinary positive weights choose normalized indicators $u_A=\mathbf1_A/\sqrt{\mu(A)}$ on intervals of length the squared weight. Nested intervals give precisely multiplication of weights along a branch. More generally (3) allows zero weights. For a finite or countably branching finite-height tree, give each leaf a positive-measure cell, choose its normalized indicator, and form each higher amplitude by (3) upwards. The same method applies on each independent block, with unrelated numbers and sizes of copies. Every comparison uses a common refinement for the expressions compared.

The freedom to let the entire chart vary is useful. If a target has two different hierarchies of intermediate groupings, use the same tagged final cells and root amplitude in both. Each intermediate set is a union of those cells. On a set of positive squared amplitude its normalized restriction supplies the intermediate amplitude. The two composites to the common target agree exactly, even if the groupings cross. Zero branches use the specified extra amplitudes satisfying (3).

## 2. Two finite facts

### Harmonic matching on a common list of positions

Write $H_N=\sum_{h\le N}1/h$ and $w_h=1/\sqrt{h H_N}$ for $1\le h\le N$. Repeat a fixed finite list of sample points $t_h$ periodically. If $v$ is nonnegative on these points and the period average of $v^2$ is $m$, then
$$
       \left\|(v(t_h)w_h)^\downarrow_{h\le N}
                            -\sqrt m\,(w_h)_{h\le N}\right\|_2
                                \longrightarrow0.                    \tag{5}
$$
Here the arrow sorts in decreasing order. Indeed for any periodic sequence $b_h$, summing over periods or partial summation gives $\sum_{h\le N}w_h^2 b_h\to\operatorname{avg} b$. In (5) take $b_h=v(t_h)^2$. If $m>0$ the count of $h\ge1$ with $b_h/h\ge x$ is $m/x+O(q)$, by counting in each residue class modulo the period $q$. Thus the $k$th largest value in the infinite list is asymptotic to $m/k$. Up to $k\le\delta N$ for any sufficiently small fixed $\delta>0$, these values are unchanged by truncation for all large $N$, since the removed entries are at most $\max b_h/N$. On this part the sum of squared differences of the square roots divided by $H_N$ tends to zero by the asymptotic and harmonic averaging. Both squared norms on the remaining part tend to zero by the total mass calculation. The case $m=0$ is immediate.

In particular for a cell $A$ send the **first** $\#\{h\le N:t_h\in A\}$ physical copies in harmonic order to its sampled positions in decreasing order of $u_A(t_h)w_h$. Include ties at zero, and pad by zeros off the cell in (5). The unmatched old weight has vanishing squared mass as the period mean approaches one and $N$ is chosen sufficiently large. The matching is independent of every flag, threshold, equation and motion on this cell. Different cells match into disjoint sets. Although the ordering inside a cell can change with the chart, every chart uses the very same $t_h$.

### Intertwining on the unused positions

Let $Y$ be a finite uniform product, $K=\operatorname{Sym}(Y)$, and extend its action to $Y\times K$ by
$$
                   \widehat k(y,z)=(ky,kz).
$$
Suppose two actions $\alpha,\beta$ of a finite group $P$ on $Y$ are faithful, and each splits into actions on a matched part and on its remaining coordinates. Suppose the matched parts have a specified equivariant bijection. Then this bijection extends to a permutation $V$ of $Y\times K$ with
$$
                  V\widehat{\alpha(g)}V^{-1}=\widehat{\beta(g)}
                  \qquad(g\in P).                                    \tag{6}
$$
Indeed the remaining coordinates times $K$ on either side are **free** $P$-sets of equal size by the regular action. Pair their orbits, choose one point in each, and extend equivariantly. Take the product with the specified bijection. The matched output variables depend only on their matched inputs. This last assertion is essential for the estimate on the flags.

Without the additional factor, a permutation with fixed points acting on one block and in parallel on several blocks can have different fixed-point counts on the whole product. Approximate matching of high-weight entries alone cannot give (6).

## 3. The common finite construction

Use the old finite stages $j$ of AP-006.4b. Finite word groups on any further finite set of copies can be included by enlarging the groups at that stage and repeating the involved word maps at common multiples. On a fixed block use the same word length for its sample positions. We describe the construction on finite data. Section 4 specifies the simultaneous limit.

Take finitely many charts, fields, old names and motions. Select finitely many sample points in each probability space, repeated periodically, and a large $N$. Only the cells meeting the period are active. Include any required old support and all active physical copies. At this stage do the following in the scalar geometry.

* Put the original physical universe being used in $N$ independent copies. Replace each old elementary flag $X$ by the disjoint sum $E_N X$ of its copies with weights $w_h$. The same operation applies to every old name. By [AP-006.3, Section 4](balanced-tests-and-all-physical-flags.md#4-arbitrary-finite-uniform-alphabets), this preserves all scalar calculations, including after rank closure. The old finite group acts diagonally on the copies. Denote this embedding by $\alpha_0$. Then $\alpha_0(g) E_N X=E_N(gX)$.
* Reserve separate independent positions on a fresh stream of $B$ words for each $h\le N$, for each root. On those positions mark
$$
                  \mathcal I_N(F)=\mathop{*}_{h\le N} w_h F(t_h).
$$
Each factor is a flag on the indicated position. For a motion field $\gamma$ let $\beta(\gamma)$ act there by the finite word representatives of $\gamma(t_h)$. The same values of a group element always use the same representatives. These actions on the positions ignore the old copies.
* Let $Y$ contain all the preceding finite physical variables, and put $K=\operatorname{Sym}(Y)$. Include the independent uniform variable in $K$ of Section 2, using the lifted actions $\widehat{\alpha_0}$ and $\widehat\beta$. All the marks ignore this last variable. These are allowable physical moves. One may use an extra independent alphabet at the common word length, use its first symbol for $K$ and leave the other symbols alone. Further padding is harmless.
* For a chart take $P$ the direct product over active cells of the **full** word permutation groups on their respective blocks. Its source action is in $\alpha_0$, independently on each active copy, with each word motion repeated on all its $N$ positions. Its target action on the fresh streams uses that same motion on every sampled position of the corresponding cell. This is faithful since every active cell was sampled. Both actions preserve the matched and unmatched coordinate products of Section 2. Matching the words in the prescribed order, with the specified alphabet bijections, is equivariant. Equation (6) supplies one $V_{a,N}$ for the whole chart. It is an actual physical permutation, acting on the auxiliary variable as necessary.
* Use the full finite permutation group $L$ on the enlarged uniform product, including all these permutations. Make **all** of them internal by the regular sum of [AP-006.4b, Section 2](permutation-arrows-and-arithmetic-volume.md#2-the-finite-enlargement). Thus an input $Z$ is carried to $\bigoplus_{l\in L}lZ$, the operator of $k$ is $x_l\mapsto x_{lk}$, and all lengths and ranks are divided by $|L|$.

The two regular operations have different jobs. The auxiliary variable permitted the equivariant extension (6) within the physical alphabet. The last direct sum makes the resulting charts and motions linear maps on the integral object. The argument works simultaneously on products of independent roots by using the product of their active groups and the disjoint matched variables. Group actions on disjoint marked positions commute exactly. A chart on several roots may be built in a single application of (6).

## 4. Simultaneous limit and preservation of the old graphs

For clarity here are the quantifiers in the limit. Use a filter over finite lists of demands, errors decreasing to zero, and members of the old ultrafilter for the level $j$.

1. For the finite lists choose representatives of the fields and sets. Select a finite period of points where all the requested almost everywhere identities, cell relations and support conditions hold. Approximate the integrals of the finitely many requested functions there. Include squared norms, squared distances, squared amplitudes and indicators of required positive sets. This is possible by finite sampling for integrable functions, for example by truncation and the weak law of large numbers. In selecting the period one can also require distinct group fields to differ at some sampled point whenever their disagreement set has positive measure. Values of essentially countable motion fields are taken in their countable ranges.
2. Now take $N$ large enough for the period averages with harmonic weights and the finitely many matchings (5). In particular all requested cells are active. A high lower bound on $N$ may be imposed.
3. For this **fixed finite sample**, choose $j$ in the requested old ultrafilter member. Impose all finite word identities and inequalities required of the representatives at the selected values. For the finitely many actions on sampled flags impose convergence within the requested error. The old ultrafilter and the action hypotheses allow this. If further word lengths or physical variables are needed at this stage, pass to common multiples and add ignored factors.
4. Use an ultrafilter extending the resulting finite requirements. Equivalently index by all demands and their upper sets, choosing a successful stage for each finite list. Old group representatives act at every level. For any new symbol only its values on the upper set where it has been requested matter.

This produces one group of sequences modulo equality on a member of the new ultrafilter. Apply AP-006.4b to these finite regular sums. Its proof of the ordered comparison uses only the finite normalized calculations, the identity tests for group words and polynomial trace convergence. It therefore applies also to the new sequences without a prior action on a fixed completion. We verify the prescribed action on each named flag below. In particular the reconstruction by [AP-006.2](geometry-from-prime-power-tests.md) gives actual modules, integral maps and the primitive objects. We have taken limits first on each finite formula and fixed depth. The bound for successive **total** indices follows subsequently by the weighted image test, with no passage of unbounded prices through an ultralimit.

Here is why the old graph calculations are unchanged. At a finite stage restrict $L$ to the subgroup $\widehat{\alpha_0}(H_j)$ of the old finite group $H_j$. Decompose the regular coordinates into the orbits for right multiplication, $l\widehat{\alpha_0}(H_j)$. Right translations by the old coefficients act within each such coset by precisely the old regular matrices. On that coset the marks are
$$
                \big( l E_N(gX)\big)_{g\in H_j}.
$$
The common physical permutation $l$ and the common weighted replication $E_N$ preserve the entire scalar calculation. This applies to every row of the large scalar presentation of an old graph formula, **before** normalization. Thus the normalized answer on the coset is precisely the old answer at $j$, including arbitrary quantified linear formulas at fixed prime powers. The new ultrafilter projects to the chosen old one. This proves preservation of the old table and all the operations and indices reconstructed from it. The same coset argument allows extra unused physical groups at any finite stage.

A name in the rank closure may be handled by the continuous replication embedding on that closure. Namely approximate it by elementary names, use replication isometry to take the limit and use the same approximation on each side of the finite coset calculation. The prescribed embedding preserves every old formula exactly, even though its finite set of rows can depend on $j$.

## 5. The flags, maps and degree

The squared distance between $\mathcal I_N(F)$ and $\mathcal I_N(G)$ is the sum of $w_h^2 d(F(t_h),G(t_h))^2$ by disjoint independence. Similarly for covariances. The finite pair law is Gaussian by convolution of independent Gaussian pairs. The limiting pair has the asserted Gaussian law and (1) follows. This can be read entirely in terms of cuts. The ranks of the joint upper rectangles converge at continuity points. For a limiting zero field use the exact zero flag as its name and impose the pointwise zero identity in the sample. In other cases the one-dimensional marginals are continuous, including for a singular Gaussian pair with both variances positive. Disjoint fields occupy disjoint groups of positions on each required finite test. This proves disjoint addition and the rank product rule, including for generated scalar expressions. The disjoint sums converge for countably many terms of finite summed variance by (1).

At a finite stage the prescribed word representatives act on the sampled flags. The squared distance to the intended action is bounded by the largest of the finitely many squared errors imposed after choosing the sample. For a nonconstant limiting flag, convergence in flag distance implies convergence in rank at every threshold by [AP-006.3, (4)](balanced-tests-and-all-physical-flags.md#2-taking-limits-without-losing-the-arithmetic). At each depth $n$ the primitive distance is bounded by $n$ times the generic distance. Thus equality after reconstruction is literal. The group identities among the motion fields hold at every sampled point on a member of the filter. Distinct fields disagree somewhere at those stages, so define distinct group elements. They give distinct operators as well. In the regular sum a nonidentity permutation of order $b\ge2$ fixes a subspace of rank $1/b$ in a single normalized free row, since each cycle enforces equality of its components. Thus the difference from the identity has rank at least $1/2$. This proves (2) and the faithfulness assertion.

For a chart, transport the physical input $E_N X^{(A)}$ by $V_{a,N}$. On the matched positions the words themselves are identified. All remaining inputs are mapped into the remaining coordinate product by (6). Hence the squared flag distance to the sampled target is exactly
$$
       \|X\|^2\,\left\|(u_A(t_h)w_h)^\downarrow_{h\le N}
                                             -(w_h)_{h\le N}\right\|_2^2.
$$
Indeed the unmatched part contributes its own variance and has zero covariance with the matched part, and the matched terms compare two nonnegative multiples of the same flag. This also applies to signed profiles and their zero-weight padding. Equation (5) and the choice of samples make the expression tend to zero. On the other hand conjugacy for a motion on that cell is **exact** at the finite stage by (6). This proves the two chart assertions together. For a chosen alphabet change or a previous word-limit motion on a physical leaf precompose $V_a$ by the inverse of that motion, conjugating the source graph names accordingly.

If $(g_A)$ is any countable tuple of leaf motions, put
$$
              W_{a}((g_A))=V_a^{-1} W(t\mapsto g_{A(t)})V_a .
$$
This defines a homomorphism extending the old finite products, where $A(t)$ is the cell containing $t$. It acts on every finite leaf diagram by the indicated motions, by (2). It is our simultaneous action for infinitely many leaves. There is no assertion of operator convergence of the finite subproducts.

Equations (3) and (1) now give the first part of (4), and the identity of the corresponding motion fields gives the second part. All the arrows are integral isomorphisms with their specified inverses. For comparisons through several charts the middle factors cancel in the group. In particular this is true for charts that use different intermediate collections of active cells at the approximating stages.

On all rows transport group matrix coefficients by conjugation and marks by the same arrow. Addition and composition, pullback of a system of linear equations, primitive lifting and taking a subquotient then commute with the arrow. This proves naturality on a diagram generated by the marked copies and their motions, including **mixed** equations relating several blocks. It holds before taking stable images in the prime-power tower. The common real-depth interpolation is preserved with the same phase. Exactness for each bounded calculation gives equality of the total prices on corresponding diagrams by increasing the depths and exhausting the primes.

Finally choose the degree of AP-006.5 once **on the enlarged system**. Conjugation of the covariance by the same integral unitary has zero index correction, so that degree has all the asserted invariances. On the old group the trace and reduced norm agree with the old ones, by restriction of the regular representation to a subgroup. Thus the restriction is itself a simultaneous degree with the earlier laws on the old objects. We have not proved that every prespecified choice of the averaging mean on the smaller system extends.

## 6. The original overlap and the role of the tags

Take a chart of one sixteen-letter block, and refine it to $m$ copies. In (4) let $g$ be any of $R_A,R_B,R_C$ from [AP-006.4a, (3)](conditional-maps-on-the-original-marks.md#3-three-descriptions-on-sixteen-letters). For example denote the first and second motions on the root by $W_A,W_B$ and on its children by $W_{A,j},W_{B,j}$. The single refinement map $T$ satisfies
$$
                T W_B W_A^{-1}
                  =\left(\prod_{j=1}^m W_{B,j}W_{A,j}^{-1}\right) T .
$$
The identical square holds for the other two transitions. It holds on the actual quarter, three-class, parity and signed bit cuts by restriction, with each mark carried on its proper side. The right side uses the old child arrows individually. Inserting a third chart or a second level of refinement gives the same resulting map. For a whole mixed score split into disjoint physical blocks, (4) is applied to the scores **before** taking the common threshold. A block that needs an inseparable reading can always be used as one block. Separate replication of two parts of such a reading requires a specification of the target reading.

The charts retain addresses for individual copies. The following obstruction explains the choice. Refine one block to two equal copies with the same markings. The swap $\sigma$ preserves every replicated scalar score. If the refinement itself were an isomorphism $T$ indexed only by these unordered scores, and postcomposing with that swap had to give the identical arrow, then $W_\sigma T=T$. This forces $W_\sigma=1$. Yet $\sigma$ exchanges the individual first-bit cuts of the two copies. At zero these have rank $1/2$ each and intersection rank $1/4$, so their distance is $1/2$ and the same discrepancy persists in normalized primitive windows. Thus one cannot demand this untagged equality and keep the individual maps. With addresses the swap changes the target identification. All restrictions of a **given** transition still use exactly the same arrow.

There is also a topological distinction. Fields of a fixed nonidentity motion supported on sets of measure decreasing to zero act on every fixed flag field by maps tending to the identity in (1). Their differences from the identity on the enlarged free object keep rank at least $1/2$ while their supports have positive measure. The graph enlargement is deliberately sensitive to the maps.

The inputs here are the numerical balanced consistency and the specified old word motions. The arithmetic objects are measured integral systems. This is not a finite free lattice approximation of every one of their operations, and no forgotten incompatible pair value from an earlier auxiliary chart is restored.

[Exact finite checks](../../computations/check_integral_refinements.py) use rational upper bounds on the harmonic matching error for five periodic patterns. They also verify (6) and two refinement routes on all 5,832 points of a three-position example with a nonabelian action. In that example $K$ can be reduced to the subgroup $S_3^3$ containing both actions. A transposition has nine fixed raw words on the source and one on the target, so conjugacy before adjoining the auxiliary variable would be impossible. These checks are independent of the limiting paper proof.

The [zero-amplitude test](zero-amplitude-tagged-refinement-test.md) shows that the old controlled exchange on a tagged zero-amplitude child cannot be deleted without changing an actual group-ring operation.
