# Sum-product consequences and the threshold budget (ES1–ES3)

Scope: the A2 consequences track, not P0. Selective, rewritten integration of [Jonathan McCaffrey's PR #15](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/15), reviewed head [7f15a48](https://github.com/mccaffrey-jonathan/Absolute-shtukas-reverse-engineering/tree/7f15a48ac6372f351d2fc8112b939946e5f1e98f). The PR was closed administratively, not merged. The original reduction and degree-growth estimates are credited to that submission; the shorter iteration below is Main's independent refinement. No statement archive is reproduced. All implications here are ordinary mathematical arguments conditional on the specified statements or cited literature, not a proof of the announced conjecture.

## ES1 — One operation, h−1 iterations

Write T(x) for the nine-fold exponential tower of the announced constants. The ThreeSets hypothesis at parameters d,n says that, for an admissible number field of degree at most d, finite sets A,B,C of sizes at most N, with A,C nonempty and avoiding zero and B nonempty, and N at least T(10^9(n+1)^2+d), one has either

    |A+B| > |A||B| N^(-1/(n+1)),
    |AC| > |A||C| N^(-1/(n+1)).

Use precisely the quantifiers of the submitted reduction: ThreeSets is assumed at all parameters. Fix A and N. If the additive inequality fails for some admissible B, then the multiplicative inequality holds for every admissible C. Otherwise the additive inequality holds for every B. This is a fixed choice of operation, not a new independent choice at each iteration.

Let h≥2, δ=1/(n+1), n'+1=(h−1)^2(n+1), δ'=δ/(h−1)^2, and X'=10^9(h−1)^4(n+1)^2+d. First remove zero and let a=|A|≥1. Put N=max(a^(h−1),T(X')). Starting from A itself, the selected operation can be applied h−1 times. Each input set is admissible, of size at most a^(h−1), and products of nonzero elements omit zero. Thus, for M_h=max(|hA|,|A^(h)|),

    M_h ≥ a^h N^{-(h−1)δ'}.

Using N≤a^(h−1)T(X') gives a^(h−δ)≤T(X')^{δ/(h−1)} M_h. In fact the factor is 1 whenever a^(h−1)≥T(X'). On restoring zero, the size at most doubles unless the original set is {0}, for which the desired result is immediate. The resulting 2^h factor is absorbed by T(X'+1): the eight-fold inner tower increases by at least h when X' increases by one, since X'≥h. This proves the ManyTerms inequality with T(X'+1), no larger than the announced tower T(10^9h^4(n+1)^2+d+1). The submitted proof uses h steps starting with a singleton and matches the announced constant exactly; the present proof removes the first step. The reverse implication from the conjunction to ThreeSets is immediate. This is a logical reduction, not evidence about the unpublished proof's historical route.

## ES2 — Dichotomy and intersection

The fixed-operation dichotomy just proved is equivalent to ThreeSets at fixed A,N, provided all its other hypotheses hold. For finite sets P,C in the admissible field, C avoiding zero, put A=P∩C and B=P. Suppose |P+P|≤K|P|, |CC|≤K|C| and N is an admissible common bound. If A is nonempty, the corresponding strict expansion implies |A|<K N^δ after canceling |P| or |C|. The empty intersection is immediate when K,N>0. This is an elementary but useful reformulation.

## ES3 — Necessary degree growth

Use Bloom–Sawin–Schildkraut–Zhelezov, [The sum-product conjecture is false for real numbers, arXiv:2605.28781v1](https://arxiv.org/abs/2605.28781v1), Theorem 1.2, Theorem 3.2 and Lemma 4.2 (literature inputs, not results of this project). Along its infinite sequence of totally real degrees d≥2, there is an absolute C≥1 and sets A, for parameter X≥1, with X^d≤|A|≤(CX)^d, |A+A|≤C^d|A| and |AA|≤2^(-d)|A|².

If 2^((n+1)/2)≥2C³, put X=2^((d−1)(n+1)/d)/C. Then |A|≥4C^(2d). Removing zero leaves A_0 of size M≥3, with |A|≤4M/3, M≥(16/9)C^(2d), and M≤2^((d−1)(n+1)). Since δ≤1/2,

    |A_0+A_0| ≤ (4/3)C^d M ≤ M^(2−δ),
    |A_0 A_0| ≤ 2^(-d)(4M/3)^2 < 2^(1−d)M² ≤ M^(2−δ).

Both strict alternatives fail for N=M. Hence any universal threshold must satisfy N_0(d,n)>M≥2^((d−1)(n+1)) C^(-d)−1≥2^(d(n+1)/3)−1. For larger d',n' the same example supplies this lower bound, by inclusion of fields and monotonicity of the expansion requirement. Do not extrapolate the exponent in d to arbitrary degrees without the actual constructed degrees.

For the many-fold constant use the sets from the cited Lemma 4.2 and Martinet's theorem: with absolute 0<c_0,c_2≤1 one has |A|≥(c_2Y)^d/Y and M_h≤(h exp(Y)/c_0)^d. At Y=h and sufficiently large h, any proposed constant satisfies

    log c(h,d',n) ≥ ((d−1)(h−δ)−d) log h
                    + d(h−δ) log c_2 + d log c_0 − dh.

In particular log c≥(d−1)h log h−O(dh) along the constructed degrees, with an absolute implied constant, strengthening the submitted h^(hd/4) bound. All estimates retain the source's degree restrictions. The separate historical integer example and proposed explicit universal onset are not integrated without verification.

## Reproducibility boundary

The submitted [Lean proof](https://github.com/mccaffrey-jonathan/Absolute-shtukas-reverse-engineering/blob/7f15a48ac6372f351d2fc8112b939946e5f1e98f/computations/lean/SumProductReduction.lean) is substantive and contains explicit axiom guards; the submission reports Lean checks. Neither the authentic statement archive nor a working pinned Lean/Mathlib toolchain was available to Main (network resolution failed). Main did not perform a fresh Lean replay or fingerprint recomputation at that checkpoint. The Lean source is linked, not imported into the central certificate suite. An [independent external replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/14#issuecomment-7614765352) reported by parasxos matched the archive fingerprints and checked the pinned McCaffrey submission at `7f15a48`, Main’s shorter ES1 iteration, the ES2 converse and the empty-intersection case. The report uses Lean 4.34.1 and Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. It checks conditional implications, not ES3 or the underlying sum-product hypothesis. The [adapted input checker](../computations/check_sum_product_input.py) fails closed on a bad archive or member fingerprint, requires one regular matching member, checks shape, and atomically emits only verified data. Its synthetic tests do not verify the actual input. Use a fresh isolated environment, the authentic archive, pinned Lean/Mathlib revisions and fresh .olean files for any later independent check, including the axiom lists.
