# Prime-ideal heat and absolute height in two quadratic determinant benchmarks

**Status.** The symmetric determinant's exact all-prime local valuation transform persists over number-field integer rings at their prime ideals, including ramification. Both its full Gaussian/Eisenstein finite counts and three rational-restriction counts are independently computed. Absolute heat groups correctly under base change, but even in a **fixed** field its grouped values together with the absolute input and determinant heights do not determine ideal squarefreeness. The result uses the same labelled determinant jet as the [pinned PowerFreeValuesBoxes statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/PowerFreeValuesBoxes.lean); the source is about a single integer-valued polynomial over \(\mathbf Z\). The number-field ideal predicates below are separately proved benchmarks, not instances of a hypothetical source number-field extension or a Lean replay.

## 1. What the local heat and ideal-length normalization actually measure

Let \(K\) be a number field and let \(\mathfrak p\) be a finite prime of norm \(q\). In the completed ring of integers \(R\) at \(\mathfrak p\) take the integral marked symmetric matrix
\[
 M=\begin{pmatrix}x&z\\ z&y\end{pmatrix},\qquad F=xy-z^2.
\]
The two Smith lengths add to \(v_\mathfrak p(F)\) when \(F\ne0\); their reductions at level \(m\) give the truncated condition \(v_\mathfrak p(F)\ge m\), exactly as before. This uses the local uniformizer, not the underlying rational prime in a ramified ring. At level \(m\), \(\#(R/\mathfrak p^m)=q^m\) and a single tuple has weight \(q^{-3m}\) under product Haar. The recurrence for the root counts is
\[
 R_0=1,\quad R_1=q^2,\quad
 R_m=(q^2-1)q^{2m-2}+q^3R_{m-2}\quad(m\ge2).
\]
The proof is the same residue-field smooth/then scalar decomposition: every nonzero determinant-zero residue has \(x\) or \(y\) a unit even in residue characteristic 2, and the zero matrix factors by the uniformizer on all three marked coordinates. Thus this statement is valid even for the Gaussian prime at 2 or the Eisenstein prime at 3. It gives \(R_m/q^{3m}\le2q^{-m}\). In particular the entire determinant-zero set has Haar measure zero.

Writing \(u^v\) for the local valuation weight, the exact generating function is
\[
 \mathcal H_q(u)=\mathbb E[u^{v_\mathfrak p(F)}]
     =\frac{(1-q^{-1})(1-u/q^3)}{(1-u/q)(1-u^2/q^3)}
       \qquad(0\le u\le1).
\tag{1}
\]
Indeed a unit determinant occurs with probability \(1-q^{-1}\). The primitive zero residue has mass \(q^{-1}-q^{-3}\); there the branch has valuation \(1+r\) with geometric probabilities \((1-q^{-1})q^{-r}\), by the unit partial derivative. The all-divisible residue has mass \(q^{-3}\), shifts the valuation by 2, and rescales back to the original Haar model. Summing these three contributions and solving the recurrence gives (1). The checker verifies its coefficient identities directly from \(R_m/q^{3m}-R_{m+1}/q^{3m+3}\).

For comparison across fields, use absolute-normalized local weight \((N_K\mathfrak p)^{-s v_\mathfrak p(F)/[K:\mathbf Q]}\), i.e. (1) with \(u=q^{-s/[K:\mathbf Q]}\) on fully local Haar input. For any extension \(L/K\) and **the same marked element** \(F\in K^\times\),
\[
 \prod_{\mathfrak P\mid\mathfrak p}
     (N_L\mathfrak P)^{-s v_\mathfrak P(F)/[L:\mathbf Q]}
     =(N_K\mathfrak p)^{-s v_\mathfrak p(F)/[K:\mathbf Q]}.
\tag{2}
\]
This is pointwise and exact by \(v_\mathfrak P=e_{\mathfrak P/\mathfrak p}v_\mathfrak p\), \(N_L\mathfrak P=(N_K\mathfrak p)^{f_{\mathfrak P/\mathfrak p}}\), and \(\sum ef=[L:K]\). Equivalently a rational \(p\)-step has total absolute logarithmic volume \(m\log p\), since the index of \(p^m\) is \(p^{m[K:\mathbf Q]}\) before dividing the logarithm by \([K:\mathbf Q]\). This is a true normalization of the heat/length weight. It is not a claim that extra independent local coordinates are supplied when restricting the sample to the rational diagonal.

For example, at a split prime in a quadratic field, fully independent marked local inputs give the product \(\mathcal H_p(u)^2\); a rational marked restriction gives \(\mathcal H_p(u^2)\), where \(u=p^{-s/2}\). For \(s>0\) the former is strictly smaller by positive variance of \(u^{v_p(F)}\). At an inert prime the full transform is \(\mathcal H_{p^2}(u^2)\), strictly larger than the restricted \(\mathcal H_p(u^2)\): the recurrence for \(R_m/q^{3m}\) makes every positive valuation tail strictly decreasing with \(q\) on \(q\ge2\). At a ramified quadratic prime the full transform \(\mathcal H_p(u)\) is strictly larger than the restricted \(\mathcal H_p(u^2)\) because \(u\in(0,1)\). These inequalities distinguish pointwise transfer from probability laws and are also exercised by exact rational heat evaluations of the three types in each field.

## 2. Finite ideal-lattice inequality and exact imaginary-quadratic boxes

Use \(R=\mathbf Z[i]\) or \(\mathbf Z[\omega]\), \(\omega^2+\omega+1=0\). For each of \(x,y,z\), use the same labelled coefficient square \(S_B=\{a+b\theta:|a|,|b|\le B\}\), where \(\theta=i\) or \(\omega\). Its one-dimensional coefficient side is \(L=2B+1\), so the tuple count is \(L^6\). These are coefficient boxes, not round balls identified by Euclidean area. There is a single complex place, so the absolute multiplicative height of a nonzero algebraic integer \(\alpha\) is \(\max(1,|\alpha|)\); the marked tuple height is \(\max(1,|x|,|y|,|z|)\). It is at most \(\sqrt 2 B\) or \(\sqrt 3 B\) respectively, and \(|F|\) is at most \(4B^2\) or \(6B^2\). Since \(|N(F)|=|F|^2\), for nonzero \(F\) an ideal power \(\mathfrak p^k\mid (F)\) implies \(q\le (36B^4)^{1/k}\), using the common safe bound. There is no conversion of this predicate to squarefreeness of the rational integer norm.

The density is the convergent product \(\delta_{R,k}=\prod_{\mathfrak p}(1-R_k(q)/q^{3k})>0\). In particular put \(d(q)=1-q^{-2}-q^{-3}+q^{-4}\). Then \(\delta_{R,2}\) takes the following distinct forms:
\[
\begin{split}
 \delta_{\mathbf Z[i],2}&=d(2)\!\!\prod_{p\equiv1\ (4)}d(p)^2
                                \prod_{p\equiv3\ (4)}d(p^2),\\
 \delta_{\mathbf Z[\omega],2}&=d(3)\!\!\prod_{p\equiv1\ (3)}d(p)^2
                                \prod_{p\equiv2\ (3)}d(p^2).
\end{split}
\]
This is local ideal counting with norm \(q\) and independent local samples at each prime ideal. Splitting follows by the roots of the two defining quadratics over the rational residue fields. The ramified primes are generated by \(1+i\) and \(1-\omega\) respectively.

**Effective boxed comparison.** Let \(A\) count the nonzero \(F\) in \(S_B^3\) that are \(k\)-free as ideals. Put \(P=(36B^4)^{1/k}\), ideal-norm cutoff \(Y\ge3\) (so at least one prime ideal is sieved in each ring), \(m=\prod_{N\mathfrak p\le Y}(N\mathfrak p)^k\), and
\[
 g(q,k)=q^{-k}+\frac8{L q^{k/2}}+\frac{16}{L^2}.
\]
Then
\[
 \left|\frac{A}{L^6}-\delta_{R,k}\right|
 \le\frac{6m}{4L}+
 \max\left(2\sum_{q>Y}q^{-k},\
           \sum_{Y<q\le P}\big(2g(q,k)+g(q,1)^3\big)\right).
\tag{3}
\]
All sums over \(q\) count prime ideals with multiplicity. Both rings are norm-Euclidean by rounding the two coefficients: the maximum squared error norm in the unit coefficient square is \(1/2\) and \(3/4\) respectively. Hence every ideal is principal. The residue product over \(N\mathfrak p\le Y\) is a quotient of the six coordinate reductions modulo the rational integer \(m\): the product ideal is \((a)\) and \(m=a\bar a\in(a)\). Pushforward of uniform coordinates is uniform on the desired CRT quotient. Each of the six finite integer coordinates has total variation at most \(m/(4L)\) from uniform modulo \(m\), yielding the first term. This sieve already excludes zero determinants.

For an ideal of norm \(q^k\), its lattice coset has at most \((L+4\sqrt{q^k})^2/q^k\) points of \(S_B\): disjoint fundamental parallelograms have coefficient-plane area \(q^k\), and their offsets in each coordinate are at most \(2\sqrt{q^k}\), by the complex norm bound of the unit coefficient cell. Thus the coset density is bounded by \(g(q,k)\). If \(x\) or \(y\) is a local unit, division in \(R/\mathfrak p^k\) fixes one coset in the other coordinate, giving \(2g(q,k)\). If both are nonunits and the determinant vanishes mod \(\mathfrak p\), then \(z\) is also in \(\mathfrak p\), giving \(g(q,1)^3\). A union bound gives the actual tail; the expected product tail is bounded by \(2\sum_{q>Y}q^{-k}\) from the root recurrence. The two tails are nonnegative deletions from their respective finite sieves, hence the maximum in (3). Choosing \(Y\) a small multiple of \(\log L\) gives \(m\le L^{1/2}\); there are \(\ll U/\log U\) prime ideals of norm \(\le U\) in either quadratic field by the elementary rational-prime estimate. Thus (3) recovers convergence (e.g. at \(k=2\), error \(O(1/\log L)\)) without using the general integer-box theorem. This estimate is intentionally coarse and is not the bound used to certify the following small exact differences.

**Actual finite counts.** The exact sieve multiplies Gaussian/Eisenstein coefficient pairs, tallies products and squares separately, and marks every needed generator-square ideal inside the determinant coefficient range. It compares with independent direct Gaussian/Eisenstein divisibility checks on smaller boxes and enumerates actual residue representatives for ramified, inert and split controls. Prime norm density enclosures use directed products through \(10^6\), with omitted tail at most \(2/10^6+1/10^{12}\) because at most two ideals can have any single integer norm in these fields. At \(k=2\) the benchmark is:
\[
\begin{array}{c|c|r|c}
 R&B&A\text{ (of }(2B+1)^6\text{)}&\text{density enclosure}\\\hline
 \mathbf Z[i]&9&28,688,404&(.598709,.598712)\\
 \mathbf Z[i]&16&764,428,244&(.598709,.598712)\\
 \mathbf Z[\omega]&9&34,406,054&(.742214,.742217)\\
 \mathbf Z[\omega]&16&950,696,942&(.742214,.742217)
\end{array}
\]
For \(B=9\) the denominator is \(47,045,881\), and for \(B=16\) it is \(1,291,467,969\). The \(B=16\) frequencies in both fields are within .007 of their independently recovered ideal densities. Both fields' full-ideal box counts exceed neither the comparison target by any asserted asymptotic sign: even the Gaussian sign changes between the two tested sizes. The convergence estimate and the numerical observations are distinct.

## 3. Rational restriction and an equal-height obstruction in a fixed field

Restrict all three labels to \(\mathbf Z\subset\mathcal O_K\) before evaluating the same \(F\). A nonzero integer value is \(k\)-free as an \(\mathcal O_K\)-ideal exactly when
\[
 v_p(F)<\left\lceil k/\max_{\mathfrak p\mid p}e_{\mathfrak p/p}\right\rceil
 \quad\text{for every }p .
\tag{4}
\]
At unramified primes, split or inert, this is the original rational condition; it does not create independent tests on the split branches. At the ramified prime of either imaginary quadratic field and \(k=2\) it instead requires that prime not divide \(F\). So if \(\delta\) is the original rational squarefree density for \(xy-z^2\), the two rationally marked restricted densities are
\[
 \delta_{\mathrm{res},\mathbf Z[i]}=(8/11)\delta,\qquad
 \delta_{\mathrm{res},\mathbf Z[\omega]}=(27/35)\delta .
\]
Indeed the ramified local factors \(11/16,70/81\) are replaced by the corresponding unit probabilities \(1/2,2/3\), respectively. The same integer finite box tail proof from the rational determinant applies with just this finite adjustment to the initial CRT sieve. In \([512,1024]^2\times[1,511]\) the exact same marked determinant values therefore give respective counts **72,080,150** (over \(\mathbf Z\)), **52,511,776** (testing Gaussian ideals), and **55,636,399** (testing Eisenstein ideals), out of 134,479,359. The directed product comparison bounds the respective excesses by \(10^{-4},7.5\cdot10^{-4},3.2\cdot10^{-4}\). This is a rational-input calculation; it is not the six-coordinate full ideal-density benchmark above.

**The loss cannot be fixed merely by retaining both heights.** Even over a *fixed* number field, two nonzero determinant tuples can have the same absolute tuple height, the same determinant height, and the same grouped normalized heat at every rational prime, but opposite ideal-squarefree verdicts:

| Ring | Tuple \( (x,y,z) \) | \(F\) | Tuple / value height |
|---|---|---|---|
| \(\mathbf Z[i]\) | \((3,1+2i,-1-i)\) | \(3+4i=(2+i)^2\) | \(3,5\) |
| \(\mathbf Z[i]\) | \((3,2,-1)\) | \(5=(2+i)(2-i)\) | \(3,5\) |
| \(\mathbf Z[\omega]\) | \((5,1+\omega,-1-2\omega)\) | \(8+5\omega=(3+\omega)^2\) | \(5,7\) |
| \(\mathbf Z[\omega]\) | \((5,2-\omega,-2+\omega)\) | \(7=(3+\omega)\overline{(3+\omega)}\) | \(5,7\) |

In each pair, the two distinct prime ideals over the split rational prime have labelled valuations \((2,0)\) versus \((1,1)\). The grouped normalized heat at that prime is \(p^{-s}\) in both cases, and at every other rational prime it is 1. Nevertheless the first determinant in each pair is not ideal-squarefree and the second is. All tuple slots are nonzero and the values, factorizations, and heights are checked by exact ring arithmetic. As a separate norm warning, \(3\) in the Gaussian ring and \(2\) in the Eisenstein ring generate squarefree **inert prime ideals** but have rational norms \(9\) and \(4\). Thus collapsing labelled local values by (2), or substituting squarefreeness of the absolute norm, is the precise information loss. The normalized heat weight does not fail as a pointwise arithmetic transfer statement; each individually labelled prime-ideal weight at any fixed real \(s>0\) determines its valuation, whereas the grouped version cannot encode the valuation allocation that ideal power-freeness tests.

[Exact checker](../../computations/check-quadratic-order-power-free-heat.py).
