# Graded calibration and transport of original word metrics

A single graded physical norm can make the graph contribution on the original cyclic array small, **if** a faithful compatible Hilbert realization with a bounded spectral flag and bounded original graph maps is supplied. The remaining signed coefficient blocks still carry their own positive-log inverse cost. Choosing this norm is different from transporting a prescribed norm: the original word metrics can forbid the reweighting, and a determinant bound on a transported sequence need not give a bounded graph operator on completion.

## 1. The original graph and a finite metric choice

Use the [original mixed-\(q\) cyclic array](ordinary-clocks-on-a-nonfactorized-prime-aperture.md), with \(q=(2,3,7,2,3,7)\), right marks \(P_{t_j},R_{t_j},Q_{t_3}\), and left marks \(P_{A_j},Q_{A_j},P_{V_j},R_{V_j}\). The original opposite pair \(S_1,S_3\) gives the primitive direct split \(H=P_t\oplus R_t\) on either physical support. In a finite list of marks, its nested flag splits into the actual \(P_{t_i}\cap R_{t_{i-1}}\) bands and the ends. The other opposite pair \(S_1,S_2\) gives \(H=P_t\oplus Q_t\) wherever it is used. Thus the original graph over \(R_t\) is
\[
 J_t:R_t\longrightarrow Q_t,\qquad J_t r=r+K_t r,\qquad
 K_t:R_t\longrightarrow P_t .
\]
This is the actual earlier contribution, not a reconstruction from scalar marginals. At a positive mark, \(Q_t\cap R_t=0\) by the original \(S_2,S_3\) opposite positive tails, so \(K_t\) is injective on the positive-rank tail.

Assume first that a faithful finite real/integral realization of the indicated marked diagram is supplied, and that the inherited physical metric is still to be chosen. On each support take one Hilbert form on its actual \(P/R\) grades, make the grades orthogonal, and scale their norms by \(L^i\) in increasing grade order. A block \(K_{ij}\), from grade \(j\) to grade \(i<j\), now has numerical matrix \(L^{i-j}K_{ij}\); one \(L\) makes all finitely many graphs small. A common scalar on each physical support can restore the prescribed global determinant without changing graph norm ratios. Domains take the inherited metric, external original source tags remain orthogonal, and disjoint supports use its tensor product. Ordinary objects, the named scores, and the original numerical **coefficient** covariance are unchanged. Physical word norms can change; this is a design choice, not a transport of a norm already prescribed.

The actual older-tail splits can be estimated without making the other opposite frame orthogonal. For \(s<t\), put \(D=P_t\cap R_s\), \(E=P_t\cap Q_s\). In the \(P/R\) grade metric the actual \(R_s=D\oplus R_t\) is orthogonal. Algebraically \(E=J_sD\), and for \(r\in R_t\)
\[
                 J_s^{-1}J_t r=r+T r,\qquad T=\Pi_D K_t|_{R_t},
\]
where \(\Pi_D\) is the original projection in \(P_t=P_s\oplus D\). This follows by the actual projection along \(P_s\). Consequently the true splitter \(Q_s\to E\oplus Q_t\), with inherited norms on its two external branches, factors as
\[
       J_s^{-1},\qquad (d,r)\longmapsto(d-Tr,r),\qquad
                    \operatorname{diag}(J_s|_D,J_t).             \tag{1}
\]
It keeps the earlier spill. If both graph norms are \(\epsilon\)-small, the graph lifts have norm at most \(\sqrt{1+\epsilon^2}\), their inverses are contractive, and the shear and its inverse have norm at most \(1+\epsilon\). This controls the genuine older \(Q\)-splitter and its inverse at that finite stage; it does not identify \(Q\)-interval summands with a second orthogonal spectral frame.

## 2. A fixed spectral gauge under compatible Hilbert data

The following additional input makes the finite design compatible with a refining theory.

* One faithful common Hilbert realization is supplied on each physical support, with bounded self-adjoint grade \(G\in[0,1]\) whose two orthogonal cuts at each actual quantile mass are the original \(P/R\) marks. Refinement embeddings intertwine this functional calculus and the old original graph maps. The normalized grade distribution is the true quantile distribution, or the normalized finite-stage distributions approximate it with cumulative-distribution error \(\Delta_n\to0\). An upper bound by the true strip width, up to \(o(1)\), also gives the weaker strip estimate below.
* The actual \(K_t:R_t\to P_t\) have a common operator bound \(C\) in that starting metric at all tested marks and stages. Boundedness at a single reading or finite stage is not this hypothesis. The physical unit, inherited domains, orthogonal external word tags, and disjoint product convention are fixed. Any original word prices used for the inverse tests are fixed at its genuine tags.

Choose one finite \(\lambda>0\) and on each support use the norm \(\|e^{\lambda(G-\gamma)}x\|\). Use the same \(\lambda,\gamma\) on that support in every compatible refinement. The normalized mean \(\gamma=1/2\) gives the coherent true quantile trace normalization. If finite-stage means merely converge to it, this is asymptotic normalization; imposing different per-stage scalar corrections would not show exact isometric transport. The actual graph space and ordinary maps are unchanged. At quantile mark \(a\), its numerical operator in the reweighted norm is \(K_t^\lambda=A_t K_t B_t\), where
\[
       A_t=e^{\lambda(G-a)}P_t,\qquad B_t=e^{-\lambda(G-a)}R_t.
\]
Both multipliers have norm at most one. For a finite physical dimension \(d_H\), the quantile trace bound gives
\[
\begin{aligned}
 d_H^{-1}\|A_t\|_1
    &\le \int_0^a e^{-\lambda(a-x)}\,dx+2\Delta_n
        \le \lambda^{-1}+2\Delta_n,\\
 d_H^{-1}\|K_t^\lambda\|_1
    &\le C(\lambda^{-1}+2\Delta_n).
\end{aligned}\tag{2}
\]
Here \(\|\cdot\|_1\) is the trace norm; the distribution error follows from the bounded variation, at most two, of the cutoff integrand, uniformly in \(a\). First fix \(\lambda\), then refine. With only strip weights, separate \(P_{a-\delta}\) from the true strip of width \(\delta\); the former term has operator norm \(Ce^{-\lambda\delta}\), and the latter term has rank at most \((\delta+o(1))d_H\) and norm at most \(C\). In particular the normalized conclusion does not require the graph operator norm to go to zero at a dense boundary.

Write \(\Phi(T)=\sum_i\log^+s_i(T)\). The graph \(J_t\) in this metric has \(s_i(J_t)=\sqrt{1+s_i(K_t^\lambda)^2}\), so \(\Phi(J_t)\le\|K_t^\lambda\|_1\); the same estimate holds for restrictions. In (1), the off-diagonal \(T=\Pi_D K_t^\lambda\) has trace norm bounded by the graph term, and the identity shear and its inverse cost at most \(\|T\|_1\) in positive logs. Indeed \(x\mapsto\log^+ x\) is 1-Lipschitz on the nonnegative axis, and the sum of absolute differences of singular values is bounded by the trace norm of the matrix difference. For the latter bound, use Hermitian dilations and compare two Hermitian matrices \(A,B\) to \(B+(A-B)_+\); this common larger matrix and eigenvalue monotonicity bound the sum by the trace of the positive and negative parts of \(A-B\). Dilation doubles both sides. Thus the real old-tail splitter has the same normalized bound as (2), although its two branches need not have been orthogonal in the physical carrier.

## 3. What becomes small: the excess over the signed coefficient blocks

Use the whole original six-row strict map \(F_\theta\) with its inherited domains. To compare it to its signed coefficient blocks, parameterize each actual \(Q_t\) input by its own \(J_t\), taking the real tensor products of these true parametrizations on source tags when both supports carry a graph. Denote the resulting map from the comparison domains by \(M_\theta=F_\theta U_\theta\). Define a **formal coefficient reference** \(F_\theta^0\) by setting just the graph entries to zero in these same comparison coordinates. Its actual orthogonal \(P/R\) grades carry the familiar signed W coefficient squares with all their original \(q_r\) and fixed tag prices. It is not a second actual source list: none of the original labels read their score on that graph-free base.

For the dimensional unit \(m_{\rm phys}=6d_Rd_L\), the trace difference \(\|M_\theta-F_\theta^0\|_1\) is \(O_C(m_{\rm phys}(\lambda^{-1}+\Delta_n))\). Each original tag contributes only the literal graph terms \(K_R^\lambda\otimes I\), \(I\otimes K_L^\lambda\), or \(K_R^\lambda\otimes K_L^\lambda\), with the original fixed scalar coefficients. Use (2), the trace-norm product rule, and the finite number of original tags. The two inverses \(M_\theta^{-1}\), \((F_\theta^0)^{-1}\) have uniform operator bounds in this gauge. For the reference this follows from finitely many nonsingular signed squares. For \(M_\theta\) it follows from the [actual right inverse on the mixed rectangle](one-vertex-lifts-on-the-original-middle-terminal-rectangle.md) and [full tagged left and right inverse](full-six-row-original-endpoint-lifts-on-the-mixed-rectangle.md): all projections there have bounded norm in the \(P/R\)-orthogonal form with bounded \(K_t^\lambda\), and the scalar coefficients stay fixed. These real bounds do not take a unit inverse of a nonunit ordinary block. The map \(U_\theta^{-1}\) is contractive in the induced source norms and \(\Phi(U_\theta)\) has the normalized graph bound from (2).

The inverse difference identity and the trace perturbation bound therefore give
\[
 \left|
 \frac{\Phi(F_\theta^{-1})-\Phi((F_\theta^0)^{-1})}{m_{\rm phys}}
 \right|
         =O_C(\lambda^{-1}+\Delta_n).                            \tag{3}
\]
Composition by \(U_\theta\) adds at most its positive-log sum; composition back by its contraction gives the other inequality. Restricting to the same target subspace \(J\) preserves the trace bound on the difference. Even signed exterior log volume on the same independent target list changes by the same normalized bound: the relevant full inverse maps have singulars uniformly bounded below by the reciprocals of the bounded forward norms, so log is Lipschitz on this common range for their restrictions. The graph parametrization contributes at most \(\Phi(U_\theta)\). The physical signed coarea has the same estimate: each true \(P\oplus R\) is orthogonal, and each true \(P\oplus Q\) inverse coarea is \(\tfrac12\log\det(I+(K_t^\lambda)^*K_t^\lambda)\). These are conditional numerical estimates in one chosen metric, not computations in an independently reweighted metric at each reading or stage.

There is a genuine coefficient-only baseline. At the W center with unit original prices the true \((+++,\text{left }1/4)\) coefficient sector has weight \((2/3)^2\) and left \(q\)'s \(2,7,3\). In the inverse of that signed \(6\times6\) square the exterior norm squared of the first two columns is \(380281/1764>14^2\). Hence normalized coefficient positive logs are at least
\[
             \frac2{27}\log14>\frac12\log(7/5);
\]
the strict inequality is \(14^4 5^{27}>7^{27}\). These are the original unit Euclidean coefficient rows and the actual sector rank; no physical norm is evaluated numerically. Thus (3) makes the **excess over the coefficient reference** small, not the whole strict inverse cost. It does not pay the already priced coefficient term a second time. Nor does it identify the least inverse for the actual score-cut image, where additional original offers are present.

## 4. Transporting an existing metric is a different condition

For an actual terminal \(t>0\), the native \(Q_t\) mark is the graph \(r+\kappa_t r\) over \(R_t\) along \(P_t\). The original \(S_2,S_3\) positive opposite tails give \(Q_t\cap R_t=0\), so \(\kappa_t\) is injective on the positive-rank terminal tail. This is an actual marked graph, not an optional choice of receiving coordinates. At two levels \(s<t\), the old \(Q\) and \(R\) strips \(P_t\cap Q_s\) and \(P_t\cap R_s\) are likewise distinct; passage between them has its literal earlier graph contribution.

A diagonal grade map \(D\) preserves the actual \(Q_t\) subspace while preserving \(P_t,R_t\) if and only if
\[
                  D|_{P_t}\,\kappa_t=\kappa_t\,D|_{R_t}.          \tag{T}
\]
Indeed \(D(r+\kappa_t r)\) has these two displayed components, and membership in the same graph equates them. Strictly rising scalar grades assign different weights to every earlier/later pair crossing this genuine nonzero graph. They cannot satisfy (T). Equivalently a transported metric that already preserves the original marks conjugates the source and target of every such graph map by isometries, so its singular data cannot change. A grade reweighting on a fixed marked diagram can be a new candidate physical metric; it is not thereby an isometric transport of its old numerical metric. Keeping the same coefficient factor and normalizing the global carrier determinant does not change this distinction.

The same gate can be tested using literal original word norms, rather than a proposed diagonal gauge. The original left label 2 on \(L=Q_{A_1}\) is a positive-rank common strict subdomain at every right name and reading. The original tags \((3+,2),(3-,2),(1-,2)\) contain the test pieces
\[
                    P_t\otimes L,\qquad Q_t\otimes L,\qquad
                    R_{t_1}\otimes L.
\]
If two product physical forms preserve the actual induced numerical forms on these tagged pieces, fix a nonzero \(\ell\in L\). Evaluating a right pair on the same left vector shows that all three right forms can change only by the **same** scalar \(g_L(\ell,\ell)/g_L'(\ell,\ell)\); the given price multiplier of each fixed tag cancels. In particular the restrictions on \(R_t\subset R_{t_1}\), \(P_t\), and \(Q_t\) have that common normalization. This pins the singular values of the genuine \(\kappa_t\) and of the literal graph lift \(R_t\to Q_t\). The actual swept \(D/E\) transports between two marks are pinned in the same way using the later plus and earlier minus-3 pieces. Without orthogonality the individual quotient coareas can still depend on cross terms of the ambient form; the graph singular values and signed graph log-volume do not. If the numerical full target form \(G^{-1}\otimes g_R\otimes g_L\) is already fixed at the same coefficient covariance \(G\), evaluation on pure tensors determines \(g_R,g_L\) up to reciprocal scalars. This is much stronger than keeping the symbolic \(G\otimes I\) under a change of metric.

There is an exact finite compatibility test if these right word metrics are prescribed. In the actual nested \(P/R\) decomposition take \(P_T\) from \(3+\) at the latest terminal \(T\), and \(R_{t_1}\) from the fixed \(1-\), both paired with \(L\). Assuming their forms factor with that same left form, these two right restrictions cover all actual interval summands. A right form making this genuine \(P/R\) decomposition orthogonal and realizing both restrictions exists exactly when the restrictions agree on the shared summands and each already splits orthogonally on its own contained summands. Then take the unique orthogonal block sum. Any also-prescribed \(Q_t\) word form must match, in the actual graph coordinates,
\[
              g_{R_t}+\kappa_t^*g_{P_t}\kappa_t .
\]
This is a test of the stipulated tagged data, not a way to derive those data from ranks. Under refinements preserving the prescribed forms and intertwining the original projections, uniqueness also gives restriction to the old form. Further prescribed left or mixed-domain forms still have to be checked.

## 5. What isometric refinement must control

Suppose faithful finite stages are joined by isometric embeddings preserving the original \(P,R,Q\) maps. They intertwine the graph operators by uniqueness of the literal \(P/R\) coordinates; in particular each old nonzero graph norm ratio is fixed. With only two-sided factor \(C\) equivalence of the old and new norms, that ratio can change by at most \(C^2\). Thus progressively shrinking all such ratios would require genuine distortion, not a scalar covolume normalization.

At a fixed \(t\), suppose the transported \(P_t/R_t\) pair is orthogonal. On the transported Hilbert completion, the closure of the actual \(Q_t\) is a closed complement to \(P_t\), with its original bounded graph map on the whole \(R_t\), exactly when
\[
                         \sup_n\|\kappa_{t,n}\|<\infty .
\]
Uniform boundedness extends the compatible maps and gives their graph. Conversely a closed complementary graph over the completed \(R_t\) is defined everywhere and is bounded by the closed graph theorem. This condition is stronger than a normalized positive-log singular-value budget. Existence of an isometric Hilbert union does not itself give bounded continuations of all the original marked graphs.

A finite native-template test illustrates the difference. Use right size \(48000\) with the actual W center masses represented by indices \(32000,36000,40000\). Use standard \(P,Q\) flags and the primitive \(R\)-suffix basis \(r_j=e_j+e_{47999-j}\). At the literal terminal trace, \(d=r_{40000}\), \(k=-e_{7999}\), \(q=e_{40000}=d+k\) are the original prescribed graph relation in this finite template. On that copy put the usual orthogonal metric on the \(P/R\)-adapted basis; keep the same marks. In a new copy enlarge the norm on \(k\) by \(s\) and decrease the norm on the unused earlier direction \(e_{10000}\) by \(s^{-1}\), keeping every other norm. This preserves the carrier determinant and the original ordinary and coefficient maps. The graph norm on \(d\) is now \(s\) and the literal minus-3 component on right output \(e_3\otimes d\) has norm \(\sqrt{1+s^2}\), since it is the actual \(Q\)-projection along \(P\).

Take successive orthogonal sums of these finite marked copies, preserving every old form. At new copy indices \(2^j\) use \(s=2^j\), with the original form at other indices. Normalized ordinary finite-template data and the symbolic coefficient covariance are unchanged. The full strict maps are direct sums over right copies with the same original left companion and induced metrics. Comparing the induced norms on each changed copy costs at most \(2j\log2\) per dimension in the positive-log estimate. The average extra after \(n\) copies is \(O((\log n)^2/n)\), although the graph operator norms grow without bound. The completed right vector with \(2^{-j}d\) in the \(2^j\)-th moved copy lies in \(R_t\), but its forced graph component has squared norm \(1\) in each of infinitely many copies, so no whole \(Q_t\) lift lies over it in the Hilbert completion. This is an exact finite normalized-copy control, **not** a faithful Gaussian refinement. Requiring all copies to be numerical isometries on their original word domains would exclude it; merely preserving the old stage and the averaged finite-rank conventions does not.


There is a useful sufficient finite extension test when an old metric is already fixed. Suppose the old subspace is reduced by every refined actual \(P/R\) projection, including the newly named cuts, and the restrictions are self-adjoint in the old norm. Assume also that there are no old-input to new-output blocks for any tested graph and that the old-to-old restrictions, including those for newly named cuts, already obey the reserved bound. Make the actual new grades orthogonal. Rising weights on the new grades damp the new-to-new lowering blocks; a common upward scaling of the new norms damps the new-input to old-output blocks. The old metric and its old graph bill are unchanged. This is a fixed-tolerance extension test, not a way to erase an old nonzero block.

With fixed determinant the extension needs an additional check. Relative to a normalized reference, scalar grade rates \(\ell_i\) keep the old norm, the determinant, and strictly attenuate every tested nonzero block involving new directions precisely when
\[
  \ell_{\rm old}=0,\qquad
  \sum_{\mathrm{new}\ i}(\dim H_i)\ell_i=0,\qquad
  \ell_{\rm output}<\ell_{\rm input}
             \quad\text{for every such block}.                   \tag{N}
\]
Indeed a gauge of strength \(s\) multiplies that block by \(e^{s(\ell_{\rm output}-\ell_{\rm input})}\). A spare new subblock in the earliest grade that is never a tail input can absorb the compensating downward normalization without increasing an outgoing graph block. Without a spare or a solution of (N), even one fixed old direction and one new tail direction with a nonzero new-to-old block can fail: prescribing their total determinant fixes the sole new scale. These are sufficient hypotheses and exact block-gauge tests, not facts about presently available faithful W refinements.

These tests do not rule out a compatible prescribed metric. They separate choosing a convenient fixed gauge under additional supplied data, transporting an already specified metric, and bounding its actual graph maps on completion. No original word norm is assigned here, and no least actual lift, numerical Gram payment, or loss of the ordinary primitive comparison is inferred.

## 6. Exact replays

The [exact replays](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/original-graded-physical-metric) test the original finite graph splitters, determinant-normalized reweighting, the exact signed coefficient minor, and the independent labelled transport and bounded-volume controls. They do not furnish a faithful Gaussian Hilbert realization or an evaluated prescribed word-metric bound.
