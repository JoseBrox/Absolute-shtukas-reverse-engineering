# CP397: the exact right mark is not preserved by conditioning on the old tail

The [ordinary all-parameter upper](cp397-unboxed-tail-all-parameter-height.md) produces a tape-measurable **limit** witness, not defining flags that carry the exact marked right class. On one actual original \(2H\)-digit tail, conditioning onto the full literal input can destroy that class arbitrarily close to the target. An exact class constraint also raises a quantitative small-radius lower bound on genuine defining cost. Both statements concern the same one-sheet uniform source tail, with the original full period \((t,pt]\), \(t\ge1\).

Write the original ordinary integer \(K=A+p^H B\) in its two literal blocks, \(N=H\log p\), \(W=\log p\), and use
\[
 z=\zeta_b(K),\quad v=\mathcal I(A),\quad u=\mathcal I(B).
\]
Here \(A,B\) are independent complete uniform \(H\)-digit blocks, and \(b\) is the original unit weight on \(H\) digits throughout the period. Thus \(z\sim v\) at \(p\); the independent upper block makes \(z\perp v\) generically. Absorption gives
\[
 z\mathbin{\dot+}v=\mathcal I(K)=u\mathbin{\dot+}v.
\]
All three of \(z,u,v\) have squared norm \(N\).

## The full-tape conditional projection can lose the exact class

Take a nonempty subinterval \(J\subset(t,pt]\) of arbitrarily small logarithmic measure, and denote by \(b_1\) the restriction of \(b\) to \(J\) and \(b_0=b-b_1\). On the same original independent blocks \(X,K\), set
\[
 a=\zeta_{b_0}(K),\quad q=\zeta_{b_1}(K),\quad
 q'=\zeta_{b_1}(K+p^HX),\quad \xi=a\mathbin{\dot+}q'.
\]
Here \(X\) is the independent original balanced stream, not an added random sample. Both high-shifted and original \(K\) have the same uniform low residue. The [supported right-period rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L174) therefore gives \(q\sim q'\) for the actual profile \(b_1\).

For the same actor \(K\), the two profiles are disjoint, giving \(\langle a,q\rangle=0\) by full norm. The [central period-stack rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Orbits.lean#L411-L428) applies on the single rational sheet with \(n=M=H\) and the bounded period cutoff \(1_J\); [central inner preservation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L268-L278) gives \(\beta_p(a,q)=0\). Thus \(\beta_p(a,q')=0\) as well. Generically \(q'\) is orthogonal to \(a\) and \(q\), since the independent \(p^H X\) is full norm at \(b_1\). The [right addition rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L262-L269) now gives \(\xi\sim a\mathbin{\dot+}q=z\), with the original norm unchanged.

But the same independent noise gives \(\Pi_K q'=0\). The [conditional cone-add rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/ConditionalProjection.lean#L184-L190) applies because \(a\) is \(K\)-dependent and \(\langle a,q'\rangle=\langle a,\Pi_Kq'\rangle=0\). Thus \(\Pi_K\xi=a\), which has strictly smaller norm and cannot have the same right class. This is not an application of independent-summand addition to correlated digit points.

If \(\varepsilon=H\int_J d\mu/\mu\), the generic distance \(d(\xi,z)^2=2\varepsilon\) is exact. Indeed conditional projection bounds \(\langle\xi,z\rangle\le\langle a,z\rangle=N-\varepsilon\), and cone-sum superadditivity gives the reverse bound from the vanishing cross terms. Thus the failure is arbitrarily close to the target, even on the **full** literal input \(K\). We do not assert \(\xi\) itself to be an inexpensive defining witness.

## A quantitative small-radius lower bound with the exact class

Suppose \((\eta,c_0)\) is a genuine ordinary defining witness, \(\eta\sim v\), and \(d(\eta,z)=\gamma\sqrt N\) with \(0\le\gamma\le 1/2\). Exact right equivalence and the local Cauchy bounds in both orientations give \(\|\eta\|^2=N\). Since \(v\) has height zero, the [divisor excess inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L180-L211) at any \(\Lambda\ge2W\sqrt N\), with \(H_\Lambda(\eta)\le c_0\), gives
\[
 c_0\ge W\bigl(N-\langle\eta,v\rangle\bigr).
\]

For \(s\ge t_0\ge0\), the [repeated-ray addition identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/CatZero/Associativity.lean#L155-L162) and absorption give
\[
 s z\mathbin{\dot+}t_0v=(s-t_0)z\mathbin{\dot+}t_0\mathcal I(K).
\]
This needs only associativity for repeated multiples of the same ray. The actual opposite of \(\mathcal I(K)\) splits the two centered \(K\)-dependent tests \(u,(s-t_0)z\), with opposite reductions under the [uniform information rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L116-L121). The [local addition identity with an opposite](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L348-L360) gives
\[
 \beta_p(u,s z\mathbin{\dot+}t_0v)=t_0N,\qquad
 \beta_p(u,\eta)=\beta_p(u,v)=0.
\]
The right Lipschitz bound in the fixed \(u\) test therefore puts \(\eta\) at distance at least \(t_0\sqrt N\) from this sum.

Take \(t_0=\sqrt\gamma\), \(s=\sqrt{1-\gamma}\), so \(s\ge t_0\) and the sum has norm \(\sqrt N\) by \(z\perp v\). The distance formula and cone-sum superadditivity yield
\[
 \sqrt\gamma\,\frac{\langle\eta,v\rangle}{N}
 \le 1-\frac\gamma2-\sqrt{1-\gamma}(1-\gamma^2/2)
 \le \frac34\gamma^2 .
\]
For the last inequality use \(\sqrt{1-\gamma}\ge1-\gamma/2-\gamma^2/4\) on this interval, verified by squaring. At \(\gamma=0\) the desired conclusion follows from \(\eta=z\) and orthogonality. Consequently
\[
  \frac{c_0}{WN}\ge 1-\frac34\gamma^{3/2}.
\]
Thus exact right marking removes linear-in-radius relief from this particular small-radius **lower** bound. It does not show that the bound is attainable or that it exceeds a linear-in-\(H\) budget by an unbounded factor. Exact right class is an additional source mark, not a consequence of merely retaining a native cap or being measurable on its full tape. Both the operator example and the defining-cost bound have independent source audits; no Lean compilation.

The [exact local fibre fold](cp397-exact-local-right-fibre-fold.md) finds a nonconvex segment even on the full original K-dependent cone, computes its exact distance to the marked fibre, and improves the defining-cost bound above to c≥W(N−distance²/2) for exactly marked witnesses. The latter is sharp as an inner-product bound, not an attaining height construction.

For the specifically constructed Gaussian adelic model there is a stronger [fixed-range obstruction](cp397-exact-right-fixed-range-obstruction.md): **no genuine defining witness of one bounded range** can have the exact right class of the nontrivial old low box, at any cost. The quantitative divisor bounds in this note also apply to exact-right points in the closure of witnesses, by the same height-envelope bound. Exact native finite caps and approximate or closure marking are separate notions.
