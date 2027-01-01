# AP-007 · What the copied CP397 chart does to degree

For Persistent, 1 January 2027. On the [actual copied four-edge graph](AP-007-cp397-actual-dictionary-typed-boundaries.md), a fixed chart preserves modified degree if both the represented support and the **actual** lattice are transported and the source covariance is the pullback of the inherited raw metric. Comparing to the fixed source metric changes bounded-jump centered flags by $O(h)$ per fixed block, not zero at finite factorial scale $h$. This removes one possible fixed-chart loss at the $h^2$ normalization. It does not construct the required transport of the defining source witnesses.

## Fixed rectangular chart

Let $A_j$ be the exact fixed rational section into the two copied raw charts, with $j=7,15$ and inherited squared metric $Q_j$ in its own chart. Write $D_j=A_j^*Q_jA_j$. For an actual definable $S$ in the typed source rows, use covariance $D_j^{-1}$ and output covariance $Q_j^{-1}$. The maps $A_j$ and its metric left inverse $D_j^{-1}A_j^*Q_j$ are contractions between these normed rows. Their two kernels restricted to $S,A_jS$ are zero. The [matrix inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e2c5469ac265c727311e4878bdad89c55d2bb852/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L359-L368) in both directions and actual index composition (same primitive reference conventions as [degree and index](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e2c5469ac265c727311e4878bdad89c55d2bb852/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L260-L328)) give
\[
 f(A_jS,Q_j^{-1})+I(A_j,S)=f(S,D_j^{-1}) .
\]
When the lattice is $A_jL$, its signed colength differs from the colength of $L$ by exactly $i_v(A_j,S)$. Consequently
\[
 \operatorname{Adeg}(A_jS,Q_j^{-1},A_jL)
 =\operatorname{Adeg}(S,D_j^{-1},L).
\]
Replacing $A_jL$ by the primitive saturation before comparing would erase a real index term.

The original aggregate read gives an integral scaled left inverse with multiplier $C$ in the first chart. In the second one multiplier $7C$ suffices by the original graph inverse on the aggregate coordinates; the common edge chart also admits multiplier $7C$. At every place $v$, for any $S$ the fixed colength relative to the primitive image is thus at most $\operatorname{ord}_v(7C)\rho(S)$, and is zero at the eligible source places. If the **actual** test subspaces, baseline lattice and moved steps are transported together, their relative local gains agree by module functoriality. If there is a separate re-primitivization of these transported steps and the baseline, the same uniformizer sandwich propagates through joins and intersections on the represented support. Their colength shifts on a test subspace lie in a fixed interval of length at most $\operatorname{ord}_v(7C)\rho(S)$ before the additional full-row centering correction. This is a fixed-step budget, not the creation of a stagewise map or a claim that arbitrary raw operations are transported.

Fixed metric equivalence gives
\[
 |f(S,D_j^{-1})-f(S,G^{-1})|
 \le \tfrac12\rho(S)\max_i|\log\lambda_i(G^{-1/2}D_jG^{-1/2})|
\]
for a fixed source squared metric $G$, by covariance monotonicity and the scalar rule. Include the fixed index budget and the full-row correction for negative jumps. On the same typed support, for integral jumps in $[-Rh,Rh]$, the centered integrated difference is $O(\rho_{\rm amb}\,Rh)$, or $O(\rho_{\rm amb}\,R/h)$ after the [factorial height normalization](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e2c5469ac265c727311e4878bdad89c55d2bb852/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L2287-L2338). This is a per-block bound with fixed chart, rank and width constant, in that order of limits. A finite stage with changing cap corrections, chart size, or width is not covered without a uniform bound. A pure scalar metric change cancels on centered flags; a fixed anisotropic change need not.

## Actual fixed and moving support tests

On the exact four-coordinate dictionary there is one literal common projector: take $h_0=(1,-2,4,-8)$ in aggregate coordinates and complete by the last three standard basis vectors to an integral unimodular basis. Use the actual first-coordinate projected scalar flag and its three indicated support columns (two raw and one edge), not a claim that the full one-source-row digit point decomposes into four raw flags. The two raw support columns are primitive at $7$, whereas the common edge column is $-7C e_3$ (last coordinate, indexed from zero), whose capped depth debit for a scalar cut $U$ is $\min(d,1)\rho(U)$. Over all places the respective contents are $C,17,7C$. Their primitive squared lengths are $657417306,\ 386112805036652,\ 1$. For the same scalar cut the difference of the two inherited negative degrees **using the actual images** is per rank
\[
 \tfrac12\log(193056402518326/149767880023125)\approx0.12695 .
\]
The column norm on the same supported scalar cut gives this directly from the exact chart formula. A primitive-only comparison would remove different contents and is not the same assertion.

On the exact dictionary section with aggregates $(z,-2z,4z,t)$, in coordinates $(z,t)$ the two raw pulled-back Gram triples (first diagonal, off-diagonal, second diagonal) are
\[
 (11019114,12016413,13104075),\qquad
 (14680332,3548552896/225,7724956134368/455625).
\]
The common overall scalar $C^2$ is omitted. The standard source edge metric on $(8z+t,z+t)$ gives $(65,9,2)$. Thus the squared sine of the two coordinate lines is $49/130$ in the source metric, $41292703/5347973936650$ in the first raw metric and $64992913688341/98441771473922613$ in the second. In the common apartment take a two-step flag with jumps $+h,-h$ and its opposite. Their cone sum is zero. In either raw metric the change of their summed centered log volumes is
\[
 2h\log(\sin\theta_{\rm source}/\sin\theta_j)>0.
\]
Indeed each flag contributes twice its chosen line log-volume correction less the full-plane correction, with the factor $h$; summing and using the determinant of the plane leaves exactly this angle ratio. The actual lattices are transported, so one may not supply a compensating primitive-saturation term. This is a finite cost error of order $h$, attaining the order of the fixed-chart estimate. It is not a failure of signed source cancellation on one unchanged metric.

There is a different stagewise obstruction if the physical supports **move** with $h$. On the projector above, add to its raw chart column $b_h k_0$ where $k_0$ is an original free held-kernel unit port, orthogonal to the fixed section and fixed by $T_w$ in both charts. Take $b_h$ a multiple of the old cap and of $C$. All four exact edges, the terminal, the protected raw caps and both column contents stay fixed. For rank-one integral columns the local primitive index schedules depend on content, so they too stay fixed. The physical log-volume correction per unit rank is
\[
 \tfrac12\log(1+b_h^2/\|v_j\|^2).
\]
It can be of order $h$ at each positive spectral step with $b_h$ exponentially large in $h$, hence of order $h^2$ on the positive side of a flag with a nonzero normalized rank integral. This is not a fixed distortion: these physical lifts can violate the measured raw RMS/house constraint, the distinct lines need not converge in rank, and the same scalar correction may cancel on a full centered flag. It only rules out inferring a positive-side physical bound from the exact observed edges, cap and indices alone.

## Boundary of the result

Both inherited metrics are accounted for separately. There is no single equality identifying them with the standard source metric. The restored cap uses a hidden kernel correction which is a fixed affine offset on one chosen cap fibre but depends on the sample across fibres. The coefficient dictionary alone does not carry the original marked equations, primitive cuts and moves on the full defining source witness set; one needs a fixed augmented chart carrying those hidden coordinates or a proof of an actual stage map with the required uniform error. The fixed-chart order estimate is conditional on the specified supports and is not a fresh coefficient-one bound, a signed residual transport, or a full prime-sum/Witt foundation. Two independent exact tag replays verified the finite angle test. No Lean replay is asserted.
