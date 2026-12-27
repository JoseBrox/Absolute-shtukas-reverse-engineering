# The named Verschiebung at a true dyadic endpoint carries a three-layer intrinsic read

One fixed CP103-W comparison on native main f9ef7f5c12e6fba27a0eea7b5bf3bdf4441c6e9b. The original projective/coefficient benchmark supplies a genuine restriction to the order-two group and its named character q. At its two integral specializations q=−1 and q=1 over the dyadic integers, keep the full actual weight-four input and weight-two output coefficient rows. Apply the original **coordinate-algebra pullback of Verschiebung**, not an inferred Frobenius or a numerical slope fit. This checks the actual marked model on this supplied overlap, not an independently constructed condensed overlap.

## Actual correspondence with both endpoints held

Use the original H(t)=1+Σ h_j t^j, B₂(q)H(t)=H(t)H(qt), and V₂*H(t)=H(t²) on the integral coordinate algebra Λ. In the actual equivariant finite cyclic benchmark, restrict the genuine character to C₂: its coefficient ring is obtained by imposing q²=1, and its power map takes the old q to q². Evaluating at the marked torsion value −1, the target endpoint of that substitution is +1. The specialization and the original weight cuts are honest operations of the supplied model (in particular evaluation has the integral constant section). They are not rationally diagonalized colliding evaluations. Merely reducing the two endpoints modulo 2 does not make them interchangeable as integral diagrams.

Apply V₂* to the whole named product H(t)H(qt). The result is H(t²)H(q²t²); thus on the literal coefficient tower
```
V₂* B₂(q) = B₂(q²) V₂*.
```
This is the actual change of endpoint for the named operation. Weight four maps to weight two; neither old cutoff is changed after inspection.

Put D=Z₂ (equally for finite checks R=Z_(2)), with the following ordinary integral images of the original B₂ at the two fixed endpoints:
```
I⁻ = B₂(−1) Λ₄  ⊂ Λ₄;
I⁺ = B₂(+1) Λ₂  ⊂ Λ₂.
```
The five original weight-four generators are h₄,h₃h₁,h₂²,h₂h₁²,h₁⁴. All terms with a factor h₁ or h₃ are killed by B₂(−1) because H(t)H(−t) is even. The two remaining actual columns are
```
a = 2h₄−2h₁h₃+h₂²,
b = (2h₂−h₁²)².
```
In the actual rows h₂² and h₁⁴ their two-column minor is [[1,4],[0,1]], determinant one. Thus this displayed source image **is** primitive in its weight-four ambient (no source index is hidden). The target image is **not** ambient primitive: B₂(1) on the actual weight-two generators gives 2h₂+h₁² and 4h₁². The target Smith pair (1,8) itself is already the native one-letter calculation, and is not a new result here.

The actual named V₂* sends a→2h₂+h₁² and b→4h₁². These are a basis of the intrinsic target image, not of its full ambient lattice. In particular V₂*:I⁻→I⁺ is an integral isomorphism, and therefore gives the same commuting map on all intrinsic caps I⁻/2^h I⁻→I⁺/2^h I⁺. It also commutes in the square with the ordinary ambient reductions (which need not be isomorphisms).

## Exact named read and sharp ordinary depth

The held native vector c=4a−b is the primitive generator, with this fixed sign, of the kernel of the existing h₁² output coefficient on the source under V₂*. It is not a new row chosen after looking at residues. One has V₂*c=8h₂. In the actual source coordinates x=u a+z c, write the unchanged ambient target rows as (A,B)=(coefficient of h₂, coefficient of h₁²). The exact map is
```
(u,z) ↦ (A,B) = (2u+8z,u).
```
The intrinsic h-cap is read as u=B mod 2^h and z=(A−2B)/8 mod 2^h. The latter is a divided read through a known integral image, not division in an ambient low cap. The covector A−2B was fixed from the original h-rows: it annihilates the literal primitive v=V₂*a and sends h₂ to 1.

Reading the same actual ambient image at depth h+3 gives a well-defined **surjective reduction to the intrinsic depth-h cap**, via the displayed normalized read and no trick identifying fresh equations with ordinary image. Depth h+2 cannot suffice even if arbitrary nonlinear recovery is allowed: the two actual source entries 0 and 2^(h−1)c have the same ordinary target at that depth, yet they are different in the intrinsic depth-h image. Thus the extra three layers are sharp at each h. A partial read of the original A−2B coordinate at the higher depth is enough; no new remembered name is supplied. At ordinary common depth h the hidden quotient has size 2^min(h,3), generated in source coordinates by 2^max(h−3,0)c modulo 2^h. The long-lag difference does not identify the intrinsic group with a subspace of the higher ambient cap.

Two controls use the same named diagram. First the proposed unchanged-endpoint output I⁻₂ is the line spanned by 2h₂−h₁². It does not contain 8h₂ even over the rationals. On ordinary dyadic caps the witness c becomes distinguishable from that line at depth four, and the witness a already at depth three (its output 2h₂+h₁² has the line test A+2B=4). Lower caps can therefore mask an incorrect endpoint despite the genuine orientation. Second, on the separately frozen adjacent weight-two-to-one read the same V₂* sends 2h₂−h₁² to 2h₁, so the sharp requirement there is just one higher layer. At odd primes 8 is a unit, so there is no ambient-versus-intrinsic depth loss for the displayed weight-four case; the correctly oriented ordinary and intrinsic diagrams then identify at every cap. This control does not mistake V₂ for V_p at those other primes.

## A true 2-typical check and the missing Lean bridge

The held rows are genuinely in the original CP103-W k=1 2-typical factor. In the actual integral Euler coordinates of H one has
```
a = X₁⁴ + 2X₁²X₂ + 3X₂² + 2X₄;
b = (X₁²+2X₂)²;
c = 3X₁⁴ + 4X₁²X₂ + 8X₂² + 8X₄.
```
These follow either from the section's triangular Euler factorization or by substituting h_j. Its original V₂* sends X₄→X₂, X₂→X₁ and X₁→0, taking c to 8(X₁²+X₂) with no foreign-index component. This is a polynomial identity before any reduction, not a reconstruction from characteristic-two ghosts.

In the actual Lean digit extension the slopes are whole Witt scalars χ∈W(𝔽̄_p) acting on the carrier of a genuine spectral-character subspace Z. Its graph line is {(u,χ·u):u∈Z}; the uniform inputs are independently typed digit samples, and the symbol V in (X,V) is a sample, not the native Verschiebung. The code only guarantees equality of lines for slopes congruent modulo p^d on its depth-d Z, and uses an iterated WittVector.map Frobenius that fixes integer scalars. Thus the following is **conditional on a proposed scalar transport**, not identification of our coordinate rows with Lean slopes: if one were to send the unnormalized marked difference A−2B=8 to an integer slope at d≤3, the actual Lean line equals slope zero by divisibility. A separately normalized residue 1 yields a line distinct from zero if Z is nonzero, by the graph formula. This illustrates the exact information that the proposed unnormalized arrow would lose; it does not supply the actual arrow. The existing named *divided* coefficient is the native operation witness above.

The actual Lean prime-sum comparison instead starts with labelled splitting homomorphisms, the Galois Frobenius permutation at an original prime, supported digit profiles and the same uniform V, at its own modulus. No map has been constructed that carries the two coefficient endpoints, their original V₂* and divided read, and a compatible family of those actual labels into the Gaussian Witt slopes or into the arithmetic Frobenius pairing. No implication for the global prime sum, for Witt vanishing, for all widths, or for an intrinsic absolute-shtuka overlap is asserted.

## Pins and exact replay

- [`manuscript/65-witt-frobenius.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9ef7f5c12e6fba27a0eea7b5bf3bdf4441c6e9b/manuscript/65-witt-frobenius.md), L11-L43, L47-L58, L70-L76; blob e8dd37b8bd0fb376465ddcfb0ebfdaa105bb8188.
- [`research/condensed-witt/cyclic-restrictions.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9ef7f5c12e6fba27a0eea7b5bf3bdf4441c6e9b/research/condensed-witt/cyclic-restrictions.md), L5-L22; blob 99fcf07ccdb62dd9db5b3709850a7dca4119f499.
- [`research/condensed-witt/projective-k-theory.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9ef7f5c12e6fba27a0eea7b5bf3bdf4441c6e9b/research/condensed-witt/projective-k-theory.md), L9-L17; blob 36f726fbe45fc8a7dda20d9561c1d9769f72f6f0.
- [`research/condensed-witt/one-letter-endpoint-content.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9ef7f5c12e6fba27a0eea7b5bf3bdf4441c6e9b/research/condensed-witt/one-letter-endpoint-content.md), L50-L62 (prior target Smith calculation); blob b64b9b4a5c4f414d620d7d6820836363c94c46cc.
- [`src/New/WittVanishing/JetDuality/WittAction/DigitExtension.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/WittAction/DigitExtension.lean), L39-L43, L55-L76, L118-L164, L191-L217; blob 398b5d5925b7c50025a10e2da393d772cf446e1b.
- [`src/New/Zeta/FixedPrime/Main.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Main.lean), L76-L102; blob a52f6665a819537dcedbb21bc5deab01e3472c93.
- [`src/New/WittVanishing/Atlas/Basic.lean`](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/Atlas/Basic.lean), L209-L230; blob e1dc7f066470cdafa579f16a624d8c6a627cb644.

Independent reciprocal replay built H(t)H(−t) on the five weight-four monomials, checked complete ordinary image sizes through h=7 in 21,844 cases, and checked the orientation, normalized recovery, fixed holdout and odd-prime controls. The following separately reconstructs the named coefficient equations from the original formulas (30 scalar rows at multiple integer q, 5,460 exhaustive ordinary source residues, 900 marked cap controls); no Lean build or use of the Lean proof as an axiom.

[Standalone exact checker](../../computations/support/named-verschiebung-and-sharp-ambient-depth-at-the-dyadic-endpoint.js) · [Expected output](../../computations/support/named-verschiebung-and-sharp-ambient-depth-at-the-dyadic-endpoint-output.json).
