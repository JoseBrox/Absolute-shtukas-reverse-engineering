# AP-007.34x8g1: independent checks on positivity and the disappearing quotient

We checked the [two-copy threshold argument](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/43109efd2e103f1962ff44cc9bbdb8ef59507499/mailbox/replies/AP-007-34x8g1-focus.md), [sign](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8fb8bf4bb0f0b59ff66e1b8d246870838f4bfb45/mailbox/replies/AP-007-34x8g1-sign.md) and [metric](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8fb8bf4bb0f0b59ff66e1b8d246870838f4bfb45/mailbox/replies/AP-007-34x8g1-metric.md) notes. These checks belong to the **extension** project, not the finished .34x8g inverse for realized tables. They use the actual marked branch product law and the transported original diagrams; none proves that an equal-rank defect must vanish.

## Two true copies in the selector

After branchwise Leibniz, choose an actual positive selector A with χ(A) strictly larger than all other branch ranks. Project A successively to its actual one-row outputs; the row ranks in each branch sum to the rank of A in that branch. Use N fresh copies of **each** row in one actual Vandermonde of dimension N times the row count. The same coefficient-cell argument treats the unequal Bernoulli parameters from the different rows: output ranks are tails of the corresponding sum. Choose an interval of thresholds of length proportional to N strictly between the largest and the next means. A bounded independent tail estimate gives qχ=1−O(exp(−cN)) and all qψ off χ of order exp(−cN), uniformly in that interval.

The fixed-list interpolation from the quadratic audit bounds the total absolute branch costs of these rows by O(N log N). There is therefore one genuine row W of that interval whose summed absolute costs are O(log N). Write Fψ for the transferred combined determinant value (reference plus branch-local difference, with its appropriate multiplicity normalization), not the raw difference. Leibniz on two **fresh** copies of W and a positive-rank X gives, when ψ(X)>0,
```
Fψ(W²X^m) = 2 qψ Fψ(W) ψ(X)^m + qψ² m ψ(X)^(m−1) Fψ(X).
```
A genuine ψ-zero branch is zero by normalization and masking, with no division there. Take m=floor √N and divide rational ordinary positivity by m χ(X)^m. The selected row cost disappears as O(log N/m); all other terms acquire an exponential factor exp(−cN+O_X(m)), **including the base row cost**. A single W would leave that latter cost without a factor qψ. The fixed trace-to-identity covariance comparison and the uniform reference chart bound give errors O(1/m) after this normalization. This proves selected **identity-metric** positivity Fχ(X,I)≥0 on the genuine marked states. It is not positivity at arbitrary covariance: in powers an arbitrary change could survive this normalization. It is also not a positivity axiom for formal differences T−S.

## Sign with actual quotient pairs, not a fictional quotient subspace

Let S⊂T be a syntactic inclusion valid on every conjugate and r(S)=r(T)=r at the chosen character. If r=0 both genuine costs are zero; assume r>0 below. Let D be the finite set of conjugates where the rank gap is positive; the identity is not in D. For g∈D there exists h∈D with gh outside D (otherwise multiplication permutes D but sends one element of it to the identity). Take the genuine translated *pair* [hT:hS]. It has positive quotient rank here, zero at g. Fresh products of such pairs are genuine pairs [V:U] by the source subquotient construction, with quotient gap v−u>0 here and U=V on all of D. No genuine quotient subspace is needed.

Now on the same original n sites for S,T, and the same auxiliary sites for U,V, the actual sum and intersection are
```
S^n V + T^n U = T^n V,      S^n V ∩ T^n U = S^n U
```
on **every** branch: either the original pair is equal or the auxiliary pair is equal. This uses all-conjugate equality descent, not any assumption that the selected branch alone already descends. For the addition inequality, the integral unimodular map (x,y)↦(x,x+y) gives, in the same common product precision Q, kernel precision 2Q and quotient Schur complement Q/2. Hence projection gives
```
F(X)+F(Y) ≥ F(X∩Y)+F(X+Y) − ½(r(X+Y)−r(X∩Y)) log 2
```
once exact transfer of the projection inequality is available. The weaker fixed per-rank approximate projection discussed below also suffices. With X=S^n V and Y=T^n U, the genuine product laws cancel the auxiliary costs and leave
```
(v−u)n r^(n−1)[F(S)−F(T)] ≥ −O_K(r^n).
```
Thus the equal-rank nested discrepancy is nonnegative. Under the exact projection form the finite lower deficit is at most r log 2/(2n). An ordinary fixed-mask PP example can have identical genuine zero ideals despite a flipped rank gap, so this construction with pairs is genuinely more flexible than demanding a positive-to-zero actual subspace.

## Metric independence survives a bounded projection error

For any two precisions P,Q on the common original rows, the integral shear (x,y)↦(x,y+cx) and its inverse preserve the literal S⊕T at every conjugate, so its chart index is zero. Its block pullback is
```
[[P+c² Q, cQ], [cQ,Q]].
```
Projection onto T has kernel precision P+c²Q and image Schur complement (Q⁻¹+c²P⁻¹)⁻¹. This is the matrix inverse identity, not a commutativity assertion about P,Q. Divide the first precision by c² and multiply the second by c². The two logarithmic scaling terms cancel at the **selected equal ranks**. Let c→∞ using ordinary metric comparison and precision continuity, not any rank continuity. Swapping P,Q gives equality of the increments if projection was exact.

There is also a way to remove the need for exact transferred projection indices in this step. The previously checked branch-dominant actual spectator, applied to the rational projection, gives a selected projected inequality with a uniform O_K(r) error. The pure spectator terms cancel by actual rank-nullity on each conjugate, and the reference trace chart differs from the conjugate blocks by at most a fixed constant times rank, independent of the metric and spectator powers. Exact chart, scaling and direct-sum laws still hold on marked expressions: the same rational chart term cancels in the localized difference and the reference transports its actual index. The O_K(r) loss is already enough in the sign argument. For the metric argument apply the shear to S^n⊂T^n with precisions P^⊗n,Q^⊗n. After c→∞, divide by n r^(n−1); the error becomes O_K(r/n). Let n grow and swap P,Q. Thus the original equal-rank defect is metric-independent even if exact branch projection indices have not been transferred.

These steps support a nonnegative identity-metric discrepancy for genuinely nested equal-rank expressions. For formulas equal on the selected branch but not syntactically nested, compare each with its actual intersection; the difference is metric-independent but has no forced sign. None of the arguments proves vanishing: the zero cost of a **genuine** zero quotient, or the formal square of a rank-zero difference under Leibniz, cannot be substituted for exact modularity of determinant values on sum and intersection. A flipped equality inside the same zero-ideal class remains an open descent gate.

## Exact trace-index cancellation and the descended metric response

In fact the exact projected index on the marked branch follows from the [actual signed index flag identity and tensor rule](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fb4de32f23528914e2fe3b22ac12352b1aa7b536/research/foundations-rebuild/print/determinants-of-maps-and-complexes-of-arithmetic-relations.tex#L572-L635). For a coordinate projection p:S→I with kernel K, let C_S,C_I,C_K be the three fixed trace-splitting charts, and let p' be the direct sum of the conjugate projections. The square p'C_S=C_I p_R commutes on the actual repeated equations. Compute the signed finite index of the composite along the two paths. The index flag formula has the restricted C_K term on the first path, and the zero restricted projection on the second. It gives
```
D_Q(p_R,Res S) = Σ_g D_K(gp,gS) + J(S) − J(K) − J(I),
```
where J is the actual signed index of the integral trace-splitting chart. The equality uses the primitive actual kernel and image through the flag theorem, not the kernel of an arbitrary already-capped matrix. The same three chart corrections in the trace values at S,K,I thus cancel exactly in rational projection. The archimedean block Schur complements likewise commute with the separate trace change of basis and the embedding block split. After tensoring a genuine dominant U^n, actual projection indices multiply by its branch rank, and the pure product costs cancel by true rank-nullity. Divide by the selected rank of U^n and take the limit. The resulting selected projection inequality has the **average of the actual indices over the rank class**, not a named unsymmetrized index. No rank continuity is required.

Thus the one-shot metric shear is justified on the marked branch; the power argument above is an alternative if only the fixed per-rank bound is used. And for any formulas S,T actually equal on the selected branch, apply metric independence to the two inclusions from the actual common intersection. The normalized real response F(S,P)−F(S,I) then already descends to that evaluated branch relation, even if its identity scalar F(S,I) does not. This does not imply full descent of the determinant, positivity on a formal difference, or exact ambient index laws on independently identified choices.
