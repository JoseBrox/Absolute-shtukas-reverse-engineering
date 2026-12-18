# Coherent integral Witt domains on actual mixed rows

**F0.7a/F0.7b. Scope.** On each finite-stage integral row of the [shared bit atlas](common-bit-atlas.md), a natural finite-index modification makes the normalized backwards Witt operations genuinely integral and coherent. Primitive marks restrict strictly; the correction has an exact all-prime index and an independently given real norm. A counterexample then shows why this modification is not an ordinary Hopf tensor construction on separately modified factors. More generally, the largest ordinary sub-Hopf algebra stable under these normalized operations is the ghost algebra. This loses explicit fixed-depth Witt data. None of these assertions identifies all mixed-frame diagrams, supplies the full placed tensor allowance, or transfers a theorem from another theory.

## 1. One normalized operation

Use the covariant integral Hopf algebra `Γ(L)` of [Chapter 65](../../manuscript/65-witt-frobenius.md) on a free lattice `L`. In any integral basis `e_i`, it is polynomial on `h_j(e_i)`, of weight `j`. Let `P_j(x)` be the primitive ghost of weight `j`. Over the rationals the ghosts freely generate. Write `[a]H=H^a`, and let `A_m,V_m^*` denote Adams and Verschiebung on the coordinate algebra, so `V_m^* A_m=[m]`. We use full weights unless the cutoff `T_{d,s}=(Γ/I^{s+1})_d` is specified; all these operators preserve the augmentation filtration.

Let `F_d` denote either choice with one fixed cutoff when truncated. Define `ρ_m=[1/m]V_m^*` rationally, giving weight `md→d` and killing weights not divisible by `m`. It is the backwards retraction of `A_m`: it sends `P_{mj}(x)→P_j(x)`, and all other positive-weight generators to zero. Thus it is forced among rational graded algebra retractions with this typing. Its maximal integral input lattice in weight `md` is
```text
M_{m,d}(L) = (V_m^*)^{-1}([m] F_d(L))
           = A_m F_d(L) ⊕ ker(V_m^*: F_{md}(L)→F_d(L)).
```
To see the canonical decomposition, subtract `A_m ρ_m(x)` from an element in the domain. The intersection of the two summands is zero because `[m]` is injective, as its rational ghost eigenvalues are `m^length`. The surjectivity of `V_m^*` follows by lifting each `h_j(e_i)` to `h_{mj}(e_i)` and preserving the length cutoff on monomials. In particular the defect is
```text
F_{md}(L)/M_{m,d}(L) ≅ F_d(L)/[m]F_d(L) = C_{m,d}(L).
```
If `b=rk L`, let `τ(b,e)` be the sum of lengths of ghost monomials of weight `e`, using the chosen functor's cutoff. The index valuation at `p` is exactly `v_p(m)τ(b,d)` by the ghost determinant. No claim is made about individual Smith entries from that rational determinant.

**Actual marks and placements.** Apply the functor to the actual free carrier `L` of a row map, including the direct sum of its coefficient slots or the lattice in the saturation of its image, *after* the row is placed. This does not identify applying `Γ` to the assembled carrier with applying it independently to each tensor slot. The construction is natural in every integral linear coefficient map, so every finite diagram of original row maps commutes. For a primitive marked lattice `U⊂L`, each `F_e(U)⊂F_e(L)` is primitive by an integral adapted basis. Since `[m]` is an isomorphism rationally and preserves `F_d(U)_Q`, it satisfies
```text
[m]F_d(L) ∩ F_d(U) = [m] F_d(U).
```
Thus `M_{m,d}(U)=F_{md}(U)∩M_{m,d}(L)`; the same inverse-image equality holds for every composition of backwards maps. This applies to both frames on the actual common lattice, not just to numerical rank functions. It also shows that the map on `C_{m,d}(U)` induced by a primitive mark inclusion is injective.

**Real norm.** Equip the carrier with one positive definite coefficient metric and use the ghost metric of Chapter 65 at `q=1`. In real orthonormal label coordinates `V_m^*=A_m^†`: the squared norm on a ghost monomial grows by `m^length` when each mode is reindexed by `m`. Thus `ρ_m` is the Moore–Penrose inverse of `A_m`, with operator norm `m^{-1/2}` in positive weight on a nonzero carrier. The same result holds for the quotient metric on the truncated weights, since the ghost monomials of different lengths are orthogonal. Inclusions of the new lattices use the inherited metric; the finite index adds a covolume cost but no extra operator norm. This is a bound on these unary maps, not an independent mixed-row entropy allowance.

## 2. A coherent domain and the price of separating factors

One-step maximal domains alone do not force all intermediate outputs to be integral. For a genuinely coherent tower set
```text
F_d^∘(L) = {x∈F_d(L) : ρ_n(x)∈F_{d/n}(L) for every divisor n of d}.
```
It is the largest possible system of sublattices on which all `ρ_n` take values integrally in the tower. The maps `ρ_m` preserve it by composition `ρ_kρ_m=ρ_{km}`. The maps `A_k` preserve it by
```text
ρ_n A_k = A_{k/g} ρ_{n/g},   g=gcd(n,k),
```
verified on each ghost: `n | kj` exactly when `n/g | j`. If `n|kd` then `n/g|d`. In full weights these domains form a graded ring, since each `ρ_n` is a rational algebra map and kills a homogeneous component whose weight is not divisible by `n`. Put `F_0^∘=Z`. They restrict strictly to each primitive mark by §1.

At `p` only the `p`-power divisor tests are necessary: `ρ_a` is integral over `Z_(p)` for `p∤a` by the binomial coefficients of `(1+z)^{1/a}`, and `ρ_{a p^j}=ρ_aρ_{p^j}`. When `p|d`, the local coherent domain is precisely the inverse image under `V_p^*` of `[p]` times the local coherent domain in weight `d/p`. The surjectivity in §1 and the determinant of `[p]` therefore give
```text
v_p [F_d(L):F_d^∘(L)] = Σ_{j=1}^{v_p(d)} τ(b,d/p^j).
```
In any fixed weight this is a finite integral index, not an interchange of local and global limits. For example `h_3^2` is in the one-step domain of `ρ_6` (it maps to zero), but `ρ_3(h_3^2)=h_1^2/9`, so it is not in the coherent domain of weight six. This discrepancy can occur even for coprime steps.

The diagonal on `L` induces the coproduct into the **joint** modification `Γ^∘(L⊕L)`, by naturality. The ordinary tensor of the separate modifications does not suffice. In weight two on one label, the domain is generated by `2h_2,h_1^2`; in weight three it contains `h_1h_2`. The `(1,2)` term of its coproduct is `h_1⊗(h_2+h_1^2)`, which is outside `Γ_1^∘⊗Γ_2^∘` even though it lies in the joint domain. The two weights have gcd one and impose no joint divisor test.

Here is the exact tensor budget, on full Hopf multidegrees (or with separate cutoffs on the individual slots). For positive weights `d_i`, let `R_i(e)=rk F_e(L_i)` and `τ_i(e)=τ(rk L_i,e)`. In multidegree `(d_i)` of `Γ(⊕_i L_i)`, the joint condition tests the divisors of `gcd_i d_i`; otherwise at least one factor is killed by `ρ_m`. The index valuation of its joint lattice at `p` is
```text
Σ_{j=1}^{min_i v_p(d_i)} Σ_i τ_i(d_i/p^j) ∏_{h≠i} R_h(d_h/p^j).
```
Use the same recursion as above with the surjection `⊗_i V_p^*` and the determinant of `⊗_i [p]` on the lowered multidegree. The ordinary tensor of separate coherent domains is contained in this joint domain. Its ambient index valuation is
```text
Σ_i (∏_{h≠i} R_h(d_h)) Σ_{j=1}^{v_p(d_i)} τ_i(d_i/p^j).
```
Subtract the first valuation from the second for the exact excess index of the separating inclusion, at every prime. This is the cost of a jointly typed repair using the existing assembled coefficient carrier; no assertion is made for tensoring total-length truncated groups as if each slot had its own cutoff.

## 3. The largest ordinary Hopf repair is precisely the ghost lattice

**Theorem.** The largest graded integral sub-Hopf algebra of `Γ(L)` stable under all the normalized maps `ρ_p` at prime indices is the integer polynomial algebra `G(L)=Z[P_j(e_i)]`. This description is independent of basis, since `P_j:L→Γ_j(L)` is integral linear. If the sub-Hopf algebra retains all original weight-one labels and the forward `A_j`, it must equal `G(L)`.

**Proof.** The ghost algebra is stable because the ghosts are primitive and `ρ_p` either reindexes them or sends them to zero. Conversely, induct on weight, and fix a prime `p`. Write an element of the putative Hopf subalgebra in weight `d` in the rational ghost monomial basis. In its coproduct each proper nontrivial split of the exponent vector yields the original coefficient times the corresponding product of binomial coefficients. Distinct original monomials cannot contribute to the same two exponent vectors. Both tensor weights are lower, so each of these resulting coefficients is `p`-integral by induction.

If a nonprimitive monomial involves distinct ghost variables then use a split separating their full powers, with binomial coefficient one. For a pure power of exponent `r>1`, the gcd of the proper binomial coefficients has `p`-valuation zero unless `r=p^a`, when it has valuation one. Indeed if `r=p^a u` with `u>1` prime to `p`, the coefficient at `p^a` in `(1+z)^r\bmod p` is the nonzero residue of `u`; for `r=p^a`, use `binom(p^a,p^{a−1})=p binom(p^a−1,p^{a−1}−1)` and the latter factor is a unit by reduction of `(1+z)^{p^a−1}`. Hence the only possible nonprimitive denominator at `p` is one factor of `p` on `P_j(e_i)^{p^a}`.

When `p|d`, apply `ρ_p` and the induction hypothesis. Its map on the surviving monomials is injective on their set of exponent vectors, since mode reindexing is injective there. Thus primitive coefficients and exceptional pure-power coefficients with `p|j` are `p`-integral. The remaining possible denominators have `a=v_p(d)`, `j=d/p^a`, and `P_j(e_i)^{p^a}≡P_d(e_i) mod p` by the alphabet formula for ghosts. Distinct labels give independent `P_d(e_i)` modulo `p` (the coefficient of `h_1(e_i)^d` is a unit and their supports are on separate labels). Multiply the element by `p` after removing its integral part to see that each remaining numerator is divisible by `p`. When `p∤d`, there are no exceptional powers, and the same independence forces the primitive coefficients to be `p`-integral as well, clearing their common denominator first if necessary. This proves the induction at every prime. Finally, preservation of all weight-one labels and `A_j` includes `A_jh_1(e_i)=P_j(e_i)`, which generates the entire ghost algebra. ∎

**What failing the Hopf test loses.** On weight two for one label, the genuine placed coefficient map `2` is represented by
`[[2,0],[1,4]]` in `(h_2,h_1^2)` and has Smith list `(1,8)`. On the ghost lattice its Smith list is `(2,4)`. The total log index agrees, but the rank modulo two falls from one to zero. More generally, put any placed map in local Smith form, with finite exponents `a_i≥0` and zero directions omitted. Modulo `p`, its true Witt map sends `h_j(e_i)` to zero unless `p^{a_i}|j`, otherwise to `h_{j/p^{a_i}}(e_i)^{p^{a_i}}`, after unit factors have been removed by integral basis changes. This is the identity `H^{p^a}(z)≡H(z^{p^a})` with coefficients raised to `p^a`. Distinct surviving monomials have distinct images. In cutoff `T_{d,s}`, count the rank by
```text
Σ_{ℓ≤s} [z^d t^ℓ] ∏_i ∏_{j≥1}(1−z^{p^{a_i}j} t^{p^{a_i}})^(−1).
```
The output cutoff implies the input cutoff. The ghost version keeps only factors with `a_i=0`. The weight-two discrepancy is therefore a genuine local defect, not a different presentation of the same filtered spectrum. The theorem does not exclude derived, joint-carrier, semilinear, or otherwise differently typed comparisons.

## 4. A fixed-depth obstruction on genuinely mixed marked rows

For primitive `U,V⊂L`, write `F=F_d`, `Z=F(U)+F(V)`, `Q=Z^{sat}/Z` in the ambient `F(L)`. With `C(W)=F(W)/[m]F(W)`, define the intersection in `C(L)`. Then
```text
(C(U) ∩ C(V))/C(U∩V) ≅ ker([m]:Q→Q).
```
Indeed `F(U)∩F(V)=F(U∩V)`: over the rationals take a basis adapted to both subspaces by extending one for the intersection, then observe that the integral images of primitive inclusions are saturated. Taking cokernels of `[m]` in the resulting short exact sum sequence gives `0→C(U∩V)→C(U)⊕C(V)→Z/[m]Z→0`. The kernel of the last quotient's map to `C(L)` is `([m]Z^{sat}∩Z)/[m]Z`, identified with the asserted kernel by injectivity of `[m]`. The use of saturation rather than reduction before taking the intersection is essential.

For a concrete mixed test, use the diagonal scalar-replacement cuts at zero of `C(1,2)` and `C(1,3)` in the two respective coordinate charts on the integral atlas. They have scores `b_1+b_2/2+Z_{12}` and `b_1+b_3/2+Z_{13}`. Their common coordinate support has positive limiting density, by the nondegenerate joint normal limit. Put the first cut in row `e`, and the second in row `e+Nf` for an integer `N≥1`. Split the coefficient carrier into physical groups with basis `(e_i,f_i)`. A multidegree block can contribute to `Q` only if all groups in its support belong to both marks; otherwise at most one primitive sublattice occurs. Denote the rank of the common coordinate support by `b`.

In `T_{d,s}` any block using exactly `s` such groups has one factor per group. If the weights are `j_i`, the two marked lines are generated by `⊗ h_{j_i}(e_i)` and `⊗(h_{j_i}(e_i)+N h_{j_i}(f_i))`. The sum has saturation defect `Z/N` since the coefficients off the first line are divisible by `N` and some are exactly `N`. The operator `[m]` here acts by `m^s`. The common defect therefore has `Z/gcd(N,m^s)` for each of `binom(b,s) binom(d−1,s−1)` leading blocks. The blocks with fewer groups are bounded by `O_{d,s,N,m}(b^{s−1})` in total log order since their types are fixed and finite. Dividing the total log order by `b^s` yields `binom(d−1,s−1) log gcd(N,m^s)/s!` with no prime-tail interchange.

For `m=N=d=s=2`, the exact excess is `(Z/2)^binom(b,2) ⊕ (Z/4)^b`. For a repeated-label block, modulo the first marked lattice, the two generators in coordinates `(c,h_2(f),h_1(f)^2)`, `c=h_1(e)h_1(f)`, are `(2,2,1),(4,0,4)`. The first invariant factor is one, the gcd of the two-row minors is four, and `c+h_1(f)^2` gives a generator of order four. It is killed by `[2]`, since `[2]` multiplies this generator by four. Thus this failure arises on the actual chosen marks of two different charts even though they share one ambient integral geometry. No such total-order transfer is asserted if the diagonal substitutes are replaced by arbitrary rank-equivalent cuts.

**Controls.** Run `python computations/check_witt_coherent_domains.py` with SymPy 1.14.0. The checker directly builds rational backwards maps and independently evaluates the integral-domain indices via HNF, and checks mixed-row excess intersections by HNF of the actual weight-two lattices. These are finite arithmetic controls, not a Lean verification.

## 5. Source check: Beal's first-order slot is a different operation

This compares to the paper's local operation, not to the formal proof. See OpenAI, *Beal's conjecture and primes of order three*, pinned at `d8a83e95f2784780115951f4e26343f0de305676`: [local tests and order profiles](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1120-L1148), [local lifts and first-order readings](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1420-L1515), and the [scope note for the distinct Lean proof](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md). In that paper a fixed column over a localized `A_inf=W(O_{C_p^♭})` is read at several evaluations `θ_k=θφ^k`. Write `ξ=p−⟨p⟩`, `ξ_k=φ^{−k}ξ`, where brackets are Teichmüller lifts of compatible roots. The zeroth reading uses `θ_k`; the first-order one uses `θ_k(F/ξ_k)` on the kernel of the zeroth reading in `A_inf[1/p]/ξ_k²`. The other preceding kernel conditions also apply to the same column. For algebraic `t`, the paper's `∂t` compares the characteristic-zero algebraic lift with its bracket at slot zero. In particular `∂p=1` comes from the exact difference `p−⟨p⟩=ξ`. None of these is a weight reindexing or an ordinary mod-`p` Witt coordinate.

There is an **exact residue shadow** from the canonical p-derivation `δ=(φ(x)−x^p)/p` on the paper's `A_inf`. For an integral kernel element `x=ξ_k y`, with `y∈A_inf`, direct evaluation gives
```text
θ_k δ(x) = (1−p^(p−1)) θ_{k+1}(y),
θ_k δ(x) mod p = (θ_k(x/ξ_k) mod p)^p.
```
For the first identity, `θ_k(x)=0` and `θ_kφ(ξ_k)=θφ(ξ)=p−p^p`. For the second, `φ(y)≡y^p mod p` and the scalar factor is 1 modulo p. Thus the reduced value factors through the integral conormal class and is precisely Frobenius-semilinear there. This is reduction in the nonreduced ring `O_{C_p}/p`, whose Frobenius is not an automorphism; for example the nonzero class of a p-th root of p has zero (p)-th power. After further reduction to the residue field `O_{C_p}/𝔪_{C_p}`, the Frobenius there is an automorphism, but only the residue has been kept. Neither operation recovers the characteristic-zero pivot valuations, simultaneous kernel conditions, or stable rank by itself.

The exact evaluation `θ_kδ` does **not** factor through the first conormal quotient: `x=ξ_k²` has zero first-order slot, whereas `θ_kδ(x)=p(1−p^(p−1))²≠0`. On scalars, `δ(p)=1−p^(p−1)`, not `∂p=1`. Rescaling by this unit still fails: compatible brackets give `∂(p²)=2p` by the square-zero product expansion, while `δ(p²)/δ(p)=p(1+p^(p−1))`. Moreover the paper's [example of a square root of p for odd p](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1555-L1573) has `v(∂s)=-1/2` for integral `s`. This is an essential type/valuation distinction, not a change of notation. The coherent domains above preserve integral labelled maps and solve their own normalized inverse problem. They have no untilt quotient, bracket-versus-algebraic lift or localized sequential slot evaluations, and therefore are not a comparison to the full Beal construction.
