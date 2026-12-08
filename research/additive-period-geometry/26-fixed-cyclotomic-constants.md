# AP48–49 — Fixed-weight cyclotomic constants in actual integral cohomology

**CP-C12, C-004.** This note uses AP42's actual cohomological boundary decomposition, not AP38's disputed bad-point comparison. The integral primitivity tests below are independent of AP47. The odd-prime scalar computation uses the ordinary root-of-unity comparison of AP43, which is not the vertical specialization. At 2 we specify the actual integral cohomology norm; we do not claim the same scalar formula at a point reducing to 1.

## AP48a. A uniform dyadic primitive generator

For even k≥2 put n=k+1 and let M=p^r. Define the unmodified moment at −1 by
$$
 s_{n,p,r}=\operatorname{Tr}_{Z^M=-1}
       \big(\kappa_M(1-Z)\otimes (Z^2)^{\otimes k}\big)
       \in H^1(\mathbb Q_p,\mathbb Z/M(n)).
$$
The trace is on the finite étale root scheme, one corestriction per field factor. Each root Z satisfies Z²∈μ_M. The transition is compatible with reduction of the coefficient module: the roots U over Z satisfy U^p=Z, the reduction of U² is Z², and their product of 1−U is 1−Z. Consequently these finite moments define a class s_{n,p} in H¹(Q_p,Z_p(n)). Here we use the usual inverse limit description of continuous Galois cohomology for finite coefficient modules; the finite H⁰ groups satisfy Mittag-Leffler. AP42's level-four modified moment is exactly 2^k s_{n,p}, since Z⁴=(Z²)² in each finite Tate tensor. In particular its isolated-point constant is
$$
 C_{p,k}=-\frac{2^{k-2}}{k!}\,s_{n,p}.
$$
This equality is of rational cohomology classes, with the bottom Tate injection understood, not merely of their valuations.

Let Λ_{p,n} be the image of H¹(Q_p,Z_p(n)) in H¹(Q_p,Q_p(n)). The latter is one-dimensional for n>1 by local Tate duality and the Euler characteristic formula: H⁰ of Q_p(n) and H⁰ of Q_p(1−n) are zero. The integral group is finitely generated and its torsion is the image of H⁰(Q_p,Q_p/Z_p(n)) under the connecting map.

**Theorem.** For every even k≥2, s_{k+1,2} generates Λ_{2,k+1} over Z₂. In the actual rank-one lattice (not a prescribed period basis),
$$
 v_{\Lambda_{2,k+1}}(C_{2,k})=k-2-v_2(k!)=s_2(k)-2,
$$
where s₂(k) is the binary digit sum. In particular at k=4 the valuation is −1. No comparison at the logarithmic special point −1≡1 mod 2 is required.

**Proof.** At M=2 the root scheme is Q₂(i) with roots i and −i, conjugate. The mod-2 Tate tensor has canonical nonzero element, so the trace of the Kummer class is the Kummer class of the norm of 1−i, namely 2. Thus the reduction of s_{n,2} is κ₂(2) in H¹(Q₂,F₂(n))=H¹(Q₂,μ₂).

The cyclotomic character has image Z₂^×. Since n is odd, the invariants of Q₂/Z₂(n) have order two: the minimum of v₂(χ(g)^n−1) is one, attained at χ(g)=−1. The unique nonzero torsion class in H¹(Q₂,Z₂(n)) is represented by (χ(g)^n−1)/2 in a chosen cyclotomic basis. Its mod-2 reduction is (χ(g)−1)/2 mod 2, the Kummer character of −1, as is seen on the action on i. Neither zero nor this torsion reduction equals κ₂(2), by the odd valuation of 2. Exactness for multiplication by 2 shows that if the rational image of s_{n,2} were divisible by 2 in Λ_{2,n}, its reduction would be zero or the torsion reduction. This contradiction proves primitivity, and the formula for C follows. The binary-digit expression is Legendre's factorial formula. ∎

This resolves nonvanishing and exact size of the dyadic constant in its actual integral cohomology line for every retained weight, including at the active wild Tate prime. A calculation of its scalar in Fontaine's de Rham Tate basis at 2 is separate. All claims about higher geometric or filtered integral model comparison still require their own proofs.

## AP48b. An exact odd-prime integral primitivity criterion

**Theorem.** For p odd, p>k+2, and m=p-k-1 (thus m even, 2≤m≤p−3), the following are equivalent:
1. s_{n,p} is primitive in Λ_{p,n};
2. (2^k−1)B_m is nonzero modulo p;
3. the AP43 depleted-polylogarithm test at precision p is nonzero.

The rational Bernoulli B_m has p-integral denominator since m<p−1. This is a criterion for primitivity, not a criterion for rational vanishing. Failure means divisibility by p, possibly more, or zero. The condition p>k+2 is essential to this version.

**Proof directly in cohomology.** The torsion in H¹(Q_p,Z_p(n)) is zero: an element of order dividing p−1 acting by χ^n has nontrivial action modulo p, since n is odd. The multiplication-by-p exact sequence therefore detects primitivity by reduction modulo p.

Restrict to L=Q_p(ζ_p), degree p−1, which is prime to p. This restriction is injective on the finite mod-p cohomology by restriction-corestriction. The twists become trivial over L. At M=p the roots of −1 are −ζ_p^a, a∈F_p; the a=0 term has weight zero because k>0. Restriction of the trace is the sum over all remaining roots. After choosing ζ_p for the tensor bases, the restricted class is 2^k times the Kummer class of
$$
 U=\prod_{a=1}^{p-1}(1+\zeta_p^a)^{a^k}.
$$
It belongs to the tame character ω^{-k}=ω^m in L^×/(L^×)^p; this follows by permuting a under ζ_p→ζ_p^b (exponents may be reduced modulo p). Since the sum of a^k is 0 mod p, dividing each factor by 2 does not change the Kummer class. With π=ζ_p−1, the normalized product is a principal unit.

To calculate its class in U_m/U_{m+1}, with U_j=1+π^j O_L, work modulo π^{m+1}. Set X to the *truncated formal polynomial* log(1+π) through degree m. This is not the actual p-adic logarithm of ζ_p (which is zero). Truncated exponential and logarithm identities are valid over this quotient because m<p−1 and their denominators are p-units. The formal expansion is
$$
 \log((1+e^x)/2)=x/2+
       \sum_{j\ge2,\ j\ {\rm even}}\frac{(2^j-1)B_j}{j\,j!}x^j .
$$
For example this follows by differentiating log((1+e^x)/2) and expanding its derivative with the Bernoulli generating function. Truncate at m; B_j for these j are p-integral. In the log of the normalized product every coefficient before m vanishes modulo p, by the power sums Σ a^{k+j}; at j=m the sum is −1 mod p. Terms divisible by p disappear modulo π^{m+1} since v_π(p)=p−1. Exponentiating in the same truncated algebra gives
$$
 U\cdot 2^{-\sum a^k}\equiv
  1-\frac{(2^m-1)B_m}{m\,m!}\pi^m
       \pmod{\pi^{m+1}} .
$$
If the coefficient is a unit the Kummer class is nonzero: a principal-unit pth power has order at least p in the π-adic filtration, by the binomial theorem; a root with residue 1 may always be used because the residue field is F_p. If the coefficient vanishes, the class lies in the image of U_{m+1}. This image has no ω^m eigenspace. Indeed U_{p+1} consists of pth powers by the log/exp on units (division by p leaves π-adic valuation at least 2, above the log/exp threshold); each grade U_j/U_{j+1} has tame character ω^j, and for m+1≤j≤p none equals ω^m. Tame semisimplicity justifies the character test on the filtered quotient. Hence the class vanishes. Since 2^m≡2^{-k} mod p, the criterion follows.

For the third equivalence put S=(1/2)Σ_{a=1}^{p−1} (−1)^a a^{-n}. The full unsigned sum is zero mod p, so S=2^{-n}Σ_{a=1}^{(p−1)/2}a^{m−1}. Faulhaber's identity, the Bernoulli half-argument formula, and 2^{1−m}≡2^n mod p give
$$
 S\equiv \frac{(1-2^{-k})B_m}{m}\pmod p.
$$
This proves the equivalences without assuming the scalar comparison at the bad Tate specialization. ∎

## AP49a. Effective fixed-weight precision at every odd prime

Let n=k+1 as above and p odd. By AP43, at −1 the depleted function L=Li_n^{(p)}(−1) is congruent mod p^r to
$$
 S_r=\tfrac12\sum_{1\le a<p^r,\ p\nmid a}(-1)^a a^{-n}.
$$
These congruences are compatible: each class a mod p^r has p lifts with alternating signs and the same inverse-power residue, and their alternating sum is one. This is the ordinary point (1−(−1) is a unit). AP43.1 gives v_p(C)=n+v_p(L) at every odd p, including when L=0 with infinity allowed. No fixed-p assumption is needed for the computation; nonzero S_r certifies v_p(L)<r and its exact value. Merely S_1=0 is not rational vanishing.

Here is a faster exact precision algorithm: it avoids p^r evaluations. Write M=p^r, N=p^{r−1} (odd), and a=b+pj, 1≤b<p, 0≤j<N. Put A_l(N)=Σ_{j=0}^{N−1}(−1)^j j^l, with 0^0=1. The shift j→j+1 gives the exact recurrence
$$
 2A_l(N)=N^l+\mathbf1_{l=0}-\sum_{i<l}\binom li A_i(N).
$$
The binomial expansion of (b+pj)^{-n} modulo M gives
$$
 S_r\equiv \tfrac12\sum_{b=1}^{p-1}(-1)^b
       \sum_{l=0}^{r-1}(-1)^l\binom{n+l-1}{l}
          p^l b^{-n-l}A_l(N)\pmod M .
$$
Only O(pr+r²) modular summands are required, plus the modular inverse/power computations. No floating-point p-adic estimates enter. For a fixed prime this is a certifying semidecision procedure for nonvanishing (not a proven uniform termination bound).

For p>n+1 the integral Fontaine–Laffaille theorem over the unramified field Q_p identifies Λ_{p,n} in the scalar normalization of the filtered splitting with a lattice of valuation n. Here the weight range is [0,n]⊂[0,p−2] on taking the contravariant dual. Explicitly its strict extension of the weight-n line by the weight-zero line has a lift f in Fil^n and φ(f)=p^n(f+A e), φ(e)=e, A∈Z_p. Every A gives a strongly divisible lattice; the filtered lift is unique, and the eigenlift differs by a scalar ±p^n A/(p^n−1). Hence v_p of the scalar coordinate is n+v_p(A). This proves the claimed lattice normalization using exactness of the classical equivalence in its stated range; it makes no assertion at p≤n+1. For p>k+2 the factor 2^{k−2}/k! is a unit. Thus, writing j_p=v_{Λ_{p,n}}(s_{n,p}), we have j_p=v_p(L) by AP43.1 and this integral comparison (or directly j_p=0 by AP48b in the mod-p unit case).

**Exact computational result.** At fixed k=4, every odd prime p≤40000 has nonzero L. Every one except 37 is already certified at r=1; at 37, S_2=333 mod 1369, so v_37(L)=1 and L/37≡9 mod37. Consequently for all odd primes 7≤p≤40000 the class is primitive in Λ_{p,5} except 37, where its index is exactly 37. The scalar valuation of C_{p,4} for all odd primes in this range is 5, except at 37 where it is 6. The p=3,5 scalar statements are AP43 ordinary-point statements, not Fontaine–Laffaille assertions. At p=2 AP48a gives an exact integral-cohomology statement instead.

## AP49b. Exact relation to the positive-integer L-value problem

One cannot turn these finite certificates into a proof for all p merely by increasing the test range. Here is the precise classical arithmetic problem for odd p. In the conventional Kubota–Leopoldt interpolation normalization,
$$
 Li_n^{(p)}(-1)=(2^{1-n}-1)L_p(n,\omega^{1-n}).
$$
Indeed, the compatible alternating residue weights (−1)^a/2 on representatives 0≤a<p^r define a bounded Z_p-valued measure; omit the nonunits. Take positive even m tending p-adically to 1−n with m≡1−n mod p−1. Then its power moment a^{m−1} tends uniformly to a^{-n} on the units. By the Bernoulli power-sum identity the m-th power moment is
$$
 (1-2^m)(1-p^{m-1})B_m/m.
$$
For verification, before omitting the multiples of p the limit of half the alternating sum through M−1 with M odd tends to (1−2^m)B_m/m as M→0 p-adically; deleting the p multiples multiplies this by 1−p^{m−1}. The standard interpolation formula at 1−m for the fixed character ω^{1−n}=ω^m is −(1−p^{m−1})B_m/m. Take the limit, including 2^m→2^{1−n} in the same residue-class branch. This proves the formula. Its factor is nonzero for n>1. Thus the all-prime fixed-weight nonvanishing and effective size beyond these certificates involve genuine positive-integer p-adic L-values, rather than a missing formal differentiation identity. No claim is made that their all-prime nonvanishing or an aggregate upper valuation bound has been proved. The conjectural positive-integer nonvanishing context is discussed in de Jeu–Roblot, arXiv:1910.07739. This relation is stated only for odd p; the preceding measure computation with an odd modulus cannot be applied to 2.

## Sources and review boundaries

- AP42/43 and Kings, arXiv:1304.7161v2, Definition 3.2.3 and Corollary 6.3.5, for the modified cyclotomic element and its bottom coefficient.
- Tsuji, *Crystalline sheaves, syntomic cohomology and p-adic polylogarithms* (2001 seminar notes), introduction and Theorem 5.8, for the ordinary root-of-unity comparison used in AP43. AP48's primitivity proofs are independent of it.
- Classical local Tate duality and Euler characteristic; Fontaine–Laffaille, *Construction de représentations p-adiques*, Ann. Sci. ENS 15 (1982), 547–608 (unramified weight range used as in AP25); standard Kubota–Leopoldt interpolation and the Bernoulli polynomial identities.
- Computations: check_c12.js, exact finite modular and Bernoulli checks; see CP-C12. These do not independently verify crystalline period theorems. In particular no dyadic scalar reciprocity formula is inferred from AP48a's actual integral-cohomology valuation.
