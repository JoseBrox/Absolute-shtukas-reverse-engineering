# Odd-prime Kummer evaluation and the exact mixed-prime obstruction

This continues the varying-input Kummer certificate. Use the same F=Q(T), rational prime and irreducible-polynomial generators g_i, exponent matrix A, and aligned choices of roots. Here the prime of observation is arbitrary and we distinguish separate local orbits from a joint Galois orbit. The reference point is Glazer's dyadic last-row orbit comparison [Primitive Recursive Schanuel, raw TeX lines 1890–1975](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L1890-L1975). Nothing here supplies the common tensor state, the analytic measurement theorem, or a Schanuel derivation.

## 1. Exact all-degree evaluation Smith orders at odd p

For N=p^k and p odd, all translations over Q(μ_N)(T) in the augmented generators are free. Indeed if a positive rational has an Nth root in Q(μ_N), its positive root lies there and all conjugates of that root are real (the extension is abelian). An odd power has only one real root, so every conjugate is equal to it and the root is rational. As in the dyadic proof, polynomial-factor valuations require N-divisibility, and finite character double annihilation now gives the full translation group without parity. In the W-list the exact orbit is the product of cyclotomic units and the row image of A modulo N. After a p-adic ambient Smith change use ρ active translation coordinates with steps p^(e_i), i=1,...,ρ. Thus the unrestricted p-adic domain is Z_p^× × ∏_i p^(e_i)Z_p. Both this calculation and its Newton consequence apply also for p=2 whenever the dyadic parity defect is invisible on the W-list, i.e. its weighted and unweighted row lattices agree.

For n≥0 write n=(p−1)q+r with 0≤r<p−1 and define the n-th cyclotomic node a_n=1+r+pq. These are the positive integers not divisible by p in increasing order. For the monic Newton polynomial F_n(X)=∏_(0≤j<n)(X−a_j), its minimum p-adic order on units equals q+v_p(q!), attained at a_n. Indeed prior nodes in the same residue occupy consecutive quotient positions from zero, and there are either q or q+1 of them. Their product of differences has order at least m+v_p(m!) for m such nodes, by the integrality of binom((X−residue)/p,m); at a_n there are q and the quotient differences have product q!. The other residues contribute units. In translation coordinate i with step p^(e_i), the corresponding Newton polynomial of degree n has minimum e_i n+v_p(n!) at p^(e_i)n by the same argument without residue thinning.

In the full monic product Newton basis of total degree ≤d, the **entire** multiset of nonzero evaluation Smith orders is
\[
 \Bigl\{
   q_0+v_p(q_0!) +
       \sum_{i=1}^{\rho}\bigl(e_i\alpha_i+v_p(\alpha_i!)\bigr):
   |\alpha|\le d,\quad q_0=\lfloor\alpha_0/(p-1)\rfloor
 \Bigr\}.
\tag{8}
\]
Here order zero corresponds to a unit invariant; zero invariants from inactive coordinates are discarded. To prove exactness, each column has the indicated uniform divisibility. Divide by its power of p. Evaluation on the simplex of corresponding nodes has triangular matrix with unit diagonal, since a row with any node index smaller than the column index vanishes. Thus the divided matrix spans the full lattice, and the monic Newton basis change preserves the original integer polynomial lattice. This works at any sufficient finite precision, taking k larger than the orders in (8); at smaller precision the finite images are the corresponding reductions. If p>d+1 and p is prime to the nonzero integer Smith factors of A, all entries of the multiset (8) vanish. Consequently every potentially nontrivial separate-prime loss lies in the explicit finite prime support of (d+1)! times the last nonzero global Smith factor (use 1 in rank zero). This is a uniform separate-prime calculation, not a claim that the optimizing evaluations glue.

## 2. Exact joint modulus and loss of independent prime matching

For any N≥2 put K=Q(μ_N). When N is odd the same real-root argument proves full translations in the augmented list. When N is even, let C be the binary code on the rational prime indices whose vectors c satisfy
\[
  \sqrt{q_c}\in K,\qquad q_c=\prod_{\ell}\ell^{c_\ell}.
\]
For χ∈(Z/N)^× let ε_c(χ)∈F₂ denote its action on √q_c: the sign is (−1)^ε. The exact χ-fibre in the augmented translation coordinates u_i is
\[
    \sum_{\ell}c_\ell u_\ell=\epsilon_c(\chi)\pmod2
       \quad(c\in C);
\tag{9}
\]
there are no other conditions. For the W-list send u to uA. The affine cosets are realized by actual Galois elements in the composite splitting field.

**Proof.** As before a constant quotient only remains after the polynomial exponents are divisible by N. Each positive rational Nth root in K has at most two real conjugates, and if it is not rational its square is rational. Thus a rational exponent vector lying in the annihilator of the augmented translation subgroup has the exact form (N/2)c modulo N, with c∈C. Conversely each such codevector comes from an Nth power in K. Double annihilation identifies the kernel as the homogeneous form of (9). The parity relation for an arbitrary χ follows by applying it to the product of the positive roots to the N/2 power. Since every χ extends and its fibre is a coset of the kernel, these are the only conditions. ∎

The code and signs can be computed with elementary arithmetic without constructing K. Write N=2^kM with M odd and let S be the set of odd primes dividing M. At k=1, only primes in S can occur and an even number of the selected primes may be 3 mod 4. At k=2, only primes in S can occur, without the last parity restriction. At k≥3, any subset of S∪{2} can occur. In all cases intersect these permitted subsets with the prime list. To see this, (Z/N)^× is the product of its local unit groups. Its quadratic characters are one Legendre character for each odd prime factor, plus the mod-4 sign character if k≥2 and the mod-8 sign from √2 if k≥3. The odd character field is Q(√p*) with p*=(-1)^((p−1)/2)p: the finite Gauss sum τ=Σ_(u∈F_p)(u/p)ζ_p^u transforms by the Legendre symbol, satisfies conjugate(τ)=(-1/p)τ, and has squared modulus p. The last identity follows by substituting u=tv in τ times its conjugate and summing ζ_p^((t−1)v) over v≠0. The mod-4 and mod-8 fields come from i and ζ_8+ζ_8^(-1). Multiplying these squareclasses gives exactly the stated code and computes each ε as the sum of the corresponding character bits. At k≤1 there is no mod-4 sign available to correct an odd number of negative p* classes.

**Minimal example.** With W=3, N₂=4 and N₃=3, the dyadic orbit permits (χ₂,v₂)=(1,1) because √3∉Q(i). The triadic orbit permits (χ₃,v₃)=(1,0). But their joint orbit at N=12 does not: the combined χ=1 fixes √3=ζ_12+ζ_12^(-1), forcing the 2-primary translation to be even. Thus separate-prime frames cannot generally be identified as restrictions of one shared algebraic frame. The obstruction is not a precision loss or a change of chosen radical: the forbidden fibre occurs over χ=1, where radical phase shifts have no effect. Formula (9) precisely repairs the joint rational-frame condition by recording these quadratic character equations. It does not yet repair arbitrary integral tensor-frame compatibility.

## 3. Exact number of mixed-prime constraints visible after a monomial projection

Take N even with k=v_2(N), and let C₂ be the code at modulus 2^k, as a subcode of C. Write A=U D V with integral unimodular U,V and diagonal rectangular D in global Smith form. A row u is sent to the observed vector uU D V; write w=uU. The code pairing is u c = w U^(-1)c. Modulo 2^k, an axis i with nonzero diagonal factor d_i is *visible* exactly when v_2(d_i)<k. On such an axis w_i is determined modulo 2^(k−v_2(d_i)) and hence its parity is visible. On every other axis all parities are free in the projection kernel. Let S_vis be the F₂ coordinate span of the visible axes, and define
\[
 r_N=\dim_{\mathbf F_2}\bigl(U^{-1}C\cap S_{\mathrm{vis}}\bigr),
 \qquad
 r_2=\dim_{\mathbf F_2}\bigl(U^{-1}C_2\cap S_{\mathrm{vis}}\bigr).
\tag{10}
\]
Only this intersection of the transformed code can impose constraints on the observed coordinates. Conversely, any observed parities satisfying the constraints from the intersection extend to an augmented point satisfying the whole code: the remaining equations have freely adjustable invisible parities, and their only linear dependencies on those parities are exactly the intersection. Thus at fixed χ the joint affine fibre after projection has index 2^(r_N) in the unrestricted affine translation lattice; the product of the separate-prime fibres has index 2^(r_2) in the same lattice. In particular the joint fibre is a nonempty subset of relative index 2^(r_N−r_2) in the product of the separate-prime fibres, and they agree exactly when r_N=r_2. This also covers erased constraints, rank-deficient A, and finite precision that is too small to see an axis. Odd-primary components remain unrestricted in all these counts.
