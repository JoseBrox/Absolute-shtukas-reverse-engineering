# Torsion in the arithmetic category: an exact prime and depth filtration

A consequence of the [measured arithmetic category](adelic-subquotients.md), independently checked. Finite weighted mass is exhausted by bounded-prime, bounded-depth terms. Even completed rank-zero torsion of infinite mass is exhausted in every fixed reduction. The latter is a statement about closed admissible subobjects, not elementwise annihilation.

## 1. Canonical finite-prime terms and exact local profiles

For a torsion E let E_p=L_p/K_p, using a closed presentation with the same generic numerator and denominator. Thus R_p(L_p)=R_p(K_p). Put d_{p,h}=ℓ_p(E_p/p^h E_p), h≥0 integral. For n≥1, E[n]=ker(n:E→E) is an admissible subobject. Other-prime integers act invertibly on each local module and quotient by the source scalar rule (kernel zero from shift zero, image the same). For h_p=v_p(n),
  E[n]_p=E_p[p^{h_p}], zero when h_p=0.
The canonical integer CRT projectors give E[n]=⊕_{p|n} E[p^{h_p}]. The graded quotients E[p^{i+1}]/E[p^i] are killed by p.

For any closed A⊂O_p^m, M09312 w064347 applied to all real t≥0, then to the pure enlargement, gives ℓ_p(A:p^h A)=hR_p(A), not just an asymptotic. The p^h-snake sequence on 0→K_p→L_p→E_p→0 therefore gives
  ℓ_p(E_p[p^h])=d_{p,h}≤hR_p(L_p)≤hm.
All four terms in the snake length equality are finite. The numbers d_{p,h}=ℓ(L_p:K_p+p^h L_p) increase to ℓ(L_p:K_p), including infinity: p^h L_p⊂p^hO ensures these truncations squeeze the ambient-depth truncations in M52314 from above and the full length from below.

Write δ_{p,j}=d_{p,j+1}−d_{p,j}=ℓ_p(p^jE_p/p^{j+1}E_p). This is also the length of the jth successive p-kernel quotient. The δ_{p,j} are nonnegative and nonincreasing in j by multiplication-by-p surjections between successive graded quotients. The local length is exactly ∑_{j≥0}δ_{p,j}. No passage subtracts two infinite lengths.

## 2. Total mass in the generated domain and closed exhaustion in the completed domain

In the generated domain M(E)=∑_p log p ℓ_p(E_p)<∞. The exact residual is
  M(E/E[n])=∑_p log p ∑_{j≥v_p(n)}δ_{p,j}
            =∑_{p∤n}log p ℓ(E_p)+∑_{p|n}log p(ℓ(E_p)−d_{p,v_p(n)}).
This also is M(nE), by the abelian first-isomorphism theorem. In particular with n_N=∏_{p≤N}p^N it tends monotonically to zero. This is a prime-tail plus genuine integer-depth-tail calculation, not an assertion of finite prime support or a uniform annihilator. The first tail-series identity is valid in extended nonnegative lengths even in the completed domain, where it may always be infinite.

More is true locally even for completed torsion of infinite length. Since p^hK⊂K∩p^hL⊂K∩p^hO, the depth formula gives
  h(R_p(L)−R_p(K)) ≤ d_{p,h} ≤ hR_p(L)−ℓ_p(K:p^hO).
By AP-004.1 (2), d_{p,h}/h tends to the rank difference, zero here. Since the increments are nonincreasing, δ_{p,h} tends to zero. At fixed k the part not captured mod p^k has exact length
  ℓ_p(E_p/(E_p[p^h]+p^k E_p))
   = ℓ_p(p^h E_p/p^{h+k} E_p)
   = d_{p,h+k}−d_{p,h} ≤ k δ_{p,h} → 0.
The first equality uses multiplication by p^h with its actual kernel. Also δ_{p,h}≤d_{p,h}/h for h>0, giving a concrete rank-profile bound. On every finite prime set these fixed-depth errors may be summed with log p weights.

Consequently E is the least closed admissible upper bound of all E[n], also in the completed domain. For a closed admissible upper bound Z, at each p its reduction mod every fixed k must equal that of E by the last error bound and strictness. If K⊂Z̃⊂L presents Z_p, then L⊂Z̃+p^k O at every k. M52314 truncation gives L=Z̃. Joint faithfulness gives Z=E. This is not a claim that the ordinary union of the underlying groups E_p[p^h] equals E_p; a closed supremum is what is proved.

A single nonzero integer annihilator exists iff only finitely many E_p are nonzero and for each such p there is a finite integer depth e_p with p^{e_p}E_p=0. Necessity follows by the scalar unit rule, sufficiency by the product of those powers and joint faithfulness. With e_p minimal, the least positive annihilator is ∏ p^{e_p}; the empty one is 1. Such a torsion object has finite total local mass (each local length ≤me_p), but this statement does not assert that every completed presentation of it is generated or descend it to another category.

## 3. Exact source-internal separating examples

There is a one-row admissible Gaussian flag attaining all ranks in (0,1). Explicitly choose a binary coordinate in the mixed alphabet (M64137 size n.1+2), put I equal to that singleton, and take x=F(w253013 I) as defined there. It is the path bottom up to 0, the I-observation partition through 1, then top; the “inside-and-outside” kernels meet at bottom so it is admissible on I. Its entropy profile gives variance log 2 by M64137 w401833: on 0<u≤log 2 the inverse time is 1. Apply M35644 chain/w159699 to x with itself (p=q=√log 2, r=0 in the Gaussian notation) to get the nondegenerate Gaussian rank law and hence all quantiles. Thus the rational subobjects below are actual elementary steps, not finite surrogate coordinates.

Infinite prime support but finite mass and depth one: list primes p_j in increasing order for j≥1. Choose at p_j a rational step U_j of rank 1−2^(−j)/log p_j (between zero and one); put K_{p_j}=Λ_{p_j}U_j+p_jO_{p_j}, with numerator full and generic numerator and denominator both M. These are allowable generated denominators by the exact length ℓ(O/K_{p_j})=2^(−j)/log p_j, from purity at depth one. Total mass=1, every p_j term is nonzero and killed locally by p_j, and there is no integer annihilator. For completed infinite mass already at uniformly bounded local depth one can instead use K_p=pO_p at every prime: every local length is 1, generic rank is zero, and every finite-prime residual has infinite mass.

One prime, arbitrarily deep profile: fix p and a nonincreasing positive sequence w_i→0, 0<w_i≤1, i≥0. Choose actual increasing steps U_i of rank 1−w_i (use zero at rank zero) and put V_i=Λ_pU_i. Set
  K_n=p^nO_p+∑_{i=0}^{n−1}p^iV_i.
Each K_n is a permitted depth-capped lattice and K_{n+1}+p^nO_p=K_n. M52314 limit supplies closed K⊂O_p with K+p^nO_p=K_n. For 0≤i<n, previous summands lie in V_{i−1}; their intersection with p^i O is contained in p^i V_{i−1} by purity, and the later sum already contains p^iV_i. Modularity gives that the ith layer of K_n in p^i O/p^(i+1)O is exactly the image of p^iV_i, of length 1−w_i. Thus
  ℓ_p(O_p/K_n)=∑_{i=0}^{n−1} w_i,
  R_p(K)=lim_n [1−(1/n)∑_{i<n}w_i]=1.
Put this denominator at p and full denominators elsewhere, with full rational numerator/denominator. Hence E is completed torsion, d_{p,n}=∑_{i<n}w_i, and E_p/p^h remains strictly smaller in length than its next truncation for every h. So no finite p-power annihilator exists.
* w_i=2^(−i−1) gives a generated example supported at one prime, length 1, weighted residual after depth h exactly 2^(−h)log p, and nevertheless unbounded depth.
* w_i=1/(i+1) gives completed rank-zero torsion at one prime with divergent full length and infinite residual after every depth, even though its bounded-depth pieces exhaust every fixed reduction in the quantitative sense above.

There is no uniform mass-tail rate from the total alone, even at one fixed prime and one row: take a step V of rank 1−1/N and use K=V+p^N O. Full length is 1 and residual at depth h≤N is (1−h/N)log p. Likewise mass 1 can be placed entirely at any arbitrarily large prime p≥3 using a depth-one quotient of rank-length 1/log p. These examples use only the permitted local modifications and elementary pure lifts.