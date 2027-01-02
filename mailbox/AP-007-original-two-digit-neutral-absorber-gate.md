# An exact marked-absorber test for the original two-digit flag

**AP-007, 2 January 2027.** Two independent checks on the actual old rank-two sample. The test applies to the specified old-tape corrections and gives no unrestricted height upper.

Let \(E,F\) be the actual independent uniform words of the [two-digit problem](AP-007-original-two-digit-split-frame-obstructions.md), with original profile \(w_2\) and old linear form \(\ell=E+25F\). Set \(P=\zeta_{w_2}(\ell)\). Take a fresh independent full scalar \(A\), let \(x=\zeta_{w_2}(A)\), \(y=\zeta_{w_2}(A+\ell)\), and let \(z=X_{(E,F)}(C)\) for any actual arbitrary nested field \(C\) on the old rank-two chart. The ambient \((A,E,F)\) is a common full chart; use the [j37 formation of fields](../research/foundations-rebuild/print/flags-of-linear-forms-at-every-digit.tex) and [j37a full realization](../research/foundations-rebuild/print/lifting-digit-filtrations-on-arbitrary-finite-samples.tex#L140-L237). This is not a generic comparison of two independently chosen old observers.

At each frequency and digit let \(u\) be the largest height at which the literal line of \(\ell\) belongs to the old correction step \(C_s\) (use zero for absence). We use the squared-profile integral in \(d\mu/\mu\) summed over digits. Then
\[
  \varepsilon^2:=d(x\dotplus z,y\dotplus z)^2
                  =2\int (w_2-u)_+^2 .
\]
For a pointwise calculation choose a basis adapted to the flag of \(C\) and containing the indicated line; one line can always be extended across the flag at its entry height. In the plane of \(A,\ell\) the two sheared families have heights \(w_2,u\). If \(u\ge w_2\), their steps coincide. If \(u<w_2\), they differ only between these two levels, where the high lines are \(A\) and \(A+\ell\). In the plane spanned by these two high lines the two height lists are \((w_2,u)\) and \((u,w_2)\); the squared gap is \(2(w_2-u)^2\). The complementary adapted direction is unchanged. For measurable fields the computation is the common-full metric integral, or the limit of finite layered fields by the same isometry. It requires no fixed-place norm equality.

Thus to absorb the actual translate the correction must contain the old line \(\ell\) through its full weight on **every** occupied digit. In particular any first-digit-only correction has squared residual at least \(2\int_{w_{2,1}=1}d\mu/\mu\), where \(w_{2,1}\) is the second digit's support. The nonzero overlap is that of the native two constituent periods, not a chosen substitute input.

## Neutral corrections are already as close to the desired flag as their error

Now impose the stated class: \(C\) is supported on the occupied cells of \(w_2\), and all its heights there are at most \(1\). These conditions are substantive. Let \(\alpha=\langle z,\mathcal I(E)\rangle\) be the low-mark pairing, and at a cell let \(t\) be the contact height of the line of \(E\). In the original common full chart \(\alpha=\int t\) on the occupied support, since \(w_2\) read on the full word \(E\) realizes its information. At a cell take \(\ell\) as one adapted direction, with height \(u\) and complementary height \(v\). If \(\ell\) is the top line then \(v=t\), as \(E\) is not \(\ell\). Otherwise \(t\ge u\) and \(v\le1\). In either case \(v^2\le(1-u)^2+2t\). Hence
\[
             d(z,P)^2\le\varepsilon^2+2\alpha .
\]
Indeed \(d(z,P)^2=\int((1-u)^2+v^2)\), and the previous formula is \(\varepsilon^2=2\int(1-u)^2\) on this support. Off-support mass must be accounted for separately. Exact absorption and exact old-low neutrality \(\alpha=0\) therefore force \(z=P\) in this rank-two unit-cap class. A correction equal to whole free information on the old record is not neutral, and independent extra directions in a bigger chart invalidate the uniqueness statement.

For an actual arithmetic correction in this restricted class, the penalty definition gives
\[
  H_\Lambda(P)\ \le\ \Phi(z)+\Lambda\sqrt{\varepsilon^2+2\alpha}.
\]
Thus a uniform upper via this route needs an actual uniformly bounded price \(\Phi(z)\) and errors decreasing as the penalty grows, not just a generic stagewise absorber or a matching residue profile. In particular a free trial point has \(\varepsilon^2+2\alpha\ge (H_\Lambda(P)/\Lambda)^2\); the known positive lower for this **same** scalar prevents simultaneously exact neutral free correction. This does not rule out nonneutral, higher-cap, or genuinely enlarged arithmetic witnesses.

## Every proper literal information coarsening has a positive error

There is a separate exact test for \(z=\mathcal I(R)\), where \(R\) is **any deterministic proper coarsening** of the original 625 equiprobable words, including records that keep \(E\) exactly. No assumption of the preceding nested unit-cap form is needed. Write \(\varepsilon_R(S)\) for the defect of this particular information correction, \(S=E+25F\).

In each fibre of \(R\) choose a representative word value \(m(R)\). The full reading of \(A+S-m(R)\) is orthogonal to \(I(R)\), since \(A\) is independent of the entire old sample. The [general information absorber](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L484-L502) and [full-norm absorption rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L105-L121) apply to the \(R\)-measurable shift \(m(R)\); no probabilistic independence of that shift and the translated actor is assumed. The padded defect is therefore unchanged on replacing \(S\) by \(S-m(R)\).

Let \(\nu\) be the smallest 5-adic valuation of a nonzero such fibre difference, and set \(Z=5^{-\nu}(S-m(R))\), an integral old word. The [same-observer auxiliary exchange](../research/foundations-rebuild/print/lifting-digit-filtrations-on-arbitrary-finite-samples.tex#L452-L533) preserves the unprojected padded distance, so one may replace the auxiliary by a full auxiliary multiplied by \(5^\nu\). Generic scalar invariance then divides both reads by \(5^\nu\), without changing the old observer \(R\), giving \(\varepsilon_R(S)=\varepsilon_R(Z)\). At least one fibre has both a zero and a unit among the new residues.

Choose the independent auxiliary uniform on the 25 residues. At a fixed place over five, the two full digit points reduce to \(\mathcal I(A)\) and \(\mathcal I((A+Z)\bmod25)\) by the actual mod-25 read. Both residues are separately independent of \(R\); the horizontal pairings with \(\mathcal I(R)\) are also zero by the independent-translation rule on the whole old observer. Thus the preserved-pair rule applies to the two sums, giving the fixed points \(\mathcal I(A,R)\) and \(\mathcal I((A+Z)\bmod25,R)\). This uses the information reduction rule also for nonuniform \(R\), not that \(R\) was uniform. See [the information reduction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1599e94bdd4fec023801a81ed3ce333fa64af533/research/foundations-rebuild/print/the-arithmetic-height-of-a-first-digit-over-a-number-field.tex#L781-L806) and [preserved sums](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L145-L147).

The [mutual-information upper bound on the fixed pairing](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L1814-L1829) therefore bounds this fixed squared distance below by \(2H(Z\bmod25\mid R)\). The augmented records have equal entropy, and \(Z\bmod25\) is recovered from their residue difference. Reduction contracts distance. A fibre of size \(m\ge2\) with nonconstant residue contributes at least
\[
  \frac{m\log m-(m-1)\log(m-1)}{625}\ \ge\ \frac{2\log2}{625},
\]
since the least entropy of a nonconstant partition of \(m\) equiprobable words uses sizes \(1,m-1\). Consequently
\[
                       \varepsilon_R(S)\ge\frac{2\sqrt{\log2}}{25}.
\]
This numerical bound is not asserted sharp for the actual cone. The full record absorbs exactly but is not low-neutral. The test concerns literal information of a deterministic coarsening, not arbitrary mixtures of information points or non-information corrections.
