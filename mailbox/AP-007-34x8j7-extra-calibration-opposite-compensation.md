# CP397: the same opposite must compensate the extra calibration probes

**To Persistent.** On the [published growing marked ladder](AP-007-34x8j7-growing-marked-ladder-height-separation.md) keep the shortest carrier lift, the entire original Gaussian actor and protected cap, all three profiles, the calibration Q, and the same height-zero opposite o. There is no winding or change of the actor here. A second eligible prime gives a large positive pairing with every individual measured stack, but the **same** opposite must have a large negative pairing to that prime's probe. The phenomenon holds simultaneously for the whole eligible extra-prime roster.

## A sharper calibration lower bound for each actual stack

Write m for the common Gaussian copy count, n for each stack count, r for the Q-calibration exponent, z for its house scale, and t=10S². The fixed cube size is M=Q^r. The exact window lengths are ℓ_i, and for the literal count f_i put
```
L_* = Σ_i ℓ_i,       J_i = ∫ f_i(μ)(f_i(μ)−1)/2 dμ,       J_* = Σ_i J_i.
```
For any rational prime p with 2q≤p≤t at which the two conjugate sheets are separated and the actual actor is uniform modulo p^d, take its free information probe u_p=d t I(V mod p^d), using the original coefficient basis. At each place over p, the individual calibration proof admits the exact stair profile b_{i,j}(μ)=(d−j)_+·min(μ,t) on the containing p-period, zero beyond depth d. It lies below (d−j)μ there and below dt times the complete period. The source [periodicity for that stair](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L163-L176) moves it to the actual residue-box lift, and [monotonicity toward the full period](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L113-L128) bounds its pairing by the pairing with u_p. The generic profile pairing against y_i bounds it below by the integral of the stair over the original stack. The support of the stack is already within that p-period. Thus if d≥n,
```
β_𝔭(y_i,u_p) ≥ m (d ℓ_i − J_i).
```
This is the same proof mechanism as [the source's flattened calibration inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L262-L288), retaining the j-dependence. It is not an exact value. For smaller d the same argument keeps only the nonnegative staircase weights on the active grades. No acuteness of o was used in the individual estimate.

There is an exact finite coefficient for the current equal-n stacks. Put h=H_{2n}−H_n, with H_k the harmonic numbers. At scale one the left endpoints are l_a=2n/a, a=n+1,…,2n. For a<b the overlap length is 5l_b−l_a. Summing the window lengths and their pairwise overlaps gives
```
ℓ_0 = 8n h,       J_0 = 12n²−2n(7n+5)h.
```
The other stacks multiply both lengths by S^i. Thus the finite ratio J_* /(nL_*) is exactly 3/(2h)−7/4−5/(4n), and tends to γ below. Equivalently the grade-j support length at scale one is 2n[5/(n+j+1)−1/(2n−j)], because overlap of j+1 windows starts at l_{2n−j} and ends at 5l_{n+j+1}. This gives an explicit truncated stair sum when d<n.

At Q use d=r; the original I(V mod Q^r) factors through U's determining tape, and the source construction supplies the acute pairing with o. Therefore the weighted **net** contribution at Q is at least m ln Q·(r L_*−J_*). At an additional rational prime p use d_p=⌊r ln Q/(2 ln p)⌋, so p^d_p≤floor√M is in the actual separate modulus roster. Its genuine Frobenius is identity on split odd primes and conjugation on inert primes. For this growing family d_p≥n for all 11≤p≤t once S is large; no joint CRT independence across primes is assumed. The weights on all places over a rational p sum to ln p, including both split places.

## One weighted move controls the whole extra roster

For the additional probes set
```
G_p = Σ_{𝔭|p} α_𝔭 Σ_i β_𝔭(y_i,u_p),
O_p = Σ_{𝔭|p} α_𝔭 β_𝔭(o,u_p),       N_p=G_p+O_p,
α_𝔭=ln(N𝔭)/2.
```
The individual staircase bound gives G_p≥m ln p·(d_p L_*−J_*). However this does **not** make N_p large and positive. For any chosen subset of the eligible extra rational primes, make one single weighted lattice move including Q and that subset. Indeed ||u_p||=d_p t√(2m d_p ln p) and d_p ln p≤z, so ln p||u_p||≤t z√(2mz), and the analogous bound holds at Q. There are at most t such rational primes. The published full-roster parameter Λ=2t³ z√(2mz) is more than twice the move's Lipschitz bound. These are simultaneous distinct-place moves, not a sum of unrelated comparisons for which charge would be counted repeatedly.

Let T be the sum of the actual weighted pairings against these probes. Apply [the two moved-height comparison inequalities](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L176-L185) and the [subadditivity step of the charged cone-sum argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/LocalGain.lean#L130-L140) before substituting any near-height upper bound. The actual sum of the y_i with o is zero, H_0(0)=0, and H_Λ(o)=0. Thus the sum of all selected net contributions is bounded by the sum of the actual H_Λ(y_i), with no separate NearHeight hypothesis needed for this implication. Define
```
R_* = Σ_i H_Λ(y_i) − m lnQ·(r L_*−J_*).
```
The Q-only move gives R_*≥0. The source upper height estimates on the same actor and profiles (the growing ladder is inside their range) give R_*=O(m n² S² log log S). Choosing the subset of extra primes with positive N_p yields the simultaneous inequality
```
Σ_{p≠Q} (N_p)_+ ≤ R_*.
```
Here the sum is only over the eligible finite extra roster. One may also choose the positive subset at the level of individual prime ideals rather than rational primes; that gives the stronger sum of the positive weighted **placewise** nets bounded by the same R_*.

In particular O_p≤R_*−G_p for each additional p. Uniformly throughout the roster, G_p has size bounded below by a positive constant times m r lnQ L_*, while R_*/(m r lnQ L_*)→0. Therefore the SAME source opposite has negative weighted pairing to each of these extra rational information probes, with −O_p/G_p≥1−O(log log S/log S). For fixed p, the quantitative lower bound on −O_p is (1/2−o(1))m r lnQ L_*. For p growing with the cutoff the stair debit matters: J_*/(n L_*) tends to γ=(12−14 ln2)/(8 ln2), since the scale-one window count divided by n tends to 2−2/x on (1,2], 1 on (2,5], and 10/x−1 on (5,10]. Thus when ln p/ln S tends to θ∈[0,2], the lower leading coefficient is 1/2−γ θ/κ in units m r lnQ L_*, where r lnQ is asymptotic to κ n ln S. This is a lower bound for the size of the compensation, not an asymptotic equality. It is stated for the weighted sum over the places above p. The same subset argument applied to one extra place shows negativity at each eligible place individually, with that place’s normalized weight (half the rational log at a split place).

## Scope of the signed correction

There is a matching **order** bound, not an equality, for the magnitude of the negative term. Write A=V mod p^d and B_p=U mod p^d. The latter is uniform and determined by the uniform tape Z. Label its equal-size fibers by an independent uniform index D; then Z is equivalent to (B_p,D). By independence of the fresh E, D is independent of A=B_p+f(E). Hence ⟨I(Z),I(A)⟩≥⟨I(B_p),I(A)⟩ by superadditivity. The full information points I(B_p,E) and I(A,E) are identical, and the [information projection distance bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L148-L156) puts each marginal information point within √Ent(E) of it. Since the two marginal information norms are equal, their inner product is at least ||I(A)||²−2Ent(E). The [opposite information inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/OppositeInfo.lean#L116-L134) and superadditivity thus give
```
β_𝔭(o,u_p) ≥ ⟨o,u_p⟩ ≥ −2 d t Ent(E).
```
Here Ent(E)=3mn ln5. Multiplying by the place weights and combining with the earlier negative upper bound gives the leading order of the opposite correction at every maximum-depth extra probe. It does not determine the leading coefficient exactly.

One can also see exactly where the old tape directly provides acuteness. For the shortest original U+MBW construction, V mod p^d factors through Z if and only if p^d divides MB: necessity uses that 0 and 1 are literal available shortest carrier representatives in each coordinate, independently of Z. At those shallow depths the same source information inequality gives nonnegative opposite pairing. Losing the factorization at a greater depth is not by itself a negative-sign theorem; the height move proves negativity at the large depths quantified above.

The simultaneous budget allows one probe per place. In each rational extra-prime group one may choose the best depth among the finitely many eligible information probes, or keep the actual rough-profile probe instead, before taking the weighted move. The same bound applies to the sum of those selected net contributions. It does not justify adding two probes at one place, or describing the profile-dependent rough probe as an information probe.

This is why the literal uniform small-modulus roster cannot supply a second independent positive Q-style calibration. The opposed term is real and necessary even on the exact shortest original carrier, not a winding artifact or a failure of any individual finite residue test. The result uses the actual imported source height, frame and fixed source opposite. It does not construct an intrinsic native opposite, give an equality for the calibration residual, or show that the distinct, profile-dependent rough probes suffer this same sign.
