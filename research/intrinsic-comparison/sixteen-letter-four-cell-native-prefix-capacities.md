# Strict prefix capacities at every native first-score cut

This verifies the exact one-dimensional hypothesis in the [central allocation theorem](sixteen-letter-four-cell-native-nonpositive-comparisons.md). Fix the two native tails at \(X=\pm5\). Let \(a_t(y)=\Pr(-5<X\le t\mid Y=y)\), \(d(y)\) be the true residual mixed conditional probability after both tails, \(w(y)=1+2\,1_{y<0}\), and \(\phi\) be the standard normal density. The surplus in the weighted prefix capacity is
\[
  g(t)=\int w\min(d,a_t)\phi-2\int_{y<0}a_t\phi
       =\Phi(t)-\Phi(-5)-\int w(a_t-d)_+\phi .
\]
The following proof establishes \(g(t)>0\) for every \(-5<t<5\). In the central allocation proof the densities \(d(y)\phi(y)\) and \(P_i(y)\) are used; here \(d\) and \(a_t\) are conditional probabilities.

## Outward enclosures below the middle cutoff

Write ρ=√(1−3 log(3)/(8 log(2))), τ=√(1−ρ²), B(u)=Φ(−ρu/τ), q(y)=2Φbar(|y|), w(y)=3 for y<0 and 1 for y>0, a_t(y)=P(−5<X≤t|Y=y), b_t(y)=P(t<X<5|Y=y). The actual residual mixed conditional probability d(y) after the two literal |X|≥5 assignments satisfies d≤q. Its lower envelope d_L is q−min(.49q,P(X≤−5|y)) for y<−.04, (1−.000003)q for y>.04, and q−P(|X|≥5|y) otherwise. Indeed the forced triangle lives in |y|<1/25; the negative extra is ≤.49q and ≤the low native X tail. The positive extra is ≤(8 Φbar(5)/.936)q<.000003q by the exact ±5 tail proof. Bounds at the finitely many endpoints are immaterial.

For t≤1 certify ∫w min(d_L,a_t)φ−2∫_{y<0}a_tφ>0. Restrict its first term to |y|≤9 and bound its second omitted tail by 2 Φbar(9). For 1<t<2.5, the exact prefix gap can be written as 2∫_{y<0}b_tφ−∫w(d−a_t)_+φ because ∫wdφ=2∫_{y<0}(a_t+b_t)φ by the true full rows minus the exact tails. Lower bound this gap with q replacing d in the loss term. In that case the omitted loss is ≤4 Φbar(9)^2. This removes cancellation near the right part of this finite range.

Uniform elementary quadrature envelopes on |y|≤9: the integrands a_tφ and b_tφ have absolute log derivative <21, since a native conditional kernel log derivative is bounded by 9+(.637/.594)(5+.637·9)<21 for |u|≤5. The integrand qφ has bound 19 because normal hazard h(x)≤x+1 for x≥0 (prove from normal integration or the monotone Mills bounds; for x<1 it also follows from h(x)-x decreasing and h(0)<1). For y<−.04 on the branch of d_L where the negative-tail term v(y)=P(X≤−5|y) is subtracted, v≤.49q, and |v′|/v<.83·7.5: the inverse Mills bound h(z)<z+1 if its tail argument z≥0, and h(z)≤h(0) if z<0, because z≤5/τ<6.5. Thus |(log d_L)′|≤(10+.49·.83·7.5)/.51, and adding |y|≤9 still gives <35. The other branch is just .51q. For |y|≤.04, P(|X|≥5|y)<.001, its derivative has magnitude <.001, and q>.96 from the normal density; this immediately gives log derivative <35 after multiplying by φ. The y>.04 branch is a constant multiple of q. The min of two positive functions with the same log Lipschitz bound has that bound. The meshes split at each of y=−.04,0,.04. For subinterval length h, a log Lipschitz L gives elementwise lower factor 1−Lh/2 and upper 1/(1−Lh/2) multiplying the midpoint value. For the suffix loss, bound (qφ−a_tφ)_+ only after applying the distinct one-sided midpoint factors.

Floating code is a directed interval enclosure, not a sampled Gaussian calculation. The rational constants for log and π use respectively the atanh series and Machin's identity with geometric/alternating remainders. For tailpoint below 1.5, integrate the alternating exponential series, with omitted positive first term k=30 enclosing the remainder. For the continued fraction at positive z>1.5, let I_n(z)=∫₀∞ t^n exp(−zt−t²/2)dt. Integration by parts gives I_{n+1}+zI_n=nI_{n−1}. Thus R_n:=I_n/I_{n−1}=n/(z+R_{n+1}), where 0<R_90≤90/z; and Φbar(z)=φ(z)/(z+R_1). The positive polynomial for exp(-z) is enclosed by the even truncation and the next alternating term, followed by seven directed squarings. IEEE round-to-nearest elementary operations and NumPy nextafter immediately enclose each operation; the positive reductions sum at most 90000 nonnegative entries, with a 10^−10 relative padding covering ordinary binary64 positive summation error (and at most an irrelevant subnormal error on exact zeros, accounted by final directed rounding; Gaussian terms used for certified minima/lower targets are normal). The 10^−10 cushion exceeds the worst-case 90000·2^−53/(1−90000·2^−53). No scipy normal routines are used. 


## Certifying the cuts between interval endpoints

For t≤1 use the left prefix enclosure with a true lower d_L(y) from the tails. For 1<t≤2.5 use the corresponding right suffix enclosure with q_M replacing d in the loss term. To verify *every* real cutoff between checked endpoints, set z=Φ(t), and write A(z,y)=a_t(y)φ(y). Its z derivative is the conditional Gaussian Y-density at X=t; its z second derivative is
  ∂²_z A(z,y) = [ρ(y−ρt)/(τ²φ(t))] φ_τ(y−ρt).
Consequently on t∈[t₀,t₁],
  ||∂²_z A||_{L¹(wdy)} ≤ 3ρ√(2/π)/(τ min_[t₀,t₁]φ) < 2/min_[t₀,t₁]φ.
This is an L¹ estimate before interpolation, so no false exchange of integral and pointwise supremum is needed. The Green function for a function minus its endpoint chord has one sign and absolute integral (z−z₀)(z₁−z)/2. Its Banach-valued integral shows
  ||A(z)−((1−θ)A(z₀)+θA(z₁))||_{L¹(wdy)} ≤ θ(1−θ) (Δz)²/min φ.
The positive part is convex and 1-Lipschitz. Apply this inequality to ∫w(A−dφ)_+ to obtain
  g(t) ≥ (1−θ)g(t₀)+θg(t₁)−θ(1−θ)E,
  E=(Δz)²/min_[t₀,t₁]φ.
The code encloses E upwards. In a piece with t₀>−5, min(certified endpoint gaps)>E/4 suffices. For the leftmost piece with exact g(−5)=0, check g(t₁)>E, giving a positive lower bound θ(g(t₁)−E) at every interior point; no asymptotic or untested small-cut gap remains.

The [directed interval replay](sixteen-letter-four-cell-native-prefix-left.py) uses a signed interval divider and verifies 86 contiguous rational pieces covering [-5,5/2], 87 endpoints; max dyadic depth 2, max midpoint mesh 2500. Minimum certified piece slack >2.2413896033×10^−8, on the leftmost [-5,-39/8], where endpoint gap at -39/8 >6.6975074986×10^−8. The certificate concerns the true d via outward envelopes. The rightmost range is verified analytically below.

## Uniform control of the column clipping loss

For |y|≥3 a_t(y)≥φ_τ(ρ |y|) by taking the unit X interval on the sign of Y, contained in [−5,2.5]; the density there is at least the boundary-at-zero density since ρ|y|≥1/2. Its ratio to q_M is ≥(φ(0)/.772)exp(.156y²)>1. For 1≤|y|≤3, the two outside normal tails give a_t>.77, again above q_M≤2Φbar(1)<.34. For .03≤|y|≤1 the two tail bound is 1−a_t<.009, below 1−q_M≥2φ(1)|y|>.48|y|. Thus clipping can occur only on |y|<.03, where |ρy|<.02. Write b(t)=Φbar((t−.02)/.772)+Φbar((5−.02)/.772)≤2Φbar((t−.02)/.772). Then d₀−a_t≤b(t)−.48|y|. From w≤3 and φ≤.4, integration of the positive triangle over both signs is ≤(1.2/.48)b(t)^2<5b(t)^2.

## Below t=4.75

For 2.5≤t≤4.75 the suffix quota is at least .5 φ(t+.25) Φbar(.829(t+.25)), by using the first quarter-unit. Put A=(t−.02)/.772, D=.829(t+.25). Mills bounds give the loss/suffix upper bound
  [40(D+1/D)/A²] exp(−A²+((t+.25)²+D²)/2).
The two summands in (D+1/D)/A² decrease, since (t+.25)/(t−.02)² and 1/((t+.25)(t−.02)²) do. The quadratic exponent has negative slope at 2.5 and decreasing derivative thereafter. At 2.5 the bound is <.21 by exact outward arithmetic; hence strict prefix slack throughout this band.

## The shrinking rightmost strip

For 4.75<t<5, let ℓ=5−t. On |y|<.03 the residual nonmixed sign column κ_cent(y)−d₀(y) is at least .47|y|: the literal nonmixed column ≥.48|y|, and both prescribed tails consume <.01|y| by the verified same-sign tail second-moment bound. Thus
  d₀−a_t = Pr(t<X<5|Y=y)−(κ_cent−d₀)
        ≤ ℓ D₀−.47|y|,   D₀=φ((4.75−.02)/.772)/.770.
The same triangle integration bounds clipping loss by 5ℓ²D₀². The suffix quota is ≥2ℓφ(5)Φbar(.829·5). The [exact right-prefix verifier](sixteen-letter-four-cell-native-prefix-right.js) proves (5/4)D₀²<2φ(5)Φbar(.829·5). This covers the full final strip, including cuts approaching the seam, not just the candidate's last nontrivial bin boundary. At t=5 both vanish and no strict prefix test is required.

## Exact outward scalar checks

The retained 105 alternating-series terms end on a positive term, so the first omitted remainder is negative. All computations affecting comparisons are directed fixed-point BigInt. The same-sign second-moment bound is in the [explicit tail certificate](sixteen-letter-four-cell-explicit-tail-seams.md).

