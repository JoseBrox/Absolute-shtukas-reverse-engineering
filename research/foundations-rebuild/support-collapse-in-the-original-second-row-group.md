# Support collapse in the original second-row tensor group

In the two [compensated crossed-aperture readings](supporting-windows-for-compensated-crossed-apertures.md), each actual supporting window has nearly full rank before projection. On the original row group that keeps the second left coefficient in every slot, the image occupies an exponentially small fraction of the projected target rank. This uses the supporting thresholds of the full array. Optimizing new supporting thresholds for the projected array is a different test.

## 1. The actual row group and its one-slot flag

Keep the original signed right columns, all original left companions, and the declared \(q_r\) of the compensated crossed-aperture array. Take the two readings of its actual comparison: the higher pair-2 upper aperture with the base central apertures, and the lower pair-2 upper aperture with the compensated central moves. The argument works in each of the four supported corners. The original right section is unchanged.

Let \(\pi=\mathrm{id}_{\mathbb Q^3}\otimes e_2^*\) act on the six original coefficient rows. On each left companion its retained coefficients, in original label order, are \((0,1,1,q_r)\). The \(N\)-slot map \(\pi^{\otimes N}\) is the original coordinate projection to the all-left-second group, of target rank \(3^N\).

The compensated-aperture proof identifies the **unbumped original** one-slot summed geometric flag with the flag from its original strict section. Apply \(\pi\) to this equality of generic subobjects; no ordinary prime inverse is used. The original strict right map is a generic isomorphism on the direct sum of its six actual right source domains. Write \(U_r\) for the original strict right source of name \(r\). Tensor this map with the identity on the disjoint physical left support. The projected strict flag then splits into six summands, each consisting of the original right source for that name paired with its own projected scalar left flag.

For clarity, this decomposition also applies at a summed threshold. Slice one right source into bands in its own score frame. On a band with endpoints \(x^-,x^+\), the projected summed condition at height \(t\) is bounded by the products with that companion's left projected flags at \(t-x^-\) and \(t-x^+\). The right bands form a direct sum and their ranks multiply with the left ranks on the disjoint support. Refining the bands and then removing the tail truncations gives the corresponding conditional score law. This neither assigns a new score to a right graph projection nor uses a simultaneous scalar law for the incompatible left paths.

## 2. A strict gap from the full-array mean

Let a right name's left companion have upper aperture \(A\), central aperture \(V\), and original center \(c=A-U\). Let \(S\) be centered normal of variance \(\sigma^2\), and put \(g(x)=\mathbb E|S+x|\). At left score \(c+y\) with \(y\ge0\), its nonzero projected strict offers are on the original cuts
\[
 S_2\ge A+y,\qquad S_3\ge V+y,\qquad S_1\ge y-V .
\]
The last two cuts are opposite tails in their actual \(S_1,S_3\) frame. At \(y>0\) they are disjoint, and the sum of their ranks is \(\Pr(|S+V|\ge y)\). At \(y=0\) their sum fills the generic scalar target, because both surviving coefficients \(1,q_r\) are nonzero. The flag is therefore full below \(c\). The rank added by the first cut is at most \(\Pr(S\ge A+y)\), regardless of how its original frame intersects the other two. Thus the scalar projected mean is at most
\[
 c+g(V)+\mathbb E(S-A)_+ .
\]
The same companion contributes the mean \(c+\tfrac12(g(A)+g(V))\) to the normalized full left section. Since \(g(A)=A+2\mathbb E(S-A)_+\), the full mean exceeds the projected upper bound by at least
\[
                         \frac{A-g(V)}2 .                    \tag{1}
\]
This bound allows every literal projected offer, not just those whose projected coefficients are units at a specified prime.

In the stated array, every \(A>19\sigma/20\). Indeed, using \(e^{-u}\le 1-u+u^2/2\) for \(u\ge0\) and \(1/\sqrt{2\pi}<2/5\),
\[
 \Phi(19/20)\le \frac{797356297}{960000000}<\frac56.
\]
Every \(V<\sigma/2\), since the largest central mass is \(3207/4800\), while \(e^{-u}\ge1-u\) and \(\sqrt{2\pi}<13/5\) give
\[
 \Phi(1/2)>\frac{427}{624}>\frac{3207}{4800}.
\]
As \(g(0)=\sigma\sqrt{2/\pi}<4\sigma/5\), \(g'(0)=0\), and \(g''(x)\le4/(5\sigma)\), it follows that \(g(V)<9\sigma/10\). The gap in (1) is therefore greater than \(\sigma/40\) for every companion.

The right-name weights in the normalized projected law are \(r(U_r)/3\). They give the original right mean \(\alpha_R\): for each pair the two rank-weighted scores add to \(\mathbb E|S_R+t_j|\). The same weights average the six full normalized left companion means to the originally declared \(\alpha_{L,s}\) of reading \(s\). Thus the projected unbumped one-slot summed output mean \(\mu_{\pi,s}\) satisfies
\[
                 \mu_{\pi,s}\le \alpha_R+\alpha_{L,s}-\sigma/40 .
                                                               \tag{2}
\]

## 3. Exponential rank at the actual thresholds

Let \(I_{N,s}\) be the actual unpadded separately generated image of reading \(s\), and put \(L_{N,s}=\pi^{\otimes N}I_{N,s}\). Its actual rectangle admission requires the two original inequalities at \(N(\alpha_R-\eta_N)\) and \(N(\alpha_{L,s}-\eta_N)\), with \(\eta_N\to0\). On each original word this implies the original summed threshold \(N(\alpha_R+\alpha_{L,s}-2\eta_N)\).

Projection commutes with the literal tensor coefficient column. Therefore \(L_{N,s}\) is contained in the one-cut tensor image for the projected coefficient array at that summed threshold. By [AP24b §2](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate), the projected summed output law in \(N\) slots is the convolution of the laws of the projected one-slot array with its **original unbumped scores**. Its one-slot output law has finite exponential moments near zero: the positive rank tail is bounded by the sum of the finitely many original input Gaussian tails, and the negative tail by the complementary lengths for any fixed coefficient basis. Equation (2) puts the actual threshold a fixed positive distance per slot above the projected mean for all sufficiently large \(N\). Exponential Markov gives
\[
                   r(L_{N,s})/3^N=O(e^{-c_0N})
\]
with \(c_0>0\). The same conclusion holds if the sum of the per-slot decreases in the two original thresholds is bounded strictly below \(\sigma/40\).

The projected rank is not identically zero. Repeat the original word \((3+,3)\) in every slot. On its two disjoint supports require each original score to exceed its corresponding full-array supporting mean by a fixed positive constant. The rectangle has fixed positive rank; its tensor power is admitted. Its projected tensor coefficient has a literal coordinate equal to one, so this gives a primitive image of exponentially small but positive normalized rank. This lower bound does not determine the large-deviation exponent.

## 4. Ambient deficit and intrinsic comparison

At any ordinary prime and depth \(h\) the length of the actual projected image is at most \(h\,r(L_{N,s})\). Thus its ambient missing length is
\[
                      h\,3^N(1-O(e^{-c_0N})).
\]
The intrinsic cap for imposing the ordinary meet of these two actual projected endpoint images, measured inside either image, is at most \(h\,r(L_{N,s})\). The rank-correct defect \(h\,r(L_{N,s})-\ell_{p,h}(L_{N,s})\) has the same upper bound. At \(h_N=\lceil N^{5/4}\rceil\), both are \(o(N3^N)\), whereas the ambient deficit divided by \(N3^N\) is asymptotic to \(N^{1/4}\). None of these comparisons requires ordinary intersection to commute with reduction, or projection to commute with a meet.

For the auxiliary **strict** tensor sources the original second-row marginal clocks can differ linearly: in the chosen crossed diagonal their differences have magnitudes \(1/2880\) and \(1/960\) per slot and per projected row at \(2\) and \(7\), coming from the upper-aperture move after central compensation. This is the mechanism of the [strict second-row calculation](strict-crossed-apertures.md#4-the-original-second-coefficient-row). In the actual windows the small intrinsic cap follows from collapse of generic support at the original thresholds, not from a full-rank projected witness repairing that strict drift. There is no conclusion here about a conductor, a projected orbit at newly optimized thresholds, or a Gram bound assembled over row groups.

[Exact rational and finite-row controls](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/projected-support-collapse) check the Gaussian margin certificate and the strict paid-row quotient in the finite primitive model. The actual exponential rank statement uses the original projected score law proved above.
