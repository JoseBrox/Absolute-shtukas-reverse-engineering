# AP196 — Amortized contact-cap bound on the ORIGINAL logistic prime–weight pool

C40 / C-040, Main CP083. Keep AP129's actual original logistic witnesses, exact Q, original construction-height H and attained h; keep AP151/157/169 and CB105's actual harmonic/Fourier order tests. This is a new exact fixed-tolerance amortized reduction using all layer frequencies and the actual contact caps. It is NOT an unconditional asymptotic arithmetic density theorem. A's concentrated precursor/exponent pool is not used.

## 1. Uniform exponential high-contact tail, including adaptive weights

Use S the original smooth primes, r=|S|, y=sqrt(e H), d_p=v_p(ac) and x_p=d_p log p (only the smooth a,c contribution here, not the valuations of b), a0=log(2)/24. AP129 supplies the actual exponential moment
    sum_(p in S) exp(a0 r x_p/H) <= 16 r
on the selected original witnesses, with their original abundance and surplus conditions. It is not a generic distribution assumption. Put m=H/r. For any L>=0 the following exact bound holds on EVERY such witness:
    sum_(p in S) (x_p-Lm)_+ <= (16/(a0 e)) H exp(-a0 L).           (1)
Proof: for u>=0, u exp(-a0 u)<=1/(a0 e). Apply to u=(x_p/m-L)_+, treating the zero cases separately, and sum the original exponential moment. In particular this bounds the entire residual weighted contact above a fixed multiple of its construction mean, even if all the high-contact primes and all the selected weights are chosen after the pair is known. There is no assumption of independence between contacts and orders. If h>=c H (the AP129 bounded-gain case) division by h only costs c^-1. When h/H tends to zero use the original AP129 attained-height alternative, not a false uniform replacement of H by h.

Let W be the actual nonempty common weight band, j_(p,k) the intrinsic order j^0 (infinite permitted), and q>=1 an original discarded-layer threshold. Define the actual nonnegative tail fraction profile
    f_p(t)=# {k in W: j_(p,k)>=t}/|W|,   t=q+1,q+2,...
It decreases with t. Set D_p=ceil(Lm/log p). The smooth contribution to the original averaged higher-layer cost is exactly
    T_smooth = sum_(p in S) log p sum_(t=q+1)^d_p f_p(t),
with empty sums zero. Then
    T_smooth/H <= A_L(W,H) + (16/(a0 e)) exp(-a0 L),              (2)
where the *arithmetic* capped average is
    A_L(W,H) = (1/(H |W|)) sum_(p in S) log p
                    sum_(k in W) (min(j_(p,k),D_p)-q)_+ .
Indeed (d_p-D_p)_+ log p <= (x_p-Lm)_+ and all frequencies are <=1. We can also replace D_p by the minimum with any actual universal integer cap on d_p (for instance the height cap below); this does not increase the right side. The estimate holds simultaneously for any band satisfying the original requirements, any q and any extra depth/prime cutoffs (discarding other nonnegative terms only helps). Thus to obtain normalized o(h) on bounded-gain witnesses, it suffices to show A_L(W,H)->0 for each fixed finite L on the actual retained bands: take limsup at fixed L then L->infinity. This is a weighted *all-layer* criterion on the arithmetic array, not a density assumption for independent random digits. The high-depth part is now uniformly exponentially small for a fixed sufficiently large tolerance parameter L. It does not bound A_L.

This fixed-tolerance cutoff is on the original logistic witness pool. It is different from A241/CB105's common retained envelope on the calibrated powered pool. In the range p comparable to y, m/log p is comparable to p; thus the actual hard range of A_L is still linear depth. Nothing in (1)–(2) proves that the true arithmetic orders rarely reach that depth.

## 2. Exact finite computable dual bound with the actual caps

The following optimization uses the original cap data and all the computed order layers rather than one threshold incidence. At a smooth prime put
    cap_p = min(floor(2H/log p),
                floor(m log(16r)/(a0 log p))).
The first bound follows from coprime a,c and h<=H (indeed d_p log p<=h<=H, so 2H is a harmless looser bound); the second follows directly from the individual term of AP129's moment. One can use the sharper h cap when its actual value is known, or retain any smaller established cap. Use sum_p x_p=log(ac)<=2h<=2H.

AP169/CB105 compute the exact f_p(t) through any valid t<=p-3 with K+t<p for the actual common maximum weight K. Choose a computed depth R_p in this range; if cap_p is smaller we need compute only up to the cap. Beyond R_p the **valid upper envelope** is f_p(R_p) by monotonicity. At the small primes outside the validity range one may set the envelope identically one (or use an already proved sharper actual small-prime estimate). Define
    F_p(d)=log p sum_(t=q+1)^d fhat_p(t), 0<=d<=cap_p,
where fhat is this envelope (and may be the exact full order profile if available). This is an upper bound on the original averaged local cost for every allowed contact; it does not posit that the envelope is attained by any prime. In particular AP169's exact arithmetic evaluator provides all the needed finite arrays without guessing any uncomputed digit.

For every pair of nonnegative real multipliers lambda, mu, the original smooth cost satisfies the unconditional finite inequality
    T_smooth <= 2H lambda + 16r mu
             + sum_(p in S) max_(0<=d<=cap_p)
                 { F_p(d) - lambda d log p
                          - mu exp(a0 d log p/m) }.             (3)
All maxima are over the actual finite integer range. To prove it simply substitute the actual d_p in each maximand, then apply both global budgets. This is simultaneous on the original admissible witnesses and weight bands, with no different abundance construction. One can include the actual log(ac) in place of 2H and any verified tighter contact cap. A prime with small cap or predominantly small order layers contributes little even if its first-layer score is nonzero. For example setting mu=0 gives a linear-budget upper relaxation; the nonnegative mu option incorporates the exponential cap and cannot worsen its infimum. The infimum of (3) is a rigorous upper bound (no claim of equality for the integer selection or realizability of optimized contacts).

There is an exact finite convexified counterpart, with no concavity assumption on F_p. For every p and integer d in its actual cap let w_(p,d)>=0 with sum_d w_(p,d)=1. Maximize sum_(p,d) w_(p,d) F_p(d), subject to sum_(p,d) w_(p,d) d log p <=2H and sum_(p,d) w_(p,d) exp(a0 d log p/m)<=16r. These are formal local mixtures defining a linear-program upper relaxation, not a probabilistic assertion about the actual witnesses. Every actual integer contact profile embeds by point masses. The relaxation is nonempty (all d=0) and compact. Finite linear programming duality gives EXACTLY the infimum of (3): the dual variable of each sum_d w_(p,d)=1 is minimized to the local maximum in (3). There are no assumptions about correlations, nor any claim of realizing the optimized mixtures by actual lattice points. This is the best upper relaxation using these local mixtures and the two linear aggregate constraints. In the case mu=0 the local tradeoff can equivalently be described by the upper convex hull of the points (d log p,F_p(d)). In particular, the discarded-layer function F_p for q>=1 need not be concave even though the nonzero layer frequencies are decreasing: its slope jumps from zero at the discarded cutoff to a possibly positive value. A continuous concave-program argument using its unmodified linear interpolation would be incorrect. The finite linear-program formulation avoids this flaw and gives the exact relaxation with the actual integer caps.

The bound (3) can be combined by taking a minimum with AP129's threshold-incidence bound (3), its Jensen estimate (2), and AP122's relative square norm on the same pair. It may also use AP196 (2) to restrict a fixed-tolerance computation; the resulting numerical optimization must keep all actual finite caps and AP169/CB105 validity conditions. A sufficient condition for scarcity is that the resulting upper bound is o(H) on the actual growing retained bands. **This condition remains unproved.** In particular one cannot use the finite rectangle AP174 or arbitrary paired-lift freedom AP184 to bound the actual Fourier–Bernoulli data across varying primes.

## 3. Difference-channel and abundance

The nonsmooth difference-channel bound remains the actual AP129 factorization: its excess above q>=1 is bounded by min(delta-delta0,log(b/Q)). This is o(h) in the bounded-gain regime and must be retained separately otherwise. Preserving AP129's original lattice/volume construction and exact Q means neither (1) nor (3) removes a single witness. If a sequence of the actual admissible bands has a verified arithmetic upper bound in (2) or (3) tending to zero after division by h, Markov deletion with a tending-to-zero threshold removes an o(1) fraction of weights from any already retained positive fraction, precisely as in AP157. One cannot infer abundance of a new favorable weight band from the optimization. AP184's artificial paired lifts show why the remaining arithmetic envelope estimate cannot follow from purely formal Fourier rank arguments. No new unconditional high-order distribution, independent determinant lower bound, or central gate follows.

All inequalities are direct deterministic proofs. The new bound concerns the actual original logistic contact moment and its finite arithmetic order inputs; no external probabilistic distribution or new numerical scan is used. It is a useful amortized reduction, not a completion of the prime-incidence assignment.
