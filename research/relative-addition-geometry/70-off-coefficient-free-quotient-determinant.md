# RA181 — Exact off-coefficient free-quotient determinant and the remaining global pairing

This note accounts for the entire extra free quotient of the primitive full-joint inclusion in RA176, rather than only its finite saturation or the H^1 restriction exponent. It does not construct an independent infinity metric.

## 1. Off-coefficient determinant with its rational trivialization specified

Use a residue prime p distinct from coefficient ell on the actual three-channel Tate domains, and any ordinary weight k>=2. In the full common-bottom inclusion U -> J=Sym^k H(1), the mixed-monomial quotient Q=J/U is free. Its top-degree j blocks, j=2,...,k, have ranks

$$
m_j=\binom{j+2}{2}-3,\qquad m_1=0,\qquad
r_Q=\sum_{j=2}^k m_j=\binom{k+3}{3}-(3k+1).
$$

Put V=Q^D, with the Tate-dual convention of RA176. The following formula computes the determinant of its actual local cochain complex, with the inertia torsion and integral unramified-image index included.

Over Q_ell change the bottom shifts of the three top labels so that Frobenius is diagonal. This is possible since p-1 is nonzero in Q_ell; it is not asserted to be an integral change of basis. The subspace of pure powers is preserved by these bottom shifts. In the primal block j Frobenius has eigenvalue p^{k-j+1}. The inertia logarithm lowers top degree by one and is the operator

$$
N=B\sum_i n_i\,\partial_{X_i},
$$

where n_i are the actual period-valuation translations, not all zero. On the full polynomial top spaces the nonzero directional derivative is onto in characteristic zero (choose a linear coordinate in the derivative's direction). It sends the pure subspaces into the pure subspaces, so it induces surjections from Q_j onto Q_{j-1}. Thus in the dual the inertia invariants are exactly the top block j=k, of rank m_k, with Frobenius acting identically. On the rational dual coinvariants the block j has dimension m_j-m_{j-1}=j+1. Inertia H^1 contributes the inverse cyclotomic factor for arithmetic Frobenius. The eigenvalues on the free part of inertia H^1 are consequently

$$
p^{j-k-1}\quad\text{with multiplicity }j+1,\qquad j=2,\ldots,k.
$$

In particular none is 1. This uses actual Tate monodromy and the quotient by the pure channels; replacing the quotient by an unrelated sum of Tate twists without its inertia differential would give a different calculation.

For the integral calculation set I_0=V^I and C=H^1(I,V). The wild and prime-to-ell inertia act trivially on these Tate coefficients; the continuous pro-ell inertia cochain complex is generator-minus-identity, with its actual Frobenius on the cohomology. The unramified Hochschild–Serre sequence gives

$$
0\longrightarrow I_0\longrightarrow H^1(G_p,V)
   \longrightarrow C^F\longrightarrow0,\qquad
H^2(G_p,V)=C/(F-1)C.
$$

Here F=1 on I_0, since it is 1 rationally. The first map is the canonical unramified map obtained by evaluating a cocycle at arithmetic Frobenius; this fixes the rational identification of H^0 and H^1 and hence the rational determinant trivialization. H^2 is finite. We do not assume C is torsion-free.

Write s for the length of the index of the unramified image I_0 in the free part of H^1, t for the torsion length of H^1, and u for the length of C^F. Then s+t=u. On the torsion of C the kernel and cokernel of F-1 have equal length. On the free quotient of C the map F-1 has no kernel. The exact sequences therefore give

$$
\operatorname{length}H^2-s-t
=\operatorname{ord}_\ell\det(1-F\mid C_{\mathbf Q_\ell})
=\sum_{j=2}^k(j+1)v_\ell(p^{k+1-j}-1)=:D_{p,\ell}.
$$

In particular all dependence on the depth and unit phase in the complete signed index is accounted for by the actual finite terms and the unramified-image index. It does not follow that those terms vanish individually.

In the stated rational determinant trivialization, the determinant lattice of RΓ(G_p,V) is ell^{-D_{p,ell}} Z_ell: the inverse determinant of the free H^1 contributes ell^s, its torsion contributes ell^t, and H^2 contributes ell^{-length H^2}. This explicitly specifies the lattice sign convention. For the actual comparison cone

$$
\operatorname{Cone}\big(R\Gamma(G_p,J^D)\to R\Gamma(G_p,U^D)\big)
\simeq R\Gamma(G_p,Q^D)[1]
$$

the corresponding determinant lattice is ell^{D_{p,ell}} Z_ell. There is no separate coefficient saturation factor because the full-joint inclusion is primitive. This supplements AKS30's free-quotient accounting. It is not a statement that the positive H^1 carrying factor equals this signed determinant.

At weight four the exact exponent is

$$
D_{p,\ell}=3v_\ell(p^3-1)+4v_\ell(p^2-1)+5v_\ell(p-1).
$$

For a fixed residue p, over all off-coefficient primes the sum of the signed log lattice factors of the cone is

$$
\sum_{\ell\ne p}D_{p,\ell}\log\ell
=\sum_{j=2}^k(j+1)\log(p^{k+1-j}-1)
=r_Q\log p+O_k(1/p).
$$

Thus on the retained active Tate residue primes this part of the full-joint correction has signed log factor r_Q log R_* + O_k(log(2+h)). Here R_* is the product over those active primes; the estimate of the reciprocal-prime sum uses the height bound on their total log weight and a split at h. At weight four the coefficient is 22, not a rank-one estimate. This calculation is only for the actual three-channel Tate evaluations at those primes, not for unconstructed nonactive local comparisons.

The factorization of the rational integers p^a-1 does not furnish a matching-place cochain comparison: at p=ell the rational H^0 of the dual quotient has dimension m_k and H^1 has dimension m_k+r_Q by local Euler characteristic. A regulator is needed there, unlike the canonical unramified identification off the coefficient prime. Likewise the real norm of the compact-support determinant is not furnished by these local integers. In particular one may not cancel the rank-22 free quotient by fiat merely because the finite saturation determinant is zero. The exact fixed-weight lower-bound obstruction of RA177 for a separately unit-metrized f-dual line is unchanged. No independent same-object lower bound follows.

## 2. Global two-zero digit: precise obstruction to the attempted lift

Keep CB97's proved first canonical digit b mod 2=0 and CB99's full integral local necessary-character computation. Read C31/AP156 (next b bit from actual F9 lifts) and A39/A222–223 (actual F4-to-F5 correction and global boundary pairing). AP156 still permits both d parities in its necessary six-character system; these are not global witnesses.

A223 now expresses the desired d parity as the actual pairing of the integral coefficient boundary of e_3 kappa_4(mu) with the strict order-sixteen 714 primal class. This is a more precise target than another necessary character enumeration. I investigated evaluating it via the explicit A210 global cochain and a further lift of that strict primal class. The available lift from the modulus-32 class to modulus 64 does not supply the next modulus required by this route: A223 gives an obstruction even to the unrestricted further lift to T/128. Consequently this attempt does not provide the needed pairing. It would be invalid to replace the missing compatible cochain by separate arbitrary local lifts and use their pairing as the global value.

No new higher canonical bit or genuine global cocycle with the two required exact zeros is certified in E23. The next arithmetic test is to evaluate A223's actual boundary pairing directly (or obtain genuinely new global constraints or an F9 lift), keeping the full compact-support homotopy. The independent duality calculations RA180–181 enlarge and account for local readouts; they cannot create a new global class. CB95/A214's exact two-zero scalar and the independent compact-support infinity metric remain open.
