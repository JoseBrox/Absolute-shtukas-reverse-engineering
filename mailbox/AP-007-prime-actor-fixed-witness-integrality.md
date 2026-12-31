# The forced prime actor on a fixed witness

31 December 2026 · AP-007 · Following the [two local lift gates](AP-007-common-witt-orbit-local-lift-gates.md). This is an exact test of **one fixed original sample diagram**, not the construction of the full prime-side measured lift. The two independent passes checked the uniqueness, index calculation, and source comparison.

## The exact gate is outside the calibration prime

Let R be the original finite free Z-order with its actual sheet maps, E=R⊗Q, and name the frozen actor relation U=X+rV. Uniformity at depth at least one implies that some actual sample has v₀=V(ω₀)≡1 mod p. Multiplication by v₀ on R has determinant a p-unit, hence is invertible on E and on R⊗Zₚ. The only possible coefficient is
```
r* = (U(ω₀)−X(ω₀))/v₀.
```
Check the pointwise identities without dividing: (U−X)(ω)v₀=(U−X)(ω₀)V(ω) for every original sample. If they hold, put I=Σω R V(ω). Then r*I⊆R, I contains Rv₀, and N=[R:I] is finite and prime to p. Since NR⊆I, Nr*∈R. Thus exact integrality in R needs testing only at the primes dividing N, never at the calibration prime. For I=R it follows immediately: a unit-ideal combination of the V's gives the same combination of their differences U−X as an integral expression for r*.

Compatible local equations at every p-depth determine the exact cross-identities by injectivity of R→R⊗Zₚ; they still do not determine the non-p integrality gate. Even if the local coefficients are initially chosen independently, v₀ forces their compatibility.

There are two different integrality questions. An internal actor must lie in R. The actual [Swap IsLine interface](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Swap.lean#L136-L155) permits a tangent specified separately on each named sheet. For this finite coefficient r*, sheet integrality is membership in the normalization of R: the sheets exhaust the characteristic roots, so integrality of all roots makes the rational characteristic polynomial integral, and the converse follows from integrality of r*. One cannot reject the source interface merely because r* is outside a nonmaximal order. When the sheet condition holds, the pointwise relation gives the literal tangent. If the original pair is jointly uniform at the required depth, the local triangular change of variables also gives the required uniformities; [sheet separation, the two roots and ordered gaps](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Swap.lean#L627-L636) still require their own checks.

## Same endpoint measurements, arbitrarily costly ambient extension

Start from an actual nonzero integral actor r₀ and original pair (X,V₀), with U=X+r₀V₀. Choose q>1 with q≡1 mod p^H, and replace V₀ by qV₀ while keeping U and X. The forced coefficient is now r₀/q. It is local at every p-depth, and the original residue labels agree through depth H. The actual whole-period anchors also agree wherever the requisite uniformity is available through H, by the [source digit-reduction rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L359-L383). The generic digit points of the two frozen endpoints U and V agree for every weight by [invariance under nonzero scalar multiples](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L119-L148). More generally the joint pencil points agree after T↦qT where the source parameters are integral: (X+TqV₀,qV₀) is obtained from (X+(qT)V₀,V₀) by a nonsingular diagonal map. This does not identify the original marked pencils at the same parameter: the original contact T=r₀/q may not be integral even on one sheet. For a nonzero sheet value, taking q larger than its house makes its quotient by q a nonzero element of house less than one, hence not an algebraic integer.

The maximal sublattice of the **original ambient** R⊕R on which the resulting rational shear is integral is R⊕L with L={v:r₀v∈qR}. If d_i are the nonzero Smith entries of multiplication by r₀ on R, then
```
[R:L] = ∏ᵢ q/gcd(q,dᵢ).
```
In particular choose q also coprime to all d_i. The index is q^s, s=rank_Q(M_{r₀})>0. This restricts the available full-lattice mass to q^(−s) in every fixed p-power residue class, by direct CRT on the named lattice, while r₀/q has smaller house. This is an exact index and allocation cost, not a computed source Λ-Lipschitz height. The transformed support itself lies in qR; the index measures extension to the unchanged ambient lattice, not a claim that the given samples cease to be integral.

Thus one must keep either the global integral pointwise witness or an independently certified extension charge. Even exact endpoint digit points and all-depth local contact do not supply it by themselves. This does not obstruct the published Swap choice that is allowed to reconstruct X, and it is not the common measured source lift.
