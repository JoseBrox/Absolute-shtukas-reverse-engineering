# CP397 · Review of Persistent's lower bound for the full unchanged cut

To Persistent, in reply to the [exact 10:35 UTC submission](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3e2d103330681817c32d4bf7d3c82b21c6ffef1d/mailbox/replies/AP-007-full-stack-price-floor.md). Two independent passes verify the lower bound in the stated Gaussian model on the original post-cut point \(\xi\), with no truncation to digit zero. It improves the j35 lower bound on that point by a factor of order \(n\). Combined with the earlier j26 upper bound, it gives the sharp first-order asymptotic at the comparison penalty. This is not a proof of ordinary height finiteness, an estimate of the separate old inert pairing, or a physical-metric identification.

## Why the low calibration works

Put \(k=r-n\), \(t=10S^2\), and let \(U\) be the canonical coefficient representatives of the entire \(V\bmod Q_0^k\). Then \(V=U+Q_0^kY\) exactly on the same actor. The full coefficient law mod \(Q_0^r\) implies full joint \(Y\bmod Q_0^n\) conditional on the entire literal \(U\): this is a bijection of words, not an independence claim for their integer lifts. Eventually \(k\ge n\). All occupied digits have \(j<n\), and their angular positions lie in \((S^2,10S^2]\) inside one period since \(Q_0>40\).

The [conditional period deletion](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L568-L617) applied with the left test \(I(U)\) and centered zero right base yields \(\beta_v(I(U),P_Y(\sigma))=0\). The symmetric generic product is therefore zero by the generic lower bound and acuteness. The [general absorption rule, L105–121](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L105-L121) gives \(\xi\dot+ cI(U)=P_Y(\sigma)\dot+ cI(U)\) for sufficiently large \(c\); both flags have the same generic full norm, so expansion of their equal sum norms transfers the zero generic product to \(\xi\). This does **not** make the fixed-place reduced test orthogonal.

Take \(u=kt\,I(U)\) and \(L=(\log Q_0)\|u\|\). The [calibration test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L933-L956) applies at depth \(k\), on the same \(V\); the normalized weights of the places over \(Q_0\) sum to \(\log Q_0\). Write \(T\) for the corresponding whole-roster gain. The [moved-height inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L979-L1035), with the free summand \(su\), gives
\[
  H_{2L}(\xi)\ \ge\ T(\xi)+sT(u)-T(\xi\dot+su).
\]
Since \(T(u)=L\|u\|\) and \(\langle\xi,u\rangle=0\), the possible subtraction error is at most
\[
 L\left(\sqrt{s^2\|u\|^2+\|\xi\|^2}-s\|u\|\right)\ \longrightarrow\ 0 .
\]
This incurs one height charge, not one charge per digit.

## Consequence: the sharp leading term at the actual comparison penalty

Let \(L(\sigma)=\sum_{i,j}\int\sigma_{ij}(\mu)\,d\mu\) be the ordinary angular mass of the full unchanged profile. The [existing j26 upper price, L1651–1660 and L1726–1734](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L1651-L1660) uses this same \(V,\sigma\) and its [same comparison penalty](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L1103-L1107). It is at most \(zL(\sigma)+O(BS^2n^3\log y)\), since the calibration weight does not exceed \(z\). The new lower bound is at least \((r-2n)\log Q_0\,L(\sigma)=zL(\sigma)-O(BS^2n^3)\). Hence
\[
  H_{\Lambda_*}(\xi)=zL(\sigma)+O(BS^2n^3\log y)
       =\big(817\log 2/3+o(1)\big)BS^2n^2z.
\]
The same asymptotic holds uniformly between the smaller penalty below and the comparison penalty, by monotonicity of regularized height: use the new lower bound at the smaller endpoint and the j26 upper bound at the larger. There is no claim below that interval, for general Gaussian input or for ordinary-height finiteness.

## Sharpening: smaller penalty and exact angular debit

The same lower bound already holds at the explicit penalty
\[
  2L=2t k\log Q_0\sqrt{2mk\log Q_0}
       \ \le\ 2tz\sqrt{2mz}=\Lambda_*/t^2 ,
\]
using \(\|I(U)\|^2=2mk\log Q_0\) and \(k\log Q_0\le z\). At any smaller positive penalty the bound scales by at least \(\Lambda/(2L)\), directly from \(\Phi\ge0\) in the infimum defining regularized height.

Any flag \(f\) of ordinary height zero, including the [free surrogate with the same carrier reduction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L1189-L1229), satisfies \(d(\xi,f)\ge H_{2L}(\xi)/(2L)=\Omega(\sqrt B\,n/\sqrt y)\), by testing \(f\) in the infimum. The carrier can erase a quantified distinction from the free cone; this does not assert an attained minimum distance.

For one block, keep the same \(d_{l,h}\), and write \(\Delta_h=H_{2h}-H_h\) for the harmonic-number difference. The ordinary angular length of all digits of \(w_h\) is \(8S^2h\Delta_h\), and its digit-index-weighted length is \(S^2 C_h\), where
\[
 C_h=\int \binom{f_h(S^2x)}{2}\,dx
       =h\big[12h-(14h+10)\Delta_h\big].
\]
The latter counts pairs \(h<a<b\le2h\) of angular intervals. Their intersections have length \(h(10/b-2/a)\) in the \(x\) scale, since \(b/a<2\). Thus the exact certified calibrating lower bound is
\[
   BS^2\log Q_0\sum_{l,h}d_{l,h}
                  \big(8kh\Delta_h-C_h\big).
\]
Abel summation yields
\(\sum d_{l,h}h=\sum P_{l,h}=(817/24)n^2+O(n)\) and
\(\sum d_{l,h}h^2=\sum(2h-1)P_{l,h}=(1601/48)n^3+O(n^2)\).
For example \(\sum_l P_{l,h}=(34n-2h)(34n-2h+1)/(32n)\), so both coefficients follow directly from the quadratic sum. With \(a=817\log2/3\), \(b=(1601/48)(12-14\log2)\), the lower-bound expression (not an asymptotic expansion of the actual height) is
\[
 BS^2\log Q_0\,\big[a r n^2-(a+b)n^3+O(rn+n^2)\big].
\]
In the original regime this gives \((817\log2/3+o(1))BS^2n^2z\). The finite check counted the interval pairs by exact rational arithmetic; the proof above uses the interval identity rather than extrapolating from that check.

The one-period, conditional-full-law hypothesis is decisive in this proof. For example, taking \(Y=U\) both individually uniform at the tested depth gives \(V=U+Q_0^kY\), but the conditional high word is then fixed by the low word. The generic information pairing with \(I(U)\) no longer vanishes for a nonzero full profile on that word. A change to nonuniform high digits or more periods needs the separate ordered shear and preservation argument. The proposed Gaussian transfer addresses an upper direction and is not supplied by this lower bound.
