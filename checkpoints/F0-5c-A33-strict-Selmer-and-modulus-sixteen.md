# A173. A global obstruction modulo sixteen and the strict dual lifting line

We use the CB72–74 fiber, the Legendre curve at 96/215, weight four, S = {2,3,5,7,17,43,∞}, the ordinary symmetric lattice T = Sym⁴(T₂E)(1), and its Cartier dual lattice L = (Sym⁴ T₂E)*. Write I_n for the image of global H¹(L/2ⁿ) in H¹(L/2) and W_n for the global mod-two classes admitting a separate lift modulo 2ⁿ at every place in S. Starting from CB72, we independently obtained the mod-eight calculation and the integral local conditions. These overlap [CB73](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17a913a1ec8fa75c1d5b9a59e628b5cb522de0b2/research/grh-comparison/52-exact-global-modulus-eight.md) and [CB74](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17a913a1ec8fa75c1d5b9a59e628b5cb522de0b2/research/grh-comparison/53-marked-dyadic-quotient-and-c25.md). We take their results as inputs here. The finite-level global calculation concerns unrestricted S-ramified cohomology. The strict local conditions below are on its dual obstruction.

**Result.** The ten-dimensional intersection of I₃ with the separate integral local tests drops to at most nine dimensions globally modulo sixteen. More precisely 8 ≤ dim I₄ ≤ 9. There are exactly two or three cyclic elementary divisors of exact order eight in H²(G_Q,S,L)_tors. Every global integral class has at two, modulo twice the local free lattice, image in the single residual line represented by e₁χ₂. Thus every two-row integral local evaluation determinant on global classes is even and every three-row one is divisible by four. In particular CB74's second explicit representative e₁χ₁₇+e₃χ₂ has no global mod-sixteen lift. The first representative e₁χ₃₄ passes the new necessary test. Its own lift remains unresolved. Since the five global torsion reductions are independent, the rational global rank is between 2 and 4.

## The extreme row at five

Use e_j for the marked dual monomials. Put U = ⟨−1,2,3,5,7,17,43⟩ in rational squareclasses. On I₃ each residual class has the form e₁χ_a+e₃χ_b with a,b in U. Write λ for 96/215 and μ=1−λ. For global mod-four cochains take the specified Kummer lifts e₁κ₄(a)+e₃κ₄(b). By CB73 their mod-eight obstruction in H²(L/2) is
$$
  o=(e_2+e_3)(\mu,a)+(e_1+e_2)(\lambda,b).
$$
Here ( , ) denotes the cup product computed by Hilbert symbols. The ordinary first connecting map δ of CB72 sends coordinates z_j to (−1,z_j) in even rows and (μ,z_{j−1})+(λ,z_{j+1}) in odd rows. For an actual lift y modulo eight, its mod-four reduction therefore agrees, up to a coboundary, with the specified lift plus 2z, where δz=o. Conversely the equation characterizes availability of such a lift. All choices of z have the same extreme coordinate z₀ since ker δ has zero coordinate zero. Subtract a lifted coboundary so the cochain reduction agrees with this description.

For a Galois element g write (α,γ) for the first column of its inverse elliptic matrix. Then α is odd and γ/2 modulo two is χ_λ(g), by CB72. The extreme dual row is the coefficient vector of (αP+γQ)⁴. Modulo 16 it is
$$
 (1,8\chi_\lambda,8\chi_\lambda,0,0).
$$
In particular y₀ is a global additive character with values in 2Z/8. The character y₀/2 with values in Z/4 reduces to χ_{z₀}. In the obstruction to lifting y modulo sixteen, the extreme component consists of the ordinary scalar boundary for lifting y₀/2 to Z/8 and the cup (λ,a). Indeed the middle coordinate y₂ is even and contributes zero, and choosing an even lift of y₀ identifies its scalar boundary with the stated one. At five the scalar boundary has invariant v₅(z₀) modulo two. For trivial coefficients the unramified character always lifts and on tame inertia a value t is subject to (5−1)t=0. Lifting a Z/4 inertia value to Z/8 is possible exactly when t is even. The local H² with coefficients F₂ has dimension one. Consequently
$$
                   v_5(z_0)+(\lambda,a)_5=0                         \tag{1}
$$
is necessary for any global mod-sixteen lift of the *residual* class. It is independent of every lift. This uses the global equation fixing z₀. Separate local lifting allows a different correction at each place.

Apply (1) to the ten CB74 candidates. For the dyadic squareclass of b write b=(−1)^s2^v5^f modulo squares. On this space the left side of (1) is precisely v+f modulo two. The finite certificate solves δz=o by binary elimination and checks the equality on all 1,024 members. It also checks the endpoint row for all possible odd α and even γ modulo sixteen. Of these 1,024 classes, 512 satisfy (1). For (a,b)=(17,2) and (2,2), the two summands in (1) are 0 and 1; for (34,1) both are zero. CB74 identifies the four localized torsion directions with −1 and 10 in each odd coordinate. Modulo these, v+f is exactly the coordinate of the second dyadic free direction. All nine remaining dimensions have local free image on the first line. This proves the integral determinant divisibilities by Smith reduction over Z₂, including for the three prescribed rows when those rows are integrally scaled. It gives no exact value of their determinant or optimized defect.

## Strict dual groups give the lower bound

Let S_n be the kernel of H¹(G_Q,S,T/2ⁿ) → ⊕_{v∈S}H¹(Q_v,T/2ⁿ). Let S₀=0. Finite Poitou–Tate duality and the coefficient exact sequences give
$$
 (W_n/I_n)^\vee \simeq S_{n-1}/\operatorname{red} S_n.               \tag{2}
$$
Indeed the boundary from H¹(L/2) for 0→L/2ⁿ⁻¹→L/2ⁿ→L/2→0 identifies the quotient on the left before dualizing with the kernel of the map of strict degree-two groups at exponents n−1 to n. Dualize by functoriality. The real local positive-degree groups agree with modified Tate groups. [Milne, Arithmetic Duality Theorems, I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf)

The inclusions S_n→S_{n+1} induced by doubling coefficients are injective. Any kernel element would be the boundary of a global invariant mod two. Local triviality at two implies that this invariant lifts locally to an invariant mod 2ⁿ⁺¹. CB72 showed that no nonzero primal invariant mod two lifts even to mod four at this place. Consequently S_n[2] equals the kernel of reduction S_n→S_{n−1}. In particular S₁=0 by the signs and S-valuations of squareclasses.

Write D_m(v) for the image of H⁰(T/2ᵐ)→H¹(T/2) locally, using denominator 2ᵐ; similarly define D_m globally. By exactness the kernel of S_{m+1}→S_m is the space of tuples of five S-unit squareclasses whose localizations belong to every D_m(v), modulo the global D_m. The global D_m has dimension five for every m. All global invariants in T/2ᵐ come from the exponent-two invariants since this is already true at two. At two the same five first boundaries suffice for every m. At infinity D_m consists of the three even coordinate lines. Complex conjugation has integral eigensplitting since it acts trivially mod two; its eigenlines on the elliptic module reduce to the marked lines by its derivative diag(1,0).

At an odd bad p choose a Tate basis (P,Q), Q cyclotomic. On the elliptic module up to quadratic twist the normalized tame generator translates P by 2Q and Frobenius fixes P and sends Q to pQ. Indeed v_p(q)=2, the Frobenius shear is even by full rational two-torsion, and it can be removed by tame inertia. The twist cancels from the coefficient. For the primal lattice the two matrices of g−1 have diagonal p^{j+1}−1 on Frobenius and entries binom(4−j,i−j)2^{i−j} for i>j on inertia. Compute D_m(v) by taking all integral vectors x modulo 2ᵐ with both products divisible by 2ᵐ and reducing their quotients mod two. Mod-two conversion back to the marked basis uses Q=(0,1) at 3, Q=(1,0) at 7,17, Q=(1,1) at 5,43. To use the standard Frobenius fixing √p, add its shear parity times the inertia value. That parity is the lower-left coefficient of CB72's mod-four elliptic derivative in the adapted basis. A splitting twist adds a scalar and does not change it. The program checks this conversion against the independent global first derivative at all five places. [Tate matrices, Mieda §2.1.1](https://www.ms.u-tokyo.ac.jp/~mieda/pdf/p-adic-uniformization.pdf)

The exact auxiliary and joint binary ranks for the system with 35 global variables and local boundary variables are (27,55), (31,58), (32,59), (33,59) for m=1,2,3,4. The kernel dimensions after quotienting global boundaries are thus 2,3,3,4, with the last value stable. For stability each odd D₄ already has dimension five, the rank of the rational principal coboundaries. Their reductions lie in the reduction of the saturated rank-five lattice in the space of pairs. These D_m increase with m.

We get S₂=(Z/2)². CB73's local tame restrictions give dim W₃=12, dim I₃=11 and dim W₄=11. More explicitly the local restrictions at level eight on I₂ eliminate the fourth coordinate and impose l₅(ab)=l₁₇(a)=0; the additional local restriction at sixteen is l₁₇(b)=0. All displayed local conditions are sufficient locally by the tame matrices, CB72 at two, and the real eigensplitting. Thus red S₃ has dimension one by (2). Its kernel has dimension three, and coefficient inclusion is injective, so S₃ is Z/4 ⊕ (Z/2)². Since red S₄ contains 2S₃, its cokernel in S₃ has dimension at most three. Hence dim I₄ ≥ 11−3=8. CB72's boundary formula implies that dim I₃−dim I₄ counts the exact-order-eight elementary divisors.

## Which strict class lifts

Represent the two generators of S₂ by twice the residual primal vectors w=(1,1,714,1,1) and w'=(1,1,15,1,15) in multiplicative squareclass notation, with 1 the zero character. The program checks local triviality and global independence modulo D₁. For c=e₃χ₃₄, CB73 proves separate integral liftability and failure of a global lift modulo eight. Its specified quartic Kummer lift has secondary obstruction o=(e₁+e₂)(λ,34) in H²(L/2). Its image under inclusion into H²(L/4) is the nonzero strict obstruction δ_{8→2}c. To pair with 2w, choose at each place a degree-zero nullhomotopy t_v reducing to a vector with first primal boundary w_v. In compactly supported cochains 2w is represented by (2w,{t_v}); reduction mod two gives (0,{t_v mod 2}). The local summand of the compact-support pairing is consequently the dot product of t_v mod two with o_v. Naturality of Poitou–Tate identifies the annihilator of this single nonzero obstruction with red S₃. The only nonzero Hilbert bits (λ,34) occur at 2 and 43. The local contributions are (1,1) for w and (1,0) for w'. The checker exhausts all choices of mod-two nullhomotopy. Thus precisely the line spanned by 2w lifts strictly from modulus four to eight.

## Reproduction and remaining question

Run from the root:

```sh
python3 computations/A33/check_strict_selmer.py
python3 computations/A33/check_sixteen.py
```

Both use only the Python standard library. The second program reconstructs the quartic global obstruction by local Hilbert symbols and checks every squareclass pair. The first enumerates integral invariant vectors over the small residue rings and verifies the strict groups; its implementation and a separate Smith elimination agreed on all four ranks. In strict dual terms the remaining task is to determine whether red S₄ has codimension two or three in S₃. The two remaining possibilities give dim I₄=9 and 8, respectively. Neither bound identifies the global integral image on the marked rows.
