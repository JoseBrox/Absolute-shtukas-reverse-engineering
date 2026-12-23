# Fixed positive prices on paired aperture lifts

On the original two separately generated aperture windows, one fixed product price can distinguish the coefficient lists retained near their actual label frequencies. An exact two-slot calculation also reverses the order of two declared scalar lift energies at a positive price. Neither statement determines the norm of the original physical lifts. A physical comparison requires the metric hypotheses in §§4–5.

## 1. One common retained ordinary lattice

Use the original unpadded readings \(s=A,B\) with middle aperture quantiles \(202/240,203/240\) from [the two-window comparison](ordinary-overlap-after-separate-aperture-generation.md). Keep the original coefficients, paths, and each reading's own two supporting thresholds. Write \(M=6^N\), \(h_N=\lceil N^{5/4}\rceil\), and \(\rho_A=101/960,\ \rho_B=203/1920\) for the actual supporting frequencies of the original label \(k=(2+,1)\). These frequencies are the mass \(3a_s/4\) of its own strict source rectangle divided by the full one-slot rank six. In particular \(\rho_B-\rho_A=1/1920\). Fix \(0<\tau<1\) before taking \(N\to\infty\), and price every original word \(\mathbf i\) by \(z_{\mathbf i}=\tau^{2n(\mathbf i)}\), where \(n(\mathbf i)\) counts \(k\).

Let \(I_s\) be the actual ordinary image of the separate admitted window and \(S_s\) the full strict image. Inside the original strict source keep reading \(s\)'s own score cuts, with a common vanishing tolerance \(\eta_N\ge2N^{-1/8}\), and retain only words satisfying
\[
             \big|n(\mathbf i)/N-\rho_s\big|\le\epsilon_N,\qquad
             \epsilon_N=2N^{-1/8}.
\]
Denote the ordinary image of this list by \(T_s\). In each surviving word the score cuts are primitive restrictions on the original paths; the count test omits whole named summands. Thus \(T_s\) is primitive inside \(S_s\), and the original strict score and count laws give
\[
 b_s=r(S_s)-r(T_s)
       =O\!\left(Me^{-cN\eta_N^2}+Me^{-cN^{3/4}}\right).
\]
Put \(K=I_A\cap I_B\) and \(K^{\flat}=T_A\cap T_B\), with both intersections taken before reduction. Generic modularity and ordinary denominator clearing give \(r(K^{\flat})\ge M-b_A-b_B\). Every element of \(K^{\flat}\) has actual ordinary lifts in both retained lists, using each reading's own count band.

At every fixed prime, the intrinsic depth-\(h_N\) extra loss from \(K\) to \(K^{\flat}\) is \(o(NM)\). Indeed, intersect \(K\) successively with \(S_A,T_A,S_B,T_B\). Each outside step costs at most the ordinary length of \(I_s/(I_s\cap S_s)\), locally at \(p\). The strict conductor \(p^{NH_p}X_N\subset S_s\), with \(H_p=v_p(3)+\max_r v_p(q_r)\), makes this outside length visible at \(h_N\) for large \(N\). The equal separate strict and actual rates, together with the retained strict image \(T_s\), bound it by \(o(NM)+h_Nb_s\). Each of the other steps is a primitive restriction of rank loss at most \(b_s\) and costs at most \(h_Nb_s\) intrinsically. Subadditivity under quotient by \(p^{h_N}\) proves the claim without interchanging an ordinary meet and reduction.

## 2. Fixed-price coefficient determinants

The full price Gram remains the same in both readings:
\[
 G_N(\tau)=G_1(\tau)^{\otimes N},\qquad
 G_1(\tau)=B_0\,\operatorname{diag}(1,\ldots,\tau^2,\ldots,1)B_0^t ,
\]
where \(B_0\) is the original six-by-24 coefficient array and \(\tau^2\) is on \(k\). The exact one-slot determinant is \(271217948+44380341\tau^2\), and \(\|B_0\|_{\mathrm F}^2=414\).

As in [the signed-square comparison](three-companion-apertures-on-the-cyclic-rectangular-orbit.md#4-paying-the-same-minors-in-the-coefficient-gram) and [the paired comparison](ordinary-overlap-after-separate-aperture-generation.md), for each reading \(s\) and every fixed finite prime set \(\mathcal P\),
\[
 \begin{gathered}
 2\sum_{p\in\mathcal P}(\log p)
   \big[h_NM-\operatorname{len}_{p,h_N}(K^{\flat})\big]
  +NM\big[\log(20/17)+2\rho_s\log\tau\big]\\
 \le \log\det G_N(\tau)+o(NM).
 \end{gathered}\tag{1}
\]
Here \(\operatorname{len}_{p,h_N}\) is the ordinary image length in the common ambient reduction. One can use the original signed sector squares: each word occurs in weighted rank at most \((17/20)^N\), since left labels 1 and 4 are absent on the common bottom piece and labels 2 and 3 on \(P_V\). Thus capacities \((20/17)^N\) times the sector rank weights are allowed. The sum of the signed valuation bounds is paid by that same Gram, with exact pre-deletion incidence \(2NM\rho_s\log\tau\). Alternatively, the stronger published single-reading slack already gives (1): the AP26X strict meet differs from either strict marginal by \(O_p(M\sqrt N)\), and restricting both sources to the count bands costs at most \(h_N(b_A+b_B)\) more. The **numerical full-Gram bound is inherited**. It does not assert that the separate signed minors are a common physical lift basis.

Now keep the actual admitted original words in each count band that have nonzero admitted source. Let \(H_s(\tau)\) be their coefficient Gram, using only their literal columns and the same original prices. Its coefficient rank \(r_s\) is at least \(M-b_s\): the retained strict image lies in its coefficient span tensored with the common physical carrier. The price-one pseudo-determinant satisfies \(1\le\operatorname{pdet}H_s(1)\le414^{N r_s}\), by the integer sum of squared maximal minors and the tensor coefficient norm bound. On the coefficient span the priced Gram is bounded above and below by the price-one Gram multiplied respectively by the maximum and minimum price in its count band. Consequently
\[
 \log\operatorname{pdet}H_A(\tau)-\log\operatorname{pdet}H_B(\tau)
 \ \ge\ NM\left[2(\rho_B-\rho_A)|\log\tau|-\log414-o(1)\right].       \tag{2}
\]
For example, the right side is positive to leading order at the fixed price parameter \(\tau=2^{-20000}\). These are determinants of the **retained coefficient lists** on their respective coefficient spans, not of physical lifts or quotient forms on \(K^{\flat}\).

## 3. Exact two-slot reversal for literal scalar routes

Use the [spill-preserving two-slot block](spill-preserving-two-slot-priced-block.md) on the original right name \(2+\), so \(q=7\) and its left label \(1\) is the priced label. Keep the actual physical routes \(E=T+P\), with \(T(d)=d+h(d)\) and \(P(d)\) the literal earlier projection. The original paired axes \(X=e_1T-e_2P,\ Y=e_1T\) use the lift lists
\[
 \begin{aligned}
 \text{lower:}\quad X&=(3,T)-(2,E),\\
 qY&=q[(3,T)-(2,E)]+(4,P)-(1,P);\\[2pt]
 \text{higher:}\quad qX&=q(1,T)+(1,P)-(4,P),\\
 Y&=(1,T).
 \end{aligned}
\]
Append the same actual high-score suffix from that construction if embedding the block into the score-only windows of length \(N\ge3\). It contributes the same scalar price factor to both readings. This suffix need not satisfy the count bands of §1.

Declare scalar route energy as in the two-slot block, without assigning a norm to the physical graphs. With \(u=\tau^{-2}\) the one-slot energies on the literal lists are
\[
 A_0=\begin{pmatrix}2&2q\\2q&2q^2+1+u\end{pmatrix},\qquad
 A_1=\begin{pmatrix}(q^2+1)u+1&qu\\qu&u\end{pmatrix}.
\]
The lower route catalogue is injective in its two \(T\)-directions and two \(P\)-directions; the higher is injective in its \(e_1T\) direction and two \(P\)-directions. Thus these are exact least scalar energies **within the declared catalogues**. On the common two-slot axes \(q^2XX,qXY,qYX,q^2YY\) put \(P_s=D_s(A_s\otimes A_s)D_s\), where \(D_0=\operatorname{diag}(q^2,1,1,1)\) and \(D_1=\operatorname{diag}(1,1,1,q^2)\). The full determinant ratio is \(u^4/16\).

On the two exchanged axes \(qXY,qYX\), both forms are diagonal in the symmetric and antisymmetric directions. The higher-minus-lower eigenvalue differences are, respectively,
\[
 (u-2)\big[(2q^2+1)u+4q^2+1\big],\qquad (u-2)(u+1).
\]
They reverse sign at \(\tau=1/\sqrt2\); the paired sum on these two axes is at most twice the larger form. At \(q=7,\tau=1/2\) the lower, higher, and paired determinants on these axes are \(4020,31760,59700\), while at \(\tau=3/4\) the higher-to-lower determinant ratio is \(3776/5367<1\). These identities are checked by the [exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/fixed-positive-price-paired-lifts). The reversal concerns the literal local scalar routes only, not the optimum over all words in the supporting windows and not a physical norm.

## 4. Conditional physical volume gap

Suppose there are faithful finite real realizations of the actual cut maps with a common physical tensor Hilbert carrier. Require the inherited source norm to be an **orthogonal direct sum over distinct original word-labelled summands**, with the fixed physical metric within each word. Require the actual word-domain inclusions into the common tensor Hilbert carrier to be isometric or contractive. No orthogonality of *images* of different words, or of physical graph spills, is assumed. These hypotheses make the actual unpriced admitted covariance bounded above by \(B_0^{\otimes N}(B_0^{\otimes N})^t\otimes I\): each word contribution uses its contractive inclusion, and the sum is over orthogonal source summands. Arbitrary cross-word metrics would require separate quantitative equivalence estimates and are not covered by this bound.

In a realization with one-slot physical rank unit \(d\), let \(\sigma_A\) be the actual one-slot strict A-map in its declared source and target metrics, with its product realizing the strict tensor map. Assume a uniform bound along the realizations on the normalized positive-log inverse singular-value sum
\[
                  \Gamma_A=\frac1{6d}\sum_j\log^+s_j(\sigma_A^{-1}).
\]
Here \(\log^+x=\max(0,\log x)\). This is a determinant-scale hypothesis; a uniform bound for the inverse operator norm suffices. For example, in a genuine integral counting realization with target covolume one, bounded normalized log covolume of the strict source also suffices under the forward norm bound: \(|\det\sigma_A|=[X:S_A]/\operatorname{covol}(\mathrm{source})\). Neither bound follows from abstract primitivity of a graph splitting.

Use one ordinary basis of \(K^{\flat}\), and let \(J\) be its real span. Divide finite-realization ranks and logarithmic volumes by the common physical rank unit. The actual strict A-inverse on \(J\) yields admissible ordinary lifts. With \(L=\log(1/\tau)\), the log exterior cost of those lifts, relative to the common output volume, is at most \(NM(\rho_A L+\Gamma_A+o(1))\). Indeed, the \(A\) count band increases each lift norm by at most \(\tau^{-\lceil N(\rho_A+\epsilon_N)\rceil}\). The sum of positive log singular values on the entire strict inverse product is at most \(N(6d)^N\Gamma_A\) before normalizing, by tensor multiplication and subadditivity of positive logarithms, and bounds the exterior cost on every subspace.

For the other direction, the [negative count tilt on the actual output](paired-multiword-price-degrees.md#2-cumulative-ranks-below-and-above-the-supporting-frequency) gives an exponentially small rank span \(F_B(m)\) for \(m=\lfloor N(\rho_B-\delta)\rfloor\) and fixed \(\delta>0\). On \(E=J\cap F_B(m)^\perp\), all lower-count adjoints vanish. The actual priced covariance \(Q_B(\tau)\) on the full generic B-image therefore has Rayleigh bound \(\tau^{2(m+1)}\|B_0\|^{2N}\) on \(E\), and bound \(\|B_0\|^{2N}\) on the whole image. For \(x\) in the B-image,
\[
 \langle Q_B^{-1}x,x\rangle\,\langle Q_Bx,x\rangle\ge\|x\|^4 .
\]
Use the **restriction of this inverse form** to \(J\), not the inverse of a covariance compressed to \(J\). Minimax on \(E\) and the whole-image bound give a lower exterior log cost for any B lift, at least \(NM[(\rho_B-\delta)L-\log\|B_0\|-o(1)]\). The codimension of \(E\) is exponentially small in normalized rank. Sending \(\delta\) to zero after \(N\to\infty\) gives a lower normalized B-versus-A volume gap of
\[
                     \frac{L}{1920}-\log\|B_0\|-\Gamma_A.            \tag{3}
\]
The gap compares the least B cost to the stated actual A lifts, and hence also to the least A cost. It is positive at sufficiently small **fixed positive** \(\tau\) when the hypotheses hold. The original Gaussian rank laws do not supply these metric hypotheses.

## 5. Stronger pointwise control and the direct-sum cost

For this further assertion, assume pointwise exponential operator bounds in the same declared metrics: the actual unpriced strict A-inverse on \(J\) has norm at most \(\exp(N\kappa_A+o(N))\), and the actual unpriced admitted B-map has norm at most \(\exp(N\kappa_B+o(N))\). The latter holds with \(\kappa_B=\log\|B_0\|\) under the contractive embedding assumption. A determinant-scale bound on \(\Gamma_A\) alone does not give the assertion below.

Write \(A_N\) for the squared energy form of the chosen strict A-lifts on \(J\), and \(B_N\) for the form of any actual B-lifts of the same ordinary basis, or the least B-quotient form. Suppose \(L/1920>\kappa_A+\kappa_B\). Fix \(\delta>0\) small enough to preserve this inequality with \(\rho_B-\rho_A-\delta\) in place of \(1/1920\). On the subspace \(E\) of §4, the quotient \(A_N/B_N\) is then at most \(e^{-cN}\); on all of \(J\) it is at most \(e^{O(N)}\). These estimates are uniform over the chosen B-lifts, because every B-lift form dominates the least quotient form. Apply minimax on \(B_N^{1/2}E\). All but an exponentially small rank fraction of the generalized eigenvalues of \(A_N\) relative to \(B_N\) are at most \(e^{-cN}\). Summing \(\log(1+\lambda)\) over these eigenvalues and the exceptions yields
\[
       \tfrac12\log\det(A_N+B_N)-\tfrac12\log\det B_N=o(NM).
\]
Thus, under the stronger pointwise hypotheses, pairing the two physical lifts in the direct sum has no leading extra exterior cost over B's own harder budget. The uniform estimate applies to the infimum over actual ordinary B-lifts as well. This does not produce an unconditional common physical metric, a fixed-price theorem for arbitrary prices, or an assembly over arbitrary row projections.
