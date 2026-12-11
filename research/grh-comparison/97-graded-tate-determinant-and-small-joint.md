# AKS34–35 — Exact graded Tate determinant across coefficient primes and the sharp first mixed-layer comparison

CP-078. Base CP-077 92e672e1e732db10de6f344844d8217245a28688. Credit E23/RA181 for the exact off-coefficient determinant, C32/AP161 for the primitive mixed-degree subobjects, E23/RA180 for the sharper matching local duality and the off-prime counterexample, and AKS32 for the root-zero method. The results here concern the **actual free auxiliary quotient** of the ordinary joint coefficient and specified graded determinant frames. They do not prove the independent CB100 marked-degree bound.

## AKS34. Complete the matching-place determinant in explicit Tate exponential coordinates

At an active Tate residue p let H be the original common-bottom joint Kummer coefficient, U the three pure channels with common bottom, and J_(<=t) the actual AP161 primitive subobject of Sym^k H(1), 2<=t<=k. Set Q_t=J_(<=t)/U. It has a saturated bottom filtration with free Tate-graded multiplicity lattices

$$
\operatorname{gr}_j Q_t\simeq \mathbf Z_\ell(n_j)^{m_j},
\qquad n_j=k-j+1,\quad m_j=\binom{j+2}{2}-3,\quad 2\le j\le t .
$$

These actual graded bases use the original labeled top monomials and the common bottom, and are unchanged by bottom shifts of lifts. They do not split the Galois representation. By the primitive inclusion, the local comparison cone is RΓ(Q_p,Q_t^D)[1], where D is the Tate dual. Local derived Tate duality over Z_l identifies its determinant line with det RΓ(Q_p,Q_t): dualization inverts the determinant, the duality shift is even, and the subsequent shift [1] inverts it again. Equivalently use the exact finite-coefficient duality and its integral perfect local-cochain limit. This retains torsion and all free cohomology, rather than equating a clearing factor with a determinant.

Use the determinant isomorphisms of the actual filtration triangles to specify the following rational trivializations. For each Tate factor at the matching prime p use its canonical Tate-normalized de Rham coordinate in the Bloch–Kato exponential for n>=2. For n=1 use the valuation of p, the usual principal-unit p-adic log coordinate and the local H² trace. At a nonmatching prime use the canonical acyclic trivialization for n>=2; for n=1 use valuation and H² trace, equivalently the dual unramified cancellation used in RA181. Tensor with the determinant of the actual graded multiplicity bases. These are explicit local coordinates, using no chosen splitting of the extension and no metric from the distinguished arithmetic line. They are **graded determinant frames**; an identification with an independently defined global motivic determinant realization of the ungraded supported coefficient would require a further comparison. Off the coefficient prime they agree with the RA181 rational trivialization for the full quotient: the only nonacyclic grades are the weight-one primal grades (dual weight zero), and their identification via the exact filtration and unramified Frobenius fixes the rational line.

### Matching coefficient prime: the missing exponential factor

Use the exact formula of Matthias Flach, Achim Krause and Baptiste Morin, *The de Rham and the syntomic logarithm*, [arXiv:2603.21471v1](https://arxiv.org/abs/2603.21471v1), Theorems 1.1.1 and 7.2.3 (PDF pp.3,80–81, actual statement and page images checked). For K=Q_p and n>=2 it identifies det^{-1} RΓ(K,Z_p(n)) in the exponential coordinate with the lattice factor (1-p^{-n})^{-1}(n-1)!. This formula includes the integral cohomology torsion in the determinant. Thus in our **non-inverted** primal determinant convention its exponent is

$$
e_{p,p}(n)=-n-v_p((n-1)!).
$$

For n=1 no appeal to that theorem's n>=2 statement is necessary: Kummer identifies H¹ with the completed multiplicative group. The valuation direction is integral and primitive, the principal logarithm lattice is pZ_p at odd p and 4Z_2 at two, the torsion is zero at odd p and has order two at two. H² is the integral local trace lattice. Consequently the determinant exponent (inverse free H¹ determinant and positive H¹ torsion factor) is -1 at every matching p, also agreeing with the displayed formula.

By determinant additivity on the actual saturated Tate filtration, this proves the exact matching local comparison exponent

$$
E_{p,p}(k,t)=-\sum_{j=2}^{t}m_j\big(n_j+v_p((n_j-1)!)\big).
$$

There is no need to assert a local epsilon-isomorphism for the whole mixed representation to use this specified graded determinant frame. In particular FKM Remark 7.2.3 explicitly leaves a more general extension to prismatic F-gauges for future work; we do not claim that result. The exact free matching-place regulator of the **marked readout** remains different from this full cochain determinant. In a finite extension K the FKM n>=2 formula includes q^n, (n-1)!^[K:Q_p] and the discriminant term; we do not drop those terms when comparing to a ramified good-field frame. Our displayed matching exponent uses precisely Q_p.

### Off-coefficient primes and all-coefficient finite line

For completeness the elementary Tate calculation at p!=ell gives the non-inverted primal determinant exponent

$$
e_{p,\ell}(n)=
\begin{cases}
v_\ell(p-1),&n=1,\\
v_\ell(p^n-1)-v_\ell(p^{n-1}-1),&n\ge2.
\end{cases}
$$

Indeed unramified Frobenius on the coefficient has eigenvalue p^n; on inertia H¹ it has eigenvalue p^(n-1). The continuous two-step unramified/inertia cochain computation is exact, with wild and prime-to-ell inertia cohomologically irrelevant. For n>=2 the rational complex is acyclic, H¹ torsion has the first length and H² the second. For n=1 the free valuation/trace directions cancel in the stated rational frame, and the unramified torsion remains. Additivity gives exactly RA181's full formula after telescoping. This also accounts for the smaller AP161 subobjects; do not use full-joint multiplicities on a smaller quotient.

For each fixed p form the **indexed rational determinant line** by using the indicated coordinate 1 for the determinant at every coefficient prime. This is a line with specified finite lattices obtained from the actual graded cochain determinant coordinates. The primes occurring in its rational scalar are finite, so the intersection lattice exists. This indexing by grades is not an identification of the entire local cohomology groups over different coefficient primes. The exact rational lattice generator, up to sign, is

$$
F_{p,k,t}=
 \prod_{j=2}^{t}
 \left(\frac{p^{n_j}-1}
 {d_{p,n_j}\,p^{\,n_j+v_p((n_j-1)!)}}\right)^{m_j},
\qquad
d_{p,n}=
\begin{cases}1&n=1,\\p^{n-1}-1&n>1.\end{cases}
$$

This follows by summing the off-p valuations of the rational numbers p^n-1 and adding the actual matching exponent. It includes the full torsion and free graded determinant factors in the specified frames. Taking the product over active Tate residue primes with R_* their product gives

$$
\sum_{p\ \mathrm{active}}\log F_{p,k,t}
 =-B_{k,t}\log R_*-\sum_{p\ \mathrm{active}}\sum_{j=2}^{t}
            m_jv_p((n_j-1)!)\log p
      +O\!\left(r_{k,t}\sum_{p\ \mathrm{active}}1/p\right),
\quad
B_{k,t}=\sum_{j=2}^{t}m_j(n_j-1),\quad
r_{k,t}=\sum_{j=2}^{t}m_j.
$$

The error follows by expanding log(1-p^-n), with an absolute bound by a constant times 1/p for every n>=1. The factorial term is bounded in absolute size by sum_j m_j log((n_j-1)!) and is explicit. For fixed k the reciprocal sum is O(log(2+h)) using sum log p<=3h and splitting at h; this estimate does not require analytic prime distribution.

At weight four the full quotient has multiplicities (3,7,12), n=(3,2,1). Its matching exponent is -35-3 v_p(2); its rational all-coefficient generator is

$$
F_{p,4,4}=\frac{(p^3-1)^3(p^2-1)^4(p-1)^5}
                  {p^{35+3v_p(2)}}.
$$

For the rank-16 first mixed layer the only extra grade has multiplicity three and n=3, giving matching exponent -9-3v_p(2) and

$$
F_{p,4,2}=\left(\frac{p^3-1}{(p^2-1)p^{3+v_p(2)}}\right)^3 .
$$

Thus the leading signed **log lattice factors** are -13 log R_* for full and -6 log R_* for first mixed layer. If one equips these auxiliary indexed rational lines with the independently specified unit real norm, their degrees have opposite sign. This is a completely accounted finite comparison in these particular determinant coordinates, not a favorable sign asserted for the original higher supported coefficient or the compact-support marked line. For growing k the explicit B and factorial sums must be retained. In particular for the first mixed layer B=3(k-2), while the full quotient has higher polynomial growth; no uniform negligible free-quotient cost follows from the depth-free clearing bound. This fills the specific matching graded determinant accounting gap of RA181.

### Why this still does not prove CB100

These determinants depend on the weight, active support and the indicated multiplicity lattices; their numerical exponents do not detect the actual additive marked relation or its real conormal. The determinant of the primitive auxiliary comparison is not the distinguished degree-two evaluation line. An independent unit real norm here does not produce a nonzero affordable map to CB100. More precisely apply the full compact-support dual evaluation (index I=1) and CB100 real point-complex metric to the fake-relation negative control BP1 of CP-F01 wherever the AP70 indexed mixed construction is made with those rational marks. There the underlying curve, pure regulator eta and fixed active coefficient data are unchanged, whereas log covolume of the fake modified marked line tends to -infinity linearly. CB100's identity therefore makes the dual marked degree tend to -infinity as well. If a smaller nonzero boundary evaluation is used, its nonnegative index can only decrease this degree. A map from a fixed independently bounded auxiliary degree line to the fake marked dual line must have total positive log operator budget at least the degree difference, by the product formula. Thus a uniform cheap estimate relying only on these unmarked finite determinant factors and pure Hodge data cannot establish the desired bound on that larger uncoupled category. The actual relation/KS coupling is essential. This extends BP1's calibration to the present degree-two approach; it is not a counterexample for the true arithmetic addition relation.

## AKS35. Exact smallest tested primitive mixed-layer carrying on the fixed fiber

Use AP161's J_(<=2) of rank16 at weight four and coefficient 2 on AT-1 (original root and both endpoints, original uncarried bottom). Its primitive quotient over U has rank three; the full rank35 remains available when higher mixed directions are needed. Independently extend AKS32's root-zero invariant calculation to J_(<=t), t=2,3,4. For each t put R=T_* (original root channel), W_t=J_(<=t)/R, A=U/R, Q_t=J_(<=t)/U. These are all actual free Galois lattices. The exact formulas of AKS32 give the dual obstruction quotient inv(Q_t,div)/im inv(J_(<=t),div) and its root-zero sub-obstruction by replacing J_(<=t) with W_t. All use the actual AP155 action matrices (including the finite unit phase at 5,17) and the A146 dyadic translations.

At t=2 the full and root-zero groups agree at every place; they are zero except at 5 (C2²) and 17 (C4+C2). Because all obstruction classes occur with root restriction zero, the global relative H¹ comparison cokernel is the entire direct sum, with no residual global localization ambiguity:

$$
\boxed{C_4\oplus C_2^3.}
$$

This is the exact group, length five, exponent four, not only the sufficient clearing bound of AP161. The actual global homotopy pullback argument is the one of AKS32: root-zero local H¹ classes lift with zero global component and a matching homotopy; the global cokernel injects into the local sum. At t=3 the root-zero groups have lengths 4,1,3,1,4,1 in place order 2,3,5,7,17,43; the full lengths are 5,1,4,1,4,1. Thus the corresponding global group is C4²+C2^(10+s), 0<=s<=2, with exact exponent four. The extra quotient at 2 and 5 is split abstractly (at 2 use AKS32's argument, at 5 it is elementary abelian). At t=4 reproduce AKS32, including its two unresolved global bits. The computations use modulus 2^24, on the pinned dyadic exponent representatives modulo 2^14; all invariant pivots are at most 9, so the supplied true action precision is sufficient. Indeed the actual action matrices agree modulo at least 2^14; perturbations at that precision cannot change a full-column-rank Smith calculation of invariant groups with maximal pivot <=9, nor their projected groups: each kernel in Q2/Z2 is killed by 2^9 and is computed exactly in that subgroup. Direct substitution is checked.

The rank16 coefficient contains the actual quadratic mixed monomials b^(k-2) X_i X_j. Their relative derivative is b^(k-1)(X_j dlog q_i+X_i dlog q_j) in the covariant positive-connection convention of AP63b. It lies in the original pure channel sum. The integral Galois action expands with the actual two linear shears and their product, so this is a genuine first mixed-layer correction, not an artificially added row. Nevertheless neither its smaller determinant nor its exact clearing justifies replacing the full higher moment/secondary diagram: higher mixed monomials and the nonhorizontal relation jets may be required. All omitted quotient cochains must be included in any comparison. RA180's off-prime counterexample also prevents extending the fixed-fiber exponent four to an arbitrary triple by this calculation.

Verification: CP078's checker independently replays the 18 local filtration cases, 2,716 generator rows and 1,164 returned modular kernel generators. It checks the signed rational determinant factor arithmetic separately, not the FKM theorem or a supported global realization.
