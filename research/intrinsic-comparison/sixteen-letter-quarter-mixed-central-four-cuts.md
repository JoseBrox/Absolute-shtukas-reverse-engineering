# A central four-cut comparison on the original quarter and mixed edges

**Scope.** On the same quarter–mixed panel, a strict four-cut comparison holds for a new central range of first thresholds with both second thresholds imposed. The result uses the actual retained mixed law, not an independence approximation. It does not construct an additional map on the original full lattice comparison.

The inputs are the [four-cut counting formulas](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md), [native quarter routing](sixteen-letter-full-native-quarter-conditional-comparison.md), [retained mixed distribution](sixteen-letter-native-right-and-thick-left-retention.md) with residual mixture coefficient $1/500$, and [the native bound on the lower quarter tails](native-quarter-certificate/mixed-second-cut-regions.md).

On the original two-positive word take quarter edge 12 and mixed edge 13. Write \(S,T\) for the private quarter/mixed second panel; \(X,Z\) for the independent literal panel with exactly the same law \(\mu\), using the original half-normal site magnitudes. Write \(g=g_t(S)=\Pr(U_Q>t\mid S)\) and \(m=m_s(T)=\Pr(U_M>s\mid T)\), the actual first probabilities in the installed architecture. Put \(\bar m=\mathbb E m(T)\). The literal quarter first cut is the reverse percentile \(F_Q(X)<g_t(S)\), with the established finite uniform tie where required. For \(\mathscr A=\{S>d,T>e\}\) the two counts are
\[
  \mathrm{aux}=\mathbb E[g(S)m(T)1_{\mathscr A}],\qquad
  \mathrm{lit}=\mathbb E[m(T)W_{d,e}(g(S))],
\]
where \(W_{d,e}(v)=\Pr(X>d,Z>e,F_Q(X)<v)\). In particular \(\mathrm{lit}\le\bar m\mu(\mathscr A)\).

## Retained-margin test for the exact four-cut count

Suppose \(g_t(x)\ge1-H\) everywhere on the quarter support. Let \(B=E\cup R\) be the actual publicly retained mixed first bands, \(C=B^c\), \(c=\pi(C)\), \(p=\Pr_C(U_M\le s)\), and \(q=\Pr_C(T>e)\). On \(-6\le s<171/50\) the exact residual repair of the published mixed table gives
\[
 \operatorname{Cov}(m(T),1_{T>e})\ge
             \lambda c\min(pq,(1-p)(1-q)).
\]
Indeed the retained part of the complementary lower-first/upper-second excess equals \((1-p)\Delta(E,e)-p\Delta(R,e)\le0\), and the displayed positive reserve is the opposite of the exact negative comonotone residual term. This uses the installed common-\(U\) mixed allocator and its fixed marginals, not an independence replacement for the mixed edge.

Let \(k(z)=\Pr(S>d\mid T=z)\), a nondecreasing function by the literal panel's TP2 property. The endpoint at site 2 is independent of \(T\), so \(k(z)\ge k_*=\Pr(x_2>\sqrt2d)\) for \(d\ge0\). Split
\[
 1_{z>e} k(z)=k_*1_{z>e}+1_{z>e}(k(z)-k_*).
\]
The remainder is nonnegative and nondecreasing. The mixed scores satisfy positive quadrant dependence at every threshold, so the covariance of \(m(T)\) against the remainder is nonnegative by the upper-level layer formula. Because \(\Pr(\mathscr A\mid T=z)=1_{z>e}k(z)\), the desired **same-panel** auxiliary count satisfies
\[
 \mathrm{aux}\ \ge\ \bar m\mu(\mathscr A)
       + k_*\lambda c\min(pq,(1-p)(1-q)) -H\bar m .
\]
Thus the explicit strict inequality on the last two terms is a sufficient four-cut interface. No monotonicity of the **function** \(m(z)\) and no conditional PQD at a fixed S is assumed. The literal panel, the private panel and their unchanged actual dependencies are used in each limit.

## One rigorous central band

All four cuts compare strictly on
\[
 -5\le t\le-13/4,\qquad |s|\le1/4,\qquad 0\le d\le1,\qquad |e|\le1/4 .
\]
In particular \(t=-13/4,s=0,d=1,e=1/10\) is a central test with both first thresholds imposed and neither second cut redundant. Each of \(\{S\le d,T>e\}\) and \(\{S>d,T\le e\}\) has strictly positive literal probability for these d,e: choose open regions of the independent positive/negative half-normal endpoint magnitudes, with e<d for the former. This does not claim that every point of the band has nonredundant cuts (e≥d makes the quarter cut redundant on the panel).

All constants below are directed elementary inequalities:
1. The actual common mixed first density is at most \((4/3)\phi\). For \(|s|\le1/4\) both first-tail probabilities are at least \(1-(4/3)(1/2+(2/5)/4)=1/5\); hence \(\bar m\le4/5\). The actual second distribution is symmetric with density at most \(4(1/2)\phi(0)<4/5\), so for \(|e|\le1/4\) both second-tail probabilities are at least \(3/10\).
2. The public retained mass is \(\pi(B)<1/2000\). Removing it therefore gives \(c>.999\), \(p,1-p>.199\), and \(q,1-q>.299\), even without dividing the lower bounds by c. Thus the mixed reserve exceeds \((.002)(.999)(.199)(.299)\). A finite grid must use the public .002: .01 in an older private construction is not the installed mixed law and need not fit the active-mass cap.
3. For \(d\le1\), Mills' lower bound gives \(k_*\ge2T_{\rm N}(\sqrt2)> .13\). Indeed \(\phi(0)>.39\), \(\sqrt2>7/5\), \(e_{\rm Euler}<11/4\), so \(2\phi(\sqrt2)\sqrt2/3 > 2(.39)(4/11)(7/5)/3 >.13\).
4. On \(0<x\le.35\), monotonicity in t and the installed bound give \(h_t(x)\le h_{-.5}(x)\le10^{-5}\). On \(x>.35\), use the exact quarter column cap
\[
 h_t(x)\le T_{\rm N}((-t+\rho x)/\tau)/q_Q(x),\qquad
 q_Q(x)=2\int_0^x\phi.
\]
We have \(q_Q(x)>1/4\) from \(2(.35)(.39)(1-.35^2/2)>1/4\). The normal argument is greater than \((13/4+.636(.35))/.772>4.49\), whose half-square exceeds 10. Mills and \(e_{\rm Euler}^{10}>20000\) give \(h_t(x)<8/449000\). The latter exponential bound follows from a positive Taylor sum proving \(e_{\rm Euler}^2>73/10\), whose fifth power exceeds 20000. Thus \(H=8/449000\) is uniform.

The uniform auxiliary minus literal mass exceeds
\[
 (.13)(.002)(.999)(.199)(.299)-(4/5)(8/449000)
  > 1/10^6 .
\]
The [exact replay](sixteen-letter-quarter-mixed-central-four-cuts.js), run with Node, checks the constant inequalities using rational arithmetic; it does not approximate the comparison by sampling.

## What this lifts, and what it does not

Retain the identical rational literal endpoint grids, private second-panel law, all actual original sign and disjoint fine-spectator data, active ties and carried restrictions of the published construction. For a finite list of fixed thresholds in the displayed band, actual counts converge under that construction's rational approximation: the raw endpoints converge with atomless score marginals; quarter rank-routing ties are evaluated exactly on finite grids and the continuum independent literal percentile gives zero mass to \(F_Q(X)=g_t(S)\). The mixed conditional probability and its cutoff-weighted marginal converge from the original split-submeasure rationalization, with no added dependence on literal endpoints. Uniform strict continuum reserve for the named thresholds therefore yields positive rational differences on a sufficiently refined common finite stage. This is not a uniform assertion for unnamed fine thresholds moving with one finite grid.

On the same finite scalar carrier, embed the four actual complementary submodules into the common free module, using the same first-mark complements in both lists. The image of their direct sum is supported on the union of those four complements. Thus if the common scalar carrier has rank \(N\) and the four-cut difference in proportions is \(\Delta\), the difference of raw lengths (literal complements minus auxiliary complements) is \(nN\Delta\) modulo \(p^n\). Per unit of carrier rank this difference is \(n\Delta\). Thus the finite lift concerns the same named mark restrictions, not a simultaneous rank-only replacement. Arbitrary additional fine non-bit contexts or an identification with untouched CP123 raw mixed arrows are not proved; the latter still requires a genuine marked comparison. The older unconditional anti-quantile input is not restored or used. The result is a strict subregion of the actual central comparison, not completion of that whole comparison or of the sixteen-letter gate.