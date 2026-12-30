# Nonlinear rows with the same literal low digit on the original 25-box

Keep the original old scalar box C=D+5H on the same 25 equiprobable atoms, with the original least representatives D,H∈{0,…,4}. Write W=log 5, z₀=ζ_e₀(C), and let e₀ be the full first ratio-five window. This is a test of possible comparators for the [original I₀ box angle](./native-or3-i0-mini-box-transfer.md), not a change to that angle's source input. It isolates what a comparator can change while retaining the exact low residue.

## A strictly different generic point on the very same fixed-place read

Take B=D+5·1_{H=4}, and let r_B=ζ_e₀(B). The row is nonaffine and its ten output values have multiplicities four and one over each old D. Nevertheless B is uniformly distributed **modulo 5**, with exactly the original residue D. The fixed-place first-window identity in the [full-norm rules](https://github.com/constantterm/gln/blob/2e2c0bfd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L277-L282) therefore gives the same reduced point as for C, namely the reduction of Info(D). The needed uniformity is of the residue, not of B on its entire support. In the generic cone both r_B and Info(D) have squared norm W. They each pair by W with Info(B): for r_B this follows from exact absorption of the independent shift 5·1_{H=4} and the vanishing angle against that shift record; for Info(D) it follows directly by independence. Write h for the binary entropy at probability 1/5, in natural logs. Then ||Info(B)||²=W+h, and superadditivity and Cauchy give
```
⟨r_B,Info(D)⟩ ≥ W(W−h)/(W+h) > 0.
```
By contrast ⟨z₀,Info(D)⟩=0 by the actual independent full 5H noise. Thus the same fixed-place reduced point and same generic norm need not determine even its pairing with the actual old low information point. No count of generic angles from the size of a raw cap is used.

## Two actual comparators with positive ordinary-price lower bounds

On the same five H labels, use the two least-value functions
```
f=(0,0,2,1,2),   g=(0,1,0,2,2),
B_f=D+5f(H),     B_g=D+5g(H).
```
Their histograms agree, and f+g=H, so C=B_f+B_g−D exactly on the same old domain. Each first-window comparator is full by its old uniform mod-5 residue and has squared norm W. Each collapses some high labels, so the two-row comparison of C with it is not jointly full: the other recovered high function has entropy below W. Neither comparator is the original z₀, by the strictly positive low-info pairing proved above with h equal to the entropy of the (2/5,1/5,2/5) law.

Let F be the ordered source cone sum of r_f,r_g,Info(D). The [actual absorber algebra](https://github.com/constantterm/gln/blob/2e2c0bfd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/DigitPoint/DigitFiltration.lean#L323-L354) allows integer scaling of the *actors* with the same absorber and addition of these absorbers. Thus F absorbs the original C at the first window (use coefficient −1 for D). The [full-norm inner bound](https://github.com/constantterm/gln/blob/2e2c0bfd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/DigitPoint/DigitFiltration.lean#L433-L436) gives ⟨z₀,F⟩≥W. The two distances δ=d(r_f,Info(D))=d(r_g,Info(D)) agree by an actual H permutation fixing D. Comparing the summands nonexpansively gives d(F,3Info(D))≤2δ.

All of these points depend on C and split its authenticated full information line S=Info(C). Each of the three summands has pairing W with S, so F and 3Info(D) have the same coordinate on that line. Center z₀ along S; the centered point has squared norm W/2, since its original norm squared and pairing with S are W and ||S||²=2W. The difference of its two pairings is unchanged by centering. As ⟨z₀,Info(D)⟩=0, Cauchy and the preceding estimates give
```
W ≤ √(W/2) d(F,3Info(D)) ≤ 2√(W/2) δ,
so δ≥√(W/2).
```
In particular neither r_f nor r_g is the free low point Info(D). They are also distinct from each other: at fixed D the two fibre partitions on H have connected union (the edges 01,24 and 02,34 suffice). A point depending on both coarsenings would therefore depend only on D. The exact absorption equality with the independent information point of f(H) would then cancel isometrically and force r_f=Info(D), a contradiction. Yet the affine reflection C↦24−C exchanges r_f,r_g (up to an irrelevant sign and translation of the comparator), and so they have the **same generic angle** against every unchanged ζ_p(C) in this actual family. Their distinctness also makes the centered distance lower bound strict: the CAT(0) midpoint inequality gives d(r_f∔r_g,2Info(D))²≤4δ²−d(r_f,r_g)², and adding Info(D) is a contraction. Therefore d(F,3Info(D))²<4δ², and δ²>W/2. No sign relative to z₀ follows.

The cost consequence uses the exact **right** pairing class, not merely equality of reductions. Apply the source [fixed-window shear identity](https://github.com/constantterm/gln/blob/2e2c0bfd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/ShearSwap.lean#L516-L541) at each of the two split places over 5, with a fresh uniform mod-5 mask U independent of the old box. For E=f(H) or g(H) the pairs (D,U), (D+5E,U+E) both have the required uniform mod-5 law and D−5U=(D+5E)−5(U+E). Thus r_f and r_g each have the same right pairing as the free Info(D) at both places. The self-pairing is W. Applying [divisor excess with that free right argument](https://github.com/constantterm/gln/blob/2e2c0bfd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/WittVanishing/DigitHeight/DivisorPairing.lean#L109-L136) to rational 5 yields every closed ordinary pair at either comparator
```
c ≥ (log 5)[W−⟨r,Info(D)⟩] = (W/2) d(r,Info(D))² > W²/4.
```
The normalized weights at the two split places sum to log 5. For pairs within radius ε one may subtract at most 2W√W·ε by the pairing norm bound. This is a strictly positive **lower** bound on ordinary defining price on the actual old mini-box. It is not a finite upper price or a net charge for the full widened d74 actor.

For comparison, for any B with this literal residue D such that B retains D as a function and is uniform on its entire support, that support has size five or 25 (five divides the available multiplicity and all support fibres have equal size on the same 25 atoms). At size five it has exactly the fibres of D and its first-window point is Info(D) by the full entropy identity; a genuinely partial high read such as our example must therefore be nonuniform as a full output. At size 25 it is one of the permutations on the same 25 atoms keeping the low labels. This is a restriction on the possible comparators, not an angle calculation for these permutations.

## A common complement and a restriction on nonlinear high shears

For every G obtained by permuting the five H labels independently within each D fibre, the pair (D,G) is uniform independent. Its information point therefore has zero reduced angle against r_B, because red(r_B)=red Info(D) and the [uniform information reduction law](https://github.com/constantterm/gln/blob/2e2c0bfd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FiltrationCone/LocalPairing.lean#L52-L60) preserves this particular independent information split. Norm-preserving contraction of reduction and centered information acuteness give that the generic angle is also zero. More generally the same holds for any other first-window r with this low residue on the same box. If r is supported by C, then both r and Info(G) pair with Info(C) by W; their zero mutual angle and this common full information point force r∔Info(G)=Info(C). Thus all such high complementary probes fail to distinguish these generic points, even when the low-info pairing does.

There is also a genuine family of nonlinear 25-valued comparisons. Fix an integer function φ(D) not affine in D and set B_t=C+5φ(D)+5tD for each fixed integer t. These labels retain D and give 25 distinct actual values (low residue recovers D, then the integer high argument recovers H). Their first-window points r_t have the same fixed-five comparison as z₀. Exact independent full-noise absorption, first with D and then with 5H as the full term, gives
```
r_t ∔ Info(D)=Info(C),   r_t ∔ Info(H)=Info(C).
```
For t≠u the rational generic two-row change from (B_t,B_u) to (D,H+φ(D)+tD) is invertible. This latter pair has independent uniform mod-5 residues on the actual old domain. The [full-norm equal-profile linear-map rule](https://github.com/constantterm/gln/blob/2e2c0bfd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L175-L197) and exact entropy identity give r_t∔r_u=Info(C). In particular these generic points are pairwise distinct; doubling one of norm squared W would give squared norm 4W, not the information norm squared 2W.

For the literal I₀ test x=ζ_p(C), pairing with that last exact sum gives
```
⟨x,r_t⟩+⟨x,r_u⟩ ≤ profileMass(p).
```
The original angle ⟨x,z₀⟩ exceeds half this mass by (s/2+N log(9/8))/2 in the actual original profile. Thus **at most one** t in any such fixed shear family can reach the old angle (and hence at most one can improve on z₀). This does not certify that an improving t exists or rule out every nonaffine comparator. Likewise the coarsened B above has a genuinely different generic pairing, not a proved improvement of the I₀ angle. The exact mini-box contact and actual charged price remain open.
