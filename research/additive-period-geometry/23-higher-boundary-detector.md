# AP42–43 — Full Tate class decomposition and a higher cyclotomic detector

**C-004 / CP-C11.** This note addresses the higher-coordinate determinant and adaptive weight selection. The new cohomological decomposition and the cyclotomic boundary calculation do not require the vertical specialization assertion of AP38. Filtered evaluation of the positive-order terms uses AP38, subject to the precise source-verification qualification in AP47 below. The local good-point specialization at -1 used for the cyclotomic constant is a different, ordinary crystalline specialization at odd p. No integral geometric comparison or common adelic lower bound is claimed.

## AP42a. The full individual classes, including the constant boundary

At an active Tate completion write q=t², d=v_p(t)>0. Label the three local nonzero 2-torsion points O_*=−1, M_+=t, M_-=−t (O_* is not the origin). Use even k≥2, V=Sym^k H_q(1), the ordinary symmetric-power normalization of AP19/AP30, and b_k,r_k as there. Let E_0,E_+,E_- be the three individual level-four Eisenstein classes. Put R=(1/2) times the connecting class of the augmentation Sym^{k+1} H_q -> Q_p, identifying its kernel with V by the inclusion i_k of AP34a. Its top Kummer quotient is (1/2)κ(q)=κ(t), so its normalized residue is 1. This class exists also on the algebraic Kummer parameter curve G_m with q=T².

There is an actual decomposition in local rational H^1:
$$
 E_i=b_k r_i R+\mathbf1_{i=0}C_{p,k}+A_i(t),\qquad
 r_0=1,\quad r_+=r_-=r_k,                                      \tag{42.1}
$$
where
$$
 C_{p,k}=-\frac{\widetilde c_{k+1}(-1)}{4 k!}
 \in H^1(\mathbb Q_p,\mathbb Q_p(k+1))\longrightarrow H^1(\mathbb Q_p,V).
$$
Here the arrow uses the bottom Tate line. The tilde denotes exactly Kings's level N=4 modified cyclotomic element (Definition 3.2.3), the compatible trace of κ(1-Z) times (Z^4)^{⊗k} on Z^M=−1, M=p^r. It is not a value of the positive-order Tate series. Finally
$$
 A_i(t)=-\frac1{2k!}\sum_{l\in I_i}(\Psi_l^{\epsilon_i})_*P_k(\epsilon_i t^l),       \tag{42.2}
$$
with I_± the positive odd integers and epsilon=±1; I_0 the positive even integers and epsilon=−1. The maps of actual Kummer extensions have top 2l and bottom 4 as in AP34b. The sum converges by the same finite-level tail estimate as AP34b.

**Proof.** At finite level M write the torsion preimages as rows z^M=epsilon t^a with 0≤a<2M, a odd for the moving points, a even for the isolated point. In the first half of the Tate product g(q,z), put Z=q^n z, n≥0, and in the second put Z=q^n/z, n≥1. The l-indices are a+2Mn and 2Mn−a. Each positive integer of the required parity appears once in each half. The change in the [4] torsion vector is a sign in the second half, canceled by even k. There is precisely one additional zero-order row, a=0, n=0 in the first half for the isolated point. Its moment is the cyclotomic moment in the displayed formula, with coefficient one (not two). Consequently the raw g-moment is twice the positive-order sum plus this single constant row.

For C=5 or 13 prime to p, the smoothed theta product and the reindexing after z→z^C give the factor C²−C^{-k} on the whole g-moment, plus a monomial moment B_{M,i}. The power reduction of z^C uses only integral powers of q and z and signs, by the theta formula and g(q,qz)=−z^{-1}g(q,z). The coefficients of the powers depend on the row, not on the roots inside it. Applying Kings's ordinary-power conversion and smoothing normalization gives the factors −1/(2k!) in (42.2) and −1/(4k!) for the constant row. This is the same normalization as AP34, now with the isolated row retained. At p=2 do not discard the signs before forming the rational class.

For completeness the monomial terms can be determined without assuming that their higher coordinates vanish. Form their finite classes on the algebraic G_m with q=T², using the row covers z^M=epsilon T^a. Over K((T)) all the strictly positive-order product terms are M-th powers (characteristic-zero T-adic Hensel), while the zero row is constant. The theta moment and the constant row are norm compatible. The surjection G_{K((T))}->π_1(G_{m,K}) (arithmetic quotient and geometric inertia both surject) gives injectivity on H^1, proving compatibility of the monomial moments on G_m. In rational H^1(G_m,V), the kernel of the geometric residue is H^1(K,Q_p(k+1)), by Hochschild–Serre: geometric invariants are the bottom line, and the coinvariant after the inertia twist is Q_p. The reference class R lifts 1 in the residue and is zero at T=1. Evaluation at T=1 followed by the bottom projection in the canonically split Kummer system therefore detects the constant kernel faithfully.

At T=1, q=1 and z^M=epsilon. The bottom projection of the torsion vector is z^4. A monomial factor q^a z^b times sign has zero bottom projected trace rationally: inversion z↦z^{-1} permutes the same row, preserves the even-power weight, and negates κ(z); the sign contributes only 2-torsion. This proves zero after multiplication by 2 at every finite level, hence zero rationally also for p=2. Thus the rational monomial term is a multiple of R, not a mixture with the constant kernel. Its multiple is precisely b_k r_i by the normalized residue matrix AP19 (the positive-order and constant terms have zero projected valuation). This proves (42.1). Equivalently, on the residue-zero combinations below the monomial term vanishes by this argument. As an independent normalization check, Kings, Corollary 6.3.5 gives precisely −ψ(0,2) c̃_{k+1}(−1)/(4k!) for a zero-residue combination of the three torsion sections. In particular it gives zero for the moving difference but not in general for the other two differences.

## AP42b. All alternating filtered coordinates

Use the Hodge-adapted frame from AP38, b_j^H=(a+log_p(q)b)^{k-j}b^j times the Tate factor, and write s_j for filtered-minus-Frobenius-fixed parameters. The bottom constant has only the last coordinate. Write C for its scalar filtered parameter in that bottom frame. It has no monodromy. For a finite prime this is the usual rational crystalline extension parameter of Q_p(k+1); it is not asserted equal to a rational number.

For j=0,...,k set
$$
 H_j(T)=\sum_{n\ge1}\sigma_{k+1}(n)T^n/n^{j+1},\quad
 F_j(T)=\sum_{n\ {\rm odd}}\sigma_{k+1}(n)T^n/n^{j+1},\quad
 \Gamma_j=(-2)^j(k)_j,\quad A=2^{k-1}/k!.
$$
From the class identity (42.2) and AP38, the positive-order coordinates are
$$
 s_j(A_\pm)=A\Gamma_j[2^{-j-1}(H_j(t^2)-2^{k-j}H_j(t^4))\pm F_j(t)],\\
 s_j(A_0)=A\Gamma_j 2^{k-j}[-H_j(t^2)+2^{-j}H_j(t^4)].
$$
Indeed, the summand l^{k-j} m^{-j-1} with n=lm becomes l^{k+1}/n^{j+1}; split by the parity of l and m. The sum of the three coefficients inside the factor A Gamma_j is (2^{-j}−2^{k-j})H_j(t²). The reference has Hodge coordinates (1/2)(−1)^j(k)_j log_p(q)^{j+1}/(j+1)!, obtained by expanding the two augmentation lifts; we need not use their explicit values since the alternating operation cancels R exactly.

Return to CB16, all three channels active. On e_k=eta wedge xi use the vector-valued alternating test
$$
 W_j=(\rho\wedge s_j)(e_k)=s_j(\xi-\rho(\xi)\eta),\qquad \rho(\eta)=1.
$$
Here rho is AP35's local normalized valuation. At the selected isolated cusp xi is the moving difference divided by b_k(1−r_k). At either other cusp orient xi as the difference isolated minus moving M_epsilon divided by the same scalar; the opposite orientation negates the answer. Put u=2^k/[k! b_k(1−r_k)], c=u/2 and
$$
 \psi_0=\frac1{b_k(1-r_k)}-\frac1{b_k(1+2r_k)}
       =\frac{3r_k}{b_k(1-r_k)(1+2r_k)}.
$$
The sum normalization of eta is 1/[b_k(1+2r_k)]. Equations (42.1–2) give
$$
 \boxed{W_j=u\Gamma_j F_j(t)\quad\text{at the selected cusp},}
$$
$$
 \boxed{W_j=c\Gamma_j[-\epsilon F_j(t)-3\,2^{k-j}H_j(t^2)+3\,2^{k-2j-1}H_j(t^4)]
       +\mathbf1_{j=k}\psi_0 C\quad\text{at either other cusp}.}                    \tag{42.3}
$$
The first coordinates recover AP35 exactly, since k>0. The last coordinate at the two unmodified cusps has a new constant cyclotomic term. These are simultaneous coordinates on one actual extension-class space, not separate choices of maps at each weight grade. The eigenframe vector is the integral binomial translate of this vector, with integral inverse, by log_p(q). Thus the minimum valuation is the same in both frames.

**Depth bound.** For all p let beta=max(0,max_{r≥1}((k+1)r−(p^r−1))). Every positive-order contribution in (42.3) has valuation at least d+v_p(c)−beta. For F_j this is the coefficient bound of AP38. For H_j use the same coefficient estimate with t² or t⁴; the powers multiplying H_j become integral after multiplying by Gamma_j except possibly one factor 1/2 for H_j(t⁴) at j=k, which is covered by its additional positive order. In the selected case use B_{p,k} of AP38 and u instead, so beta can be replaced by zero at 2 in the odd-only series. For the unselected case let r=v_p(ψ_0 C), with infinity allowed. Then
$$
 \min(r,d+v_p(c)-\beta)\le \min_j v_p(W_j)
 \le \min(d+v_p(c),r+\beta).                                    \tag{42.4}
$$
For the upper bound, if r<d+v_p(c)−beta, the bottom constant strictly dominates its positive-order tail. Otherwise the first coordinate, whose valuation is exactly d+v_p(c) by AP35, supplies the bound. The selected case has min valuation between d+v_p(u)−B_{p,k} and d+v_p(u). These estimates are in the specified parameter frame and not yet norms of an integral geometric lattice.

On the CB16 CRT carrying lattice, generator p^{1-m_p}e_k, use W/p. Its image has minimum valuation min_j v_p(W_j)−m_p. Replacing the CRT line by the actual J_k changes the minimum by at most the local CB16 errors (bounded by 2v_p(D_k),2v_p(G_*) in the two directions). At the selected cusp the full depth cancels. At the unselected cusps m_p=0: whenever r is finite, (42.4) bounds inverse loss independently of d. This is an actual local way around AP35's first-coordinate inverse-depth obstruction (subject to AP38 for the full filtered formula). It does not establish common fixed-weight nonvanishing, all-place comparison, or a new metric on the determinant.

## AP43. Adaptive weights for the constant at odd primes

There is a direct good-point computation, independent of the bad-point log-PD map in AP38. For odd p, T=−1 is an integral point of G_m minus {1}, fixed by T↦T^p. In Tsuji's crystalline comparison (Theorem 5.8 and §6) the relative Frobenius defect of Pol^{(n)} is the vector (-1)^{j-1}Li_j^{(p)}(T) in the normalized logarithm basis. Specialize at −1 using the ordinary smooth crystalline PD evaluation (T is a unit, no horizontal log divisor is met, and compatible roots of −1 can all be −1). The Kummer system there splits canonically rationally, and the filtered splitting and Frobenius-fixed splitting in the bottom Tate grade differ by minus the defect divided by 1−p^{-n}. At n=k+1 with even k, this sign is negative. The moment injection i_k has bottom scaling n, and the normalized logarithm basis has bottom scaling n!, giving k! on undoing the injection. The modified level-four moment multiplies the bottom of P_k(−1) by 4^k. Thus with the sign convention of AP38,
$$
 C=4^{k-1}\frac{Li_{k+1}^{(p)}(-1)}{1-p^{-k-1}}\quad(p\ne2).        \tag{43.1}
$$
The bottom projection can be used directly, avoiding the zero-valuation uniqueness argument for the nonsplit Kummer systems. This ordinary-point calculation is not applicable at p=2, where −1 reduces to 1. We leave the dyadic cyclotomic constant as the actual class in (42.1).

Here is a completely effective sufficient nonvanishing test. The depleted function Li_n^{(p)} on the integral affinoid |T|≤1, |1−T|=1 has reduction modulo p^r given by
$$
 \frac{\sum_{1\le a<p^r,\ p\nmid a}T^a/a^n}{1-T^{p^r}} .
$$
The coefficients of the small-disk expansion are periodic modulo p^r. Multiplication by the denominators gives the polynomial congruences proving uniform convergence on this affinoid. The limit agrees with Tsuji's depleted function by its small-disk expansion and analytic continuation on the connected affinoid. At T=−1 (p odd) it follows that its residue is
$$
 \frac12\sum_{a=1}^{p-1}(-1)^a a^{-n}\pmod p.
$$
If this sum is nonzero, v_p(C)=k+1 and r=k+1+v_p(ψ_0). In particular nonvanishing here is certified by finite arithmetic, not a conjectural uniform lower bound for p-adic zeta values.

**Adaptive weight lemma.** For every odd p there exists k divisible by four, 4≤k≤2(p−1), for which the displayed sum at n=k+1 is nonzero. Put g=gcd(4,p−1). As k runs through 4j, 1≤j≤(p−1)/g, the exponents n run over the residue classes congruent to 1 mod g. Consider f(a)=(-1)^a on F_p^*, using least positive representatives. It is an odd function, f(−a)=−f(a). When g=2 the odd characters span the odd functions, and f is not zero. When g=4 the projection onto the characters of exponents 1 mod 4 is (f(a)−i f(ia))/2, where i has order four; it cannot vanish, since f(a),f(ia) are both ±1 and i≠±1. Orthogonality of characters (p−1 a unit in F_p) proves that a coefficient in the specified set is nonzero. This gives the claimed weight bound. At p=3 every odd n gives a nonzero sum, in particular k=4 is allowed.

**Quantitative limited consequence.** At any unselected active odd prime this supplies a local weight with the upper inverse bound in (42.4) controlled by k+1+v_p(ψ_0)+beta, rather than d. Select these weights only for p≤P; k≤2p, beta=O(p) in this range. The sum of the resulting parameter-coordinate and CB16 carrying errors is at most O(P² log(2+P)+P log(2+h)) using the weight height bounds in CB2 and the elementary integer-count bound for the primes. Taking P≤(1+h)^{1/5} makes this sublinear. **This selects different weights at different primes** and is only an aggregate bound for those selected local tests. It does not select a single global exterior column, does not bound the contributions at p>P, and does not provide integral geometric comparisons at the small primes. In particular it does not meet the RAG-P1 or AP4 promotion gate. It gives a concrete test for an adaptive weight construction: either find a global realization of these local selections at controlled complexity or prove fixed-weight nonvanishing and effective size estimates for the constant.

The supplied exact script finds k=4 for every odd prime p≤20000 except 37, where k=8 works. This is finite evidence, not a theorem about the minimum adaptive weight or the size of p-adic L-values at all primes.

## Sources and scope

G. Kings, *Eisenstein classes and elliptic Soulé elements*, arXiv:1304.7161v2 (21 Oct 2013), printed pp.21–22 (Definitions 3.2.2–3, Prop. 3.2.6), §3.3, Theorem 4.7.1, Corollary 6.3.5 (p.45); the constant and its level-four normalization were checked against the actual statements. T. Tsuji, *Crystalline sheaves, syntomic cohomology and p-adic polylogarithms* (2001 seminar notes), Prop. 4.7–8, (4.9), Thm 5.8, §6; compare the source audit in AP47. The conditionality of the vertical evaluation in AP42b is not transferred to the purely cohomological identity or the finite character-sum lemma. No new uniform arithmetic lower bound is inferred.
