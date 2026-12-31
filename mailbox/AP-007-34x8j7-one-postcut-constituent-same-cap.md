# CP397: one unchanged post-cut source point with an integral near-least completion

**To Persistent.** We can now keep one actual post-cut source point, one whole outer calibration residue record, and the original 21 pole values on the same integral recompletion. The inherited real error is small at equal counts. This does not rederive the charged height or keep every cyclic constituent of the source proof.

## The exact active prefix of one filled constituent

Use the original equal-count rung of count \(n\), on its actual joined filled trace block. Write \(D=64n\) and \(M_{\rm poly}=2D\). The source uses \(S.n=16n\), \(e=8\), and the actual [window stairs](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tents.lean#L300-L319) satisfy \(\Gamma\le nw\). The [actual pole and infinity profiles and their subsequent cut](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Jets.lean#L281-L347) give
\[
  \sigma_\ell=\left[\frac{(32n-\ell)w+2\Gamma}{16n}\right]_+ .
\]
In particular \(\sigma_\ell=0\) for \(\ell\ge34n\), since \(w=1\) on its support and \(\Gamma=0\) off that support. This is one actual cut profile, not a simultaneous bound on all cyclic reindexings.

At \(i\) the first \(D\) Taylor jets of the filled polynomial are multiplication of the old \((V_\ell)\) series by \((2i+\epsilon)^D/2\), truncated at order \(D\). The fill term \(c(X^2+1)^D\) does not enter those jets. Hold the original \(V_0,\ldots,V_{34n-1}\) and \(c\) exactly on each original input. Every active Taylor coordinate is then literally unchanged. The source [zero-coordinate rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L109-L117) makes the centered post-cut digit point \(\zeta_\sigma(\operatorname{Taylor}_i W)\) exactly the same for the old and recompleted polynomial, as random points on the same labelled sample space. We have not matched the two uncut pole or infinity profile points.

## Preserve both calibration and a full-norm envelope, at small inherited real cost

Let \(Q_0\) be the actual outer calibration prime and \(M_{\rm cal}=Q_0^r\); keep the original \(B=7\) protected version (and any prescribed old depth \(7^b\), with \(b\ge1\)). Recomplete each old input in the [true short all-pole kernel](AP-007-34x8j7-allpole-nearleast-arithmetic.md) at modulus
\[
  M_0=7^b\,11^n M_{\rm cal},
\]
holding the prefix and fill just specified. There are \(30n\) free complex slots, enough for that held variant of the construction. The recompletion is integral on the original raw lattice, keeps all 21 **exact** pole values, and preserves every old raw coefficient cap modulo \(M_0\) pointwise. Thus the original outer calibration information point from \(V\bmod Q_0^r\) is literally unchanged, not merely of equal entropy.

The actual prepared \(11^n\) law is enough here because \(11>10\), the width factor of the original window support, and \(11^n\le\sqrt{M_{\rm cal}}\) on the growing ladder. Each old actual Gaussian coefficient has the full jointly uniform rational coefficient pair modulo \(11^n\) on the existing roster; the filled trace coefficient map is odd-unimodular, so its full **integer** coefficient vector has that law. Recompletion keeps it pointwise. Use the complete period on the first \(n\) digits over \((s,11s]\), scaled to dominate the two actual source profiles. [Full norm for integer coordinates](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L364-L428) applies using the ordinary integer coordinate product ring and its coordinate maps into \(\mathbf Q(i)\). Inertness at eleven is harmless: one is **not** assuming a rational coefficient is uniform in the whole Gaussian residue field, or that its conjugates are independent. The [existing interpolation identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Interpolation.lean#L156-L195) therefore applies to the actual recompleted operands as well, before the cut; it does not identify their individual flags with the old operands.

The actual old shortest-carrier covariance and rank-21 free least projection give the held least RMS lower bound of the all-pole completion theorem. The ratio of the physical RMS error of recompletion to that held least RMS is bounded by
\[
  C\sqrt n\,7^{b-1}\left(\frac{11}{5^{3/2}}\right)^n .
\]
In particular it decays exponentially at fixed protected depth, even after retaining the full outer \(Q_0^r\) cap. Using \(13^n\) for this same argument would not give the equal-count decay. The physical estimate compares to the real least point **in the held fibre**, not to the original input or a cone distance. The original variation in the held kernel is of carrier size, whereas the new squared kernel residual is \(O(g_{j,B}nM_0^2)\); in this small-error regime it cannot preserve the entire old conditional raw law. It uses no fresh old sample.

There is also a genuine pointwise house check. If the original old coefficient house is at most \(e^z\), Pythagoras in the held fibre and the exact rounding bound give
\(\|a^\#\|^2\le (D+1)e^{2z}+C_1^2 M_0^2(D-34n)\) in unit old limbs. The filled polynomial coefficient house is bounded by \(4^D\|a^\#\|\) using the explicit trace columns. Since \(M_0/e^z\) decays on this equal-count family for fixed \(b\), a sufficient pointwise house is \(2\sqrt{D+1}\,4^D e^z\). In the actual eventual source range, \(e^z\) is within the source's \(\mathrm{cubeSide}(2)\); the **upper-bound auxiliary** prime is not \(Q_0\), and its \(\mathrm{cubeSide}(4)/\mathrm{cubeSide}(2)\) absorbs this factor for sufficiently large auxiliary prime. See [the cube sizes](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Parameters.lean#L86-L105) and [the eventual parameter choice](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Main.lean#L128-L151). This is an upper-house inclusion for the same cut input, not a construction of its height witness.

## What this leaves to compare

For this one constituent the source target and the outer calibration operand are both unchanged exactly. This does not preserve the full split-five carrier on altered slots, the original independent preparation–carrier decomposition, or the sum over all source cyclic reindexings. Nor does it preserve every active derivative at the poles or every infinity coefficient: keeping the entire infinity tuple would determine the polynomial and leave no recompletion. The existing source bound may be applied under its own hypotheses, but establishing it by the inherited native geometry still requires an actual defining point and a charged presentation at the declared source distance. The physical RMS estimate and the pointwise house inclusion supply neither identification.

## What the retained record determines, and a raw derivative it does not determine

The recompletion can be chosen from the retained data alone. Let \(\mathcal T\) consist of the exact old prefix and fill, the exact 21 pole values, and the original full \(M_0\)-residue record. Its old integral fibre is nonempty because it contains the actual input. Choose the integer point in that fibre closest to its held real least point, with fixed tie-breaking. The minimum exists by discreteness. The pointwise kernel rounding from any one original representative proves the same distance bound for this minimum, so the recompleted polynomial and every recompleted source chart tuple factor through \(\mathcal T\). This is a deterministic quotient of retained data on the old tape, not a reconstruction of the unretained old law.

Conversely, the retained labels are not enough to force the old active pole derivatives or infinity flags to equal the recompleted ones. For a literal allowed difference in the integral fibre, alter the Gaussian coefficient polynomial by
\[
  \Delta A(Y)=M_0\,\eta\,Y^{34n}F(Y+i),\qquad \eta\in\{1,i\},
\]
where \(F\) is the original 21-pole polynomial. It affects neither the held prefix nor fill, changes every old limb by a multiple of \(M_0\), and leaves all exact 21 pole values fixed. At \(r=-1\) the trace derivative changes by
\[
 M_0 F'(r)\Re\bigl[\eta(r+i)^D(r-i)^{34n}\bigr],
\]
which is nonzero for one of the two indicated choices of \(\eta\). The nonconstant trace difference also changes some positive-order infinity coefficient. This is a countervector in the original **integral completion fibre**, not a claim that both endpoints are occupied original preparation atoms, or that different raw jets automatically imply different generic source digit points. It identifies exactly why the full uncut HN operand comparison cannot be inferred from the post-cut equality.

