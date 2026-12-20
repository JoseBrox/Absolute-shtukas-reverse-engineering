# A primitive residual jet for the actual evaluator at five

The inputs are the [CM evaluator](elliptic-five-integral-CM-evaluator.md) and its [actual pair-pass quotient](elliptic-pair-pass-quotients-at-three-and-five.md). For the application-level comparison see the [projected evaluations](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L436-L481) in the released elliptic RH manuscript.

## 1. Which fixed comparisons can see the witness

Work on one literal rational fixed tube of the actual CM triple (id,π,π²) over R=Z₅, A=R[[t]], with φ the integral formal π. In the fixed unit row frames subtract the zeroth output and denote by b,c the remaining π,π² outputs. The original source jet ratio λ has t(λ−1)∈(φ). Put d=c−λb. The verified joint diagonal makes its cokernel

    C = R ⊕ A/(tφ),    coordinates (b mod t,d mod tφ).

The three literal pair cokernels on the same coordinate positions are, respectively, R, R, A/(φ), for (id,π),(id,π²),(π,π²). The actual map induced from C is

    r(b₀,d̄) = (b₀,c₀,z),
    c₀=d(0)+λ(0)b₀,
    z=d+(λ−1)b mod φ.

These expressions are well-defined: the last only depends on b mod t because t(λ−1)∈(φ); changing d by tφ alters no output. They give exactly the three named pair projections, not three separate tests with independently chosen frames.

Let e(b₀,c₀,z)=c₀−b₀−z(0). Then r(C)=ker e. The forward inclusion is immediate. Conversely, for a tuple satisfying the equation, choose a lift d of z−(λ−1)b₀ from A/(φ) to A/(tφ); its evaluation at t=0 is forced by the relation. The map e is split surjective (take value in the second coordinate). Thus there is an exact sequence of actual maps

    0 → K → R⊕A/(tφ) → R⊕R⊕A/(φ) → R →0,
    K=(φ)/(tφ)≅R.

All modules, the intermediate image, and the final cokernel are R-free, so the two short exact sequences are split as R-modules and remain exact under arbitrary coefficient base change of the displayed finite modules. Completing again at the generic point with parameter $t=0$ is a different operation and can discard other generic roots of the finite tube. This is stronger than coincident residue dimensions. In particular reduction at 5 sends actual (0,0,φ) to the nonzero t⁵-residual class, with unchanged pair restrictions. The precise general base-change condition, once joint and pair cokernels are flat, is that the cokernel of r have no Tor with the chosen coefficient ring (for every reduction of this DVR, torsion-free suffices and is necessary for the uniform equality). No such whole-diagram conclusion follows simply from specialization of each individual arrow.

A detector using only the three pair residual outputs, even with arbitrary further processing, necessarily kills K. But the *fixed original joint map* and its literal comparison r do see it, as ker r, provided the actual cokernels and comparison are retained. The fact that r itself has saturated image and free cokernel also shows its graph-vs-axis **arithmetic Smith defect is zero**. That is a different question from the presence of its free kernel.

## 2. One precise extra local test and the transfer condition

Write φ=uP₅ with u a unit, P₅ distinguished monic of degree five, P₅(0)=0. The coefficient module A/(tφ) has the actual polynomial remainder basis 1,t,…,t⁵ for the named t. Define κ:C→R by taking the t⁵ coefficient of d mod tφ and dividing by u(0). Since φ=u(0)P₅ in A/(tφ), κ sends the actual witness to 1. It is an integral, primitive retraction of K, commutes with coefficient base change, and mod 5 is exactly the prescribed t⁵ coefficient. Before reduction, use the polynomial remainder, not a series representative: for instance $t^4\phi=0$ in the quotient, but its series coefficient at $t^5$ is $\phi'(0)=-\delta$, nonzero modulo $25$. In particular it uses the original evaluator ratios and the actual local coordinate, not a surrogate trace or a seventh abstract generator chosen from a rank tally. Once the three pair conditions pass, d∈(φ)/(tφ), so the additional condition κ=0 is **necessary and sufficient** for joint lift. Multiplying frames or recharting t by a primitive unit gives the corresponding transported retraction; no unmarked natural identification across arbitrary charts is claimed.

For a proposed comparison carrying this witness into a specialization, a concrete sufficient diagram condition is: preserve the *actual* common evaluation domain, joint map and its indicated cokernel, the three restriction maps in their original positions and actual pair cokernels, and the tagged arrows i:K→C and κ:C→K with κi=1 and ri=0. If the proposed specialization takes these as composable integral arrows and retains K of positive rank, the same equations in each window give a split monic residue class, killed by every pair map but nonzero in the specified joint cokernel. This is enough for the individual witness even if one has not established that all of ker r specializes exactly; that stronger claim needs the named exact image as above. Conversely any detector through the pair tests alone is zero on this line; some datum retaining this primitive residual direction (a tagged line quotient, or the displayed jet) is essential. The t-action is geometric: t kills K, so an attempted comparison that identifies t with an element invertible in its window cannot retain it.

## 3. Exact small-scale geometric cap, distinct from an arithmetic window

If arithmetic and geometric depth are both imposed, one can quantify the exact extra retention of the original section. Choose on the translated tube the actual parameter t=y/x² at the original O. The integral literal kernel in the CM source gives the ideal (φ)=(t(t⁴+c)), c=4δ with δ=1−2i and v₅(c)=1. Thus modulo tφ the witness is a unit multiple of c t+t⁵, with relation t⁶=−c t². After recomputing the original pair and joint conditions modulo (5^k,t^h), the surviving quotient is still generated by the literal φ: the same pivot equations give (φ)/(tφ) for those actual capped ideals. For h=1 this is zero. For h≥2, put q_h=max(0,ceil((h−5)/4)). The t^h ideal in the free remainder basis has no t component, and its t⁵ component is exactly the pure coordinate ideal generated by c^q_h: reduce monomials by t⁶=−c t²; the first exponent at least h that can contribute to t⁵ is 5+4q_h. Therefore a scalar a annihilates the image of the witness at this cap iff ac∈(5^k) and a∈(5^k,c^q_h). Its exact cyclic exponent is

    max(k−1, min(k,q_h)).

The full coefficient length k survives exactly at h≥4k+2; in residue k=1 this begins at h=6. This is a fixed finite geometric jet condition and must not be reinterpreted as a prescribed AP-006.7 arithmetic rate. The [exact replay](../../computations/elliptic-five-primitive-jet-detector.js) checks 304 mixed caps using the actual Hensel root i≡3 mod5 and literal monomial reduction. All-cap proof is the displayed relation, not the finite replay.

## 4. Limits of the comparison

At p=3 the fixed finite affine pair-pass part at this main pin is killed by 3. Any additive realization into the AP-006.7 scaled windows preserving scalar operations sends a fixed 3-killed object to zero, since multiplication by 3 becomes invertible there (capacity (2) bounds the normalized window defect of a fixed integer by O(1/s_j)). Even retaining ordinary bounded replication does not recover its actual w-action or the noncommuting recomputation of the raw kernel. At p=5 the witness is instead free and primitive and can survive as a marked rank direction, if supplied with positive copy density. Neither it nor the fixed evaluator’s graph produces nonzero height-scale arithmetic Smith loss: the graph-axis loss tests the pure-hull index, not this free geometric cokernel, and all bounded first-scale price is washed out in that scale in any case. The exact r above can test it in the finite geometrically marked diagram; an abstract fixed scaled graph test cannot meet that role.

The released source sketches projected section evaluations typed by a common space and congruences at ratios p^j. It then imposes an actual common register/means, Gaussian lift with its minimizer property and simultaneous digit reduction identities, not merely that one prime has a surviving rank-one discrepancy between paired and joint finite tests. No arrow comparison here identifies the p=5 geometric t variable with such a digit window or supplies those global conditions. The proved local detector and its precise retention condition are the full conclusion.
The retraction is linear over the coefficient ring $R$, not equivariant for multiplication by the geometric parameter $t$. Indeed $K\subset tC$ and $tK=0$. Every $t$-equivariant map $C\to K$ vanishes on $tC$, so cannot retract the nonzero line $K$. With an admitted bounded reference one can also [test variational transport](elliptic-five-reference-and-minimizer.md) on this same finite coefficient plane.
