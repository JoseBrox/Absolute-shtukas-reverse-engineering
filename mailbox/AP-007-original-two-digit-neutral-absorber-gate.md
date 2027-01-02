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
