# AP91–92 — Extended explicit prime cutoff and unavoidable two-row global cup defect

C-012, CP-C21. Credit CP-056/CB51–54 for the global lifted-dual obstruction, exact Coleman order and explicit cutoff. The following are deductions on those actual inputs, not new proofs of Coleman theory or a uniform large-prime p-adic L-value theorem.

## AP91. A larger simultaneous small-prime cutoff with negligible thinning

Write L for the lower end of the single selected CB45/47 band [L,2L], K_* for the AP20 cutoff, h for log c, and retain every even k initially. CB53 gives the exact raw bottom order j_{p,k} at every odd p,

    j_{p,k}=v_p(F_p(k)) + 1_(p-1|k)(1+v_p(k)),

with infinity for zero, F_p the actual alternating inverse-power moment. The dyadic order is zero. These are cohomological orders without the ordinary-point period comparison. On each even tame branch CB54 proves coefficient order <=3p and restricted Weierstrass degree <=6p. For integer R>=4 and N_p=(6R+9)p, v_p(F_p(k))>=N_p confines the weight to at most 6p residue classes modulo p^R on each tame branch. Summing over the even branches as in CB54 bounds the number of excluded even weights for each p by

    3p L/p^R + 3p(p-1).                                     (91.1)

Use Chebyshev's elementary estimates pi(x)=O(x/log x) and theta(x)=sum_(p<=x) log p=O(x), not an asymptotic prime-number theorem. They follow, for example, by counting the primes in (n,2n] in the central binomial coefficient and summing dyadic intervals, then estimating pi(x) by pi(sqrt x)+2 theta(x)/log x.

Take B=floor(L^(1/3)) and R=max(4,ceil(log_2 L)). Exclude the above weights simultaneously for all odd primes <=B. Dividing the sum in (91.1) by the original number of even weights gives

    O(sum_(p>=3) p^(1-R) + B^2 pi(B)/L)
       = O(3^(1-R) + B^3/(L log B))
       = O(1/log L).                                        (91.2)

The first sum is bounded by the corresponding sum over integers >=3 (use the integral estimate and R>=4). Thus the retained subset of the **same band** has density 1-o(1), with a larger effective cutoff than CB54's L^(1/4).

For each retained k, using CB53 and k<=2L,

    sum_(p<=B) j_{p,k} log p
      <= sum_(3<=p<=B) N_p log p + theta(B) + log k
      = O(R B theta(B)+theta(B)+log L)
      = O(L^(2/3) log L).                                   (91.3)

The last log k pays all v_p(k) terms; the theta(B) pays the additional trivial-branch indicators. This is o(L). Since min(j,d'_p)<=j, it bounds the p<=B part of the actual CB47 residual J_{k,L,A}, regardless of which exceptional normalization set S_k occurs. Summing even over all O(L) retained weights gives O(L^(5/3)log L)=o(h) at the AP20 cutoff K_*=O((1+h)^(1/5)). The other terms of CB47 have their original bounds and no depth-dependent constant is added here. This argument improves the small-prime range without making a claim that the initial CB45 band itself occupies a positive fraction of K_*. CB46 guarantees actual real rank for the selected even weights >=4.

More generally the same proof allows B^3=o(L log B), R as above, and gives small-prime mass O(B^2 log L+log L). The elementary improvement stops near the one-third power scale under the stated degree bounds. It gives no uniform control of p>B, particularly p>>L and exceptional high bottom orders. No empirical assertion about the tails at those primes is made. CB53's exact finite sums or AP86's independent Kummer test still permit exact computation of the truncated mass of any fixed triple; that is not the missing uniform o(h) estimate. The cutoff here is effective via CB53/54 and does not rely on AP82's prior ordinary-point comparison. No computational test is required for (91.2)–(91.3).

## AP92. Strengthen the relaxed-dual obstruction: both global cup rows are independent

CB51 (CP-056) rules out a nonzero detector obtained by globally lifting a dual class through the marked mixed extension of AP83; even killing eta globally forces the pairing to vanish at the coefficient prime. We therefore cannot construct the global lifted detector specified in that original strategy. The relaxed strategy CB52 allows global pure dual classes with compensating other-place pairings. Here is a further necessary condition, retaining both marked classes, rather than assuming global liftability.

Use CB51–52 notation at one active coefficient prime ell. The rational primal classes are g_a,g_b,g_c, eta=g_a+g_b+g_c, x_K=a g_a+b g_b-c g_c, P=span(eta,x_K). Assume primitive positive a+b=c>32, with all channels active. Put m_a=a,m_b=b,m_c=-c. They are distinct (a=b would contradict primitivity except a=b=1,c=2), and f_i=f(eta wedge g_i) has values (-a-2b,2a+b,b-a)_i/3 in the chosen normalization, all nonzero.

Suppose a global rational pure dual y annihilates P_ell and detects the localized marked quotient nontrivially. Its pairings at ell are lambda f_i with lambda!=0. At an active off-ell place p in channel i, write t_p=d'_p lambda_p, where the pairing with y_p is lambda_p times the CB51 valuation; at all other off-ell places the rational local primal space is zero. Reciprocity gives CB52's exact compensation equations

    sum_(p in S_i minus {ell}) t_p = -lambda f_i.             (92.1)

Every channel must contain a nonzero t_p. The two global cup classes c_eta=<eta,y> and c_K=<x_K,y> in H^2(Q,Q_ell(1)) have local invariants at such a p exactly

    ( inv_p c_eta, inv_p c_K )=(t_p,m_i t_p).                 (92.2)

Their invariants at ell vanish by the marked annihilator constraint; the two total off-ell sums are zero by (92.1), since f is perpendicular to (1,1,1) and m. For rational classes AP87's full-Galois local detection applies after clearing denominators (the absolute Galois group and finite-ramification scope are those of CB51).

**Claim.** The map P⊗Q_ell -> H^2(Q,Q_ell(1)), x -> <x,y> is injective. For if <u eta+v x_K,y>=0, evaluating at a nonzero compensating place in each channel gives (u+v m_i)t_p=0. Distinct m_i and nonzero t_p force u=v=0. This needs only local necessity, not the sufficiency of a tuple for global lifting. Consequently *no nonzero line of the actual globally marked plane* can be killed by a global cup lift of such a relaxed detector. In particular it cannot globally lift through the dual of any nontrivial one-top subextension defined by a direction in P, even one chosen after the relaxed y is found. Both marked cup obstructions are essential independent rows. The claim is conditional on the existence of a relaxed nonzero detector; it does not assert such existence.

There is also a quantitative local defect bound. For each channel choose a compensating place p_i where |t_p|_ell is maximal among that channel (the active set is finite). By (92.1) and the ultrametric triangle inequality,

    |t_(p_i)|_ell >= |lambda f_i|_ell.

For two distinct channels i,j the determinant of their actual cup-obstruction columns is (m_j-m_i)t_(p_i)t_(p_j), hence has norm at least

    |m_j-m_i|_ell |lambda|_ell^2 |f_i f_j|_ell.              (92.3)

No cancellation of the marked obstruction by replacing its two rows with a single scalar ideal is justified. Equation (92.3) is a lower bound at a fixed coefficient prime on the unavoidable defect, not an independent adelic norm bound for the detector. It keeps both markings explicitly and is compatible with CB50: forgetting the marked relation does not prove a global positive slope. The AP70 saturation and AP36/A90 pure cost remain.

The remaining existence criterion is exactly CB52.3, namely noncontainment of the chosen localized quotient representative in P_ell+res_ell S_ell^rel, for the full primal localization kernel, not just the indexed subspace. Even if it holds, the integral Poitou–Tate lifting cost and independent real comparison require separate bounds. There is no global detector satisfying the stronger original AP83 lift constraint; (92.2) describes the two nonzero obstruction rows that a new comparison must retain. D/main retains that task. No AP4 or RAG-P1.

Sources: CP-056 CB51–54 (including its Coleman/Weierstrass and local/global duality inputs), CP-055 CB46–50, AP70/83/87, RA61. Chebyshev's estimates suffice in AP91; the rest is local reciprocity and elementary counting/linear algebra on the actual marked data. No new numerical assertion requiring a finite enumeration and no independent review or kernel verification.
