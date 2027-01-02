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
