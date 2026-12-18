# Varying-input dyadic Kummer orbits: exact finite certificates

## Scope and pins

This compares the same last-row polynomial evaluation in Glazer's *Primitive Recursive Schanuel*, v1.0.0, commit [f85acaa](https://github.com/elliotglazer/astra-6-3-math/tree/f85acaa66a368c350b9083ea1793fdc5fc294115) (TeX SHA-256 7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7). The source proves a subpower dyadic translation index in a more general function field [raw TeX lines 2000–2072](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2000-L2072), then uses common actual orbit evaluations to control a jet-measurement kernel [lines 2074–2117](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2074-L2117). Here the base is a rational function field over Q, the rational constant factors are positive, and an irreducible-factor/prime presentation is supplied. The number of factors, exponent matrix, degree, rank, and precision may all vary. We identify the full finite affine orbit and its dyadic evaluation lattice. This is not the jet-measurement rank theorem, Proposition U, analytic correction, Schanuel, or an all-prime common geometry.

## 1. Exact finite orbit

Let F = Q(T_1,...,T_r). Choose distinct rational primes and pairwise nonassociate irreducible nonconstant polynomials in Q[T]. List them as g_1,...,g_b. Write W_j = ∏_i g_i^(A_ij), for an integral b×s matrix A; negative exponents are allowed. This includes any list of rational functions with positive constant multipliers in the chosen factorizations. Let a_2 be the row of A for the generator 2, or zero if absent. Let B be A with that row doubled when present.

For N=2^k, k≥3, take a fixed primitive ζ_N, choose radicals ρ_i^N=g_i (positive real ρ_i for rational primes), and choose W_j^(1/N)=∏ρ_i^(A_ij). A Galois element in the splitting field over F has cyclotomic character χ∈(Z/N)^× and translation vector v for these W-roots. Its exact orbit is
\[
  (\chi,v),\qquad
  v\in \epsilon(\chi)a_2+\operatorname{rows}_{\mathbf Z/N}(B),
  \qquad
  \epsilon(\chi)=\frac{\chi^2-1}{8}\pmod2.
\tag{1}
\]
At k=1,2 there is no 2-row defect: replace B by A and omit ε. Changing the chosen W-roots by independent roots of unity changes v by an integral affine shear v→v+(χ−1)c and leaves total-degree polynomial evaluation ideals unchanged.

**Proof.** Put K=Q(μ_N). Over K(T) each Q-irreducible polynomial factor remains squarefree and different factors remain disjoint. A common irreducible divisor after extending scalars would, by multiplying its Galois conjugates, give a common nonconstant Q-factor of powers of the two polynomials. The same applied to a polynomial and one nonzero partial derivative proves squarefreeness. Thus ∏g_i^(m_i) is an Nth power in K(T) only if N divides all polynomial-factor exponents. Divide out those powers; the residual rational constant is an Nth power in K(T) exactly when it is in K^N, by unique factorization over K.

A positive rational number with an Nth root in K has its positive real root α there. All conjugates of α are real since K/Q is abelian, and are among the Nth roots of the same number. There are at most two. In degree two, α² is rational. For k≥3 the unique real quadratic subfield is Q(√2): the cyclotomic unit group is C₂×C_(2^(k−2)), so there are just three quadratic subfields, exhibited by i, √2, and i√2. For k≤2 there is no real quadratic subfield. Therefore the sole exception to N-divisibility of rational prime exponents is N/2-divisibility at 2 for k≥3, and these conditions suffice.

For the augmented list g_i, the annihilator of the translation subgroup consists exactly of exponents whose monomial is an Nth power in K(T): the corresponding product of the chosen radicals is fixed if and only if it lies in K(T). Finite abelian double annihilation gives all translations with a single even-coordinate constraint at 2. The cyclotomic projection is onto, since K(T)/F is Galois and contained in the splitting field. For an element of character χ its action on ρ_2^(N/2)=√2 forces the parity of that translation to equal ε(χ), from √2=ζ_8+ζ_8^(-1). Each χ-fibre is a coset of the kernel, so this is the only constraint in the augmented coordinates. Multiplication by A gives (1). The splitting field for the W-list is a Galois subextension and restriction is onto, so the image is its full orbit. ∎

In particular there are common zero-shift representatives for all χ≡1 mod 8. For any monomial map W'_j=∏W_i^(D_ij), aligned radicals give A'=AD, B'=BD, a'_2=a_2D, and (1) is carried onto the new orbit by (χ,v)→(χ,vD). This covers projections, duplication, permutations and monomial alphabet changes in the rational subfamily. It never replaces a shared Galois element with independently chosen observations.

## 2. Exact mixed-difference certificate and elementary precision

Put h=s+1 and q=binom(d+h,h). Use the q monomials of total degree ≤d in (χ,v) as the row coordinate lattice. If x∈Z₂, z∈Z₂^b, put
\[
 \Phi(x,z)=
 \bigl(1+2x,\ zB+\tfrac{x(x+1)}{2}\,a_2\bigr).
\tag{2}
\]
Its reductions modulo 2^k give exactly (1) for k≥3: ε(χ)≡x(x+1)/2 mod 2 and 2a_2 lies in the row lattice of B. The evaluation row E(x,z) pulled back by (2) consists of integer-valued polynomial functions of weighted degree ≤2d, assigning x weight 1 and each z-coordinate weight 2.

For every nonnegative β=(β_0,β_z) with β_0+2|β_z|≤2d, form the integer row C_β=Δ_x^(β_0)Δ_z^(β_z)E(0,0). The row-span of C over Z₂ is **exactly** the dyadic orbit evaluation lattice. It is also generated by the E(β) on this same finite weighted simplex. Each difference row is an integer combination of evaluations at coordinatewise smaller indices. Conversely the multivariate Newton identity reads E(x,z)=Σ C_β binom(x,β_0)∏ binom(z_i,β_i); higher weighted differences vanish. Every binomial is in Z₂ on Z₂, by integrality on nonnegative integers and continuity. This proves equality modulo every 2^k for k≥3 as well. In particular C gives all determinantal ideals of genuine shared orbit evaluations, at every rank. 

Here is an explicit bound in integer input parameters. For d≥1 let M=max(1,max|A_ij|), let R=max(1+4d,Md(2d+3)), and set C_max=2^(2d)R^d. On the simplex x≤2d, Σz_i≤d, hence |χ|,|v_j|≤R for the representatives (2). Each difference row is made with coefficient ℓ¹ sum 2^|β|≤2^(2d), so its entries are bounded by C_max. All nonzero minors have modulus at most q!C_max^q. Take
\[
 k_0=3+q\bigl(\lceil\log_2 C_{\max}\rceil+
                  \lceil\log_2(q+1)\rceil\bigr).
\tag{3}
\]
No nonzero minor of C vanishes modulo 2^k0 and its order is below k_0. All Smith orders, including rank, can be certified by this finite orbit and exact integer matrix. For d=0 the row is (1). Computing the grids, binomial sums, determinants, and 2-orders with bounded loops gives an elementary bound in the supplied input, and hence a primitive-recursive bound. Even permutation expansion and testing all minors suffices; this makes no efficiency claim.

For comparison to the source determinant estimate, let ρ=rank(A) and let 2^(e_i) be the nonzero local Smith factors of B. A 2-adic integral invertible change of translation coordinates preserves the total-degree lattice. The orbit is supported in ρ translation axes because a_2 is in their rational span; the unshifted χ≡1 mod 8 grid in those axes proves the evaluation rank is exactly q_ρ=binom(d+ρ+1,ρ+1). Use the simplex of indices α with |α|≤d at cyclotomic coordinates 1+8α_0 and translations 2^(e_i)α_i. The monic Newton basis evaluates triangularly under any linear extension of coordinatewise order. Its determinant has order
\[
 v_{\rm grid}=\sum_{|\alpha|\le d}
       \left(3\alpha_0+\sum_{i=1}^{\rho}e_i\alpha_i
                         +\sum_{i=0}^{\rho}v_2(\alpha_i!)\right).
\tag{4}
\]
Each vanishing follows from the presence of a smaller-index node as a factor, and the diagonal in a coordinate of index n is step^n n!. Thus (4) is a uniform upper bound for the minimal determinant order on the active coordinates. The kernel of these q_ρ evaluations modulo 2^l has order at most 2^(v_grid), by finite Smith form. The complete C-matrix can give a better value than this particular grid.

## 3. Sharp cyclotomic effect in degree two and all-degree lower bounds

Let Λ₀ and Λ denote the Z₂ row lattices of A and B in the active coordinates. Either Λ=Λ₀ or Λ has index two in Λ₀. If equality holds there is no cyclotomic coupling. In the index-two case there is a 2-adic integral change of ambient coordinates such that Λ₀ has diagonal steps 2^(e_i⁰), and exactly one normalized coordinate y has the parity restriction y≡binom(x+1,2) mod 2, x=(χ−1)/2. Choose a Smith basis of Λ₀ and its nonzero F₂-character with kernel Λ. Among generators on which the character is nonzero, choose one with maximal exponent e_i⁰. Add that generator to each other generator with nonzero character. These are ambient integral shears because the exponent only increases in the shear. They clear all but one character coordinate. Dividing the active coordinates by the diagonal steps now gives the claimed normalized domain. The other normalized coordinates are free Z₂ variables.

Compare the evaluation lattice on this domain to the unconstrained normalized product grid in h'=ρ+1 variables. The unconstrained lattice is full in the Newton-binomial basis ∏binom(t_i,α_i), |α|≤d. Its columns modulo 2 are monomials in the binary digits of those variables: Lucas' rule here follows by expanding (1+X)^n over F₂ as a product of (1+X^(2^j)) for the set bits of n. On the coupled domain the digit of weight 2 in x satisfies x_1=x_0+y_0. All other digit variables are unrestricted. Replacing x_1 by x_0+y_0 never increases weighted degree. The images span precisely the weighted monomials not involving x_1, which are independent Boolean functions. The number of strictly positive **relative** Smith orders is therefore exactly
\[
   K_d(h')=\#\{\alpha:\ |\alpha|\le d,\quad
                           \text{the weight-2 bit of }\alpha_0\text{ is set}\}.
\tag{5}
\]
This estimates additional determinant loss, not each ambient Smith order individually.

For d=1 there is no additional determinant loss. For d=2, K_d=1 and the only extra order is exactly one. In the product binomial basis replace binom(x,2) by y−binom(x+1,2), an integral unimodular column operation. On the coupled domain this new column is even. Divide it by 2. The other columns are independent modulo 2; holding y and the other variables fixed and changing x→x+4 leaves their values unchanged modulo 2 but toggles the divided column, since binom(x+5,2)−binom(x+1,2)=4x+10≡2 mod 4. Thus the rescaled column evaluations span a full lattice. In ambient unscaled coordinates the exact degree-two minimal determinant order is
\[
  (h'+2)\left(1+\sum_i e_i^0\right)+h'
       + \mathbf 1_{\Lambda\ne\Lambda_0}.
\tag{6}
\]
The first term is the scaling from χ=1+2x and the translation steps; each variable has exponent sum h'+2 across degree≤2. The second term is the h' factorial-2 losses converting from the monomial basis to the product binomial basis. The remaining term is the extra restriction just proved. Formula (6) uses the active coordinate lattice if ρ<s.

Input dependence cannot be dropped even with just one varying monomial: W=3^(2^m) gives v ranging exactly over 2^m Z₂. On the translation-only degree≤d sublattice the exact minimal determinant order is
\[
  m\,d(d+1)/2+\sum_{j=0}^d v_2(j!).
\tag{7}
\]
This follows by the integer-valued Newton expansion on v=2^m z and the triangular grid z=0,...,d. Thus a fixed-degree scaffold cannot have loss independent of exponent format; a subpower-in-scale estimate needs a restriction on how input height and degree grow against the scale. This is not an obstruction to the source's scale regime, which already imposes subpower controls.

## 4. Proof-strength boundary

- Glazer's original [theorem, lines 181–224](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L181-L224) uses a fixed eight-arrow function iterated a dimension-dependent number of times, hence a primitive-recursive bound, not a fixed elementary bound in variable dimension. It chooses one selection for all polynomials and one displaced point for all short rows. The next theorem is a different, stronger simultaneous correction assertion.
- The *Peano Proofs* PA paper at public-v1.40.0 (tag commit [4aa5f75](https://github.com/elliotglazer/peano-proofs/tree/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7)) claims one first-order numerical proof, not quantification over arbitrary complex inputs in PA, and explicitly excludes simultaneous polynomial correction [PA TeX lines 123–184](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel.tex#L123-L184).
- The separate restricted-induction paper [Theorem 1.1, lines 80–130](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel-isigma1.tex#L80-L130) asserts there is a standard positive c_0 such that IΣ₁ proves S(c_0). In the [one numerical sentence, lines 203–239](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel-isigma1.tex#L203-L239), z is Gaussian rational and the exponential is a finite Taylor polynomial E_B; the common selection and common projected kernel use prescribed cutoffs. The [PRA corollary](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel-isigma1.tex#L19219-L19239) gives the sentence and finite tables. The [particular c_0=F₂(6)](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel-isigma1.tex#L21012-L21029) uses the revised ordinary numerical argument on finitely many exceptional pairs, not an evaluated least constant. These are the authors' informal proof claims, not machine-checked derivations.
- Here elementary refers to the direct bound on the finite integer certificate given the factor presentation. Certificate checking is a bounded computation. The group identification uses ordinary field theory; no derivation of that step in a named arithmetic theory is claimed. A primitive-recursive bound, provability in PRA or IΣ₁, and quantification over analytic objects are separate issues. Neither (3) nor controlled Newton interpolation proves the repeated common-measurement and correction steps in the Schanuel arguments.
