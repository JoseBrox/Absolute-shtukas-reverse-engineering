# AP175 — Frobenius-sensitive finite inertia index and a sublinear growing-weight length budget

C34 / C-036. Strengthen AP167 on its actual off-prime Tate models, for every primitive mixed layer in AP161. The new estimate controls the length of the degree-one carrying cokernel, not merely a sufficient scalar annihilator, uniformly after weight normalization for polynomially growing weights. It is not a degree lower bound for CB100.

## 1. Exact transported action and finite presentation

Use AP167's notation R=Z_ell, p different from ell, tau(X_i)=X_i+s_i b, F(X_i)=X_i+f_i b, F(b)=p b, including the final twist (1). In particular F tau F^(-1)=tau^p, with all original unit shears retained. Let U be the pure-channel sum, V=U_<k its saturated lower-top-degree sublattice and C_I=V/(tau-1)U. Let A=U_K^tau/U^tau. The exact sequence

    0 -> A -> (U_disc)^tau -> C_I -> 0

uses the map y -> (tau-1)y on a rational lift. Its right-hand action is p^(-1)F, not F. Indeed, writing u=p^(-1) in Z_ell, the identity (tau-1)F=F(tau^u-1) and the binomial series identity

    tau^u-1 = (tau-1) S_u(tau),   S_u(1)=u

give (tau-1)Fy = F S_u(tau)(tau-1)y. Here the nilpotent operator tau-1 makes the series finite, and all coefficients of S_u are integral. Since (tau-1)y is integral, modulo (tau-1)U the result is uF(tau-1)y. Also F preserves (tau-1)U: tau^p-1=(tau-1)S_p(tau), where S_p(tau) is invertible on U because its constant term is p, an ell-adic unit, and the rest is nilpotent. Thus the action is well-defined.

As in AP167, F-1 is surjective on A because its rational eigenvalues there are p^(k+1),p^k, neither 1. The induced map on coinvariants is therefore an isomorphism

    ((U_disc)^tau)_F = C_I/(p^(-1)F-1)C_I =: D_I.

(The kernel of the map on coinvariants is the image of A, which vanishes.) By AP167's inertia-surjectivity argument, the exact local dual restriction cokernel for every J_<=t is Pontryagin dual to a subgroup of D_I. The presentation of D_I is

    V / ((tau-1)U + (p^(-1)F-1)V).

It has only 1+3(k-1) generators. One may compute its Smith factors in the original monomial coordinates without using a symmetric-power decomposition of the integral coefficient or ignoring any f_i. This gives a universal finite upper correction group, not necessarily the actual obstruction for any given t.

## 2. Phase-independent Frobenius-sensitive length

The falling-factorial basis of AP167 has saturated top-degree filtration on U. In that basis the quotient C_I has a direct sum presentation, with bottom factor R/gcd(s_i) and top-degree-j factors R/((j+1)s_i), i=1,2,3, for 1<=j<k. Its induced filtration has these graded pieces. On degree j the transported p^(-1)F acts by p^(k-j); on the bottom it acts by p^k. This follows directly by taking the highest X_i-degree term, since F multiplies b by p and the final twist by p. The change-of-basis matrix is integral unitriangular. Frobenius is triangular, not assumed diagonal.

Coinvariants are right exact. Filtering the presentation, each associated grade of D_I is a quotient of the coinvariants of the corresponding grade of C_I. Consequently

    length_ell D_I <= min(min_i v_ell(s_i), v_ell(p^k-1))
      + sum_(i=1)^3 sum_(j=1)^(k-1) min(v_ell((j+1)s_i), v_ell(p^(k-j)-1)).       (1)

The exponent has valuation at most the sum, over grades j, of their largest such minimum, and at most AP167's a_(p,ell). This is an upper bound even when lower off-diagonal phase terms shorten the actual Smith lengths. The proof uses the actual transported action; simply imposing both inertia and an untwisted F action would give the wrong cyclotomic weights.

## 3. Uniform elementary sum estimate

Let p be any prime, k>=2, and use only coefficient primes ell different from p. Define

    B(p,k)=sum_(m=2)^k log gcd(m,p^(k+1-m)-1).

Then unconditionally

    B(p,k) <= C k (1 + log log(3+k) + log(2+log p)).                            (2)

Proof. Expand the log gcd into contributions log ell from ell^a dividing both entries. For ell different from p set d=ord_ell(p), with d=1 for ell=2 and p odd. Necessarily m=0 mod ell^a and m=k+1 mod d. Since d divides ell-1, these congruences define a single residue class modulo ell^a d. The number of m in the indicated interval is at most k/(ell^a d)+1. The total +1 error is bounded by

    sum_(ell^a<=k) log ell = psi(k) = O(k)

by the elementary Chebyshev bound. The remaining term is at most

    k sum_(ell<=k, ell!=p) log ell/((ell-1)ord_ell(p)).

Choose T=ceil(log(3+k)). The contribution from order >T is O(k log(2+k)/T)=O(k), by partial summation of the Chebyshev bound for primes. For order <=T all these primes divide the integer N=product_(r=1)^T (p^r-1), with log N<=T(T+1) log p/2. For every integer N>=1 one has

    sum_(ell|N) log ell/(ell-1) = O(log(2+log N)).

To see this split at max(2,log N): the small-prime sum is bounded by Chebyshev partial summation, and the large-prime sum by at most 2 sum_(ell|N) log ell / max(2,log N)<=2. Substitution of log N proves (2). There is no prime-independence or p-adic L-value distribution assumption in this estimate.

## 4. Actual growing-weight carrying cost

Sum (1) times log ell over ell != p. The elementary inequality gcd(uv,w)<=|v| gcd(u,w) (or its valuation form) permits removal of s_i at cost log |s_i|_(p'), its prime-to-p part. The actual original endpoint shears at odd p are (2d_p,2pd_p,2(d_p+1)); at dyadic Tate p they are (2d_p,2(2d_p+4),2(d_p+1)). Their total prime-to-p logarithms are O(log(d_p+2)). The bottom term is bounded in the same way. Using m=j+1, the remaining sum for the three channels is at most 3 B(p,k). Thus for the actual local dual restriction obstruction E_(p,ell,t),

    sum_(ell!=p) length_ell E_(p,ell,t) log ell
      <= C k [log(d_p+2)+1+log log(3+k)+log(2+log p)].                          (3)

This is uniform in t and the original unit phases. It applies also to the appropriate global homotopy-pullback degree-one cokernel by AKS32's injection into the actual local sum, not an asserted equality on arbitrary fibers.

Let h be the attained height and S the actual Tate residue set. As in AP167, sum_(p in S) d_p log p=O(h) and

    |S| + sum_(p in S) log(d_p+2) = O(h/log(2+h)).

Also

    sum_(p in S) log(2+log p)=O(h log log(3+h)/log(2+h)).

For the last assertion split at sqrt(h) for large h. Below the cutoff use at most sqrt(h) primes and log(2+log sqrt(h)); above it use the monotonic decrease of log(2+x)/x for x>=1 and sum log p=O(h). Summing (3) therefore gives, uniformly for k<=C_0 h^A with fixed A and C_0,

    sum_(p in S) sum_(ell!=p) length_ell E_(p,ell,t) log ell
      = O_(A,C_0)(k h log log(3+h)/log(2+h)) = o(kh).

In particular this holds on the actual AP20 polynomial bands. AP167 established normalized sublinearity for scalar clearings, and fixed-weight length sublinearity; (3) supplies the missing growing-weight off-prime length estimate. It is uniform in actual depths, not a bounded-gain assumption or selection of a different logistic witness. The matching-prime scalar bounds remain those of AP161; the matching-prime length contributions are not claimed covered by (3).

## 5. Exact computation and degree limitation

The companion checker check_c34_frobenius_inertia.js reuses AP167's exact modular Smith and kernel calculations on its 22 models, including all 15 actual AT-1 odd-place/mixed-layer models, two RA180 depth examples, and five other specified models. It computes the small presentation of D_I, tests both bounds from (1), and verifies that the independently computed full invariant obstruction length and exponent are bounded by those of D_I. All 22 pass. The exact D_I length improves on C_I in 17 cases, its exponent in 15. For example at (p,ell,k)=(3,2,4) the old universal length 22 and exponent valuation 4 decrease to 11 and 2; at (5,2,4) they decrease to 17 and 3. At p=17 and depth one the bound is unchanged. This is not a claim that these upper lengths replace E24's sharper exact global groups.

Retain the complete quotient complex RΓ(G_p,Q^D)[1], its AKS34 graded determinant, and all matching-prime regulator, wild descent, extension, source ideal, higher quotient and archimedean metric terms. Degree-one finite cokernel length is only one part of the actual determinant comparison. No sign inequality for CB100's distinguished marked line follows from (3); H01's independent ordinary Hodge size problem and its actual conductor congruence are distinct. A relation-sensitive comparison and an independent lower bound on the resulting metric are still required. No gate promotion.
