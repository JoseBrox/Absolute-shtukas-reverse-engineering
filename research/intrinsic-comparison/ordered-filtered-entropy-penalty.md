# Size and order dependence of the filtered-column entropy charge

A consequence of the [ordered determinant estimate](ordered-determinant-and-filtered-columns.md), independently checked. The extra entropy cost of filtered columns depends on how much of each column is missing and how much is already redundant. An order that reduces this surcharge need not reduce the actual arithmetic cost or even the complete upper budget.

For a stage of rank \(u=r(U)\in[0,1]\) and gain \(0\le d\le u\), set \(\epsilon=1-u\) (missing mass) and \(r=u-d\) (redundant mass). In this note \(r\) in the formulas for \(f\) denotes the latter scalar, not the source rank operator. The doubled conditional surcharge is exactly
\[
 f(\epsilon,r)=(\epsilon+r)H_2\left(\frac{\epsilon}{\epsilon+r}\right)
 =\epsilon\log(1+r/\epsilon)+r\log(1+\epsilon/r).
\tag{a}
\]
Use continuous zero conventions when either mass is zero; in particular full or injective stages incur no surcharge. Positive \(\epsilon,r\) give a positive surcharge; \(d=0\) instead has surcharge \(H_2(u)\) despite zero actual stage cost and may be removed from the original list.

## Sharp aggregate and edge estimates

The function \(f\) is symmetric, homogeneous, concave (the perspective of binary entropy), and strictly increasing in either positive argument with the other positive: \(\partial_r f=\log(1+\epsilon/r)\). For \(E=\sum\epsilon_i,\ R=\sum r_i\), Jensen in its homogeneous form gives
\[
 \sum_i f(\epsilon_i,r_i)\le f(E,R),
\]
with equality iff the ratios \(\epsilon_i/(\epsilon_i+r_i)\) agree on all nonzero pairs. For a full list of \(n\) stages ending at rank \(m\), \(E+R=n-m\), so the total AP surcharge is at most \(\tfrac12(n-m)H_2(E/(n-m))\), interpreted as zero if \(n=m\). A strictly full list with actual gain can therefore be approximated uniformly on any bounded-size family if \(E\to0\), more generally whenever \(E\log(1+R/E)\to0\) and \(E\to0\), using \(f(E,R)\le E+E\log(1+R/E)\).

For precise near-full behavior, at \(r>0\),
\[
 0\le f(\epsilon,r)-\epsilon(1+\log(r/\epsilon))
       \le \epsilon^2/(2r).
\]
Indeed with \(x=\epsilon/r\) the difference is \(r((1+x)\log(1+x)-x)=r\int_0^x\log(1+y)\,dy\). Thus fixed positive redundancy produces the sharp \(\epsilon\log(1/\epsilon)\) order, while \(r=c\epsilon\) produces exactly \(\epsilon f(1,c)\), and a uniform bound \(r/\epsilon\le c\) implies an \(O(\epsilon)\) estimate. The symmetric bound or \(f\ge 2\log2\min(\epsilon,r)\) makes both axes explicit. Near complete redundancy with a fixed \(0<u<1\), Taylor expansion instead yields
\[
 f(1-u,u-d)=H_2(u)+d\log u-\frac{1-u}{2u}d^2+O_u(d^3).
\]
Thus nearly redundant but still essential positive-rank stages can retain nearly full binary entropy. At \(d=0\) deletion is valid by exact rank strictness, not by continuity of a cost estimate. It preserves later states and actual costs. Because that column has zero marginal, no contributing basis uses it, so its deletion also leaves the determinant term unchanged and removes exactly \(H_2(u)/2\) from the conditional surcharge.

**Growing-list obstruction.** It is essential not to replace the aggregate condition by \(E\to0\) alone. For integer \(k\to\infty\), take \(n=\lceil e^k\rceil\) nested actual upper cuts of a single standard Gaussian reference, whose missing ranks in decreasing order are \(\epsilon_i=(2-i/n)/(kn)\), and append one actual full cut. All columns are the integer unit in one external row. Such nested cuts are actual admissible steps by the atomless Gaussian law; each rank increment is strictly positive, including the completion. For \(i\ge2\) prior to completion, \(d_i=1/(kn^2)\), \(r_i=u_{i-1}\to1\) uniformly; the first and completion have zero surcharge. Summing gives \(E\sim 3/(2k)\to0\), and
\[
 \sum_{i=2}^{n}f(\epsilon_i,r_i)
 =\sum_{i=2}^{n}\epsilon_i\log(1/\epsilon_i)+o(1)
 \longrightarrow 3/2 ,
\]
since \(\log(1/\epsilon_i)=\log n+\log k-\log(2-i/n)\), where the last term is bounded, and the total \(O(\sum\epsilon_i)\) remainder vanishes. Thus the AP surcharge tends to \(3/4\), asymptotically attaining the aggregate bound here. Every true local index is zero: a later nested unit column's pure lift already contains the preceding pure state by monotonicity. There is no counterexample to the AP theorem, only to a dimension-independent bound from E alone.

## Independent inputs versus fixed rank marginals, and sequential order

For two nonzero scalar columns in one external row, with source steps \(A,B\) of ranks \(a,b\), overlap \(w=r(A\cap B)\), then a full scalar completion, the ordered surcharge is exactly \(\tfrac12f(1-b,w)\) for \(A,B\) and \(\tfrac12f(1-a,w)\) for \(B,A\). All ranks are by source modular rank: first gain is its whole rank, second gain is the other rank minus overlap, and the full completion has no penalty. At fixed \(a,b\), the penalty is therefore increasing in the actual overlap w, not determined by the two individual ranks. Actual nested upper cuts of one canonical atomless Gaussian axis attain \(\min(a,b)\); actual opposed upper/lower cuts using its named negative companion attain \(\max(0,a+b-1)\); actual disjoint-support singleton axes give \(w=ab\) by the source product law. These examples use legitimate elementary steps and contrast fixed marginal ranks with truly independent marked inputs.

For a concrete exact two-stage full fixture, take \(a=2/3,b=5/6\) as opposed upper/lower cuts on one Gaussian axis, so \(w=1/2\) and \(A+B=M\). Both orders have positive increments at both stages. The surcharges are respectively \(\tfrac12f(1/6,1/2)=\tfrac13 H_2(1/4)\) and \(\tfrac12f(1/3,1/2)=\tfrac5{12}H_2(2/5)\), strictly larger in the second order. Choose column scalar \(p\) for A and 1 for B, with p any prime. Write $P,Q$ for the primitive lifts of $A,B$ at $p$. Their sum is exactly the full local row by the elementary pair law. If $pA$ is adjoined first, the first loss is $r(A)\log p$ by the scalar shift, and the next loss is zero because $P+Q=O_p$. In the reverse order, $Q+pP=Q+pO_p$ since $pQ\subset Q$; purity gives the remaining loss $(1-r(B))\log p=(a-w)\log p$. At other primes the scalar $p$ acts as a unit. Thus the actual costs are \((2/3)\log p,(1/6)\log p\), ordering OPPOSITE to the standalone surcharge. The doubled **total entropy** of determinant charge plus surcharge, however, is order invariant here: \(H_2(a)+f(1-b,w)=H(a-w,b-w,w)\) and its swapped expression is the same. Hence the full upper budget changes by exactly \(w\log p\), consistently with actual costs; don't infer decision order from the surcharge alone.

If the pair leaves positive uncovered mass \(g=1-a-b+w\), append full unit and put \(\alpha=a-w,\beta=b-w\). The doubled total entropy charge is \(H(a,\beta,g)+f(1-b,w)\) for AB and the swapped expression for BA. Their difference simplifies exactly to
\[
 F(\alpha;w,g)-F(\beta;w,g),\qquad
 F(x;w,g)=\int_0^w\!\int_0^g \frac{ds\,dz}{x+s+z}.
\]
This follows by integrating the second derivative of \(x\log x\), with the continuous boundary at \(x=0\); the integral there is finite. Thus for \(\alpha<\beta\) and \(w,g>0\), smaller-first yields strictly smaller surcharge, but strictly **larger** total entropy. Actual independent steps of ranks \(a=1/3,b=1/2\), using disjoint singleton Gaussian axes, give \(w=1/6,g=1/3,\alpha=1/6,\beta=1/3\), an exact fixture with both effects and all columns equal to 1 (no log minor term and no actual loss).

There is nevertheless an exact ordering rule for the surcharge alone with genuinely independent origin steps in one row (actual disjoint-support axes), followed by an optional completing full unit. For two adjacent ranks \(a\le b\), after a fixed prefix let \(c\) be the remaining product survival. If stage \(u\) is first its initial redundancy is \(u(1-c)\); putting it second adds the same \(\delta=cab\) to whichever stage goes second. Throughout the common added interval \(s\in(0,\delta)\), the derivative \(\log(1+(1-u)/(u(1-c)+s))\) is larger for the smaller \(u\). Paying \(\delta\) on b therefore never costs more than paying it on a. The common later stages depend only on survival after both, and earlier stages are unchanged. Repeated adjacent exchanges prove ascending marginal ranks minimize the conditional surcharge and descending maximize it; zero/endpoint cases follow by continuity. This does not order the overall determinant budget, as the preceding independent three-column control shows.

## Conditional independence is not overall independence of graph choices

At fixed \(u_i,d_i\), the graph basis status in each pair has probabilities \(d_i,r_i,\epsilon_i\) for double, e-only, g-only. Its entropy is \(H_2(d_i)+f(\epsilon_i,r_i)\). Let \(\pi\) be the actual law of the double set \(I\) on bases of V, and \(\mu_d\) the independent Bernoulli law with the same d marginals on all subsets. The difference between the naive sum of single-pair entropies and actual graph entropy is exactly
\[
 \bigl(\sum_i H_2(d_i)-H(\pi)\bigr)
   + \bigl(\sum_i f(\epsilon_i,r_i)-H(\text{singleton choices}\mid I)\bigr).
\]
The second term is zero for the AP conditional optimum (independent singleton choices given I with the fixed allowed probabilities). The first term is \(D_{\rm KL}(\pi\Vert\mu_d)\) and obeys \(D_{\rm KL}(\pi\Vert\mu_d)\ge-\log\mu_d(\mathcal B)\), where \(\mathcal B\) is the nonsingular basis family, by conditioning the product law on its support. Equality is possible if that conditioned law has the required marginals. Independent outcomes across all pairs are impossible if some \(d_i\notin\{0,1\}\): then the independent double count has positive variance, while the actual double set has constant cardinality m. As an actual rank-one sharp check take \(n\) repeated unit columns with increasing Gaussian-axis step ranks \(i/n\), so \(d_i=1/n\) and every singleton is a basis. The conditioned product law is uniform on the n bases and has the correct marginals; the exact residual deficit is \(nH_2(1/n)-\log n=-(n-1)\log(1-1/n)\to1\). This distinguishes conditional independence that attains the true surcharge from an invalid globally independent replacement with the same marginal data.


### The exact cost of two scalar filtered additions

For two elementary one-row steps of ranks \(a,b\) and overlap rank \(w\), use arbitrary nonzero integer coefficients \(\alpha,\beta\). Appending a full unit column, if needed, has zero cost. The exact all-prime cost in the order \(A,B\) is
\[
 a\log|\alpha|+(b-w)\log|\beta|,
\]
and in the reverse order it is \(b\log|\beta|+(a-w)\log|\alpha|\). Thus the order difference is \(w(\log|\alpha|-\log|\beta|)\).

At \(p\), write \(P,Q\) for the primitive lifts. The first loss is \(v_p(\alpha)a\). The actual pair exactness identifies the next target with \(P+Q\); its denominator is \(P+p^j Q\), \(j=v_p(\beta)\), since unit factors do not change the local image. Relative additivity and the modular image rule give the next loss as the length of \(Q\) over \(P\cap Q+p^jQ\). Purity gives \(P\cap p^j Q=p^j(P\cap Q)\), so this length is \(j(b-w)\). Summing at the finitely many relevant primes proves the formula. Neither a simultaneous local splitting nor a rule for arbitrary earlier prefixes is needed.
