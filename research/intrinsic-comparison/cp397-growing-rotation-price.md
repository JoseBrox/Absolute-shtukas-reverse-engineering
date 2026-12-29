# CP397: the height price of growing the higher-carrier rotations

The [higher tuple carrier][carrier] passes the exact finite prime tests, but a fixed two-jump union fails the source's rotations. Growing tensor products remove that particular spectral obstruction. For a natural class of tensor stacks with the same literal native graph shears, there is nonetheless a quantitative tradeoff: forcing the rotations close and the local pairing large makes the **actual product** height diverge. Small individual factor depths, or an average of depths for a different replicated stack, do not pay that product height.

## Exact pairing of the tensor stack

Use the original paired two-sector graph flags, with positive gap \(a=\sqrt{2\log7}\), and give factor \(i\) weight \(w_i\ge0\), \(\sum_i w_i^2=1\). Tensor weights add in product coordinates. At scale \(h\) let the actual named native graph separation in factor \(i\) have order \(m_i\), via the literal same hold-zero shear used in [the native pencil][pencil]. All factors use that marked chart. The outer result for one partition compares the two period flags. Across independent partitions the graphs are complementary already at reduction, so the normalized cross pairing is zero.

In a given two-line plane put integral weight exponents \(A\ge B\) on the first flag at scale \(h\), with second flag's high line \(e+\delta f\), \(v_7(\delta)=m\), in the first adapted basis \(e,f\). When \(m\ge A-B\), the moved lattice has basis \(p^{-A}(e+\delta f),p^{-B}f\). When \(m<A-B\), one uses \(p^{-(B+m)}(e+\delta f),p^{-A}e\). Relative to the second flag the resulting two exponents are
\[
  C=B+\min(A-B,m),\qquad D=A+B-C.
\]
Both descriptions are actual lattice equalities (the change of basis is a unit), not a scalar optimization over two separate copies. Tensor these adapted lattice bases. Each resulting exponent is the sum of factor exponents, and pairing it against the sum of the second factor jumps eliminates cross factors by their zero means. In the two signed sectors this gives the exact normalized gain, up to \(O(a\sum_i w_i/h)\) for integer rounding,
\[
  \beta=\frac{a^2}{2}\sum_i w_i^2
             \min\!\left(1,\frac{m_i}{ha w_i}\right).
\]
Terms with \(w_i=0\) are omitted. At finitely many factors this is calculated in the original finite Rees tower before passage to the large scale; for growing factors require the displayed rounding error to vanish. For uniform \(w_i=1/\sqrt N\), taking \(m_i/h\approx a/\sqrt N\) gives saturation even as the deepest individual factor tends to zero after division by \(h\).

That is not a cheap actual tensor record. Put \(B_{\rm tot}=\sum_i m_i/h\). The named shear tensor has max log row-house equal to the sum of the factor max logs, and its rank-average log row-house is half that sum: in a single two-row shear only one row bears \(\log(1+|\delta_i|)\). The original raw branch tensor's normalized Frobenius logs likewise add by the product norm rule. Comparing its moving period to its unchanged period removes the fixed code contribution and leaves \(\sum_i m_i\log7+O(N)\) when the native dyadic factors and code labels are fixed within each comparison. There are nonzero code representatives on a fixed positive fraction of tuple fibres, so the common dyadic growth is present in the baseline norm too and cancels in that difference; the moving branch is dominated uniformly by the prime-power term. In particular with the usual growth \(N/h\to0\), the actual product height increment per \(h\) is \(B_{\rm tot}\log7+o(1)\). Averaging the factor depths instead measures a different object.

## At fixed positive gain the rotation defect controls the total depth

Let \(S=\sum_i w_i^4\) and \(R=\sum_i w_i^2\min(1,m_i/(ha w_i))\), the relative gain before rounding. The jump law of the common tensor union is that of \(X=a\sum_i w_i\varepsilon_i\) with independent symmetric signs. Its fourth moment is \(a^4(3-2S)\). For an angle with coefficients \(c,s>0\), \(c^2+s^2=1\), the disjoint-copy union \(cX_0+sX_1\) has fourth moment larger by \(4c^2s^2a^4S\). Both sixth moments are at most \(15a^6\), by the coefficientwise bound of each sign's even moment generating function by the normal one. If \(D\) is distance between those two flag spectra under an arbitrary rank-preserving comparison, then
\[
 D\ge \frac{c^2s^2a}{\sqrt{15}} S .
\]
Indeed an adapted-basis coupling has squared cost bounded by the flag comparison's distance squared; in every such coupling the fourth moment difference is at most \(4\sqrt{15}a^3\) times its \(L^2\) distance, by
\(|x^4-y^4|\le2|x-y|(|x|^3+|y|^3)\) and Cauchy–Schwarz. This does not rely on the comparison being a factor permutation.

Put \(z_i=\min(1,m_i/(ha w_i))\) and \(v_i=w_i z_i\). Then \(R=\sum_i w_i v_i\), \(\sum_i v_i\le B_{\rm tot}/a\), and Hölder gives \(R\le(\sum_i v_i)^{2/3}S^{1/3}\). Hence for nonzero gain
\[
  D\ \ge\ \frac{c^2s^2 a^3 R^3}{\sqrt{15}\,B_{\rm tot}^2}.
\]
Thus bounded true tensor depth cost, together with a positive fraction of the required prime gain, prevents even the union's spectrum from passing a held-out source-like copy angle in this class. Letting \(N\) grow with uniform weights attains the pairing but forces \(B_{\rm tot}\asymp a\sqrt N\), despite the shallow individual factors. This gives a specific tradeoff for additive tensor stacks of the verified graph shears, not for arbitrary varying modules or nonlinear height measurements.

## Approximate common routing is possible, but paid

There is a more coherent finite routing than separately sorting each angle. Fix one binary van der Corput sequence of positions \(v_i\in[0,1)\); the actual interval \(I\) selects the original factor indices with \(v_i\in I\), ordered by their original ordinal. These order maps compose **exactly** for nested interval refinements. Equal-size leaves use their same ordinal map, so reversing two ordered refinements compares the fixed leaf addresses \((i,j)\leftrightarrow(j,i)\), not a refitting of labels to each branch. This is a fixed family of maps on refined copy trees, not a homomorphism of the entire rotation group. The distinction is observable. For parent \([0,9/25)\), the inherited left half is \([0,9/50)\). Restarting the ordinary van der Corput half-test on the ordinal holder ranks need not give this child. For each integer \(j\) with \(v_j<22/25\), the indices \(16j+4,16j+8\) are consecutive parent hits, and both are in the inherited child. The restarted half-test keeps exactly one of two consecutive ranks. This leaves mismatches on limiting harmonic mass at least \((22/25)/16\). The coherent route uses inherited addresses, not a fresh application of the same restarted operator on every holder.

Take harmonic weights \(w_{i,N}=(i H_N)^{-1/2}\), \(H_N=\sum_{i\le N}1/i\). If the selected interval has length \(\alpha>0\), its rank at original index \(i\) is \(j_i=\alpha i+O(\log i)\). The selected sequence is within \(O_\alpha(H_N^{-1/2})\) in \(\ell^2\) of \(\sqrt\alpha(w_{j,N})_j\) after padding by zeros. Indeed the squared errors on matched terms are bounded by a constant times \(\sum_i(\log i)^2/(H_N i^3)\), and the unmatched harmonic tail has mass \(O_\alpha(1/H_N)\). Consequently the same integral routing works for all tuple labels and both periods, provided matched factors use the same actual graph depth. In particular the held-out masses \(9/25,16/25\) give the \(3/5,4/5\) weights without an angle-specific sorting. For comparison, sorted uniform weights alone have squared coefficient error \(2(1-\max(c,s))\) at a nontrivial angle.

One can keep this approximate geometry more cheaply than using the same maximal depth on all factors. On the prefix \(i\le N/(\log N)^3\), round depths up in logarithmic plateaus \([B_N^j,B_N^{j+1})\) with \(B_N=\log N\), to the largest saturation depth in that plateau. On the tail take the minimal saturating depth. Matched indices have a bounded log-ratio for each fixed \(\alpha>0\); they can therefore cross plateau boundaries only on harmonic mass \(O_\alpha(1/\log B_N)+o(1)\), including the cutoff tail. On the other matches the graph geometry is literally the same. In the tensor product the squared distance at any comparison where the weights are \(u_i,v_i\) adds the matched weight error and \(2u_iv_i\) times the unit squared norm on those mismatches whose different generic graphs are complementary. This gives vanishing error for the specified refinements and held-out angle. Prescribed old caps are preserved exactly eventually, since the *minimum* depth tends to infinity if \(N\) grows sufficiently slowly with \(h\); this is not equality of all growing-depth slots after routing. Exact factor-by-factor depth equality on both balanced child maps would instead force a constant depth.

Each plateau costs at most \(\sqrt{B_N}\) times its minimally scaled prefix. The prefix contribution with this overhead is \(o(\sum_iw_i)\). Hence the actual total depth charge at saturation is
\[
 B_{\rm tot}\sim a\sum_iw_i\sim 2a\sqrt{N/\log N},
\]
the leading minimum for saturating every factor at these weights, and it still diverges. If only the total pairing is prescribed, the exact factor formula instead gives a fractional knapsack: fill the largest \(w_i\) first, with capacity \(a w_i\) and gain per depth \(a w_i/2\). For harmonic weights, filling the first \(M\) gives relative gain \(H_M/H_N\) and cost \(2a\sqrt{M/H_N}(1+o(1))\) when \(M\) grows. A prescribed fraction \(1-\varepsilon\) needs \(H_M\) about \((1-\varepsilon)H_N\), not necessarily \(M=N\). This distinguishes exact per-factor saturation from near-saturation of the total. Either version forces diverging depth when the target gain stays positive and the source rotation gap tends to zero by the proved tradeoff. The routed stack is a consistent, paid, approximate refinement comparison on the original labels, not the source's centered arity-one rotation action.

## Why averaging Gaussian sectors does not remove the other price

A different natural proposal uses a **rank average** of individual two-dimensional graph sectors, with a coupled ordinary Gaussian spectrum. Let \(L=\log7\), \(A_0,B_0\) be independent \(N(0,L)\) weights, and \(d=|A_0-B_0|\) the sector gap. The source of a necessary Gaussian law in a commuting independent-copy model is elementary: if one signed gap has finite variance and its law is fixed by the same joint 45° addition of two independent copies, iterating the characteristic-function identity gives the centered Gaussian law. This assertion requires a common adapted signed-gap coupling across the rotation. It is not inferred just from the invariant union's marginal law.

At sector depth \(\gamma\) the rank-averaged pairing is \(\frac12E[d\min(d,\gamma)]\). Exact saturation of its value \(L\) requires \(\gamma\ge d\) almost surely. With a freely **expected** depth budget one could take \(\gamma=d\), at mean depth \(2\sqrt{L/\pi}\). But a single literal retained Frobenius record pays a different price. If \(H_h/h\) is bounded by \(M\), the portion of the rank with native depth \(m/h>M/\log7+\eta\) is exponentially small. To see it, on each sector use the actual named difference: its nonzero integral slope difference has absolute size at least \(7^m\), and the fixed raw row therefore bounds the sum of the two squared physical branch norms below by a fixed constant times \(7^{2m}\). Markov's inequality for the normalized squared norm gives the stated tail. When the gaps converge with their second moments to the Gaussian absolute gap, this disappearing fraction cannot carry a positive missing pairing since the squared gaps are uniformly integrable. Thus the best pairing under this physical height cap is at most
\[
 L\left(2\Phi\!\left(\frac{M}{\sqrt{2L}\log7}\right)-1\right).
\]
Here \(\Phi\) is the standard normal distribution function. The bound is attained in the specified graph template at the level of scalar limits by using constant clock \(M/\log7\) and approximating the Gaussian sectors. This is sharp for that height-cap test, not a source rotation realization. In particular any finite cap loses nonzero Gaussian tail, even allowing adaptive clocks; a finite expected depth does not give a finite max or normalized Frobenius rate.

Even changing the clocks is not by itself a joint rotation. For a common orthogonal two-dimensional sector decomposition let \(S_t,S_s\) be the sums of the two jumps at angles \(t,s\), and let \(d_t,d_s\) be the absolute gaps. With the Gaussian joint signed-gap coupling and \(\rho=\cos(t-s)\), put \(B=E[S_tS_s]/4=L\rho/2\), \(C=E[d_td_s]/4\). In one sector the generic inner product of two flags is the low value \(S_tS_s/4-d_td_s/4\) plus \(d_td_s/2\) if their high lines are identical; the same formula holds after reduction. Within each angle the two generic high lines are distinct and their reductions coincide. Hence a fixed generic high line at angle \(t\) can match at most one of the two at angle \(s\), and any such match entails equality of the reduced lines. Pointwise and then on averaging,
\[
 \langle x_t,x_s\rangle+\langle x_t,y_s\rangle
       -\langle \bar x_t,\bar x_s\rangle
       \le B-C .
\]
A place-compatible independent-copy rotation in this setting would target \(L\rho,0,L\rho\) for the three inner products, so it must miss at least one of them by at least \((C-B)/3\) when the angle is nontrivial. At \(45^\circ\), the elementary absolute-normal product gives \(C-B=L(1/\pi-1/4)/\sqrt2>0\); at \(90^\circ\) it gives \(L/\pi\). This estimate allows changed high lines, residue labels and clocks at each angle, but retains the **same sector decomposition** and the stated signed-gap law. Genuine joint mixing of sectors, or a richer noncommuting copy law, is not covered.

The tensor-routing construction above is not this same-sector Gaussian proposal. Its separate tradeoff is the actual product height. Both tests expose where a new joint source operation would be needed, rather than ruling out all possible coherent rotations. The [finite replay][checker] checks the product shear row-mass identity, exact sign moments and the restarted-address mismatch; the asymptotic statements use the proofs above, not numerical convergence.

[carrier]

[carrier]: cp397-higher-tuple-period-carrier.md
[pencil]: cp397-growing-graph-pairing.md
[checker]: ../../computations/support/cp397-growing-rotation-price.js
