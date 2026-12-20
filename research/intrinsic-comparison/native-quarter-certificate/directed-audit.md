# Independent audit of the accepted-quarter compact interval proof

**Disposition: accept the compact comparison on its stated independent-private-D-panel and conditional reverse-quantile carrier.** The proof is of the actual undamped accepted \(Q=++\) reference table against the literal physical \(Y\), on identical \(U\) flags. It is not ordinary positive quadrant dependence and does not restore unproved general \(H/M\) or arbitrary joint \(U/D\) contexts.

## Exact reduction and continuous rectangles

Let \(g_t(z)=P_{\rm ref}(U>t\mid Y'=z,Q)\), \(h=1-g\), \(b=F(d)\), \(s=1-b\), and \(F(y)=(2\Phi(y)-1)^2\) for \(y\ge0\). Since physical \(Y\) is independent of \(Y'\), the literal conditional upper joint event in the reverse-quantile construction has mass \((g_t(z)-b)_+\). The reference mass is \(\int_{z>d}g_t\,dF\). Splitting at \(d\) yields the difference
\[
  \int_{z>d}\min(g_t,b)\,dF-\int_{z\le d}(g_t-b)_+\,dF.
\]
Substitute \(1-h\) and use \(\int_{z>d}dF=s\) to obtain the equivalent difference
\[
  \int_{z\le d}\min(h_t,s)\,dF-\int_{z>d}(h_t-s)_+\,dF.
\]
On a cut rectangle \([t_0,t_1]\times[d_0,d_1]\) the \(g\) proof takes \(b_0=F(d_0)\), \(g_{t_1}\) and \(z>d_1\) for the favorable lower integral, and \(g_{t_0}\) and \(z\le d_1\) for the adverse upper integral. The \(h\) proof instead takes \(s_1=1-F(d_1)\), \(h_{t_0}\) and \(z\le d_0\) on the favorable side, \(h_{t_1}\) and \(z>d_0\) on the adverse side. These comparisons follow from monotonicity of the conditionals in their *threshold*, and require no monotonicity in \(z\). Both use whole-bin density enclosures and rational bin boundaries, not values sampled at points in \(z\) or midpoint quadrature.

For the compact domain the positive \(Q\) central density is \((n_y-rG)_+\) on \([-5,5]\), with the original clipped cap \(G\). Enclosing the total \(r(y)\) by the true accepted \(r(y)/q_M(y)\) range times \(q_M(y)\) gives valid full \(u,y\)-cell enclosures. There is no approximation of a positivity crossing in this compact test. The separate multiplier producer certifies the moving prefix derivative using cancellation at its switch. Its rational export independently decodes to upper maxima \(1.97087939\) on \([.001,3]\), \(1.30980019\) on \([1.1,3]\) and \([2.2,3]\). Those are whole-bin upper endpoints used in the strip proofs. For \(y\ge4\), the normal capacity on \([0,5]\) increases in \(y\) since
\[
    \partial_y\log(n_y(u)/q_M(y))
     =\rho u/\tau^2-\rho^2y/\tau^2+\phi(y)/T(y)>0
\]
for \(u\ge0\) by \(\rho^2<\tau^2\) and Mills' inequality. A directed MPFR computation gives \(\int_0^5\min(n_4/q_M(4),3G)>1.3296089903770139\). The accepted normalization is at most 1, hence \(r(y)/q_M(y)\le3\) there. The lower bound comes from \(\int G=1\) and the accepted lower normalization .999996.

The truncated Gaussian moment formula follows by one integration by parts for the first normal moment and a second one for the quadratic. Splitting \(w^2y\wedge1\) at \(v=\max(5,y^{-1/2})\) yields the stated independent tail factor. For compact \(y\le6\), \(\rho y<5\), so low Gaussian density on \(w\ge5\) decreases with \(y\) and high Gaussian density increases. The \(w^2y\wedge1\) factor increases on both, giving the source's chosen extremal combinations. The true high subtraction is nonnegative, at most \(16T(y)B(5)T(5)/.936\), and the unchanged accepted patch leaves at least .35 of the native selection. The true tails in \(y\) are not assumed negligible: below .001, \(g\le\min(1,A/\sqrt{F(y)})\) gives \(\int_{0}^{.001}g\,dF\le\min(F(.001),2A\sqrt{F(.001)})\); above 6, \(h\le T((6\rho-t_1)/\tau)/q_Q(6)\). Both follow by retaining the genuine Gaussian upper envelope irrespective of clipping. Positives omitted at opposite ends only weaken the certificate.

## Rounding and independent replay

The elementary Taylor enclosures for the range-reduced normal exponential and small normal CDF have their proper next-term signs. The large-|z| CDF uses only the proven Mills ratio recurrence, started at \(0\le r_{90}\le90/|z|\); no libm exponential, erfc or library CDF is trusted by the author replay. The Machin and logarithm enclosures are rational. Each signed primitive is followed by the appropriate adjacent-float enclosure. Positive summation/weighted products have at most 2,800 terms, relative error \(\lesssim (2801)2^{-53}\) away from underflow and an absolute term \(\lesssim(2801)2^{-1075}/(1-2801\cdot2^{-53})\) from gradual underflow. The actual \(10^{-10}\) relative and \(10^{-290}\) absolute cushions dominate both, including the few allowance multiplications. This is a binary64 round-to-nearest proof with gradual underflow, not a proof for FTZ/DAZ or arbitrary fast-math. The independent wrapper checks rounding mode, both scalar and vector subnormals, and checks all 22,407 computed sqrt input brackets against **exact rational squares**.

Result on whole cut rectangles: \(110(260-1)=28{,}490\), zero failures, 5,797 certified by pointwise vanishing of the adverse \(h\) term, and minimum certified comparator margin \(1.654505963795794\cdot10^{-8}\) outside that class. There are 260 edges, not 260 \(d\)-intervals. A zero adverse term need not make the desired difference itself zero.

The separate MPFR proof uses 96-bit explicit RNDD/RNDU with its own correctly-rounded `erfc`/`exp`/`log`, not the author's Taylor/CF machinery or precomputed compact conditional arrays. It certifies two stressed rectangles:
- Nonstructural minimum \([4.95,5]\times[4.975,5]\): restrict the favorable side to \(y\in[5,6]\) and use the accepted .35 high-tail floor there, giving \(R>3.70484115456760\cdot10^{-9}\); the adverse side vanishes over \([.001,5]\) by two Gaussian caps and has \(L<1.08845704625875\cdot10^{-13}\) below .001.
- Tightest structural margin \([-.4,-.35]\times[4.4,4.425]\): whole \(h\)-tail upper bound \(<1.928733891601467\cdot10^{-5}\), \(s_{\min}>1.928836363148143\cdot10^{-5}\), gap \(>1.02471546678\cdot10^{-9}\). It uses the actual accepted cap lower, all 128 relevant \(y\) bins and 465 \(u\) bins, the exact low normal tail, and a monotone genuine high-\(y\) cap.

The other strips handle \(d\le.01\), \(d\ge5\), \(t\le-.5\), and \(t\ge5\). Those independent strip hypotheses and the literal finite carrier/Jensen-plus-vanishing-product-repair argument remain part of the full result; this audit neither replaces them by a sampled grid nor extends the result to different carriers.

Replay siblings: `ultra62-quarter-full-native-compact-directed-independent-ieee-guard.py` (takes the original compact proof and native ratio data note files), and `ultra62-quarter-full-native-compact-directed-independent-mpfr.py` (standalone with libmpfr). No public writes were made.