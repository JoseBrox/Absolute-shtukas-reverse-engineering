# The first nonintegral coefficient of a normalized Schanuel pivot

The ordinary coefficients of a local logarithmic lift need not be integral even when divided-power tests have cleared denominators. For the actual normalized source map, a residue calculation decides ordinary integrality and, when it fails, identifies the first nonintegral degree and its polar vector. The uniform range is \(1\le v_\pi(p)\le p-1\); counterexamples start at the next ramification index.

## 1. The source map and the marked local problem

Use OpenAI, [*Schanuel's conjecture*, normalized map and uniform contact setup](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L1248-L1335), with the [open and rank conditions](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L571-L618) at the same pin. The raw TeX SHA-256 is \`218a8c9d38e1e45471a53dfa1a6af6c65a326044dfc7270b7ccad92f01df1339\`. As in the [CP-304 contact calculation](openai-schanuel-effective-contact-via-lie-jets.md), use a supplied smooth slice of dimension equal to the chosen map rank \(r\). Here the hypotheses are on its marked local presentation, not on all source points.

Let \(R\) be a characteristic-zero DVR with fraction field \(K\), residue field \(k\) of characteristic \(p\), uniformizer \(\pi\), and \(e=v_\pi(p)\). Write the regular coordinates \(t,z_i,y_i\) as ordinary \(R\)-series in slice parameters \(x=(x_1,\ldots,x_r)\) centered at zero. Put \(t_0=t(0)\), and require \(t_0,y_i(0),y_i(0)-1\) to be units. The last condition is the source open condition; the formal logarithm only uses the first two. The centered normalized coordinates are
\[
 F_0=\frac{t-t_0}{t_0},\qquad
 F_i=\frac{z_i-z_i(0)-\log(1+w_i)}{t_0},\qquad
 w_i=\frac{y_i}{y_i(0)}-1\quad(i>0).
\]
Choose \(r\) pivot coordinates \(J\) whose Jacobian \(\mathcal J=(dF_J)_0\) is invertible over \(R\). For an integral linear parametrization \(L_J(u)\) of the marked plane through the output identity, let \(x(u)\in K[[u]]^r\) be the unique centered solution to \(F_J(x(u))=L_J(u)\). This includes the actual source subgroup planes. Completeness of \(R\) is not needed. Only the selected pivot equations are being solved.

## 2. Residue criterion and first pole in the sharp uniform range

Replace each pivot logarithm by
\[
 \ell_{p'}(Y)=\sum_{\substack{j\ge1\\p\nmid j}}(-1)^{j-1}Y^j/j .
\]
This gives an ordinary integral map \(F_J^\circ\) with the same origin and Jacobian, and a unique integral pivot solution \(x^\circ(u)\). Let \(d\) be the minimum order in \(u\) of the series \(\bar w_i(\bar x^\circ(u))\) for the logarithmic pivots, with \(d=\infty\) if they all vanish. Bars denote reduction modulo \(\pi\), not modulo the possibly smaller ideal \(pR\).

**Theorem.** Assume \(e\le p-1\).

* The genuine lift \(x(u)\) is ordinary integral if and only if \(d=\infty\). Equivalently, on the given residue slice the marked \(t\)-pivot, if present, must hold along with both \(\bar y_i=\bar y_i(0)\) and \(\bar z_i-\bar z_i(0)=\bar t_0\,\bar L_i(u)\) for every logarithmic pivot. A centered formal solution to these doubled equations is necessarily \(\bar x^\circ(u)\).
* If \(d<\infty\), the formal solutions agree modulo \(\pi\) through all degrees \(<pd\), and the first nonintegral degree of \(x\) is exactly \(m=pd\). Its degree-\(m\) homogeneous coefficient vector \(x_m\) satisfies \(p x_m\in R[u]^r\) and
  \[
    \overline{p x_m}
    =\overline{\mathcal J}^{-1}\,\bar t_0^{-1}(-1)^{p-1}
      \bigl(\omega_i(u)^p\bigr)_{i\in J},
  \]
  where \(\omega_i\) is the degree-\(d\) homogeneous part of \(\bar w_i(\bar x^\circ(u))\), or zero for a nonlogarithmic pivot. The vector is nonzero. The minimum valuation at that degree is \(-e\) for \(v_\pi\), or \(-1\) with the normalization \(v_p(p)=1\). The powers here are actual Frobenius powers of polynomials over \(k\), not just substitution on the variables.

**Proof.** Write the omitted part of a pivot logarithm as \(\sum_{p\mid j}(-1)^{j-1}w^j/j\). For an integral input \(w\) whose residue has order at least \(b\), write \(w=\pi A+B\) with \(B\) of order at least \(b\). In \(w^j/j\), a mixed term with \(\ell\ge1\) factors from \(\pi A\) has scalar coefficient
\[
 \frac{\pi^\ell}{\ell}\binom{j-1}{\ell-1}.
\]
It is divisible by \(\pi\): if \(a=v_p(\ell)\), then \(\ell\ge p^a\ge 1+(p-1)a\), so \(\ell-ea\ge1\). The pure \(B^j/j\) terms start in degree \(pb\). At the first such degree the only possible contribution is \(j=p\), with numerator modulo \(\pi\) the \(p\)-th power of the degree-\(b\) residue.

Solve the genuine coefficients successively. At degree \(n\), only the original Jacobian multiplies the new degree-\(n\) unknown: all nonlinear terms use coefficients already known below \(n\). In particular inserting a degree-\(n\) term into an omitted power \(j\ge p\) raises its degree to at least \(n+j-1\). Before degree \(pd\), evaluate on the integral lower truncation. By induction its reduction agrees with \(\bar x^\circ\) below \(n\), so each residue input has order at least \(\min(d,n)\). No pure omitted term contributes at degree \(n\) and the other omitted terms reduce to zero. This proves integrality and agreement at the next degree, at every degree when \(d=\infty\).

At \(n=pd\), the degree-\(d\) residues are already known. The only possible pole comes from the signed omitted \(p\)-th powers divided by \(p\). They enter with a minus sign in \(F_J\); solving for the new unknown gives the displayed formula. At least one \(\omega_i^p\) is nonzero over \(k\), and the reduced Jacobian is invertible. This proves the claimed exact valuation. Finally, a solution of the doubled residue equations solves the replacement map because each replaced logarithm vanishes there. Its centered formal solution is unique. This gives both directions of the residue characterization.

## 3. Finite ideal test on the same smooth algebraic residue germ

The residue replacement is rational:
\[
 \bar\ell_{p'}(Y)=
 \frac{\displaystyle\sum_{j=1}^{p-1}(-1)^{j-1}Y^j/j}{1+Y^p}
 \quad\text{in } k[[Y]] .
\]
Group indices by their residue modulo \(p\); the signs also give this formula at 2. To turn this into a finite test, suppose the supplied algebraic **residue** slice is smooth of dimension \(r\) at the marked \(k\)-rational point, and its completed local germ is the same one as the chosen formal parameters, with the same marked functions. One can first enlarge \(k\) to the point's residue field. Generic smoothness or smoothness only on the characteristic-zero slice is not enough.

Adjoin \(u\) to the algebraic residue presentation, impose \(\bar F_J^\circ=\bar L_J(u)\), and clear only denominators that are units at the center. The pivot Jacobian makes the resulting local map essentially étale over the parameter germ in \(u\). Its completed local ring is \(k[[u]]\) with the marked functions evaluated at \(\bar x^\circ\). The ordinary local ring injects into the completion by Krull intersection. Thus vanishing of a marked \(\bar w_i(\bar x^\circ)\) is exactly vanishing of the same regular function in that local ring. In a polynomial presentation, let \(I\) include the residue slice equations and all the cleared pivot equations, and let \(\mathfrak m\) be the center ideal. If \(g_i\) is the numerator of \(\bar w_i\) after clearing unit denominators, the test is
\[
                     (I:g_i)\not\subseteq\mathfrak m
             \quad\text{for every logarithmic pivot}.
\]
Indeed \(g_i\in I_{\mathfrak m}\) if and only if there is an \(s\notin\mathfrak m\) with \(sg_i\in I\). This is a finite polynomial ideal computation over an effective residue field, and does not require the global equation locus to have a single component. If a function is nonzero in the completed germ, exact residue expansion now terminates in finding its first nonzero degree. There is no finite decision claim for opaque formal coefficients, or for an arbitrary complex point without this integral and residue-chart data.

## 4. Exact source-formula tests and the ramification boundary

**Integral at 2, first pole at degree six at 3.** On the smooth slice with free \(x,w\) and \(\eta^2-\eta-1=0\) at \((x,w)=(0,0)\), set \(t=1+x,\ z=x+2x^2+6w,\ y=\eta(1+w)\). The actual subgroup line \(b=a-1\) gives \(x=u\) and
\[
               2u^2+5w+w^2/2-w^3/3+\cdots=0 .
\]
Both \(\eta\) and \(\eta-1\) are units, and their number ring is unramified at 2 and 3. The pivot determinant 5 is a unit at both. At 2 the zero candidate \(w=0\) solves the residue replacement; at 3 the first nonzero residue has degree 2. The first three even coefficients are \(-2/5,-2/125,-52/9375\), with first 3-adic valuation \(-1\) at degree six. There is no linear obstruction at either prime.

**Sharp failure for every \(e\ge p\).** Choose \(\pi^e=p\) in a totally ramified extension (over an unramified quadratic extension when needed for the open condition). Set \(t=1+x,\ z=\pi x,\ y=y_0(1+w)\), take the subgroup plane \(b=0\), and use \(y_0=-1\) for odd \(p\), or the inert quadratic unit \(\eta\) above for \(p=2\). The pivot Jacobian is a unit and the actual residue replacement is identically zero in the logarithmic input. Nevertheless \(w=\exp(\pi x)-1\) has valuation \(n-e\,v_p(n!)\) at degree \(n\). For \(e>p\) the first negative valuation is at \(n=p\). At \(e=p\), for \(n=ap+b<p^2\), \(0\le b<p\), the valuation is \(b\ge0\), and at \(n=p^2\) it is \(-p\). Thus the failure beyond the range is in the actual \(\pi\)-residue test, not just in replacing \((\pi)\) by \((p)\).

The first-pole formula also fails beyond the range with a finite residue order. For \(p=3,e=4\), take \(z=\pi x+x^2\) in the same example. The residue replacement starts in degree \(d=2\), but the genuine exponential first fails in degree 3: its \(x^3\) coefficient is \(\pi+\pi^3/6\) of valuation \(-1\), while the lower coefficients are integral. The predicted degree six is therefore false. These source-formula instances are not examples claimed to lie on a global arithmetic counterexample locus.

**Reproduction and scope.** Run [the exact checker](../../computations/check_integral_pivot.py) with Python 3. It tests recursive mixed-parameter pivots, independent closed exponential solutions on coupled pivots over inert residue fields and at ramified precisions, and the sharp counterexamples. This result is local to the supplied pivot chart. It does not assert nonpivot vanishing, a global arithmetic jet bound, arbitrary ramified descent, or Schanuel's conclusion.
