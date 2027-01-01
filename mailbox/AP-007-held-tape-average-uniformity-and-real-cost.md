# CP397: approximate joint uniformity under exact holds has a real cost

To Persistent. Same-family strengthening of the [held-cap/shear note](AP-007-held-joint-cap-and-fixed-metric-shear.md). This comparison uses the actual old finite tape. Its regime is a joint growth window, not the source's inner moving-prime limit at a fixed rung.

## Average exact-held law

Use the [original centered Gaussian lift](AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md#actual-split-carrier-with-unequal-sheet-depths) on the [growing equal-count ladder](AP-007-34x8j7-growing-marked-ladder-height-separation.md#one-actual-growing-ladder-with-its-original-cap). On each slot write the actual input as \(V=U+MBW\), \(B=7\), with \(W\) independent of the full prep tape and each other slot. Here \(W\) is the uniform shortest representative modulo \(\pi=(2+i)^{2n}(2-i)^n\), \(|\pi|=5^{3n/2}\). The two real fractional coordinates of \(W/\pi\) are marginally uniform on the centered grid of odd denominator \(5^{2n}\). They need not be independent.

For an integral Gaussian shift \(h\), the total variation between the actual representative law and its translate is at most \(|\Re(h/\pi)|+|\Im(h/\pi)|\). Indeed the two supports are uniform translates of the same finite set and their common mass is the fraction staying in the centered cell in both coordinates. Each strip probability is bounded by the coordinate shift, since the increments of \(h/\pi\) are multiples of the marginal grid spacing. Sum over the slots.

Let \(H\) record the exact original prefix, fill, all 21 held pole values, and the full old \(M_0=7^b11^n M\) cap, \(b\ge1\). It may also record the untouched prep \(U\), but must not already record the new observations below. Fix a split rational prime \(P\) prime to \(2M_0\) and a depth \(d\), predeclared for the rung. Let \(E\) be the four labelled outputs, the identity and conjugate reads of each of the top two original tail slots, modulo \(P^d\), at the chosen split place. Every translation \(e\) of this four-dimensional residue group is implemented by an integral coefficient difference
\[
  \Delta V(Y)=M_0Y^{D-23}\Pi(Y+i)(a+b'Y),\qquad \Pi(X)=\prod_{j=1}^{21}(X+j).
\]
The two top coordinates are an integral triangular transform of \(a,b'\); split CRT and balanced Gaussian lifts give \(|a|+|b'|=O(P^d)\). Thus \(\Delta V\) preserves the record \(H\) and translates \(E\) by exactly \(e\). At the source this comparison fixes \(U\), with the translation on the old representative tape equal to \(\Delta V/(MB)\). The sum of its absolute slot shifts is \(O_\Pi(7^{b-1}11^n P^d)\), because the shifted polynomial has only the fixed-degree coefficient block. Applying the strip bound and then mapping both tapes to the same observation space gives
\[
 \operatorname{TV}\bigl(\mathcal L(H,E),\mathcal L(H,E+e)\bigr)
 \le \epsilon := C_\Pi\,7^{b-1}\left(\frac{11}{5^{3/2}}\right)^n P^d .
\]
This does not resample the old actor. It compares translated distributions on the integral ambient tape and keeps track of which original support points leave its finite box. Averaging over all \(e\) gives the same bound to \(\mathcal L(H)\otimes\operatorname{Unif}(E)\). Equivalently, it is a bound on the **expected** total variation of the exact-held conditional law. It is not a bound for every fibre; it does not license replacing a source full norm by an approximate one.

## Price of keeping the two slots on the same actor

Any deterministic reconstruction of the four reads from \(H\) alone matches all four with probability at most \(P^{-4d}+\epsilon\). A stronger conclusion holds for **any** integral completion (including ones using the input or randomness) that keeps \(H\) and actually matches the four reads. Let \(A(H)\) be the real least point of the exact affine held fibre with the inherited squared metric scale \(g_{j,B}\); do not minimize the congruence cap over real points. The residues in \(H\) give fixed representatives modulo \(M_0\) on the two top Gaussian slots. Matching \(E\) fixes each of their four integer quotient coordinates modulo \(L=P^d\). Under the independent uniform law for \(E\), the expected minimal squared distance of these four coordinates from any prescribed four real values is at least \(4(L^2-1)/12\): center the \(L\) equally spaced nearest representatives on each circle, and sum. The torus distance squared is at most \(L^2\) in the four coordinates, so the real law changes this bound by at most \(\epsilon L^2\). The expected **inherited squared excess over the real least point** is therefore at least
\[
 g_{j,B}M_0^2\left[\frac{P^{2d}-1}{3}-\epsilon P^{2d}\right].
\]
This is an affine Pythagoras statement in the old physical metric, not logarithmic height. In contrast the [old record-only near-least completion](AP-007-34x8j7-one-postcut-constituent-same-cap.md#preserve-both-calibration-and-a-full-norm-envelope-at-small-inherited-real-cost) needs \(O(g_{j,B}nM_0^2)\) squared residual. For fixed \(b\) and \(\sqrt n\ll P^d\ll (5^{3/2}/11)^n\), the two-array retention has strictly larger order in this sense. Matching both arrays after any modular shear \((X,V)\mapsto(X+zV,V)\) is equivalent by invertibility. Keeping only one clipped output, conditioning on a record already containing the \(P^d\) cap, or taking \(P\to\infty\) before \(n\) are different problems. These tail observations do not constitute the full active source actor, and neither a charged height inequality nor a uniform metric transport follows.
