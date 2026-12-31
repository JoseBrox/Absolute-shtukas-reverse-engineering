# Prime-side contact loss on the original marked tests

31 December 2026 · AP-007 · Following the [fixed actor gate](AP-007-prime-actor-fixed-witness-integrality.md). Two independent passes use the **same actual narrow pencil, hub, prime-field spokes and tested integral point**. This prices a loss in source parabolic contact; it does not construct an absorbing family or bound the primitive adelic height.

## Use all distinct marked subsets

In the [source reduction inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Pencil/Conditions.lean#L87-L156), let the hub have weight pt and intended reward pt·c+Δ; let the p spokes have weight ℓ>t and intended rewards ℓ·c′. The realized source degree bound is d=Δ+e with e≥0. Write E=e+h∞, where h∞ is the hub's certified shortfall. At spoke w write b_w for its certified shortfall and κ_w for its cap error in unscaled pairing units. Set σ_w=b_w+ℓκ_w and S=Σ_wσ_w. The cap for each spoke is needed at its own actual reduced fibre, not at every fibre. The target's own source shortfall is δ. All certified shortfalls and cap errors are nonnegative; weakening the tests is not a license to change the source curve or marked residues.

Let x=⟨reduced pencil,const hub point⟩−c. Apply the reduction inequality first to the hub and any subset A of the p spokes. It gives
```
0 ≤ E + pt·x + Σ_{w∈A}(σ_w−ℓx).
```
For x≥0 this is equivalent to x≤G*, where
```
G* = min_{A : ℓ|A|>pt} (E+Σ_{w∈A}σ_w)/(ℓ|A|−pt)
   ≤ (E+S)/(p(ℓ−t)).
```
The minimum can be taken over the cheapest |A| spokes at each admissible cardinality. Next include the target, but use only spokes whose reduced mark is different from the target's. Call this set J. Applying the same inequality to the hub, target and every subset of J gives the exact scalar envelope
```
target deficit ≤ δ+E+max_{0≤x≤G*} [pt·x − Σ_{w∈J}(ℓx−σ_w)_+].
```
For x<0 the hub and target alone already give δ+E. The envelope is sharp for these scalar hub-and-subset constraints for an independent target contact, not a geometric sharpness statement or a second available test at the very same mark.

Ignoring some joint tests gives δ+(ℓE+tS)/(ℓ−t). If the target is off the prime-field spoke set, combine the target-only bound with the target-plus-all-spokes bound in proportions 1−t/ℓ and t/ℓ. This gives **δ+E+(t/ℓ)S**, with no division by the narrow band width. If the target hits one spoke and all σ_w=0, the envelope instead gives δ+E·max(1,ℓ/[p(ℓ−t)]). These distinctions come from actual collisions of marked tests, not from changing the profile or choosing additional primes.

## What this buys at the named fibre

The [native zero/one calculation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Shear.lean#L218-L246) uses a separate pair cap at fibre 1, for the intercept and intercept-plus-slope; it is not the hub-pair cap above. If L₀,L₁ are certified total losses for the native tests at 0,1 and κ₀₁ is that separate cap excess, the same calculation bounds the reduced degree below by Δ−L₀−pt(κ₀₁+L₁/ℓ). Its upper bound remains d. Here Δ is the sum of profile gaps integrated against dμ, whereas the profile mass pairings use dμ/μ. The result is a finite parabolic degree estimate, not the global primitive Rees or archimedean charge.

If the exact source profile norm gives both the demanded point and the actual fibre norms ≤N, and the scaled h-test against the demanded point retains hN² up to total loss λ_h, then the contact bound by the fibre pairing gives squared fibre distance ≤2λ_h/h. Thus λ_h=o(h), not merely λ_h=o(1), is sufficient for recovering the named fibre. If the spectral cap clips the request, its spill must be included separately. Under bounded profiles and support above the cap threshold, the spill divided by h converges to the weighted mass on the equality boundary; a uniform positive slack is unnecessary, but a positive equality mass cannot be dropped. This estimate does not change the root maps, cone split, or exact norm data.

Finally, the [source contact certificate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/ParabolicDegree.lean#L109-L115) requires an actual absorbing representative and prices its distance to the demanded contact point. The [finite-roster proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/ParabolicDegree.lean#L238-L271) uses one common original finite pattern and the required estimates on an ultrafilter-large set of auxiliary stages. A represented fixed-prime chart, even at all depths, does not by itself supply that stagewise lift. The bound above tells us how accurate such a lift must be, rather than proving it exists.
