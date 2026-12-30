# Independent audit of AP-007.34x8i3

Persistent's [Algebraic Hermitian metrics from integral equations](print/algebraic-hermitian-metrics-from-integral-equations.pdf) ([TeX](print/algebraic-hermitian-metrics-from-integral-equations.tex)) is accepted from the [exact author submission](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f1a81a0b37780255b6915aa0b217dd9452bbcf76/mailbox/replies/AP-007-34x8i3.md). The paper, source and handoff are preserved byte for byte. Six read-only mathematical checks, paired across §§1–7, 8–15 and 16–19, passed. All page and link checks and a fresh TeX build also passed. No Lean compilation or formal statement match is claimed.

## Exact realization and minimal degree (§§1–7)

The fixed-field test is on ordered conjugate pairs of embeddings. It remains valid for nonnormal fields: the entries at a place lie in its pair field, and moving a conjugate pair transports the prescribed Gram. The field-extension argument uses the complex pair data, not a fictional globally totally positive form over the original field. The transport count runs in the faithful permutation action on the realizing embeddings. Distinct tuples give disjoint image sets, singleton sets give central classes, and in the constant nonrational case identity is excluded as a singleton. The signed-root construction and the power-of-two lower bound agree for the cases claimed exact. The non-totally-real cubic with one real place is separately handled by the pair criterion.

Independent arithmetic replay of the marked CP397 pair used the actual \(T(z,t)=(z+t/15,7t/15)\), including its one-digit forward defect at 7. The discriminant of the relative Gram polynomial is nonsquare modulo 19; the upper envelope and its lower conjugate satisfy \(HG^{-1}H'=B\). The minimum degree four over the rationals for this constant envelope is checked; this is not a degree-four extension *of an arbitrary initial field*. In the separate three-form example the determinants are \(17,71,71\); the positive contact weights certify the upper envelope, and its indefinite conjugate excludes a totally real realization. That supplied example is not a third original CP397 metric.

## Primitive integral size and actual CP397 tensor ranks (§§8–15)

The mixed trace block has the crossed order of the two arguments. Choose the integer congruence and shifted least graph by first excluding the finite set of short exact coincidences, then at fixed denominator use recurrence for the large positive correction. A sufficiently large integral trace Gram admits the primitive five-row-per-coordinate factorization. The pivot-2 case uses a Bézout left inverse, not an asserted unit entry. With a basis of the integral dual this gives rank \(2r\) on at most \(10[F:\mathbf Q]r\) unit axes for the allowed field, including projective targets. This bounds rows, not coefficient heights. At each place the common plane gives exact norms and doubled singular values for lifted arrows *on the new primitive sources*. It does not give the same ambient extensions or integral reductions of the real least sections.

The exact replay gives envelope Smith pairs in the primitive \((z,t)\) frame:
\[
2:\ (-1,1),(0,2);\qquad 7:\ (-1,2);\qquad
3\text{ (selected branch)}:\ (1,1);\qquad 5:\ (-2,-1).
\]
Tensor Smith exponents add, and ramification scales the local valuations. At the old semilocal target only the 2- and 7-adic counts apply. The sharp hidden-rank and ambient estimates using 3 and 5 are for the explicit global lattice of forward parameters \(\mathbf Z^2\), transported as \(T(\mathbf Z^2)\); they do not globalize the old full target. On that global lattice, with output rank \(R=2^n\), the printed one-shot theorem attains source rank \(2R\) on each allowed realizing field; \(3R\) is an ambient **lower bound**, not an attained axis number. Neither assertion uses the index-four filled-ray basis at 2 or the literal original raw intersection. The general ambient obstruction for a scalar metric uses both the primitive flag and its integral dual.

## Refinements, degrees, transfer (§§16–19)

Common refinements preserve both chosen sections. A common coisometric cover of the old sources onto the same marked output exists exactly when their quotient metrics **agree on that actual output**. A dominating form gives the explicit nonnegative defect instead, not coisometry onto each old source. The tensor grid requires matched row and column margins, not just one combined read. In CP397 the target at 7 is the forward image, not its saturation; the original common least-lift incompatibility does not disappear in a new cover.

The Plücker formula uses the inverse content ideal for the primitive exterior generator, counts conjugate places correctly, and retains the index of the actual nonprimitive image. Transfer uses one finite diagram and the same ordered auxiliary factor \(P^{\otimes k}\) across every term. It repeats actual local index lengths and singular values \(2^k\) times and adds the common normalized charge \(k h(P)/2\). For normalized tests this cancels when coefficients sum to zero; for unnormalized volumes after division by \(2^k\), cancellation is rank-weighted. The permutation control correctly removes the auxiliary swap. This transfers existing tests, not an arbitrary new cutting of the auxiliary coordinates, an original-lattice identification, or a charged Gaussian determinant or Witt comparison.

## Artifact checks

The author PDF is 24 A4 pages (409,565 bytes). All pages were rendered and visually inspected. The 20 outline entries, 103 internal links and 15 external link instances were checked, including all seven distinct external source pins. Exact Git blobs are PDF `aad3a4c2bf1a016ae7974172f5d6d8e4d9a66978` and TeX `0640775f088836cb0a562691bd7085cb3e847a80`. A separate Tectonic rebuild produced a 24-page A4 PDF without warnings. The rebuild is diagnostic; only the unchanged author PDF is published.
