# AP50 — Higher boundary detector in the integral cohomology lattice

**CP-C12, C-004.** This is a refinement in the actual Galois cohomology at a Tate completion. It does not assert an integral identification with the geometric log-period model. The first result bypasses AP47 at sufficiently deep nonselected cusps; the global issues below are additional obstructions, not an independent lower bound.

## AP50a. Effective saturation of the bottom Tate line

Let H be the actual integral Tate Kummer extension, with exact sequence 0→Z_p(1)→H→Z_p→0. Set T=Sym^k H(1), V=T[1/p], and B=Z_p(k+1) its bottom submodule. This submodule is saturated, and T/B has the successive Tate factors Z_p(j), 1≤j≤k. These statements follow in any integral lift of the quotient basis; changing the lift preserves the decreasing bottom-monomial filtration. Let Λ(T) denote the image of integral H¹ in rational H¹ (over Q_p here). The bottom rational H¹ injects into H¹(V), since H⁰((T/B)[1/p])=0. Define
$$
 A_{p,k}=\sum_{j=1}^k a_p(j),\qquad
 a_p(j)=
 \begin{cases}
 0 & p\text{ odd},\ p-1\nmid j,\\
 1+v_p(j)&p\text{ odd},\ p-1\mid j,\\
 1 & p=2,\ j\text{ odd},\\
 2+v_2(j)&p=2,\ j\text{ even}.
 \end{cases}
$$
This is the sum of the exponents of the invariants of Q_p/Z_p(j). To see the formula, use the full image Z_p^× of the cyclotomic character: at odd p first use its Teichmüller part, then 1+p and the lifting-the-exponent identity; at 2 use −1 for odd j, and 5 for even j. It follows that
$$
 \Lambda(B)\ \subseteq\ \Lambda(T)\cap H^1(B[1/p])
 \ \subseteq\ p^{-A_{p,k}}\Lambda(B).
 \tag{50.1}
$$
Indeed, the torsion of H¹(T/B) is killed by p^A: it is the image of the invariants of (T/B)[1/p]/(T/B); apply induction to the exact filtration of this divisible quotient by Q_p/Z_p(j). An integral class of H¹(T) whose rational image is bottom maps to a torsion class in H¹(T/B), hence multiplying by p^A lifts it from integral H¹(B) by exactness. This proves (50.1), uniformly in the Kummer parameter, without a period functor. For p>k+2, A=0. At 2, A=O(k) by the displayed formula and Legendre's bound. Summing A_{p,k} log p over p gives O(k² log(k+2)), for example by using support p≤k+1 and the elementary bound A≤k(2+log_p k). No need to charge each possible cusp depth.

## AP50b. Actual inverse norm at sufficiently deep nonselected cusps

Write d=v_p(t)>0. In AP42.1 the actual class
$$
 W=\xi-\rho(\xi)\eta
$$
at an unselected cusp has, up to orientation, the expression W=ψ₀ C_{p,k}+A(W), where ψ₀ is as in AP42.3, and A(W) is the corresponding rational linear combination of the convergent positive-order moments. At the selected cusp the constant is absent. This statement is cohomological and does not invoke higher filtered coordinates. For any nonzero rational class let v_Λ be its greatest integral divisibility exponent in Λ(T).

Set
$$
 L_{p,k}=\max\{0,-v_p((2k!b_k(1-r_k))^{-1}),
                    -v_p((2k!b_k(1+2r_k))^{-1})\}.
$$
By the finite-level construction of AP34 and AP42, for every integer r≥1,
$$
 d>p^r(r+1/(p-1))\quad\Longrightarrow\quad
 v_\Lambda(A(W))\ge r-L_{p,k}.                       \tag{50.2}
$$
For each positive-order term the root Z on Z^{p^r}=εt^l has v_p(Z)=ld/p^r>r+1/(p−1). The logarithm of 1−Z divided by p^r has valuation above 1/(p−1), so its exponential gives a p^r-th root of 1−Z in the same complete finite extension. Its mod-p^r Kummer class is zero. This argument applies to every root-scheme factor, including p=2 and ε=−1. The finite moment is therefore zero mod p^r. The multiplication-by-p^r exact sequence implies divisibility of its integral image by p^r; the integral symmetric-power pushforwards are actual maps on the Tate lattices. The series converges p-adically by AP34b, and a fixed p^r multiple of the finite-rank integral image lattice is closed. The rational coefficients give the stated subtraction L. No derivative or approximation in a period ring occurs.

Suppose the bottom class is nonzero and let
$$
 \nu=v_p(\psi_0)+k\,v_p(2)-v_p(4k!)+j_p,\qquad
 j_p=v_{\Lambda_{p,k+1}}(s_{k+1,p}).
$$
By AP48 and (50.1), the constant has v_Λ in [ν,ν+A_{p,k}]. If r≥1 satisfies r-L_{p,k}>ν+A_{p,k} and d satisfies (50.2), the ultrametric inequality with strict inequality gives
$$
 \nu\le v_\Lambda(W)=v_\Lambda(\psi_0 C_{p,k})
                     \le\nu+A_{p,k}.                \tag{50.3}
$$
This is an effective depth-independent two-sided norm estimate in the specified actual local lattice. At 2 j_p=0 by AP48a, and all the constants and a sufficient threshold for d are explicit rational-arithmetic quantities. At p>k+2, outside the fixed coefficient numerator/denominator primes for b_k,r_k,ψ₀, and with the Bernoulli test of AP48b nonzero, we have ν=A=L=0. Thus d≥p+2 suffices for W to be primitive (r=1). This unconditional deep-cusp estimate is stronger in its domain than the conditional parameter estimate of AP42.4: there is no raw p^{k+1} factor in the actual integral cohomology norm of a primitive bottom element.

On the CB16 CRT line at an unselected active cusp the generator is p e_k. The actual local cohomological alternating map (ρ∧res_p)/p takes it to W. Hence (50.3) bounds the forward and inverse costs in its image line; the passage to the actual carrying lattice J_k has exactly the CB16 sandwich overhead. This does not cover shallow nonselected cusps, or selected-cusp *forward* loss (AP34's elementary moment estimate at the selected cusp gives logarithmic, not linear, divisibility). We do not assert uniform control of all primes, the actual filtered integral geometry, or a common map on CB16's rational line. This precise positive result is independent of AP47.

## AP50c. A common cyclotomic system and the limitation of its maximal saturated lattice

The compatible finite moments defining s_{n,p} are defined over Q as well as over Q_p. Let s^{glob}_{n,p} denote the global integral classes; localization is the displayed local class. This is one global trace construction for each coefficient prime, with the same rational normalization. We need not posit a comparison of their Betti or motivic real norms. For n odd≥3 the s_{n,2}^{glob} is rationally nonzero by AP48a. For any fixed p, every local H¹(Q_l,Q_p(n)) for l≠p is zero: in the local Euler characteristic formula away from the coefficient prime its dimension is the sum of H⁰(V) and H⁰(V^*(1)), both zero by the nontrivial unramified Frobenius weights n and 1−n. Equivalently use the tame-inertia and unramified inflation-restriction sequences. Thus a detector valued in a single fixed-coefficient local H¹ of this bottom Tate representation cannot retain the nonzero tests at all residue primes. A common object would have to compare the different coefficient realizations, not treat them as one fixed-coefficient adelic group.

There is also a precise obstruction to defining an automatic global saturated arithmetic target by the local norms of this system. Use its abstract common rational coefficient line Q s with the specified localization s↦s_{n,p}. If s_{n,p}≠0, put j_p as in AP50b; if s_{n,p}=0 put j_p=∞. All finite j_p≥0, because the classes are integral. The inverse images of actual local integral cohomology define the rational intersection
$$
 \mathcal S_n=\{a\in\mathbb Q:\ v_p(a)\ge-j_p\ \text{at every }p\text{ with }j_p<\infty\}.
$$
It is a full rank-one Z-lattice if and only if every j_p is finite and only finitely many are positive. Indeed it contains Z. If one j_p=∞ it contains all p^{-r}; if infinitely many j_p>0 it contains 1/p for infinitely many primes. Neither subgroup is finitely generated. In the remaining case it is exactly (∏p^{j_p})^{-1}Z. In particular proving a global saturated rank-one lattice by this definition would require more than AP48's local nonvanishing/finite test results. Even a single rationally vanishing local class destroys this construction. For p>k+2, the exceptional condition j_p>0 is exactly the AP48 Bernoulli congruence failure (or local zero); finite computations do not prove finite support. The smaller chosen lattice Z s is always integral in this abstract sense, but its inverse comparison with the actual local images costs Σ j_p log p where defined and has no proof of finite support or an independently controlled sum. The scalar p^n in a period coordinate must not be confused with j_p in this integral comparison.

Moreover neither this diagonal system nor choosing its abstract integral coefficient lattice removes the AP46 linear forward obstruction: the nonselected universal cusp specialization is a fixed nonzero multiple of s, while the partially saturated CB16 line has p^{-m_p} at the selected cusp. For example at coefficient 2 we have an actual primitive nonzero s_{n,2}. On the balanced family a=2^m, b=2^m+1, c=2^{m+1}+1 with m large, the active selected depth and collision exponent differ from m only by bounded constants. The known CRT lower inclusion in J_k has a generator with coefficient 2^{1-m+O_k(1)} relative to e_k. Either nonselected universal map has a fixed nonzero image in the 2-adic line. Giving that line any fixed independent lattice (in particular AP48a's actual lattice) forces positive forward cost ≥m log2−O_k(1)=h−O_k(1). This uses the same class at every input and the actual lattice inclusion, not an independently chosen placewise multiplier. AP46's obstruction therefore persists even with the unconditional dyadic normalization and even if all odd-prime constants were nonzero. Taking a direct sum of the fixed nonselected maps cannot improve the max operator norm. A genuinely new relative map is required to preserve selected-cusp vanishing, other-cusp boundary values, real comparison, and the AP36/A90 ideal factors in the same object. The results here do not meet that gate.
