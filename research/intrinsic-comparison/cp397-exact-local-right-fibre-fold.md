# CP397: exact local folds in the right class on the same tape

The [marked-tail conditioning test](cp397-marked-tail-conditioning-and-cost.md) allowed an independent old high block to show failure of conditional marking. Here the exact right fibre is nonconvex in every neighborhood of the target **even inside the same full \(K\)-dependent cone**, with no added observable. There is an exact distance formula along the counterexample segment and a uniform lower bound on local retractions. These are geometric source statements, not bounds on the cost of constructing exact marked flags.

Use the original ordinary \(K=A+p^HB\), where \(A,B\) are the literal independent \(H\)-digit blocks, and identify all points with their actual data on that sample. Put \(v=\mathcal I(A)\), \(z=\zeta_b(K)\), and \(N=H\log p\). Work at the tested prime on the single rational sheet, with the original full period \((t,pt]\), \(t\ge1\). Choose a nonempty measurable interval \(J\) within this period and restrict \(b\) to \(J\) across its \(H\) digits, writing \(b=b_0+b_1\) and \(\varepsilon=\|b_1\|^2=H\int_J d\mu/\mu>0\). Put
\[
 a=\zeta_{b_0}(K),\quad a'=\zeta_{b_0}(A),\quad
 q=\zeta_{b_1}(K),\quad e=\zeta_{b_1}(A),\quad u=\zeta_{b_1}(B).
\]
The right fibre is \(\mathcal F=\{r:r\sim v\}\) at this prime.

## Two exact marked endpoints and their ordinary path

The actual joint variable \((B,A)\) has full generic norm for equal profiles, by independence and the uniform digit rules. The nonsingular transform \((B,A)\mapsto(K,A)\) with determinant \(p^H\ne0\) preserves the full **generic** norm, by the [equal-profile linear rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L164-L168). Consequently the generic full-profile formulas identify the segment between \(z=a\mathbin{\dot+}q\) and \(\xi=a\mathbin{\dot+}e\) in the two coordinates \((K,A)\). In particular
\[
 m_\theta=(1-\theta)z\mathbin{\dot+}\theta\xi
          =a\mathbin{\dot+}\bigl((1-\theta)q\mathbin{\dot+}\theta e\bigr),
 \quad d(z,\xi)^2=2\varepsilon,\quad
 \|m_\theta\|^2=N-2\theta(1-\theta)\varepsilon .
\]
These equalities use the actual [profile inner product and sum rules](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L69-L77), not a claim that \((K,A)\) has independent joint \(p\)-residues. All these points are determined by \(K\).

The supported right-period rule gives \(a\sim a'\) and \(q\sim e\). The [central-profile rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Orbits.lean#L411-L428) applies to \(b_0,b_1\) on this whole one-sheet period. It gives preserved inner product for the complementary profiles of \(K\), so \(\beta_p(a,q)=0=\langle a,q\rangle\). Since \(q\sim e\) and also \(\langle a,e\rangle=0\) by the full generic joint-profile calculation, the original right cone-add law shows \(\xi\sim z\sim v\). These are two exact marked endpoints.

## Exact distance from the segment to the fibre

Write \(\overline x\) for the actual reduction of \(x\) at \(p\). It preserves norms and does not increase distance. If \(r\sim v\), the two right-equivalence tests imply equality of norms and \(\beta_p(r,v)=N\). The [upper reduction sandwich](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L284-L306) then implies \(\overline r=\overline v\) by Cauchy–Schwarz. The same applies to the two partial right pairs, giving \(\overline a=\overline {a'}\) and \(\overline q=\overline e\).

By the exact equal-profile linear symmetry on \((K,A)\) and \((B,A)\), \(q\mathbin{\dot+}e=u\mathbin{\dot+}e\) as generic full points. Here the right-hand \(u,e\) are on independent actual blocks, so their reduction adds as the same independent pieces. Put \(\ell=\min(\theta,1-\theta)\). Then
\[
    \overline {m_\theta}
       =\overline {a'}\mathbin{\dot+}
          \bigl((1-\ell)\overline e\mathbin{\dot+}\ell\overline u\bigr).
\]
To see this without treating all reductions as linear, for \(\theta\le1/2\) group the generic flat sum as
\[
    (a\mathbin{\dot+}(1-2\theta)q)\mathbin{\dot+}
       \theta(q\mathbin{\dot+}e).
\]
The first pair is preserved by the complementary central profiles. Its reduced expression is \(\overline {a'}\mathbin{\dot+}(1-2\theta)\overline e\). The inner pairing of this first group with \(q\mathbin{\dot+}e\) is \((1-2\theta)\varepsilon\) both generically and after reduction: in the reduced expression use \(\overline u\mathbin{\dot+}\overline e\), orthogonality of actual independent blocks, and the complementary \(A\)-profiles. The second addition is therefore a preserved addition as well. For \(\theta\ge1/2\) start instead with \(a\mathbin{\dot+}(2\theta-1)e\); the same reasoning gives the expression with \(\ell=1-\theta\). The reduction statements here use the [central preserved-inner property](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L268-L278) on the literal source period, including the independent \(B\)-block when testing the complementary \(A\)-profiles.

Thus \(\langle\overline {m_\theta},\overline v\rangle=N-\ell\varepsilon\). With the displayed generic norm, for every \(r\in\mathcal F\) one has
\[
 d(m_\theta,r)\ \ge\ d(\overline {m_\theta},\overline v)
                    =\sqrt{2\varepsilon}\,\ell .
\]
The nearer actual endpoint \(z\) or \(\xi\) attains this bound. This proves an exact distance to the whole right fibre, not just its intersection with the \(K\)-dependent subcone.

In particular the midpoint lies at distance \(\sqrt{\varepsilon/2}\) from \(\mathcal F\), while the endpoints can be chosen arbitrarily close to \(z\). If a local \(L\)-Lipschitz retraction fixes all exactly marked points near \(z\) and maps the segment into \(\mathcal F\), the CAT(0) midpoint inequality applied to the two fixed endpoints gives
\[
  \frac{\varepsilon}{2}
    \le d(R(m_{1/2}),m_{1/2})^2
    \le (L^2-1)\frac{\varepsilon}{2}.
\]
Thus \(L\ge\sqrt2\) in every such neighborhood. This rules out a nonexpansive local mark-fixing repair even on the original full tape; it does not rule out more costly, nonlocal or separately constructed marked sequences.

## The exact switches in this two-route family

More generally replace \(b_1\) by \(f b\) for a measurable \(0\le f\le1\) carried through the original digits on its period, and \(b_0\) by \((1-f)b\). For the two-route cone point the full generic two-coordinate metric gives squared norm \(H\int[(1-f)^2+f^2]\,d\mu/\mu\). Equality to \(N\) forces \(f\) to be an indicator almost everywhere. Conversely every such indicator gives an exact marked point by the same central-profile proof. Their squared distance is \(2H\int_{J\triangle J'}d\mu/\mu\). In particular this exact two-route family has no nonconstant rectifiable paths: on any fine partition the measure of the endpoint symmetric difference is bounded by the sum of the step squared distances divided by \(2H\), tending to zero as the maximum step distance goes to zero at fixed path length. Nested intervals do give continuous paths of Hölder exponent \(1/2\). No analogous nonrectifiability is claimed for the full marked fibre.

## A sharper exact-mark cost constraint

For **any** \(\eta\sim v\), not necessarily on the literal \(K\) tape, \(\|\eta\|^2=N\) and its reduction equals \(\overline v\). The original absorption identity \(z\mathbin{\dot+}v=\mathcal I(K)\) therefore gives
\[
 \langle\eta,z\rangle+\langle\eta,v\rangle
 \ \le\ \langle\eta,\mathcal I(K)\rangle
 \ \le\ \langle\overline v,\overline{\mathcal I(K)}\rangle
 \ =\ N .
\]
The first step is cone-sum superadditivity, the second is nonexpanding norm-preserving reduction, and the last uses the actual independent uniform blocks \(A,B\). Hence \(\langle\eta,v\rangle\le d(\eta,z)^2/2\). The binary switches above attain this **inner-product** bound for every distance from \(0\) to \(\sqrt{2N}\), by the generic full-profile formula. Applying the same divisor witness argument as in the marked conditioning note gives the stronger defining-cost lower
\[
             c_0\ge W\bigl(N-d(\eta,z)^2/2\bigr),\qquad W=\log p .
\]
There is no claim of arithmetic cost equality on those hard switches, and the lower does not exclude a linear-in-\(H\) cost.

This is an exact same-tape source operator test, not a defining marked witness or an improved defining cost upper. Independent audits of generic flatness, the local central reductions and the exact segment calculation; no Lean compilation.
