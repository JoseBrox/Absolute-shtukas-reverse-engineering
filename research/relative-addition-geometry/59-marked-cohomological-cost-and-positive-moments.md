# RA167–168 — Exact cohomological carrying cost, rank-two boundary gate, and exceptional moment lattice

**Scope.** F0.5c-E, CP-E20, resumed at main CP-073 b57c608305040fe2c1dbb6f6c6b813cad05e537b. Use RA165, CB38–41, AP35/AP65, FL15–17/19/22–25, CB91/93/95, and the original Support SF6 metric. These are an exact local cohomological refinement and an independent arithmetic metric test, not a proof of the required independent degree of the full marked object.

## RA167. The pure carrying charge survives the marked cohomological quotient

In RA165 the depth-restricted family and positive-bottom enlargement made the original boundary section affordable **on its line**. The enlargement must not be interpreted as a free correction of the whole coupled determinant. Here is an exact calculation in the actual specialized local arithmetic cohomology, rather than a count of coefficient monomials alone.

Let p>k+2 be an active Tate place at a fixed positive even weight k, away from the fixed rational moment-normalization exceptions. Write K=Q_p, T=Sym^k H_q(1) with its actual lattice (the quadratic splitting twist disappears in even degree), F the submodule of strictly positive bottom degree, and P=T/F=Z_p(1). Put T_m=T+p^{-m}F, for any nonnegative integer m. All weights of F are 2 through k+1, and those of F^D=Hom(F,Z_p(1)) are -1 through -k. Thus a cyclotomic element whose reduction generates F_p^* acts on the filtration grades of F/p and F^D/p with no eigenvalue 1. In particular H^0(K,F/p)=H^0(K,F^D/p)=0. Local Tate duality and the coefficient exact sequences give H^1(K,F) torsion-free, H^2(K,F)=0, and H^0(K,P)=0. Likewise H^1(K,T), H^1(K,T_m) are torsion-free by their positive Tate grades. The same proof applies with P a direct sum of weight-one top lines, in the two-top common-bottom coefficient.

Use the actual rational integral-image lattices L and L_m in H^1(K,T[1/p]), and write L_F for the image of H^1(K,F). The exact diagram of the two sequences with identical quotient P gives
\[
  L_m=L+p^{-m}L_F,\qquad
  L_m/L\simeq p^{-m}L_F/L_F.                         \tag{167.1}
\]
Indeed the maps to H^1(K,P) are both surjective by H^2(F)=0; the kernel in each is the indicated bottom-positive cohomology. The inclusion of H^1(F[1/p]) is injective by H^0(P[1/p])=0. The local Euler-characteristic formula (H^0 and H^2 of F[1/p] vanish) gives rank L_F=rank F. Therefore the exact index length is m rank F. Restricting to the zero-projected-valuation subspace of CB38 does not change this quotient or index: it is the inverse image of the same integral unit-Kummer subgroup of H^1(K,P).

For a single node use precisely CB39's rational zero-valuation marked relation line generated, in the good-normalization orientation, by H=X-rZ. Write s=ord_L(H) in the zero-valuation lattice, and let d=v_p(t)>0. CB39/AP35 show that H is integral, that v_p(r)=d, and that its normalized unit logarithm has exact order d-1. Set m=d-1 as in RA165. Then s<=m. In any Z_p-module splitting of the zero-valuation exact sequence onto the unit-log lattice (not a splitting of Galois modules), write H=(h_F,h_top). The top order is m and the bottom coordinates have minimum order at least s. Equation (167.1) shows
\[
 \operatorname{ord}_{L_m}(H)=m.
\]
More generally, for arbitrary enlargement exponent j, that order is exactly min(d-1,s+j), by the same module splitting. The formula is independent of the splitting because the change of the bottom coordinates by integral multiples of the top cannot change the displayed minimum.

Pass to the quotient by the **actual rational marked relation** H. The finite index of the old and new zero-valuation quotient lattices is, by the saturated exact lattice sequences,
\[
 \operatorname{length}(L_m^{\rm quot}/L^{\rm quot})
   = k m-(m-s)=(k-1)m+s .                           \tag{167.2}
\]
This counts the full rank-k local quotient in CB38 after retaining the marked relation as a subobject. It is not the index of its one distinguished CB41 line. The one-layer reduced-radical scaling by p on both lattices does not affect (167.2). In the two-top coefficient without further marked quotient, the index is exactly (k(k+1)/2)m; at k=4 the respective full-lattice costs are 4m and 10m, and the single-node marked quotient still incurs 3m+s. A finite correction which cancels these changes of determinant has to carry exactly the finite lengths indicated by the actual sequence. This agrees with FL11/22/25; it supplies the new exact local cohomological charge for RA165's chosen enlargement.

In particular on a deep fixed-good-normalization p family a=p^{2N}, b=a+1, c=2a+1, p odd outside the fixed exceptions, the remaining full quotient index contributes at least (k-1)h-O_k,p(1). Here h=log c and all three channels are active for sufficiently large N. This is a true linear determinant change of the local modified arithmetic lattice. It is not an argument against the inexpensive one-sided map of the rank-one boundary section into that lattice. Rather, any claimed independent degree on that same larger object must account for the alteration; the favorable class-line norm alone cannot prove it.

### The residual derived boundary after CB93

RA161 originally left the rank of the fixed-fiber global dual at two or three. Main CB93 has now established exact rank two, with stable residual plane c_1=c_2=0 modulo the five torsion directions. Thus the rational quotient in RA161 is now precisely the question on one direction left by the actual eta row. We use that arithmetic result, not a new verification of its strict 714 certificate. The integral kernel statement is strengthened by CB91; the torsion in the precision boundary image on the scaled rows is killed by 4, with CB93's finite stopping test. CB89 strengthens the necessary finite auxiliary support growth bound to denominator 6; the Theta(n) conclusion of RA161 remains valid.

For precision about the remaining independent readout, write K_free for the actual rank-two free integral dual quotient, and use CB93's basis y_1,y_0 with eta(y_1)=4, eta(y_0)=0. Then H'(y_1)=4u with u odd, H'(y_0)=8b, and Z'(y_0)=8d with b,d in Z_2. The matrix of the three scaled mark evaluations W=(2eta,4H',4Z') against K_free has rank at most two, and its first column is nonzero. Its image modulo the image of the first **two** marked rows is nonzero over Q_2 if and only if b=0 and d!=0. No correction made entirely in the auxiliary directions of FL19, keeping all three row evaluations pulled back from K_free, can change that quotient. Indeed the evaluation map factors through the same two-dimensional quotient and the local auxiliary directions are in its kernel. The independent residue readout must either establish this exact condition, or be a genuinely different comparison of the old determinant with new rational cohomology; adding formal independent scalar evaluations is not the latter. CB95's one-place primal localization criterion for theta(c_3) is the current first finite test for b. It has not been evaluated here, and even a zero bit is not b=0. AKS16's torsion order-p local KS Bockstein, which forgets the Kummer unit phase, cannot determine this rational quotient by an additive rational-linear map. No claim is made of solving the latest pre-dlog relative deformation problem (E-028); it is a separate necessary direction.

## RA168. Exact exceptional-prime structure of the positive moment target

Use Support SF6's P_s^#=H_s^{-1}Z^s with the actual independent real metric G_s(f,g)=int_0^1 f(u)g(u)du, H_s=(1/(i+j+1)) for 0<=i,j<s. Main FL15c already proves the fixed algebraic Pluecker-height obstruction. We refine the local exceptional-prime compatibility, especially for the actual Hasse minimal-pole section of RA162.

Let p be prime and 1<=s<=p. In the monomial basis the only possible p-denominators in H_s are the entries with i+j+1=p. For f=sum a_j u^j with integral p-adic coefficients, its integral-dual condition says precisely
\[
    a_j\in pZ_p \quad\text{for }\max(0,p-s)\le j<s,
\]
with no restriction on the other coefficients. If the interval is empty the lattice is unchanged. Indeed for any row i there is at most one such denominator, and every such index j is detected by the row i=p-1-j, which lies in range exactly when j>=p-s. The global inverse Hilbert matrix is integral by SF6, so there are no other vectors with nonintegral monomial coefficients to consider. Consequently
\[
 (P_s/P_s^\#)_p\simeq(\mathbb Z/p)^{(2s-p)_+}.         \tag{168.1}
\]
This recovers the exact p-valuation of the determinant in SF6, but also gives the individual elementary factors and the actual local sublattice.

For 2s>p, in the basis consisting of u^j for 0<=j<p-s and p u^j otherwise, the mod-p Gram form has radical precisely the span of the latter basis vectors. Indeed the only p-denominator positions are between two indices >=p-s, so every high row of the Gram matrix reduces to zero. The low block is the Cauchy/Hilbert matrix of size p-s, with denominators and maximal determinant units since 2(p-s)-1<p. This proves the claimed exact rank p-s; if 2s<=p, the Gram matrix is nondegenerate. In particular the good-prime restriction p>2s-1 of SF6 is sharp within this range when asking to retain all s directions, not an arbitrary conservative bound.

For odd p, the minimum-pole Hasse polynomial of RA162 has degree A=(p-1)/2. At s=A+1 the single high coordinate is its leading coefficient. Since that coefficient is a unit, H is **not** the reduction of an integral member of P_s^# in the unchanged monomial realization. One cannot use the same primitive Hasse section as a primitive vector of the independent positive target at that coefficient prime. The exact local price for the natural polynomial line is one p-layer.

There is also a useful exact all-place test for the canonical rational lift of that polynomial. Take the integral polynomial P(u)=L_A(1-u) from the shifted Legendre polynomials of SF6. It reduces to H, has norm squared 1/p, and is orthogonal to the lower-degree monomials. Its moment against u^A is, up to sign, (A!)^2/(2A+1)!=1/[p binom(p-1,A)]. This follows by the same Rodrigues integration by parts. Hence the saturation of the rational P-line in the independent P_s^# is generated by
\[
       p\binom{p-1}{A}\,P,\qquad
       \operatorname{covol}=\sqrt p\,\binom{p-1}{A}.   \tag{168.2}
\]
Its log covolume is (p-1)log2+O(log p), by the central-binomial bounds. This is the exact cost for this specific natural rational lift; no statement about every other possible lift of H modulo p is made. A prime-dependent choice of s and rational P for the Hasse section is not a single common rational map of the marked determinant. These tests complement FL15c and the RA139/144/156 and FL25 metric obstructions; they do not prove a global positive bound on CB41.

**Conclusion.** The new ordinary Hasse Frobenius section and modified boundary cochain have actual geometric and local arithmetic content. Equations (167.2) and (168.1–2) expose the remaining full-lattice and independent-moment costs. Neither provides an independent one-sided determinant comparison on the original object. RAG-P1 remains unmet.
