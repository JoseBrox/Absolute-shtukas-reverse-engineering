# CP069 — Exact stable lifting, coupled determinant test and factor-wise tail (CB93–94, FL22)

## CB93. Audit and incorporation of A36's exact arithmetic result

Use the actual E_(96/215), weight four, S={2,3,5,7,17,43,∞}, primal T=Sym^4 T_2 E(1), dual L=T^D, F_n=H^1(G_S,L/2^n), K=H^1(G_S,L). Notation I_n here means the residual dual image in F_1. Pin [A36/A210–211](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/2a815ce5fe19f444e02ca284b6c149ba084ec9bb), in particular the [strict 714 proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-strict-714-stable-rank.md) and [finite filtration](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-finite-filtration-and-two-zero-test.md). This is an outstanding advance by the cornerstone agent, not a result inferred merely from dimensions.

The four A175 residual norm classes modulo the five torsion residuals have radicands (1,-1190),(-34,1),(1,-714),(-510,1), and coordinates c_1,...,c_4. A210 constructs twelve literal global cocycles in the elliptic/mod-32 Kummer overgroup with quartic correlations. Four frame cases cover the actual local data, without assuming independent realizability of local frames. The main lifted strict element has order 16 at modulus 32, representing the long 714 class. Comparing its local trivializations with the lifted cochain gives the binary defect q_v=(2β−(ρ−1)x_v)/32. The compact-support pairing of q_v against the residual dual classes is the obstruction to one more strict lift. The two auxiliary global binary cocycles enforce global reciprocity constraints in the finite calculation.

The critical local condition at 5 is not a freely selectable root: use the actual Tate coordinate t∼1/(16λ) with the marked first four-division point represented by t^(1/2). Its normalized coordinate X(t^(1/2)) has leading term −4t^(1/2); hence x(A4)=λX(t^(1/2)) has leading term −1/(4t^(1/2)). Modulo 5 this unit coefficient is +1. The normalized Kummer square root of λ has leading coefficient +1 because λt≡1/16≡1. Therefore the λ-root offset is even. This condition is unchanged under inversion or odd orientation choices. The two frame cosets modulo the actual global mod-2-congruence image are represented by B_0 and B_0 diag(1,3); conjugation by the global image changes cohomology only by the corresponding frame transformation and a coboundary. This permits testing the overapproximation of frame choices, not declaring them all globally independent.

Main independently replayed the twelve literal A210 witness arrays with its own modular elimination and group traversal in [check_a210_independent.js](../../computations/CP069/check_a210_independent.js). It also evaluated the quartic characters by direct point addition on the split good reduction E_625/F_2857 (marked eight-division points (231,2726),(262,2508), fourth root of unity 896). Executed checks: 128 elliptic frame evaluations; 16,384 quartic multiplicativity identities; 32,768 vertices and 163,840 section-generator edges; all four allowed frame groups, each with local counts [128,128,128,128,128,128,8] and outcome sizes [8,8,1,8,1,8,4]. In every group the unique reciprocity-compatible obstruction mask was 3, namely c_1+c_2. The independent computation takes A210's actual Galois representation and local cup/duality identifications as inputs, not an independent construction of every preceding arithmetic result. The matched root at five was reviewed separately as above; no kernel-checked certificate or external specialist review is claimed.

Using A210's long-factor obstruction and the prior A205 obstruction c_2 at modulus 256 gives

\[
 I_6=I_7=\{c_1+c_2=0\},\qquad I_8=I_\infty=\{c_1=c_2=0\},
\]

where these descriptions are inside I_5 with torsion residuals retained. The dimensions are 35,15,11,9,9,8,8,7,7,... . The strict 714 long factor terminates at order 16; there is no order-32 or order-64 strict division on the indicated test. The stable rank of K is exactly 2. The actual primal discrete fine group is C_16⊕C_8⊕C_2², and

\[
 B=H^2(G_S,L)=C_2^{20}\oplus C_4^4\oplus C_8^2\oplus C_{32}\oplus C_{128},\qquad |B|=2^{46}.
\]

Here the identities use the coefficient and fine duality exact sequences of the pinned arithmetic calculation. By coefficient boundary naturality,
\[
 F_n\simeq C_{2^n}^2\oplus C_2^5\oplus B[2^n]
\]
as abstract groups: a cyclic boundary generator of order 2^a can be lifted already at precision a and included into precision n, giving a section of that summand. The reduction from F_(m+7) to F_m is exactly the integral image K/2^mK, for every m≥1; the 128 summand makes seven minimal. This is a finite stopping bound at each prescribed precision, not a stopping bound for deciding an exact zero in Z_2.

A211 also proves the full integral cohomology unchanged under adding any finite good-prime support: at each such prime the rational unramified coinvariants vanish and a tame-inertia class would require a Frobenius eigenvalue p, which is absent by the weight. Integral classes are unramified since L is torsion-free and inertia acts trivially. This is consistent with CB91 and applies to T as well. Every original integral three-row determinant is now identically zero at this fiber, not merely divisible by a large power of two. It remains zero after arbitrary finite good auxiliary support.

### Exact remaining scalar and new compensation bound

On the stable plane CB80/A184 gives normalized marked digits
\[
 (\eta,H',Z')\equiv4(c_4,c_4,0)\pmod8 .
\]
Thus η and H' separately have ideal 4Z_2, and Z' has image inside 8Z_2. On the torsion-free K choose y_1 with η(y_1)=4 and a primitive generator y_0 of its kernel. Write H'(y_0)=8b and Z'(y_0)=8d. The original two-zero Z-ideal is exactly 0 if b≠0 and 16d Z_2 if b=0, using the original scale v_2(Q_4)=1. This is a reduction to a single actual direction, not a computed value of b,d. In particular evaluate θ(c_3)=(H'−η)(y)/8 mod 2 on a lift to F_6 of the third residual: it is independent of the lift since the difference comes by inclusion of F_5 and H'−η vanishes mod 8 there. A nonzero value suffices to prove the zero ideal. If zero, use the exact seven-step image test for higher digits. Neither θ(c_3) nor the eventual exact zero is established here.

There is a stronger unconditional-on-rank-three consequence for CB91. Let W be the prescribed scaled span of 2η,4H',4Z', supported at two and zero at the other places in S, and ∂ its integral precision-boundary map of RA161/CB91. For any α in W annihilating the rational global dual, the exact finite stopping criterion is its vanishing pairing with F_7 modulo 128, by I_8=I_∞. Moreover

\[
 4\,\partial(\alpha)=0 .
\]

Proof: write α=2aη+4b_1H'+4cZ', with a,b_1,c∈Z_2. Evaluating at an integral class with residual c_4=1, modulo 16 forces a even. Put a=2a'; evaluation modulo 32 then forces a'+b_1 even. At every n≥4 the evaluations of the three marks are divisible by 4 (CB80 and its lower precision input); consequently the pairing with α is divisible by 16. For n≥6 the exact new hyperplane c_1+c_2=0 also forces Z'≡0 mod8, since CB80's third digit is c_1+c_2; the first two digits coincide. Therefore the α pairing is divisible by 32 on F_6 and F_7. Four times α annihilates these groups at their full precision and annihilates F_4 and F_5 by the earlier divisibility; lower levels follow by coefficient inclusion. For n≥8 subtract an integral reduction with the same residual and use the exact sequence giving the remaining class as an included class from F_(n−1); induction proves vanishing at every level. Fixed-S finite Poitou–Tate and compactness give an integral localization of 4α. Apply the integral kernel theorem CB91. Every torsion element in ∂W comes from such an annihilator by the rational kernel theorem. Hence the torsion exponent of ∂W is at most four, with no rank-three alternative. This is a bound on this compensation defect, not a computation of its precise invariant factors or the two-zero scalar.

## FL22. Exact support cost for coupled coefficients; limits of the determinant

Incorporate the supported-cone result [A212, A36](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/2a815ce5fe19f444e02ca284b6c149ba084ec9bb). In a stable coefficient category, let V_i be channels with common bottom B, and let K_i be supported scalar complexes, with genuine maps s_i:K_i→K_* to a chosen common support. Compare the derived sum of K_i⊗V_i attached along K_i⊗B to K_*⊗B with K_*⊗U, U the common-bottom pushout of the V_i. The cone of comparison is the direct sum
\[
 \bigoplus_i \operatorname{cone}(s_i)\otimes^{\mathbf L}(V_i/B),
\]
where the tensor terms are derived and exact triangles, not underived quotient substitutions, are meant. Indeed both pushouts are cofibers of the respective maps from the sum of bottom copies, and the term K_*⊗B maps by identity. Taking the cofiber of the map of cofiber sequences cancels that identical term; in each remaining summand the bottom map into the full channel leaves the displayed quotient. This gives the many-channel version of A212's two-channel formula.

In the actual scalar cusp chart of RA153–154 the corresponding length cost in A212 is k N((p−1)d−1) (dyadically kN(d−1)), or with the two marked tops retained replace k by k+2. Keep the hypotheses on the scalar supports and comparison maps of that construction. This accounts for a finite correction, not new generic cohomology on the punctured chart. It cannot be used to cancel a negative degree at zero cost. A212 additionally computes bad primes outside S for the lifted curves, obstructing an ordinary global pure identification (retain FL19's independent Frobenius test).

In FL19 the local-global complex is a homotopy pullback whose fibre over the original global complex is the sum of local RΓ(Q_p,K_{p,i}), i=0,1. Over Q_ell, K_{p,i} is dual to (T_{p,i}/B_p) with the Tate twist included. It has a trivial invariant top-dual line and other graded weights 1−k,...,−1. For a Tate cusp, the invariants are exactly that line: Frobenius weights rule out every nontrivial grade. H² vanishes by duality, since the primal quotient has positive Tate weights and no invariants. At p≠ell there is no rational ramified H¹ contribution, because Frobenius cannot act by p on the possible tame-inertia target. Unramified H¹ is the coinvariant line, canonically identified with H⁰ by Frobenius evaluation, since the other eigenvalues differ from 1. Thus the rational determinant of this local kernel has a canonical cancellation between H⁰ and H¹. At p=ell the local Euler characteristic gives dim H¹=k+1 (rank K=k), with H⁰ dimension 1. These are actual extra local degrees of freedom, not a new independent real metric on the original global evaluation image. The unramified cancellation is rational; integral lattice indices must still be paid.

Because the original marked row evaluations factor through the original K of rank two, retaining precisely those three rows on any such enlargement cannot give a nonzero three-row determinant. Including the FL19 kernel with an independently defined different row system would change the comparison problem and would require an actual mixed comparison preserving both original marks. The independently nonnegative geometric line of MW1–2 and the canonical cancellation here are useful tests but neither yields the requested arithmetic same-object bound. No claim of solving that bound.

## CB94. Refine the sieve simultaneously factor by factor

Retain exactly CB92's calibrated precursor, h_0≤8z², s, admissible residue progression modulo Q, prime exponent w∈((1−1/log H)X,X], u=2^s w, h=uh_0. Use the same two-form upper-bound sieve and candidate prime count with M=X/(Q log H). Put ρ=log log H and J=ceil(log_2 ρ). Reserve part of the sieve budget for CB92's uniform exclusion in the last J factors: multipliers 2^j t with t≤floor(c log H/2^J)2^(s−j) for max(0,s−J+1)≤j≤s.

Use another part of the same budget for every j=0,...,s, imposing the exclusion of prime forms 1+2^j w t for all

\[
 1\le t\le B_j=\left\lfloor\frac{c'\log H}{(s-j+1)^2}\right\rfloor.
\]

This is an allocation of one prime candidate search, not independent choices of w for different factors. In CB92, S(2^j t)=S(t) and Σ_(t≤B) S(t)≪B. Both lists combined have total sieve main cost O((c+c')M/log H), since the first list has total t-count O(c log H) and Σ B_j≤c'log H Σ_{r≥1}r^-2. The summed error is O(log H M^(4/5))=o(M/log H). Choose c,c'>0 sufficiently small against the fixed Siegel–Walfisz candidate count. The union of the excluded sets cannot exhaust the candidate primes. Both original calibrated residue choices work separately; no effective universal onset is asserted.

For each remaining prime p with precursor order 2^j w one has exactly p=1+2^j w t, t> B_j. In particular for fixed i=s−j, at the actual height h~H the cutoff is at least a constant times

\[
 \frac{h^{3/5}(\log h)^5}{2^i(i+1)^2}
\]
as soon as B_j≥1 and the unrounded lower bound is used with a safe constant (in fact t>B_j implies t>c'log H/(i+1)^2). This uses u=h/h_0 and h_0≤8κ²H^(2/5)/(log H)^4. At the final factor this removes the loglog loss of CB92; the original uniform CB92 range h^(3/5)(log h)^5/loglog h is retained simultaneously, with full contact mass O(h/loglog h) there. The gain is factor-wise, not that stronger uniform cutoff for all factors. A213 independently supplies a closely related allocation, with a weaker uniform cutoff; credit the overlapping mechanism.

Moreover for j≥1 the factor budget gives
\[
 d_p\log p\le\varphi(2^j w)(h_0+\log2)\le(1+\log2/h_0)2^{-i-1}h .
\]
For j=0 use 2^(-s)h instead. Here d_p denotes the actual contact of the order factor; p>w implies no extra LTE charge from the exponent. Thus a depth≥D large-prime residual is confined to the interval between the new lower cutoff and exp((1+log2/h_0)2^(-i-1)h/D) for j≥1, with the corresponding j=0 endpoint. Earlier factors and w-free orders retain their CB92 mass bounds. This narrows the actual concentrated high-depth range and keeps the positive discounted surplus. It does not bound repeated high-order contact inside those intervals, and the unrestricted prime mean remains open.
