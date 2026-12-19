# One exactly feasible Gaussian cut grid and a correlation bound

For the [full four-cell comparison](sixteen-letter-four-cell-feasibility.md), a strict rational solution close to the native four-bin table can be corrected to the exact native Gaussian bin masses. It is an integrated quadrant comparison, not a conditionally monotone posterior. Neither this finite solution nor the separate upper bound on feasible correlations settles the native comparison at arbitrarily fine resolutions.

## Exact native four-bin feasibility by robust analytic correction

The *exact* native Gaussian masses in four quantile bins solve all the finite cell constraints at that resolution. This proves no passage to finer grids.

Use the rational approximation $P_0$ displayed in the replay, with denominator 160,000, and a strictly feasible mixed allocation $M_0$, with entries over 480000000:
  [[28324159,32390386,14605977,3686388],
   [558614,32344795,31373385,14978388],
   [558614,17965545,31569939,7795584],
   [558613,7299274,12450699,3539640]].
The exact signed marginal, row calibration, and PQD equations are the constraints of the [rational feasibility criterion](sixteen-letter-four-cell-feasibility.md). The [exact replay](../../computations/check_sixteen_letter_native_four_bins.js) proves M0 and P0−M0 entries all exceed 1/1000; every PQD gap with an internally nontrivial cell Y cut exceeds 1/1000 too (ambient-normalized). All other gaps are identities. For exact native four-bin target P, the outward interval quadrature verifies max_ij |Δ_ij|<η=1/4000, where Δ=P−P0.

Both tables have uniform bin row and column sums. For each U bin i, in the second Y bin (still negative), replace M0_i1 by M0_i1+(2/3)(Δ_i0+Δ_i1), leaving other entries unchanged. The coefficient 3 on this negative Y bin shows the weighted mixed row relation now holds for exact native P. Column M sum is unchanged since the relevant Δ columns sum to zero. Positivity/capacity loss is at most (7/3)η, below 1/1000.

Check the integrated PQD gaps on the real exact target by exact slack. In any column of a perturbation with total column sum zero and per-entry bound b, its upper-bin tail sum over four bins has absolute value at most 2b (use the shorter of the upper tail and its complement). For M the only changed column has per-entry error at most (4/3)η, so each gap changes by at most (8/3)η, by factoring (1_{column in Y upper tail}−β) where β is its fixed conditional Y upper mass. For H, the first negative column changes by Δ_i0, second by (Δ_i1−2Δ_i0)/3, each bounded by η; the full H row change is (Δ_i0+Δ_i1)/3. Therefore its relevant gap has absolute error at most 2η+4η/3=(10/3)η. For Q, the two positive columns are unchanged apart from Δ; its only nontrivial Y upper cut has gap perturbation per row (1−β)Δ_i3−βΔ_i2, bounded by η and again column-zero in sum, so its integrated gap changes by at most 2η. These three losses are all less than 1/1000. Thus the corrected real table is an exact feasible member of the native four-bin system.

The corrected mixed table also genuinely violates pointwise monotonicity on positive Y: those two columns were not altered, and its conditional U>0 probability is higher in the first positive Y bin than the second. This proves an exact native-grid positive case using integrated, not pointwise, quadrant comparisons. Filling the four bins with their correct one-variable conditional marginals as described in the feasibility proof gives full PQD on the continuously interpolated table and matches precisely the native Gaussian law at the original 3×3 internal cut grid. The interpolation does not recover the native pair between the grid cuts. This statement remains compatible with unresolved finer feasibility.

## An analytic upper bound on feasible correlations

This argument holds for a variable candidate Gaussian correlation ρ≥0, with the original physical sign/Y masses fixed. It is a bound within the stated common-nonquarter architecture, **not** a resolution for the native ρ=√p≈.6369.

Let E_T={X≤−T}. The actual Q=++ label is supported in Z>0. Given E_T, X+T→0 in probability, since for ε>0 the Gaussian tail shift bound gives Φbar(T+ε)/Φbar(T)≤exp(−εT). The independent standard-normal residual (Z=ρX+√(1−ρ²)G) consequently puts Q in conditional mass o(1) for every fixed positive ρ. Equality of the H,M1,M2 X marginals then forces
   P(M1∪M2 | E_T) = (2/3)[1−P(Q|E_T)] → 2/3.
On the other hand the exact original mixed negative-Y capacity is
   P(M1∪M2, Z≤−x) = ∫_x^∞ 2Φbar(z)φ(z) dz = Φbar(x)^2
for x≥0, by the original literal sign density and elementary differentiation.

If ρ=1/√2, take x=T/√2+δ with fixed δ>0. Mills bounds, or the Gaussian shift inequality and Mills bounds at T, show Φbar(x)^2/Φbar(T)→0 since the extra factor exp(−√2δT) dominates all polynomial factors. Therefore the mixed conditional fraction is at most (P(Z>−T/√2−δ | E_T)+o(1)). Conditionally on E_T the variable (Z+T/√2=(X+T)/√2+G/√2) converges in law to N(0,1/2), as the residual stays independent. Letting T→∞ and then δ↓0 bounds the mixed fraction by 1/2, contradicting 2/3. If ρ>1/√2, choose κ∈(1/√2,ρ) and x=κT; capacity ratio is exponentially negligible and (P(Z>−κT | E_T)→0). These tail contradictions do not use quadrant dependence.

With PQD imposed, the feasible correlations form a nonempty closed downward interval. Nonempty: at ρ=0 make X independent of the original Z,S and all tests hold with equality. Downward: for 0≤ρ_1≤ρ_2 replace feasible (X) for ρ_2 by (X_1=(ρ_1/ρ_2)X+√(1−(ρ_1/ρ_2)^2)G'), with fresh independent normal (G'). This retains all fixed Z/S laws and common nonquarter X law, while giving the required bivariate Gaussian marginal. Integrated PQD is retained because each conditional X_1 upper tail is a nondecreasing function of X, and integrating the original upper-tail inequalities (layer cake) establishes the new ones. Closure: if feasible correlations converge, the fixed Gaussian mixtures converge weakly and are uniformly tight; extract a common subsequence of the four subprobability measures as in the main compactness proof. All limiting score-cut boundaries remain null and every constraint passes. Hence some (ρ_c<1/√2) separates this feasible range from the excluded higher correlations, since the endpoint itself is impossible and the feasible set is closed. No lower bound (ρ_c≥√p) or obstruction at the actual native parameter follows.


Independent exact arithmetic verified the strict feasible capacities and quadrant margins. It also checked the actual Gaussian entry error bound $1/4000$ and the correction factors, including the fact that the decreasing mixed tail on the two positive bins is unchanged by the correction.
