# CP-057 / CB55–56 — Logistic exceptional families as a same-object comparison test

**Scope:** D/main, F0.5c, all three active channels. Audit of the externally supplied simultaneous-proximity construction, followed by deductions on the actual CB16/CB37 exterior and CB41/CB46/AP70 mixed indexed quotient. The external manuscript is a mathematical preprint/source, not a Lean certificate. The project is not adopting a new axiom, a new target degree, or a new main research branch. No GP, abc, AP4 or RAG-P1 proof.

## Source and audit

The external input is [Alex (ascendnoosphere)](https://github.com/ascendnoosphere)'s *Logistic Geometry and Large Primitive Sums*, dated 3 December 2026, [pinned source](https://github.com/ascendnoosphere/Stuff/blob/151aff3fdd08c14548ee192e51bea9e29ed6d2bb/Dec04/LogisticBounds.tex), Git blob f5c5878b3d90e1ebed9825f556fd7aee490dce57. Source sections on the logistic energy/entropy, central sections, arithmetic transfer, simultaneous local proximity, semistable discriminant and packing (lines 201–891) were read directly at that pin. The labels s03:energy, s03:central-volume, s03:transfer, s03:near-collision and s03:szpiro identify the decisive results. Credit Alex for the logistic construction and its original arithmetic consequences; distinguish them from the project's CB55–56 applications and deductions below. No source archive is copied and no priority over all contemporary work is asserted.

For historical comparison, Bright, *A new lower bound in the abc conjecture*, Canad. Math. Bull. 67 (2024), 369–378, DOI 10.4153/S0008439523000784, [published article](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/new-lower-bound-in-the-abc-conjecture/0D2A89857D86DA3CAE1D41930E408F17), equation (1.2) and Theorem 1.1, and van Frankenhuysen, J. Number Theory 82 (2000), 91–95, DOI 10.1006/jnth.1999.2484, are the earlier lattice lower constructions. Bright's stated scale is sqrt(log c)/log log c, not sqrt(log c/log log c) (some PDF text extractions obscure the denominator placement). The published HTML confirms the scale and the earlier coefficients 6.563 and 6.068. The logistic coefficient 4 sqrt(e) is slightly larger than those cited numerical bounds. This comparison is not an exhaustive priority search. We do not work on optimizing that constant.

### Independent mathematical check of the external construction

Let H be the auxiliary upper height, S_0 a fixed nonempty prime set, alpha_p>0 with sum 1, and t>lambda>=0 fixed. The following is the source construction, with its essential estimates re-derived for this application.

For logistic CDF F and potential V(x)=2 log(2 cosh(x/2)), one has V'=2F-1 and density F'=exp(-V). Differentiating E|x-Y| for logistic Y and comparing at positive infinity gives E|x-Y|=V(x); E|Y-Y'|=2 follows by integrating 2F(1-F). The CDF integral formula for two independent variables gives
\[
 2E V(X)-E|X-X'|-2=2\int_{\mathbb R}(G-F)^2.
\]
All three integrals used in the subtraction are finite under the stated first-moment hypothesis. This proves the energy bound without assuming that X has a density.

In W_n={sum z_i=0}, r=n-1, tau=n^{-1/4}, take the convex symmetric section of {sum V<=n(2+tau)}, dilated by (1-tau)H/((1+tau)n); call it B. Applying the energy bound coordinatewise to any law on B yields mean pairwise l_1 distance <=2H(1-tau). Thus any m mutually >2H-separated points in a translate of B satisfy 1-1/m<1-tau, so m<1/tau. Fundamental-domain averaging gives a nonzero lattice vector of l_1 length <=2H whenever the lattice determinant is <tau vol B. The strict inequality is retained.

For the volume normalization: the sum of n independent V(Y_i) has mean 2n and variance O(n), hence concentration in [n(2-tau),n(2+tau)] with probability 1-o(1). Since the product density there is <=exp(-n(2-tau)), the full body's volume is >=exp(2n-o(n)). Its orthogonal projection length onto the all-ones normal line is O(sqrt n), since V>=|x|. Brunn–Minkowski and symmetry give a maximal central section, hence central section volume >=exp(2r-o(r)). The upper bound follows by coarea: the product logistic density integrated over W_n is sqrt(n) times the n-fold convolution density at zero, at most sqrt(n)/4; the density on the section is >=exp(-n(2+tau)). Thus the scaled section has
\[
 \log\operatorname{vol}_r B=r(2+\log H-\log r+o(1)),
\]
where the error is independent of H. This is Euclidean section volume, not a replacement for the real Hodge metric of the arithmetic objects.

Use the primes S={p<=t sqrt(H), p notin S_0}, A=prod_(p in S)p and r=|S|. For a modulus Q supported on S_0, the congruence kernel of m -> prod p^m_p in (Z/Q)^* maps into W_(r+1) by logarithmic coordinates and last coordinate -sum m_p log p. Its determinant is [Z^r:kernel] sqrt(r+1) prod log p, by the Gram matrix I+11^t, and the index is <=phi(Q). For a nonzero difference vector, separate positive and negative exponents to coprime integers u,v congruent modulo Q. They are unequal by unique factorization, and the logarithmic vector length is 2 log max(u,v). Set a=min(u,v), b=|u-v|, c=max(u,v). The actual support gives
\[
 Q\mid b,\qquad \operatorname{rad}(ac)\mid A,\qquad
 \frac c{\operatorname{rad}(abc)}\ge
      \frac{Q}{A\operatorname{rad}(Q)}\frac cb .           \tag{55.1}
\]
Indeed rad(b)<=b rad(Q)/Q when Q divides b.

Write T=tau vol B/(sqrt(r+1) prod log p). The prime number theorem and partial summation give r~t sqrt(H)/log(t sqrt(H)), sum log p=r log(t sqrt(H))-r+o(r), sum log log p=r log log(t sqrt(H))+o(r). Substituting these into the determinant threshold yields
\[
 \log T-\log A=(2t(3-2\log t)+o(1))\frac{\sqrt H}{\log H},
 \qquad \log T=t\sqrt H+o(\sqrt H).
\]
Removing the fixed S_0 changes only negligible terms. Put eta=exp(-lambda sqrt(H)), and use the slab |z_(r+1)|<=eta/2 of B. Its volume is at least eta vol B/(6H), by symmetry and monotone parallel-section volumes (Brunn–Minkowski); the constant coarea factor cancels. Put L_H=log(T eta/(12H)) and k_p=floor(alpha_p L_H/log p), Q=prod_(p in S0)p^k_p. For sufficiently large H all k_p are positive, and phi(Q)<=Q<=T eta/(12H), strictly below the slab threshold. The same averaging argument with the slab gives a difference of length <=2H and absolute last coordinate <=eta. It yields log(c/a)<=eta and b/c<=eta. In particular
\[
 \begin{split}
 \log Q&=\log T-\lambda\sqrt H-O(\log H),\\
 v_p(b)\log p&\ge((t-\lambda)\alpha_p-o(1))\sqrt H,\\
 h:=\log c&\le H,\quad
 h\ge\log Q+\lambda\sqrt H=(t+o(1))\sqrt H,\\
 \Delta:=h-\log R&\ge
  (2t(3-2\log t)-o(1))\sqrt H/\log H ,
 \end{split}                                                    \tag{55.2}
\]
where R=rad(abc). The last assertion uses (55.1); the loss lambda sqrt(H) in log Q is recovered by the proximity factor. The source's simultaneous-proximity proof is sound at this scope. The entropy inequality in the source follows from the indicated quantile substitution and Jensen, extended to bounded compactly supported densities by Gaussian convolution; the near-full-dimensional packing/volume application uses the actual Euclidean projection Jacobians and central sections. There is no need to identify an arbitrary arithmetic quotient norm with such a logarithmic section.

The source's specific semistable Frey model also checks: if 32 divides b, set U=b, V=a or -c with V=1 mod 4. Substitution x=4X,y=8Y+4X into y^2=x(x-U)(x+V) gives integral coefficients a_1=1,a_2=(V-U-1)/4,a_4=-UV/16. Its c_4=U^2+UV+V^2 and discriminant=(abc)^2/256; c_4 is a unit at every prime of abc, with v_2(discriminant)>=2. The model is minimal with multiplicative reduction at those primes and good elsewhere. Thus N_E=R for this model. Retaining (55.1) with lambda=0 and a/c>=e^(-1) yields log(|Delta_E|/N_E^6)>=(24 sqrt(e)-o(1))sqrt(H)/log H and log N_E<=H, hence the source's lower restriction 36e on the epsilon log^2(1/epsilon) log of the optimal Szpiro constants. This is not a semistability assertion about every original Legendre equation and is not an upper bound.

## CB55. The actual all-weight mixed/exterior benchmark

Take t=sqrt(e), 0<lambda<t and 2 in S_0. Retain the original label b for the constructed difference, even when relabeling to put the smaller summand first in the real period formula. The depth at 2 is eventually >4, so all three channels are active: b tends to infinity, a/c tends to one, and a,c are odd and unbounded. At every p in S_0 the original Tate contact is d'_p=v_p(b)-4 1_(p=2)>0 eventually. The real cusp height h_infty=log(c/min(a,b))>=lambda sqrt(H). There is no prescribed splitting field or leading unit, no prescribed *exact* depth, and no implication that h~H. We cannot conclude either that the actual deficit is o(h) or that it is >=epsilon h for any fixed epsilon. The guaranteed lower scale is sublinear.

Let delta=h-log R_*. Here R_*=R on these triples because every bad prime is active, including 2. Formula (55.2) gives
\[
 \delta\ge(4\sqrt e-o(1))\sqrt H/\log H
       \ge(4\sqrt e-o(1))\sqrt h/\log h,                 \tag{55.3}
\]
using the eventual monotonicity of sqrt(x)/log x and h<=H. Define K_*=max(2,floor((1+h)^(1/5))) as in AP20. CB36–37 and CB46 apply for **every** even k in [4,K_*]. For any one of the three channels i, the actual CB37 lattice J_(k,i), with the original exterior regulator metric and geometric partial collision modification, has an explicit carried element z_(k,i)=D_k^2 (R_*/A_i)e_i, with index <=(D_k G_*)^2. The real norm and covolume both satisfy
\[
 \log\|z_{k,i}\|_\infty,\quad \log\operatorname{covol}J_{k,i}
 =-\delta+O(k\log(2+k+h)+\log D_k+\log G_*).
\]
The two quantities need not be equal; the statement is the separate estimate for each. The actual common indexed quotient M_k of CB41, now with the all-weight real metric of CB46 and the actual AP70 mixed realization, has finite lattice sandwich (41.1) with basis f(bar z)=1. Thus D_k R_*/u_0 times bar z is an actual carried integral element of M_k, with index <=D_kG_*; its real norm has the same estimate, as does its covolume. We have not assigned the target metric from the desired inequality. AP70's additional local mixed-image saturation is still charged when comparing to the local images; the global indexed quotient lattice itself is unchanged by that local correction.

Since log D_k=O(k log(2+k)) and log G_*=O(log(2+h)), the uniform error E(h)=O(h^(1/5)log(2+h)) is o(sqrt(h)/log h). Consequently on the same fibers every retained block has an actual short integral element of norm <=exp(-(4 sqrt(e)-o(1))sqrt(h)/log h), in both the exterior and common indexed quotient formulations. Direct sums have w=floor(K_*/2)-1 independent short elements, carrying index with logarithm O(w E(h)), and the same per-rank covolume estimate. A choice of channel per weight does not change this conclusion. This is a genuine nonvacuous benchmark for the current full-weight objects, not a proof of their independent lower degree.

### All-channel repeated-prime budget test

Retain the support and exact modulus of the construction. Write m_i=log(n_i/rad(n_i)) for n_i=a,b,c. From h>=log T-O(log H), rad(ac)|A and a/c>=1-eta, both m_a,m_c>=log T-log A-O(log H). Since Q divides b, m_b>=log Q-log rad Q=(sqrt(e)-lambda-o(1))sqrt H. Hence
\[
 \min_i m_i\ge(4\sqrt e-o(1))\sqrt H/\log H .
\]
This is a simultaneous obstruction to obtaining a *certificate* of subdeficit-scale cost from the crude CB37 upper estimate m_i+2log G_*+log D_k, even with adaptive channel choice. It is not a lower bound for the actual class map norm, and does not disprove geometric switching at epsilon-height scale. CB38's marked quotient already removes the repeated-depth term from the active-place forward budget, so this test favors that refinement over the earlier unscaled full-class map. Do not equate the marked quotient with free removal of the pure Frobenius or affine translation costs.

## CB56. Necessary comparison loss for a lower-bounded image, and actual prescribed-place test

First let J be a direct sum of the actual retained exterior lines (or the corresponding actual M lines), using the orthogonal direct-sum real metric. One may use any nonempty subset of retained weights. Suppose a rational comparison F:J_Q -> N_Q of rank r>0 is proposed, with genuine integral lattice gauges and Euclidean real norms. Let N' be the saturated intersection of its rational image with the target lattice, with its subspace metric. Require an **independently established** bound log covol(N')>=-r a(h), where a(h)=o(sqrt(h)/log h) along the benchmark (for example O(log(2+h)) at fixed rank). This is a hypothesis on the actual saturated image, not an assertion that a minimum quotient-slope estimate automatically bounds every subspace.

Put B^+(F)=sum_v log^+||F_v||. Choose r independent images among the explicit carried elements, which span J_Q. Their finite denominator exponents are bounded by the local positive operator logarithms divided by log p. Clear them simultaneously by an integer D with log D<=sum_(p finite) log^+||F_p||; this uses actual lattice gauges over Q. Their scaled wedge has volume at least covol(N') and, by Hadamard, at most exp(r(B^+(F)-delta+E(h))). It follows that
\[
 B^+(F)\ \ge\ \delta-E(h)-a(h).                           \tag{56.1}
\]
Thus every nonzero-rank comparison of this kind on the logistic families must pay at least (4 sqrt(e)-o(1))sqrt(h)/log h. The same conclusion holds for a single fixed weight and for a triple-dependent choice among the three selected lines. This strengthens the fixed-line necessary budget to rank mixing without any presumed independent positivity of the existing quotient. It does not apply to a map whose lower bound on the actual image has not been proved, or to an arbitrary relative operation. For comparisons over extensions one must separately check normalized adelic determinant and discriminant accounting.

The epsilon-height constant restriction follows already at fixed weight over Q. If B^+<=epsilon h+C_epsilon and the lower-bound allowance is uniform independently of epsilon on this subdeficit scale, apply (56.1) with auxiliary H=e/(epsilon^2 log^2(1/epsilon)), using (55.2) rather than assuming h=H. Then
\[
 \liminf_{\epsilon\downarrow0}\epsilon\log^2(1/\epsilon) C_\epsilon\ge e .
\]
Here C_epsilon is the additive comparison allowance; target-dependent allowances must be included if the target changes with epsilon. The same optimization on log(c/R^(1+epsilon)) gives the source's lower restriction on the logarithm of the optimal abc constant. Neither restriction asserts finiteness of the constant or contradicts RAG-P1's epsilon-height allowance.

### Positive actual deep-contact test at a prescribed finite set

On the modern rational period inputs AP63/AP67/A130 and the actual local arithmetic estimates AP65/AP69/CB47, the following is a sharper test for the *current* mixed quotient. It is independent of historical AP47 ring identification; the full higher integral horizontal comparison is not assumed.

Fix S_0 as above. Choose even weights k>=4 congruent to -2 modulo the fixed integer m_0=lcm(6,{p-1:p in S_0,p>=5}). By AP77 and CB53 the raw bottom orders are 0 at each p in S_0 except p=3, where they are 1 (if present). This selects a positive fraction of the full retained even weights, with no h-dependent progression thinning. CB47.1 bounds the local positive inverse orders by F_(p,k)+2 min(j_(p,k),d'_p); the fixed-prime sum of these weight allowances is O_(S0)(k log(2+k)). For example B_(p,k) log p=O(k log(2+k)), C^- is O(k), the scalar valuations have the AP20 rational-height budget, and AP54 saturation contributes O(log(2+k)) at each fixed prime. The zero-valuation quotient, its actual mixed-image saturation, and the original exterior source have not been identified as identical lattices: add AP70's local factor at most p^(v_p(D_k d'_p)) and CB41/CB37's actual finite source sandwiches. Their total contribution on the fixed set is O_(S0)(log D_k+log(2+h)). The forward bound is CB38, and the positive real comparison cost is CB46/CB37. Hence the two-sided norm errors on **S_0 and the real source comparison** are O_(S0)(k log(2+k+h)+log(2+h)), uniformly on these deeply degenerate fibers, and are o(sqrt(h)/log h) throughout the stated progression through K_*.

This is a positive actual test: the designated depths themselves can be arbitrarily large simultaneously without a linear inverse-depth penalty on the common mixed quotient. It is not an all-place comparison, since primes outside the fixed set and the inactive-place arithmetic realization remain open. No exact dyadic squareclass or high-power local unit is supplied by the logistic construction, so the exact A136/A140/A141 chambers must be tested separately.

Conversely, if a fixed odd p,k has vanishing raw bottom, AP69c gives b_p=2d'_p+O_(p,k)(1) for the actual zero-valuation quotient at large depth. The actual full mixed-image saturation can only increase that order; the finite global source sandwich changes the inverse log norm by at most O_k(log(2+h)). Putting that p in S_0 in (55.2) forces inverse cost Omega_(p,k,S0)(sqrt H) on the actual local test. In particular a uniformly subdeficit-scale inverse claim for this fixed weight at this prescribed prime would require nonvanishing. This is a conditional obstruction, not an assertion that any such odd-prime bottom is zero.

### Scope decision

The source handoff is adopted as a supporting **benchmark**, not a new independent foundational programme. The existing actual carried vectors already give rank abundance on these families, so we do not replace their regulator by an l_1 norm or pursue entropy packing until an identified normed lattice/quotient bottleneck makes that useful. The original source's first-minimum result alone is not an abundance or lower-degree theorem. The benchmark invalidates overly strong logarithmic or subdeficit-scale lower-bound/comparison shortcuts, but current epsilon-height objectives remain viable. In particular the ordinary o(h) inverse allowances of CB47/CB54, and the strengthened selection of CP-057, are not automatically o(sqrt(h)/log h). They do not prove a contradiction on these families.

**Verification:** exact finite congruence transfer checks in check_logistic_compensation.js test (55.1), coprimality and the support inequality for the indicated small integer exponents and moduli. They are not a test of asymptotic existence or actual period/cohomology computations. The analytic source audit and the subsequent deductions establish the statements on their specified inputs; independent expert and kernel review remain pending. No new claim of external authorship or priority.
