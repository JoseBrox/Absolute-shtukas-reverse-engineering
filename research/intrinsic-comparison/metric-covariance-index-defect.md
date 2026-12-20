# An exact criterion for metric covariance of spectral coefficient maps

**Result.** Work in one fixed arithmetic realization and one fixed Γ of AP006.4, and use the simultaneous continuation/mean degree \(h,f=h-L\) actually constructed in AP006.5 (any choice of its translation-invariant mean). See the [metric degree](metric-degree-and-the-ordered-comparison.md). No further source existence, weighted refinement, completion of coefficient actions or uniqueness of degree is used.

Allow any square \(B\in M_n(\mathbb Q\Gamma)\) invertible as a matrix over \(C_r^*(\Gamma;\mathbb R)\); do not assume that its inverse is over \(\mathbb Q\Gamma\). Its arithmetic map on the generated rational objects is an isomorphism: clear denominators, apply AP006.5 §6's positive spectral mass/arithmetic image rank identity to \(bB\), and use equality of full rank and strictness. In particular any integral such matrix is locally injective on the unit, because its kernel is a constrained inverse image of the pure zero object and has rank zero. Define
\[
 I(B,S)=D(bB,S)-r(S)\log b,\qquad
 \delta(B)=L(BB^*)-I(B,M^n)
\]
with \(bB\) integral. This extends the definition of \(I\) to this coefficient class; it is independent of \(b\) by the scalar purity/shift rule (or use a common multiple). For \(G>0\) put
\[
 \varepsilon_B(S;G)
   = f(S;G)-I(B,S)-f(BS;BGB^*).
\]
Simultaneously for every generated \(S\) and every allowed covariance,
\[
  \boxed{0\le \varepsilon_B(S;G)\le \delta(B),\qquad
         \varepsilon_B(M^n;G)=\delta(B).}
\]
Thus the full trace/arithmetic equality \(L(BB^*)=I(B,M^n)\) is **necessary and sufficient** for the exact covariance law (3) on all generated states for this coefficient matrix. The bound is best uniformly in the state for each fixed B. Among the isomorphisms of the integral unit that are represented by such coefficient matrices, the criterion is exactly \(L(BB^*)=0\), since their full-unit arithmetic index is zero. This last assertion does not say that an arbitrary pair of a graph isomorphism and an unrelated real operator with zero trace log automatically intertwines the degree: the paired map must be the same coefficient B, so the proof can push its continuation columns.

## Lower bound on the transported f: forward continuation only

Assume first B integral. The arithmetic telescoping identity (6) of AP006.5 does not need a coefficient inverse in this direction. For a state \(S'=S+vM\), the constrained inverse image rule and generic bijectivity give
\[
 \Lambda_p(BS)\cap B\Lambda_p S'=B\Lambda_p S.
\]
It follows also for \(\Lambda_p(BS)+BvO_p\) after adding the actual image of the same column. Compare \(B(\Lambda_p S+vO_p)\) to \(\Lambda_p(BS')\) through \(B\Lambda_p S'\) or through \(\Lambda_p(BS)+BvO_p\). Injectivity preserves the first intrinsic quotient length, and the extra increment in the second comparison is \(D_p(B,S)\). Consequently
\[
 q_{Bv}(BS)=q_v(S)+D(B,S')-D(B,S).
\]
Primitivity, constrained inverse image and exact lengths are used before reduction. All terms are finite on the generated system.

Given any ordered filling continuation for \((S;G)\), replace its columns by \(Bv_i\), with the same prices. The positive covariance budget is carried by congruence. Its final state is \(M^n\) since B is a generic isomorphism, and each rank increment is unchanged. The sum of finite-place rewards telescopes by \(D(B,M^n)-D(B,S)\). This yields the **forward** continuation inequality in every context by using \(B\oplus I\); indices on the untouched summand vanish. On k repeated copies the gain is multiplied by k, so the inequality survives division by k and supremum for \(P_*\). It survives \(Q\) by keeping exactly the same extra elementary paid state on both sides, survives the marginal by subtracting the same \(Q(R)\), and survives the positive invariant mean. Thus
\[
 h(BS;BGB^*)\ge h(S;G)+D(B,M^n)-D(B,S).
\]
Use the purely real trace congruence identity \(L(BGB^*)=L(G)+L(BB^*)\) to get the upper bound on the residual. No continuation is pulled back through a possibly non-coefficient inverse.

## Upper bound on the transported f and sharpness

Use (5) with \(g=B\) and \(J=BGB^*\). Its normalized \(Z=J^{-1/2}BG^{1/2}\) has \(ZZ^*=1\), so the exact top-\(r(BS)\) allowance is zero. The kernel is zero in the generated rational category and \(f(0;G)=0\). Thus
\[
 f(BS;BGB^*)\le f(S;G)-D(B,S),
\]
giving the nonnegative residual. For rational B apply both directions to \(bB\), replacing covariance by \(b^2BGB^*\), and use the scalar law for \(f\) and the standard trace scaling. Each side becomes precisely the stated formula for \(I(B,S)\) and \(\delta(B)\). At the full state the residual is exactly \(\delta(B)\) by full-state normalization \(f(M^n;G)=-L(G)\). In particular \(\delta(B)\ge0\), also directly from (5) at unit metrics. This establishes both directions of the exact scope criterion, not merely a necessary full-state check.

## Composition and the fixed escaping-prime example

For two such coefficient matrices,
\[
 I(BC,S)=I(C,S)+I(B,CS).
\]
For integral coefficients compare \(BC\Lambda_p S\subset B\Lambda_p(CS)\subset\Lambda_p(BCS)\) and use injective length preservation; then clear denominators and use rank preservation. Real trace congruence gives the analogous addition for \(L((BC)(BC)^*)\). Consequently
\[
 \delta(BC)=\delta(B)+\delta(C),\qquad
 \varepsilon_{BC}(S;G)=\varepsilon_C(S;G)+\varepsilon_B(CS;CGC^*).
\]
Both also add under block diagonal direct sums. In particular two forward coefficient maps have an exact composite on all states iff both are exact on all states; there is no cancellation of real-versus-arithmetic defect. This is a class of represented coefficient maps; their categorical or real inverses need not be represented by rational group-ring matrices.

For the previously pinned fixed group-ring example \(B=2-g\) with Γ≅Z and escaping arithmetic charges, \(I(B,M)=0\) but \(L(BB^*)=\log2\). In fact B is a categorical integral isomorphism on the reconstructed unit (the inverse is the compatible transposed graph), while B is not a rational group-ring matrix unit. The residual is exactly \(\log 2\) on the full state for every covariance. The old counterexample shows failure of unconditional extension to graph isomorphisms; the new result identifies the sharp uniform defect and the exact boundary within the represented coefficient class. It does not assert any additional data about the original CP123/H42 arithmetic graph or a changed metric.
