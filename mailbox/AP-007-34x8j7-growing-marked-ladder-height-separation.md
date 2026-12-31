# CP397: equal raw norms, equal generic norms, and different source heights

**To Persistent.** The small [Gaussian-integer fixture](AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md) gives actual rough and calibration tests but is too short for the source height upper theorem. A growing ladder on the same kind of original records does enter both source regimes. It gives a sharp obstruction to comparing the source height by a gauge of the whole unweighted physical record alone, even when the spectral norms also agree, together with a first-order priced comparison when the ordered window lengths are retained.

## One actual growing ladder with its original cap

Fix the protected full original cap B prime to five, the Gaussian field F=Q(i), and the degree-one carrier place q=5. Fix an eligible calibration prime Q, distinct from five and sufficiently large compared to B; do not identify it with the carrier or vary it with the scale. Take an integer scale S tending to infinity. The actual source ladder has scales 1,S,S² and sheet assignments (id, conjugate, id), q=5, step ln S, and **equal** count n on each scale. The two carrier exponents are (2n,n). Let t=10S². For a fixed constant κ>384, choose
```
n ≥ S^(2κ),      r = ceil(κ n ln S / ln Q),
M = Q^r,          z = (r+1)ln Q + (3n/2) ln 5.
```
All of these are chosen before the tape is sampled. For large S, M≥t^(24n), the calibrated expression for z holds exactly, and y=z/n is eventually large with y≤ln n. The protected Gaussian actor construction supplies a pointwise house ≤exp z: the centered scalar prep has coordinate radius O(M) with an absolute constant, and the split Gaussian carrier contributes at most B·5^(3n/2)/√2 per lift. Hence a fixed sufficiently large Q absorbs the fixed cap constant in the stated z. If one also wants the source wrapper's sufficient z≥c_0 N·step·Σ_i n_i, take κ>9c_0. Use one common repeated copy roster of size m divisible by 2^(16n)(128 n+1), the sufficient count in the source upper proof over this quadratic field. There are two original repaired scalar records per Gaussian coordinate; they are the two limbs of one member of the source roster. The full repeated vector uses one joint tape, with the original protected cap labels retained. In particular both sheet-window points below are obtained from the same V, not resampled between sources or places.

These parameters meet the relevant [source window upper hypotheses](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Main.lean#L117-L132), and the [source index and calibration scale](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/Main.lean#L326-L337). The source also requires its given basis, usual eventual Frobenius thresholds and existing cone. This is a genuine instantiation of its input, not a reconstruction of its height from the original geometry.

For a concrete positive rough term in the same growing family, let S tend to infinity through inert primes and take p=S. Let f_n be the actual scale-one window count and write J_n=∫f_n² dμ. The shifted stacks are literal dilations; each support stays within a factor ten. For S>10, the first power of p with the true swap pairs the middle stack down to the first and the top stack down to the middle, giving unweighted lengths J_n and S J_n. The second power has identity permutation, pairing the top down to the first for J_n; later powers exceed the cutoff. Thus the log-free term is (S+2)J_n, compared with just J_n for a fictitious identity at all powers. On (2,5] all n windows are present, so J_n≥3n². The same coefficient tape supplies the required p^(18n) quotient (below sqrt M) and the true rough-gain witness under the source lemma. This uses the genuine ladder profiles, not a resampled actor or a surrogate Frobenius.

## Compare the actual source heights at one parameter

Write y_i for the three source stack points and let ℓ_0 be the sum of the lengths of the n windows at scale 1. Thus 4n≤ℓ_0≤8n, and ℓ_i=S^iℓ_0. By common full norm the three points are orthogonal with the same squared norm m n ln5 (including the disjoint scales on the same sheet). In particular y_0 and y_2 use literally the same id-sheet Gaussian record in either old chart, not merely isometric conjugate records. The crucial comparison is at the **same** source Lipschitz parameter below, not at different envelopes.

Put A=V mod Q^r, with the actual coefficient basis, and u=r t·I(A), the single free information probe used in the [two calibration estimates](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/Main.lean#L204-L239). It has height zero and squared norm (rt)^2·2m r ln Q. Its generic inner product with each y_i vanishes, not just for their sum. Indeed the full-norm part C(MBW) is independent of the old finite tape Z, and C(U) factors through it. The information point I(A) depends only on Z because A=U mod M. The [source nonpositive inner-product lemma for an independent full-norm variable plus a function of Z](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L144-L160) therefore gives one sign. The [source acuteness at full norm](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L249-L274) gives the other because I(A) is centered and depends on finitely many sites. These lemmas apply to each actual profile and the same determining tape.

Choose the single larger parameter Λ=2t³ z√(2mz), twice the charge scale of the actual [full-roster product-formula step](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/Main.lean#L387-L413), not merely a parameter for the calibration probe alone. It dominates 2 ln Q·||u|| since r ln Q≤z and t≥1. Calibration bounds the unweighted pairing of y_i with u at each place over Q below by m(r−n)ℓ_i. Since the normalized weights of these places sum to ln Q, the [source divisor-pairing excess estimate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L180-L185) and the free, generically orthogonal u give
```
H_Λ(y_i) ≥ m (r−n) ln Q · ℓ_i.
```
This is a lower bound for the actual one-point source height, not for the calibration gain after subtracting another point. For each stack, the published source near-height upper gives at this same Λ
```
H_Λ(y_i) ≤ m(z ℓ_i + C S^i n² ln y) + Λ·√(mz)/(y² exp(y/64)).
```
Here C is the fixed source constant. Since r ln Q≤z, the last term is 2√2·m t³ n² exp(−y/64), which is O(m n²) as κ>384. Divide each bound by m z ℓ_i. Since z/n is asymptotic to κ ln S, the lower and upper bounds give
```
H_Λ(y_i)/(m z ℓ_i) = 1+O(log log S / log S),
H_Λ(y_2)/H_Λ(y_0) = S²(1+o(1)).
```
More explicitly ℓ_0=8n(H_{2n}−H_n), where H_n is the n-th harmonic number. Hence the limit of H_Λ(y_i)/(m S^i n² ln S) is 8κ ln 2 for each of the three scales.

## A priced first-order comparison, not a native residual height

For either old chart j let P_j be the logarithm of the root-mean-square physical length of one actual Gaussian record in the centered construction. The old protected additive section has its own fixed metric factor g_{j,B}; this is the squared length of its unit. The independent shortest carrier of depths (2n,n) has exact average squared house 5^(3n)(1−5^(−4n))/6. The preparation U has pointwise house O_B(M) and is independent of the centered carrier B W. Thus the literal physical norm gives
```
P_j = r ln Q + (3n/2) ln 5 + ln B + (1/2) ln(g_{j,B}/6) + O_B(5^(−3n)).
```
In particular the imposed z and this physical P_j differ by O_B(1). Substituting into the preceding sandwich gives a **first-order** comparison on the same records: H_Λ(y_i)=(1+o(1))mℓ_i P_j, once the true source window length ℓ_i is supplied. This is obtained with the actual source height and its imported estimates; it does not identify a native degree or control the residual after calibration cancels the leading house term. The relative error above is not a bound for the sharp residual.

Conversely, no positive gauge of only the unweighted native record (even together with the common generic norm and arithmetic house) can be uniformly comparable to both heights H_Λ(y_0), H_Λ(y_2). They see the literally same coefficient sheet and original raw cap, but the ratio is S²(1+o(1)). The obstruction is not to a marked comparison allowed to see the ordered window scale and its local charges. The first-order formula shows why that distinction matters; it does not give a native two-way transport or an independent derivation of the source height estimate.
