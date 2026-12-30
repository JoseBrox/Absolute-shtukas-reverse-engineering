# Positive net gain on the same marked fixed-seven actor

This uses the original actor and the same two narrow profiles of the [fixed-seven control](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c09c208e6bf0ac1730445adc5c947abb0b79120e/research/foundations-rebuild/native-or3-fixed-seven-joint-control.md). Unlike the earlier comparison of pairs, it **subtracts the local pairing on the actual cone sum**, including the free baseline. There is also a separate positive variant using the fixed-prime theorem’s own staircase as right input. No global rough-prime term, canonical anchored real lift, or full Witt vanishing is asserted.

## 1. Exact net with the actual depth-two probe

At the inert place over \(7\) of the same chosen \(\mathbf Q(i)\) source cone, let \(V\) be the actor on the old pair of residue records, uniform as least representatives modulo \(7^8\). Write \(V=A+49B\), where \(A=V\bmod49\) is the uniform least lower record and \(B\) the independent upper record (uniform modulo \(7^6\)). Put \(v=\operatorname{Info}(A)\), and let \(y_0,y_1\) be the existing two-digit narrow-band points for \(I=(1,3/2]\) and \(7I\), on that same \(V\). The right input and the free extra left summand will **both be this same** \(v\). In particular the right input is the old depth-two scalar reading used by the exact Witt coefficient test. It is not a new selected field or a matched marginal.

Write \(N=2\log(3/2)\). The previous periodic and reduced-pairing calculation gives \(\beta_7(y_i,v)=N\) for each \(i\) (use the same-right equality for the band points only with the appropriate reduced-inner argument). Also \(\beta_7(v,v)=\|v\|^2=2\log7\) by the local pairing sandwich. It remains to evaluate the **actual** sum. The two bands have joint full norm, so
\[
  Z=y_0\mathbin{\dot+}y_1\mathbin{\dot+}v
    =\zeta_{a_0+a_1}(V)\mathbin{\dot+}v
    =\zeta_{a_0+a_1}(B)\mathbin{\dot+}v .
\]
The last equality is [independent-noise absorption](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L261-L269), with scalar \(49\) and profile bounded by one. The combined profile on \(B\) needs uniformity modulo \(7^4\), which is a projection of its actual law.

Set \(x=\zeta_{a_0+a_1}(B)\). Its generic pairing with \(v\) is zero by independence, but we do not presume local pairings always respect independence. Take an actual opposite information point \(o'\) for the joint pair \((A,B)\). The [reduced opposite identity](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FiltrationCone/LocalPairing.lean#L113-L135) makes \(\operatorname{red}v\) opposite to \(\operatorname{red}(\operatorname{Info}(B)\mathbin{\dot+}o')\). In the generic cone, centered \(B\)-dependence gives the two inequalities used there: \(\langle x,v\rangle=0\) and \(\langle x,\operatorname{Info}(B)\mathbin{\dot+}o'\rangle\ge0\). The opposite inequality then gives exact splitting. The [preservation identities](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FiltrationCone/LocalPairing.lean#L90-L102) show that reduction preserves that inner product and the cone sum with \(v\). Thus the reduced pairing of \(Z\) with \(v\) is \(\|v\|^2\), as is its generic one. By the local sandwich,
\[
 \beta_7(Z,v)=\|v\|^2,\qquad
 \beta_7(y_0,v)+\beta_7(y_1,v)+\beta_7(v,v)-\beta_7(Z,v)
                       = 4\log(3/2)>0 .
\]
There is no use of symmetry of the ordered pairing.

## 2. Positive net with the original bands and original staircase

Return to the original \(y_0,y_1,V\), and take the **unchanged** staircase \(u\) of the fixed-seven control, with no free baseline (\(o=0\)). The combined profile \(a_0+a_1\) is the actual weighted-digit profile for base origin \(1\), weight \(1_I\), and period multiset \([0,0,1,1]\). The [period formulas](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/DigitPoint/Periods.lean#L98-L127) give the two full positions in \(I\) and in \(7I\), with weight one at both. By the [central weighted-digit theorem](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/FixedPrime/Orbits.lean#L311-L327), \(z=y_0\mathbin{\dot+}y_1\) is central relative to the complete period frame (first two digits in each of \((1,7]\) and \((7,49]\)). Its modulus is \(7^4\), a projection of the original record. The original staircase is supported wherever the complete period profile equals one. This is the \(\mathrm{EqOneOnSupport}\) hypothesis of [inner preservation](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/FixedPrime/PairingMonotone.lean#L190-L205); the staircase's own weights need not be at most one.

Thus \(\langle\operatorname{red}u,\operatorname{red}z\rangle=\langle u,z\rangle=44\). By symmetry of the inner product, **not** of the local pairing, the local sandwich proves \(\beta_7(z,u)=44\) exactly. The literal fixed-prime sum is at least \(46\), as before, so this is a **net of at least \(2\) on the original two bands, original actor, and original right staircase**. No additional left summand, new profile, or change of source cone is needed. The bound also charges at least \(2\log7\) in the shifted-height estimate below, with \(2G=2\log7\sqrt{7625/4}\) for the narrow staircase; its squared norm is \(61(5/8+245/8)=7625/4\).

## 3. Optional stronger net after completing the periods

For a separate variant keep the same \(V\), and complete the two bands to \((1,7]\) and \((7,49]\), retaining their old subprofiles. Let \(z_0,z_1\) be the first-two-digit points of these full periods. Now use \(A'=V\bmod7^4\), \(B'=\lfloor V/7^4\rfloor\) and \(o=\operatorname{Info}(A')\), with independent uniform least records. The combined two-period two-digit profile on \(B'\) is a full window sum, so its digit point is actually \(\operatorname{Info}(B')\) by the [least-box identity](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L293-L306). The same absorption with scalar \(7^4\) gives \(z_0\mathbin{\dot+}z_1\mathbin{\dot+}o=\operatorname{Info}(V)\).

Take \(u\) to be the genuine staircase right input with count 2 on \((1,49]\), \(n=2,\ w=1,\ r=6\). The [fixed-prime inequality](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/FixedPrime/Main.lean#L213-L229) gives
\[
    \beta_7(z_0,u)+\beta_7(z_1,u)\ge528+24 ;
\]
the staircase mass is \((6+5)(49-1)=528\) and the correlation is \(4(7-1)=24\). The complete first-four-digit window on \((1,49]\) of \(V\) is \(\operatorname{Info}(V)\), using all eight uniform digits. Its [central period](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/FixedPrime/PairingMonotone.lean#L61-L65) preserves the generic inner product with \(u\), supported in that window ([preservation](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/FixedPrime/PairingMonotone.lean#L190-L205)). Hence \(\beta_7(\operatorname{Info}(V),u)=528\). Moreover \(o\) is centered and finitely supported, so \(\beta_7(o,u)\ge\langle o,u\rangle\ge0\) by [full-norm acuteness](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L218-L219). The net with the actual staircase is therefore **at least \(24\)**. This variant changes the profiles; it is not an evaluation of the old narrow-band staircase net.

## 4. What the positive net charges

For each variant put \(b(x)=(\log7)\beta_7(x,u)\) for its indicated right input \(u\), and \(G=(\log7)\|u\|\). Use the two [shifted-height estimates](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/Height/Lipschitz.lean#L217-L228) and shifted-height subadditivity at \(\Lambda+G\). For \(Z=z_0\mathbin{\dot+}z_1\mathbin{\dot+}o\) this gives
\[
 H_\Lambda(Z)+(\log7)\,\mathrm{net}
       \le H_{\Lambda+2G}(z_0)+H_{\Lambda+2G}(z_1),
\]
since \(o\) is free. This works at every \(\Lambda\ge0\); ordinary nonnegativity permits dropping \(H_\Lambda(Z)\). For the narrow case \(u=v\), \(2G=2\log7\sqrt{2\log7}\) and the charge is \(4\log7\log(3/2)\). For the full-period staircase \(\|u\|^2=(36+25)\int_1^{49}\mu\,d\mu=73200\), giving charge at least \(24\log7\) at \(2G=2\log7\sqrt{73200}\).

In the narrow case apply one common positive scale \(\sqrt{3/N}\) to **all left** inputs to match the original squared norm 3 of the two orthogonal raw tag rays while keeping the right residue probe unchanged. First-argument homogeneity scales the same net. The matching is their two-ray Gram, not their previously assigned positions \(F_w\). Indeed those constant-sequence Gaussian positions are height-zero. This result preserves the specified raw residue port and the two-ray comparison, but cannot preserve those anchored positions for the charged points. The held port is still killed on the common literal CP397 intersection. No large-characteristic jet chain, global formula for rough primes, or Lean compilation follows.
