# AP27–AP28 — All-weight Kisin endpoint comparison

**Scope.** Local integral realization of the C classes, not the common comparison on main. AP27 is an elementary bounded matrix-product lemma applied to actual finite-height Kisin modules. AP28 uses an all-weight exactness theorem for extensions of the trivial lattice. These results concern the two rationally identified endpoints of the Frobenius-pullback module, not an unrestricted identification of Hyodo–Kato and stable Hodge metrics. No AP4 inequality.

## AP27a. A finite-height matrix lemma

Let F be a finite extension of Q_p with maximal unramified subfield F_0, Witt ring W_0, absolute ramification degree e, uniformizer pi, and monic Eisenstein polynomial E(U) of degree e. Normalize v_p(p)=1. Put S=W_0[[U]], with Frobenius acting by the Witt Frobenius sigma on coefficients and U -> U^p.

Let M be a finite free effective Kisin module of height at most r, r>=1. In a basis its linearized Frobenius has matrix A(U). There is an integral matrix B with AB=BA=E^r I. In particular A(0) is invertible over F_0. The case r=0 has trivial bounds as well.

Work on the closed disk v_p(U)>=1/e. Define
$$
 A_j(U)=\sigma^j(A)(U^{p^j}),\qquad C_j=\sigma^j(A(0))\qquad(j\ge1).
$$
All entries of A_j,C_j are integral on the disk. Since the constant term of sigma^j(E) has valuation 1 and every nonconstant term of sigma^j(E)(U^{p^j}) has strictly greater valuation there, both E(0) and the latter polynomial have valuation exactly 1. Thus the inverse matrices have entry valuations at least -r; these inverses are analytic on the entire indicated disk. The valuation of A_j-C_j is at least p^j/e, entrywise.

In the complete algebra of bounded analytic functions on this disk, form
$$
 X_m=C_1\cdots C_m A_m^{-1}\cdots A_1^{-1},\qquad
 Y_m=A_1\cdots A_m C_m^{-1}\cdots C_1^{-1}.
$$
These are inverse matrices, with X_m(0)=Y_m(0)=I. Subtract the preceding partial product, inserting respectively C_m A_m^{-1}-I and A_m C_m^{-1}-I between the preceding factors. The ultrametric inequality gives, for both increments, the valuation bound p^m/e-rm. Consequently both sequences converge uniformly to inverse analytic matrices X,Y. Define
$$
 c(p,e,r)=\max\left(0,\max_{j\ge1}\{rj-\lfloor p^j/e\rfloor\}\right).
$$
Then X and X^{-1} have operator norm at most p^c for the standard supremum norms, including at U=pi. This is the rounded-up bound for the negative part of the increment estimate, not the sum of those negative parts. The equation satisfied by X is
$$
 X\,\varphi(A)=\varphi(A)(0)\,\varphi(X),\qquad X(0)=I.
$$
It is the normalized change of basis to the constant Frobenius on the pullback module. Uniqueness among analytic solutions follows by iterating the equation: for the difference of two normalized solutions, the positive U-order forces valuation tending to infinity after substitution U -> U^{p^m}, even allowing the factor p^{rm}. Equivalently one can work on any smaller disk and use analytic uniqueness.

**Determinant.** Since E is prime in the regular local ring W_0[[U]], det A is a unit times E^a, 0<=a<=rn (n=rank M), by det A det B=E^{rn}. The determinants of the paired factors A_j,C_j have identical valuations a throughout the disk, and their ratios have unit norm. Hence det X(pi) has valuation zero: the determinants of all partial products are units, and convergence preserves that property. The endpoint comparison thus has exactly zero change in full determinant valuation, even when individual elementary divisors have nonzero valuations.

**Uniformity.** The maximum defining c occurs no later than j=max(1,ceil(log_p(er))), by the difference of successive terms (or the same bound on the unrounded expressions followed by rounding). It vanishes exactly when er<=p: use p^j>=pj. In particular c log p=O(r log(2+er)), and c is zero at all p>=er. No Tate contact depth enters this argument.

## AP27b. Meaning for actual integral endpoints

We use the established semistable Kisin theory in the covariant convention of Čoupek–Gazaki–Marmora (CGM), arXiv:2603.26035v3, 21 Oct 2026, §2–3, and the rational comparison in Gao, arXiv:1905.08555v6, §5.2–3, Theorems 5.2.4, 5.2.6 and Lemma 5.3.1. In this convention the effective weight-r module of a lattice T with weights in [0,r] is denoted M^(r)(T) in the sense used in AP25 (the effective realization, with the corresponding twist undone at the rational endpoints). In applying the construction to an extension below, r is chosen to accommodate both pure and trivial terms. Tate shifts are made by tensoring with the actual rank-one Kisin module, not by freely changing norms.

In the rational Kisin comparison the Frobenius-pullback module on the disk v_p(U)>=1/e is expressed in the constant rational semistable module, with the logarithmic/monodromy trivialization and uniformizer branch as in the usual Kisin construction. We use the comparison for **phi^*M**, whose Frobenius matrix is phi(A), and normalize its constant frame by the evaluation at zero. The change of frame is the solution of the Frobenius equation of AP27a. This is also the matrix argument in Tong Liu, *Filtration associated to torsion semi-stable representations*, Ann. Inst. Fourier 65 (2015), §2.3–2.4 and Proposition 2.9 proof. Our proof of the bound is directly on the smaller closed disk, with no small-weight requirement. It does not use a strongly divisible module equivalence in a range where it is unavailable, or integrality of N on the whole divided power module.

Write Lambda_0^phi for the actual integral zero endpoint of this pullback comparison, transported by the rational comparison, and Lambda_pi for its actual evaluation at pi in D_dR. In these rational identifications, AP27a gives
$$
 p^c(\Lambda_0^\varphi\otimes_{W_0}\mathcal O_F)
 \subseteq\Lambda_\pi
 \subseteq p^{-c}(\Lambda_0^\varphi\otimes_{W_0}\mathcal O_F),
 \qquad
 v_p(\det(\Lambda_\pi:\Lambda_0^\varphi))=0 .
$$
Here the determinant assertion means equality of determinant fractional ideals, not that there is an inclusion in one particular direction. Both maps have the stated norm bound; the saturation of any *common rational* filtered subspace inherits the inclusions, and so do the quotient lattices of a common rational filtration. This is not a claim that every integral Nygaard or Hodge graded piece of every geometric model equals such a saturation.

**Normalization warning (important for using this result).** The unshifted integral HK lattice H=M/UM and the zero endpoint of phi^*M are not interchangeable. In the rational D_st identification where the pullback is transported by the linearized Frobenius, Lambda_0^phi is the Frobenius image of H (with the stated twist convention). The native monodromy N is integral on the actual unshifted HK lattice of the log-prismatic realization (Yao, arXiv:2308.15468, Construction 5.3, Theorem 5.5 and Proposition 5.14). Its transported operator is phi N phi^{-1}=N/p under N phi=p phi N. One must retain these Frobenius and Tate factors. In particular the comparison just proved must not be used as if it were a bound of zero cost between the unshifted HK lattice and the geometric stable Hodge lattice at every good prime. For the unshifted negative-weight representation of AP22, the height condition implies p^r phi(H) subset H subset phi(H); this additional possible cost is not a sublinear all-place estimate. The effective version of the matrix lemma also holds for the actual twists, and tensor compatibility identifies the corresponding relative endpoint bounds after undoing the same rank-one twist at both ends. We do not assert identification of the whole strongly divisible S-lattice, or a new integral comparison with every semistable model. The endpoint normalization is to be matched explicitly with AP25b and GT7 before transferring a determinant statement between their frames.

## AP28a. Exact filtered lifts at arbitrary weights, including p=2

Take the actual higher Eisenstein extensions of AP19–20, with integral classes D_k gamma_{k,i}, k even, r=k+1. Locally after the appropriate semistable base change write their simultaneous integral representation as
$$
 0\longrightarrow T\longrightarrow L\longrightarrow\mathbf Z_p^s
 \longrightarrow0,\qquad T[1/p]=\operatorname{Sym}^k H^1_{\rm cov}(E)(1).
$$
The rational pure term has strictly negative Hodge degrees and strictly negative Frobenius slopes. Semistability/crystallinity of these extensions in the relevant fields was established in AP22a. In the active even-weight case we may work over Q_p itself by GT7 (the integral even symmetric power is unchanged by the quadratic twist to the Tate curve). At good places use Q_p; at the potentially good dyadic place one may use the finite Galois 3-torsion field, of degree at most 48, over which E has good reduction, as in GT7–8. These are local fields only; no global discriminant extension is charged.

The necessary all-weight exactness input is CGM v3, Proposition 3.4, Theorem 3.6, Remark 3.7 and Theorem 3.12. We use their exactness for Kisin modules of semistable integral extensions of the trivial lattice after the effective twist, **not** their small-weight strongly divisible exactness assertion outside its range. This is a recent preprint and an explicit dependency. For a rank-s trivial quotient, pull back along each coordinate inclusion, apply the rank-one theorem and use functoriality and left exactness. The resulting exact sequence of effective finite free modules has a free quotient of rank s and is split as modules (not asserted split under Frobenius or monodromy).

Let t_i be the basis vectors of the effective rank-s quotient, whose Frobenius factor is (c_0^{-1}E)^r with c_0=E(0)/p a unit. Pick lifts m_i in the middle Kisin module. Height <=r supplies f_i' in its Frobenius pullback satisfying
$$
 \Phi f_i'=(c_0^{-1}E)^r m_i .
$$
Its image in the pullback quotient is the i-th standard vector by injectivity of the quotient Frobenius. The rational filtration on the de Rham evaluation of the pullback is induced by the inverse images Phi^{-1}(E^j M) (see the rational Kisin construction, Yao Theorem 5.5, and Emerton–Gee, *Moduli stacks of étale (phi,Gamma)-modules*, Remark 4.7.1 and Appendix F.24). In particular f_i'(pi) is in Fil^r. After undoing the common effective twist this gives a lift f_i in Fil^0 of the actual endpoint Lambda_pi(L), with top coordinate exactly the i-th integral generator. The rational lift is unique because Fil^0 V=0. Exactness here is on the free Kisin modules and their endpoint evaluations; we have obtained these particular top filtered lifts by height, not invoked a general exactness assertion for every filtration step.

For comparison take the actual unshifted zero HK lattice of L, with exact top quotient Z_p^s (base extended to W_0). The height condition gives phi^{-1}H_L subset H_L on this unshifted lattice. Given an integral top lift z_i, the unique Frobenius-fixed top lift is
$$
 e_i=z_i+\sum_{n\ge0}(\phi_V^{-1})^n(\phi_L^{-1}z_i-z_i).
$$
The series converges integrally since phi_V^{-1} preserves H_V and has strictly positive slopes (iterate the semilinear map until it is linear over F_0). The equation (1-phi_V^{-1})(e_i-z_i)=phi_L^{-1}z_i-z_i proves the fixed-lift property. Thus H_L is split as a Frobenius lattice over its top quotient. The same holds for the transported zero lattice Lambda_0^phi since the e_i are fixed. At the de Rham endpoint the integral filtered lifts f_i give a module splitting. The actual rank-one trivial endpoint lattices agree under the untwist.

By AP27b, now in the same rational semistable/de Rham identification and branch,
$$
 u_i=f_i-e_i\in
 p^{-c}(\Lambda_0^\varphi(V)\otimes\mathcal O_F)
 \ \cap\ p^{-c}\Lambda_\pi(V).
$$
Indeed at each endpoint the two lifts lie respectively in that lattice and in its p^{-c} enlargement; intersect with the rational kernel, using exactness of the pure endpoint. There is no need to square the loss just to bound this difference. This is an all-coordinate estimate for the actual filtered-splitting difference, not just its Kummer quotient. It is depth-free and effective in p,e,r. It does **not** assert all coordinates are integral in the unshifted Tate eigenbasis or that the small-prime geometric model lattice is identified with it. The two comparison inclusions remain true for the pure part. At potentially good wild places the intrinsic N is zero after good reduction; the same endpoint comparison and splitting estimates apply, with e<=48.

## AP28b. Aggregate loss and normalized local monodromy

For the even weights k<=K of AP20, r=k+1, the above choice of local fields has e=1 except possibly at 2 where e<=48. Consequently
$$
 \sum_p c(p,e_p,r)\log p=O(r^2\log(2+r)),
 \qquad
 \sum_p\max_{k\le K} c(p,e_p,k+1)\log p=O(K^2\log(2+K)).
$$
The elementary estimate counts at most r primes below r, with the separate dyadic bound; it does not count raw inverse Frobenius costs at all good primes as zero. The total comparison cost across all weight blocks (rather than the operator norm of the direct sum) is O(K^3 log(2+K)). A bound obtained by clearing all columns, counting their ranks, is O(K^4 log(2+K)); the actual full endpoint determinant correction is zero. At the growing cutoff K=O((1+h)^{1/5}) these errors are sublinear.

On the actual unshifted HK lattice the normalized active monodromy N/d'_p has operator loss at most v_p(d'_p) log p, by HK integral monodromy. On its transported zero endpoint use the transported operator (N/p)/d'_p, with precisely the same bound. Conjugating to the de Rham endpoint with the two inclusions costs at most an additional 2c log p. Thus in these specified endpoints and for these normalized operators the sum is at most
$$
 \log M'+O(K^2\log(2+K)),\qquad
 M'=\operatorname{lcm}_{p:d'_p>0}d'_p .
$$
Together with the independent AP20 coefficient denominators log D=O(K^2 log(2+K)), this is O(sqrt(1+h)) in direct-sum operator norm at that cutoff. This is a substantial independent estimate on the **specified finite comparison and normalization losses**, now including the small-prime and wild potentially good endpoints. AP25c's non-effective fixed-weight bound is no longer needed for these actual endpoint losses. For the original untransported operator one must explicitly include the Frobenius factor; it is not silently discarded. Higher iterates also require the corresponding powers of the bounds and the weight-dependent factorial denominators. We have not proved that these operator estimates alone bound the carrying determinant of the canonical small-prime columns in a stable Hodge metric.

## AP28c. Boundary of the result

- The full endpoint determinant comparison is volume-preserving. It does not manufacture the missing negative finite-height contribution h-h_infty for balanced triples.
- The all-weight splitting bound is on Kisin endpoint lattices of the genuine integral extensions. Matching these to the geometric pure and extension Hodge norms, including the small-prime carrying determinants and the Frobenius normalization, is a separate task.
- No ordinary global Galois monodromy morphism, global relative correspondence or AP4 inequality is constructed. AP26 and GT9 still rule out the proposed ordinary morphisms. Main's CB9–12 common comparison and the independent relative weight-changing operation are outside the scope of this round. In particular one must not add the negative real regulator covolume to an invented negative finite determinant or equate h_infty with h.

### Literature and verification

CGM v3 (arXiv:2603.26035) supplies the all-weight exactness for trivial-quotient extensions; its proof is not independently reviewed here. The rational comparisons and integral HK inputs are as specified above; see also H. Yao, arXiv:2308.15468, Theorem 1.1 and Construction 5.3, Theorem 5.5, Remark 3.10, Proposition 5.14, for the log-prismatic realization including p=2. The elementary matrix argument is derived in AP27a. It was checked by exact finite arithmetic for sample finite-height polynomial matrices, including an example attaining c=2 at (p,e,r)=(2,1,3). Those tests are not computations in period rings or independent verification of the cited integral comparison theorems. See CP-C07 for ranges and hashes.
