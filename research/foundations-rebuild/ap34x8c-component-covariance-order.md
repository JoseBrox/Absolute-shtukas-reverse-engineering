# Complementary covariance order passes to the individual metric components

Fix the chosen arithmetic determinant and one complex embedding. The normalized response of a relation \(S\) of positive rank \(r\) has the complementary order
\[
  \phi_S(G)+r^{-1}\log\det G
    \quad\text{is nondecreasing in the positive-matrix order}.
\]
This is [AP-007.34x8b, Proposition 4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ffe4bdb6f3618ed575bdd6bba619f6495982f6af/research/foundations-rebuild/print/one-height-for-the-whole-tower.tex#L493-L523). This additional order is not an axiom in the abstract response space of [AP-007.34x8c](print/the-infinite-places-of-the-arithmetic-determinant.tex). Nevertheless, it holds in almost every component of the canonical response law of this arithmetic determinant. The assertion holds simultaneously on any fixed countable admissible subsystem. At a real base embedding the corresponding statement is made at its complexified lifts.

**Moment argument.** Enlarge the fixed countable subsystem to include all powers of its labels, and use the theorem that \(\nu\)-almost every restricted response is extreme there. For one fixed \(S,G\), define \(z(\psi)=\max_{D}\operatorname{tr}(DP)\) over the positive trace-one normalized supporting densities at that metric, with \(P\) a unit rank-one projector. This is a bounded measurable function: the right geodesic derivative is the limit of finite-difference evaluations. No selection of a support as a function of \(\psi\) is necessary. For each extreme \(\psi\), a maximizing support \(D\) gives \(D^{\otimes n}\) as a support on \(S^n\) at \(G^{\otimes n}\), by the all-support product assertion of §9.

Set \(G_n=G^{\otimes n}\) and \(P_n=P^{\otimes n}\). The variation at \(G_n^{1/2}\exp(-tP_n)G_n^{1/2}\) in that component is at least \(t z(\psi)^n\) for \(t>0\). Average at these exact metrics, using the barycenter. The original variation is at most \(t/r^n\), since the comparison matrix is below \(G_n\), \(S^n\) has rank \(r^n\), and the log determinant drops by exactly \(t\), not by the ambient dimension. Thus
\[
               \int z(\psi)^n\,d\nu(\psi)\le r^{-n}\qquad(n\ge1).
\]
Positive mass on \(z>1/r+\epsilon\) would contradict this as \(n\to\infty\). It follows that \(z\le1/r\) almost surely for each test. A countable dense set of \(G,P\) gives one conull set for the indicated subsystem. At those \(G\), every support satisfies \(D\preceq I/r\).

**Extension to all covariances.** At a good base point \(G\), write \(M=G^{-1/2}DG^{-1/2}\). Ordinary support gives, for \(H\ge0\),
\[
 \psi_S(G+H)-\psi_S(G)\ \ge\ -\tfrac1r\operatorname{tr}(G^{-1}H).
\]
For a fixed \(H\) the displayed inequality extends to every \(G>0\) by continuity. Apply it along a partition of the straight positive segment, then pass to the integral of the derivative of \(\log\det\). This gives complementary order at every pair \(G\preceq G+H\); the geodesic derivative, or ordinary directional support, recovers \(D\preceq I/r\) at every \(G\). This avoids trying to infer every support at a nonsmooth point merely as a limit of good-point supports.

**Concrete scope.** Any supporting density has matrix rank at least \(\lceil r\rceil\). For the ordinary full \(m\)-row relation \(r=m\), all densities equal \(I/m\), and the normalized response is \(-\log\det G/m\). If a literal full-column chart \(A\) of an ordinary rank-\(r\) plane is retained among the admissible identities, the component response at that label is exactly
\[
 \frac{\log\det(A^*G^{-1}A)-\log\det(A^*A)}{r}.
\]
The only density there is \(r^{-1}\) times the orthogonal projector onto \(\operatorname{im}(G^{-1/2}A)\). Thus the normalized metric law is trivial at that ordinary chart even if nontrivial at other labels. This concerns the metric variation, not the baseline integral degree or an independent source Hodge or profile law. No allocation of primitive index or map slack to components follows.

The same argument is a face statement on the countable multiplicative-rank system. Complementary order cuts out a closed convex subset of the response simplex by its linear ordered-pair inequalities. If a family with the order is a nontrivial barycentric combination of two responses, its canonical extreme law is the same combination of their laws. The moment argument puts both laws on the order subset, and their barycenters satisfy it. Thus the subset is a closed face, not just a collection stable under taking averages.

Two independent proof passes checked the rank-one tensor test, dense-anchor extension, and ordinary chart normalization. No Lean compilation.
