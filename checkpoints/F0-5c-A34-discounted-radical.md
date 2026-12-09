# A186. Positive radical surplus after charging every repeated large-prime factor

Fix a small constant κ>0. For every sufficiently large real H set
\[
 z=\kappa H^{1/5}/(\log H)^2,\qquad H_0=H/\log H,
 \qquad \Delta=\log c-\log\operatorname{rad}(abc).
\]
There is a primitive positive triple a+b=c of actual height
\((1-1/\log H)H<h=\log c\le H\), with both a and c composed of primes at most z, such that
\[
 \begin{split}
 \log(c/b)&\ge (2-o(1))z,\
 v_2(b)\log 2&\ge(2-o(1))z,\\
 \Delta-\sum_{p>z}(v_p(abc)-1)_+\log p&\ge(3-o(1))z. \tag{1}
 \end{split}
\]
Here the first two lower bounds apply separately. The two smooth terms are odd and each eventually exceeds 1. Each therefore has some odd active prime, with at least \((1-o(1))h/\vartheta(z)\) depth, since the total log of the available primes is at most \(\vartheta(z)\). Their prime supports are disjoint. The dyadic factor in b can also be apportioned among any fixed finite primes omitted from the smooth alphabet, keeping their combined savings. This gives distinct three-channel activity if desired.

## Collision and height calibration

Let S consist of the odd primes up to z, put \(r=|S|\), \(\theta_S=\sum_{p\in S}\log p\), and set \(M=\lfloor H_0/\theta_S\rfloor\). The \((M+1)^r\) integers \(n(\mathbf x)=\prod_{p\in S}p^{x_p}\), \(0\le x_p\le M\), are distinct and have log at most \(H_0\). Set
\[
 J=r\log(M+1)-2\log H,\quad \eta=J/2,\quad
 Q=2^{\lfloor J/(2\log2)\rfloor}.
\]
The prime number theorem gives \(r\sim z/\log z\), \(\theta_S\sim z\), and \(\log(M+1)\sim(4/5)\log H\). Hence \(J=(4+o(1))z\). Partition the interval of logs into cells of width \(e^{-\eta}\), and record the residue modulo Q. At most \(Q(1+H_0 e^\eta)\le(1+H_0)e^J<(M+1)^r\) labels occur. Two integers have identical labels. Divide by their gcd and order the resulting coprime integers \(a_0<c_0\). All the primes of the removed gcd are odd, so \(Q\mid c_0-a_0\), while \(0<\log(c_0/a_0)<e^{-\eta}\).

Put \(h_0=\log c_0\) and \(u=\lfloor H/h_0\rfloor\). Set \(a=a_0^u, c=c_0^u, b=c-a\). Then \(h_0\le H_0\), \(H-H_0<h\le H\), and \(Q\mid b\). Further,
\[
 0<b/c=1-(a_0/c_0)^u\le u\log(c_0/a_0)<u e^{-\eta}.
\]
As \(h_0\ge\log2\), \(\log u=O(\log H)=o(z)\). Taking powers therefore gives the stated real cusp at the chosen actual height. Both heights \(\log a\) and \(\log c\) are asymptotic to H. This height calibration avoids applying a cutoff defined at an externally supplied upper bound to a triple of potentially much smaller height.

For every p>z, only b can be divisible by p. Since a,c are coprime, \(\operatorname{rad}(ac)\le\exp(\theta_S)\). Removing the large-prime layers exactly gives
\[
 \Delta-\sum_{p>z}(v_p(abc)-1)_+\log p
 =\log(c/b)-\log\operatorname{rad}(ac)
   +\sum_{p\le z}(v_p(b)-1)_+\log p.
\]
The dyadic summand alone is at least \(\log Q-\log2\). This proves (1).

For arbitrary fixed odd smooth endpoints, write \(E_z(u)=\Delta(u)-\sum_{p>z}(v_p(a_0^u b_u c_0^u)-1)_+\log p\), where \(b_u=c_0^u-a_0^u\). The same identity gives \(E_z(u)\ge E_z(1)-\log u\), since \(b_1\mid b_u\) and \(1-(a_0/c_0)^u\le u(1-a_0/c_0)\). If u is a power of two, \(v_2(b_u)\ge v_2(b_1)+\log_2u\) by repeated difference of squares. Hence \(E_z(u)\ge E_z(1)\) with no loss in that case.

The proof also permits \(z=H^{\beta+o(1)}\) with a fixed \(0<\beta<1/2\). Then \(J=((1-\beta)/\beta+o(1))z\), each of the two archimedean and congruence bounds has leading coefficient \((1-\beta)/(2\beta)\), and the surplus coefficient becomes \(1/\beta-2\). In particular the coefficient 3 holds for any \(z=H^{1/5+o(1)}\). One can choose such z below the least cutoff on the growing CB58 bands whenever their lower envelope over \(H-H_0<h\le H\) is \(H^{1/5-o(1)}\).

## Consequence for the distinguished same-band residual

For fixed CB58 tolerance and its fixed number of windows, with the original AP20 cutoff of order \(h^{1/5}\), each allowed \(L_j\) is bounded below by a positive tolerance-dependent multiple of \(h^{1/5}\). Choose \(\kappa\) small enough that \(z\le\min_j\lfloor L_j/(\log L_j)^2\rfloor\) at the calibrated heights. More generally the assertion below applies to *any* collection of cutoffs \(B_j\ge z\), even selected after construction. For any thresholds \(q_j\ge1\) and \(T_j>q_j\), all weights in those windows simultaneously satisfy
\[
 \sum_{\substack{p>B_j,\ d'_p\ge T_j,\ j^0_{p,k}>q_j}}
       (\min(d'_p,j^0_{p,k})-q_j)\log p
 \ \le\!
 \sum_{\substack{p>B_j,\ d'_p\ge T_j,\ j^0_{p,k}>q_j}}
       (d'_p-q_j)\log p
 \ \le\Delta-(3-o(1))z. \tag{2}
\]
Use the actual distinguished unsmoothed orders allowed in CB62/66, including infinity; at these odd primes \(d'_p=v_p(abc)\). This bound also applies to the window means, to their maximum, and to the larger statistic in (1). Neither Bernoulli branch independence nor a choice of exceptional weights enters.

In particular, on this family any fixed positive lower bound for the ratio of a residual in (2) to h along a subsequence forces a fixed positive radical deficit ratio there. If the qualitative abc bound \(\limsup\Delta/h\le0\) holds on this particular family, the full repeated-factor budget above z and every one of these residuals are uniformly \(o(h)\). This implication does not assume abc for other triples. One must still estimate either the actual repeated-factor budget or the actual cyclotomic orders to prove a sublinear residual unconditionally. Equation (1) controls one copy of the budget. The factor two in CB66's inverse estimate, its other costs, and the independent geometric comparison remain.

## Optional prescribed growing factors

Let \(m\) have prime factors strictly larger than z and \(\log m\le(2-\delta)z\) for a fixed \(0<\delta<2\). The same collision labels may use \(Q=m2^s\), with \(s=\lfloor(J/2-\log m)/\log2\rfloor\ge0\). The gcd remains a unit modulo Q. The output has \(m\mid b\) and retains the same height and real cusp. The displayed exact identity gives
\[
 \Delta-\sum_{p>z}(v_p(abc)-1)_+\log p
 \ge (3-o(1))z-\log m.
\]
Thus any prescribed growing-prime product within this entropy budget coexists with strictly positive surplus after all its own repeated layers are charged. The congruence guarantees at least the prescribed valuations; it imposes no upper bound on them. At the explicit CB67 cutoff z of (1), a single prime above z of depth \(T\asymp h^{1/5}\) already costs more than this optional modulus allowance. No obstruction at that depth follows from this variant.

**Relation to past work.** CB55 gives a larger undiscounted deficit and real cusp via a different volume construction. A171 gives an extremal comparison for arbitrary profiles, and CB78/A177 gives exact prescribed depths and suppresses other deep primes with a one-sided radical loss. Formula (1) instead supplies a strictly positive lower bound after charging every repeated large-prime factor on the very same primitive positive fiber, at a uniform interval of actual heights. Only the elementary prime number theorem and the displayed counting argument enter the construction.

**Finite audit.** Run `python3 computations/A34/check_radical_budget.py` from the branch root. Separate integer factorizations verify the exact identity, all six depth/quantile cap comparisons and calibration on 50 primitive odd smooth pairs and their 100 powered pairs. Fourteen of the latter have positive discounted surplus. For \((a,c)=(243^8,275^8)\) and \(z=11\), the full large-prime charge is \(\log17\) because \(17^2\mid c-a\). The exact ratio after dividing out that charge is \(594701263427734375/481661813190667074>1\). This finite example verifies the subtraction is nonvacuous. The asymptotic existence and its extension to the actual distinguished orders follow from the proof.
