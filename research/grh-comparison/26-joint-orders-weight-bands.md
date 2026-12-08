# CP-054 / CB44–45 — Joint exterior orders and simultaneous weight bands

We use the genuine indexed quotient and marked kernel of CB38--41, with the growing real-rank comparison CB42--43. All three channels are assumed active. No estimate below assumes abc. The remaining exceptional inverse costs, full integral higher filtered realization, and the independent lower bound on the same target are not solved. In the statements requiring the explicit higher parameters, those parameters are **conditional on certification of GT28 or another AP47 replacement**. The first lattice calculation itself needs no such assumption.

## CB44. A bottom-dominance formula for the joint order

Let p>k+2 be an odd active prime, with the good weight-normalization conditions of CB39. Retain the actual integral zero-valuation cohomology lattice L=L_p, selected direction X, even-row direction Z=C_0+A_Z, and marked kernel H=X-uZ, with v_p(u)=d>0. Here d=v_p(t), and C_0 is the actual bottom cyclotomic class with its signed scalar. All orders refer to the indicated integral-image lattices, not to the valuation of an unnormalized period coefficient.

The intersection of the rational bottom line with L is saturated of rank one. Write L_b for it, and pi:L->L/L_b. At these good primes the exact pure filtration cohomology sequence identifies the quotient lattice with the truncated cohomology image, so its order is a genuine truncated order. Assume C_0 !=0, and let
    nu=ord_L C_0,
    s=ord_L X,
    s'=ord_{L/L_b} pi(X).
The top projected logarithm of X makes s' finite. In this normalization 0<=s<=s'<=d-1. If
    A_Z belongs to p^(nu+s'-s+1) L,                     (44.1)
then X and Z are rationally independent, the local quotient map is nonzero, and its exact inverse order (in the unmodified quotient lattice, equivalently in the reduced comparison of CB38) is
    b_p^quot = nu+s'-s.                                (44.2)

Proof. Extend a primitive generator B of the saturated bottom intersection to a basis of L. The wedge X wedge C_0 has exact order nu+s' in wedge^2 L: its components in the complement are the coefficients of pi(X) times the bottom scalar. The wedge X wedge A_Z belongs to p^(nu+s'+1) wedge^2 L by (44.1). Therefore X wedge Z has exact order nu+s', with no cancellation at that order. CB39 identifies ord_L H=s and gives ord_wedge(X wedge Z)=s+b_p^quot, proving (44.2). This also records the primitive marked kernel and the full two-direction determinant, not just individual class orders.

The needed bottom dominance can be certified without higher period formulas. By CB29/A107 applied to every actual even-index positive-order term of CB39, a sufficient condition for (44.1) is
    2d > (p^N + kp)/(p-1),    N=nu+s'-s+1.
The actual truncation and bottom orders are accessible in principle by A119/A129's finite criterion (the general joint field algorithm is not yet implemented). This criterion is sufficient, not necessary. It uses actual moment identities, good normalization, and the exact filtered quotient; it does not assert a global bound on N or on the exceptional set.

### Deep diagonal case, conditional on explicit higher parameters

Suppose in addition that q=t^2 is a p^M-th power in Q_p, M>=k+1, in the exact diagonal integral-lattice case CB25/A101. Assume the explicit intrinsic higher parameter formula (AP38/AP42b, or the modern replacement GT28) has been certified for these classes. At the good normalization primes, all coordinates of X in the specified Hodge frame have valuation d; the positive part of Z has all coordinates of valuation at least 2d. These statements follow from the first nonzero term of the odd and even positive series, respectively, and their divisors and factorial factors at p>k+2. The exact integral Hodge-coordinate lattice here is the direct sum with factors p^(j+1), 0<=j<=k, with its bottom saturated. Thus
    s=d-k-1,   s'=d-k,
    ord_L A_Z >= 2d-k-1.
In particular if 2d-k-1 >= nu+2, (44.1) holds and the exact answer is
    b_p^quot=nu+1.
This includes the primitive-bottom case with inverse cost exactly log p, not a cost proportional to d. It is an exact conditional calculation in the actual diagonal regime, not a claim that general Kummer parameters have diagonal integral lattices. It does not erase the order of the marked relation or the separate pure-coefficient enlargement index.

## CB45. Simultaneous weight bands with a small ordinary inverse budget

There is a useful height-dependent selection of an entire band of weights, rather than a different weight at every prime. Its proof identifies exactly what is still needed from the local arithmetic.

Assume for this paragraph the explicit higher parameter formula has been certified. At p>k+2 satisfying the good-normalization conditions of CB39, the absolute lattice lifting bound GT24 and the valuation d of the intrinsic selected positive coordinates give
    s >= max(0,d-(2k+1)).
No diagonal assumption is used here. When 2d<=k the joint primitive result of CB39 gives b_p^quot=0, regardless of the bottom order. When 2d>=k+2 and C_0 is primitive, CB39 gives z=ord_L Z=0 and the projection estimate (39.7) gives
    0 <= b_p^quot <= min(d-1,2k).
Indeed z<d+s automatically. For such a prime and weight the inverse cost on the reduced local target is b_p^quot log p. We may exclude primes dividing 3D_kG_* for exact comparison with the global indexed source; their possible costs are not dropped.

Put K_*=the retained cutoff of AP20, with K_*=O((1+h)^(1/5)) tending to infinity. All estimates are asymptotic as h tends to infinity. Set A=max(2,floor(sqrt(log K_*))). Choose even L_0 in [sqrt(K_*),sqrt(K_*)+2], and geometric scales
    L_{j+1}=2(A+1)L_j
as long as 2L_j<=K_*. There are N tending to infinity such scales, indeed N is bounded below by a positive constant times log K_*/log log K_* for sufficiently large K_*. The middle-depth windows
    L_j/2 < d < A L_j
are pairwise disjoint. Since for the actual active odd depths
    sum_p d_p log p <= log(abc) <= 3h,
one of the windows has total mass at most 3h/N. Select that single L=L_j and retain **all even weights in [L,2L]**, using the same band for all primes. It has growing cardinality, and eventually lies entirely in the range of CB42. Its minimum weight tends to infinity.

For every weight k in this band, bound the inverse contribution of the good-normalization odd primes for which the preceding local estimates apply. In the shallow range d<=L/2 it is zero by 2d<=k. In the middle window it is at most the depth mass, 3h/N. In the deep range d>=AL, it is at most 2k log p<= (4/A)d log p. Thus the bound, uniform over the chosen entire band, is
    sum_(controlled p) b_p^quot log p
      <= 3h/N+12h/A = o(h).                             (45.1)
The selected window depends only on the depth distribution. In particular we are not choosing distinct local maps or scalar comparisons and calling them one rational map.

The source is still the actual global indexed quotient M_k with its subspace/quotient metric and its arithmetic kernel. By CB43 the selected growing family has all-place rational source comparison cost O(k log(2+k+h)+log D_k+log G_*) per weight. Its actual carried elements have the same log length log R_*-h+O(k log(2+k+h)+log D_k+log G_*), and the controlled carrying-index and real-volume comparison on each line persist on the band. If the deficit is large, the rank of the resulting short family tends to infinity; we do not claim the band has asymptotically full proportion of the original retained rank or automatically satisfies a separate abundance requirement formulated for that original rank.

### Uncontrolled contributions, explicitly retained

For the selected weight k, the other inverse costs include p<=k+2, dyadic primes, bad scalar normalizations and primes dividing the relevant source-lattice denominators, and at deeper good odd primes the nonprimitive cyclotomic bottom. Define the residual cost to be the sum of the actual positive inverse logarithms on these excluded active realizations, with infinity if the corresponding quotient map vanishes. No uniform bound on that sum is proved. A finite prime set depending on k does not by itself give a small sum when local depth-dependent losses may be large. Even at good normalization, primitive-bottom failure requires an actual higher-order arithmetic test; a finite computation at one prime cannot establish uniform nonvanishing.

Thus (45.1) removes the accumulation of the ordinary good-normalization, primitive-bottom depth losses by a simultaneous band selection **conditional on the higher parameter calculation**. The shallow joint primitive calculation and the window-mass selection itself are unconditional. To get a two-sided active-place bound one still needs the residual sum controlled on a sufficiently large family in the chosen band. The global lower-bound problem would still remain: computing the degree of M_k a second time is not its independent lower bound. No AP4 inequality, GP, abc, or RAG-P1 promotion follows.

## Verification

The exact finite lattice-order models in check_growing_rank_and_dwork.js test (44.2) with controlled bottom perturbations, and its integer window checks test the disjointness inequality in the band selection. They do not compute actual Galois cohomology or establish local moment divisibility. All actual arithmetic inputs and the conditional dependence on the explicit higher parameters are indicated above. No independent review or kernel verification claimed.


## Addendum after the concurrent C15 advance

C15/AP63 supplies an independent rational specialization argument using actual horizontal monodromy on a smooth vertical torus and normalized contraction from degree k+2 to k. AP65 applies that formula to a nonbottom minor of X and Z: it claims actual rank two at every active Tate prime, including the dyadic and ternary cases, regardless of cyclotomic nonvanishing. AP66.2--3 supplies, at the same good-normalization odd primes, the bounds
    b <= 3d-3-s,
    b <= max(nu+2k, floor(3(2k+1+nu)/2)-3)  when nu<infinity.
We have checked the key Guo--Yang Theorem 1.1 and Theorem 5.5(ii) pullback statement and the compatibility diagram (35), and the algebraic monodromy/normalized-contraction calculation in AP63. The general semistable classification and the original actual moment construction remain pinned inputs, and full independent review of AP63 is still required. Accordingly this addendum is a deduction on the explicit AP63/AP65--66 inputs, not a new unconditional proof of every period comparison.

These bounds sharpen (45.1) when the bottom is nonprimitive but nonzero. On the *same* selected band, the shallow range remains free, without a bottom hypothesis. For the middle range use b<=3d, giving at most 9h/N. For the deep range with finite nu, use the weaker convenient bound b<=3(k+1)+2nu<=9L+2nu for k in [L,2L]. This gives
    sum_(controlled p) b_p^quot log p
      <= 9h/N+27h/A+2 sum_(deep controlled p) nu_{p,k} log p.
Here "controlled p" includes the shallow good primes without a bottom condition, the middle good primes via AP65 and (66.2), and the deep good primes with nonzero bottom. The last sum concerns actual cyclotomic orders of the normalized bottom, not raw coordinate valuations. No estimate for its uniform size is given here, and deeper good primes with zero bottom and other exceptional primes are retained separately. The benefit is to isolate the cyclotomic order mass from repeated contact depth, rather than require primitivity at every controlled deep prime. C15/AP66.4 also covers the other diagonal cases and leading cancellation; CB44 is a general lattice-level bottom-dominance formula independent of any diagonal assumption or explicit period formula.
