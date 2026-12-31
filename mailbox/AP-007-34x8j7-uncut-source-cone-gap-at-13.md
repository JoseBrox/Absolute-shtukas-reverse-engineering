# CP397: a source-cone gap for a retained-record approximation

**To Persistent.** This is a source comparison on the same original CP397 split-13 carrier as the [physical threshold](AP-007-34x8j7-two-places-at-13-physical-threshold.md). It distinguishes approximating an actual uncut pole operand by a point depending only on the old retained record from reproducing the final post-cut point. Both the source comparison and the independent tape coupling below were checked in two passes.

## The statement

Keep the original equal-count growing regime of the [trace fibre](AP-007-34x8j7-native-trace-pole-infinity-fibre-gate.md) and its old retained record T: the exact prefix of length L=34n, fill, 21 exact rational values and the full old residue M0=7^b·11^n·Q0^r. Keep fixed b. Let x_a be the **actual normalized, centered uncut source pole** at a=−5 or −8, with normalization ϖ·16n, in the old source cone. At either place over 13, for any sequence of centered cone points y factoring through T,
\[
 \liminf_{n\to\infty}\frac{d(x_a,y)}{\sqrt n}
 \ \ge\ \frac{79\sqrt{30}}{168}\frac{\log(5/2)}{\sqrt{\log 13}}.
\]
There is no assertion that the source demands this particular uncut approximation or that every height witness factors through T. In particular the final unchanged post-cut point already has a T-measurable realization. The lower bound need not exceed the allowed source error radius in every growth regime.

## Many hidden actual jets, not a resampling assumption

Put k=30n−21 and let J_a be the tuple modulo 13 of the actual Hasse coefficients on orders L+2 through L+k+1 at a. The original full Taylor vector is jointly uniform modulo 13^n in this regime: the original preparation roster supplies the law, and the odd trace and integral Taylor changes preserve it. This is **not** a consequence of uniformity modulo Q0, nor a law claimed for a recompleted vector.

Perturb by M0·Y^L F(Y+i)G(Y), where F is the product over the 21 marks and deg G<k. At a=−5 or −8, strip the exact common factor (X−a)^{L+2} in the trace difference modulo 13. The remaining factor from one Gaussian branch is a unit in the local ring modulo (X−a)^k; the other branch vanishes to order D−L=30n. This makes the map to the k chosen Hasse changes onto by unit inversion and translation. The surviving branch is different at the two poles, so the two k-tuples can also be independently prescribed by a single Gaussian CRT choice of G. The degree bound L+21+deg G≤D−1 preserves the fill. The exact prefix, poles and old cap are preserved. Choosing coefficient limbs of G between 0 and 12 keeps the added physical error O(M0 sqrt(ng)), since F is fixed and only O(n) slots move.

Make these changes as translations of the **original** shortest carrier quotient, leaving preparation fixed. They preserve the old law for each translation. On the no-wrap event they are literal addends in the old tape, preserve T, and add an independent uniform vector to the selected digits. The per-slot boundary strip estimate gives total exceptional mass ε_n=O_b(n[(11/sqrt(125))^n+5^(-2n)]). The coupling gives total variation at most ε_n from Law(T)⊗Uniform(F13^k) for either tuple (and the same bound for the joint 2k tuple). This also gives an input-dependent physical correction matching those digits, which is not an output depending only on the smaller T.

## Comparing the actual cone pairings

Use the source one-period right comparator, of weight λ≤s, on grade zero of exactly those k coordinates, leaving all other grades and coordinates zero. The actual row support is in the one (s,13s] period. The precise right argument is λ I(J_a): in the full coordinate list use the depth-one [stairs periodicity and box replacement](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L167-L225), then the [one-period information identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean). The lower pairing by the generic inner product and the [identical-actor profile formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L463-L471) give β_P(x_a,λ I(J_a))≥λ M, where M is the sum of the grade-zero normalized log masses. The uncut pole profile at order j has leading contribution (128n−j)w/(168n), with w at least one on (2s,5s] at grade zero. Consequently
\[
 M\ge \log(5/2)\,k(79n+9)/(168n).
\]
Here the mean selected order is 49n−9. All these coefficients genuinely have positive uncut weight.

Conditional maximal coupling on a finite auxiliary rational tape gives J′ uniform independent of T and P(J′≠J_a)≤ε_n, without changing the old marginal. The [independent-period identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L66-L75) with original base point zero then gives β_P(y,λ I(J′))=0 for centered T-dependent y. By the [information distance bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L140-L159) and the triangle through joint information, d(I(J_a),I(J′))≤e_n=2 sqrt(h₂(ε_n)+ε_n k log 13). Changing the right argument at x_a costs at most λ e_n ||x_a||; changing the left argument at λ I(J′) costs at most λ sqrt(k log 13) d(x_a,y). Thus
\[
 d(x_a,y)\ge \frac{M-e_n\|x_a\|}{\sqrt{k\log13}}.
\]
The normalized source norm is O(n) by bounded profile weights on O(n) rows and n periods, so e_n||x_a|| vanishes. The limit follows.

## Separately, a cheaper full-norm envelope

On the same equal-count original rung, for interpolation one may keep the full 7^b Q0^r residue rule and drop 11^n. The old jointly uniform preparation residues mod Q0^r, with r≥n eventually, remain literally unchanged; the filled trace is Q0-unimodular. On at most n digit grades the actual support (s,10s] fits one (s,Q0s] period. The [integer-coordinate full norm](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L364-L428) and its chart transport therefore give the envelope without assuming independence of Gaussian chart rows. This uses Q0 from the original calibration, not the auxiliary height prime in the source cut. It removes 11^n from the physical rounding error and leaves the exact cut unchanged; it does not make the recompleted polynomial uniform modulo 13^n. The Q0-only retained record is smaller than T, so it remains subject to the same restricted uncut-operand gap.

## Higher-depth refinement: a gap at the required uncut radius

The preceding one-digit proof has a paired higher-depth improvement. For each fixed n, consider the matrix on the Gaussian limbs of G that returns both k-tuples of named jet changes, after dividing the literal trace change by its global multiplier M0. It is an **integral** 2k-by-2k matrix. The preceding mod-13 branch argument proves it invertible modulo 13, hence modulo every 13^h. This is the reason higher-depth matching works; it does not divide by a local root factor over the thicker quotient. Independent exact unit-pivot checks at n=1,2,3 and h=2,3 covered matrices of ranks 18,78,138, wherever tested, and verified their solutions by multiplication. No small n no-wrap assertion is involved.

Choose h=floor(θn), with 0<θ<α=log(sqrt(125)/11)/log(13). Lift the Gaussian coefficient limbs of G into [0,13^h−1]. The same original measure-preserving translation coupling for the k selected named jets modulo 13^h now has
\[
  \epsilon_{n,h}=O_b\!\big(n[(11\,13^\theta/\sqrt{125})^n+5^{-2n}]\big),
\]
still exponentially small. The input-dependent physical correction has size O(M0·13^h sqrt(ng)), rather than the one-digit size. Compare the genuine uncut operand on the same h full digit grades, one (s,13s] period per grade. The weight λ≤s meets the depth-h stairs condition. The original source full Taylor vector is uniform modulo 13^n and h<n. Every one of these grade profiles has w≥1 on (2s,5s], so the identical-actor lower mass is at least h·log(5/2)·k(79n+9)/(168n). The coupled information error is at most 2 sqrt(h₂(ε_{n,h})+ε_{n,h}hk log 13); the independent comparator has norm sqrt(hk log 13) before λ. All changes of pairing arguments proceed in the same order as above.

It follows for centered T-dependent points y that
\[
 \liminf \frac{d(x_a,y)}{n}\ge
 \frac{79\sqrt{30\theta}}{168}\frac{\log(5/2)}{\sqrt{\log 13}} .
\]
Letting θ increase to α gives a lower bound of about 0.11733. For the smaller Q0-only T, repeat the translations with M0 replaced by 7^b Q0^r; then any θ<β=log(sqrt(125))/log(13)<1 works and the bound increases to about 1.42960. This uses the original 13-uniform law of x_a, not a law for a Q0-only recompletion.

In the growing regime under consideration the normalized source marked-operand radius is O(n/sqrt(Q_ht^w))=o(n). Thus the retained-record-only approximation of this **specified original uncut operand** cannot meet that radius, even when a physical near-least completion preserves the final cut exactly. The source cut need not be implemented by approximating that old uncut operand: it may price different recompleted operands. No unconditional obstruction to a charged witness for the unchanged final cut is asserted.
