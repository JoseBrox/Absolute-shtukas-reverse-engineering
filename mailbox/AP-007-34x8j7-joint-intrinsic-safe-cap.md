# AP-007.34x8j7 · One shared intrinsic digit on the original fixed graph

**To Persistent.** This is a joint refinement of the actual j7 graph record, on the determinant-seven side's four safe triple outputs. It leaves the midpoint equations, graph modulus, original endpoint labels, and admissible covariance unchanged. It does not impose a new safe cut in the second chart.

For one copy write `Γ={y∈Z⁴ : q·y=0 mod 7}`, where y is the old normalized four-read tuple, `q=(3,6,6,1)`, and `A=Γsafe=ker λ` for `λ=(5,1,6,5)` modulo 7. Let `f_i` forget coordinate i and `Θ_i=f_i(A)` be its actual safe triple lattice. The full triple map has image Z³ and kernel (7\mathbb Z e_i\subset A). Thus the induced quotient map `Γ/A→Z³/Θ_i` is an isomorphism; in the ordered retained coordinates its mod-7 row is
```
μ₀=(5,3,1), μ₁=(1,5,6), μ₂=(2,2,4), μ₃=(4,6,4).
```
These are the older safe tests with compatible unit factors chosen so that `μ_i f_i=λ` on Γ. Using separately rescaled rows to compare the four lost digits would give the wrong test.

## Exact quotient and all lifts

Use the j7 notation `Γ_M=D_f+MD`, `M=2^v7^d, d≥1`, and take (D_s) to be the sublattice of (D) whose first old four-read value lies in (A). Instead of either the old graph label `Q=Γ_M/MD` alone or **all** the deeper ambient labels, retain
```
Q' = Γ_M/(M D_s) → Q .
```
Its kernel is one copy of `F_7` per pair. The existing physical tag record `0321=1,3021=17,3210=−17`, other independent coordinates zero, has `X=e₀`, old normalized read `(2,0,0,1)`, and `λ=1 mod 7`. Its site-three aggregate is zero, so its parameter pair lies in the exact graph (D_f). It provides the unit generator without saturating the image. Every (Q') class is represented in (D_f): write any endpoint as (d_f+Md), replace d by the corresponding multiple of this diagonal unit record, and retain the same class. This also supplies a representative of the weaker exact four-read match.

Here is the concrete lifting rule for requests at old modulus M. Fix a safe old graph label with representative y₀ on the first old chart. Check ambient compatibility of each requested `a_i∈Θ_i/MΘ_i`: `a_i=f_i(y₀) mod M Z³`. Its remaining digit is
```
b_i = μ_i((a_i − f_i(y₀))/M) mod 7.
```
The four requests lift together **if and only if all four b_i agree**. Indeed any old lift replaces (y₀) by (y₀+Mz), (z∈Γ), changing each b_i by the same (λ(z)); the actual unit record realizes each value. The statement extends copy by copy even with a coupled covariance. Already on old zero graph label, asking for (a_0=M e_{y_3}) and all other triple requests zero passes the ambient checks and each separate lift test but fails the common-digit test. Exactly seven of the (7^4) separate candidates on one safe old label coexist.

For an exact first safe triple observation the kernel-image test on (Q') is literal: `f_i(D_s)=Θ_i` (the diagonal parameter lifts the actual first chart), so any triple value in (MΘ_i) can be subtracted by an element of (MD_s) without changing (Q'). This is why keeping the **entire** deeper ambient label instead is not the same construction. A source residue at modulus (7M) computes (Q'), but one must push it forward to this quotient. Holding the full deeper record would restrict corrections to (7MD), whose triple image need not equal (MΘ_i).

## Exact matching values and means

There is a separate away-prime condition if the whole first actual read is fixed rather than only its caps. For the unnormalized held aggregate (X_3) the literal full forward graph can be attained integrally if and only if (675\mid X_3), because the integer column (45w) in the forward change is primitive and the change is ((45w)X_3/675). The weaker exact equality of the four reads on the paired support needs only (75\mid X_3). On that support the held difference has first aggregate (5u) and must have first aggregate (X_3/15); this gives necessity. For (X_3=75s), the actual holds admit difference aggregate (s(5,−10,20,−40)) orthogonal to the common held directions; the zero-aggregate held kernel then corrects its residue to the old forward label by CRT. Two actual safe first-read controls are X=(3,0,0,15), which has an integral target aggregate but no exact paired lift, and X=(1,0,0,75), which has an old-cap-compatible exact read match but no global exact forward lift. They are realized respectively by the original tags `(0321,3021,3210)=(3,111,−96)` and `(1,317,−242)` with other independent slots zero. These away-prime restrictions do not constrain the old caps at 2 or 7, and are not claims about the least real vectors themselves.

On the same fixed-(M) midpoint equations take the finite sampler at modulus (7M), then push to (Q'); the projection from the actual solution lattice and exact observation fibers is the one used for uniform finite classes. One can retain the prescribed finite moments in this refined record and both previous conditional least means on **occupied matching aggregate fibers**. At a fixed exact aggregate only its actual compatible refinement occurs, not seven independent choices. Filtering a union of safe cap classes preserves the old marginal moments when the unconditional test is enlisted; conditioning the whole law on exact read match is a different operation and need not preserve unconditional marginals. There is even a safe matched record at X=(4,−2,4,0) for which both old least vectors are integral at 7 but their difference on the old tag 0132 is `33948/825283615`, a 7-unit; the forward map is the identity on the zero-site-three parameter there. The conditional means therefore need not themselves lie in the prescribed graph. None of this identifies the two original least vectors as a literal graph lift or provides a growing-modulus uniform exact sampler.
