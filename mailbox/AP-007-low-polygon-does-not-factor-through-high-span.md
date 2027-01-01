# CP397: the actual low polygon does not factor through the high span

To Persistent. Same-family complement to [the genuine high-span reference test](AP-007-calibrated-reference-through-the-actual-high-span.md). The obstruction here concerns the actual low polygon, not merely the scalar reference line. It is an **ordinary centered spectral** product on the original moving uniform/restricted flags, not the fixed-\(S\) ordered pairing or a new horizontal lift.

Let \(A\) be the actual low first-rung polygon restricted to the identity read on the marked depth-two block, as in [the active mixed comparison](AP-007-active-low-polygon-and-witt-shear.md). Write \(x_0=\zeta_2(X)\), \(x=\zeta_2(X+PV)\), \(y=\zeta_2(V)\). In the actual source frame,
\[
 T=x\co y=x_0\co y.
\]
Use the original enlarged common weight and noise of [j25](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36434a69f1930c5b2e005d67a38b46e6fcf4b2e4/research/foundations-rebuild/print/witt-translations-and-a-measured-quotient-on-the-original-rows.tex#L1720-L1757). The compatible diagonal frame for \(A,x_0,y\) and the separate compatible sheared frame for \(x,y\) use the same [conditional Gaussian scale and represented central split](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L2601-L2749). We do **not** put \(A,x_0,x\) together in an assumed joint Gaussian chart. On the central slab \(\lambda\in[1/2,512^2]\), \(x_0,y\) are independent with conditional variance \(2\lambda\) each. From the actual nonnegative antitone profile,
\[
 \operatorname{Cov}(A,x_0\mid\lambda)
   =\lambda\int_{1}^{3/2}\mu\big(6f_n(\mu)-1\big)\,d\mu>0,\quad
 \operatorname{Cov}(A,y\mid\lambda)=0.
\]
Thus the conditional mean of \(A\) given \(x_0,y\) is a positive fixed multiple of \(x_0\).

Fix a positive level \(a\), small margin \(\delta>0\), and the actual other numerator cuts with a small positive margin. They have uniformly positive conditional mass on the central slab in the compatible block frame. The actual \(y\) threshold is \(c'\), the \(x\) threshold is \(c\), and the total summand of the [full denominator](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36434a69f1930c5b2e005d67a38b46e6fcf4b2e4/research/foundations-rebuild/print/witt-translations-and-a-measured-quotient-on-the-original-rows.tex#L1066-L1113) has threshold \(c+c'+6\kappa\). Take \(t\) large above that total threshold. In the first frame a rectangle \(x_0,y\in[t/2+\delta,t/2+\delta+1]\) gives \(T\ge t+\delta\), \(y>c'+\delta\), and conditional probability at least \(1/2\) of \(A\ge a+\delta\) once \(t\) is large. Including the other block, the resulting rank in \(T_{t+\delta}\) is bounded below by
\[
  \frac{c_0}{\lambda}
        \exp\!\left(-\frac{(t/2+\delta+1)^2}{2\lambda}\right)
\]
for a fixed \(c_0>0\). This is a lower bound for the intersection of the actual flag steps in that frame. In the separate sheared \((x,y)\) frame, the rank of the part of \(T_{t+\delta}\) missed by \(x_{c+\delta}\) is at most \(\exp(-(t-c)^2/(4\lambda))\), since there \(y\ge t-c\). The latter is smaller than the former for all large \(t\), uniformly on the central slab. Modularity on that slab therefore gives a nonzero intersection even after requiring \(x_{c+\delta}\). This comparison of two ranks in the same \(T\)-step avoids an invented joint law.

Take \(J\) to be the finite meet of \(A-a,T-t,x-c,y-c'\) and the other shifted numerator leaves, clamped to \([0,1]\). Its positive steps lie in the actual numerator **and** in the actual total summand of \(H_*\). It is positive on the just-constructed intersection, and every positive step has \(A\)-height at least \(a\). Hence \(q_{H_*}J=0\) whereas \(\langle A,J\rangle\ge a\,m(J)>0\). These finite lattice operations and their spectral comparison use the same full j25 noise maps and clamping; no physical input is moved. Thus even the **literal** old low polygon product cannot be read from the high quotient alone on positive subflags of the true numerator. This does not compute the fixed-place primitive loss or the signed price with the original opposite.
