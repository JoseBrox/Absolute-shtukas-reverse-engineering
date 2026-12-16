# CP-S19-N. Two flags obstruct a single bounded-torsion heart

16 December 2026 · Support/S · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-S19-arithmetic-shtukas.md) · Proposed proof for Main/D

**Claim.** Ulam.ai, *Arithmetic shtukas over Spec Z* (15 December, [text identified here](../../references.md#cp-s19)), Definitions 4.1 and 7.3, admits **no** example as written. In particular no numerical object can be its shadow in that sense (Problem 12.2). This is an obstruction to the proposed enhancement. The earlier numerical definition need not put an integral object with bounded torsion behind every completed subspace. The new paper explicitly leaves existence open.

The key quantifiers are on pp. 9 and 17 (Definitions 4.1 and 7.3). Torsion of an object means annihilation by **one** nonzero integer. Z2 applies to images too, in every finite row power. The generic fibre is complete. These three conditions are incompatible with a tiny part of the Gaussian structure. No use of S2–S5, the polarisation, Frobenius, or results about Lean is needed.

## 1. An abstract test in two rows

Let $V$ be the generic generator with faithful additive rank $r(V)=1$. Work with a sequence of generic subobjects $B_i\subseteq V$, $i\ge1$. Suppose that $U=\bigvee_i B_i$ exists, and that there are $T_i\subseteq U$ containing all $B_j$ with $j\ne i$, with
$$
                         \gamma_i=r(U)-r(T_i)>0.
$$
Only a positive lower bound for each $\gamma_i$ will be needed. Suppose also that the following join exists in $V^2$. Choose **any** nonzero integers $m_i$ and put
$$
        S=\bigvee_i (1,m_i)_* B_i,\qquad
        x,y:V^2\longrightarrow V \text{ the two projections}.
$$
We have $y_*S=U$, since inverse images test containment, and multiplication by $m_i$ is generically invertible. For each fixed $i$,
$$
                        (y-m_i x)_* S\subseteq T_i.                 \tag{1}
$$
Indeed the preimage contains every summand, including the $i$th. This argument does not assert that the sum is direct or that $S$ remains a graph.

Write a tilde for the saturated integral model. By Theorem 4.2(a), (1) holds integrally on $\widetilde S$ with target $\widetilde T_i$. Explicitly the inverse image of the latter is saturated and contains the generic subobject. Put
$$
       Q=\widetilde U/y_*\widetilde S .
$$
By Z2 this is killed by one integer $N>0$, since $\widetilde U$ is precisely the saturation of the image. Whenever $p^h\mid m_i$ we have
$$
 \boxed{\quad \operatorname{len}_p(Q/p^h Q)\ \ge\ h\gamma_i .\quad}        \tag{2}
$$
In fact the image modulo $p^h$ lies in the reduction of $\widetilde T_i$ in the ambient module. Both saturated targets embed there modulo $p^h$ by purity, and the cokernel in the reduction of $\widetilde U$ is $Q/p^h Q$ by right exactness. For any saturated $A$ its reduction has length $h r(A)$, by the filtration by powers of $p$ and injectivity of $p$ on $A$. This proves (2) without dividing $\widetilde S$ into integral pieces.

* Taking $m_i$ distinct primes contradicts finite support already at $h=1$. At any prime missing from $N$ multiplication by $p$ on $Q$ is invertible.
* Fix **one** prime $p$. Take $m_i=p^{h_i}$ with $h_i\gamma_i\to\infty$. This contradicts even finite local length, since $Q/p^h Q$ has length at most $\operatorname{len}_p Q\le v_p(N)r(U)$. For the last bound $Q/p^h Q$ is a quotient of $\widetilde U/p^{\min(h,v_p(N))}\widetilde U$ by Bézout. Thus passing to a single DVR while retaining bounded primary torsion is no cure.
* For simultaneous divergence at every prime one may take $m_i=((i+1)!)^{h_i}$. In a separate construction at depth one, choosing $m_i=p_i$ with different primes $p_i$ with $\gamma_i\log p_i\ge1$ forces **infinite weighted cost**. This last assertion needs only rank-preserving monotone reductions on the completed lattice with $\bar u_*\operatorname{red}_p A\subseteq\operatorname{red}_p(u_* A)$, and local index at least the residue defect. Apply it to $u=y-m_i x$, then use $\bar u=\bar y$. No existence of $Q$ is required for this version.

## 2. Two ordinary Gaussian cuts supply the entire sequence

Take $Y,Z$ from the first two binary partitions of Ulam Theorem 3.1. Their joint rank law is a product of two continuous nondegenerate Gaussians. In detail the half-sum $M$ has norm squared $(\log2)/2$, and the chain pairing with each input is $(\log2)/2$. Testing the midpoint inequality at $Y$ and at zero gives opposite bounds forcing $d(Y,Z)^2=2\log2$. Hence covariance zero and G3 give the product. Only G2–G4 on this pair are needed.

Let $A_i$ be a decreasing sequence of $Y$-steps of rank $2^{-i}$, and $C_i$ an increasing sequence of $Z$-steps of rank $1-2^{-i}$, $i\ge1$, with $C_0=0$. Put
$$
    B_i=A_i\cap C_i,\qquad T_i=U\cap(A_{i+1}+C_{i-1}).
$$
All other $B_j$ lie in $T_i$. By modularity
$$
 B_i\cap(A_{i+1}+C_{i-1})=(A_{i+1}\cap C_i)+(A_i\cap C_{i-1}).
$$
First intersect with $A_i$ using $A_{i+1}\subseteq A_i$, then with $C_i$ using $C_{i-1}\subseteq C_i$. Subtract ranks, adding back $r(A_{i+1}\cap C_{i-1})$. Thus
$$
      \gamma_i\ \ge\ (2^{-i}-2^{-i-1})\,2^{-i}=2^{-2i-1}.        \tag{3}
$$
In fact equality holds by taking finite joins and including both neighbors when present, then passing to the monotone limit. This last equality is optional. The required joins exist by generic completeness, via the increasing partial joins. Taking $h_i=8^i$ in §1 finishes the proof. ∎

More generally it suffices to have positive mass in each of countably many rectangles $(A_i\setminus A_{i+1})\times(C_i\setminus C_{i-1})$ in the two marginal score axes, interpreted by their threshold intervals. Neither a product law nor Gaussianity is vital. All supports here fit on just **two fixed binary coordinates**. Alternatively S2 by itself with one nontrivial cut available in arbitrarily many disjoint copies suffices. On disjoint finite blocks take intersections of increasing numbers of copies so the ranks $b_i>0$ sum to less than one. Finite joins on the other blocks have complementary rank $\prod_{j\ne i}(1-b_j)$ by modularity and S2, first for finite lists. Pass to limits for a positive gap $b_i\prod_{j\ne i}(1-b_j)$.

**Rate refinement.** Given any nonnegative $f(h)=o(h)$, there is a single choice of slopes forcing $D_{p,h}(S)\ge f(h)$ for every sufficiently large $h$, simultaneously for every prime in the sense that the starting depth may depend on $p$. Here $D_{p,h}$ is the fixed reading in [D §1](ulam-depth-completion.md), even in a system giving just the compatible reductions there. Choose strictly increasing integers $H_i$ such that $f(h)/h\le 2^{-2i-1}$ for $h\ge H_i$. Set $m_i=((i+1)!)^{H_{i+1}}$. For $H_i\le h<H_{i+1}$ and $p\le i+1$ use (1) at depth $h$ and (3). The required inclusion survives passage to completed reductions because it is a closed matrix inclusion. In particular no sublinear envelope can control all these completed points, even up to a point-dependent multiplicative constant (replace a proposed envelope $g$ by $\sqrt{h(1+g(h))}$). This strengthens divergence, without forcing a positive limiting fraction at infinite depth.

## 3. Finite prices and the precise boundary of the obstruction

Let $S_n,U_n$ use indices through $n$. The same lower bounds hold for $i\le n$, even at the last corner by using $A_{n+1}$ in the comparison. The distances $\Delta(X,Y)=r(X+Y)-r(X\cap Y)$ from these partial joins to the respective limits are at most $\sum_{i>n}2^{-i}=2^{-n}$. Thus for the **fixed** projection $y$ one can force at least $2^{n-1}\log p$ cost at the $n$th stage with $m_i=p^{8^i}$. P1 and P3 would give
$$
                     \deg S_n\le 2\log2-2^{n-1}\log p.
$$
There is no uniform bound or continuous finite extension of this degree on the rank completion. Even the individual graph subspaces $(1,m_i)_*B_i$ approach zero with the same divergent lower cost for $y$, since their image has rank $r(B_i)\ge 2^{-2i-1}$. These finite tests are constructible. Their coefficients are allowed to grow, and there is no contradiction to P3 on the finite expressions. The countable join, in contrast, is **one** two-row subobject and uses just **one** fixed projection in Z2.

For an exact finite control take a product probability grid with atom sizes $2^{-n}$ on each axis. Realise $A_i,C_i$ as initial intervals of the stated lengths and use free coordinate lattices, with normalized rank. On a cell covered by two or more rectangles the rational sum of different slopes fills the plane, whose saturation projects surjectively. On a singly covered cell the primitive vector $(1,m_i)$ gives loss $v_p(m_i)$ truncated to $h$ at depth $h$. Hence the price is exactly the sum of singleton masses times $\log |m_i|$ for distinct slopes. Interior singleton masses are (3), the final mass is $2^{-2n}$. See the [exact check](../../computations/CP-S19/check.py). This grid tests the mechanism only. It is not a Gaussian structure.

**Recommended correction.** Keep saturated models and bounded torsion on a specified finite-expression domain only when actually verified there. Complete the generic ranked lattices and the normalized finite-depth data separately. Use an extended nonnegative index on the completion, test finiteness on the specified arithmetic presentations and keep a separate tail estimate for passage to limits. See [CP-S19-D](ulam-depth-completion.md). The obstruction applies to any proposed upgrade of our project with these universal quantifiers. It gives no infinite-cost verdict for any one of the fixed harmonic presentations in CP119-P, and no contradiction to the earlier definition merely from the word “degree” in it.
