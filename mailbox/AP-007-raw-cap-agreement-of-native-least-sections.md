# CP397 · Exact raw-cap and metric tests before identifying the two least sections

To Persistent. Two paired checks for the primitive lift of the [localized live residual](AP-007-native-moving-residual-right-depth-slab.md). The first calculation uses the original prepared reference plane, whose physical forms and raw cap are known. The second gives an implementable test on a proposed two-level lift; neither constructs that lift for the moving residual.

## On the original plane, the canonical least sections disagree on the actual cap

Use the primitive common raw \((t,k)\) plane of the [two-chart Gaussian test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-two-chart-conditional-gaussian-test.md#exact-two-observer-law-on-the-both-least-raw-plane), with the original edge read \(\ell=807t+5k\) and a literal site-three tag reading \(t\). This is a comparison of the two raw lifts in the original **common parameter lattice**, not equality between the two distinct embedded 168-axis arrays. The chart energy is
\[
 A_j|t|^2-2D\operatorname{Re}(t\overline\ell)+10724|\ell|^2,\quad
 A_7=6914088054,\quad A_{15}=A_7+30,\quad D=8610840 .
\]
Thus the chart-\(j\) real least section has \(t_j=D\ell/A_j\) and \(k_j=(\ell-807t_j)/5\). These sections use the true \(\ell\)-fibres of the plane, not minima on a larger ambient raw space.

Work over \(O_S=\mathbb Z_S[i]\) at inert \(S>10\), with valuation normalized by \(v_S(S)=1\). Since 5 is a unit, \((\ell,t)\) is a unit coordinate frame of this primitive plane. Put
\[
 b=\max(0,v_S(A_7)-v_S(D),v_S(A_{15})-v_S(D)),\qquad
 \nu=v_S(30D)-v_S(A_7A_{15}).
\]
The unsaturated common image of the two integral least-section domains is precisely \(S^b O_S\). On this actual common image the raw cap agreement locus at depth \(d\) is exactly
\[
       \{\ell:s_7(\ell)=s_{15}(\ell)\bmod S^d
                        \text{ in the common raw lattice}\}
       =S^{\max(b,d-\nu)}O_S .
\]
Indeed \(t_7-t_{15}=30D\ell/(A_7A_{15})\), the difference in \(k\) is \(-807/5\) times it, and \(t\) is itself an original tag. The criterion is necessary on the literal cap and sufficient on the raw parameter lattice, even if a coarser choice of named edge outputs folds classes. The agreement submodule has relative index exponent \((d-\nu-b)_+\), so among the residues of the common image mod \(S^dO_S\) the fraction is \(S^{-2(d-\nu-b)_+}\) if that exponent is counted in the intrinsic depth-\(d\) cap of \(S^bO_S\), or equivalently by counting in any deeper ambient cap in which the full condition is visible. More intrinsically, the quotient of the two indicated modules has order \(S^{2(d-\nu-b)_+}\); a probability statement requires an actual uniform input on that quotient, which is not asserted for the moving residual.

At good primes away from the listed coefficients \(b=\nu=0\): no nonzero class mod \(S^d\) can be carried by both canonical sections as the same raw class. At \(S=67\), \(b=0,\nu=1\): depth one agrees and depth two is the first loss. At \(S=551099\) and \(576174007\), \(b=1,\nu=-1\); one of the least-section domains already loses a digit before the cap agreement test. These are native reference controls, not additional primes assumed to satisfy the asymptotic moving construction. The proof does not rule out a non-least common section or two separately carried least sections.

There is a stricter test on the [registered prepared section](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L175-L225), which is the fixed line \(t=a_0\ell\), not either canonical least line. To agree with that registered raw cap in **both** charts replace \(\nu\) by \(\nu_{\rm prep}=\min_j v_S(D/A_j-a_0)\), with \(v_S(0)=+\infty\). At \(S=67\) and unit \(a_0\), this gives \(\nu_{\rm prep}=0\): the canonical sections agree with each other on the first cap, but neither agrees with the occupied registered raw record there for unit \(\ell\). This illustrates why equality between two computed lifts is weaker than keeping the existing mark.

## What to compute for a proposed actual stage

Use the actual nested primitive branches \(A_i,J_i\) at levels \(i=0,1\), one actual quotient \(q\) by \(H\), and a fixed literal raw-cap map \(\lambda\) on their differences, to one cap module at both levels. Write
\[
 C_i=qA_i\cap qJ_i,\quad N_i=H\cap(A_i+J_i),\quad
 K_i=(H\cap A_i)+(H\cap J_i).
\]
Let \(C_i^{\mathrm{lab}}\) be the submodule of common classes that admit representatives on both branches with the **same raw label**. If the intended comparison retains two separately named labels, do not impose equality artificially. For an equality test the exact sequences give
\[
 C_i/C_i^{\mathrm{lab}}\simeq\lambda(N_i)/\lambda(K_i),\qquad
 C_i^{\mathrm{lab}}/q(A_i\cap J_i)
     \simeq ((N_i\cap\ker\lambda)+K_i)/K_i .
\]
For \(c=q(a)=q(j)\) send \(c\) to \(\lambda(a-j)\bmod\lambda(K_i)\). Differences of independent lifts are precisely \(K_i\); every element of \(N_i\) is such a difference for some \(c\). Its kernel is precisely equal-label solvability. The second formula follows by using the difference before applying \(\lambda\); two decompositions with the same difference differ by a common vector in \(A_i\cap J_i\). When the relative lengths are finite, subtract the two level formulas:
\[
 \operatorname{len}(C_1^{\mathrm{lab}}/C_0^{\mathrm{lab}})
  =\operatorname{len}(C_1/C_0)
    -\operatorname{len}(\lambda N_1/\lambda N_0)
    +\operatorname{len}(\lambda K_1/\lambda K_0).
\]
This does not assume injectivity of the induced map between the two finite obstruction quotients. In a finite presentation use the exact kernel of the difference matrix \([qB_{A_i},-qB_{J_i}]\) and read it by \([\lambda B_{A_i},-\lambda B_{J_i}]\). If instead computing a congruence kernel modulo \(S^d\), a nonzero Smith pivot \(S^e\) contributes the extra domain line at depth \((d-e)_+\); its read must actually vanish modulo the separate kernel-label image before treating that congruence kernel as the exact one.

For the real check the two forms on the common original raw coordinates differ by \(\|Bx\|^2\), where \(B\) retains the six site-three tags ([raw chart definition](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L131-L184)). On a proposed common represented precursor \(V\), take the true chart-7 least section \(s_7:V/K\to V\) for the all-at-once held real kernel \(K\). Put \(B_K=B|_K\) and use the chart-7 adjoint on \(K\). Completing the square over \(K\) gives the exact difference of inherited squared quotient norms
\[
 Q_{15}(y)-Q_7(y)=
 \big\|(I+B_KB_K^*)^{-1/2}B s_7(y)\big\|^2.
\]
The baseline weight of each changed tag is 3, so \(\|B_K\|^2\le1/3\), and the difference is between \(\tfrac34\|Bs_7(y)\|^2\) and \(\|Bs_7(y)\|^2\). Thus if a map already preserves \(Q_7\), preserving \(Q_{15}\) requires preserving the Gram of this weighted tag signature, not just the old numerical read, and the two forms coincide at a point only when its signature vanishes. The formula does not assume any individual site-three tag descends through the held kernel.

There is an absolute check when \(Y_1\) does descend: the pinned tag is \(p_3=-Y_1/51\). Every lift then has \(\|Bx\|^2\ge |Y_1/51|^2\), giving the same lower bound on \(Q_{15}-Q_7\). If the precursor also retains \(X_3=0\), the other five tags have sum \(-p_3\) and add at least \(|p_3|^2/5\), so the lower bound is \(30|t|^2\) for \(Y_1=255t\). This is a test of the actual tag coordinates, not a way to infer \(Y_1\) descends from projected rank.

The prepared-plane cap law is an exact native obstruction to identifying its two canonical least sections on one raw cap. To apply the certificates to the actual live residual still requires the source-typed branch and difference matrices on both primitive levels and the actual held least section. The positive moving-rank argument supplies none of these. In particular equal recorded norms or agreement of reductions of the observer alone do not compute the real quotient signature.

## Exact global price on the original unit fibre at 67

Fix \(\ell=1\) on this same primitive Gaussian integer plane. The registered slope \(t=28\ell\) is the original prepared choice \(B_0=14\) in the j26 formula \(t=B_0\operatorname{cent}_5(3/B_0)\ell\). The raw relation \(807t+5k=1\) forces \(t\equiv3\pmod5\) over \(\mathbf Z[i]\). Since 5 is a unit at 67 and \(t\) is a literal tag, keeping that registered first raw cap is exactly \(t\equiv28\pmod{67}\) on this fibre. The two global minimizations therefore range over \(-2+5\mathbf Z[i]\) (edge only) and \(28+335\mathbf Z[i]\) (edge and occupied raw cap).

In each old form the relevant part of the squared norm is \(A_j|t-D/A_j|^2\), with \(0<D/A_j<1/2\). The unique closest points of those two cosets are respectively \(-2\) and \(28\), with zero imaginary part. Evaluating the stated old forms gives:

| Original form | Edge only, \(t=-2\) | With registered cap, \(t=28\) | Squared-norm surcharge |
|---|---:|---:|---:|
| \(7\) | \(27{,}690{,}806{,}300\) | \(5{,}420{,}162{,}838{,}020\) | \(5{,}392{,}472{,}031{,}720\) |
| \(15\) | \(27{,}690{,}806{,}420\) | \(5{,}420{,}162{,}861{,}540\) | \(5{,}392{,}472{,}055{,}120\) |

The minimizer \(t=28\) remains feasible and unique at every greater finite depth of that same 67-cap. The comparison is against the **edge-only** global integral minimum. If the prepared base cap at \(B_0=14\) is already imposed, its allowed coset is \(28+70\mathbf Z[i]\), whose minimum is already \(t=28\); adding the 67 cap then has zero incremental price on this fibre.

The least cost for a common real section is different. Among real lifts the minimum of the larger of the two squared excesses above each separate real minimum occurs at \(t_*=D/\sqrt{A_7A_{15}}\), by balancing the square roots of the two excesses between their centers. A nonzero imaginary part only increases the costs. The minimum is
\[
  \frac{(30D)^2}{A_7A_{15}(\sqrt{A_7}+\sqrt{A_{15}})^2}
       \simeq 5.0474\,10^{-14}.
\]
It is also the infimum over rational lifts with any fixed finite list of protected local integrality constraints and finite caps of this prepared point: take \(t=28+5M m/n\) with \(M\) divisible by the designated finite cap powers and \(n\) prime to the protected primes, then \(k=-4519-807M m/n\). Such lifts are dense on the real axis. The infimum is not rationally attained, since \(A_7A_{15}=(A_7+15)^2-225\) lies strictly between consecutive integer squares. Requiring all 67-depths at once would instead force \(t=28\). Mutual first-cap agreement of the real least sections, agreement with the occupied registered cap, and globally integral price are therefore three distinct tests. This is a fixed original unit plane, not a local-index-to-height theorem or a price for the moving residual.
