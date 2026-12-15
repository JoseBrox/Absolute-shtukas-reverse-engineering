# CP105-S. Audit and a strict entropy saving for all fixed stars

[Checkpoint](../../checkpoints/CP-105-star-saving-and-crossing-obstruction.md) · [Proof being audited](arbitrary-star-laws.md) · [Newton theorem](newton-jets-and-vanishing.md)

**Verdict.** The proof of CP104-S/H survives the checks below on the stated fixed-star domain. This is a mathematical recheck, including a separate read-only review, without formal verification or independent specialist acceptance. We clarify two passages in the earlier note. Sections 3–5 below give additional results. They use the determinant formula (3) and its proof, with none of the general adelic comparison theorems as inputs.

## 1. Local arguments

1. **Modular lift.** The auxiliary wedges are representations over the same algebraically closed field. The minimum weight of a decomposable suffix wedge is the sum of its induced weights, by a simultaneous splitting of the subspace and the trial filtration. Thus the enlarged vector is semistable by the trace-zero calculation, also for ties. In [Barez, proof of Lemma 2.1, pp. 4–5](https://hexagonmath.org/pdf/2612.01299#page=4) the extension argument up to the two quotient maps works for any finite rational representation $W$ of the indicated product of special linear groups. For $D=(W^{\otimes b})^{S_b}$ one needs the dual of $D$, not an identification of symmetric invariants with coinvariants in modular characteristic. The dual is the degree-$b$ symmetric power of the dual by ordinary finite-dimensional duality. In the exact dual sequence tensored with a single Steinberg module $A$, the obstruction to lifting the map from $A$ is $\operatorname{Ext}^1(A,Q^*\otimes A)$. The good filtration and Weyl property give zero. On the repeated distinguished input the lifted operator acts as a nonzero scalar on $A$ and iterates without accumulating exceptional slots. The evaluation uses a matrix coefficient, avoiding the possibly zero trace of the identity. Both auxiliary inputs are lifted from bounded tensor powers. The higher shear equations on all variable slots, including these inputs, are essential before specializing them. In the ballot proof all newly prescribed second letters remain in the suffix, or replace a first letter there. Any removed second letters are in the prefix because the original suffix seconds were prescribed. Hence the first changed position of a distinct remaining word is an earlier second letter changing to a first. No factorial division occurs.
2. **Products.** In a common splitting of two trial flags the support inequalities defining feasibility at zero are linear. The quotient formula is a maximum over independent sets in that splitting, so the sum of exponentials is strictly convex through the final full-dimensional term. This gives invariance of the unique minimizer under the two permutation groups. The product reference order is the order of the products of probabilities. No splitting of the tied product spaces is imposed on the minimizer. Nearby rational marginal vectors are used only for the two determinant certificates. For such a choice the cross entropies of the two leg forms against the original probabilities converge to the original entropies. This is why the projected prefix contains their entire support even if the rational perturbation would break a product tie.
3. **Valuations.** In the coarsened ultraproduct a sequence of orders tending to zero from below can represent a unit. One cannot infer admissibility over the original fields by simply reading off its entries. Use [Marker, Theorem 4.4 and Proposition 4.5](https://homepages.math.uic.edu/~marker/valued_fields.pdf#page=37) in the divisibility language. The existence of matrices and inverses integral in both directions, given zero equations and two-sided open bounds on each finite entry order, is a finite existential formula. The bounds can be chosen in the original divisible dense value group. This supplies the approximation used in CP104-S. In the trivial case there is no such invocation. Only block-diagonal changes are used on the original tensor at the KL step. Strict lower blocks on the initial tensor decrease the score, so leave its entire diagonal-transformed score-$m$ component intact. A statement that the equality set is the whole transformed support in the latter case would be incorrect.
4. **Annihilation.** A separate Smith lift is made only on the chosen deficient cut of each term. The retained-word dual annihilators are first computed over the field, then intersected with the coordinate dual lattice, then reduced. Finite pivot elimination in the valuation ring gives the correct codimension even in the nondiscrete extension. The tensor products of integral lifts annihilate each selected term exactly before reduction. Reducing the individual scaled terms would not be legitimate if some contain denominators. For a proposed gap $\eta$ with total positive length $D$, let $D'$ be the total after replacing zero arms by $\epsilon$. The union bound on the positive arms is at most
$$
 \exp\!\left[\frac nD\left(-\eta+\epsilon\sum_{c_i=0}\log d_i
                                    +(D'+D)\delta\right)\right]
$$
besides omitted typical mass, where $d_i$ are the leg dimensions. Indeed the perturbed certificate price is at least the unperturbed variational value. Use the perturbed survival threshold, but only the original positive arms for the weighted mean of rank deficits. Take $\epsilon$ small before $\delta$, then take the power large. This avoids an interchange of the precision supremum with a parameter limit.

## 2. Determinant counting and second moments

Use the notation of CP104-S Section 10. For a column diagram with $N$ slots, heights $b_j$ and row lengths $\ell_i$, set
$$
 \alpha=\frac{\prod_i\ell_i!\prod_j b_j!}{N!}.
$$
We record a division-free proof of the interchange step. It also proves a valued strengthening.

**Transfer lemma.** Assume a product of coordinate determinants on fixed slot groups has a nonzero value in a field. Suppose all evaluations after moving $k$ boxes from a column of size $a$ to one of size $b\ge a$ vanish for every $1\le k\le a$, with any choice of rows and slots. Then the probability of nonzero evaluation under a uniform permutation is at least $\alpha$, in every characteristic.

Fix the marked slots of a smallest column $A$ leaving $u$ mobile slots, and the next column $B$. For $u$-subsets $I$ in the mobile and $B$ positions, multiply the evaluation by the sign of the slot arrangement, calling the result $f(I)$. For $|J|=u-k$,
$$
                       \sum_{I\supseteq J}f(I)=0 .
$$
Expand $A$ along the fixed $a-k$ positions including $J$. For each choice of their rows the sum of the remaining products of a $k$-minor and the $b$-minor of $B$ is, up to common sign, the Laplace expansion of the $(b+k)$-minor on the complement of $J$ among the mobile positions and $B$. Repeated rows give zero as well. This uses exactly one term per subset, so no division by $k!$ is needed. Inclusion–exclusion now replaces all unmarked slots at once. The proof of CP104-S Lemma 1 counts the resulting sets without repetition, since the intersection of the final set with each original column recovers its marked subset. Removing the smallest column decreases each of its $a$ row lengths from the number of columns $m$ to $m-1$. The factor $m^a$ is therefore exact.

For the mean square in CP104-S Lemma 2 the trace is $\prod b_j!$, since coordinate minors use distinct rows within each column. The invariant eigenspace can be tested on a single irreducible constituent in characteristic zero. The maximal-content argument uses maps into a word space, so the positive shear coefficients, which commute with the slot group, vanish as maps on the embedded constituent by maximality. A nonzero vector then pairs nontrivially with a real prefix product by the ballot spanning lemma. Alternation on the original columns is nonzero on the constituent, forcing row dominance because it kills repeated letters. This verifies the dimension bound via the [hook formula](https://www.cip.ifi.lmu.de/~grinberg/t/24s/sga.pdf#page=269). No modular semisimplicity is needed in this archimedean step. Tensoring the positive mean-square operators is legitimate for independent slot permutations even when the test vectors are entangled.

## 3. A witness optimal at a specified place

Fix a nonzero $N$-slot tensor $X$ over a real-valued nonarchimedean field. Maximize $E_c(q)-\nu(LX)/N$ over coordinate contractions, breaking ties by total unweighted shape entropy. Write $a_0=\nu(LX)$ for a maximizing witness. All other permutations of its columns and slots have order at least $a_0$. Every nontrivial transfer of Section 2 must have order strictly greater than $a_0$. Indeed each removed row loses one box, and each receiving row gains one. Every donor was longer than every receiver by at least two since both columns reach the donor and neither reaches the receiver. This gives strict entropy increase, including on an arm of length zero by the tie-break.

Divide the evaluations by the chosen nonzero scalar and reduce. One applies the Laplace identities to these **scalar evaluations**, without requiring $X$ itself after division to be integral. Section 2 and successive application on each leg show that a fraction at least $\prod_i\alpha_i$ have **exactly** order $a_0$. One may therefore select a witness of this exact order with CP104-S (6) at all archimedean embeddings, when the scalar data come from a number field. This is for one prescribed finite place. Intersections of several positive-probability events need not be nonempty.

## 4. Strict saving without tightness

For a decreasing probability vector $q$ put
$$
            B(q)=h(q)-\sum_{j\ge1} q_j\log j .
$$
The saving is positive unless $q$ has one nonzero entry. In fact $j q_j\le1$ and the term $q_1\log(1/q_1)$ alone is positive if $q_1<1$.

**Theorem.** For any nonzero integral number-field tensor on a fixed star choose shapes $q^{(N)}$ maximizing $E_c$ among nonzero contractions of $T^{\otimes N}$, then maximizing total entropy, along a sequence tending to $H(T)$ in (3) of CP104-S. For any limiting tuple $q^*$ along a convergent subsequence,
$$
 \boxed{\quad
   \sum_{v\ {\rm finite}} n_v(H(T)-P_{v,\lambda}(T))
      \le \lambda\left(h_\infty(T)-\tfrac12\max_i B(q_i^*)\right).
       \quad}                                                     \tag{1}
$$
In particular this improves the earlier budget whenever $H(T)>0$.

**Proof.** $X=T^{\otimes N}$ is invariant under the diagonal slot group. For every choice of permutation on leg $i$, simultaneous permutation of an initially good arrangement gives a good starting arrangement with this prescribed permutation. Hold it fixed and apply the counting lemma on the remaining legs in order. Thus the probability of survival is at least $\prod_{j\ne i}\alpha_j$ for **every** $i$. The mean-square bound still uses the full product. Conditioning gives one nonzero witness satisfying, simultaneously on any polynomially many complex test vectors,
$$
          |L(Y_l)|\le \operatorname{poly}(N)
                   \sqrt{\min_i\alpha_i}\,\|Y_l\| .
$$
Indeed maximize the lower bound on survival by omitting the smallest factor. By multinomial bounds and the identity $\prod b_j!=\prod i^{\ell_i}$,
$$
                \log\alpha_i=-N B(q_i^{(N)})+O(\log(N+1)).
$$
The product formula applied to this witness with the tests $(\sigma T)^{\otimes N}$ gives (1) by the same finite-sublist limit as in CP104-S. The same selection gain holds in Section 3 on a diagonally invariant input. ∎

**Newton corollary.** For [CP104-N, Section 2](newton-jets-and-vanishing.md), impose the same entropy tie-break on the maximizing shapes at the chosen exponent. The coefficient tensor $[X^\beta]T(X)^{\otimes N}$ is diagonally invariant. The vector-valued Cauchy estimates are unchanged, so the left side of CP104-N (1) may be increased by $\lambda\max_i B(q_i^*)/2$. This uses the normalization that the infinite places have total weight one. In general it is different from the joint entropy saving proved earlier on tight supports. Neither statement changes the allowed nested specialization condition.

## 5. All but finitely many places simultaneously

Let $T$ be fixed and nonzero with algebraic integer entries. There is a finite exceptional set **independent of all nonnegative star lengths and positive scales** outside which $P_{v,\lambda}(T)=H(T)$.

Indeed for nonzero reduction the variational formula gives $H(\bar T)\le P_{v,\lambda}(T)$ by restricting each basis optimization to the surviving unit entries and reducing the integral invertible basis. Conversely $P_{v,\lambda}\le H$ by the determinant formula. For each of the finitely many coordinate support patterns, existence of invertible leg matrices giving that pattern is a finite polynomial system over the field of definition, using extra inverse variables for nonzero entries and determinants. A solution over the algebraic closure lives over a finite extension and reduces outside finitely many places after clearing denominators. In the absence of a solution, a Nullstellensatz certificate that one belongs to the ideal reduces after the same kind of clearing. Take the union for all patterns. The geometric minima before and after reduction now agree simultaneously. Trimming has no effect on the conclusion by reversible restriction. The zero tensor is excluded. No uniformity in a varying tensor is claimed.
