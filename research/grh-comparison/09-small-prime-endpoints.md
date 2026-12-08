# Arbitrary-weight local endpoint comparison (GT14–GT16)

Track F0.5c-D, common local interface to A and C. This note uses a recent preprint as an explicit theorem input; it is not an independent proof of that theorem. The endpoint lattices below are the actual Breuil–Kisin module endpoints, not an asserted identification with every geometric model of integral Hyodo–Kato or syntomic cohomology.

## GT14. Filtered splitting of the Nygaard module

Fix a finite extension K of Q_p with ramification index e, residue Witt ring W, uniformizer pi, Eisenstein polynomial E, Sfrak = W[[u]], and Frobenius phi(u)=u^p. Use the positive Hodge–Tate weight convention of Čoupek–Gazaki–Marmora (CGM). Let T be a semistable lattice with weights in [1,r], and L an actual extension of Z_p by T whose rational representation is semistable.

**Input:** CGM, [Exactness property of Breuil–Kisin functors and Bloch–Kato Selmer groups, v3](https://arxiv.org/pdf/2603.26035v3), Theorem B / Theorem 3.6 and Remark 3.7. Their exactness for extensions of the trivial lattice has no small-weight bound and includes p=2. In the crystalline case see also Appendix A.2, A.8–A.9. We use the unshifted covariant modules in their conventions.

Write M for the unshifted Breuil–Kisin module, P=phi^*M, and A:P[1/E] -> M[1/E] for linearized Frobenius. Exactness gives actual free integral modules with quotient the trivial module; choose compatible bases, so the pure module is a direct summand as an underlying module and the quotient of A is 1. The height bounds give

    M ⊂ A(P) ⊂ E^(-r) M,
    E^(-1) M_T ⊂ A_T(P_T).

In particular A^(-1) is integral and A_T^(-1) is divisible by E. Define the Nygaard filtration by Fil^i P = P ∩ A^(-1)(E^i M). Choose an integral m in M lifting 1, and f=A^(-1)m. Then f is an integral Fil^0 lift of the quotient generator. The quotient filtration is exactly E^max(i,0) Sfrak, since A is 1 on the quotient and the lift can be multiplied by that power. The kernel filtration is the original pure filtration because M_T is an underlying direct summand. Consequently

    P = P_T ⊕ Sfrak f

is a filtered splitting, with the trivial Nygaard filtration on the second summand. In particular reduction at E=0 preserves this splitting and strictness of the induced filtration. This is a deduction from CGM exactness, not a new unconditional proof of exactness of their functor.

For crystalline representations CGM Appendix A.2 gives the identification with the filtered evaluation, and A.8–A.9 give the actual crystalline/syntomic F-gauge extension comparison. For semistable representations, the rational Fil^0 assertion needed here also follows by duality from the rational filtered Breuil comparison (see T. Liu, [Compatibility of Kisin modules for different uniformizers](https://www.math.purdue.edu/~tongliu/pub/compatible.pdf), Theorem 2.3.2 and Lemma 3.1.1). On the dual effective module the rational Fil^1 at pi is the evaluation of the rational Nygaard Fil^1: the latter is the kernel condition A_dual(y)=0 modulo E, and any vector satisfying that condition lifts modulo E to a vector in the rational power series module with A_dual(y) divisible by E. Equivalently, in the rational filtered Breuil module the Fil^1 condition at pi is the Fil^1 evaluation condition, since N sends into Fil^0, the entire effective module. The perfect localized pairing intertwines Frobenius, so A(f) integral and A_dual(y) divisible by E imply the pairing of f and y is divisible by E. Thus f at pi lies in rational Fil^0 on the unshifted representation. It is the unique Fil^0 lift of 1, since the pure rational Fil^0 is zero in this convention.

This argument concerns this endpoint and its rational filtration, not strictness of every integral monodromy filtration. For a finite free trivial top quotient, apply the construction to each pullback of a basis generator of that quotient. The resulting lifts give the same underlying integral splitting.

## GT15. Effective comparison of the two actual endpoint lattices

In the chosen compatible bases the semilinear Frobenius on P has matrix B(u)=phi(A)(u), where phi is applied entrywise. Set P_0=P/uP and P_pi=P/EP. Their rational comparison is normalized at u=0. At zero, B(0)^(-1) is integral, with pure block divisible by p; iteration of inverse Frobenius on a lift of 1 converges to the unique Frobenius-fixed lift of 1 in the actual lattice P_0.

Here is an effective estimate for transport from zero to pi. Work in the Banach algebra of analytic functions on the closed disk |u|_p <= p^(-1/e) (after scalar extension if needed), with its Gauss norm. We use |p|_p=p^(-1). For j>=0, phi^(j+1)(E) has absolute value p^(-1) on the disk, because its constant term has valuation 1 and all the other terms have strictly higher valuation. Thus the Gauss norm of phi^j(B) is at most p^r, and that of its inverse is at most 1.

Put

    Q_N(u)=B(u) phi(B)(u) ... phi^(N-1)(B)(u),
    C_N(u)=Q_N(u) Q_N(0)^(-1),     Q_0=C_0=1.

Then

    C_(N+1)-C_N
      = Q_N(u) phi^N(B(u) B(0)^(-1)-1) Q_N(0)^(-1).

The numerator of B(u)B(0)^(-1)-1 after clearing phi(E)^r is integral with zero constant term. Hence the norm of the displayed difference is at most p^(r(N+1)-p^N/e). For the inverse sequence, use

    C_(N+1)^(-1)-C_N^(-1)
      = Q_N(0) phi^N(B(0) B(u)^(-1)-1) Q_N(u)^(-1).

Here clearing p^r in the middle factor gives the same integral zero-constant-term estimate. The two sequences converge uniformly to mutual inverses, and C(0)=1 and C(u)=B(u) phi(C)(u) B(0)^(-1). This normalized analytic solution is unique: iterating the same equation for the difference of two normalized solutions bounds that difference by a constant times p^(rN-p^N/e). The argument is valid for p=2.

The rational specialization used here is the usual Frobenius-equivariant comparison normalized at zero: for crystalline modules, see Kisin, [Crystalline representations and F-crystals](https://people.math.harvard.edu/~kisin/dvifiles/lr.pdf), Theorem 1.1.2, and Cais–Liu, [On F-crystalline representations](https://www.math.purdue.edu/~tongliu/pub/F-crys2.pdf), Remark 4.2.5. For semistable modules use the rational filtered Breuil comparison of Liu, Theorem 2.3.2 and Lemma 3.1.1 cited above, on the effective dual, with the fixed uniformizer and associated logarithmic convention. Its constant D_st section is Frobenius equivariant, normalized at zero; on the disk the divided powers E^m/m! have norm at most 1, so the rational Breuil coefficients converge there. Duality and uniqueness identify the normalized comparison with C. At pi the comparison is to D_dR with that convention. In particular no unspecified comparison matrix is chosen to force a desired height.

Define the nonnegative integer

    b(p,e,r)=ceil(max(0, max_(j>=0) (r(j+1)-p^j/e))).

The two norm bounds on C(pi) and its inverse prove

    p^b P_pi ⊂ C(pi)(P_0 ⊗_W O_K) ⊂ p^(-b) P_pi.

This is a full endpoint lattice comparison, for the extension as well as the pure part. The unique integral Frobenius lift from P_0 transported to P_pi and the integral Fil^0 lift of GT14 differ in p^(-b) times the pure endpoint lattice, because their quotient images agree and the underlying integral sequence is exact. The same estimate in the other direction follows using C(pi)^(-1).

The maximum in b is effective: successive differences are r-(p-1)p^j/e, so stop at the first j with (p-1)p^j>=er. In particular at fixed bounded e the cost b log p is O(r log(r+2)+log p); no contact-depth parameter occurs. The estimate is for integral Breuil–Kisin endpoints. It does not assert that monodromy on a particular integral semistable model has exactly the same lattice, or that all integral comparison functors outside the stated inputs are exact.

## GT16. Application to the small primes and the wild potentially good case

For the even-weight Eisenstein extensions considered in GT7–GT8, at an active prime the even symmetric power descends as the actual Tate coefficient representation on the original local base, including p=2, with no quadratic splitting needed. Rational semistability follows from the Tate extension analysis of AP22/GT7. Thus GT14–15 remove the small-weight limitation for the specified endpoint lattices. The negative Tate-weight slopes of the pure representation in the D_cris convention, the trivial-quotient extension calculation, and the positive Hodge–Tate weight interval used here are the same conventions as GT7 after twisting/duality; r=k+1 suffices.

At good primes (including potentially good at 2 after good reduction), the dimension argument of AP22 gives H^1_f=H^1 for the pure even-weight coefficient: Fil^0=0 in this convention on D_dR, no invariant vectors of the dual Tate twist by Weil weights, and the local Euler characteristic and Bloch–Kato dimension formulas agree. Thus the actual extensions after restriction to the good-reduction field are crystalline. In the potentially good dyadic case one can use Q_2(E[3]), a Galois field of degree at most 48, by the already used good-reduction criterion in DSR1/GT8. Apply CGM Appendix A.8–A.9 over that field at p=2: this gives actual crystalline extension F-gauges and the integral filtered endpoint construction above, not just a rational filtration estimate. The endpoint comparison cost uses e<=48. This does not claim that every one of these F-gauges is a descended integral geometric F-gauge of the original bad model. On rational invariants one can take intersections of conjugate lattices; uniqueness of the quotient lifts makes their rational descent compatible. An identification of that descent with the desired common absolute geometric lattice still needs proof.

At primes p>k+2 the previous large-prime estimates remain available. At the remaining primes p<=k+2, e<=48 and r=k+1 give an additional aggregate log-operator budget O(r^2 log(r+2)) per weight by even the crude bound counting all integers up to k+2. Summing to K_* gives O(K_*^3 log(2+K_*)), sublinear at the AP20 cutoff. This bound is for comparison of the stated endpoints on the actual extensions, with the indicated base field at the potentially good prime; it does not bound an unconstructed global regulator map.

**Remaining gate.** Compare these actual integral realizations and rational monodromy identifications to the geometric collision-direction division CB13–15 and to a genuinely relative CGZ operation GT11–13. In particular the canonical integral geometric descent at the original wild potentially good dyadic model and a full compatible absolute filtered comparison remain open. No AP4 claim follows from endpoint comparison alone.
