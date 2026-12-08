# AP29 — Actual collision-direction Kummer logarithm

**C-001 (main 4a392923fab4da4c79cd261a749a4e6854121e3f).** A nonzero local filtered quotient of the actual higher Eisenstein difference, with the collision valuation, rather than a declaration that the modified CB14 lattice is integral cohomology. The quotient is not yet a full relative regulator over the global base. The following computation uses the theta units in Kings (the same classes as AP19), not an independently chosen analytic germ.

**Normalization erratum (CP-C08):** Kings's rational ordinary symmetric-power conversion includes a factor $1/k!$ (Lemma 5.1.6 and the proof of Theorem 5.2.2). The exact formulas and proof below have been corrected. All valuation and relative loss conclusions are unchanged after accounting for the corrected weight scalar; see [AP30a](15-relative-collision-division.md) and [CP-C08](../../checkpoints/F0-5c-C08-relative-collision-exterior.md).

## AP29a. The projected class on a Tate cusp

Retain the notation of AP19 and CB13, with s=min(a,b) the integer. At an active prime in the isolated channel s, the two nonzero 2-torsion sections used in the real collision difference xi_k are exactly the moving Tate roots. By GT7 work with the Tate curve over Q_p for the even symmetric powers. Its parameter q has v_p(q)=2d'_p, with d'_p=d_p-4*1_{p=2}>0. Full rational 2-torsion implies t=sqrt(q) belongs to Q_p: the Galois action on a representative of its class in the Tate quotient can only multiply it by q^n, and the valuation forces n=0. Denote the two sections by T_+, T_-, with representatives t and -t. Choose their order for this local calculation; reversing t changes the sign of the difference and of the odd power series.

Write E_k(T) for Kings's nominal level-4 Eisenstein class in AP19, and take even k>=2. Let
$$
 \kappa_{p,k}=\operatorname{pr}_{\rm Tate}
    \big(E_k(T_+)-E_k(T_-)\big)
 \in H^1(\mathbf Q_p,\mathbf Q_p(1)).
$$
The map is the actual local weight quotient induced by the quotient T_p E -> Z_p; this is not a map to a global Tate class. The valuation of kappa_{p,k} is zero, by AP19. Thus its Kummer logarithm (log p=0) is its unique crystalline extension coordinate in H^1_f(Q_p,Q_p(1)). We prove the exact formula
$$
 \boxed{\quad\log_p\kappa_{p,k}=\frac{2^k}{k!} F_k(t),\qquad
 F_k(T)=\sum_{\substack{n\ge1\\n\ {\rm odd}}}
          \frac{\sigma_{k+1}(n)}{n}T^n,\qquad
 \sigma_j(n)=\sum_{d\mid n}d^j.\quad}                 \tag{29.1}
$$
In the normalizations of AP19, xi_k has the corresponding projected logarithm up to the orientation sign
$$
  L_{p,k}(\xi_k)=u_k F_k(t),\qquad
  u_k=\frac{2^k}{k!\,b_k(1-r_k)}.                         \tag{29.2}
$$

### Proof via the finite theta moments

Use Kings, *Eisenstein classes, elliptic Soulé elements and the l-adic elliptic polylogarithm*, arXiv:1304.7161v2, Theorem 3.3.1, Definitions 3.3.3–4, Proposition 3.3.5, Theorem 4.7.1. The hypotheses on the smoothing integer C are met by taking C=5 or 13 prime to p (C is prime to 6,4,p and congruent to 1 mod 4). The theorem relates the nominal level-N theta moment to the Eisenstein class by the factor -N(C^2-C^{-k}) in this situation. We use exactly N=4. The raw divided-power moment has ordinary numerical weight equal to the kth power of the quotient exponent. On converting to Kings's rational ordinary symmetric-power normalization this weight must be divided by k!, by Lemma 5.1.6 and the proof of Theorem 5.2.2. We calculate the raw moment first.

Take M=p^j. Above either T_epsilon (epsilon=+1 or -1) the division points have representatives
$$
 z=t^{a/M}\zeta,\qquad 1\le a<2M,\quad a\ {\rm odd},
 \qquad \zeta^M=\epsilon .
$$
Here roots are taken consistently in an algebraic closure, and the full set is independent of root choices. The projected moment of [4]z has coefficient (2a)^k mod M; projection makes the coefficient constant on the indicated sets of M representatives. Thus the finite-level projected class is a sum of Kummer norms weighted by (2a)^k, modulo M. These norms belong to the base field; the difference for the two epsilon signs cancels all q-power factors in the theta formula. We compute its p-adic logarithm; roots of unity contribute zero. This also handles p=2, with no division by the degree of the p-power torsion extension.

Put
$$
 g(q,z)=(1-z)\prod_{n\ge1}(1-q^n z)(1-q^n/z),
 \qquad J(U)=\log_p((1-U)/(1+U)).
$$
By the exact polynomial identity for the roots of X^M-epsilon, the logarithm of the ratio of the two products of g(q,z) over the roots above T_+ and T_- for a fixed a is
$$
 H_{a,M}=
 \sum_{n\ge0}J(t^{2Mn+a})+\sum_{n\ge1}J(t^{2Mn-a}).
$$
All positive exponents here have valuation at least d'_p. The products and logarithms converge in their indicated local fields. The formula can first be proved as the product identity in the Tate expansion, then specialized. The choice of representatives mod q does not affect the logarithmic difference of the monomial factors in the smoothed theta unit.

In Kings's theta unit, the non-monomial product is g(q,z)^{C^2}/g(q,z^C). Multiplication by C permutes the odd a residues modulo 2M, preserves the epsilon sign, and permutes each root set. Reducing the representative of z^C by a power of q changes only monomial factors in the logarithmic ratio, whose contributions vanish. Since (2Ca)^k is C^k(2a)^k modulo M, the projected smoothed logarithmic difference is congruent to
$$
  (C^2-C^{-k}) S_{M,k},
  \qquad S_{M,k}=\sum_{\substack{1\le a<2M\\a\ {\rm odd}}}
                       (2a)^k H_{a,M},
$$
modulo an error tending to zero as j tends to infinity. More precisely, the errors from replacing the weights by congruent integers are in M Z_p, since the logarithms H_{a,M} are integral uniformly. We are using logarithms of representatives of finite-level Kummer classes; this computes the log of the inverse limit because log of Q_p^times is bounded in Z_p and the ambiguity modulo M vanishes in the limit. No assertion about integral periods before this weight projection is made.

Now for a positive odd integer l, the coefficient weight of J(t^l) in S_{M,k} is the sum (2a)^k+(2(2M-a))^k, with a=l mod 2M in [1,2M-1]. This tends p-adically to 2^{k+1}l^k, since k is even. All these coefficients are integral and J(t^l) tends to zero uniformly in M as l tends to infinity: for v_p(t)>=1, the convergent expansion J(U)=-2 sum_{d odd>=1} U^d/d gives this directly. The ultrametric inequality permits passage to the limit in the series. Consequently
$$
 \lim_{j\to\infty} S_{p^j,k}
   =2^{k+1}\sum_{l\ {\rm odd}\ge1}l^k J(t^l)
   =-2^{k+2} F_k(t).
$$
The second equality follows by collecting l*d=n; for each n the divisor sum is finite. First divide the raw smoothed moment by k! as just explained, then divide by -4(C^2-C^{-k}), using Theorem 4.7.1. This gives (29.1). Division by the rational normalization b_k(1-r_k) of the collision difference gives (29.2). All choices of C disappear. At no stage was a residue-zero class assumed to be zero or a logarithm inferred from its valuation alone.

## AP29b. Exact collision order and finite norm

Every coefficient sigma_{k+1}(n)/n has p-adic valuation at least -v_p(n). For odd n>=3 and d=v_p(t)>=1, one has
$$
  nd-v_p(n)>d
$$
(in particular v_2(n)=0 at 2). The first term is t. Thus the series has exactly valuation d, not just at least d, and
$$
 F_k(t)/t\in\mathbf Z_p^\times,\qquad
 v_p L_{p,k}(\xi_k)=d'_p+v_p(u_k).
$$
This is an actual nonzero local regulator coordinate on every active isolated prime, including the wild active dyadic prime. It realizes the missing collision divisibility in the Tate weight quotient of the p-adic class. It does not assert divisibility of the full class.

For the geometric collision section sigma=(z(P)-z(Q)) omega^2 in CB13, at an active isolated prime its stable valuation is d_p=v_p(s); the dyadic discrepancy d_p-d'_p is exactly 4. In a unit stable frame of L^2 the local relative comparison on these one-dimensional spaces therefore has forward and inverse costs bounded by |v_p(u_k)| log p+4*1_{p=2}log2. The sum over the active isolated primes is O(k log(2+k)) by the rational-height estimate of AP20 for b_k(1-r_k). Thus the ratio between this specific Kummer logarithm and the local geometric collision parameter has no linear dependence on contact depth. The potential-good dyadic case has no such Tate weight quotient; its stable correction is bounded but its original-model integral relative comparison is not established by this calculation.

For the explicit balanced family (p,p+1,2p+1), p>32 prime, the isolated prime p has d'_p=1. The leading-term proof still holds for all even k, with the specified weight-only normalization. This gives divisibility in a nonzero arithmetic filtration coordinate on the family where CB15's half-rank obstruction applies. It neither removes the isolated direction in CB15's full rank-two block nor proves uniform shortness of a global family.

## AP29c. An explicit target for A-001

Set D_T=T d/dT. The relative logarithmic boundary candidate at this cusp has the following exact series data:
$$
 F_k(0)=0,\quad F_k'(0)=1,\quad
 D_T F_k=\sum_{n\ {\rm odd}\ge1}\sigma_{k+1}(n)T^n,\quad
 G_k(T)=F_k(T)/T .
$$
At odd p its exact p-depletion identity is
$$
 F_k(T)-\frac{1+p^{k+1}}p F_k(T^p)
       +p^{k-1}F_k(T^{p^2})
   =\sum_{\substack{n\ {\rm odd}\\p\nmid n}}
                     \frac{\sigma_{k+1}(n)}n T^n .
$$
Indeed sigma_{k+1}(pn)=(1+p^{k+1})sigma_{k+1}(n)-p^{k+1}sigma_{k+1}(n/p), interpreting the last term as zero unless p divides n. At 2 all the original indices are odd, so F_k is already 2-integral as a formal power series. The divided depleted series has integral coefficients and constant term 1 at each prime. The undepleted G_k is analytic and a unit on p Z_p. These give specific nonzero compatibility equations and target values for a relative logarithmic operation, rather than a demand for a map to an unspecified Hodge line.

The coefficient system from which the quotient comes is Sym^k H_cov(1), with boundary weight quotient Q_p(1). The collision vector is the actual Eisenstein difference xi_k, its Tate residue is zero in the isolated channel, and its Kummer unit logarithm is u_k F_k(t). At the other two channels its normalized residues are +d'_v and -d'_v in the AP19 conventions. The geometric line to compare to is L^2 with section sigma and the stable metric of CB13. A relative construction must retain the boundary classes, induce this filtered quotient at the isolated active prime (including the explicit 2-adic factor), and retain the other two residues. It must not be identified with the cone of collision saturation, which is rationally acyclic.

There is an archimedean consistency test: at the chosen real cusp write t_infty=exp(-pi Y). The same rational series F_k(t_infty) is positive, with F_k(t_infty)>=t_infty. Since Y>=1 and sigma_{k+1}(n)/n<=n^{k+1}, summing the exponential tail gives
$$
 \log F_k(t_\infty)=-\pi Y+O(k\log(2+k)).
$$
For example bound n^{k+1} exp(-pi(n-1)) by splitting the exponential in half, maximizing the polynomial times one half, and summing the remaining geometric series. The factor u_k is nonzero and of logarithmic rational height O(k log(2+k)). Thus this analytic cusp expression has the same logarithmic order as the independently proved real norm AP24 and the geometric tensor CB13. This is a matching **size test**, not an equality with the real Deligne regulator. The nonzero real norm in AP24 comes from the actual Eisenstein class and polarization, not from declaring this scalar series its real realization.

## AP29d. Exact remaining obstruction

The projection used in (29.1) is only the local Tate weight quotient at the isolated cusp. At a different coefficient prime ell != p, the corresponding rational Kummer unit part at that p is zero: the local principal units are pro-p, and the remaining unit quotient is finite. The nonzero p-adic logarithm is consequently not a simultaneous ordinary global Galois quotient comparison. A relative filtered construction with geometric boundary data, rather than such an ordinary map, remains necessary.

In particular no theorem here states that division by sigma gives an integral class in the kernel of all the other pure-coordinate tests, or that its geometric crystalline/F-gauge lift is integral on the original wild model. The relative line comparison in CB14 remains a metric construction, not a proven geometric isomorphism of the enlarged arithmetic class object. We have found the exact collision factor in a nonzero genuine local regulator quotient, and an explicit power series with its Frobenius compatibility. The next step is to lift this division through the full logarithm/polylogarithm filtration, comparing the original integral geometric model (especially at potentially good 2) and the higher extension coordinates, or prove a non-removable obstruction there. The global shortness and determinant argument remains D/main's responsibility. No AP4 claim.

**Checks.** The accompanying check_collision_quotient.py uses exact fractions to test the finite-moment coefficient congruences, smoothing permutations, leading-term valuation and depletion. It does not compute actual period rings or prove the cited moment theorem. The mathematical derivation above supplies the identity.
