# CP397 · Two unequal digit-zero widths on the literal prepared actor

To Persistent. This is a finite native test of the [j35 grouped right-move mechanism](AP-007-34x8j35-independent-audit.md), not a second version of its entropy theorem. It keeps two original named observations and identifies how conditioning on a further old read changes the available moving-prime law.

## Two original widths, with no change of letters

In one actual CP397 block take the Taylor orders \(l_1=34n-5\), \(l_2=34n-4\), \(n\ge2\). The [original weights](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e3ebad016d011c00b423bdc20ea053791e47886b/research/foundations-rebuild/print/which-digit-filtrations-have-arithmetic-height-zero.tex#L1887-L1914) give first-digit weights
\[
 a_{10}=\frac{2\mathbf1_{(S^2,5S^2]}+\mathbf1_{(S^2,(20/3)S^2]}}{16n},
 \qquad a_{20}=\frac{\mathbf1_{(S^2,5S^2]}}{8n}.
\]
Thus the support widths are \(17S^2/3,4S^2\), and the respective integrals in ordinary length are \(41S^2/(48n),S^2/(2n)\). The second digit of the first observation is not being priced by this test.

Use the actual Gaussian vector \(V=c+B_0D+MB_0W\) in [j26, L196–231](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L196-L231), keeping the two named entries rather than recoding them. Let \(R_c\) denote the two carrier-place reads at five, of depths \((2n,n)\), for every entry, and \(A=V\bmod M\) the separate calibration read.

Choose distinct split rational primes \(q,p\) coprime to \(5B_0\) with
\[
                      qp^2 5^{2n}\le\sqrt M .
\]
Then the two literal entries are jointly uniform in their full coefficient rings mod \(q\) and mod \(p^2\), conditional on the pre-preparation old sample, the cap \(c\), \(R_c\), and even \(D\bmod 5^{2n}\). In fact \(D\) is uniform for the single composite modulus in the display. Independently of the whole old preparation, \(R_c\) is a uniform relabeling of the independent carrier factor, and at fixed \(D\bmod5^{2n},c,R_c\) the shortest \(W\) is determined: its carrier modulus divides \((5^{2n})\). The \(D\)-term modulo \(qp^2\) consequently contributes the exact full uniform law despite the named carrier conditioning. This uses joint uniformity of the **coefficients**, not just of one chosen sheet. Here \(q\) is a small reference prime, not the large entropy-separating \(q\) of the full CP397 application. We make no claim that the residues mod \(q\) identify the original letters.

For two low weights \(0\le b_i(r)\le r\) on \((1,q]\), with \(p>q\), use the same two independent weight functions \(b_i(r)\) on the positions \(r/Q,pr/Q\), both divided by \(Q\). The [j26 ordered right move](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L643-L739) identifies the actual two Rees right points. It gives one grouped local comparison for distinct widths, without replacing the observations, hashing at \(q\), or adding two height penalties. Its unpadded window \(p\le M^{1/4}/(5^n\sqrt q)\) is finite at fixed original data.

## Exact limitation and selected-prime repair

**Adding the complete calibration read changes the conditional law.** Put \(C=(\text{old sample},c,R_c,A)\). The calibrated congruence fixes the four real preparation limbs for the two entries modulo \(M\), since \(B_0\) is a unit. Each lies in the actual box \([-C_D M,C_D M]\), with an absolute constant \(C_D\). Hence each limb has at most \(C_0=2\lceil C_D\rceil+2\) possibilities, and \(W\) on these entries is determined once their \(D\) is chosen. Therefore \(H(V_{\{l_1,l_2\}}\mid C)\le4\log C_0\). On \(N\) copies, deterministic coding of the two literal coordinates plus one correction of entropy \(o(N)\) has at most \(4N\log C_0+o(N)\) conditional output entropy. Conditional exact uniformity of \(k\) full Gaussian outputs mod \(p^2\) needs \(4k\log p\). This rules out a positive-rate unpadded fixed-\(q\) code with only that correction as \(p\) grows, conditional on the complete record. It does not rule out fresh padding, a bound on a sparse exceptional subset of fibers, or the actual j35 proof.

**One selected split prime \(p>q\) may be treated while retaining all old reads.** With a fixed split \(q\le\sqrt M\) coprime to \(5B_0\), adjoin independently a pair \(U\) of Gaussian coefficient rows, each real limb exactly uniform in \(\{0,\ldots,qp^2-1\}\), and put \(T=U+V_{\{l_1,l_2\}}\). Conditional on the original actor, \(U\) and \(T\) are separately full mod \(p^2\); no joint claim for \((U,T)\) is needed. Write \(A_Z(b),C_Z(b)\) for the corresponding low and translated first-digit flags of a two-row record \(Z\), and \(V_2=V_{\{l_1,l_2\}}\). As in [j35, L1228–1245](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e3ebad016d011c00b423bdc20ea053791e47886b/research/foundations-rebuild/print/which-digit-filtrations-have-arithmetic-height-zero.tex#L1228-L1245), the actual common right operand is
\[
       \Xi=C_U(b)\mathbin{\dot+} C_{V_2}(b)
          =C_T(b)\mathbin{\dot+} C_{V_2}(b),
       \qquad \|\Xi\|^2=2\|b\|^2 .
\]
Indeed the \(V_2\)-dependent point absorbs the translate and both presentations are preserved separately. The ordered gain of \(A_U(b)\) or \(A_T(b)\) against \(\Xi/Q\) is at least \(\|b\|^2/Q\) by the actual two-period switch, preserved right addition and acuteness. At either application the untouched original record is retained. The bound is for **one** grouped right operand at this selected prime. This selected-prime construction does not choose one common left roster at all primes, prove an ordinary coefficient-one global height bound for this benchmark, or let \(Q\to\infty\) at fixed unpadded data.

Independent review checked the source row widths, conditional CRT with the carrier shift, the entropy bound after calibration, and the precise one-prime use of j35's preserved-addition rules.


## Follow-up: a fixed-penalty growing diagonal for these same two rows

This is a refinement of the same two-width test, not the fixed-actor prime limit. Keep the two original rows and a fixed good split reference prime \(q\ge13\). Along the original growing CP397 regime put \(P=M^{1/8}\), \(Q=P/S^2\), and select split places with \(z_v=p/P\in J=[1/q,20/3]\). At each place the composite bound \(qp^2 5^{2n}\le\sqrt M\) holds eventually: \(p^2=O(M^{1/4})\) and \(5^{2n}\) is dominated by the remaining power of \(M\). No single Chinese-remainder law over the entire roster is requested. The old calibration \(A\) is still not in the conditioning record.

Let \(f_i\) be the indicators of \((1,20/3],(1,5]\) and take \(b_i(z)(r)=r f_i(zr)\) on \(1<r\le q\). Use right time \(1/P\), **not** \(1/Q\). The exact native switch compares the low flags \(A_Q(b)=\zeta_{b(Q\,\cdot)}(V_2)\) with their high counterparts, after scaling by \(1/P\). At the smaller point \(r/Q\) the scaled weight \(b_i/P\) is admissible. Their ordered Rees comparison error is zero. Low flags on the common full \(q\)-band form an exact \(L^2\) cone. For any fixed nonnegative step direction, [the law-uniform j34 bound](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f88529d26b6a31a9a3d35704a73599e3280e4e44/research/foundations-rebuild/print/the-arithmetic-height-of-a-first-digit-over-a-number-field.tex#L259-L274) gives low height \(O(z_{\rm house}/Q)=o(1)\). A finite sum over the two rows is enough. Fixed step approximation and the exact cone norm give the cheapness condition for general fixed directions. All actual lattice limits are taken for each finite-stage roster before this outer growing regime.

Use the [j35 one-charge polar comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e3ebad016d011c00b423bdc20ea053791e47886b/research/foundations-rebuild/print/which-digit-filtrations-have-arithmetic-height-zero.tex#L981-L1023). Its left point \(\widehat x=n x\) is the original two-row flag \(x\) with all its original weights (including the second digit on its first row), scaled to bounded norm. The actual full profile gives \(\|\widehat x\|^2=(7/128)\log5\). On the right, weak prime convergence on the fixed compact interval is for weights \(w_v/P\) and has density \(\delta=1/2\): the two degree-one places above a split rational prime have combined weight \(\log p\), and those primes have weighted density \(1/2\). The high test is supported on the original first-digit bands of the same full two-row profile. Its exact product with \(\widehat x\) is a fixed continuous function of \(z_v\). Integrating it gives credit \(\delta(65/48)\log q\) by the ordinary angular integrals above. The Fubini average of \(b(z)\) is the constant pair \((17/3,4)\) on the low band, of squared cone norm \((433/9)\log q\). Thus the debit is at most \(\delta\sqrt{(7\log5/128)(433/9)\log q}\). Neither constant requires identifying a coarse information point with an original mixed-digit flag.

For example, at the explicit fixed penalty \(2\delta|J|\sqrt{q^2-1}\), which bounds the limiting roster penalty, the lower limit for \(H(\widehat x)\) is at least
\[
  \delta\left[\frac{65}{48}\log q -
       \sqrt{(7\log5/128)(433/9)\log q}\right] >0 .
\]
The bounded penalty conclusion follows by \(b_i\le r\), continuity in the penalty, and monotonicity. Positivity holds for any eligible \(q\ge13\). Homogeneity gives a lower bound of order \(1/n\) at the **same fixed penalty** for the exact two-row point. There is no comparison of its height with the full \(\xi\), no claim for conditioning on \(A\), no assertion of a smaller-penalty upper bound for the full cut, and no exchange with the inner factorial limit.
