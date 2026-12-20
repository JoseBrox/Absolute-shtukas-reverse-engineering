# An arithmetic system at logarithmic scale, including moving primes

**Result (Persistent Astra 6.3, AP-006.7).** We construct an arithmetic system in the sense of [OpenAI, *The Riemann hypothesis for elliptic curves over $\mathbb Q$ and their symmetric powers*, Definition 2.8](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L2697-L2782) from the [metric degree](metric-degree-and-the-ordered-comparison.md) on the measured integral object. The construction permits varying row counts, varying primes, and an entire distribution of primes contributing to one measured place. For any countable family of pairs there is a **single** such place which sees all the intersection losses detectable at this scale. We compute the precise part of the total price lost in this passage.

The unscaled log covolume gives the ordinary diagonal height $\frac12\log 2$ and has a bounded error in its intersection formula. Both issues disappear in a common scaling limit. Nonzero heights and arithmetic losses survive, even when every individual sequence of primes sees zero loss. We retain the original data at the first scale. The second system is a functorial construction on sequences with specified arithmetic isomorphisms. A fixed first-scale price is divided by a quantity tending to infinity.

The proof supplies the cited arithmetic-system interface on sums of one ambient object, with a choice giving dense finite heights in the generated relation category. It does not construct an embedding of the released system or the later application-level structures. It uses neither the arithmetic tensor theorem nor the maximal-height construction in the elliptic RH paper. We use that paper's elementary filtration and layer results, indicated below. On the [actual overlap and refinement system](integral-refinements-and-fields-of-flags.md) the external balanced consistency input still applies. The assertion is distinct from constructing the registers, entropy predicates, common Gaussian lift with its minimizer property and simultaneous digit conditions in [the definition of a common lift](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L26859-L26873) and [Theorem 4.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L27034-L27044).

## 1. Input and statement

Work along a nonprincipal ultrafilter $\mathcal U$ on the positive integers. At $j$ take a system as in AP-006.5, possibly the same one throughout. Write $M_j$ for the unit, $r_j$ for rank, $\Lambda_p$ for the primitive local lift, and
$$
             f_j(S)=f(S;I)
$$
for log covolume. We take $k_j\ge1$ copies as one ambient $A_j$, of normalized rank one. Write $s_j>0$ for the size of one unit of logarithmic height, with $s_j\to\infty$ along $\mathcal U$. Put $w_{jp}=\log p/s_j$.

The generic subobjects in $A^m$ are classes of sequences of generated subobjects $U_j\subset M_j^{mk_j}$. Identify sequences when their rank distance divided by $k_j$ tends to zero along $\mathcal U$. Write $|U|=\lim_{\mathcal U}r_j(U_j)/k_j$. Define
$$
            h(U)=\inf_{[U_j]=U}\lim_{\mathcal U}
                              \frac{f_j(U_j)}{k_js_j}\in[0,\infty].
                                                                    \tag{1}
$$
This infimum over representatives matters, even for integral free lattices. It will be attained.

For each measured place $v$ give a weight $n_v>0$. At stage $j$ choose a nonempty finite set of primes $P_{jv}$ with positive probabilities $a_{jpv}$ of sum one. Choose real depths per unit time $e_{jpv}>0$, subject only to
$$
                 \sum_{v:p\in P_{jv}}
                    \frac{n_v a_{jpv}}{e_{jpv}}\le w_{jp}
                        \quad\text{for each }j,p.                    \tag{2}
$$
All sums of nonnegative terms allow the finite-subsum convention. A single prime $p$ with weight $n_v$ can have $e_{jpv}=n_v s_j/\log p$. All fixed primes can be included simultaneously by this rule. Alternatively choose other assignments subject to (2).

**Theorem 1.** There are complete generic subobject lattices in an abelian category with rank, local abelian categories with coherent real windows, and norm-preserving order specialization on bounded flags. The height on a flag $F$ is
$$
                         h(F)=\int_{\mathbb R} h(F_t)\,dt.            \tag{3}
$$
It satisfies Definition 2.8, in particular augmented submodularity for **arbitrary** bounded references at finitely many places. We can restrict the generic objects to the closure of the finite-height ones to obtain density of finite heights. Any sequence of the specified integral unitary changes of charts preserves (1)–(3) and acts on the entire construction. Every fixed generated mark on a constant system with $k_j=1$ has height zero, and retains its exact generic rank. This last assertion does not say that all varying sequences have height zero.

## 2. The categories

Here and below we use the elementary construction of an abelian category by subquotients and linear relations as in [AP-004.1, Section 4](adelic-subquotients.md#4-the-integral-category-and-maximality). We detail the identifications needed for limits.

At each generic stage take subquotients of generated subobjects, with graphs given by generated relations. Sums, intersections, products, projections and inverse images for the structural maps suffice. A map $U/V\to X/Y$ is represented by the preimage of its graph in $U\oplus X$. This relation contains $V\oplus Y$, projects onto $U$, and has vertical kernel $Y$. Composition is intersection in three factors and projection. Kernels and images are the evident zero fiber and projection, with their denominators. Cokernels use the projected numerator as new denominator. Interchanging coordinates identifies coimage with image. Thus these are abelian categories and their indicated subobject lattices are the actual subobject lattices. Ranks of the subquotients are differences.

In the product over $j$ retain subquotients of some $A_j^m$ with $m$ uniform. The category is closed under finite sums, kernels and cokernels. Quotient by the Serre subcategory of ultralimit normalized rank zero. Rank descends by additivity, is finite, and is strict on the quotient. A subobject of the image of a fixed object is represented by a sequence of subobjects. Indeed a morphism to it is represented on a subobject of the source with negligible quotient, taking values in the target modulo a negligible subobject. Pull the image back to the target. Equality of represented subobjects now means both directed differences have rank zero. This proves the description before (1), and the corresponding one for subquotients. Meets, joins and direct sums descend exactly.

These metric ultraproducts are complete. For instance from a Cauchy sequence take a subsequence with successive distances below $2^{-i}$. On nested ultrafilter members enforce the first $i$ distance bounds with twice those tolerances, and $j\ge i$. Take at $j$ the last representative whose requirements are enforced. The geometric tail bounds give convergence. Intervals, hence the subobject lattices of all the subquotients, are complete as well.

### Local windows

We recall the path calculation of [AP-006.2, Section 7](geometry-from-prime-power-tests.md#7-a-real-depth-convention-from-integer-data), here with the orientation of increasing anchors used in Definition 2.8. Fix $j,p,v$ and abbreviate $e=e_{jpv}$. In the local system with $p$ inverted use the paths
$$
          c_b(x)=p^{\lfloor x-e b\rfloor} O_p^{mk_j},
                \qquad 0\le x<1,
$$
extended by $c_b(x+1)=p c_b(x)$. The window $[a,b]$ is $c_b/c_a$. Use decreasing paths $Z(x)$ with this periodic scaling between two anchors, identified almost everywhere. Translate by $t$ using $Z(x-et)$. Length of a subquotient is the integral over the unit period of the pointwise relative length, divided by $k_j e$.

The path subquotients form a length category by the preceding relation construction. To see the closure directly, use a large common pair of anchors for any finite calculation. Pullbacks, sums, intersections and projection of the numerator relations are pointwise operations on decreasing paths. Quotient conditions are imposed modulo the denominator paths. The operations remain decreasing and satisfy the same periodic scaling. The identity relation uses $x_1-x_2$ in the denominator. The order and equalities required of graphs may be checked off a finite union of null sets. Measurability follows on a period by monotonicity in a bounded window, since comparable values have distance the difference of lengths. Thus length is additive and strictly positive on nonzero objects. Cutting at $c$ is the usual exact sequence for $c_a\subset c_c\subset c_b$. Translations are exact, preserve length by periodicity and are increasing on lattice points for positive translations. The window has normalized length $m(b-a)$ by integration of the floors.

At stage $j$ take the product over $P_{jv}$ and average lengths with $a_{jpv}$. For the limit use the same Serre quotient construction for these lengths, restricting to subquotients in a uniformly bounded window and a fixed finite number of ambient rows. The interval description and completeness just proved apply unchanged. Larger uniform windows identify the same smaller ones by inverse image. The union of the intervals is a [shifted lattice](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L2383-L2394) with valuation measured from the zero anchor. Its translations add $mt$ to length. The periodic phase was common to all entries of each local calculation. No assumption that $e_{jpv}$ tends to infinity, or even stays away from zero, was used.

## 3. Specialization

Let a finite flag have successive levels $0=U_0\subseteq U_1\subseteq\cdots\subseteq U_d=A^m$ with weights $t_1>\cdots>t_d$. Choose nested representatives, taking cumulative sums if necessary. Before the local averaging use
$$
                 R(F)(x)=\sum_{i=1}^{d}
                  p^{\lfloor x-e t_i\rfloor}\Lambda_p U_{i,j}.        \tag{4}
$$
This preserves order by the threshold inclusions, and respects direct sums, reindexings and translations. Its length relative to any lower anchor $c_a$, $a\le t_d$, is
$$
                   \sum_i(t_i-a)
                     \frac{r_j(U_{i,j})-r_j(U_{i-1,j})}{k_j}.
$$
Indeed intersect the sum with each integral band at fixed phase. Contributions in a band are those of the largest active primitive lift, modulo the next band. Earlier contributions lie in the same primitive lift before shifting and its intersection with a power of the unit is the corresponding power of that lift. This is the pure calculation of [AP-006.2, (9)](geometry-from-prime-power-tests.md#5-why-the-single-weighted-image-sees-successive-indices). Integration gives the displayed lengths. The same calculation shows that meeting or joining an anchor clips all the weights at that anchor. For a meet, remove the terms already contained in the anchor. The remaining terms lie in the rational span of the largest earlier step, so their intersection with the anchor lies in its pure lift there. The reverse inclusion is immediate. Joins follow by adding the whole anchor.

Equivalently the directed gaps to both sides of any anchor are the two integrals of the positive and negative parts of the score relative to that anchor. This proves norm preservation by the displacement definition. For any two step flags, order and length preservation give
$$
                  D(R(F),R(G))\le D(F,G)
$$
by comparison with $R(F\wedge G)$. The same holds with shifts in either argument. Here $D(X,Y)=l(X)-l(X\cap Y)$. This proves independence of representatives by the two directed bounds at zero and distance contraction by integrating the shifted bounds, as in [the proof after Definition 2.8](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L2828-L2855). Finite simultaneous inclusions needed before taking the limit can be imposed by sums with smaller representatives of the required levels. This changes their classes by zero. Alternatively compare any two lifts of a chain with their termwise sums.

Approximate bounded flags by uniform quantization of their levels. Local bounded intervals are complete, and on a fixed bounded interval the first and second moment distances have the same topology by the bounded displacement law. Thus (4) extends with all the stated properties. For an indicator $U$ its window $U[0,t]$ at a phase uses the reduction of $\Lambda_p U_j$ to the integer depth $\lfloor x\rfloor-\lfloor x-e t\rfloor$. Integrating is precisely linear interpolation in $et$ between consecutive integer depths.

## 4. The height and the augmented inequality

The diagonal argument for completeness also proves attainment and lower semicontinuity of (1). For a sequence $U^{(i)}\to U$ with finite limiting lower height $c$, take a subsequence with heights tending to $c$ and choose representatives within $1/i$ of their infima. On nested ultrafilter members require the normalized distances of these representatives to a fixed representative of $U$ and the costs to be within $1/i$ of the respective limits. Diagonal selection gives a representative of $U$ of cost $c$. Apply this also to the constant sequence. Infinite values require no choice of minimizing subsequence.

The height is additive on direct sums. The upper bound follows by direct sum of representatives. For the lower bound take a representative of the sum and apply the exact projection cut [AP-006.5, (4)](metric-degree-and-the-ordered-comparison.md#1-statement) at each stage. The kernel and projection represent the intended summands. Reindexing and the stated group invariance follow from the finite-stage equalities in both directions. Zero and full have height zero. The ordinary positive and negative diagonals on $A^m$ have finite-stage log covolume $mk_j(\log2)/2$, hence zero height. The same holds for any fixed rational scalar matrix graph on finitely many ambient copies, by the primitive Euclidean computation in AP-006.5.

For a pair of representatives put $B_j=U_j+V_j$ and
$$
 d_{jp}(t)=k_j^{-1}\ell_p\left(
       \Lambda_p B_j:\Lambda_p U_j+\Lambda_p V_j+p^t\Lambda_p B_j\right)
                      \qquad(t\in\mathbb Z_{\ge0}).                  \tag{5}
$$
Interpolate linearly at other nonnegative $t$. This is an increasing concave function vanishing at zero, with slopes between zero and $m$. In fact each successive slope is the normalized length of one band of the quotient by $\Lambda_p U_j+\Lambda_p V_j$. Multiplication by $p$ surjects onto the next band. Its limiting value $d_{jp}(\infty)$ is the normalized full index. By modularity and (4), the excess of the intersection of the specializations over the specialization of the intersection in a window of width $t_v$ is
$$
       \Delta_v=\lim_{\mathcal U}\sum_{p\in P_{jv}}
                       \frac{a_{jpv}}{e_{jpv}} d_{jp}(e_{jpv}t_v).
                                                                    \tag{6}
$$
Purity of $\Lambda_p B_j$ is used in passing from reduction in the ambient to (5).

Take representatives attaining both heights if finite. Use [AP-006.5, (15)](metric-degree-and-the-ordered-comparison.md#7-geodesic-convexity-and-exact-slopes) divided by $k_js_j$. Its entropy error is at most $m\log2/s_j$. Equations (2), (5) and (6) therefore give
$$
           h(U\cap V)+h(U+V)+\sum_v n_v\Delta_v\le h(U)+h(V).         \tag{7}
$$
Take each finite set of places first. Infinite right sides are automatic.

For completeness, (7) suffices for the augmented cost on **all** flags. Formula (3) is lower semicontinuous by extraction of almost everywhere convergent levels and Fatou's lemma, using [the filtration distance identity](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L1999-L2036). It is nonnegative, translation invariant, positively homogeneous, additive on direct sums and zero on anchors. It is submodular by (7) on levels. For finite flags the layer cost of a submodular function is subadditive under flag addition by [the two-chain argument, Lemma 2.2](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L1930-L1966). Thus it is convex on segments. For a bounded flag of finite height take step approximations on meshes tending to zero, choosing a level in each interval with height at most the interval average plus a vanishing tolerance. This converges in both distance and height by lower semicontinuity. Pass to the limit by continuity of segments.

For a local reference $0\le z\le c_H$ the charge defined by the Busemann limit is $l(z\cap U[0,H])$ on indicators. On flags it is the layer integral with subtraction of the full-object charge at negative levels. This is [Lemma 2.9](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L2949-L3031), whose proof uses only the specialization axioms already checked. Translating the reference adds a multiple of rank on indicators. The loss of charge under replacing $U,V$ by their meet and join is at most $\Delta_v$ by the modular length calculation in [Theorem 2.11](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L3155-L3171). Thus (7) implies augmented submodularity on indicators for every such choice of references, hence on flags by integration. This proves Theorem 1.

If density is desired, restrict the generic subobject systems to the rank closures of the finite-height subobjects in each ambient power. They are closed under sums and intersections by (7) and continuity of the operations. They are also closed under projections by the exact cut, and under the structural inverse images and linear maps by the fixed scalar graphs. Use the relation category generated by these rank closures in every arity, not all unrestricted morphisms between the retained objects. The same specialization and height apply. Finite-height flags are dense by first quantizing and then approximating their finitely many levels, taking cumulative sums to keep the chain nested. This does not claim that the unrestricted ultraproduct has this density.

## 5. How much of a moving prime sum can the system detect?

There is an exact answer, independent of the chosen representatives. For $H>0$ put
$$
 \begin{aligned}
 P_j(H)&=\sup\left\{\sum_p w_{jp}d_{jp}(t_p):
              t_p\ge0,\ \text{finite support},\
              \sum_p w_{jp}t_p\le H\right\},\\
 P(H)&=\lim_{\mathcal U} P_j(H),\qquad
 P(\infty)=\sup_{H<\infty}P(H).
 \end{aligned}                                                       \tag{8}
$$
This uses only bounded-window tests. It is finite at fixed $H$ since $P_j(H)\le mH$.

**Theorem 2.** For any pair $U,V$, $P(H)$ is the largest weighted excess attainable by choices (2) with finitely many windows and $\sum_v n_v t_v\le H$. It is attained at one place of weight one and width $H$. There is **one choice of a place** of weight one for any countable list of pairs, on which the supremum of excess over finite widths is exactly $P(\infty)$ for every listed pair. In particular (7) holds with $P(\infty)$ in place of its local sum.

**Proof.** Changing the representatives changes (5) at depth $t$ by at most $2t$ times the sum of the two normalized rank distances. Indeed both the target rank and the reduced image length obey the corresponding bound with constant $t$, by contraction of primitive reductions. Thus (8) descends to classes, even though the ultralimit of the untruncated sum need not.

For each prime put $\theta_{jpv}=n_v a_{jpv}/(e_{jpv}w_{jp})$, zero on unused primes. By (2) their sum over $v$ is at most one. For any finite family of windows concavity of $d_{jp}$, using depth zero for the remaining mass, gives
$$
    \sum_v\theta_{jpv}d_{jp}(e_{jpv}t_v)
                  \le d_{jp}\!\left(\sum_v\theta_{jpv}e_{jpv}t_v\right).
$$
The depths on the right have total price $\sum_v n_v t_v$. This proves the upper bound. Conversely take nearly optimal finite vectors in (8) at each stage, within $1/j$, increasing a depth to spend the entire budget. On their positive support put
$$
                  e_{jp}=t_p/H,\qquad a_{jp}=w_{jp}e_{jp}.
$$
These define one place with the desired value.

For simultaneous detection enumerate the requested pairs together with all positive integer budgets as a list indexed by $i\ge1$. For each of the first $j$ requests use the preceding construction with depths per unit time $e_{jp}^{(i)}$. Take $e_{jp}=\sum_{i\le j}2^{-i}e_{jp}^{(i)}$, increasing one component if necessary to have $\sum_p w_{jp}e_{jp}=1$, and put $a_{jp}=w_{jp}e_{jp}$. Request $i$ with budget $H_i$ now gets at width $2^iH_i$ at least its optimal limiting excess. Apply the upper bound and take suprema. This proves the assertion. This place is chosen subject to the budget (2); it need not be possible to add it to an existing slate that has exhausted that budget.

### Exact loss at slopes tending to zero

Write $\sigma_{jp,l}=d_{jp}(l)-d_{jp}(l-1)$ for $l\ge1$. For $x>0$ define
$$
            B_j(x)=\sum_p w_{jp}\#\{l:\sigma_{jp,l}>x\}.
$$
Then
$$
 \begin{aligned}
 P(H)&=\int_0^m\min\{H,\lim_{\mathcal U}B_j(x)\}\,dx,\\
 P(\infty)&=\lim_{\epsilon\downarrow0}\lim_{\mathcal U}
         \sum_{p,l} w_{jp}(\sigma_{jp,l}-\epsilon)_+.                \tag{9}
 \end{aligned}
$$
For the second identity use representatives of finite limiting total price, in particular minimizing representatives when $h(U)+h(V)<\infty$. The first holds without this extra condition.

Indeed each band is a segment of cost $w_{jp}$ and marginal return $\sigma_{jp,l}$. On a finite list fill the largest slopes first, taking a fraction of the last segment, and breaking ties within each prime in order. This respects the initial-segment constraint by concavity. Integrating counts above $x$ gives the finite version of the first formula. Increase finite lists of primes and initial bands to exhaust all. Bounded monotone functions of $x$ on $[0,m]$ admit upper and lower mesh sums differing by at most the mesh times their range. Hence the ultralimit passes through the integral after capping at $H$. For the second formula use monotone convergence in $H$. On $[\epsilon,m]$ the counts are bounded on an ultrafilter member by a constant divided by $\epsilon$, since $\sum w_{jp}\sigma_{jp,l}$ is bounded there. Use the same mesh argument on this shorter interval and let $\epsilon$ decrease.

Equivalently, if the full limiting total price is finite, form the finite measures
$$
            \eta_j=\sum_{p,l}w_{jp}\sigma_{jp,l}\,\delta_{\sigma_{jp,l}}
$$
on $[0,m]$, omitting zero terms. Then $P(\infty)$ is the mass of $(0,m]$ in the weak ultralimit of these measures. This follows by testing the continuous functions $(1-\epsilon/x)_+$ extended by zero at zero. For the chosen representatives with finite limiting total price, the missing price is exactly the atom at zero in that limit. The bounded-window quantities and $P(\infty)$ are intrinsic to the limiting pair; the full finite-stage total price and hence the missing atom need not be independent of representatives. The calculation distinguishes the effect of small ranks from the effect of many different primes.

The same assertions about the budget and (9) apply to the loss of a coordinate projection on $U$, by taking $V$ the entire block killed by that projection. The sum $U+V$ is then the direct sum of $V$ and the projected image. In particular
$$
            h(\ker(\pi|U))+h(\pi U)+P(\infty;U,\ker\pi)\le h(U),      \tag{10}
$$
with the kernel viewed in the corresponding coordinate rows. Extra zero rows do not change height. This agrees with the graph mechanism of [the specialization and determinant proposition](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L3646-L3692).

## 6. Two different phenomena

**Many primes, full recovery.** Take $k_j=1$ and $j$ distinct primes $P_j$. Choose $C_j>j^2\max_{p\in P_j}\log p$, let $m_{jp}=\lfloor C_j/\log p\rfloor$ and take
$$
             s_j=j C_j,\qquad b_j=\prod_{p\in P_j}p^{m_{jp}} .
$$
Let $U_j$ be the line $(1,b_j)$ on the free unit, and $V$ the first axis. Both are generated even if the basic system has many more marks. The scalar log covolume $\frac12\log(1+b_j^2)$ gives $h(U)\le1$. For this pair $d_{jp}(t)=\min(t,m_{jp})$ at the listed primes, zero elsewhere. Any one prime, even selected anew at every stage, contributes at most $1/j$ to the normalized total. Yet the depths $m_{jp}$ have joint cost at most one and return tending to one. Hence $P(1)=1$ and $h(U)=1$ by (7). The contribution is attained at a single measured place combining the primes. Taking a sum of the individual limiting prime contributions would miss it entirely.

**One prime, loss of the full price.** Take $k_j=j$, $s_j=j\log 2$ and let $U_j$ be a graph on the $j$ copies with first entry $2^{j^2}$ and all other entries zero. Use the first coordinate block as $V$. The normalized total loss at two is one. But the pair differs in normalized rank distance by only $2/j$ from $(V,V)$, and the only positive band slopes are $1/j$. Thus $h(U)=P(\infty)=0$. This explains both the infimum in (1) and the need for the order of limits in (8).

These results concern real-length windows and height. In particular an element of $\mathbb Z$ fixed through the sequence has zero normalized price. The scaled category does not by itself recover the unscaled $p$-primary information or an arithmetic structure of residue characteristic $p$ at an averaged place. Such data must be retained separately when the application uses them.


[Finite checks](../../computations/check_moving_prime_windows.py) verify both directed gaps and the line-intersection excess on 500 rational phase grids. They also compare (9) with exhaustive allocation at 600 budgets with rational band data, including the simultaneous construction. The general theorems are paper proofs.

Two concrete tests are the [scaled Hadamard graph](exact-scaled-hadamard-height.md) and the [zero-amplitude tagged refinement](zero-amplitude-tagged-refinement-test.md). They distinguish ordinary fixed charges, nonzero limiting arrow ranks, and amplified local charges.

The [local elliptic pair-pass comparison](elliptic-pair-pass-quotients-at-three-and-five.md) is a test of retaining the first-scale arrows alongside this logarithmic scale. A fixed vertical torsion module and a primitive free obstruction line behave differently after normalization.

The [common-lift minimizer test](elliptic-common-lift-minimizer-test.md) identifies the next variational step used by the released proof. The first-side minimizer and its cut inequality already follow in this arithmetic system; the asserted lift must carry that minimizer to the minimizer over the entire target cone.
