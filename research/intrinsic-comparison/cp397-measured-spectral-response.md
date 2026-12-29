# CP397: measured spectral responses and one calibrated native clock curve

The [marked Witt slope][slope-note] interchanges the original native coordinates with a faithful cyclic **point** line on a chosen source spectral band. It cannot give that line the band's mass. Here we work with the actual full spectral subspaces and ask what the measurements determine. There is an exact native graph-stack calibration for a chosen capped response, a real threshold curve that determines the source band, and explicit distinct bands that agree on all untreated graph depths and Gaussian pairings. None identifies a band from the bare native cap.

## Actual Gaussian pairings of full slope graphs

Fix the same source spectral measure, put \(x=\mathfrak h\mu\) on its period \((1,7]\), and use full-or-zero weights \(\gamma_U=x\,1_U\) for a measurable support \(U\). Work within one master full-weight character module so that support restrictions and intersections use the same coefficient action. For a held slope \(\chi\) and depth \(d\), denote its full character graph over the \(d\) lowest digits on that support by \(G_{\chi,d,U}\). In this section family values are taken on the **same fixed uniform original** \((\kappa,d_{\rm edge})\) receiver sample as in the actual slope test, not resampled between slopes or cutoffs.

For two such graphs let
\[
  k=\min(d,d',v_7(\chi-\psi)),\qquad U_0=U\cap U' .
\]
The graph intersection is exactly the same slope graph over depth \(k\) and support \(U_0\): as before the unit part of the slope difference is invertible and the sole remaining condition is the low-digit kernel. Its dimension is \(k |U_0|\). There is also an exact **Gaussian** identity,
\[
 \left\langle G_{\chi,d,U}.\mathrm{family}(E),
               G_{\psi,d',U'}.\mathrm{family}(E)\right\rangle
       = k\int_{U_0}x\,dx .
\]
Indeed, for two positive thresholds \(s,t\) the [source step rules][steps] commute with meets and restriction along the first-coordinate projection. The projected intersection of the two graph steps is the low-\(k\) step on \(U_0\cap\{x\ge\max(s,t)\}\): if \(s\le t\), membership in the intersection of full graphs gives the depth and support condition, and the second graph step supplies the larger threshold \(t\); conversely that larger common step lies in both. The projection has zero kernel on a graph, so [rank-nullity][indicator] gives step dimension \(k\int_{U_0\cap\{x\ge\max(s,t)\}}dx/x\). Apply the double layer cake to get the displayed integral. The same calculation with shifted positive steps at offsets \(a,b\) gives
\[
 \langle G_{\chi,d,U}^{>a}(E),G_{\psi,d',U'}^{>b}(E)\rangle
       =k\int_{U_0}(x-a)_+(x-b)_+\,dx/x .
\]
The shift means shift the steps of the **source family**, as in the step interpolation axioms. It is not cutting jumps of the already evaluated ordinary Gaussian point as if they were the same thresholds.

In particular, keep the same two held slopes from the preceding source test, at depth three with intersection depth two. Keep all their original marks and the single actual uniform input fixed. Their shifted-family squared Gaussian distance is exactly \(2N_U(a)\), where
\[
  N_U(a)=\int_U(x-a)_+^2\,dx/x .
\]
On \(0<a<7\) this twice differentiable threshold curve has
\[
 N_U''(a)=2\int_{U\cap[a,7]}dx/x,\qquad
 N_U'''(a)=-2\,1_U(a)/a\quad\text{a.e.}
\]
Atomlessness at each threshold gives continuity of the second derivative. Thus one fixed pair and the entire **additional real threshold curve** recover the support up to null sets. The raw read, slope and cap depth were not changed at each threshold. The entire curve is not supplied by the plain native cap or by an unthresholded norm.

## A paid native stack calibrates one different full response

On the same chosen band use the actual capped spectral Gram
\[
 C_U(c)=\left\langle \zeta(x\,1_U),\zeta(\min(x,c)\,1_U)\right\rangle
       =\int_U\min(x,c)\,dx
\]
per digit, by the [source Gram law][gram]. Thus \(C_U''=-1_U\) a.e. in the distributional sense. For the actual reference bands \(U=(2,3]\) and \((3,4]\), an explicit native stack gives this same curve with a common clock, rather than merely postulating it is the native pairing.

For one slice weight \(x\), take two equal-rank copies of the **same** actual CP397 relative graph pair with native slopes differing at \(7^{m_h}\). Give both flags the graph/quotient jumps \((x,0)\) in one copy and \((0,-x)\) in the other. The second copy subtracts the same constant from both flags, so on its exact Rees calculation the generic and local pairings are unchanged. The two sectors together have mean zero, squared norm \(x^2/2\) per unit rank, and actual local pairing \(x\min(x,c)/2\) at \(m_h/h\to c\). This is the original held chart, with the original raw generator and timed depth as in [the native pencil][pencil].

Approximate the measure \(2\,1_Udx/x\) by finite positive rational atomic measures. For these bands its total mass is \(<1\). Allocate that rank fraction to the indicated slices, splitting each equally into the two copies, and fill remaining rank with zero jumps. Work first in each actual finite Rees tower, then along \(h=k!\) with the common \(m_h/h\to c\), and take the atomic mesh to zero. Rounding the jumps to integer depths introduces \(O(1/h)\) error uniform in the number of copies since the jump range is bounded and rank fractions sum to at most one. For each fixed \(c\) the normalized native graph pairing tends to \(C_U(c)\), and squared real norm tends to \(\int_U x\,dx\). The held raw rows and selected scalar actors are the **same in every copy**. This is a sequence of quantitative rank-normalized comparisons, not a point of the old fixed-arity source cone.

Every moving native row still has limiting log-house rate \(c\log7\) at a positive clock, regardless of how its rank is weighted; a maximum row charge is not a rank average. The average over actual equal-rank lanes multiplies the moving-row charge by the fraction of active lanes, whereas the unweighted sum also pays their number. The numerical calibration matches the two source observables for a **selected** measure and does not prove that the source's native Frobenius or global height law integrates with this rank normalization. It does not derive \(U\) or the required source rotations, generic information point, or full slope distribution.

## What finite tests miss, and when they certify an interval

Here is an exact hostile pair in the same period and the same source measure. Take the quarter-intervals \((j/4,(j+1)/4]\) with indices \(\{6,14,21\}\) for \(U_0\) and \(\{7,10,24\}\) for \(U_1\). These supports are disjoint, and both give
\[
  \int_U dx/x=\log(55/42),\qquad |U|=3/4,\qquad
  \int_U x\,dx=85/32 .
\]
Thus all unshifted internal graph masses and Gaussian pairings at *every* slope and depth agree between the two experiments, not just a finite list of them. The original physical Gram, chosen anchor and complete raw cap diagrams were already fixed before either band was chosen. Yet at \(a=23/4\) the first hinge is zero and the second is positive. At the same clock their capped Grams are \(85/32\) and \(41/16\), a gap of \(3/32\). Both bands qualify for the unscaled rank construction since \(2\log(55/42)<1\). The [exact replay][checker] verifies the three original integrals as rational length, rational moment and a rational product inside the logarithm; no numerical norm comparison is used.

More generally, any fixed finite list of these spectral moments or threshold curves evaluated at finitely many offsets can agree on distinct actual supports. Restrict to a compact interval avoiding the finitely many thresholds. Include the constant kernel \(1\) and write the other integrable test kernels as \(g_1,\ldots,g_m\). They may be taken analytic on a neighborhood of that interval (as for ordinates of the displayed curves and monomial moments). Take a polynomial outside their span and minimize its \(L^1\) distance to that finite-dimensional span. A minimizer exists by coercivity on the finite-dimensional space; the nonzero analytic residual has only finitely many zeros. Differentiating the objective in each basis direction gives zero integral of its sign times every test kernel. The positive and negative regions are therefore distinct finite unions of intervals with the same exact finite transcript and equal positive length. In particular no numerical tolerance or unrelated changed marks are needed. Their full curves differ by the reconstruction above.

A finite rigidity statement applies with a real support prior. If each support is a union of at most \(r\) intervals, the moments \(\int_U x^k dx\) for \(0\le k\le2r-1\) determine it up to null sets. Otherwise the signed indicator difference has at most \(2r\) alternating sign runs ignoring zeros; a polynomial of degree at most \(2r-1\) with roots at the sign transitions is strictly of its sign on the difference. Its integral against the difference cannot vanish. This count is sharp: the positive and negative regions of the rescaled Chebyshev polynomial of the second kind \(U_{2r-1}\) alternate in \(2r\) intervals and have matching moments through degree \(2r-2\). Under \(t=\cos\theta\) the sign is \(\operatorname{sgn}\sin(2r\theta)\), orthogonal on \([0,\pi]\) to \(\sin\theta\cos^k\theta\) for those \(k\), since the latter has sine frequencies at most \(2r-1\). These moments are actual spectral Gram probes, but not presumed available from the unadorned native cap.

Even without the interval-count prior, there is a one-clock **extremal certificate**. Let \(b=|U|>0\), \(m=b^{-1}\int_U x\,dx\), and suppose \(I=(m-b/2,m+b/2]\) lies in the permitted period. Then
\[
 C_U(m)=bm-\tfrac12\int_U|x-m|\,dx\ \le\ bm-b^2/8
\]
with equality only for \(U=I\) a.e. For fixed symmetric-difference size \(2r_0=|U\triangle I|\), the smallest possible increase of absolute deviation is \(r_0^2/2\): exchange the closest equal boundary layers, removing \(r_0/2\) from each inside edge and adding that much to the nearest outside edges. Thus the capped response deficit is at least \(|U\triangle I|^2/16\). Measuring the actual mass, actual squared norm and this single adaptive capped Gram certifies an observed interval when equality holds. It does not make arbitrary nonextremal bands distinguishable by all finite lists.

## A finite native clock model cannot equal a continuous-band curve

A finite set of fixed-jump graph blocks with linear depth clocks and an affine output has response \(A+Bc+\sum_{j=1}^N \alpha_j\min(c,\tau_j)\). Its second distributional derivative is atomic, even allowing signed output coefficients. The exact continuous-band response has second derivative \(-1_U dx\). Thus no finite such native graph combination gives the whole nonzero-band curve. This is a scope result for the specified graph measurement class, not for arbitrary nonlinear measurements.

For an interval of length \(b\), some corner-free subinterval has length at least \(b/(N+1)\); on it \(C_U\) is quadratic with second derivative \(-1\). Its midpoint departure from a secant is \(L^2/8\) on an interval of length \(L\). Any uniformly approximating affine function therefore has error at least \(L^2/16\). Hence the uniform error of \(N\) native corners cannot be smaller than \(b^2/[16(N+1)^2]\). A direct \(N\)-point midpoint replica stack with weights \(b/N\) and central clocks in each cell has uniform excess at most \(b^2/(8N^2)\), matches the mass and first moment exactly, and matches \(C_U\) outside that interval. For the unit reference bands choose \(N_k=\lfloor k/2\rfloor\) and weight each midpoint \(x_i=a+(i-1/2)/N_k\) by the rational rank fraction \(2/(N_k x_i)\). The fractions sum to less than one, and \(h=k!\) makes each \(h x_i\) integral. Their native means cancel, the squared norm equals the source moment at each stage, and the gain curve has the stated midpoint error plus the vanishing clock rounding. The native construction therefore realizes the limiting full curve under explicit measure selection, rather than assuming a finite fixed set of marked rows already contains it.

The inverse is continuous at a true band in the following sense: if \(C_{U_n}\to C_U\) uniformly, the distributional second derivatives converge weakly, and the density bound \(0\le1_{U_n}\le1\) lets one approximate the test \(1_U\) in \(L^1\) by continuous tests. The masses converge from the small-clock linear slope. Hence \(|U_n\triangle U|\to0\). There is no uniform modulus over all bands. Alternating the left and right half of each of \(N\) equal cells in an interval of length \(b\) gives disjoint supports at symmetric-difference size \(b\), but their curves differ by at most \(b^2/(4N)\) by the unit Lipschitz bound in \(x\) on the integrand. Both converge to a half-density response, which is not an indicator-band curve. This is a genuine distinction between detecting a particular band and a weak profile limit.

These comparisons use the existing literal marks and genuine source families. They distinguish finite raw arithmetic, calibrated graph pairing, and the measured spectral profile; they do not supply a single common source carrier for both analytic proofs.

[slope-note]: cp397-marked-spectral-slope.md
[pencil]: cp397-growing-graph-pairing.md
[steps]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Steps.lean#L251-L359
[indicator]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Indicator.lean#L249-L256
[gram]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Laws.lean#L185-L198
[checker]: ../../computations/support/cp397-measured-spectral-response.js
