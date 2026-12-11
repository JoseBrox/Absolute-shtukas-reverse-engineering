# RA180 — All-depth matching-prime full-joint duality and a tame obstruction

The method of RA176 applies to the actual unmodified three-channel coefficients beyond AT-1. We keep the original common-bottom inclusion U -> J, where J=Sym^4 H(1) has rank 35, U has rank 13, and Q=J/U has rank 22. In particular no relation is discarded to reduce the dimension. The numbers below concern the entire integral degree-one Tate-dual restriction, not just its marked-line image.

## 1. Exact matching-prime classification at weight four

Let C_p be the cokernel of H^1(G_p,J^D) -> H^1(G_p,U^D) at coefficient prime p. Use the actual cusp coordinate x in the three endpoint Tate domains. Then:

* For p>=5, C_p=0.
* For p=3 write x=3^d V with d>=1 and V a unit. The group is (Z/3)^2 if d is 0 or 2 modulo 3 and V is 2 or 7 modulo 9. In every other case it is Z/3.
* At p=2, write x=2^{d+4}V with d>=1, V odd, and let e modulo 4 be the discrete log in base 5 of the sign-normalized principal unit of V. The following entries are the nonzero elementary exponents (an exponent j means a cyclic group of order 2^j).

| d mod 4 | e=0 | e=1 | e=2 | e=3 |
|---|---|---|---|---|
| 0 | 2,2 | 1,1,1,2 | 1,2,2 | 1,1,1,2 |
| 1 | 1,1 | 1,1,1,2 | 1,1,2 | 1,1,1,2 |
| 2 | 1,2 | 1,1,1,2 | 1,2,2 | 1,1,1,2 |
| 3 | 1,2 | 1,1,1,2 | 1,1,2 | 1,1,1,2 |

Thus at every such matching dyadic Tate completion the full integral restriction is surjective after multiplication by 4, uniformly in depth and unit phase. This is not a theorem about the potentially good dyadic curves. The choices of cusp coordinate and endpoint order are those of AKS22/28, not a renormalized Frobenius endpoint.

### Proof and finite verification

As in RA176, local duality identifies the Pontryagin dual of C_p with

$$
\operatorname{coker}\big((J[1/p]/J)^{G_p}
                  \longrightarrow (Q[1/p]/Q)^{G_p}\big).
$$

The primitive inclusion and the exact local affine action on the three top labels are essential. In the monomial description the quotient has just the mixed monomials with top degree 2,3,4, hence its Tate weights are 3,2,1. For p odd the two free Kummer basis characters (p,1+p) have full cyclotomic-kernel translation image, and a cyclotomic generator can be chosen with zero translation, as proved in RA176. At p>=5 its diagonal entries on Q minus the identity are units because these weights are all less than p-1. This proves the first assertion without needing any invariant calculation for J.

For p=2, use the actual four affine generators in the two free Kummer coordinates (2,5) from RA176:

$$
(-1,0,0),\quad (5,1,0),\quad(1,2,0),\quad(1,0,1).
$$

A diagonal element with cyclotomic character 25 is obtained by squaring the second and subtracting a translation. All the weights of J lie between 1 and 5, so both full invariant groups are killed by 2^5. Hence the computation modulo 32 gives the entire cokernel, not a finite-precision approximation. The shears are twice the half-nome columns; their unit exponents and depths are consequently needed only modulo 16.

In the actual dyadic chart the three half-depths are d,2d+4,d+1. The normalized input units for inverse-nome inversion, modulo 64, are

$$
V,\qquad V^2,\qquad V(1-2^{d+3}V).
$$

The inverse-nome equation is t=x f(t)^{-8}/16 with the actual product f of AKS22. Its coefficientwise contraction gives the half-nome unit at precision 64. For depth >=3, f(t)^{-8}=1 mod 64, and the last input correction is 1 mod 64. Thus for d>=3 the three principal exponents are (e,2e,e) modulo 16, where now e is first taken modulo 16. The shallow d=1,2 cases are computed by the same contraction; d=3,...,18 covers every depth class modulo 16 in the remaining region. Taking all 32 odd V modulo 64 covers every unit. The exact generator-matrix cokernel computation below gives the stated table and verifies its independence from the higher residues of d and e.

For p=3 one may take the diagonal character 2, so the weights of J give invariant torsion killed by 3. Thus the relevant translation image modulo 3 is a plane or a line in F_3^3. The checker exhausts the zero space, the 13 lines, and the 13 planes. The resulting cokernel in the zero case is zero, for lines it has dimension 2, and for planes it has dimension 2 exactly when the plane's normal has just one nonzero entry; otherwise it has dimension 1. These are computations of the quotient of invariant spaces, not of its domain alone.

For the actual three endpoint half-nomes the depth vector is (d,3d,d+1) and the normalized inputs at precision 9 are

$$
V/16,\quad V^3/16,\quad
V(1-3^d V+3^{2d-1}V^2)/16.
$$

The first-lift principal exponent in base 4 is always 1 modulo 3. The depth vector's second coordinate vanishes modulo 3, whereas it is nonzero as a vector. Hence the actual image is always a plane. For d>=2, the other two principal exponents are equal to log_4(V)-2 modulo 3 after sign normalization, because the inverse-nome correction is 1 modulo 9. The plane normal then has only one nonzero entry precisely when this exponent vanishes and d=0 or 2 modulo 3. This is the claimed condition on V. For d=1 the checker verifies the six unit cases directly and all give a non-coordinate normal. For d>=2, residues d=2,3,4 suffice. This proves completeness over all depths, rather than extrapolating from a height sample.

The exact checker is check_e23_matching_duality.js. It enumerates 576 dyadic inputs (272 distinct full matrix cases), 27 ternary translation spaces, and 24 actual ternary input cases. It uses 65,778 generator rows. Modular Smith elimination computes generators of the kernels, verifies their direct substitution and their generated orders, and computes the elementary exponents from the orders of successive multiples modulo the projected invariant subgroup. All arithmetic is exact BigInt. The precision bounds above explain why the finite computation suffices. There is no new Galois representation reconstruction or Lean certificate in this calculation.

At AT-1 the matching results agree with RA176. We credit C31/AP155 and A39/A224 for their independent fixed-fiber full-coefficient work. The all-depth classification above is the new result. It uses the larger rank-35 coefficient, with all its extra directions; we have not computed the possibly smaller adjustment ideals for RA171's exceptional compressed coefficients.

## 2. Off-coefficient clearing cannot have an absolute constant

The matching-prime result does not imply a uniform factor 8 at all residue primes. Fix coefficient ell=2. At an odd residue prime p let b=v_2(p-1)>=2. Choose a positive cusp depth d with a=v_2(d)>=max(1,b-2) and the normalized residue x/p^d=16 mod p. The three actual squared half-nome unit classes then have trivial unit phase: the normalized half-nome residues are the same unit 1 (the inverse-nome product is 1 mod p, and LTE gives the second endpoint normalized unit x/p^d before division by 16). The depth columns are (d,pd,d+1).

Choose arithmetic Frobenius diagonal and tame inertia tau with shears 2(d,pd,d+1) in the original three top labels X_*,X_0,X_1. In Q the mixed monomial

$$
y=B^2 X_* X_1(1)
$$

has weight 3, and tau acts trivially on it modulo U because its lower top-degree terms are pure. Thus y/2^b defines an invariant modulo the integral quotient lattice.

Its class in the cokernel of invariant projection J -> Q has **exact** order 2^{b-1}. To prove the lower bound suppose 2^e y/2^b lifts, with e<b-1, to an invariant class of J[1/2]/J. Its mixed coefficients are prescribed modulo integers; any correction may be taken pure. Frobenius is diagonal, so a pure top-degree j coefficient can have denominator at most 2^{v_2(p^{5-j}-1)}. In the coefficient of B^3 X_* of (tau-1) the mixed term has valuation e+1-b. The only possible pure contributions to this coefficient come from the X_* pure powers of top degrees 2,3,4. Their lower bounds on valuation are respectively

$$
a+2-b,\qquad 2a+1-b,\qquad 3a+5-b.
$$

Indeed the translation of X_* has order a+1, the binomial factors are 2,3,4, and the Frobenius denominator exponents are b,b+1,b. Each lower bound is at least a+2-b. Since e<=b-2<=a, the mixed contribution has strictly smaller valuation, which is negative. Integral invariance is impossible. Conversely y/2 itself is invariant modulo J since all shears are even and p is odd. This proves the claimed exact order. By local duality it forces an elementary divisor of the dual restriction cokernel of order at least 2^{b-1}.

There are primes with arbitrarily large b, for example prime divisors of Fermat numbers of increasing index, by the multiplicative order of 2. These local inputs occur in primitive triples: take the first entry 32p^d and choose a larger odd c congruent to 2 mod p, with the second entry c-32p^d>1. Then gcd(32p^d,c)=1 and the active p has the required cusp coordinate. All three integers can be chosen greater than one. This yields an unbounded actual off-coefficient clearing factor on the original endpoints, not just arbitrary Kummer columns. In particular the factor 8 of RA176 at AT-1 cannot be uniform over all primitive triples.

For arbitrary off-coefficient input a sufficient exponent is still the sum of the three cyclotomic valuations v_ell(p^j-1), j=1,2,3, by the filtration of Q and the local invariant formula. The example is an obstruction to an absolute constant, not to an epsilon-height bound: depth grows with the prescribed b. It neither disproves a more economical choice of coefficient nor computes the smaller marked-only restriction index.

The exact global higher-digit question of CB95/A214 is logically separate from these local duality computations. No global class with new prescribed exact zeros is constructed here.
