# Stable mixed-prime Kummer coupling, including algebraic denominators

This continues the [mixed-prime orbit calculation](glazer-kummer-mixed-prime-orbits.md). It compares Glazer's actual shared Galois orbit, not a surrogate product of primewise extremizers. The source is the pinned *Primitive Recursive Schanuel*, v1.0.0, commit [f85acaa](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L1890-L1975), whose dyadic comparison establishes the subpower translation-index and finite polynomial-evaluation bound in its setting. The results below concern a different, explicit rational-function subfamily over multiquadratic constants. They do not establish the source's common measurements, Proposition U, correction theorem, or Schanuel; no new claim about a proof system is made.

## 1. Relative conductor code

Let E/Q be a finite multiquadratic extension, including E=Q. Put F=E(T_1,...,T_r). The augmented generators g_i are distinct positive rational primes and pairwise nonassociate nonconstant irreducible polynomials over E. The observed functions are W_j=∏g_i^(A_ij) with A an integer b×s matrix. In particular irreducible polynomials with non-rational algebraic coefficients and negative powers are allowed. Choose compatible radical roots through divisibility, positive for rational primes, and define the W_j-roots by taking their same products. For N≥2 write K_N=Q(μ_N). For a prime subset vector c over F₂, extended by zero on polynomial directions, put q_c=∏ℓ_i^(c_i). Denote the absolute quadratic character of Q(√q_c) by δ_c. Its conductor is the positive fundamental discriminant
\[
 \Delta(c)=
 \begin{cases}
 q_c, &q_c\equiv1\pmod4,\\
 4q_c, &q_c\equiv2,3\pmod4,
 \end{cases}\qquad \Delta(0)=1.
\tag{1}
\]
For arbitrary signed squareclasses in E use the absolute value of the fundamental discriminant. Let \(\mathcal E\) be the finite group of quadratic characters with fields in E, including the trivial character, and let \(\mathcal X_N\) denote the quadratic characters of conductor dividing N.

For an even N the exact **relative code** is
\[
 C_{E,N}=\{c:\delta_c\in\mathcal E\mathcal X_N\}.
\tag{2}
\]
A cyclotomic character χ_N∈(Z/N)^× is allowed precisely when it fixes E∩K_N. For an allowed χ_N and c in (2) write δ_c=ε_c ψ_c with ε_c∈\(\mathcal E\), ψ_c∈\(\mathcal X_N\). Define s_c(χ_N) by ψ_c(χ_N)=(-1)^(s_c). This is independent of the chosen decomposition: the ratio of two ψ_c belongs to \(\mathcal E\cap\mathcal X_N\), hence is trivial on this allowed group. The **exact augmented phase fibre** over χ_N consists of
\[
 u\in(\mathbf Z/N)^b,\qquad
       c\cdot u = s_c(\chi_N)\pmod2
       \quad(c\in C_{E,N}).
\tag{3}
\]
For odd N the same allowed cyclotomic range holds but there is no translation constraint. The exact W-fibre is the image uA.

**Proof.** In the finite abelian cyclotomic field containing E and K_N, the character group for the compositum is the product of the two character groups, by finite annihilator duality. Since E is multiquadratic, a factor of an order-2 character after removing an E-character is still order two. Thus √q_c∈E K_N exactly when (2) holds. The characterization of \(\mathcal X_N\) follows from the elementary cyclotomic characters: one Legendre character with field Q(√p*) for each odd p|N, the character of i for 4|N, and that of √2 for 8|N. Here p*=(-1)^((p−1)/2)p; the finite quadratic Gauss sum gives that squareclass and the Legendre action. Multiplying those character generators gives (1) and exactly the divisibility criterion; in particular the odd support of a squarefree q cannot be erased in the rational case. This description also gives the character conductors for the signed squareclasses of E.

Over E K_N(T), distinct irreducible polynomial factors from E[T] stay disjoint and squarefree, by taking norms of any common factor and using separability and a partial derivative. The polynomial exponents of an Nth power must therefore be divisible by N. After division, an Nth root of a positive rational constant in E K_N has all conjugates real, since E K_N/Q is abelian; for odd N there is only one such root, and for even N at most two. If its degree is two, its square is rational. Hence for even N the annihilator of the augmented translation subgroup over E K_N(T) consists precisely of exponent vectors (N/2)c modulo N with c in (2). Conversely each such vector is an Nth power because √q_c∈E K_N. Finite double annihilation identifies the homogeneous constraints. Restriction of the splitting-field Galois group onto Gal(E K_N/E) is onto; the latter identifies with the allowed cyclotomic group. Using the positive choices of rational radical roots, applying any lift to √q_c gives (3). The fibre is a coset of the kernel, so these are its only constraints. Restriction to the W-field is again onto. ∎

## 2. Stabilization and restriction are distinct

Take an integer global Smith form A=U D V and let e_i=v_2(d_i) for nonzero Smith factors. For k≥0 put
\[
 V_k=\operatorname{span}_{\mathbf F_2}\{\,\mathbf e_i:e_i<k\,\},
 \qquad
 \mathcal C_{E,N,k}=C_{E,N}\cap U V_k .
\tag{4}
\]
The uppercase U is the left unimodular Smith factor; phase rows are transformed by w=uU, so a code column c becomes U^(-1)c. The parity of w_i is determined by the projected observed phase at precision 2^k exactly on the shown axes. If e_i≥k or the axis is inactive, its entire 2-primary parity choice is erased. Eliminating these erased parities in (3) is exact: a restriction survives precisely when the corresponding linear combination of code rows vanishes on the erased axes. Thus (4), not all of C_{E,N}, is the constrained code on the observed fibre. Relative to the unrestricted image, its index is 2^dim(\(\mathcal C_{E,N,k}\)), for each allowed χ_N and k=v_2(N). The description is intrinsic: U V_∞ is reduction modulo 2 of the saturated 2-adic column lattice of A. At finite k the axes and equation criterion follow directly by solving w_i d_i modulo 2^k. Odd-primary translation coordinates have no additional constraint.

For N|M choose the same compatible roots. The splitting fields form nested Galois extensions; restriction of the full finite orbit at M to that at N is onto, including after passing to the W-subfields. If one **fixes** an allowed χ_M and only then reduces translations modulo N, the exact small-depth projected code is instead
\[
       C_{E,M}\cap U V_{v_2(N)} .
\tag{5}
\]
This need not be the smaller code from (4). To see (5) without compactness, fix the low phase coordinates and solve at high modulus: each visible low axis determines its parity, each erased one has both lifts, and each odd component lifts by the row image. The only linear restrictions are those from eliminating the erased parity directions. In particular the image of this one fixed high fibre has relative index
\[
 2^{\dim(C_{E,M}\cap U V_{v_2(N)})
       -\dim(C_{E,N}\cap U V_{v_2(N)})}
\]
in the full low fibre at χ_N. If one forgets instead of fixing the finer cyclotomic choice, surjectivity is restored. This is the distinction between weakening the observation and testing an extension at a prescribed character. If the lower alphabet is also replaced by any integral monomial image W' of W, use the Smith axes for the new matrix A'; the same restriction statement follows by projecting the augmented phase directly to uA'. Forgetful restriction remains onto the lower W'-orbit. Fixing additional upper translation values, rather than only the upper cyclotomic character, is a different conditioning problem.

For any set S of primes, form the inverse limit over the moduli supported in S, using all exponents. The coherent roots can be chosen along a countable cofinal divisibility sequence. The union of the splitting fields is Galois and its Galois group is exactly the inverse limit of the finite groups: a compatible family defines an automorphism of the union, and restriction recovers the family. This establishes the claimed shared, not independent, limit. Put \(\mathcal X_S=\bigcup_{N\text{ supported in }S}\mathcal X_N\). If 2∈S, the stable augmented code is
\[
 C_{E,S}=\{c:\delta_c\in\mathcal E\mathcal X_S\}.
\tag{6}
\]
The same sign pairing is read on the relative compatible cyclotomic character. If 2∉S there is no translation code. In the inverse limit of W-observations retain exactly C_{E,S}∩U V_∞. Formula (5) describes its projection to any smaller residue depth when the larger χ is retained. One may also obtain the limit directly from (3): all code characters have finite conductor, and the finitely many dyadic parity equations are the only conditions on the product of the closed p-adic image lattices. The translation equations admit lifts by the same finite binary elimination; there is no independently chosen local Galois element.

The stabilization has an explicit finite stage for both resources. Every active Smith direction is visible once k>max e_i (there are no such directions in rank zero). For each visible target code basis choose a relative representative character supported in S; its conductor appears by a finite level. Thereafter no new constraint can appear on those observations. This does not bound the exponents needed to encode arbitrary translations; it bounds the stages needed for the **coupling relations**. The same assertions hold on enlarging the finite prime set. In particular the dyadic part sees exactly the prime support of the character code after projection, not a rule that every global coupling must show up at each local frame.

## 3. Minimal conductor of a comparison

Fix a test modulus L and a target subspace D₀ of visible code columns, so its 2-depth is already sufficient for these directions. In the rational case, all D₀ constraints are present exactly when the new modulus, a multiple of L, is divisible by all Δ(c) for c∈D₀. It suffices to test any binary basis because character multiplication does not increase the least common multiple of the conductors. Thus the unique least suitable modulus is \(\operatorname{lcm}(L,\Delta(c_1),...,\Delta(c_j))\). For a single relation this is sharp even if the dyadic output phases alone are already known: if its conductor does not divide the modulus, its character is not determined by that cyclotomic observation. Equivalently the associated visible phase bit has both values over each fixed allowed χ_N: in the binary elimination a visible linear functional outside the code is nonzero on the homogeneous fibre and hence takes both bits. For a larger fixed character, this is the exact information consumed by restriction (5); fewer observations still allow some extension but not every independently fixed extension.

For multiquadratic E, choose for each basis c_i any representative ψ_i of the coset δ_(c_i)\(\mathcal E\). A modulus is suitable iff it is a multiple of one of the finitely many lcm values \(\operatorname{lcm}(L,\mathrm{cond}(\psi_1),...,\mathrm{cond}(\psi_j))\). The proof is (2), sufficiency on a basis, and the observation that equivalent representatives have the same sign on allowed characters. Keeping the divisibility-minimal lcm values gives the exact list of minimal supports and levels. There need not be one least value, unlike the rational case. These statements concern observations through cyclotomic congruence coordinates; providing the actual quadratic sign directly is an alternative observation.

## 4. Two nontrivial matrix controls

**A rational base with a nonconstant denominator.** Use E=Q, P=T²+T+1, and W₁=(75/P)^(2^m), W₂=5/P, m≥1. In augmented coordinates (3,5,P), put q=(1,1,0)^t, z=(0,1,−1)^t. The columns of A are 2^m(q+z), z. Subtracting 2^m times the second column gives Smith steps 2^m and 1 on the saturated axes q,z (they complete to a unimodular basis). In the limit the only rational code direction in their span is q with squareclass 15. It remains invisible at k≤m: the low-depth visible span is then only z, whose polynomial entry is nonzero. For k>m the relation is equivalent to the following exact test, with v₁,v₂ the observed dyadic phases:
\[
 v_1-2^m v_2\in2^m\mathbf Z/2^k,\qquad
 \frac{v_1-2^m v_2}{2^m}\equiv s_{15}(\chi)\pmod2
       \quad\text{if }60\mid N.
\tag{7}
\]
If 60 does not divide N the quotient parity is free. Other constraints may already fix the separate augmented 3- or 5-phase, but these vanish upon projection: the free phase of P absorbs them. For example at N supported on 2 and 3, or on 2 and 5, formula (7) has both quotient parities, whereas using both odd primes with k≥2 gives a fixed parity. Thus the exact least comparison modulus for k>m is 2^k·3·5. Raising odd powers beyond one does not add information for this relation.

**A genuinely algebraic denominator with two incomparable relative supports.** Set E=Q(√15), P=T−√15, W₁=(15/P)^(2^m) and W₂=5/P. Now the same columns have q=(1,0,0)^t and z=(0,1,−1)^t: the surviving code direction is the squareclass of 3 because W₁/W₂^(2^m)=3^(2^m). Since \(\mathcal E=\{1,\delta_{15}\}\) and δ₃δ₁₅=δ₅, its relative representatives have conductors 12 and 5. At k>m≥1, hence k≥2, either 2^k·3 or 2^k·5 is sufficient, and neither divides the other. With both primes the two signs agree because allowed χ fixes √15. With neither prime the parity remains free. This is an actual variation of the constant field and the denominator, not an arbitrary relabelling of phase tables.

In each example one can verify the quotient-parity formula before using Smith form: the phases satisfy v₂=u₅−u_P and v₁−2^m v₂=2^m(u₃+u₅) in the rational case, or 2^m u₃ in the algebraic case. An arbitrary v₂ is always realized by choosing u_P. This gives an independent check that erased code directions do not constrain the projected phases.

Neither example asserts that all of Glazer's geometric function fields reduce to multiquadratic constant bases, nor that the labelled Galois frame is the foundations' complete arithmetic object.

## 5. Independent wider test: higher-order constant characters and a genuine curve

The same theorem works for **any supplied finite cyclotomic subfield E**, not just a multiquadratic one. In (2) use the **full** finite character groups \(\widehat E\) and \(\widehat X_N\) of E and K_N, regarded as characters of a common cyclotomic group. The proofs are unchanged except that a representative ψ_c in δ_c\(\widehat E\) may have order greater than two. On the allowed cyclotomic subgroup its value is nevertheless ±1, because extending χ while fixing E gives ψ_c(χ)=δ_c(χ). The positive-rational-root argument still uses only that E K_N is abelian. Formulas (3)–(7), including the finite stabilization and minimal-support algorithm, use these full groups with no added assumption. The conductor of a relative representative is still computed by the least local congruence levels through which it factors.

The full group is necessary. Let θ be a character of order 4 modulo 5 with θ(2)=i, let λ be the quadratic character of Q(√13), and let E be the cyclic quartic field cut out by θλ inside Q(μ₆₅). E has unique quadratic subfield Q(√5), because (θλ)²=θ². For N=10, the full characters of K_N are the powers of θ, so λ=(θλ)θ^(-1) factors through E K_N, although it cannot be obtained from the quadratic characters of E and K_N alone. With generator W=13 this gives a genuine parity constraint at modulus 10. The allowed χ reduce mod 5 to 1 or 4; the forced parities over these two choices are respectively 0 and 1, from θ^(-1). The relative representatives of λ are λ, θ, θ²λ, and θ³, with conductors respectively 13, 5, 65, 5. This is a second source of incomparable minimal supports, now one in which the smaller representative is not even quadratic. In contrast, for the nonabelian constant field Q(cube-root of 3), the generator W=3 has a chosen cube root already in the base, so its 3-phase at modulus 3 is zero. The no-odd-defect conclusion is not valid for arbitrary constant fields.

The hypothesis on polynomial factors can also be replaced by a **geometric divisor test** on a regular finitely generated function field F/E. Here regular means E is relatively algebraically closed in F and base change to an algebraic closure is a field after taking fractions; equivalently use a geometrically integral E-variety giving F. Let f_1,...,f_l be the nonconstant generators. Suppose integer order rows on distinct or repeated geometric prime divisors give a matrix H with an integral left inverse, so its column span is saturated and has full column rank. Any relation saying a product of the f_j and rational constants is an Nth power over F K_N then has H times the vector of f-exponents divisible by N: compute the divisor orders over an algebraic closure. The left inverse implies N divides every f-exponent. After removing those powers the remaining root is algebraic over E K_N, hence lies in E K_N by geometric integrality. Thus precisely the same augmented annihilator and coupling follow. A left inverse modulo N suffices at that modulus. Without a saturation hypothesis new geometric divisibilities can occur, for instance an augmented generator which is already a perfect power in F; the divisor test is sufficient, not a classification of all geometric cases.

For an explicit nonrational field use the elliptic curve y²=x(x−1)(x−2) over E. It is geometrically integral: over any constant field the right-hand side has odd order at x=0 and is not a square in the rational function field. The smooth projective cubic has genus one (the double cover of the x-line is simply branched at 0,1,2 and ∞), so its function field is not rational even after extension of constants. Take P=x−3, or P=x−√15 in the second matrix example. At each geometric point with P=0, y≠0, so the derivative with respect to y is nonzero and the order of P is one. Hence H=(1) and the corresponding matrix examples of §4 have exactly the same couplings on this genuine curve. This gives both a nonconstant divisor denominator and, in the E=Q(√15) version, a denominator with non-rational algebraic coefficients.

[Exact checker](../../computations/check_glazer_stable_mixed_prime.py).
