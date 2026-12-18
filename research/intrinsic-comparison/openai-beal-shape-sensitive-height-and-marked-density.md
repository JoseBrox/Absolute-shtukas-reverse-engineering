# Beal's order-three height comparison with a size-ratio refinement

**Status.** Reusing the published marked local inequalities, this gives sharper restricted height exponents for small and balanced smallest terms, and the exact limitation of that scalar method. Separately, the actual two-cube family has freely varying archimedean shape while preserving arbitrary finite local marks. These statements do not reproduce the local height comparison, the full Beal theorem or its distinct Lean proof.

**Primary source and strict reuse.** OpenAI, [Beal's conjecture and primes of order three, Theorem 1.2](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L135-L156), [local-to-height inequalities, L2736–2813](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2736-L2813), [pair/product argument, L2871–3011](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2871-L3011), and [marked two-cube family, L3088–3166](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L3088-L3166); raw Tex SHA-256 186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a. The inputs here are the actual inequalities Drat, Xrat and the source global bound, not substitutes obtained from our own local probes. For the two-root formula and sharper rational archimedean cap use the preceding [integral companion note](openai-beal-archimedean-companion-and-sharp-envelope.md).

## 1. The finite profile and its two new height bounds

Consider any nonzero primitive signed sum of \(3\)-full rational integers. Relabel by increasing magnitude as \(A,B,C\) regardless of the signs in the original relation, so the normalized magnitudes are \(a,1-a,1\), with \(0<a\le1/2\). Set \(H=\log M>0\), \(L_A=\log|A|\), \(u=L_A/H=1+\log(a)/H\), and \(\sigma_T=3\log P(T)\), where \(P(T)=\prod_{p\ge5,v_p(T)=3}p\) uses the ordinary integer valuations at the exact source order. Then \(0\le\sigma_T\le\log|T|\), and by primitivity \(\Sigma=\sum_T\sigma_T=3\log P(ABC)\).

Write the source constants as
\[
 z=1/24,\quad \delta=.00720,\quad g=.10729,\quad
 \Delta=g-1/12=7187/300000,\quad
 \alpha=\frac{1933}{4680},\quad
 \gamma=\frac{4362877}{5850000}.
\]
Here \(g=G_4\), \(\delta=G_4-G_3\), and \(z-\delta>0\). Use \(R_T\) for the source \(R_X^*\) on the actual magnitude triangle with measured term \(T\). Exactly one label is even. Put
\[
 C_T=.31050-.0945\,\mathbf 1_{2\mid T},\quad
 K_{BC}=R_B+R_C+C_B+C_C-g\log(1-a),\quad
 K_{\rm all}=\sum_T(R_T+C_T)-g\log(1-a).
\]
These are genuine marked archimedean functions of the source cover and the particular even label, not arbitrary caps for independent receivers. The logarithmic normalization \(a\) is read from the primitive integral triple, and broad uniform bounds can ignore some marks at an explicitly paid cost.

Add the source Xrat for \(B,C\) and use \(\sigma_A\le L_A=uH\). This gives
\[
 [2\Delta-(z-\delta)u]H<(z+\delta)\Sigma+K_{BC}.
\tag{1}
\]
Use all three Xrat instead, and substitute \(-\log a=(1-u)H\). This gives
\[
 [3\Delta-g(1-u)]H<(2z+\delta)\Sigma+K_{\rm all}.
\tag{2}
\]
Both inequalities are exact for the source data with the chosen \(C_T\)'s; in particular the term \(g(1-u)H\) is not an asymptotic error. The denominator from (1) is positive for \(0\le u\le1\); divide (2) only when its denominator is positive. Taking their minimum with the source global bound gives a shape-sensitive height estimate.

For example \(|A|=1\) gives the exponent \(21990/7187\) of \(P(ABC)\) by (1), or \(43980/11789\) uniformly if \(|A|\le M^{1/4}\). These are bounds in the stated regimes, not existence statements for primitive \(3\)-full triples in those regimes. For fixed balanced ratios \(a\ge\epsilon>0\) one can instead leave \(\log(a(1-a))\) in the height offset when summing Xrat. Then (2) yields the exponent \((2z+\delta)/\Delta=27160/7187<3.780\), instead of the source unrestricted \(17550000/4362877>4.022\). A concrete certified version is
\[
 a\ge 1/6\quad\Longrightarrow\quad
 M<2^{43}P(ABC)^{27160/7187}.
\tag{3}
\]
To check the offset in (3): when \(a\ge1/5\), take \(R_A,R_B<.364458,\ R_C<.368\) and \(a(1-a)\ge4/25\). When \(1/6\le a\le1/5\), take \(R_A<.359464,\ R_B<.362658,\ R_C<.364351\) and \(a(1-a)\ge5/36\). The former two refined caps are \(R_X^*\) at the measured magnitudes \(1/5,4/5\) in the nonlargest formula: its unique maximizing \(u\)-parameter in the companion note lies between their parameters, so the indicated extrema are at those two endpoints. For \(R_C\) in this interval use the largest-term value \(\frac12\log Z_Q(1)\) with \(Q=2(\sqrt a+\sqrt{1-a})\), increasing to its value at \(a=1/5\). (The \(u\)-parameter in the companion maximization is unrelated to \(L_A/H\).) In both cases the finite certified inequality is
\[
 R_A+R_B+R_C+3(.31050)-.0945-g\log(a(1-a))
 < 43\,(3\Delta)\log2.
\]
The checker uses rational bisection for the positive radicals and cubic roots, and the elementary interval series for the logarithm. This improves the power, not every numerical threshold: the source unconditional prefactor is \(2^{42}\).

## 2. Exactly what the scalar inequalities can imply

At the leading normalized scale, the only terms from the archimedean functions other than \(-g\log a\) are uniformly \(O(1)\), since \(a\in(0,1/2]\), and \(R_T\) is bounded. The \(D\) inequality can be applied to \(B,C\) in either order while measuring the smallest \(A\). Their magnitude differences from \(H\) are bounded by \(\log2\). Let \(x=\sigma_A/H\), \(y_B=\sigma_B/H\), \(y_C=\sigma_C/H\), and \(Y=y_B+y_C\). This analysis treats the resulting leading inequalities as a real linear relaxation, not as an integer realizability claim. At fixed \(u=L_A/H\in[0,1]\) they are invariant under swapping \(y_B,y_C\). Averaging makes them equal without changing the objective \(T=x+Y\), and after this averaging the two individual \(D\) inequalities are exactly \(Y\ge\alpha\). The two large-term and the small-term \(X\) inequalities become
\[
 (z+\delta)Y+2zx\ge 2\Delta,\qquad
 zY+\delta x\ge K(u):=\Delta-g(1-u),\qquad
 0\le x\le u,\quad 0\le Y\le2 .
\]
The exact minimum of \(T=x+Y\) in this scalar relaxation is
\[
 \boxed{\Gamma(u)=\max\left(
 \gamma,\ 
 \frac{2\Delta-(z-\delta)u}{z+\delta},\
 \frac{3\Delta-g(1-u)}{2z+\delta}
 \right)} .
\tag{4}
\]
Indeed, fixing \(T\) gives the necessary and sufficient interval for \(x\):
\[
 \max\left(0,T-2,\frac{2\Delta-(z+\delta)T}{z-\delta}\right)
 \ \le x\le\
 \min\left(u,T-\alpha,\frac{zT-K(u)}{z-\delta}\right).
\]
The three lower bounds on \(T\) from comparing the nontrivial lower endpoint with the three upper endpoints are precisely the entries in (4), using \(\gamma=(2\Delta+(z-\delta)\alpha)/(2z)\). Comparison with zero also gives \(T\ge\alpha\) and \(T\ge K(u)/z\); these are redundant since \(\gamma>\alpha,\Delta/z\). For \(T=\Gamma(u)\), \(T<1\), so \(T-2\) is redundant as well. The interval is therefore nonempty at equality. It gives explicit extremizers: take \(x\) its lower endpoint, \(y_B=y_C=(T-x)/2\). The low-\(u\) improvement switches off at \(u_0=\gamma-\alpha=1946627/5850000\), and the high-\(u\) improvement switches on at \(u_1=4516445983/4707348750\). These are approximately \(0.332757\) and \(0.959446\).

Thus the unchanged \(D,X\) scalar data cannot improve the unrestricted source exponent just by re-optimizing their linear combinations: the middle plateau has an exact feasible profile, for instance \(u=1/2,\ x=\gamma-\alpha,\ y_B=y_C=\alpha/2\). This is a limitation of the logical consequences of the stated scalar constraints. It leaves room for a better local inequality, integrality, a global coupling of genuine receiver data, or more information about the sizes and prime orders. No claim is made that actual primitive \(3\)-full families approach the plateau or the piecewise optimal normalized prime profiles.

## 3. A genuine infinite restriction obstruction, with arbitrary real shape

The pinned source constructs \(E_9:Y^2=X^3-34992\) and \(Q=(73,595)\) with
\[
 x=\frac{Y+324}{6X},\qquad y=\frac{Y-324}{6X},\qquad x^3-y^3=9.
\]
We refine its marking conclusion: **given any finite set \(S\) of rational primes containing \(2,3,73,271,919\), any choice of local neighborhoods of \(Q\) there, and any real \(r\in(0,1)\), there are distinct rational points in all the local neighborhoods with \(x,y>0\), \((y/x)^3\to r\) and resulting primitive \(3\)-full triples of unbounded height.** One can shrink the neighborhoods further to keep all the local valuations of \(x,y\) at \(Q\), not merely the five source orders.

Here are the details responsible for the stronger quantifier. At every \(p\in S\), choose an open subgroup \(U_p\subset E_9(\mathbb Q_p)\) small enough that \(Q+U_p\) lies in the chosen neighborhood. Such subgroups exist by taking a sufficiently small group-parameter ball about the identity: the analytic group law starts with \(u+v\) and the inverse with \(-u\), so small enough valuation balls are stable. They have finite index by compactness (the source already uses projectivity for compactness). Take \(N\ge1\) divisible by the orders of the classes of \(Q\) in these finitely many quotients. Then \(Q+kNQ\) meets all the local conditions for all integers \(k\). This really is one progression on the same global curve, not independent choices of local points.

The real curve is connected, since \(X^3-34992\) has exactly one real zero, with both real branches meeting at the zero and at infinity. It is a compact connected one-dimensional real Lie group, hence a circle. The source doubling calculation gives \(v_2(X(2^jQ))=-2j\), proving \(Q\) nontorsion. Thus \(NQ\) is nontorsion too, so its translates by nonnegative integer multiples are dense on the circle. For \(r\in(0,1)\) put \(x=(9/(1-r))^{1/3}, y=xr^{1/3}\); the inverse formulas \(X=108/(x-y)\), \(Y=324(x+y)/(x-y)\) give a real point with that ratio. Choose a subsequence of the progression tending there, with distinct points and positive \(x,y\).

Take \(h\) to be the least positive common denominator, \(m=hx,n=hy\), so \(m^3=n^3+9h^3\). At every marked prime \(v_p(h)=\max(0,-v_p(x),-v_p(y))\), so all primitive valuation vectors on \(S\) stay fixed. In particular \(v_p(h)=1\) at \(2,3,73\), \(v_{919}(m)=v_{271}(n)=1\). The common-denominator minimality gives primitivity: a prime dividing two terms divides all three and hence divides \(m,n,h\) (also when it is 3, since \(3\mid h\)). All terms are \(3\)-full, and \(v_3(9h^3)=5\). The inverse formulas show distinct triples, so their largest magnitudes tend to infinity after passing along any sequence of distinct positive triples. The irreducibility or arithmetic distribution of **exact unit residues of the chosen primitive integer representatives** is not asserted: the preserved local projective point is \([m:n:h]\), and \(h\)'s global scale is unique only after taking the common denominator. The theorem preserves arbitrarily deep projective neighborhood data and the asserted valuation labels.

In particular the sharp nonlargest archimedean envelope from the companion note is supremal even on these genuine primitive \(3\)-full triples with all the prescribed local marks fixed, by measuring \(n^3\) and taking its normalized ratio to the maximizing value. The total restricted product \(\prod_{p\in S,\ p\ge5,\ v_p(ABC)=3}p\) stays constant while \(M\) is unbounded even in an arbitrarily narrow fixed archimedean shape window. More strongly, the pinned source pair inequality for each pair forces the product of their order-three primes **outside** \(S\) to diverge. Hence no replacement by finitely many local valuation/projective input marks plus an archimedean ratio window can bound the global height for these actual arithmetic triples. This does not contradict a comparison that retains global height, the unrestricted prime product or the whole adelic family.

**Reproducibility.** Run **python3 check-openai-beal-shape-sensitive-height-and-marked-density.py**. It uses exact rational LP extremizers, certified elementary intervals for (3), and exact arithmetic on the source point and its first doubles. The real density argument, optimality in the real scalar relaxation, and infinite family preservation are proofs, not finite simulations.
