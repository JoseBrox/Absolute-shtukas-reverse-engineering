# Directional symmetries and the full cost of group products

**AP-007.22d.** To bound a copying gain one can choose a **different group action in each direction**, even at a single site. For the tensor of an ordered product of $q$ elements of a finite group constrained to equal the identity, with sites in convex cyclic order, the exact gain is $(q-1)W(K)\log|G|$. This includes the second $\log|G|$ in a single multiplication with three legs. No normal subgroups, commutativity or restriction on the residue characteristic is needed. We also give the criterion for applying this argument inside another array, and explain the limitation for flags.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7329d5a42f1fcc71124a42527d440bd0f7b21924/research/foundations-rebuild/directional-symmetries-and-the-full-cost-of-group-products.md).*

## 1. The directional inequality

Let $T\ne0$ be a tensor with finitely many legs at positions $x_i$ in the plane. Write $C_K$ for repetition of each leg at the translates by $K$, using the coefficient once. Use a price $\Pi$ satisfying the three rules of [7d §1](integral-contractions-in-euclidean-space.md#1-assumptions-and-finite-prices), with trivial or nontrivial scalar valuation. Write $h_K$ for the support function and $W(K)=\tfrac12\int h_K(u)\,du$, with $du$ arc length on the unit circle. Use $0\in K$, $K$ compact convex. The copy prices and derivatives
$$
      g_{\Pi,T}(K)=\lim_{t\downarrow0}
                 \frac{\Pi(C_{tK}T)-\Pi(T)}{t}
$$
use the continuous extension from finite sets in [8g §4](the-full-copying-gain-in-the-height-bound.md#4-a-common-shape). The same convexity and continuity proof works for $\Pi$ by 7d §2, integral erasure and the ordinary bound for a further copy of a readable symbol. In particular the derivative is bounded above by every positive secant.

At leg $i$ suppose we have a finite menu of actions. Each is by permutations on the separate leg alphabets, optionally with diagonal unit factors at the acted-on legs, preserving the tensor and transitive on the $d_i$ active symbols of leg $i$. Use the actual copies of each **individual** leg, even when several meet at one site. For an action $A$ write $D_A$ for the other legs on which it acts, counting even a diagonal change. Define
$$
 \Omega_i=\bigcup_{A\text{ available at }i}
       \{u:\ u\cdot x_i>u\cdot x_j\ \text{for all }j\in D_A\}.
$$
An empty menu gives the empty set. An action moving only $i$ gives the whole circle. Then
$$
 \boxed{\quad g_{\Pi,T}(K)\ \ge\
           \tfrac12\int h_K(u)\sum_{i:u\in\Omega_i}\log d_i\,du .\quad} \tag{1}
$$
The strict tests involve only the sites of the chosen action. Arbitrary inactive sites may project higher. There is also the universal upper bound, for $N$ nonzero entries,
$$
             \Pi(C_KT)-\Pi(T)\le W(K)\log N.                         \tag{2}
$$
Indeed in the added displacement configuration all old legs at a given translate meet, so one common assignment tag of size $N$ supplies the translated pattern of indices. For nontrivial valuation, the displacement pattern has to be used with coefficient one on the support. We give the precise justification next.

## 2. Proof

For (2) first take finitely many translates. At scale $t$ move each repeated leg from $x_i+tk$ to $tk$. The total transport cost is bounded independently of $t$. At the new positions, the common tag on $tK$ can be mapped to the required indices at each site. Insert the actual coefficient on just one copy after dividing all coefficients by an entry of least valuation, and restore the scalar. Thus the price is at most $tW(K)\log N+O(1)$. By convexity the secant from zero to one is bounded by the asymptotic slope. Finite approximation gives (2).

For (1) use the localized transitive tap inequality [11c (5)](copying-two-chains-with-a-shared-matrix.md#2-symmetries-and-a-displacement). It gives, for a further copy of leg $i$ at $y$, an increase of at least
$$
     \tfrac12\log d_i\int (u\cdot y-h_S(u))_+\,du ,                  \tag{3}
$$
where $S$ contains the sites of the action including the source and all previous copies of the moved legs. The proof in [4a §2](copying-from-the-hub-derivative.md#2-a-lower-bound-for-adding-a-transitive-tap) uses only integral permutations, the sum bound, recovery by coordinate maps and position convexity. It hence applies at either valuation. Unit factors are harmless. In the mixing proof the conditional action on the old legs includes these factors, and the inverse is integral too. The permutations on the new taps carry no factors. This is the same check as for the signed action in [8g §2](the-full-copying-gain-in-the-height-bound.md#2-the-binary-calculation). The active set includes every site where a factor is applied. In case of an infinite group one may sample representatives of its finite image on the alphabets, since the argument needs just the uniform images of individual symbols. Every action extends to every intermediate array by the same permutation on all copies of each affected leg, with the factor still applied just once.

We explain why (3) can use *different* actions as the same leg grows. First fix $i$ and a compact subset $F_i\subset\Omega_i$. Cover $F_i$ by finitely many open arcs, on each of which one action works with a fixed positive margin for all of its comparisons. Such arcs exist also when $D_A$ is empty, with the margin requirement then void. Choose $\eta>0$ small enough that every point of $F_i$ and its whole $2\eta$-neighborhood lie in one such arc. Empty sets may simply be skipped.

We may suppose $K$ has interior with $0$ inside, and a unique outer unit normal at each boundary point. Indeed $K+\epsilon\mathbb B$ has these properties for a closed unit disk $\mathbb B$, by uniqueness of the nearest point in $K$ at a point of the new boundary. Pass to the limit by continuity. For every $v\in\partial K$ the directions satisfying
$$
                         u\cdot v\ge h_K(u)-\alpha
$$
have diameter less than $\eta$ for some $\alpha>0$ uniform in $v$. Otherwise compactness gives two distinct normals at one point. Use a sufficiently fine finite net $V\subset\partial K$ so that $h_V\ge h_K-\alpha/3$.

At leg $i$ grow the translates in layers $t(j/m)V$ for $j=1,\ldots,m$, one point at a time. Always retain zero. Write $h_{\rm old}$ for the current support of the displacement set divided by $t$. At step $j$ and point $v$ the increment in this support is
$$
                \Delta(u)=\big((j/m)u\cdot v-h_{\rm old}(u)\big)_+.
$$
Since $h_{\rm old}\ge ((j-1)/m)h_V$, for all $j$ above a fixed $j_0$ the directions where $\Delta>0$ have diameter less than $\eta$. Indeed there $u\cdot v>(1-1/j)h_V(u)$, so take $j_0$ with $\max|h_V|/j_0<\alpha/3$. The choice of $j_0$ is independent of $m,t$.

If the increment meets $F_i$, select an action valid throughout the increment by the arcs above. For $t$ sufficiently small every tap of every other moved leg, even one already extended by all of $tK$, projects strictly below $x_i$ on that increment. Consequently (3) pays at least
$$
                         \tfrac t2\log d_i\int_{F_i}\Delta(u)\,du .
$$
If the increment misses $F_i$ or we are in the first $j_0$ layers just use erasure. Carry this out for the finitely many legs in any order, with $t$ small enough for all of them. The full copying tensor contains all the taps. Sum the increments, divide by $t$ and let $t\downarrow0$. The unpaid initial support is at most $(j_0/m)\max|h_V|$ per direction. Let $m\to\infty$, refine the nets to the boundary and exhaust each open set $\Omega_i$ by compact subsets. This proves (1).

One may also append the taps for several observables of a single leg separately when they are factors of an alphabet identification and all the actions are permutations of the separate factors. An action which requires a higher observed symbol for its implementation at a **different** site cannot simply be counted as fixing that site.

## 3. Exact gain for a group around a polygon

Take any finite group $G$ of order $d$. In $q\ge2$ legs impose
$$
                      x_1x_2\cdots x_q=1_G,\qquad x_i\in G .
$$
Use coefficient one. We allow also the following twists. Let $[x][y]=\alpha(x,y)[xy]$ be an associative normalized twisted group algebra with nonzero unit coefficients, where $[1_G]$ is the identity. Take as tensor coefficient the coefficient of $[1_G]$ in $[x_1]\cdots[x_q]$. Unit here means valuation zero for the price in use. In the arithmetic application use roots of unity.

Place the legs in boundary order on a convex polygon $P$, allowing limits, including repetitions, segments and points. Then for **every** $K$
$$
           \boxed{\quad \Pi(C_KT)-\Pi(T)=(q-1)W(K)\log d.\quad}      \tag{4}
$$
In fact this holds for any support of size $d^{q-1}$ in $q$ alphabets of size $d$ with the pair actions below.

First use a strictly convex polygonal ordering, meaning all the sites are distinct vertices and each interior angle is strictly less than $\pi$. Each neighboring pair admits actions changing $(x,y)$ into $(xg,g^{-1}y)$ and fixing all other indices. In the twisted case insert the unit factors from replacing the corresponding basis vectors by $[x][g]$ and $[g]^{-1}[y]$. The product stays unchanged. Equivalently for the coefficient array use the inverse transpose actions, with the same permutation parts. For the last and first leg use cyclic invariance. Indeed the coefficient of the identity is a trace since $\alpha(g,g^{-1})=\alpha(g^{-1},g)$ by associativity. The finite family of permutations suffices for mixing, or one may take the group generated by these symmetries. On each pair the action is separately transitive and supported on its two legs.

For a generic direction every vertex except the unique minimum has a lower neighbor. This follows from the tangent cone of a polygon at a vertex, generated by its two incident edges. Thus (1) gives at least $(q-1)W(K)\log d$. This holds also on a pair of distinct sites. The secant and (2) give equality. For geometric limits in the sites use the **finite** gain identity first, by transport continuity at fixed finite $K$, and then continuous extension in $K$. Translating $K$ costs nothing.

For the simultaneous laws in [22c](simultaneous-comparison-at-fixed-polynomial-multiplicities.md), take the twists to be roots of unity. Then at each supported local price and every scale
$$
                         P_\lambda(T)=H(T)=W(P)\log d.              \tag{5}
$$
Indeed $2h_\infty(T)=(q-1)\log d$. Thus (4) and [8g (1)](the-full-copying-gain-in-the-height-bound.md#1-statement) force zero expected loss at each scale. The loss is nonnegative and continuous on the support, hence zero there. This deduction also applies to the more general pair-action tensors just described with root-of-unity entries on the support, giving equality with their geometric price.

To compute $H$ in the twisted case, over $\overline{\mathbf Q}$ the algebra is a sum of matrix blocks of sizes $d_\rho$, with $\sum_\rho d_\rho^2=d$. Indeed average any projection onto a submodule by conjugating by all basis units. The scalar factors cancel under conjugation, giving complete reducibility, and apply the split semisimple algebra theorem. The functional extracting $[1_G]$ is $1/d$ times the trace of left multiplication, by the basis permutations. On a matrix block it is therefore $d_\rho/d$ times ordinary trace. Hence by invertible geometric basis changes the tensor becomes a direct sum of cyclic matrix traces, up to nonzero block factors. Each trace uses one wire of size $d_\rho$ on every edge, of total price $2W(P)\log d_\rho$. The direct sum rule gives (5) at positive width and coincidence gives it at width zero. All Fourier or block changes in this computation are geometric. In particular (5) includes primes dividing the group order.

Combining (4) and (5) computes every copied price as well. The two independence counts of an ordered multiplication are both recovered already in its **original group bases**. The block decomposition above computes the geometric price only; it is not an allowed integral basis change in the local computations.

## 4. In a projected matrix test

Here is a version allowing shared coefficients and additional legs. Project a power of an array to prescribed row and column counts as in [11c §1](copying-two-chains-with-a-shared-matrix.md#1-statement). Denote the two log numbers of active tag sequences per slot by $R,I$, and the power by $N_0$. Suppose there is one tag at each site, column on the cloud, row at the hub. Suppose the data besides tags are in several families. Family $j$ has $q_j\ge2$ separate legs of alphabet size $d_j^{N_0}$ at sites in convex cyclic order, with the following properties.

* Simultaneous slot permutations act on the whole array and are transitive separately on the active row and column tags.
* At every neighboring pair of a family there are symmetries supported there, fixing the tags and all other data. They permute each of the two leg alphabets, possibly with unit factors. The permutations and factors may be **controlled by the tag at their own site**. For each fixed tag at either site the resulting action is transitive on the data there. Use a finite action group, or lift from its finite permutation image as in §3.

Then the **same** array satisfies
$$
     \frac{\Pi(C_KT)-\Pi(T)}{N_0}
         \ge W(K)\left(\min(I,R)+\sum_j(q_j-1)\log d_j\right).      \tag{6}
$$
In (6) allow a limiting placement if these hypotheses are available on approximating configurations. In particular copies whose controlled action needs a tag must have that tag available in the approximating configurations too.

First add all tag taps. Slot transitivity and (3) pay at least $N_0\min(I,R)W(K)$ by telescoping the width of the whole set to that of its Minkowski sum with $K$. This is the tag calculation in [PRODUCT42](copying-the-anchors-of-ordered-product-digits.md#2-exact-hub-charge-copying). For the derivative apply it with $tK$. Then grow copies in each data family by the proof of (1). For a conditional permutation, place the tag at each intended new tap beforehand, possible by free copying on the hull of the tag taps. At the old sites the conditional action is an ordinary permutation on the pair consisting of tag and data, with any unit factor applied at one original occurrence. It fixes the tag. A new copy in the mixed-tap proof is the image of the data by the selected permutation at that tag. Uniform group elements send each fixed data symbol to a uniform one **given the tag**, and the decoding lists can be chosen simultaneously for every sequence of tags and data. Indeed their number in an auxiliary power is at most exponential and each list fails on a fixed input and message with probability at most $1/2$, as in 4a §2. At the decoding coincidence read the original data and their tag by moving an extra copy of that pair with the source, with cost tending to zero in the displacement parameter of 4a. This establishes (3) for the data alphabet size, with only the sites of the pair and their affected copies active. The tags alone at other locations need no action. The angular calculation in §3 now gives (6) by the secant bound.

For an untwisted full product $v=a z$ at three sites, one can therefore charge $2\log|G|$ even in the presence of the row and column tags. More generally (6) is a test of the actual controlled actions, whether or not a group multiplication was used to present the array.

### Why different flags require more

Take the additive group $\mathbf F_2^2$, one row and a column tag $i$ at the nonhub sites. At the anchor see $a\in\mathbf F_2^2$, at two distinct further sites see single bits $t_1,t_2$, and at the hub see
$$
                   v=a+t_1 u_{i1}+t_2 u_{i2}
$$
for an ordered basis in each column. Suppose for each $j$ the vectors $u_{ij}$ take at least two values as $i$ varies. This is possible already by cyclically listing the three nonzero vectors and using consecutive pairs.

There is **no** transitive permutation action on bit $j$ supported just on that site and the hub, even with its own tag available. A permutation of that bit is a translation by some $c_i$. The hub permutation must then act on every $v$ by adding $c_i u_{ij}$ since $a$ is unrestricted. It is the same permutation for all $i$, forcing every $c_i=0$. Even allowing the two bits to move together without the hub and anchor gives only the identity on the bits by uniqueness of the basis expansion. In contrast each bit can move together with the anchor. With the anchor at the left of both bit sites this last action does not see either bit as highest when projecting toward the left.

Thus the full angular gain (4) for a single multiplication cannot be assigned independently to split digits in different column bases by that pair-action argument. This is an obstruction to the specified test of symmetries with the stated tags, so the hub is not allowed a new column tag and the action remains on the indicated legs. It gives no strict upper bound on the actual copying gain. The sharp two-ended determinant problem remains open in general. Paper proof.
