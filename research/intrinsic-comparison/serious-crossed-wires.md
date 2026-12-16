# CP-S18-W. The exact price of pairwise interactions on crossing wires

16 December 2026 · Support · F0.7b · [Original note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/34ca5f277db074f30787729f53ee217f60adce68/research/intrinsic-comparison/serious-crossed-wires.md) · [Main audit and scope](../../checkpoints/CP-118-small-primes-and-crossings.md)

For the $3$ by $4$ rectangle in the question of [Serious Integers, wave 23, §1.4](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-23/fable52_w23_track2_dreaming_e5r5.md), **every cold plane price** has
$$
 H\left(\sum_{x,y=0}^1 M_{xy}e_x e_y e_x e_y\right)=10\log 2
 \qquad\text{if all four } M_{xy}\ne0.
$$
This includes the cluster matrix $M_{xy}=(-1)^{xy}$ over the ground field itself. The height axiom, descent and a finite-place approximation argument are unnecessary. This strengthens the [wave 24 price bound](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/crossed_wires/audit.md) for this geometry. The proof uses translated copies and auxiliary sites. It leaves the same-site restriction and degeneration rates as separate problems.

## 1. Hypotheses and statement

Take a price $P$ on arrays in the plane over a field $K$ with an ultrametric absolute value, possibly trivial. Use natural logarithms. We use only the following rules.

1. Nonzero tensors have finite price, products add and translation preserves price. Multiplying by $c\ne0$ adds $\log|c|$.
2. Matrices at grouped sites with entries of absolute value at most one cannot increase the price. Auxiliary labels are allowed. A two-point identity of size $m$ costs the distance times $\log m$.
3. For the upper estimate with valuations we use folding on a fixed set of sites of width $W$. A sum of $n$ tensors has price at most the maximum price plus $W\log n$.

These hold for [OpenAI's plane prices](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Defs.lean#L37-L76), in particular the cold ones. The full translation consequence is [Joint/Convex, lines 17–69](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/Joint/Convex.lean#L17-L69). We use that theorem as input when translation is not explicitly assumed. For the two-point formula, unit simple tensors have value zero by local equivalence to the unit. Tag the terms at both endpoints and use the direct rule and the [Gaussian width normalization](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Tensor/Flat/Defs.lean#L29-L35). The expected positive projection of a displacement is its length divided by $\sqrt{2\pi}$. At a single site send the unit to the entire indicator and extract any unit coordinate. For folding, tag at all sites, use the direct rule and forget the tags. A label of size $m$ can be moved a distance $L$ for an upper charge $L\log m$ by adjoining an identity and contracting at the old end. Arbitrary permutations and tensoring multiple matrices at a common site are allowed by the [layout rules](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Tensor/Layout.lean).

Take $d$ wires, endpoints $a_i,b_i$, displacement $v_i=b_i-a_i$, length $L_i$, finite nonempty alphabets $X_i$. Use a graph on the wires. Pair functions $f_{ij}(x_i,x_j)$ occur for each edge $i<j$, and unary functions $f_i(x_i)$ at the vertices. Define
$$
 f(x)=\prod_i f_i(x_i)\prod_{ij} f_{ij}(x_i,x_j),\qquad
 T_f=\sum_{x} f(x)\bigotimes_i(e_{x_i}^{a_i}\otimes e_{x_i}^{b_i}).
$$
Labels at coincident sites are grouped. Suppose $f$ is not identically zero. For any probability law $\nu$ supported where $f\ne0$, put
$$
        J(\nu)=\sum_i L_i\operatorname{Ent}(\nu_i)+\mathbb E_\nu\log|f|.
$$

**Theorem.** At arbitrary positions $P(T_f)$ is at least the maximum of $J$ over product laws supported where $f\ne0$. If for every edge the two closed segments meet, then
$$
 \boxed{\quad\max_{\nu\ {\rm product}}J(\nu)
            \ \le\ P(T_f)\ \le\ \max_{\nu}J(\nu).\quad}               \tag{1}
$$
In particular, under this intersection condition, if $f$ has full support and $\log|f|=c+\sum_i g_i(x_i)$, then
$$
 P(T_f)=c+\sum_i L_i\log\sum_{x_i}\exp(g_i(x_i)/L_i)
$$
with the maximum of $g_i$ at length zero. This follows by separate entropy maximization, since the product of the marginals has the same objective. With trivial valuation or unit entries the answer is $\sum_i L_i\log|X_i|$.

## 2. Restricting translated copies

For two wires place $R^2$ copies at displacements $iv_1+jv_2$, $0\le i,j<R$. Connect the first wires end to end along rows and the second along columns by ordinary equality contraction. Each surviving word has a single completion. The coefficient is $\prod_{i,j}f(x_j,y_i)$, determined by the two lists of letter counts. To retain almost the entire price one must fix these counts without gathering an entire side of length $O(R)$ at a single site.

Here is the quantitative construction for all $d\ge2$. Fix a product law with marginals $\pi_i$ and restrict each alphabet to its support. Every remaining joint entry is nonzero. Use $R=r^2$ for a large integer $r$ and copies indexed by $n\in\{0,\ldots,R-1\}^d$, at displacements $\sum_i n_i v_i$. Distinct abstract sites mapping to one physical point cause no difficulty since the indices stay separate. Contract consecutive ports in direction $i$ by equality. The output has $R^{d-1}$ long wires of family $i$, length $RL_i$, labelled by arrays $x_i(n_{-i})$ where $n_{-i}$ omits coordinate $i$. Its coefficient is
$$
                         \prod_n f((x_i(n_{-i}))_i).
$$
Each internal letter is forced along its line. This identity holds over any field, including when geometric ports coincide.

For each family partition its transverse box into cubes of side $r$. In each cube move the starts of its wires to the start at the least corner and the ends to the corresponding end. Each move has length at most $r\sum L_i$. The total added price is at most
$$
               2rR^{d-1}\Big(\sum L_i\Big)\Big(\sum_i\log|X_i|\Big).
$$
It is $o(R^d)$. These moves leave an identity between the grouped ends for the unrestricted letters, with the original joint scalar on every array. The ends of each group are still separated by $RL_i$.

**Fixing line counts.** In a transverse cube choose a set $\mathcal A_i$ of arrays on its $r^{d-1}$ positions with the following properties.

* For each coordinate line and letter, the count is constant across the set. Every line frequency differs from $\pi_i$ by $o(1)$ uniformly.
* $\log|\mathcal A_i|\ge r^{d-1}(\operatorname{Ent}(\pi_i)-o(1))$.

To see this, draw independent letters with law $\pi_i$. For a fixed letter on a line, Markov's inequality applied to the exponential of the centered sum gives tail at most $2\exp(-2r^{1/2})$ for frequency error $r^{-1/4}$. Indeed the log moment generating function of a centered indicator has second derivative a Bernoulli variance at most $1/4$ under tilting, so it is at most $t^2/8$. The union bound over $(d-1)r^{d-2}|X_i|$ tests tends to zero. Each such typical array has probability at most $\exp(-r^{d-1}(\operatorname{Ent}(\pi_i)-o(1)))$, by its overall frequencies on the positive support. The number of line-count lists is at most $(r+1)^{(d-1)r^{d-2}|X_i|}$. Restrict to a largest class. For $d=2$ this is simply the usual type class.

At both ends of each grouped wire keep exactly $\mathcal A_i$ and relabel its elements by a common alphabet. The entire coefficient is now one nonzero scalar $c_R$. Indeed on the slice with all coordinates except $n_i,n_j$ fixed, the joint counts of $x_i,x_j$ are the outer product of their two line-count vectors. Each full line is a concatenation of the short lines already fixed. Unary counts are fixed too. This proves constancy and
$$
           R^{-d}\log|c_R|\longrightarrow\mathbb E_{\otimes\pi_i}\log|f|.
$$
The output after restriction is exactly $c_R$ times a product of $(R/r)^{d-1}$ wires per family of size $|\mathcal A_i|$. Product additivity bounds its price above by $R^d P(T_f)$ plus the displayed movement cost. Dividing by $R^d$ proves the lower estimate. For $d=1$ restrict the $k$th power to one type tending to $\pi_1$. Its coefficient is constant, and the log of its size divided by $k$ tends to the entropy by the factorial formula. This proves the same lower estimate.

The pair factorization is used in the slice argument. For a general three-way factor the three lists of line counts need not fix the joint counts. This proof assumes no unproved assertion about such interactions.

## 3. Upper bound and consequences for the project

At each interaction choose one intersection point on the two segments. Subdivide every wire there in order, inserting equalities on the two sides. Multiply the entry at each interaction by its pair coefficient. Each original letter travels unaltered and the total length on its wire is unchanged. For unit coefficients this proves the required upper bound immediately. Collinear overlap, repeated points and zero lengths are allowed by grouping the operations at that point.

For general valuations take the $k$th power and group the terms by all unary and edge empirical distributions of the $k$ words. The number of groups is polynomial in $k$. Skip empty and zero groups. For each realized compatible list there is a joint empirical law $\nu$ on the support. Route along wire $i$ only words of its specified unary type, at cost at most $k L_i\operatorname{Ent}(\nu_i)$ by the multinomial bound. Check the prescribed edge types at the interaction points. Every accepted edge contributes the same product of its $k$ coefficients and every rejected edge contributes zero. The unary factors work the same way. Push the product scalar outside the construction, charging $k\mathbb E_\nu\log|f|$ just once. The remaining checks are zero-one maps. Every surviving tuple has a unique completion. Fold these tensors on the original endpoints, divide by $k$ and let $k$ grow. This proves the upper bound in (1).

**Rectangle.** For $M=\left(\begin{smallmatrix}1&s\\s&1\end{smallmatrix}\right)$ the cold answer is $10\log2$ at every $s\ne0$, with $7\log2$ at zero by the four-site direct rule. For the latter the width of the rectangle is the sum of its sides $4+3$, by separating the two Gaussian coordinate maxima. The cluster matrix also has full support in characteristic two. For $s\ne0$ with nontrivial valuation, the lower bound is the best product-law expression and the upper bound is at most $10\log2+\max(0,\log|s|)$. Equality of those two bounds is not asserted.

**Local slope charges.** Use the [CP109-P notation](adelic-bodies.md) on the coefficient arrays of [CP110-P](planar-selection.md). For any product law as in (1), choose equal and opposite vectors at the endpoints of each wire of norm at most $\operatorname{Ent}(\pi_i)$. For the resulting slope $u$ the lower bound at arbitrary positions gives
$$
                   c_v(u)\le -\mathbb E_{\otimes\pi_i}\log|f|_v.
$$
For an integral array this puts $u$ in the cold body and bounds every draw's charge. At full support with all coefficients units at $v$ the charge vanishes, using the zero placement for the reverse bound. At crossing placements with trivial valuation the uniform marginals and vectors parallel to the displacements give a supporting slope. In particular at the cluster all these charges vanish at **every** finite place, including two. This evaluates a test on the actual same arrays without choosing an extension or a lattice independently at each power.

**Removal test.** A price defined only on a fixed rectangle has no obligation to accept this construction. The price has to see the translated layouts and all the local equality maps. The resulting identity is compatible with [CP105-P](hall-crossing-obstruction.md), which excludes a different proposed regularization on the unweighted product itself. Neither the identity nor the local support calculation controls the projection torsion of [CP117-P](harmonic-projection.md).
