# AP96–97 — Weighted root-removal mass and the derived relaxed dual

C-013 / CP-C22. Keep the actual CP-057 benchmark and CB47's residual definition, CB53–54 exact Coleman orders, CB57 conductor and CB58 fixed-tolerance abundance. Credit A28's weighted control and CP-057's nearly sqrt(L) cutoff; this note adds an aggregate root-removal estimate, a moderate-depth exceptional-prime reduction, and a derived description of the relaxed dual with the two global cup defects intact. No uniform larger-prime cyclotomic nonvanishing or marked degree theorem.

## AP96. A weighted root-removal estimate without the logarithmic threshold loss

Use the single CB45/58 band of even weights [L,2L], W, n=|W|, and actual depths d'_p>0 at active primes. Let J_{k,L,A} be exactly CB47.3. In particular a zero bottom has infinite order, but its contribution to J is truncated at d'_p; at 2 the order is zero. Put j_{p,k}=v_p(F_p(k))+1_{p-1|k}(1+v_p(k)) at odd p as in CB53, with infinite valuation allowed. The following refinement of CB58 uses RA61's root-removal mechanism with CB54's explicit branch bounds, not a conjectural count of irregular primes.

For each odd p and each even tame residue b modulo p-1, write n_b for the number of weights of W on that branch. CB54 gives the restricted Weierstrass factorization of F_b with coefficient order mu_b<=3p and monic degree D_b<=6p. Ignore empty branches. Choose for each root alpha of this polynomial a closest member of W_b in the p-adic metric (break ties arbitrarily); remove the union. At most min(D_b,n_b) weights have been removed. For any one root and integer s>=1, its ball v_p(k-alpha)>=s, if nonempty on the branch, occupies one congruence class modulo p^s among the n_b consecutive integer indices of the progression with step p-1. After removal of its closest weight, the number of remaining members of that ball is at most floor((n_b-1)/p^s). Thus on the remaining branch the sum of root valuations is at most n_b + sum_s floor((n_b-1)/p^s) <= n_b p/(p-1). This also bounds valuations in ramified extensions: the integer part of each valuation is counted by the balls and its fractional part is at most one. A root equal to a weight, i.e. a zero bottom, is removed; no other infinite valuation occurs among the remaining weights.

For every finite set T of active odd primes, define

    q_p = sum_b min(n_b,D_b),
    A_p = (1/n) sum_b n_b min(d'_p, mu_b + D_b p/(p-1)),
    E_p = (q_p/n) d'_p .

Then

    (1/n) sum_(k in W) sum_(p in T) min(j_{p,k},d'_p) log p
       <= sum_(p in T) (A_p+E_p) log p + 2L log 2 + log(2L).         (96.1)

Proof: on the unremoved part of each branch the sum of scalar valuations is at most n_b(mu_b+D_b p/(p-1)), and also the truncated sum is at most n_b d'_p. Charge each removed point its entire depth, then sum the bounds. For the extra trivial-branch term of CB53 at each k, every odd p with p-1|k divides 2^k-1, and sum_p v_p(k) log p <=log k. Thus its sum, over ANY set of odd primes, is bounded by k log 2+log k. The same estimates hold on the subset of terms actually selected in CB47.3. This last global estimate avoids paying a trivial-branch factor for all large primes regardless of k.

This bound is effective if branch coefficients are computed, and also admits the explicit substitutes mu_b=3p and D_b=6p in its right-hand side. CB54's lower bound for coefficient order n-v_p(n!)>=n/2 means that the coefficients beyond 6p cannot affect the determination of mu_b and D_b modulo p^(3p+1); they can be obtained from the finite alternating measure using the binomial or convergent logarithmic expansion with the precision chosen for that modulus. We have not executed that series computation. One need not compute roots to realize the deletion bound: remove min(D_b,n_b) largest truncated scalar orders on the branch, which minimizes the remaining truncated sum among all such deletions; each is computable by the CB53 finite sums or the independent AP86 finite Kummer test at the finite depth. It is a single common-family estimate after averaging, not separately chosen global weights.

### Consequences and limits beyond the previous cutoff

For T={p<=B active} we have q_p<=min(n,3p(p-1)) and A_p<=min(d'_p,12p). By Chebyshev and n comparable to L, (96.1) gives

    sum_(k in W) sum_(p<=B active) min(j_{p,k},d'_p) log p
     <= O(L B^2 + L^2) + O(sum_(p<=B active) min(L,p^2)d'_p log p).   (96.2)

This is a **summed** budget, with the entire bad-order contribution charged explicitly. In particular at B=floor(sqrt(L)/log L) of CB58 it implies a mean O(L+h/log^2 L) and, by Markov, a per-weight o(h) bound on a density-one subfamily. More generally one can take any B=o(sqrt L), or fixed-tolerance B=c_epsilon sqrt L with c_epsilon sufficiently small; the exact tradeoff is in (96.1). There is no logarithmic threshold factor multiplying the good orders. Unlike a bound obtained by multiplying the CB58 maximum per-weight allowance by n, (96.2) isolates the actual *summed* weighted exceptional term. For example, on any family satisfying sum_{p<=B}min(L,p^2)d'_p log p=o(h) and L B^2=o(h), its sum over **all** weights is o(h) (L^2=o(h) at the AP20 cutoff). No assertion that this depth condition holds in general. Beyond sqrt L the exact q_p and A_p in (96.1) can still bound a larger actual prime set when the occupied branch degrees or weighted depths are small; the uniform CB54 estimates alone no longer force the exceptional fraction to tend to zero. This is not a uniform extension to all large primes.

There is also a simple reduction of the residual at all normalization-exceptional primes, even those p>B. CB47 defines S_k using p<=k+2 and the supports of the actual nonzero weight scalars and denominator. Its proof gives sum_{p in S_k} log p=O(k log(2+k)). Hence for any depth threshold D>=1,

    sum_(p in S_k, active, d'_p<=D) min(j_{p,k},d'_p) log p
         <= D sum_(p in S_k) log p = O(D k log(2+k)).                (96.3)

This unconditional counting deduction (independent of the Coleman order) includes possible vanishing at every one of these primes. At k<=K_*=O((1+h)^(1/5)), take D=floor(h^(3/4)) for a uniform o(h) bound per weight. For the CP-057 logistic subdeficit benchmark, D=floor(h^(1/4)) instead gives O(h^(9/20)log h)=o(sqrt(h)/log h). The same statement with 1+h avoids small-height exceptions. Thus the unbounded part of CB47's residual beyond a selected cutoff consists only of:
- the ordinary good-normalization primes of actual depth >=AL;
- normalization-exceptional primes of depth exceeding the chosen moderate-depth threshold.

Neither (96.1) nor (96.3) bounds the sum over that remaining set in general. The reduction does not change S_k or omit the dyadic layer, and does not use a conjectural uniform lower bound for Bernoulli irregularity. The support size bound on the weight scalars cannot be used to charge a large contact depth by just log p.

### Use of the new logistic benchmark

On CB55–56's actual fibers the prescribed fixed prime set S_0 has deep lower contacts and real degeneration; no prescribed unit squareclass or diagonalization is assumed. The fixed common progression of AP77/CB56 gives j_{2,k}=0, j_{3,k}=1 if 3 in S_0, and j_{p,k}=0 for each fixed p>=5 in S_0. For all sufficiently large retained k this is a fixed positive-density progression, not an assertion about the primes outside S_0. Keep CB47's actual normalization and AP70 mixed saturation, and CB56's controlled prescribed-prime and real comparison. For the good-field scalar trace of AP94 the *conditional* additional multiplier has log size O(k log(2+e_P)), hence is subdeficit-scale when the good-field ramification bound is uniform (the A104 input). This is only a cost of that scalar construction, not a bound for the full higher gauge or global map. The conditional inverse and all-place comparison gates remain. We use the guaranteed delta>= (4 sqrt(e)-o(1)) sqrt(h)/log h, not an assumption that h equals the auxiliary H, and do not infer a contradiction to an epsilon-height allowance.

## AP97. Derived relaxed dual with the two cup defects retained

Fix the coefficient prime ell. Let the actual dual extension of AP83 be

    0 -> J -> M^D -> V^D -> 0,       J=Q_ell(1)^2,

with its two connecting classes the actual marked eta and x_K (use the corresponding integral lattices in AP83 for the integral version). No new abstract positive target is assigned. All complexes below are actual continuous Galois cochains, derived, with finite ramification for the rational classes under consideration. Let B=R Gamma(Q,V^D), U=R Gamma(Q,J) and U_ell=R Gamma(Q_ell,J). The connecting map c:B->U[1] is the pair of cup products with the two markings (up to the fixed connecting-map sign); on H^1 these are exactly AP87/AP92's global obstruction rows. Define

    R_rel = fib(B --c--> U[1] --res--> U_ell[1]).

Equivalently it is the homotopy pullback B x^h_{R Gamma(Q_ell,V^D)} R Gamma(Q_ell,M^D). Thus it consists of global pure dual data together with a chosen local mixed-dual lift at ell, not a global lift with vanishing cup products. The map on H^1 to H^1(B) has image exactly the global classes whose local cup products with both markings vanish. The kernel is the image of H^1(U_ell) from the long exact sequence, with its actual local-lift ambiguity. These are the relaxed classes of CB52; the assertion does not say that they detect the indexed quotient nontrivially.

Writing U_rel=fib(U->U_ell), the fiber-of-a-composite triangle in the stable category gives the actual defect sequence

    R Gamma(Q,M^D) -> R_rel -> U_rel[1].

This remains true before rationalization on the integral AP83 lattices, with the chosen cleared connecting classes, and its maps commute with those actual coefficient morphisms. In degree one the last arrow lands in H^2(U_rel); its image in H^2(U) is the global two-row cup obstruction of the underlying pure dual. In particular its off-ell invariants are not forgotten by taking the homotopy pullback. Different choices of the local lift only change the relative defect by the image of the local connecting boundary. The local invariant pair in H^2(U) is independent of that choice. Full Galois group integrality/local detection is AP87; no integral Poitou–Tate lifting cost is inferred from this triangle.

If a class in H^1(R_rel) detects the localized marked quotient nontrivially, CB51 implies that it cannot be in the image of the globally lifted dual. More precisely AP92 shows that its two global cup rows are independent: at off-ell active places of channel i the column is (t_p,m_i t_p), with m_i=a,b,-c and sum in each channel -lambda f_i. Each channel has a nonzero compensator; the distinct marked m_i imply independence of the two rows. Therefore the image of the defect in H^2(U) is a pair of linearly independent classes, and the necessary determinant bound AP92.3 applies. Passing to the single fiber above keeps both rows and their compensation costs; replacing it by a fiber of a single chosen linear combination does not produce a global lift that kills that marked direction. The exact local conductor and tuple minimum remain CB57. In particular one cannot regard the cochain triangle as a zero-cost method of lifting a primitive reduced dual; if the compensators are individually charged, the conductor layers remain.

This is a natural derived object for further arithmetic comparison (on the actual coefficient and markings), with independent local cup defects retained rather than discarded. The decisive existence condition for a detecting class in it remains exactly CB52.3: noncontainment of the localized representative in the marked plane plus the localized FULL primal relaxation kernel. A proof using only the indexed span cannot establish that condition. Nor does the triangle bound the integral global lifting cost or the independent finite-real metric on the relative target. D/main retains these tasks; CB50 and CP-057's logistic lower-bound diagnostic remain binding. No AP4 or RAG-P1.

Sources: CB47/CB53–54/CB55–58 at CP-057, RA61, AP86 and AP88/AP92; AP97 uses the actual AP83 extension, ordinary continuous cochain fiber sequences, and AP87/CB51–52/CB57. AP96 is elementary Weierstrass root counting on the stated Coleman inputs, with effective finite truncations but no new numerical survey. AP97 is a derived-cochain construction, not a global Selmer existence theorem. Independent review pending.
