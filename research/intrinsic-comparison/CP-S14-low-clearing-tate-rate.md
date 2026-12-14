# CP-S14-T — Sharp sublinear-clearing diagonal rate for the actual three-site Tate tensor

S-014 continuation, F0.7b-M/T, on CP093 main 9603129d23deab9d32995ed745fe58d7094222dd; issue #43. This is a cost-sensitive native comparison on the same arithmetic tensor of T01–02, not the modular quotient of T05/T22. We close the other endpoint of T4/T8's rectangular tradeoff and strengthen the all-cost upper bound. Classical tight-support subrank is an essential external input for the three-site lower endpoint; the mixed-characteristic integral lift, bounded graded descent and valuation-sensitive upper proof are given explicitly. No general ATG/ACH theorem or target arithmetic inequality is assumed.

Direct project inputs and credit: [CP-T01](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/735a3f92665ba312e2f8386dc2519d17bfb1f78e/checkpoints/CP-T01-native-hopf-conductor-and-pressure.md), T1/T3/T4; [CP-T02](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4c75035a1efdb96cfb416befb430fb48fd3285bd/checkpoints/CP-T02-sharp-native-clearing-and-precision-correspondences.md), T7/T8; [CP090-N](conductor-restriction-pressure.md); actual A268 Hopf/Cartier coefficient, [CP086-G](graded-lattice-chains.md), CP093-N and S13-N at 5d48a7314a6845631a9491acefb3c0f938d2e829. T04/05 are distinct marked and modular/adelic results. The classical input is Strassen, *Degeneration and complexity of bilinear maps: some asymptotic spectra*, J. Reine Angew. Math. 413 (1991), 127–180, Lemma 5.1 and Theorem 6.7, as stated and discussed in Christandl–Vrana–Zuiddam, [Universal points in the asymptotic spectrum of tensors, arXiv:1709.07851v3](https://arxiv.org/abs/1709.07851v3), Theorem 4.4 and §4.2.1, pp.31–36 of the PDF (actual theorem, definition of free diagonal, and formula (31) inspected, including page images). The equivalent maximum-entropy constant also appears in Kleinberg–Sawin–Speyer and Pebody's tri-colored sum-free results, but no assertion about exact cap set growth is used. Do not claim that the classical entropy constant is new.

## S14-T1. Exact mixed-characteristic coefficient valuation

Use T01's actual finite Tate root coefficient at fixed N=p^n, A=Z_p, B=A[r]/(r^N-p), q=p^D U, D=2d, with actual unit U and graded coordinate algebra
\[
E=\prod_{a=0}^{N-1} B[x_a]/(x_a^N-U^a).
\]
Use its actual perfect Cartier pairing as in T01 to obtain the k-input multiplication tensor \(T_k(E)\), with k+1 independently acting sites. In this note k>=2 and write \(\ell=k+1\). All valuations are normalized by \(v_p(p)=1\), including after finite extensions. The output diagonal tensor \(\Delta_s^{(\ell)}\) has all target grades zero, with the usual diagonal entries 1. This is T01's integral independent-site restriction category (not a Hopf homomorphism, prescribed evaluation return or original supported mark).

The finite-place upper bound may be proved after one finite extension O of B containing a unit root \(\beta_a^N=U^a\) for each a. This does not authorize an uncharged splitting extension in a construction; the actual lower construction below requires no such extension. In component a use \(y=x_a-\beta_a\), an integral unimodular basis change (ungraded for the upper bound). Its actual equation is
\[
 y^N+\sum_{j=1}^{N-1}\binom Nj\beta_a^j y^{N-j}=0.
\]
Use coefficient extraction \(\lambda_a(y^{N-1})=1,\ \lambda_a(y^i)=0\) for 0<=i<N-1. The associative Gram matrix is triangular unit-antidiagonal in the reversed basis, so identifies the output with a dual site integrally. This is the actual pairing of T4, not the trace pairing with nonunit determinant. Put
\[
 L_{N-1+u}=\lambda_a(y^{N-1+u})=\beta_a^u A_u,\quad
 A_0=1,\ A_u=0\ (u<0),
 \qquad A_u=-\sum_{j=1}^{N-1}\binom Nj A_{u-j}\ (u>0).
 \tag{S1}
\]
The coefficient formula follows by the monic relation and is independent of the unit root up to the displayed unit. In particular it applies for every top component, with no numerical period approximation.

Set \(\phi=N-N/p=\varphi(N)\). For \(1\le j<N\),
\[
 v_p\binom Nj=n-v_p(j)=b,\qquad j\le N-p^{n-b},\qquad
 {j\over b}\le {N(1-p^{-b})\over b}\le\phi.
\]
The first equality follows from \(\binom Nj=(N/j)\binom{N-1}{j-1}\), since every coefficient of row N-1 is a p-unit (Lucas, or the polynomial identity modulo p). The final inequality is the average of b consecutive terms of the geometric progression \(1,1/p,\ldots\). Equality holds only at j=phi, b=1. Thus (S1) gives by induction
\[
 v_p(A_u)\ge \lceil u/\phi\rceil,\qquad
 v_p(A_{b\phi})=b\quad(b\ge0).                         \tag{S2}
\]
For equality expand the recurrence as a sum over compositions of u with parts in [1,N-1]. Each summand costs at least u/phi; for u=b phi the unique composition attaining valuation b has all b parts equal phi, with product \((-\binom N\phi)^b\). Every other summand has strictly larger integral valuation. This proves sharpness of the uniform slope, not equality for every coefficient. Cancellation at other u is possible and is retained in the actual valuation list. This strengthens T4's rho>=1/N to the exact slope 1/phi on the shifted-root coefficient chart. The improvement is a valid bound for every original restriction because extension only enlarges the admissible integral maps.

## S14-T2. Arithmetic type pressure for arbitrary scalar cost

Take m grouped native tensor powers. The actual Frobenius-dual tensor in the shifted basis has coefficient zero unless top labels agree in each position and the sum of the ell local digit indices is at least N-1. Otherwise its coefficient is the product of the actual L terms. Suppose H_m copies admit independent integral maps to \(\alpha\Delta_s^{(\ell)}\), where \(c=v_p(\alpha)\ge0\), alpha nonzero (no approximation). Allow any actual finite DVR extension for the lower bound. Let each site's digit word weight be its sum of indices. By (S2), a nonzero coefficient of valuation <=c must have total weight across sites at most \(m(N-1)+\phi c\). Hence for every t>=0
\[
 \boxed{
 s\le \ell H_m N^m
       \Big(\sum_{i=0}^{N-1}e^{-ti}\Big)^m
       \exp\big({t\over\ell}(m(N-1)+\phi c)\big).
 }                                                        \tag{S3}
\]
Here is the integral step, since simply reducing the target modulo p would lose the scalar. Let U_i be the span of basis words at site i with weight <=(m(N-1)+phi c)/ell. All coefficients outside the union of those slices have valuation >c. Apply the integral factor maps, saturate the images of U_i inside the free target modules over O, and project to their free quotients. The projected alpha-diagonal is divisible by alpha times the maximal ideal. Cancel alpha in this free module, then reduce modulo the maximal ideal. The residue diagonal has slice rank s over every field: for ell=2 use matrix rank, and for ell>2 choose a covector annihilating the first slice subspace with at least s-dim U_1 nonzero coordinates (sum normalized pivot vectors of a basis for its annihilator); contract and induct on the remaining diagonal coordinates. Thus s<=sum ranks of saturated low slices. Counting their words by exponential Markov gives (S3). This verifies T4's necessary saturation step on the sharper actual valuation bound.

A second bound retains all coefficient valuations, including cancellations. Define the finite support
\[
 {\cal A}_{N,\ell}=\{(i_1,\ldots,i_\ell)\in[0,N-1]^\ell:
           i_1+\cdots+i_\ell\ge N-1,\ A_{\sum i-(N-1)}\ne0\}
\]
and its actual nonnegative integer cost \(w(\mathbf i)=v_p(A_{\sum i-(N-1)})\). For \(\gamma\ge0\) set
\[
 H_\ell(\gamma)=\max_{P\in{\cal P}({\cal A}_{N,\ell}),\ {\mathbb E}_P w\le\gamma}
                   \min_i H(P_i),
 \qquad H(P_i)=-\sum_j P_i(j)\log P_i(j).
\]
All logs natural. Compactness gives a maximum; the support and cost are symmetric, so symmetrizing a distribution can only increase the minimum marginal entropy, by concavity. Thus it is equivalently a finite concave entropy maximization on symmetric distributions under a linear cost constraint (not an asymptotic-spectrum axiom). The exact finite type upper is
\[
 \boxed{
 s\le \ell H_m N^m (m+1)^N \exp(m H_\ell(c/m)).
 }                                                        \tag{S4}
\]
Indeed each nonzero coefficient with valuation <=c defines a joint digit type P with mean cost <=c/m. At least one of its marginal words has entropy <=H_\ell(c/m). At every site retain in the low slice all words of entropy at most this threshold. Each such digit type has at most exp(m H(P_i)) words, and at most (m+1)^N types occur. All other coefficients have valuation >c; repeat the saturated projection and cancellation proof. The actual top labels contribute N^m, not N^(ell m). This is an upper bound for **all** nonaligned restrictions, not a claim that every feasible joint type admits an integral diagonal extraction.

By (S2), symmetrizing gives mean digit <=(N-1+phi gamma)/ell. Therefore \(H_\ell(\gamma)\) is at most the maximum single-letter entropy at this mean bound, i.e.
\[
 \inf_{t\ge0}\left(\log\sum_{i=0}^{N-1}e^{-ti}
                      +t(N-1+\phi\gamma)/\ell\right).
\]
This follows from the elementary Gibbs variational principle. Thus (S4) may sharpen the rate in (S3); combine also with CP090-N2's independent evaluation-lattice pressure. We do not assert which upper is best at every positive clearing rate. Both bounds also hold for actual coarse convolution L_m with at most a fixed additive cost in c: T3 embeds its native order between p times and one times the split extension of L_m, and the explicit multiplication-tensor restriction directions cost at most k or one p-unit. No linear per-copy carry from separately coarsening factors has been hidden.

## S14-T3. Exact endpoint at zero asymptotic clearing, three sites

Let k=2. Define
\[
 \Theta_N=\min_{0<x\le1} \left(\sum_{j=0}^{N-1}x^j\right)x^{-(N-1)/3}.
 \tag{S5}
\]
The minimum is the exponential of the maximum entropy of a digit distribution of mean <=(N-1)/3, with unique minimizing x in (0,1). It equals the classical constant z(N) of Strassen's reduced-polynomial multiplication result; in CVZ §4.2.1 formula (31) substitute x=1/gamma. Their Theorem 4.4 concerns **free diagonals in the support** (monomial restrictions), not merely arbitrary linear subrank. On the tight support
\[
 \Phi_N=\{(i,j,l)\in[0,N-1]^3:i+j+l=N-1\}
\]
it gives \(\lim_{m\to\infty}Q(\Phi_N^{\times m})^{1/m}=\Theta_N\). Here Q counts diagonals whose three marginal sets contain no other support edge. This exact support theorem is the only imported ingredient needed for the sharp lower endpoint. It applies for any integer N>=2; the prime-power restriction enters our actual arithmetic upper. No general tight-support equality for four or more sites is assumed (CVZ Remark 4.7 explicitly warns against it).

**Theorem.** For the actual native three-site multiplication tensor \(T_2(E)\), among restrictions with \(\log H_m=o(m)\) and \(c_m=o(m)\), the largest possible exponential diagonal-output rate is exactly
\[
 \boxed{
 \sup\limsup_{m\to\infty}\frac{\log s_m}{m}
       =\log N+\log\Theta_N .
 }                                                        \tag{S6}
\]
It is attained as a limit with **one source copy** at every sufficiently large exponent and a bounded original-base scalar (at most \(p^3\)). The same rate holds for the actual coarse convolution order \(L_m=(E^{\otimes_B m})_0\). Over the ungraded monic coefficient chart the lower construction has scalar 1. We do NOT claim that scalar 1 suffices for the native graded category itself.

Upper: (S3) with ell=3, c_m/m→0 and subexponential H_m gives log N+log Theta_N by choosing its fixed minimizing t. Equivalently (S4) has H_3(0)=log Theta_N, since its zero-cost support is exactly Phi_N, and continuity from above follows by compactness. This is robust to scalar costs growing sublinearly, even if they kill the entire mod-p target, because saturation precedes scalar cancellation.

Lower (exact arithmetic lift). No splitting root is required. On the original ungraded B-algebra use the shifted basis \(y=x_a-c_a\), with c_a any actual integral lift (for instance the integer residue root used in T4). The monic equation guarantees lambda(y^q)=0 for q<N-1 and =1 at q=N-1, regardless of higher coefficients. All changes of basis and the output Frobenius Gram identification are integral isomorphisms over B. For each m let D be a free diagonal of Phi_N^m of maximum size. Pigeonhole its members by the three total digit weights of their words. There are at most (m(N-1)+1)^3 choices. Keep a largest class D', with fixed respective site weights w_1,w_2,w_3, whose sum is m(N-1).

Take the coordinate restriction to the three marginal word sets of D'. If any actual mixed-characteristic tensor coefficient survives, each local triple has digit sum >=N-1 by the displayed lambda property. Its total weight over all positions is exactly m(N-1), so equality holds in every position. It is consequently an edge of Phi_N^m and, by freeness, exactly one selected diagonal member. Its coefficient is 1. This proves an exact restriction of the actual integral multiplication tensor to the diagonal with no p-clearing on this ungraded chart; higher monic coefficients are not approximated by zero. The same choice on each of the N^m top tuples gives the diagonal of size
\[
 N^m |D'|\ge {N^m Q(\Phi_N^{\times m})\over(m(N-1)+1)^3},
\]
since entries mixing top tuples vanish. This supplies the optimal rate by the classical monomial theorem. The fixed-weight argument is closely related to the elementary weight/type passage in CVZ Lemma 4.13; here it is implemented on an actual mixed-characteristic monic coefficient and all retained entries equal the integral unit.

Genuine graded descent (with explicit bounded cost). We can use T8's finite-free descent with the root DVR B itself, rank N over A, rather than a splitting field. On the actual chart \(E_m=E^{\otimes_B m}\), the ordinary multiplication tensor of \(L_m\otimes_A B\) maps to \(p^2 T_2(E_m)\) using the two duals of the p-multiple return and inclusion on the output; this is T3's actual lattice inclusion \(pE_m\subset L_m\otimes B\subset E_m\). Compose with the scalar-one restriction just constructed. Since its scalar p^2 is in A, T8's basis-expansion/retraction of 1 lemma gives exactly N² copies of \(T_2(L_m)\) (ordinary A-linear maps), scalar p² and same diagonal size. Briefly, expand two factor maps in a fixed A-basis of B and apply the A-linear retraction of 1 to the last multiplied coefficient. The unit is primitive in B so such a retraction exists. Summing over the N² basis choices is precisely the desired output. The native restriction from \(T_2(E_m)\) to the scalar-extended \(p T_2(L_m)\) has grade-zero maps by T3 (dual inclusion on inputs, p-multiple return on output). Compose to obtain an **actual native graded** comparison with scalar p³ and N² copies, without any field of point values, localization in p or independent loss of a phase by taking invariants. Finally two additional native tensor factors supply the size-N² top-component diagonal at scalar 1 (T1's primitive idempotent extraction, which is grade zero), realizing those N² copies inside one tensor power of exponent m+2. The same rate holds on every sufficiently large exponent, since m+2 differs from m by a fixed constant. The same argument for L_{m+2} uses its actual top-component direct-product decomposition and the corresponding subalgebras, or T3's bounded converse comparison with the native tensor; in the latter method the extra scalar is at most p², still bounded. No equality of separately coarsened powers is asserted.

This gives the exact low-clearing endpoint of the cost-sensitive tradeoff on a genuine native arithmetic tensor, complementing T8's exact full rate \(2\log N\) at cost n/2 for k=2. In particular it distinguishes the ordinary modular quotient, where the tensor has the full split-diagonal modular rate, from exact sublinear-clearing native restrictions. Since \(\Theta_N<N\) (uniform digit mean (N-1)/2 is strictly too large), the distinction is strict even though all individual cuts have full generic rank. This is an exact obstruction to conflating T22's modular spectrum with an uncharged arithmetic restriction. For the actual p=5,N=5 example, \(\Theta_5\) is approximately 4.46158, hence the sharp diagonal growth factor is approximately 22.3079 instead of the full 25; compare the former zero-clearing lower construction N=5 per copy. The constant is classical, but this realization and bounded native comparison are not consequences of the generic equivalence of semisimple algebras.

## S14-T4. Other rates and limitations

For k=2 tensor together fractions of the S6 lower construction and T8's full-rate construction. At fixed N this gives the achievable rate
\[
 \log N+\log\Theta_N+
  \min(1,2\gamma/n)\big(\log N-\log\Theta_N\big)
\]
at asymptotic scalar cost gamma>=0, with one copy and explicit bounded overheads. The whole type-family T7.2 can also be combined with S6; take the upper concave envelope of these available lower pairs. The upper bounds S3–S4 and CP090-N2 constrain the intervening tradeoff. We do not claim the entire curve is determined. At k>2 the upper bounds remain valid; the tight-support lower theorem used for exactness here is only three-site. At fixed root level our estimates charge a fixed number of auxiliary sites/copies; growing N requires new uniform estimates (even the support theorem convergence is not uniform). We have not proved a global finite-real comparison with the actual Hodge metrics, preservation of evaluation marks, or the original supported Frobenius/cup/W paths. In particular the unmarked diagonal extraction must not be used as if it were a nonzero higher marked comparison. No independent degree or full native ATG equivalence follows.

Verification: original exact checker and output in computations/support/CP-S14. The asymptotic lower uses the cited classical theorem, not finite matching experiments. The elementary coefficient, saturation and descent proofs supply the new arithmetic content. No numerical period calculation, actual syntomic group computation or kernel replay.
