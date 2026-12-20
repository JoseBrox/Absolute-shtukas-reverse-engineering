# Exact basis-dependent prime bounds in the binary model

An admissible basis bounds each prime’s actual loss by the valuation of its minor. Taking the minimum **separately at each prime** can force exact agreement even when all admissible minors are nonunits. This is a consequence of the [binary determinant comparison](direct-prime-determinant.md), independently checked; it does not assert an ordered comparison.

For a valid binary presentation s, write L_p(s)=J(s)-Δ_p(s)≥0. Let e_I be the 0/1 column indicator of a nonsingular r-column basis I, and d_I=det B_I. The empty-row case is identically zero.

## Zero budget

 The maximum in (3) consists of nonnegative contributions because all nonzero integer minors have absolute value at least one, and Shannon entropy is nonnegative. It is zero only if a feasible law is a point mass at a unit minor, hence a is that basis indicator; conversely a basis indicator forces that unique law. Consequently K_B(a)=0 precisely at unimodular basis indicators. If one such indicator belongs to ∂J(s), every L_p(s) vanishes by (2), regardless of the budget at other subgradients.

## Exact local normalization at any basis

 For r≥1, fix I, put d=d_I and A=adj(B_I) and define B' from AB by dividing exactly the I columns by d. Then B' is integral and has an identity basis, retaining all original paths and shifts. Geometrically, the invertible rational maps at true and at false (scaling tags) show J_{B'}(β')=J_B(β') for every β'. At prime p let v=v_p(d). On the fixed finite arrays, division by d of the I columns is exactly the addition of v to every corresponding false-tag shift at scale 1/log p. Apply (9) to the row change A and the shifted β+v e_I; det A=d^(r−1). This gives
   Δ_{B',p}(β)=Δ_{B,p}(β+v e_I)−(r−1)v.
The row-change error in (9) is uniform on the allowed samples and tends to zero in the fixed-support/cut limit; both B and B' are valid on the same eventual windows with the same good-event sample selection. Thus the identity passes through averaging and the same cofinal limits. Monotonicity and r-Lipschitz shift bounds are those in the source; in particular
   L_{B,p}(β)≤L_{B',p}(β)+v.
For any a∈∂J(s), this implies
   ∑ₚ log p (L_{B,p}(β)−v_p(d))_+ ≤ K_{B'}(a),
and bounds the total loss off the primes dividing d by the same quantity. In fact L_{B,p}=L_{B',p} at such primes.

## Per-prime bounds and attainment

 If e_I∈∂J(β), the zero-budget theorem for B' gives L_{B',p}(β)=0. Thus L_{B,p}(β)≤v_p(d_I). If the collection ℬ* of these bases is nonempty, use the minimum over ℬ* at each prime, so the summed loss is at most log gcd_{I∈ℬ*}|d_I|. In particular gcd one suffices for exact agreement at every prime, without needing any unimodular admissible basis. Also J_B(β+t e_I)=J_B(β)+rt for t≥0, by the subgradient lower bound and r-Lipschitz upper bound, and the same e_I remains a subgradient along that ray. Apply the local normalization identity at β+t e_I: L_{B,p}(β+u e_I)=v_p(d_I) whenever u≥v_p(d_I). In particular all prime valuation losses hold simultaneously as soon as u≥max_p v_p(d_I), and the summed log determinant budget is then attained. This is a shift-ray statement, not an equality at the original β.

## Exact agreement without a unimodular admissible basis

 Take same-path rank one B=[1,2,3], β=(0,1,1). At each finite window, after removing unused coordinates, the weighted array is the tensor product of its one-column ω tensor with a tag diagonal supported at false and the cut vertices (the true tag factor is one-dimensional). Common centering is in the first factor. The second factor is the direct sum of the three scalars with weights β_i and coefficients B_i. Its only nontrivial positions are collinear and their width is max_{e∈E}|e|√(2/2^j), tending to zero (if E empty, width zero). The exact soft value therefore tends to max_i β_i geometrically and max_i(β_i−v_p(B_i)) locally, uniformly in samples. The common one-column limiting scores are zero. Hence J=Δ_p=1 for all p because at least one of 2 and 3 is a p-unit. But ∂J is conv(e_2,e_3), containing no unimodular basis indicator, and min K over it is log 2, by (3). More generally this same-path rank-one calculation gives exact agreement at all primes iff the gcd of the absolute entries on maximal-shift nonzero columns is one. Neither a positive determinant budget nor failure to find an admissible unit basis implies a positive actual prime loss.

The [near-basis estimate](binary-determinant-near-basis-stability.md) bounds the normalized budget in the excess inequality without replacing the prime-specific comparison by a single unweighted determinant.


## Limit along any basis-favoring shift ray

Even if the basis indicator is not initially a subgradient, the actual prime loss profile on the ray \(\beta+u e_I\) converges to the valuation profile of \(d=\det B_I\). In fact
\[
 \sum_p\log p\,\big|L_{B,p}(\beta+u e_I)-v_p(d)\big|
   =o\!\big(\log u/u\big).
\]
In particular, the aggregate tends to \(\log|d|\). This is a statement about the actual binary scores, not merely about the determinant budget.

Use the same normalized integral \(B'\) with its unit basis. Put \(f(t)=J_B(\beta+t e_I)-rt\). This function is convex and nonincreasing because every subgradient has mass at most \(r\) on \(I\). It is bounded below by the sum of the original shifts on \(I\), by restricting \(B'\) to its unit columns. For any subgradient \(a(t)\) at the point on the ray, let \(\tau(t)=r-\sum_{i\in I}a_i(t)\). The scalar \(-\tau(t)\) is a subgradient of \(f\), and
\[
 t\tau(t)\le 2\big(f(t/2)-f(t)\big)\longrightarrow0.
\]
The [near-basis bound](binary-determinant-near-basis-stability.md), applied to the fixed normalized matrix and its unit basis, now gives \(\mathcal K_{B'}(a(t))=o(\log t/t)\), uniformly over these subgradients.

For \(v=v_p(d)\), exact local normalization gives
\[
 L_{B,p}(\beta+(t+v)e_I)=v+f(t+v)-f(t)+L_{B',p}(\beta+t e_I).
\]
By convexity the difference of the two \(f\) values lies between \(-v\tau(t)\) and zero. The primes dividing \(d\) are a fixed finite set; using \(t=u-v\) controls all their contributions in the asserted rate. Off that set the two presentations have exactly the same losses, with total controlled by the normalized budget at \(u\). This proves the claimed convergence. It does not assert that a basis indicator becomes a subgradient at any finite point on the ray.
