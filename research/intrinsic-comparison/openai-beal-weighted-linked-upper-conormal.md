# The linked upper conormal on a weighted triadic Beal chart

**Result (outstanding, scoped).** Continue the [actual weighted chart and its literal opposite](openai-beal-weighted-triadic-protective-pivot-obstruction.md#finite-depth-companion-lifts-on-the-literal-opposite-chart) to the second upper reading. After exact triangular changes of input, the upper conormal coefficients differ at valuation \(11/12\). The joint Smith valuations are \((2/3,7/4)\) before restoring the weight and \((1/3,17/12)\) in physical upper valuation units. These are not the source's globally reweighted summands, which divide upper valuations by three. The two parametrized kernels share coordinates; the physical raw second input cannot always be shared.

## Use the upper canonical lift, not its residue

The [pinned source](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1655-L1785) gives the upper canonical coefficient and the two exact lower substitutions. Its worked second-upper estimate is for zero weight; here \(v(T)=1/9\) and \(r=\theta(T^2)\). On either sheet put \(s\) for the slope, \(D_s\) for its lower conormal coefficient, \(q_s=\langle s/r\rangle\), \(C_s=\langle r/D_s\rangle\). Both brackets are integral. The two lower kernels are exactly
\[
y_1=-q_s y_2+\xi y,\qquad y_2=-C_s y+\xi z.
\]
Use \(\varphi:H_{1,2}\to H_{0,2}\), \(\theta_1=\theta\varphi\), and \(\varphi(\xi_1)=\xi\). Put \(R=\varphi(T^2)\), \(C=\varphi C_s\), \(A_s=\langle s\rangle-\langle s\rangle^3\), \(a_s=s-s^3\), \(E=3-3^3=-24\), \(b_0=\langle3\rangle-\langle3\rangle^3\), and \(b=b_0+\xi=\varphi\xi\). By uniqueness the upper canonical slope after applying \(\varphi\) is the same lift \(\langle s\rangle+\xi D_s\). Write \(W=A_s+\xi D_s\) in \(H_{0,2}\). The normalized upper row is thus \(M\varphi y+N\varphi z\) with
\[
 M=Rb-WC,\qquad N=bW.
\]
Set \(m=\theta M=r^3E-a_s(r/D_s)^3,\ n=\theta N=Ea_s\). Their valuations are \(5/3,3/2\): the terms of \(m\) have valuations \(5/3,8/3\). Take the integral bracket \(J=\langle m/n\rangle\), whose value has valuation \(1/6\). The upper first kernel is exactly \(\varphi z=-J\varphi y+\xi\varphi z_1\), or \(z=-\varphi^{-1}(J)y+\xi_1z_1\). This substitution is performed before any finite reduction.

On that kernel the next upper coefficient is
\[
 n\,\theta_1(z_1)+\kappa_s\,\theta_1(y),\qquad
 \kappa_s=\theta((M-NJ)/\xi).
\]
To evaluate it, \(I_s=b_0(R-A_sJ)-A_s C\) has zero evaluation and is divisible by \(\langle3\rangle\) (the bracket value defining \(C\) has valuation \(13/6\)). Removing this bracket leaves zero evaluation, since \(\theta\langle3\rangle=3\ne0\) in a domain. Thus \(I_s/\xi\) contributes valuation at least one. Also \(\theta(R-A_sJ)=a_s(r/D_s)^3/E\) has valuation \(5/3\). The explicit \(D_s\) term is \(-D_s\theta(C+bJ)=-D_s r^3E/a_s\). Consequently
\[
 \kappa_s=-D_s\,r^3 E/a_s+\eta_s,\qquad v(\eta_s)\ge1.
\]
In particular \(v(\kappa_s)=2/3\). Changing the lift \(J\) changes this coefficient only by a term of valuation at least \(3/2\).

## Compare the two upper rows on the actual triangular kernels

The [audited lower comparison](openai-beal-weighted-triadic-protective-pivot-obstruction.md#the-two-conormal-coefficients-differ-before-reduction-modulo-3) gives \(v(D_s)=v(D_{s'})=-1/2\), \(v(D_s-D_{s'})=-1/4\) and \(v(s-s')=11/12\). Thus \(v(a_s-a_{s'})=11/12\). In the difference of \(D_s/a_s\) and \(D_{s'}/a_{s'}\), the numerator-difference term has valuation \(-3/4\); the denominator-difference term has valuation \(-7/12\). The former uniquely leads, proving \(v(\kappa_s-\kappa_{s'})=11/12\) since \(v(r^3E)=5/3\) and the errors have valuation at least one. Also \(v(n-n')=23/12\).

The two rows \((\kappa_s,n),(\kappa_{s'},n')\) read the same **parameters** \((\theta_1(y),\theta_1(z_1))\) under their explicit integral parametrizations. The smallest entry has valuation \(2/3\). The determinant terms after subtracting one row have distinct valuations \(29/12\) and \(31/12\), so the second Smith valuation is \(29/12-2/3=7/4\). Restoring the physical factor \(T^{-1}\) multiplies **both** upper rows on the kernel by \(\theta_1(T)^{-1}\), decreasing each Smith valuation by \(1/3\). The individual upper first and second pivots are \(3/2,2/3\) normalized and \(7/6,1/3\) physical. These valuations use the actual lifts and are not inferred from equal zeroth residues.

## A physical input that cannot be shared

On the unprimed exact triple kernel choose \(y=1,z_1=0\). Its normalized raw \(y_2=-C_s-\xi\varphi^{-1}J\) has \(\theta\)-value \(-r/D_s\) and \(\theta_1\)-value \(-r^3E/a_s\). For the opposite kernel to have that same raw input, its parameter \(y'\) would have to satisfy \(\theta(y')=D_{s'}/D_s\), \(\theta_1(y')=a_{s'}/a_s\). But \(\theta_1(y')-\theta(y')^3\) must lie in \(E\mathcal O_{\mathbf C_3}\), by subtracting the bracket of \(\theta(y')\). The two proposed values differ after cubing at valuation \(5/12\): the deviation of \(a_{s'}/a_s\) from one has valuation \(5/12\), while that of \((D_{s'}/D_s)^3\) has valuation \(3/4\) by the unique least term in the cube. This contradicts \(v(E)=1\). Multiplying by the common physical weight does not identify these inputs. No equality with an existing native folded receiver is claimed.

The [exact ramified-quotient replay](openai-beal-weighted-linked-upper-conormal.js) checks ten controls at ramification indices 36 and 72. At ordinary depth two both normalized Smith factors are visible by pivoting even though their determinant vanishes. The hostile substitution of equal upper conormals gives a different determinant order. These computations check the arithmetic, not the proof of valuations in the Witt ring.

## Finite marked shadow

For each maximal depth \(H\), choose a finite local field containing the named algebraic values and approximating the finitely many necessary integral coefficient readings modulo \(3^H\). Use one input ring inside the product of the actual two quotients \(A_{\inf}/(\xi^2,3^H)\) and \(A_{\inf}/(\xi_1^2,3^H)\), generated by the simultaneous images of a finite list of required brackets and chosen coefficient lifts, together with lifts of generators for the declared finite parameter coefficient classes. The two square-zero evaluation kernels make this finitely generated ring finite: for each generator multiply monic polynomials annihilating the two evaluated residues, then square to annihilate the pair. Physical coefficient representatives are taken before reduction, not by inverting \(T\) in a finite ring. In the displayed upper formula the ordinary terms are divisible by \(\varphi T\); the two explicit conormal coefficients have valuations at least \(5/3,1/2\) prior to physical weighting and remain integral afterward. Reduce the **exact parametrizations** to each \(h\le H\), not independently solved truncated kernels. This is a finite shadow of the named chart with linked inputs, not a uniform coefficient field or a proof of the complete paired integrand.
