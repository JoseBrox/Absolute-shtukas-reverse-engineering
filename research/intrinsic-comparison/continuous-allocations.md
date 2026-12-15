# CP109-U. One comparison for every admissible allocation, including continuous flags

Main/D · F0.7b · [Chapter 66](../../manuscript/66-adelic-bodies.md)

We use the allocation problem of [Support, CP-S17-H §1](ulam-heights.md) for [Ulam.ai, §§5, 7 and 18](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf). The point of this note is to put **arithmetic** on those allocations. The test only sees ordered flags. A specific allocation on the successive levels need not itself be the incidence vector of a distribution of bases chosen in one particular adapted frame.

## 1. Hypotheses

Fix a full row rank integral $r$-by-$q$ matrix $B$. Use a probability space of actual integral labels with dimension weighting as in [CP108-D](anchored-flags.md). On a label of rank $b$ give each group an integral unimodular adapted basis $c_{ia}$, separately totally unimodular in one ambient frame. Each vector has a measurable real score $t_{ia}$, decreasing in $a$. Assume finite first moments for
$\mu_i=\mathbb E b^{-1}\sum_a\delta_{t_{ia}}$.
The frame data are measurable and finite on each label. No uniform bound on $b$ is needed for the estimate. Define
$$
 R(x)=\mathbb E\,b^{-1}\dim\sum_i B_i\otimes F_i^{\ge x_i},
 \qquad
 \Delta_p(\phi)=\mathbb E\, b^{-1}\max_{I}
 \left(\sum_{ia\in I}\phi_i(t_{ia})-\operatorname{ord}_p|\det M_I|\right),
$$
where $M_{ia}=B_i\otimes c_{ia}$ and $I$ runs through full bases. Let $J(\phi)$ omit the penalty. The functions $\phi_i$ may be any nondecreasing Borel functions integrable for $\mu_i$, including shifts and unbounded truncation limits. The determinant penalties have a uniform integrable competitor. Select all columns from any one invertible square column submatrix of $B$. Its normalized penalty is the order of its determinant independent of the label. All expectations therefore exist. Ordered regradings use the same intrinsic scaled lattices by [CP109-F (1)](filtered-bodies.md).

Let $\nu_i\le\mu_i$ be nonnegative measures of combined mass $r$ satisfying
$$
       \sum_i\nu_i[x_i,\infty)\le R(x)
       \quad\text{for all }x_i\in[-\infty,+\infty].
$$
Use the actual full and empty tails at the endpoints. Write $s_i=\nu_i(\mathbb R)$, $\nu(\phi)=\sum_i\int\phi_i\,d\nu_i$.

## 2. Simultaneous ordered comparison

**Theorem CP109-U.** There is **one** transport $w$ supported on $B$ of row sums one and column sums $s_i$, such that
$$
 \sum_p\log p\ \sup_{\phi}
       \{\nu(\phi)-\Delta_p(\phi)\}
      +\mathbb E\,\mathcal S
       \ \le\ \sum_{ji} w_{ji}\log(|B_{ji}|/w_{ji}).                \tag{1}
$$
The saving $\mathcal S$ is the nonnegative conditional mean of the bracketed saving with its factor $1/2$ in CP109-F (8) on a dominating basis law constructed below. Each supremum is nonnegative by $\phi=0$. Each prime can use its own regrading. If $\nu$ is optimal for $\phi$ then $\nu(\phi)=J(\phi)$, giving the usual geometric gap there. In particular every shift subgradient in CP-S17-H admits such a comparison, without an epsilon or a preassigned prime list. Existence of the labels remains a real hypothesis.

**Proof.** We first lift the allocation, allowing mass to move to higher scores within each group. Randomize a full basis $I$ conditionally on the label. Its averaged selected measure is
$$
 \eta_i=\mathbb E\, b^{-1}\sum_{a:ia\in I}\delta_{t_{ia}} .
$$
We claim a single law has $\eta_i(\mathbb R)=s_i$ and $\eta_i[x,\infty)\ge\nu_i[x,\infty)$ for every $i,x$.

For a finite collection of thresholds consider the compact convex set of achievable expected masses and selected tails. Indeed the integral matrices, label sizes and bins containing the scores have only countably many patterns, and the set is the sum of probability-weighted finite polytopes with uniformly bounded coordinates. Equivalently use the compact space of conditional laws described below. If the requirements fail, separating the set from the closed orthant of required lower bounds with the given masses gives constants of either sign on masses and nonnegative coefficients on the tail coordinates. These are precisely step functions $\psi_i$ increasing within groups. It would follow that
$$
                 J(\psi)<\nu(\psi).
$$
Here a maximizing basis can be chosen measurably by the first optimum on each pattern. But greedily reading all column scores gives $J(\psi)$ as the integral of the expected normalized threshold rank, subtracting $r$ below zero. Each threshold in these step functions corresponds to one permitted tail in each group. The assumed inequalities and the total mass give the reverse inequality by integration.

For compactness across *all* thresholds, split the label space into countably many measurable parts by size and integral matrices. On each positive-measure part use one $L^\infty$ function between zero and one per allowed basis, with sum one almost everywhere, in the weak star topology. Positivity and the sum constraint are closed by testing integrable functions. Banach–Alaoglu and product compactness apply. Every expected tail and mass is continuous since the countable tail of parts contributes uniformly at most its probability for each coordinate. The finite intersection property proves the claim. It is also enough to impose rational thresholds and use continuity of finite measures from above. The domination gives $\nu(\phi)\le\eta(\phi)$, first by integrating threshold indicators (open tails by limits), then by truncation, since both measures are dominated by $\mu_i$.

Apply this one law at every prime. Evaluation of the full minors gives
$$
 \nu(\phi)-\Delta_p(\phi)\le
 \mathbb E\, b^{-1}\operatorname{ord}_p|\det M_I|
$$
uniformly in $\phi$. Take suprema, sum nonnegative bounds and use the integer product formula. For every integral matrix pattern and selected basis use the single-basis determinant estimate in the proof of CP109-F2. These choices require only a countable list. Average the transports and apply concavity. This proves (1), even for countably many unbounded integral types. In that case the proof gives a summable envelope for each fixed lifted law. A sequence of different label models would require uniform tail control before transporting its total arithmetic costs through a limit.

**Why allow domination?** In rank two let the first group be $e_1,e_2$ with the first level higher, and the second be $e_2,e_1$ with its first level higher. Take $B=(1,1)$. Choose the low level of the first and the high level of the second, each with mass $1/2$. This satisfies the tail inequalities. A literal selection would repeat $e_2$. Moving the first choice up gives a basis and increases every allowed objective weakly. This also explains why arbitrary reorderings would invalidate this proof.

## 3. What this connects

In the finite models the feasible measures of Support H are exactly the downward closure in this order of the projected maximum-distance face in [CP109-F §4](filtered-bodies.md). Necessity follows because the selected tail vectors in each basis are independent in their joint threshold span, and domination preserves the inequalities. Sufficiency is the lift just proved. The same holds for the averaged face of the measured models. It is the **ordered** polar cost in (1) that belongs to a filtration, as opposed to a particular frame. Formula (1) follows from an actual local lattice and controls it on the whole cone. No geometric or adelic existence theorem is used.

For example, the nested one-arm laws in CP108-D §5 give measured labels of this form with all real thresholds on that arm, and arbitrary fixed auxiliary steps as permitted there. The hypotheses on frames follow from the finite templates and their restriction splittings. On paths that stabilize at a given type the remaining refinements record the real jump positions. The one-arm Gaussian rank distribution gives integrability. This applies to the compatible families there, not to an arbitrary simultaneous collection of profile sums. It does not manufacture the product-alphabet symmetries required in Ulam's disjoint-invariance question, or the full structures quantified over in the released Lean theorems.
