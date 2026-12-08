# 62 — Exact local capacity suprema for the rational-iteration germ

**Status:** proved. The repeated-pullback construction improves Chapter 57 to an exactly neutral limiting budget and proves a sharp obstruction to any further capacity improvement of this same germ within the adapted-domain hypotheses. It is not a positive capacity gain or a proof of abc. Track F0.5c-B.

Use the actual germ of Chapter 57:
$$P(t)=\frac{At^d}{1-t^d},\quad G(t)=\sum_{j\ge0}P^{\circ j}(t),\quad A\ge2,\ d\ge2,$$
with integer A,d. Its integral formal graph is A-analytic and the real repelling-fixed-point argument there proves nonalgebraicity. We retain the identical common germ, not a prime-dependent family of germs. Put u=1/t and
$$Q(u)=\frac{u^d-1}{A},\quad Q_n=Q^{\circ n},\quad D_n=d^n,\quad l_n=(D_n-1)/(d-1).$$
The polynomial Q_n has degree D_n and leading coefficient A^(-l_n), by induction.

## NC1. Repeated actual meromorphic continuation

For a finite place p, set
$$\Omega_{p,n}=\{t: |Q_n(1/t)|_p>1\},$$
including zero. This is the complement of the nonempty affinoid polynomial sublevel set in the u coordinate. At good p (p does not divide A) it is exactly the open unit t-disk. In general the polynomial sublevel set over the completed algebraic closure is a finite union of closed disks: factor the polynomial and choose a nearest root, so that the product of distances at a point is determined by the distance to that root and the finitely many root-to-root distances. Equivalently this is the usual affinoid polynomial lemniscate. The open exterior contains the marked point and is connected (over the completed algebraic closure it is the complement of finitely many disjoint closed disks). One may also use Bost–Chambert-Loir Remark 5.14 on the component containing the mark. The domains are defined over Q_p. At every p, |u|_p>1 implies |Q(u)|_p>1, hence they are nested in n.

The exact functional identity
$$G(t)=\sum_{j=0}^{n-1}P^{\circ j}(t)+G(P^{\circ n}(t))$$
gives meromorphic continuation on the whole indicated open: the final argument belongs to the unit disk, where G converges, and the preceding terms are rational functions. There is no assumption that the first n iterates lie in the initial disk. With capacity radius equal to the inverse of the norm of d/dt, Bost–Chambert-Loir Example 5.12, equation (5.13), gives
$$\rho_{p,n}=|A|_p^{-l_n/D_n}.$$

At infinity choose R=4A, and set
$$\Omega_{\infty,n}=\{t:|Q_n(1/t)|>R\}.$$
If |u|>R, then |Q(u)|>=(|u|^d-1)/A>=|u|^d/(2A)>2|u|. The complex series for G(1/u) therefore converges uniformly on compact sets there, and the same finite-iterate identity gives actual meromorphic continuation throughout Omega_infty,n. These sets are nested, conjugation invariant, and their complements are nonpolar compact polynomial lemniscates in the u plane. Their exterior has no bounded connected component, by the maximum modulus principle applied to Q_n; it contains the mark u=infinity.

The Green function of this exterior with pole at u=infinity is D_n^(-1) log(|Q_n(u)|/R); it is harmonic, zero at the boundary, and has the prescribed logarithmic singularity. Taking its regular part in t=1/u gives
$$\rho_{\infty,n}=A^{-l_n/D_n}R^{-1/D_n}.$$
Together these are adapted adelic tubes (the finite complements are affinoid, the infinite complement nonpolar, and the standard model tube occurs outside the primes of A). Thus their total degree is exactly
$$\boxed{\sum_v\log\rho_{v,n}=-\frac{\log(4A)}{d^n}.}$$
For each fixed n the degree is negative; for increasing n it tends to zero, with explicit geometric decay even when d is fixed. This strengthens the original one-step estimate and does not rely on treating its negative deficit as a positive gain.

## NC2. The exact supremum at every place

The constructed radii converge to
$$\rho_{p,*}=|A|_p^{-1/(d-1)},\qquad
\rho_{\infty,*}=A^{-1/(d-1)}.$$
Their sum of logarithms is zero by the product formula. We claim these are the precise suprema among individual domains in the class of Bost–Chambert-Loir adapted local tubes carrying the same germ meromorphically, containing the mark, with the required nonempty affinoid or nonpolar complement and archimedean conjugation invariance.

Suppose a single such domain at a place w has radius strictly greater than rho_w,*. Use this domain at w and the constructed domains at every other place. The modified collection is still adapted: it differs from one of the above adelic tubes at just one place and still carries G. Its total degree converges to the strictly positive log ratio of the two radii at w. For all sufficiently large n its degree is positive. Theorem 7.9 of Bost–Chambert-Loir then forces the original common germ to be rational, contradicting Chapter 57. Thus no such local improvement exists, and the sequence of actual domains proves the lower supremum inequality.

This determines the capacity profile without claiming that the union of the increasing domains itself satisfies the affinoid or compact-complement hypotheses. It excludes positive net capacity for this particular G even by more ingenious local meromorphic continuation. A new arithmetic-dependent identity producing a *different* common germ would be required for a useful conductor-sensitive strategy. At equality the rationality theorem has extra hypotheses; we do not use it at zero degree.

References: J.-B. Bost and A. Chambert-Loir, [Analytic curves in algebraic varieties over number fields](https://arxiv.org/abs/math/0702593v3), Example 5.12 (p.31), Definition 5.16 (p.35), Theorem 7.9 (p.48). We use the classical rationality criterion at strictly positive degree only. The polynomial coefficient calculation was independently checked in 36 exact cases (see computations/check_iteration_neutral.py); the proof covers all integers A>=2,d>=2,n>=1.
