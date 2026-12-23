# Matched-tail defects and opposite-prefix ranks

**AP27BO.** An exact inverse-prefix identity reads the net defect of a matched tail from one original projected score block. A two-copy witness relates that defect to the overlap of two distinct original tails. Both results hold generically and, separately, at absolute ordinary depth one at three. The paper does not prove that the matched-tail defect is positive, determine the rate on the [strictly later-to-earlier grid](retained-prefix-cancellation-on-original-grade-blocks.md), or compare actual fixed W anchors.

## 1. The actual matched tail and its bounded original score interval

Work in the original residual row \(A\), of normalized dimension \(1/2\), via the [original AP20d zero graph](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) \(\sigma:A^2\to X\) and the [AP14d ordinary reconstruction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md). Take labels \(i=1,j=2,k=3\) so the marked zero lines have coordinates \(\ell_i=e_1,\ell_j=e_2,\ell_k=e_1+e_2\). This entails no loss in other orientations by the actual physical path permutation. For \(r\ge0\), \(A_i(r)\) is the original positive tail on \(\ell_i\); \(B_i(r)\) is the original negative-side prefix after quotienting by the zero ray \(U_i(0)\). Thus \(\ell_j B_i(r)=U_i(-r)\cap U_j(0)\) for \(j\ne i\). All these are the original primitive towers. For distinct indices \(A_i(r)\oplus B_j(r)=A\) by the true original opposite frame. Put \(q=1-\Phi\), and define at a fixed sort
\[
 \kappa_\star(r)=\nu_\star(A_i(r)\cap B_i(r)),\qquad
 \delta_\star(r)=q(r)-\nu_\star(A_j(r)\cap A_k(r)).
\]
Here \(\nu_{\mathbb Q}\) is generic rank, and \(\nu_3\) is ordinary depth-one length, with intersections performed there in the latter case. \(\delta_\star\) is the same distinct-tail defect as [AP25p](why-original-magnitude-cuts-do-not-align.md#1-statement-and-normalization); its value is independent of the chosen distinct labels. \(\kappa_\star\) is the literal same-index tail/prefix intersection, not a change of filtration.

For the [early original transition](orthant-measure-and-separated-return-rank.md#3-the-reverse-orientation-and-the-opposite-completion) \(E_{21}\to E_{31}\to E_{32}\) \(M=U'D'\), fix a matched source and receiver radial interval \(J=[r,R]\) with \(0<r<R<\infty\), on the two displayed original charts. These are **physically separated** signed-score bands; their radial intervals match, so this is not the strictly later-to-earlier rectangle in BL. The direct coarse block \(F=U'_{JJ}D'_{JJ}\) is the composition of the two true ordinary quotient units and has full rank \(q(r)-q(R)\). A point of \(A_2(r)\cap B_2(r)\) lies in the true receiver kernel for \(M_{JJ}\). Restricting it to the original \(E_{21,J}=A_2(r)\cap B_1(R)\) loses at most \(q(R)\), since \(E_{21,J}\) splits \(A_2(r)\) along the original \(A_2(R)\). The invariance of \(\kappa_\star\) under cyclic labels now gives
\[
 r_\star(F)-r_\star(M_{JJ})
         \ge [\,\kappa_\star(r)-q(R)\,]_+ .                          \tag{1}
\]
This is the actual net signed cancellation of BL at the full prefix before \(J\), computed on the bounded whole original block, not just its positive anti-diagonal part or a trimmed receiver. A positive \(\kappa_\star(r)\) therefore yields a bounded untrimmed certificate by taking \(R\) large. It gives no claim for arbitrary \(R\), a narrow equal-width later bin, the other sort, or either fixed W anchor.

## 2. A two-copy witness using one primitive spectator

Let \(0<v<t\), and initially take positive \(\lambda,\mu\) with \(\lambda^2+\mu^2=1\) and rational squared weights, so the two groups are genuine normalized copy groups. Write
\[
  d=\mu t/\lambda,\quad c=\mu v/\lambda,\quad
  a=l/\lambda-c,\quad b=l/\lambda+c,
\]
where \(l>0\), \(a\ge0\), and \(b\ge d\). All five cut locations are in the original standard normal units. Take first-slot residual
\[
 T=A_i(a)\cap B_i(b)\cap A_j(d)\cap A_k(d)
\]
in the chosen fixed sort. The actual complement \(A_j(d)\oplus B_i(d)=A\) splits \(B_i(b)\) along \(B_i(d)\), so
\[
 \nu_\star(B_i(b)\cap A_j(d))=\Phi(b)-\Phi(d).
\]
Intersecting further with \(A_i(a)\) costs at most \(\Phi(a)-1/2\). Intersecting with \(A_k(d)\) within \(A_j(d)\) costs at most the distinct-tail defect \(\delta_\star(d)\). Hence
\[
 \nu_\star(T)\ge
  [\,\Phi(b)-\Phi(a)-(\Phi(d)-1/2)-\delta_\star(d)\,]_+.               \tag{2}
\]
No pure lift of this four-mark intersection is required at three.

For the second slot take the genuine generic subobject \(V=A_i(v)\cap B_j(t)\cap B_k(t)\) with its primitive lift, and use the physical spectator \(\ell_iV\). Its generic rank is at least \([q(v)-2q(t)]_+\), by restricting the original tail to two actual same-frame upper-radius bounds (each discarded upper tail has rank \(q(t)\)). It is a primitive subobject of the physical row. Indeed the graph coordinate map is an ordinary isomorphism; the primitive representative of a generic subobject contained in each supplied primitive tower is contained in those towers by the ordinary primitive-lift rule. Thus the original spectator \(S_i^{(2)}\) satisfies \(v\le S_i^{(2)}\le t\) in each of the actual \((i,j)\) and \((i,k)\) frames. [AP5c’s primitive-factor rule](primitive-products-at-every-depth.md#1-statement) allows \(T\) in the fixed \(3\)-sort to be multiplied by this one primitive spectator; the resulting length is exactly \(\nu_3(T)r(V)\). There is no product of two separately raw intersections.

On the whole fixed-sort product use the two ordinary coordinate maps written \(x=(\ell_i u)\boxtimes(\ell_i w)\), \(y=(\ell_j u)\boxtimes(\ell_i w)\). These formulas denote the two actual tensor graph maps, not a simple-tensor spanning assumption. Their sum has coefficient \(\ell_k=\ell_i+\ell_j\) in the first factor, as an identity on the whole product by the ordinary primitive-factor rule. The following are inclusions of the whole product constraints, checked in the indicated true opposite frames:
- In \((i,j)\) the first coordinate of \(x\) has \(S_i^{(1)}\ge a\), so the total \(S_i(x)\ge\lambda a+\mu v=l\).
- The first coordinate of \(y\) has \(-b\le S_i^{(1)}\le-d\) in \((i,j)\), from \(B_i(b)\cap A_j(d)\). Hence \(-l=-\lambda b+\mu v\le S_i(y)\le-\lambda d+\mu t=0\). Thus \(y\in U_i(-l)\cap U_j(0)\) in the true total row.
- The sum \(x+y=(\ell_k u)\boxtimes(\ell_i w)\) has \(S_k^{(1)}\ge d\) in \((k,i)\) and \(S_k^{(2)}\ge-t\) in that same frame, hence \(S_k(x+y)\ge0\). This checks the actual total zero graph, not an asserted global product invariance of that graph.

Use the same-frame product-cut calculation for each line; the fixed-sort raw factor is contained in the supplied primitive cuts, so the calculation applies to it by inclusion and AP5c. The map to \(x\) is injective on the product by the ordinary coordinate identification. Simultaneous membership of \(x,y,x+y\) is exactly the defining zero-graph witness for \(\kappa_\star(l)\) in the true combined row. [Exact normalized-copy invariance](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison) transfers the *numerical rank of this defining original test* back to the original one-block table in the chosen sort, not the auxiliary product subobjects. Thus
\[
 \boxed{\quad
 \kappa_\star(l)\ \ge\
 [q(v)-2q(t)]_+
 [\,\Phi(b)-\Phi(a)-(\Phi(d)-1/2)-\delta_\star(d)\,]_+ .
 \quad}                                                               \tag{3}
\]
The right hand side and left rank are continuous in all real scalar thresholds: the change of any original upper or lower cutoff costs at most its Gaussian strip length, zero-graph transport is an ordinary isomorphism, and fixed-sort intersections contract this rank distance. By approximating the ratio with rational squared weights, (3) therefore holds for the indicated real weights as well (endpoint equalities can be handled by continuity; using \(a>0,b>d\) suffices for the consequence below). These passages are after fixing the signed table and the absolute depth.

## 3. The exact small-radius gate

Fix \(d>0\) and take \(l=d\). Let \(v\to\infty\), put \(t=v+\log(4)/v\), and choose \(\mu/\lambda=d/t\), \(\lambda^2+\mu^2=1\). Eventually \(q(v)-2q(t)>0\), since the normal Mills ratios give \(q(v+\log(4)/v)/q(v)\to1/4\). Then \(a=d/\lambda-dv/t>0\), \(a\to0\), \(b=d/\lambda+dv/t\to2d\), and eventually \(b>d\). If \(\delta_\star(d)<\Phi(2d)-\Phi(d)\), the second factor in (3) is strictly positive for some **fixed finite** pair \(v,t\); hence \(\kappa_\star(d)>0\). The vanishing spectator mass is not sent to a limit as a positive lower bound.

Equivalently, if \(\kappa_\star(d)=0\), one has the actual cubic small-radius constraint
\[
 \begin{split}
 \delta_\star(d)&\ge\Phi(2d)-\Phi(d),\\
 \tfrac12-\nu_\star(A_j(d)+A_k(d))
   &\le 2\Phi(d)-\Phi(2d)-\tfrac12
    =\phi(0)d^3+O(d^5). 
 \end{split}                                                         \tag{4}
\]
The coefficient \(\phi(0)\) comes from \(\Phi(s)=1/2+\phi(0)(s-s^3/6)+O(s^5)\). Another equivalent strict sufficient condition for \(\kappa_\star(d)>0\) is \(\nu_\star(A_j(d)\cap A_k(d))>q(2d)\). These involve only literal ordinary or generic rank on the original marks.

Neither (4) nor AP25p's distinct-tail nonalignment proves that inequality in the existing original table. If it is certified in either sort, (3) supplies a positive lower in that sort and (1) transfers it to a true bounded untrimmed net matched-tail cancellation. This is not a bound for the BL downward mesh or a separated actual-anchor comparison.

## 4. A single genuine opposite-prefix rank computes the net tail defect

There is a second exact way to read \(\kappa_\star\), without an intermediate graph clipping. Split the whole ordinary early map \(M^-\) from \(E_{21}\) to \(E_{32}\) at one radial boundary \(d>0\), using the actual prefix \(P=[0,d]\) and its complementary tail \(T\) in each of the two frames. For any actual invertible block map in these splits,
\[
 \ker M^-_{TT}\ \simeq\ \ker\big((M^-)^{-1}_{PP}\big)
\]
by \(x_T\mapsto (M^-x_T)_P\). Indeed if \(M^-_{TT}x_T=0\), the whole image lies in \(P\), and its inverse has zero prefix; conversely apply the inverse to any such prefix element. This argument works in each prescribed absolute sort, not by reducing a generic kernel. The left kernel is the original \(A_2(d)\cap B_2(d)\). The inverse whole transition from \(E_{32}\) to \(E_{21}\), transported by the actual physical cycle \(3\mapsto2,\;2\mapsto1,\;1\mapsto3\), is the original forward cross-zero map from \(E_{21}\) to \(E_{13}\) up to a global unit sign. The entire prefixed test, including both complements, is transported. The latter prefix is the physical source \(S_1\in[-d,0]\) and receiver \(S_1\in[0,d]\) in their own actual opposite frames. Thus the literal [AV score block](raw-crossing-ranks-on-separated-original-score-bands.md) satisfies
\[
  \boxed{\quad \kappa_\star(d)
        = \Phi(d)-\tfrac12-\rho_\star([-d,0],[0,d]). \quad}            \tag{5}
\]
Whole inverse here is an ordinary isomorphism; prefix compression is not assumed to be one. Formula (5) measures the defect of an unweighted original readout, not the deficiency of a raw matrix after saturation.

For clarity the [static Ornstein–Uhlenbeck argument used in BL](retained-prefix-cancellation-on-original-grade-blocks.md) also applies here to the fixed shapes \([-1,0]\) and \([0,1]\). Apply the [original static spectator inequality](spectator-transport-and-obstructions-for-original-curvature.md) to \(d^{-1}\rho_\star([-m-d,-m],[-m,-m+d])\) as \(d=e^{-t}\) shrinks. It gives the same AT OU density domination; the source-width rank bounds its total mass by \(1\), and the actual endpoints plus rescaling give the all-real-time cutoff Lipschitz bound as in BL. the [AT \(L^1\) and positive-defect argument](original-gaussian-projection-profile-and-rank-variation.md#2-positive-defect-integration-and-a-uniform-pointwise-conclusion) therefore gives uniform convergence in the common center to \(a_\star\phi(m)\) for \(a_\star\in[0,1]\). Positivity \(a_\star>0\) follows by containing the original AT moving phases of width at most \(d\) with \(u=1/2\): fit the two centers at \(-m-d/2,-m+d/2\) by using AT center \(m+d/4\). Thus (5) gives
\[
  \lim_{d\downarrow0}\kappa_\star(d)/d=\phi(0)(1-a_\star),
         \qquad 0<a_\star\le1 .
\]
Strict \(a_\star<1\) would prove linear positive net defect at small radii in that sort; it is **not** shown here. If \(a_\star=1\), this one cell saturates its available width asymptotically, but exact finite \(\kappa_\star(d)\) could still be positive. Equation (5) uses a coalescing physical separation, so neither conclusion gives the fixed-W mesh rate.

A finite uniform upper on \(\kappa_\star\), without an upstream convergence rate, follows from a single old genuine separated seed. Use the [original broad separated score block](raw-crossing-ranks-on-separated-original-score-bands.md#1-a-raw-seed-with-genuinely-separated-source-and-receiver) \([-10,-4]\times[0,4]\), whose rank is at least \(\beta=9\cdot10^{-13}\) in each of the two fixed sorts. On its exact grid \(\xi=1/64\), at most 641 distinct gaps \(\Delta\in[4,14]\) occur between cell centers. Subadditivity gives one gap diagonal on which the sum of ranks is at least \(\beta/641\). Along this one diagonal the common-midpoint centers are spaced by \(\xi\) and have absolute values at most \(5\).

For \(0<d\le1/4\), use the original AR static spectator lower with \(\lambda=d/\Delta,\ \mu=(1-\lambda^2)^{1/2}\) and desired bands \([-d,0],[0,d]\). The active widths are \(\Delta\ge4\), so over disjoint active-center intervals of length \(\xi/2\) it contains each selected original seed cell in the two own frames. On those intervals \(|m'|\le6\), \(\lambda\le1/16\), and the transported Gaussian kernel at desired common center zero is \((\lambda/\mu)\phi(\lambda m'/\mu)\ge d/(14\cdot6)\). Thus
\[
  \rho_\star([-d,0],[0,d])\ge
             \frac{\beta\,\xi}{2\cdot 6\cdot14\cdot641}\,d
             =:c_0 d,
  \qquad
  0\le \kappa_\star(d)\le(\phi(0)-c_0)d .
\]
This is a finite actual upper on the matched-tail net defect, not an upper for its opposite-prefix rank or a claimed positive net defect. The proof uses only one old raw projected image under the static spectator lemma, not a second raw factor.

## 5. Quantitative linkage of the two actual near-zero rates

Write \(D_\star(d)=1/2-\nu_\star(A_j(d)+A_k(d))\) and define
\[
 c_*(d)=2\Phi(d)-\Phi(2d)-\tfrac12,\qquad
 C_d=\phi(0)\,d(d^2+2\log 4).
\]
In (3) take \(l=d>0\), \(v>0\), \(t=v+\log(4)/v\), and \(\mu/\lambda=d/t\). The normal Mills bounds give
\[
 \frac{q(t)}{q(v)}
 \le\frac{v^2+1}{v t}\exp(-(t^2-v^2)/2)\le\tfrac14
\]
because \(vt=v^2+\log4>v^2+1\). Thus the spectator factor is at least \(q(v)/2\). Put \(z=\lambda^{-1}-1\le d^2/(2t^2)\), \(e=1-v/t\le \log(4)/v^2\). The endpoints in (3) are \(a=d(z+e)\), \(b=2d+d(z-e)\). Their total absolute displacement from \(0,2d\) is at most \(2d(z+e)\le d(d^2+2\log4)/v^2\). The four-mark bracket of (3) is therefore at least \(D_\star(d)-c_*(d)-C_d/v^2\). This proves the exact finite tradeoff
\[
 \boxed{\quad
 D_\star(d)\le c_*(d)+C_d/v^2+\frac{2\kappa_\star(d)}{q(v)}
                  \qquad(d,v>0).
 \quad}                                                               \tag{6}
\]
In particular, if \(s=D_\star(d)-c_*(d)>0\), choose the explicit finite \(v=\sqrt{2C_d/s}\ge1\) (use \(s\le\phi(0)d\)). The same bound in the opposite direction yields
\[
      \kappa_\star(d)\ge
       \frac{\phi(0)s^{3/2}}{8\sqrt{2C_d}}\exp(-C_d/s)>0                  \tag{7}
\]
by \(q(v)\ge\phi(v)/(2v)\). Thus a certified excess would give a numerical net lower through (1), without any separate small-width or copy convergence rate.

For \(0<d\le1/4\), \(c_*(d)=O(d^3)\) and \(C_d=O(d)\). When \(0<\kappa_\star(d)<d e^{-16}\), take \(v=\sqrt{\log(d/\kappa_\star(d))}\) and use again \(q(v)\ge\phi(v)/(2v)\). Boundedness of \(v^3 e^{-v^2/2}\) in (6) gives
\[
 D_\star(d)\le C\left(d^3+\frac{d}{1+\log^+(d/\kappa_\star(d))}\right).   \tag{8}
\]
For larger \(\kappa_\star(d)\) this follows from \(D_\star(d)\le\phi(0)d\). At \(\kappa_\star(d)=0\), use (4) and define the fraction as zero. The finite and asymptotic relations apply separately in the two fixed sorts, with no claimed near-zero estimate for the actual inputs individually.

In particular, touching-shape rank saturation \(a_\star=1\) from §4 forces \(D_\star(d)=o(d)\). Conversely a positive \(\limsup D_\star(d)/d\) in the same original sort would force \(a_\star<1\), hence a positive linear same-index net defect, and a bounded untrimmed witness by (1). Neither premise is established by the pairwise Gaussian marginal ranks.

**Further source conventions.** The [primitive-product argument at fixed depth](primitive-products-at-every-depth.md#4-why-a-primitive-lift-has-deterministic-depth-law) supplies the raw length calculation in §2. [AP25p’s use of the actual normalized copies](why-original-magnitude-cuts-do-not-align.md) supplies the shared sign and radial conventions. The [forward-grid readout companion to BL](finite-readouts-for-original-forward-grid-variation.md) gives a different finite signed certificate for an unweighted sum; no such sum is evaluated here.
