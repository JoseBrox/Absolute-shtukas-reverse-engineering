# CP-S14-T — Sharp sublinear-clearing diagonal rate for the actual three-site Tate tensor

S-014 continuation, F0.7b-M/T, on CP093 main 9603129d23deab9d32995ed745fe58d7094222dd; issue #43. This is a cost-sensitive native comparison on the same arithmetic tensor of T01–02, not the modular quotient of T05/T22. We close the other endpoint of T4/T8's rectangular tradeoff and strengthen the all-cost upper bound. Classical tight-support subrank is an essential external input for the three-site lower endpoint; the mixed-characteristic integral lift, exact homogeneous grade cancellation and valuation-sensitive upper proof are given explicitly. No general ATG/ACH theorem or target arithmetic inequality is assumed.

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

Take m grouped native tensor powers. The actual Frobenius-dual tensor in the shifted basis has coefficient zero unless top labels agree in each position and the sum of the ell local digit indices is at least N-1. Otherwise its coefficient is the product of the actual L terms. Suppose H_m copies admit independent integral maps to \(\alpha\Delta_s^{(\ell)}\), where \(c=v_p(\alpha)\ge0\), alpha nonzero (no approximation). For this upper bound on attainable rank, one may extend to a finite DVR containing the required roots; the lower construction uses no such extension. Let each site's digit word weight be its sum of indices. By (S2), a nonzero coefficient of valuation <=c must have total weight across sites at most \(m(N-1)+\phi c\). Hence for every t>=0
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
It is attained as a limit with **one source copy and scalar exactly 1** at every sufficiently large exponent, on the original native graded coefficient. The same holds for the actual coarse convolution order \(L_m=(E^{\otimes_B m})_0\). The construction needs neither a field of splitting points nor any denominator clearing.

Upper: (S3) with ell=3, c_m/m→0 and subexponential H_m gives log N+log Theta_N by choosing its fixed minimizing t. Equivalently (S4) has H_3(0)=log Theta_N, since its zero-cost support is exactly Phi_N, and continuity from above follows by compactness. This is robust to scalar costs growing sublinearly, even if they kill the entire mod-p target, because saturation precedes scalar cancellation.

Lower (exact arithmetic lift in the original monomial basis). For each m let D be a free diagonal of Phi_N^m of maximum size. Pigeonhole its members by their three total digit weights. There are at most (m(N-1)+1)^3 choices. Keep a largest class D', with fixed respective site weights w_1,w_2,w_3, whose sum is m(N-1). Replace the third word l by the output word j=N-1-l coordinatewise, so its total weight is m(N-1)-w_3=w_1+w_2.

Use the actual homogeneous component monomials \(e_{a,i}=x_a^i\) (zero on other components), with grades \(-D a i\bmod N\) in E and \(D a i\bmod N\) in its dual. Here D in the grade formula is the original nome depth, not the free diagonal. In the actual multiplication tensor the coefficient for input indices i_1,i_2 and output j can be nonzero only when the top labels coincide and \(i_1+i_2-j\) is either 0 or N. The corresponding coefficient is 1 or U^a, respectively, by the original monic equation. For any mixed triple of words from the selected marginal sets, the sum of these differences over all positions is zero, by the fixed weights. Hence every surviving coefficient has *no wrap* at any position. It is an edge of Phi_N^m after reversing the third coordinate, and by freeness of D' is precisely a selected diagonal entry, with coefficient 1. This is a literal restriction on the original mixed-characteristic order; no higher coefficient is approximated by zero, no shifted roots are used in the lower construction. It is also possible to use the shifted-basis Frobenius form of T1, because its nonzero entries have total index at least N-1 and the same weight restriction forces equality. The monomial proof is preferable here because it retains the actual grades. The fixed-weight argument is related to CVZ Lemma 4.13; the arithmetic grading correction below is additional.

Perform the same restriction on every top tuple of the m-fold tensor. The monic factors are an actual direct product with primitive top idempotents, so coefficients mixing top tuples vanish. Before imposing grades this is a diagonal of size
\[
 N^m|D'|\ge \frac{N^m Q(\Phi_N^{\times m})}{(m(N-1)+1)^3}.
\]
It remains to show that this rate is achieved by genuinely homogeneous maps to trivial-grade output lines, rather than by ungraded site restrictions.

**Exact grade cancellation with one extra native Tate factor.** Each selected diagonal label has a triple of genuine site grades \(d_1,d_2,d_3\) in the subgroup \(D(\mathbb Z/N)\) of the cyclic grade group. Their sum is zero since all selected entries are unit coefficients of the actual grade-zero multiplication tensor. Pigeonhole the labels by this grade triple; there are at most N² classes, so keep a class of size at least \(N^m|D'|/N^2\). Every chosen site word now has the same grade \(d_i\), irrespective of its top tuple.

Use one additional actual tensor copy at top component a=1. Choose auxiliary input indices \(u_1,u_2\in[0,N-1]\) solving \(D u_i=-d_i\bmod N\), possible by the subgroup condition. Let \(u_3=(u_1+u_2\bmod N)\). In the extra copy the selected monomial triple consists of \(e_{1,u_1}^\vee,e_{1,u_2}^\vee,e_{1,u_3}\), whose grades are \(-d_1,-d_2,-d_3\). Its coefficient is either 1 or U, an actual degree-zero integral unit. Append these same fixed auxiliary indices and top component to each selected label, at the appropriate sites. All extended basis words have grade zero. The literal independent coordinate maps from the three native modules onto the trivial-grade target lines are now genuine integral degree-zero B-linear maps. The auxiliary coefficient multiplies every selected diagonal entry by the same unit; multiply one site map by its inverse, a genuine invariant unit. Thus the exact resulting scalar is 1. If D is zero modulo N or the selected class already has all grades zero, the extra copy can be omitted; the uniform statement uses it.

The same coordinate maps exist on the actual coarse algebra \(L_{m+1}\) with its ordinary duals: each retained input and output monomial is already invariant, hence is the corresponding primitive basis element of its invariant lattice (the residual r exponent is zero). The multiplication of these invariant monomials is precisely the restriction of the original multiplication; the auxiliary inverse unit lies in A on the stated chart. No separate coarse tensor power or split field map is substituted. Therefore the exact unit-scalar comparison is available in both actual categories.

There is one source copy at exponent m+1 and at least \(N^m Q(\Phi_N^{\times m})/[N^2(m(N-1)+1)^3]\) diagonal labels. For each sufficiently large exponent apply the construction with m equal to that exponent minus one. The polynomial and fixed-grade losses are subexponential at fixed N. By the classical tight-support theorem the normalized log size tends to the upper bound. This establishes S6 even with the stricter constraints scalar exactly 1 and one source copy. No auxiliary splitting field, finite-free coefficient descent or scalar budget is necessary. For comparison, T8's coefficient-expansion lemma with the free root coefficient B also gives a bounded p³ construction from the ungraded shifted basis, but the explicit grade cancellation improves that route.

This gives the exact unit-clearing and sublinear-clearing endpoint of the cost-sensitive tradeoff on a genuine native arithmetic tensor, complementing T8's exact full rate \(2\log N\) at cost n/2 for k=2. In particular it distinguishes the ordinary modular quotient, where the tensor has the full split-diagonal modular rate, from exact sublinear-clearing native restrictions. Since \(\Theta_N<N\) (uniform digit mean (N-1)/2 is strictly too large), the distinction is strict even though all individual cuts have full generic rank. This is an exact obstruction to conflating T22's modular spectrum with an uncharged arithmetic restriction. For the actual p=5,N=5 example, \(\Theta_5\) is approximately 4.46158, hence the sharp diagonal growth factor is approximately 22.3079 instead of the full 25; compare the former zero-clearing lower construction N=5 per copy. The constant is classical, but this realization and bounded native comparison are not consequences of the generic equivalence of semisimple algebras.

## S14-T4. Other rates and limitations

For k=2 tensor together fractions of the S6 lower construction and T8's full-rate construction. At fixed N this gives the achievable rate
\[
 \log N+\log\Theta_N+
  \min(1,2\gamma/n)\big(\log N-\log\Theta_N\big)
\]
at asymptotic scalar cost gamma>=0, with one copy and explicit bounded overheads (the low-cost endpoint has scalar 1). The whole type-family T7.2 can also be combined with S6; take the upper concave envelope of these available lower pairs. The upper bounds S3–S4 and CP090-N2 constrain the intervening tradeoff. We do not claim the entire curve is determined. At k>2 the upper bounds remain valid; the tight-support lower theorem used for exactness here is only three-site. At fixed root level our estimates charge a fixed number of auxiliary sites/copies; growing N requires new uniform estimates (even the support theorem convergence is not uniform). We have not proved a global finite-real comparison with the actual Hodge metrics, preservation of evaluation marks, or the original supported Frobenius/cup/W paths. In particular the unmarked diagonal extraction must not be used as if it were a nonzero higher marked comparison. No independent degree or full native ATG equivalence follows.

Verification: original exact checker and output in computations/support/CP-S14. The asymptotic lower uses the cited classical theorem, not finite matching experiments. The elementary coefficient, saturation and grade-cancellation proofs supply the new arithmetic content. No numerical period calculation, actual syntomic group computation or kernel replay.

**Executed verification.** The [coefficient checker](../../computations/support/CP-S14/check.js) and [output](../../computations/support/CP-S14/output.json) passed 198,950 exact integer diagnostics: binomial valuations, unique optimal slope, recurrence and independent expansion in the original monic power basis, exact sharp multiples, shifted nonroot coefficients, degree slices, and finite induced matching tests. The latter include N=5, m=4, a size-16 matching per top tuple; this is a deterministic greedy witness, not an optimal finite subrank. The [grade checker](../../computations/support/CP-S14/grade-check.js) with [output](../../computations/support/CP-S14/grade-output.json) passed 6,130,515 overlapping diagnostics on the actual homogeneous monomials: 860,622 auxiliary grade-pair cases, 54,485 unit edge grades, 23,201 retained grade-zero extended labels, and 5,192,207 mixed-entry tests on same-top tuples. Distinct top tuples have identically zero mixed entries by the actual product algebra. The tests verify finite algebraic identities, not the classical asymptotic free-diagonal theorem or a new numerical extrapolation. Run the scripts in that order under Node; the grade script reads the committed finite witnesses from output.json. The proof of S6 uses the classical tight-support theorem and exact grade cancellation, not these finite counts.


## Integration context

Credit: Support S-014 and its named inputs, from [PR #44 at 5ac51cf7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/5ac51cf7193fd4bda8b17b775436c104f609f792). This preserves S14's independent three-site endpoint and its valuation and coefficient-type tools. The later [T29](../checkpoints/CP-T06-cost-sensitive-native-spectrum-and-tate-endpoints.md) gives the fixed prime-power endpoint for each arity at least three, through a distinct Lovász–Sauermann input. The intermediate tradeoff, marked comparisons and a common real-and-prime theorem are not concluded. The three historical checkers reproduced their receipts byte for byte.

The classical lower-bound inputs are V. Strassen, *Degeneration and complexity of bilinear maps: some asymptotic spectra*, J. Reine Angew. Math. 413 (1991), 127–180, Lemma 5.1 and Theorem 6.7; and M. Christandl, P. Vrana and J. Zuiddam, [*Universal points in the asymptotic spectrum of tensors*](https://arxiv.org/abs/1709.07851v3), Theorem 4.4 and §4.2.1, formula (31). The arithmetic monic restriction, grading correction and matching valuation-sensitive upper bound are separate from those classical inputs.
