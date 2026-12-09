# A175. Exact global lifting modulo sixteen

On the CB72 Legendre curve at 96/215, for L = (Sym⁴ T₂E)* and the same ramification set S, the global mod-sixteen residual image I₄ has **dimension nine**. A173 gives a necessary linear condition on the ten CB74 candidates. Here we construct lifts spanning its entire kernel. In the CB74 dyadic quotient by local torsion, the first direction e₁χ₂ is attained by global mod-sixteen classes and the second direction is excluded. We do not infer integral global liftability of the first direction.

In particular H²(G_Q,S,L)_tors has exactly 20, 4 and 2 cyclic factors of respective exact orders 2, 4 and 8. The global group K=H¹(G_Q,S,L) has **2 ≤ rank K ≤ 4**. The upper bound follows from dimension nine and CB72's five independent integral torsion reductions. This also corrects the unnecessarily weak rank bound printed in A173. The complete finite group is
$$
 H^1(G_{\mathbb Q,S},L/16)\simeq
 (\mathbb Z/2)^{25}\oplus(\mathbb Z/4)^4\oplus
 (\mathbb Z/8)^2\oplus(\mathbb Z/16)^4 .
$$
This is an abstract group isomorphism. The residual subspace in marked coordinates consists exactly of the CB74 four congruences and A173's equation (1).

## Constructing a global lift over a quadratic field

For the ordinary Legendre model with parameter λ set μ=1−λ, K'=Q(s) with s²=μ. Fix a compatible elliptic basis above the marked two-torsion such that its second vector reduces modulo four to the point Q=(1+s,s(1+s)) satisfying 2Q=(1,0). The identity follows from the tangent formula, and Q is defined over K'. For g∈G_K' write the elliptic matrix as (a,b;c,d) by rows. Then b≡0 and d≡1 modulo four. Its reduction modulo two is the identity. Let D(g)=Sym⁴(g⁻¹)ᵗ and χ=det(g).

Compute D(g)e₁ by reading the coefficient of the second variable in the five inverse monomials. The common factor det(g)⁻⁴ equals one modulo 16. The difference D(g)e₁−χe₁ is zero mod eight and, after division by eight and reduction modulo two, is the vector
$$
  (c/2,\ (d-1)/4,\ b/4,\ 0,\ 0) =
  (\chi_\lambda,\chi_{1+s},\chi_s,0,0).
$$
The first character is CB72's first elliptic derivative. For the other two, halve Q once more. The translation cocycle for this halving in E[2] has marked coordinates b/4 and (d−1)/4. The Kummer functions x−1 and x give s and 1+s, respectively, using the interchange of coordinates under the Weil pairing. Every entry here is taken only modulo two. A different choice of basis lifts changes the particular lifted classes but the constructed residuals are in the fixed marked basis.

Consequently any S-unit t of K' yields an actual global class modulo eight by corestriction of the class e₁κ₈(t). Its residual is e₁χ_N(t). Its obstruction for the next step is
$$
 o_{16}=e_0(\lambda,Nt)+e_1\operatorname{cor}(1+s,t)
                     +e_2\operatorname{cor}(s,t).
$$
Indeed use the actual sixteenth-root Kummer cocycle in the cochain lift; only the displayed defect in its coefficient action remains. Boundary and cup are compatible with corestriction. The quadratic extension and the Kummer class are unramified outside S. Swapping the two marked roots replaces λ by μ and reverses the five coordinates. The change x′=1−x entails a quadratic twist by −1, which acts trivially on the fourth symmetric coefficient. This constructs the e₃ norm lifts on the original fiber with exactly the same computation.

All symbols can be evaluated over the rationals. If t=A+Bz and A,B are nonzero rationals with z in the quadratic field, Steinberg and the projection formula give
$$
 \operatorname{cor}(z,t)=(N z,A)+(-AB,Nt).
$$
Apply (−Bz/A,1+Bz/A)=0 and use N(1+Bz/A)=Nt/A². The final obstruction is unramified outside S. Auxiliary ramification of individual rational symbols in this formula cancels in their sum. The local Hilbert-symbol vector on S determines the global mod-two H² class by CB72.

## Four positive certificates

For the e₁ input take D=25585 and s=√D/215. For the e₃ input take D=1290 and s=4√D/215 in the swapped model. Use algebraic integers t=x+y√D with (D,x,y) as follows. In each case its norm, and therefore t, is supported in S.

| D | x | y | Norm t | Residual direction |
|---:|---:|---:|---:|---|
|1290|−10|1|−1190|e₃χ₋₁₁₉₀|
|25585|−17|7|−1253376|e₁χ₋₃₄|
|1290|−24|1|−714|e₃χ₋₇₁₄|
|25585|−85|1|−18360|e₁χ₋₅₁₀|

For each row, the full obstruction o₁₆ lies in a fixed explicitly attainable correction space. Its 49 generating columns comprise the 35 first Bocksteins δ(z) on all S-unit generators and the 14 second Bocksteins o₈(e₁κ₄(u)), o₈(e₃κ₄(u)) on the seven S-unit generators. These columns have binary rank 23. At the level of global mod-eight classes add 4z to realize a column of the first type and add twice a mod-four Kummer class to realize one of the second type. Both additions preserve the residual. Naturality of the connecting maps gives exactly the stated change in the mod-sixteen obstruction. Hence a column representation of o₁₆ proves existence of a genuine global mod-sixteen lift. No solution of a higher embedding problem is assumed.

In the order of the four rows just displayed, explicit masks for these corrections, with bits in the unit order −1,2,3,5,7,17,43, are

```
0  0  69  0  0  0   0
12 0  35  0  0  0  16
0  0  73  0  0  0   0
12 0  39  0  0  4  16
```

The first five blocks correspond to the ordinary Bockstein in input coordinates zero through four. The last two correspond to the odd-coordinate second Bocksteins. The checker multiplies out every mask and compares all 35 entries. The five global integral torsion reductions, in the two odd coordinates, are (−1,1), (1,−1), (μ,1), (1,λ), (λ,μ) in multiplicative notation. They and the four certified rows have binary rank nine. In particular e₁χ₃₄ itself has a global mod-sixteen lift after adding the integral sign class. Together with [A173](F0-5c-A33-strict-Selmer-and-modulus-sixteen.md) this proves the exact residual statement.

## Size and structure

Write F_n=H¹(L/2ⁿ), B=H²(L), r=rank K. Its coefficient sequence has kernel K/2ⁿK and quotient B[2ⁿ]. Under coefficient reduction from F₄ to F_m, the boundary image in B[2ᵐ] is 2^(4−m)B[16]; the image also contains K/2ᵐK. Under the inclusion F_m→F₄ by 2^(4−m), for 1≤m<4 the kernel has dimension five and consists of integral torsion reductions. Indeed H⁰(L/2ʲ)=2^(j−1)(L/2) for every j≥1 by CB72, and the inclusion sequence gives those five connecting classes. They are exactly the reductions of the integral torsion, either by its invariant rational description or by naturality. The image of multiplying F₄ by 2^(4−m) therefore has size 2^(mr)·|2^(4−m)B[16]|. The drops in dimensions of I₁,I₂,I₃,I₄ give the exact-order multiplicities quoted above, and r plus the number of cyclic factors of B_tors of order ≥16 equals 9−5=4. It follows that log₂|F₄|=55 and the base-two logarithms of |2F₄|, |4F₄| and |8F₄| are 20,10,4. These determine the asserted decomposition.

## What is already forced modulo thirty-two

Write S_n for the strict primal group of A173. The image of S₄→S₃ has order four by A173's duality identity, since dim W₄−dim I₄=2 and |S₃|=16. Its kernel has rank three over F₂. In fact S₄ is Z/8 ⊕ (Z/2)². To see the exponent, take generators g (order four) of S₃ and v₁,v₂ of order two, where 2g is the embedded strict 714 class, v₁ the embedded nonlifting strict 15 class, and v₂ the strict class 4χ₁₇ in primal coordinate zero. The [strict pairing certificate](F0-5c-A33-strict-pairing-certificate.md) verifies that these are generators and that the pairing on v₂ for a globally mod-eight, everywhere-mod-sixteen class is the local extreme obstruction at five. The two independent boundaries on S₃ have independent restrictions to the span of v₁,v₂. Indeed e₃χ₃₄ has value one on v₁ by A173 and naturality, since it is locally integral but fails mod eight globally. The boundary of e₁χ₁₇+e₃χ₂ has value zero on v₁, since it already lifts globally mod eight, and value one on v₂ by equation (1) at five. Thus the common kernel contains g plus a combination of v₁,v₂, an order-four element. The image of reduction is therefore cyclic of order four. A lift to S₄ has order eight, since multiplication by two is reduction followed by the injective coefficient inclusion. This gives the stated group structure.

At modulus 32, the everywhere-local residual space W₅ still has dimension eleven: the CB73/A173 conditions on W₄ already describe separate integral local liftability. As red S₅ contains 2S₄ and S₄ has three cyclic factors, (2) of A173 gives **8 ≤ dim I₅ ≤ 9**. Consequently at most one cyclic factor of the global degree-two torsion has exact order 16. The exact mod-thirty-two image is open.

**Reproduction.** Run `python3 computations/A33/check_norm_sixteen.py` from the repository root, together with the two A173 scripts. The positive checker uses exact rational arithmetic, the binary Hilbert criterion and all allowed mod-sixteen matrix residues in the defect calculation. The external inputs for Kummer coordinates, global duality and the prior mod-eight calculation are given in [CB72](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dc5482bccb8d4d33c7baf922f5de291d8227606/research/grh-comparison/50-actual-dyadic-selmer-lifting.md) and [CB73](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17a913a1ec8fa75c1d5b9a59e628b5cb522de0b2/research/grh-comparison/52-exact-global-modulus-eight.md). This is a finite-level proof. An integral lift of the first dyadic direction, its values on the prescribed rows, and the full-height comparison remain open.
