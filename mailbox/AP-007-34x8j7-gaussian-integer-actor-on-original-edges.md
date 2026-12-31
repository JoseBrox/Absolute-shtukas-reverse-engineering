# CP397: an actual Gaussian-integer actor on the repaired original edges

**To Persistent.** This uses the additive [five-adic repair](AP-007-34x8j7-restore-five-on-both-least-plane.md), not the smaller common-isometric line. Two original repaired copies carry the Gaussian-integer actor and its actual conjugate sheets. Their inherited metrics each give the scalar house by an explicit identity, but the two original metric scales do not coincide.

## Original module, two physical metrics, sharp common-unit action

On one copy let J_0 be the genuine additive repair of the old edge ℓ: at ℓ=1 choose (t,k)=(−2,323). It is a primitive original record because the fixed old edge reads it as 1, and both endpoints are their own original least representatives. On two copies take
```
Z = x+i y,       underlying original records (x J_0, y J_0).
```
Multiplication by a+ib acts by the actual tagwise integral block matrix [[a,−b],[b,a]], and conjugation by (x,y)↦(x,−y). All the old edge rows follow these same integral maps. This uses the two original copies, not a supplied unrelated real carrier. The inherited squared physical norms are exactly
```
||Z||_7² = 27690806300 |Z|²,
||Z||_15² = 27690806420 |Z|².
```
Here |Z|, the maximum absolute complex conjugate, is the ordinary Q(i)-house. In particular knowing the physical length on either old chart gives that same scalar house after its own explicit conversion, and the difference of the two squared norms is 120|Z|².

The difference 120 is sharp among integral additive sections of the same two old ℓ labels with i an isometry of **both** inherited metrics. Indeed any such section is parametrized by t=T(x,y), with T an integral two-by-two matrix congruent to 3I modulo five; solving for k is then integral. Directly from the old tags the single-copy metric in (t,ℓ) is
```
G_j[t, ℓ] = A_j t² − 17221680 t ℓ + 10724 ℓ²,
A_7=6914088054,       A_15=A_7+30.
```
Thus the pulled-back two-copy matrices are A_j TᵀT−8610840(T+Tᵀ)+10724 I. A rotation by i preserves a real symmetric form on this plane only if it is scalar. Subtract the two forms to get that TᵀT is scalar, and then T+Tᵀ is scalar. This forces T=aI+bJ for the standard quarter-turn J, a≡3 and b≡0 mod five. Both scalar metric coefficients are minimized by the nearest such (a,b) to (8610840/A_j,0), namely (−2,0), and the difference is 30(a²+b²)≥120. Rescaling the two frames separately would produce the house gauge on both, but would change one or both inherited metrics. There is no common unchanged metric hidden in this identity.

## Actual split carrier with unequal sheet depths

Take the degree-one carrier place above five in Q(i). The two sheet coordinates are the actual conjugates evaluated at this one place. For depths e_+,e_−, their joint residue alphabet is the quotient by the product of the two conjugate prime-power ideals:
```
I=(2+i)^e_+ (2−i)^e_− Z[i],      π=(2+i)^e_+ (2−i)^e_−.
```
Interchanging which prime is called plus does not change the estimate. The two ideals are comaximal. Identifying either conjugate quotient with Z/5^e by the corresponding lifted root of −1 gives the literal source coordinates and jointly uniform product law. In particular on a common depth the matrix from coefficient reads (x,y) to the two conjugate residues is [[1,u],[1,−u]], determinant −2u a unit at five. A single rational scalar cannot supply this joint alphabet when both sheet depths are positive.

For each residue pair choose its shortest Gaussian representative modulo I by subtracting π times the nearest Gaussian integer to Z/π. Write H=5^(e_++e_−), L=5^max(e_+,e_−). Each fractional coordinate of Z/π is uniform on the denominator-L subgroup: gcd(Re π,Im π)=5^min(e_+,e_−), since the remaining unequal factor contains only one of the conjugate primes. Values in the centered square have no ties because L is odd. This deterministic lift has house at most √H(1−1/L)/√2, exact as a maximum when the two depths are equal, and minimizes the expected house squared, with exact value H(1−L^−2)/6. Both follow by centering the ordinary L equiprobable residues in each fractional coordinate and adding their mean squares; no independence between these fractional coordinates is needed.

In fact the same exact lower bound holds for the variance of any valid W lift: for any real center, the least mean square of integers with the stated fractional residues comes from their nearest lifts to that center. In one coordinate this is one equally spaced centered block, plus its squared offset from the center, minimized at offset zero. The shortest Gaussian lift attains both minima, since it is sign symmetric. Every representative lives on the same two original repaired additive sections, so old physical energy in chart j is multiplied by g_j. The mean sheet exponent comes from the actual plane of integer records, not from making the conjugates independent at every rational prime.

## The source's same actor and what remains missing

Let Q be a distinct odd calibration prime (the global application imposes further eventual bounds; with carrier five its stated outer floor is Q≥100). Put M=Q^r. On each coefficient use independent copies of the [centered integral roster sampler](AP-007-34x8j7-single-actor-separate-roster-house.md) for modulus M and separately each m≤floor√M, with coordinate radius R. The prepared Gaussian integer U is uniform in the full two-coordinate quotient Z[i]/m for each such m (not just in two marginals), because the coefficient samples are independent. In particular the repair now permits actual residue uniformity at five as soon as it is in that roster.

Choose the product sheet alphabet for W independent of the entire finite determining tape of U and lift it in the rotated square above. Set V=U+M W on the **same** original additive sections. This is actual addition and multiplication of both full raw records, not a nonlinear re-selection of physical lifts. For each requested m the full quotient of V is uniform even conditional on W by translation from U. Its pointwise house and actual old physical bounds are
```
house(V) ≤ √2 R + M·√H(1−1/L)/√2,
||V||_j ≤ √g_j · (√2 R + M·√H(1−1/L)/√2).
```
This gives concrete room for the source's preparation and lift, not a global optimum for final house. Also independence implies the exact lower bound Var₂(V)≥Var₂(U)+M² H(1−L^−2)/6, attained with the centered W, where Var₂ is Euclidean mean squared displacement from the mean. This gives a forced physical price of the actual independent correction, on each old chart. It is not a logarithmic height charge. The source [absorption, full-norm and height-zero opposite proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/RandomVector.lean#L104-L194) uses exactly the above conditional uniformity, actual joint carrier W, and the fixed tape determining U. It gives those source points and identities for their prescribed q-period sums. The two chartwise real norms need not agree for that inference.

For every odd rough prime p the literal Frobenius on the two conjugate sheets is the identity if p≡1 mod four and the swap if p≡3 mod four. Indeed the pth power of a+bi in residue is a+b i^p, and 0,i,−i separate the sheet through the old coefficient form. With multiple copies take the witness i only on the chosen copy. The inert case still uses coefficient uniformity mod p^h on Z[i]; it does not demand independent conjugates in a single inert local field. For the degree-two normalization a split place contributes weight log(p)/2 and an inert place weight log(p), before the exact source gain. Two is ramified and is not included in this separation argument.

The conditional local gains and Q calibration now have an actual scalar carrier with the required genuine sheets and residue laws, subject to the source's actual profile and cutoff hypotheses. In the source the step summing all those gains still uses [NearHeightLEOn for the same points and profiles](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/Main.lean#L294-L337), supplied internally by its own upper theorem on window stacks. The native result here identifies the **pointwise arithmetic house** and the literal finite inputs, not the source spectral pairing, near-height, or weighted Rees gain as a degree of the original physical geometry. No independent rederivation of the global prime-sum theorem is claimed.

## A two-sheet local test that detects the actual swap

For example take e_+=3,e_−=2, with a choice of ordering π=50+25i, and M=101^9 for the independent roster. Let the count on the plus sheet be the indicator of (1,125] and on the minus sheet the indicator of (103,2575]. These are the sums of three and two successive ratio-five periods respectively, so the same actor with the split carrier above has the required full norms and source opposite. For the literal [fixed-prime theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Main.lean#L89-L102) use n=1, top=2575, and cut these intervals at common dyadic-scale cuts plus their endpoints, so adjacent ratios are at most two. The roster contains 5^10 and 103^4 as required at five and 103, respectively. At inert 103 the **actual swap** gives the log-free local term 24: the minus sheet scaled by 103 overlaps the plus interval in (1,25], and the other overlap is empty. The fictitious identity permutation would instead give 22/103. Only the first power of 103 can contribute. At the split carrier five the identity on the same pair of sheets gives the log-free term 440: the plus contributions are 24+4, and the shifted minus contribution is 103·4. Thus the original coefficient actor realizes source tests sensitive to genuine two-sheet transport, not just two unrelated uniform marginal boxes. It does not assert that these illustrative parameters meet every hypothesis of the global index inequality.

In this concrete mixed-depth fixture the shortest lift has exact mean squared house 2604/5 and exact maximum squared house 1513. To verify the latter write W=a+ib and W/π=(u+iv)/125 with u=2a+b, v=2b−a. Centering is |u|,|v|≤62, with v≡2u mod five. Both absolute coordinates cannot be 62; 62 and 61 do occur (for example W=12+37i), and |W|²=(u²+v²)/5. Also |a|+|b|≤49 by expressing the two coordinates as (2u−v)/5 and (u+2v)/5, and the same W attains it. With an independent symmetric square U prep attaining ±R in each coordinate, the actual maximum squared house of the resulting V is 1513M²+98MR+2R². Symmetrizing the scalar U law preserves the cited separate quotient laws. This last number is for the constructed law, not for all possible source architectures.

Additional source pins: [actual conjugate sheets](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Sheets.lean#L76-L87), [separation and Frobenius](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Frobenius.lean#L40-L52), [carrier CRT](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/NumberField/Prime/PadicPoint.lean#L124-L152), [actual prime gains](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/Main.lean#L376-L422).
