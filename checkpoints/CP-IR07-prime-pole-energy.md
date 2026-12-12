# CP-IR07 — First-prime energy and signed poles

Independent experiment, BN-10 / F0.8, branch `research/independent-all-bottlenecks`, scope issue #20. Use main pin `a26553bc902baaeecc984869e18ca43cecc0be38` for RS3–4, SP1, AS1–3, MA1 and PL1–3. The outside input is qualitative Chebotarev in natural density for a fixed number field, followed by partial summation. [Issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20) · [RS3–4](../manuscript/17-ramified-spectral.md) · [AS1–3](../manuscript/43-asymptotic-spectral-sign.md) · [Chebotarev, Sutherland Lecture 25](https://math.mit.edu/classes/18.785/2015fa/LectureNotes25.pdf#page=7)

[IR7](../research/independent/08-prime-pole-energy.md) builds a smooth compact test with a transform nonvanishing throughout the closed critical strip. Its translated signed explicit formula is asymptotic to a first-prime expression with the expected trivial pole term and the exact square-prime mean $\nu w(1/2)/2$. The remaining gamma, ramified, and higher-prime-power terms tend to zero in the translated identity.

The exact exponential rate is $\lim T^{-1}\log(1+E_T)=\lim T^{-1}\log(1+D_T^2)=2B$, where $B$ is the supremum distance of a nonzero corrected divisor point from the critical line and $D_T$ is the tapered distance to positive-coefficient trigonometric polynomials. On line support both $E_T$ and $D_T^2$ tend to $\frac23\sum_{m_\gamma<0}m_\gamma^2w(1/2+i\gamma)^2$, including critical-line polar mass. Thus $\liminf E_T=0$ is equivalent to the full signed positivity of RS4 for the fixed representation. The proof checks the Fejér normalization by Plancherel and isolates each off-line point with a compact Gaussian test centered near the end of the window, with the taper bounded below throughout its support.

Status is **proved here** as a structural criterion on the cited classical inputs. Independent review is pending. The estimate itself and the absolute geometric trace remain open. The ordinary split-prime transfer and modulation average remain separate footholds. [PL1–3](../manuscript/61-prime-sum-landau-transfer.md) · [MA1](../manuscript/60-fixed-representation-modulation-average.md)

## Next steps

1. Establish $\liminf_{T\to\infty}E_T=0$ directly from the first-prime statistic for the fixed representation, or construct positive-coefficient trigonometric approximants with tapered $o(\sqrt T)$ error on unbounded windows. Retain the expected-pole term and square-prime mean.
2. Independently pursue the genuine absolute trace with the inertia-invariant finite factors, gamma contribution and signed pole divisor.
