# AP167 — Phase-independent off-prime carrying via the exact inertia index

C33 / C-035. Use the actual AP155 common-bottom pure-channel sum, AP161's primitive mixed-degree inclusions, and the tame models of A224 / E23 RA180 / AKS32–35. This closes a separate quantitative finite **degree-one carrying** issue. It does not construct an independent degree lower bound or replace the graded determinant and higher supported comparison.

Let \(p\ne\ell\), \(R=\mathbf Z_\ell\), \(K=\mathbf Q_\ell\), and use a split Tate chart with the actual three squared half-nome periods. Quadratic splitting signs cancel in the even symmetric powers as in the pinned Kummer models. The tame inertia pro-\(\ell\) generator \(\tau\) fixes \(b\) and sends the three top labels \(X_i\) to \(X_i+s_i b\); each \(s_i\ne0\) is the corresponding valuation shear. Arithmetic Frobenius \(F\) sends \(b\) to \(p b\), and \(X_i\) to \(X_i+f_i b\). Retain the actual integral \(f_i\), not their deletion by rational changes of basis. Wild and prime-to-\(\ell\) inertia contribute no further action in these Tate models. All statements below use the original uncarried bottom and the final Tate twist (1).

For weight \(k\ge2\), let \(U\) be the pure-channel sum in \(\operatorname{Sym}^k H(1)\) with shared bottom monomial, \(J=J_{\le t}\), \(2\le t\le k\), as in AP161, and \(Q=J/U\). Denote by \(M_{\mathrm{disc}}=M_K/M\) the discrete torsion module of a free lattice \(M\).

## Exact inertia Smith factors

Write \(U_{<k}\) for the saturated sublattice of \(U\) with top-degree strictly below \(k\). In the \(i\)-th pure channel make the integral unitriangular basis change
\[
 P_{i,j}=b^{k-j}\prod_{r=0}^{j-1}(X_i-rs_i b)(1),\qquad 0\le j\le k.
\]
At \(j=0\) the basis element is common to the three channels. The ordinary falling-factorial difference identity gives
\[
 (\tau-1)P_{i,j}= j s_i P_{i,j-1}.
\]
It follows that \((\tau-1)U_K=(U_{<k})_K\), and that the actual finite inertia index is
\[
 C_I=U_{<k}/(\tau-1)U
 \simeq R/(s_1,s_2,s_3)\ \oplus\
 \bigoplus_{i=1}^{3}\bigoplus_{j=2}^{k} R/(j s_i).
\]
In particular its exponent and length are respectively \(\ell^{a_{p,\ell}}\) and \(L_{p,\ell}\), where
\[
 a_{p,\ell}=\max_i v_\ell(s_i)+\lfloor\log_\ell k\rfloor,\qquad
 L_{p,\ell}=\min_i v_\ell(s_i)+(k-1)\sum_i v_\ell(s_i)+3v_\ell(k!).
\]
There are no Bernoulli denominators or phase corrections in this calculation. The basis change is over \(R\), not a rational monodromy normalization.

## Actual local dual restriction bound, independent of all unit phases

The primitive exact sequence \(0\to U\to J\to Q\to0\) gives the exact sequence of discrete modules. The map
\[
 (J_{\mathrm{disc}})^\tau\longrightarrow(Q_{\mathrm{disc}})^\tau
\]
is **surjective** for every \(t\). Indeed choose a rational representative \(z\) of a lift of an invariant discrete quotient element. Then \((\tau-1)z\) has integral mixed coordinates and zero top-degree-\(k\) coordinates. Its class in \(J_{\mathrm{disc}}\) thus belongs to \((U_{<k})_{\mathrm{disc}}\). Since \((\tau-1)U_K=(U_{<k})_K\), choose a rational pure correction whose difference cancels this class. This uses divisibility of the discrete module, not an integral splitting of the polynomial lattice. In particular it works for the higher mixed monomials even though \(\tau\) need not act trivially on \(Q\).

There is an exact sequence
\[
 0\to (U_K^\tau/U^\tau)\to (U_{\mathrm{disc}})^\tau
 \xrightarrow{\ \tau-1\ } C_I\to0.
\]
The right arrow sends a representative to its integral difference modulo the integral image; its surjectivity follows from the same rational image calculation. These subquotients are Frobenius-stable because Frobenius normalizes inertia (the action on the right is transported by this exact sequence, not an assumed untwisted action on its displayed presentation).

On \(U_K^\tau\) the Frobenius eigenvalues are \(p^{k+1}\) and \(p^k\) (the former on the common bottom, the latter on the two linear relations). Indeed the degree filtration and the displayed inertia difference show that the kernel has only degrees 0 and 1; Frobenius's actual unit shears do not change these diagonal weights. Thus \(F-1\) is invertible on \(U_K^\tau\), and is **surjective** on \(U_K^\tau/U^\tau\). It follows by right-exactness of coinvariants that \((U_{\mathrm{disc}})^\tau/(F-1)(U_{\mathrm{disc}})^\tau\) is a quotient of \(C_I\). Applying \(F\)-invariants to the inertia-invariant short exact sequence gives
\[
 (Q_{\mathrm{disc}})^{G_p}/\operatorname{im}(J_{\mathrm{disc}})^{G_p}
 \hookrightarrow (U_{\mathrm{disc}})^\tau/(F-1)(U_{\mathrm{disc}})^\tau .
\]
This is the actual invariant obstruction of local Tate duality (RA176/A224/AKS32), not an obstruction to an integral splitting of \(U\subset J\). Its Pontryagin dual is the entire cokernel of \(H^1(G_p,J^D)\to H^1(G_p,U^D)\), so that cokernel has exponent dividing \(\ell^{a_{p,\ell}}\) and length at most \(L_{p,\ell}\). Here one uses the positive Tate filtration: the rational \(H^0\)'s of the primal coefficients vanish and the local duality identification is exactly the one of RA176. The proof holds unchanged with the actual unit phase at every odd place and for an off-coefficient dyadic Tate chart; no constant-depth estimate or phase removal is required.

For \(t=2\) one may also take the minimum with \(v_\ell(p^{k-1}-1)\) in the exponent bound, since the rank-three quotient is a pure Tate module of weight \(k-1\). For general \(t\) the older sum-of-cyclotomic-valuations estimate remains available; take the smaller bound. The root-zero obstruction is a sub-obstruction and need not equal the full one. On an AKS27-type homotopy pullback with identical original global and root complexes the global degree-one cokernel injects into the sum of these local cokernels, exactly as in AKS32. This does not assert that every obstruction has a root-zero representative on every curve.

## All-place scalar budget on the original endpoints

At an odd Tate residue place with half-nome depth \(d\), the actual endpoint half-depths are \((d,pd,d+1)\), and \(s=(2d,2pd,2(d+1))\). At the dyadic Tate place use the actual \((d,2d+4,d+1)\) from RA180. Thus the product of the sufficient off-prime scalar factors at one odd \(p\) divides
\[
  \operatorname{lcm}(2d,2pd,2(d+1))^{(p')}\,
       \operatorname{lcm}(1,2,\ldots,k)^{(p')},
\]
where the superscript means the prime-to-\(p\) part; the first factor is exactly \((2d(d+1))^{(p')}\). The dyadic Tate analogue has logarithm \(O(\log(d+2)+k)\) as well. This follows directly by summing \(a_{p,\ell}\log\ell\); the elementary Chebyshev bound \(\log\operatorname{lcm}(1,\ldots,k)=O(k)\) suffices. For each fixed \(k\) the off-prime obstruction-length budget also satisfies the explicit estimate obtained by summing \(L_{p,\ell}\log\ell\), at most \(O(k\log(d+2)+k\log(2+k))\) per place.

Let \(h\) denote the attained logarithmic height of a primitive triple, and use only the actual Tate residue set. The usual contact identity gives \(\sum d_p\log p\le C h\) (the shift of depth at 2 only decreases the sum). Thus
\[
 |S_{\rm Tate}|+\sum_{p\in S_{\rm Tate}}\log(d_p+2)
       =O\big(h/\log(2+h)\big).
\]
For example split at \(\sqrt h\): the smaller primes contribute \(O(\sqrt h\log(2+h))\), while for the larger primes use \(\log(d+2)\ll d\) and \(\log p\ge\frac12\log h\). Include AP161's matching-prime bound \(O(k)\) summed over the matching primes; at fixed weight four RA180 supplies its sharper constant. We obtain the uniform **scalar carrying** upper bound on the actual Tate coefficients
\[
 \sum_{p\in S_{\rm Tate}}\sum_\ell a_{p,\ell}^{\rm suff}\log\ell
       =O\big(k h/\log(2+h)+k\big).
\]
In particular it is \(o(h)\) at every fixed weight, and its quotient by \(k\) is \(o(h)\) uniformly in growing weights. For fixed \(k\) the corresponding finite cokernel-length budget is \(O_k(h/\log(2+h))\). These estimates are independent of relative Kummer unit orders, including the phase orders at coefficient primes dividing \(p-1\). The unbounded RA180 example is entirely consistent: its increasing depth causes the inertia index itself to grow. This establishes a sublinear fixed-weight finite *degree-one clearing* budget where the earlier weight-only cyclotomic estimate could cost a multiple of \(\log R_*\).

**Determinant limitation.** This does not bound the full cone or make a rationally split higher gauge; the finite length estimate is not asserted sublinear after all possible growing-weight determinant multiplicities. Keep the actual quotient \(Q\), its rank and the complete \(R\Gamma(G_p,Q^D)[1]\) determinant from AKS34. Retain all matching-prime regulator contributions, dyadic potentially good reduction corrections AP159 and the original source/ideal and nonhorizontal relative terms. Neither this scalar budget nor its normalization by \(k\) proves an independent lower bound on CB100's distinguished marked degree. In particular the unmarked graded factors still cannot be used to replace the coupled relation or its real conormal. The small mixed layer and its exact AT-1 global group in AKS35 remain separate assertions.

## Exact checks

Run \`node research/additive-period-geometry/check_c33_offprime_inertia.js\` from the C branch. This checks the exact inertia Smith formula in the original monomial basis and computes the entire invariant obstruction at 22 tame models (the five AT-1 odd places for each of the three mixed filtrations, two RA180 depth examples, and five other weight/prime/phase models). The first 15 use A224/AP155's actual off-prime matrices at AT-1. For the other inputs the check concerns the specified model; no independent arithmetic realization is claimed for arbitrary assigned phases.

The finite precision is sufficient because all torsion invariants on the monomial coefficient are killed by the product of the nonzero \(p^j-1\), \(1\le j\le k+1\), by the saturated weight filtration. The inertia Smith check uses precision one higher than the proved exponent. The code performs modular Smith and kernel image calculations and verifies the returned generators. It checks both the exponent and length bounds. The proof of the bound is algebraic; the examples are independent finite checks, not its justification by extrapolation. Credit RA176/RA180 for the exact local duality and actual tame actions and AKS32–35 for the global comparison and fixed-fiber sharp obstruction.
