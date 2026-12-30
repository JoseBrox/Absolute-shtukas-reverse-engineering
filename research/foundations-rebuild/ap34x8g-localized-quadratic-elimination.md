# Elimination of the mixed quadratic in each localized rank branch

This gives an independently checked route through one step of [Persistent's quadratic determinant argument](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/00e1e3c4e1514c5b1a5834ec59a86e3824a0365b/mailbox/replies/AP-007-34x8g-quadratic.md) and its [independent invariant-rank audit](../../mailbox/AP-007-34x8g-quadratic-audit.md). The author's later [extension focus](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/43109efd2e103f1962ff44cc9bbdb8ef59507499/mailbox/replies/AP-007-34x8g1-focus.md) uses the related dominant-spectator argument; this note supplies explicit branchwise projection limits and confluent baseline estimates. On the marked formula monoid, even when the conjugate ranks are not constant, each local cost germ has no mixed quadratic term. Equivalently, its unnormalized cost is a derivation at its own rank character. **This does not descend that derivation through an equality of evaluated formulas that flips inside one zero-ideal class.** Already-established rational product laws for both determinants are used before restriction, not a presumed unaveraged product law over the extension. No determinant on the resulting unrestricted actual geometry is asserted.

Use the same finite marked source throughout: commutative fresh products, exact finite PP projection diagrams, rank faithfulness, actual rational determinant inequalities and a reference product law. In particular use the syntactic formula monoid modulo only equivalences valid in every conjugate diagram; do not identify two formulas just because they agree on the selected branch. The [pinned determinant operations and finite Vandermonde projection](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e957164366fb212e04552aaf391848acda971ed7/research/foundations-rebuild/print/one-arithmetic-determinant-over-all-number-fields.tex#L1451-L1519) are the same operations used in the original audit.

## Finite localization and normalization

Let χ run over the finitely many distinct conjugate rank characters. Write the unnormalized rational trace-restriction cost difference as w=Σχ w_χ, using finite CRT jets. With all character ranks positive on a finite list, the normalized V_χ(X)=w_χ(X)/χ(X) is polynomial of degree at most two on copy counts (see the audit). The argument uses the stabilizer H_χ of the character and the actual lower bound on the unnormalized trace difference, not positivity of a signed CRT idempotent. Include separating generators in the finite G-stable list when needed. A genuine state of rank zero at χ has w_χ(W·D)=0 for every genuine spectator D, by the zero-orbit masking lemma. Shifting any state by a direct sum with a full unit produces positive ranks in every branch; by distributivity and exact direct-sum additivity this shift is a linear identity inside every cost germ. In particular, if χ(Y)>0, replacing Y by Y⊕1 multiplies B_χ(X,Y) by χ(Y)/(χ(Y)+1); it preserves a nonzero sign, not its magnitude.

For positive χ ranks define
```
B_χ(X,Y)=V_χ(XY)−V_χ(X)−V_χ(Y),   b_χ(X;Y)=χ(X) B_χ(X,Y).
```
Set b_χ(X;Y)=0 if χ(X)=0 and keep χ(Y)>0. Finite degree two gives the exact spectator formula with m b_χ(X;Y) after dividing by χ(Y)^m. The local relative derivation for H_χ-invariant spectators gives zero mixed term for any such spectator and zero H_χ-average of b_χ(X;gY).

## Isolate a branch in an actual projection

There exists one genuine H_χ-invariant positive-rank product U with χ(U)>ψ(U) for every other character ψ. Indeed choose a finite G-stable separating list, shift each member by a full unit for positive ranks, and use the log-rank row for χ as an exposing direction. The different rows are permutations, of equal norm and equal sum, so its dot product with its own row is strictly largest. Add a common constant to make all coordinates strictly positive and round within each H_χ orbit to obtain nonnegative integer exponents preserving the strict inequalities. Taking the actual fresh product with those exponents gives U.

For a fixed actual projection or matrix graph of X with its actual kernel and image Z,W, apply the rational inequality to X·Y^m·U^n and the corresponding simultaneous kernel/image diagrams. These are exact as marked operations in each conjugate branch, so χ(X)=χ(Z)+χ(W) even when the conjugate choices of numerical rank differ. Divide the rational inequality by χ(Y)^mχ(U)^n. Let n grow with m fixed. Each other term is a fixed-degree polynomial in n times a decaying exponential, and drops out. Within χ the U spectator contributes only its pure cost nV_χ(U), which cancels by rank additivity because U is H_χ-invariant. The reference pure costs in each splitting block also cancel by that same branchwise rank equality. The trace chart comparison need not converge: clearing the fixed conjugate-splitting matrix and its inverse bounds the reference discrepancy by O_K(total rank). After division its limsup and liminf are bounded by O_K(χ(X)), uniformly in m. The integral graph norm/denominator bound is fixed in the tested matrix; the spectator tensor is an identity on those new rows after metric normalization. The per-conjugate reference cancellation is made before grouping characters: conjugates with the same rank character need not have the same reference value. If two fixed covariances are being compared, their scalar ratio stays bounded on all powers, and the same two-limit isolation forces the m-coefficient to be metric-independent. No convergence or uniform continuity of ranks is used.

Now let m grow. The m-coefficient of the isolated inequality is b_χ(X;Y)≥b_χ(Z;Y)+b_χ(W;Y). Applying it to every H_χ-conjugate of Y and using zero mean makes each inequality an equality. Thus each local mixed coefficient is an additive dimension on the actual finite rank-nullity diagrams, including the zero states by the genuine masking lemma. This argument only uses a marked finite graph; it does not identify two independently chosen formula presentations.

## A bounded cost for the individual local baselines

Actual rational positivity and projection give an O(N log N) absolute budget on the N Vandermonde output rows Z_j, but not immediately on their individual χ-germs. Obtain it by testing finitely many **fixed** true spectators.

Choose one genuine R of positive ranks whose rates λ_ψ=ψ(R) are pairwise distinct. Choose a finite list separating the rank characters, shift by a full unit, and take a product with positive integer exponents not lying in any of the finitely many log-rate equality hyperplanes. At k=0,…,2s−1, where s is the number of characters, form the actual w(Z_jR^k), and subtract the known pure spectator terms. The equations are
```
w(Z_jR^k) − Σ_ψ λ_ψ^k ψ(Z_j) V_ψ(R^k)
     = Σ_ψ λ_ψ^k [w_ψ(Z_j)+k b_ψ(Z_j;R)].
```
If ψ(Z_j)=0 the entire corresponding entry is zero by genuine masking. The matrix with columns λ_ψ^k and kλ_ψ^k is a confluent Vandermonde. Its determinant up to sign is (∏ψ λ_ψ)∏_{ψ<η}(λ_η−λ_ψ)^4, nonzero and independent of N or j. For each fixed k the left side has summed absolute budget O_k(N log N): use the same actual integer Vandermonde row graph on X with the fixed spectator R^k, and subtract only fixed pure costs times bounded row ranks. The original variation bound comes from the operator norm of the residue Vandermonde (≤2N²), covariance order and the actual nonnegative finite indices, not from a uniform inverse norm. Thus
```
Σ_j |w_ψ(Z_j)| = O(N log N)
```
for each branch. The fixed interpolation is an algebraic analysis of costs of genuine test objects; it is not assigning positivity to a signed combination.

## Eliminate the local mixed coefficient

If some b_χ(X;Y) is nonzero, reduce X by actual row projections to a nonzero one-row example and use the H_χ mean to choose the negative sign. Shift Y by a full unit if necessary to make its ranks positive everywhere without losing the sign. Multiplying by a sufficiently large **fixed** power of the exposing U makes χ(Y)>ψ(Y) for all ψ≠χ; it does not change the mixed term, because the spectator is H_χ-invariant. All these states and fields are fixed before N varies.

Apply the same actual integer Vandermonde to N fresh copies of X. By branchwise exact-sequence additivity, the binomial output formula holds on every branch, with t=ψ(X) as appropriate. For χ, the central O(√N) band has at least three quarters of its total binomial mass by Chebyshev; t=1 is the last row (a full row on just this branch is not identified with a global formal unit), and t=0 was already masked out. For each other ψ the absolute mixed sum on any band is at most N|b_ψ(X;Y)|, by its own binomial identity. Thus no common central band for the other branches is needed.

Compare positivity on each actual Z_jY^m in the χ-band after dividing by χ(Y)^m. On χ the base entries sum in absolute value to O(N log N), the pure m-dependent cost is O(√N m²), and the negative mixed sum is at most −c Nm with c>0. The bounded reference trace terms add O_K(√N); its field product term is linear in m after the same division. For each other branch all of these contributions, including its polynomial Y^m terms and its mixed sum, are multiplied by (ψ(Y)/χ(Y))^m and vanish at that scale. The positive rational identity and fixed-metric comparison give a lower bound minus a constant times the divided total rank of these actual band states, which is O(√N). Take log N≪m≪√N (e.g. floor N^(1/4)). The negative Nm term contradicts that lower bound. This proves B_χ=0 on the positive part of every branch.

Combining this with genuine branch-zero annihilation gives the exact derivation law
```
w_χ(XY)=χ(Y)w_χ(X)+χ(X)w_χ(Y)
```
on the marked formula monoid, including genuine zero states. If two formulas agree on the entire class of characters with χ's genuine zero ideal, the previously verified genuine selector proves their local costs equal. If equality flips inside that class, no such selector is supplied. In particular a formal zero-rank difference of presentations is not thereby a genuine zero quotient. This remaining descent issue is not repaired by absence of a local quadratic term.

The two audit passes and a separate synthesis checked the order of the limits, the trace-reference estimate, the confluent determinant, and the rank-zero endpoints. The result is a scoped strengthening of the new argument, not a reconstruction of its author's forthcoming general proof.
