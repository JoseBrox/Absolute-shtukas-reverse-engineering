# A cut formula for finite group relations

**AP-007.24s.** The [Gaussian cut formula of OpenAI for abelian codes](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6990-L7397) holds for subgroups of products of **arbitrary finite groups**, including at valued prices. We work on the original sites. The proof uses the freedom to move symbols while fixing the preceding alphabets pointwise. It also gives bounds when the resulting orbits do not cover the allowed continuations.

## 1. Subgroups

Let $C\le\prod_{j\in J}G_j$ with each $G_j$ finite. Use standard bases over any field and any price $\Pi$ of [7d §1](integral-contractions-in-euclidean-space.md#1-assumptions-and-finite-prices), with trivial or nontrivial scalar valuation. At positions $x_j$ in any Euclidean space of positive dimension set
$$
       T_C=\sum_{c\in C}\bigotimes_j e_{c_j},\qquad
       S(u,t)=\{j:u\cdot x_j>t\}.
$$
Write $\pi_S$ for projection onto $S$, and use natural logs. With $g$ a standard Gaussian vector one has
$$
 \boxed{\quad \Pi(T_C)=
   \tfrac{\sqrt{2\pi}}{2}\,\mathbf E_g\int_{\mathbf R}
       \log\!\left(\frac{|\pi_S C|\,|\pi_{J\setminus S} C|}{|C|}\right)\,dt,
                  \qquad S=S(g,t). \quad}                            \tag{1}
$$
The quotient in parentheses is the rank of the indicated flattening in every characteristic. Further, for **every** nonempty compact convex $K$,
$$
             \Pi(C_KT_C)=\Pi(T_C)+W(K)\log|C|.                          \tag{2}
$$
The notation $C_K$ means repetition of each symbol at all translates by $K$, using the coefficient once. Both statements also hold for left or right cosets by local permutations. No choice of generators or series of quotients enters the formula.

## 2. A bound for arbitrary arrays

Take the notation and width normalization of [24r §1](an-entropy-formula-for-finite-copies.md#1-the-formula). In particular $M$ counts the nonzero entries of a nonzero tensor $T$. Group all indices at each distinct site into one leg, omitting unused symbols. This grouping preserves both the original and copied prices. For almost every unit direction $u$ order the legs by decreasing projection. For each realized strict order and each leg $j$, choose a group of symmetries of $T$ acting by monomial matrices with unit entries on each leg, **identity on every earlier leg**. Here unit refers to valuation zero, and identity includes the diagonal factors. A trivial group is allowed. Let
$$
 d_j(u)=\min_{a_j}|\operatorname{Orb}(a_j)|,\qquad
 b(u)=\sum_j\log d_j(u)
$$
for the chosen actions. The groups can differ from step to step. The orbit of an allowed next symbol stays within the allowed continuations of any prefix with which it occurs. Counting the leaves of the resulting prefix tree gives $b(u)\le\log M$.

For $0\in K$ the following bound holds at the given price.
$$
 \int h_K(u)b(u)\,d\omega(u)
    \ \le\ \partial_{t+}\Pi(C_{tK}T)\big|_{t=0}
    \ \le\ \Pi(C_KT)-\Pi(T)\ \le\ W(K)\log M .                       \tag{3}
$$
In particular let $Z$ be the sum of segments in 24r, and put
$$
 E=\max_\mu\{\mathcal I_x(\mu)-\mathbf E_\mu\nu(c_a)
                         -W(Z)(\log M-H(\mu))\}.
$$
Combining (3) and [24r (1)](an-entropy-formula-for-finite-copies.md#1-the-formula) gives a quantitative interval
$$
              0\le \Pi(T)-E\le
               \int h_{Z-z}(u)(\log M-b(u))\,d\omega(u),
                   \qquad z\in Z.                                   \tag{4}
$$
Translations of the copied tensor do not change its price.

## 3. Proof of the direction bound

The last two inequalities of (3) are convexity and the transport bound of [22d §2](directional-symmetries-and-the-full-cost-of-group-products.md#2-proof). We detail the two changes in its first inequality.

First, the localized tap estimate holds with $\log d$ for an alphabet of size $D$ acted on with minimum orbit size $d$. Thus a new record at $y$ earns at least
$$
         \log d\int (u\cdot y-h_A(u))_+\,d\omega(u),
$$
where $A$ includes the source and all active sites, including copies of moved symbols. For $d=1$ use erasure. Otherwise in [4a §2](../intrinsic-comparison/copying-from-the-hub-derivative.md#2-a-lower-bound-for-adding-a-transitive-tap) take $n$ copies, $\lfloor d^n/2\rfloor$ messages and $O(n+1)$ independent lists of group tuples, one tuple per message in each list. Sample uniformly in the finite permutation image and lift each choice to a symmetry. For a fixed input word and fixed message the chance of any collision on that word in a list is at most $1/2$, since each orbit product has size at least $d^n$. A union bound over $D^n\lfloor d^n/2\rfloor$ pairs gives lists permitting unique decoding in at least one list for every pair. The decoding uses the actual input word, so the orbits need not be identified across different inputs. The rest of the mixing proof applies unchanged. Use the independent message only on $A$, implement the corresponding monomial action conditionally there, and leave all other legs fixed. The inverse action is integral, with unit factors applied just once on original copies. The translation, convexity and sum argument costs $o(n)$ for the lists at each fixed small auxiliary displacement, which is then sent to zero.

Second, fix compact subsets inside each of the finitely many open order regions, with positive separation between the chosen subsets of distinct regions. On each, every moved leg other than the chosen source projects below that source by a uniform positive margin whenever such legs exist. Thus one may carry out the layer construction of 22d simultaneously with the specified $\log d_j$ in each region. Here are the details for an arbitrary sphere. First replace $K$ by $K+\epsilon\mathbb B$ for the unit ball $\mathbb B$. It has interior and a unique unit normal at each boundary point. The sets of directions exposing a boundary point to within $\alpha$ have uniformly small diameter for sufficiently small $\alpha$, by compactness. Choose that diameter small enough that any such set meeting a chosen compact subset lies entirely within its order region with at least half the margin. Use a fine finite boundary net with support within $\alpha/3$ of the body.

Grow the taps on homothetic nets at fractions $r/l$ in $l$ layers, retaining zero. On adding a net point $v$ at layer $r$, a positive support increment requires $u\cdot v>(1-1/r)h_{\rm net}(u)$. Outside a fixed initial number of layers this exposes $v$ to within $\alpha$. Thus if the increment meets one of the compact subsets its chosen group applies to the whole increment, once the overall copying scale is small. Other moved legs, with all their taps, then lie strictly below the source there. All groups extend to the intermediate tensors by permuting every tapped symbol along with its source. The localized estimate pays at least the increment integrated over the chosen subset times $\log d_j$ there. Sum over layers and legs and take the derivative. The unpaid initial fraction tends to zero as $l\to\infty$. Refine the nets and exhaust the open regions. Finally let $\epsilon$ decrease to zero, using the ordinary tap bound on each symbol for continuity of the derivative in the body. This gives (3), including in dimension one where the sphere consists of two directions.

## 4. When the bound is exact

Suppose $b(u)=\log M$ for every strict order realized on an open set. Then (2) holds with $T,M$ in place of $T_C,|C|$. It suffices to translate $K$ to contain zero. In any one such order equality in the count of leaves forces every feasible prefix to have exactly $d_j$ continuations at its next step. These continuations form a single orbit under the chosen group. By matching a tuple one coordinate at a time, the generated symmetries act transitively on the support. All entries therefore have a common valuation $\nu_0$. Under the uniform law every prefix is uniform on its image because the numbers of further continuations are constant at each depth. By averaging in the concave formula (1) of 24r the uniform law is a maximizer there. Subtract the now exact gain on $Z$. We obtain
$$
                      \Pi(T)=\mathcal I_x(\mathrm{unif})-\nu_0 .       \tag{5}
$$

In fact (5) is a log rank integral less $\nu_0$. Take any prefix $S$ of a realized order. The groups for subsequent steps act trivially on $S$ and generate a group acting transitively on the support of **each** nonzero row of the flattening with row labels in $S$. To see this, match any two continuations of that row in order. Consequently two row supports are disjoint or equal. On an equal support the rows are proportional, since a monomial transformation carrying one column to another fixes both rows as vectors and multiplies the entries by the same factor. All nonzero rows have the same number $M/|\pi_S\mathcal A|$ of active columns. Hence the number of disjoint supports, which is the rank, is
$$
                  |\pi_{J\setminus S}\mathcal A|\,|\pi_S\mathcal A|/M.
$$
Both projections are uniform, using also the reverse order. Thus the logarithm of this rank equals the mutual information. All cuts outside a null set occur this way.

For the subgroup in §1 and prefix $S$ before step $j$, let the subgroup $\ker(\pi_S|_C)$ act by left translations. This fixes earlier alphabets pointwise. On every active symbol at $j$ its orbit has size
$$
          |\pi_j\ker(\pi_S|_C)|=\frac{|\pi_{S\cup\{j\}} C|}{|\pi_S C|}.
$$
The product telescopes to $|C|$. This works also after grouping coincident coordinates by using the corresponding product groups. Equations (3) and (5) prove (1)–(2), using the Gaussian normalization of 24r. The flattening calculation for any other subset follows by putting it first in an abstract order, since the same actions exist for every order here.

**Scope.** Paper proof. The prefix condition refers to actual symmetries on the entire tensor. An action chosen separately for each value of a remote prefix need not be implementable on the later legs. In particular a separate group law for each column of a marked matrix does not imply (2) for the combined array.
