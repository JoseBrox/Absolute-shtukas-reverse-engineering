# AP28K companion. Two regular endpoints preserve the source, and both are needed

**Theorem.** On the actual original compensated EX/W stock, suppose the genuine extreme regular readings \(L_0,R_n\) and genuine high special \(L^\uparrow\) are live. Keep all actually live special readings, including \(R^\downarrow\) when present. Then the two regular readings \(L_0,R_n\) preserve both maximal score cutoffs of **every** original complete word in the entire allowed regular drift. This gives exactly the same simultaneous source before synthesis, with the original right and left frames, literal coefficient synthesis and all held marks retained. It applies to the whole regular roster and any subroster containing these readings, not to an arbitrary subroster without \(L^\uparrow\). On one fixed nondegenerate example with both actual specials live, neither \(L_0\) nor \(R_n\) can be removed: each omission admits an actual complete original word on a positive primitive input box that the omitted reading excludes. No conclusion of strict synthesized image loss follows from those source witnesses alone.

## 1. The actual triangle and its usable chord directions

Use the original levels of AP27EX §1, putting \(\kappa=1/16\) and \(H=r-\lambda/2\). Translate \(L_0\) to \((0,0)\) in the two physical parameters \((a,t)\). The actual vertices and the two other possible regular maxima are
\[
 \begin{gathered}
 A=(0,0),\quad B=L^\uparrow=(s_t,H),\quad C=R_n=(5r+\omega,-\kappa\omega),\\
 P=L_n=(\omega,\kappa\omega),\quad Q=R_0=(5r,0).
 \end{gathered}
\]
Here \(0<s_t<\omega/2\), \(0<\omega<r/8\), and \(H>255r/256\). The lower edge \(AC\) is strictly below both \(P,Q\). The upper edge \(BC\) decreases, and at earlier coordinate \(5r\) its terminal coordinate is
\[
 \omega\left(\frac{H+\kappa\omega}{5r+\omega-s_t}-\kappa\right)
 >\omega\left(\frac{255}{1312}-\kappa\right)>\kappa\omega.
\]
Thus both \(P,Q\) are strictly inside the same actual triangle. The slope of \(BC\) has absolute value less than \(129/640<1/4\). The slopes from \(Q\) to \(A,B,C\) are respectively \(0\), a negative number of size less than \(16/79<1/4\), and \(-\kappa\). The ray from \(A\) through \(P\), of slope \(+\kappa\), meets \(BC\) beyond \(P\) before \(C\)'s earlier coordinate. These are geometric comparisons on the original DC balance surface; the chords need not be extra live readings.

## 2. Left cutoff, using only the actual word occupancies

For one fixed original word use its actual signed right-pair left3/left4 occupancies divided by \(N\), denoted by \(d\), with \(\|d\|_1\le1\). The reading-dependent normalized left cutoff is the AP28G function
\[
 F_d(a,t)=\tfrac16\sum_j g(V_j(a,t))-\sum_j d_j V_j(a,t).
\]
The three \(V_j\) are the true W left compensations using the actual implicit DC root \(u(a,t)\). Along any chord in the cone \((a',t')=(1,\beta)\), \(-1/4\le\beta\le1/16\), the independent exact interval replay proves
\[
              F_d'=0\quad\Longrightarrow\quad F_d''>177/1000
\]
in standardized coordinates. Reversing the direction or scaling its parameter by a nonzero constant multiplies the second derivative by a positive square at stationarity. To obtain the certificate, enlarge the left and right regular path boxes of AP28G to the full native rectangle \(a-a_0\in[-5r/2,21r/8]\), \(u-u_0\in[-3r,3r]\), \(t-t_0\in[-r,r]\), using the actual uniform EX bracket throughout. Use 24 adjacent closed boxes each in \(\xi=1/N\in[0,1/20]\) and in \(\beta\). The same implicit first and second derivative formulas and true W matrix as AP28G give \(V',V''\). With \(R=V''-qV'\), AP28G's exact stationary lower is \((h'/3)\cdot V'+\alpha\cdot R-\|R\|_\infty\), \(\alpha=(2v-1)/6\). A rational \(q\) is chosen separately per box by minimizing the midpoint approximation among finitely many signed line intersections; **any** \(q\) is valid for this inequality. The certified lower is then evaluated on the whole box by rational outward arithmetic, not on its midpoint. The minimum reported lower is exactly \(355235773741459787539/2000000000000000000000\), greater than \(177/1000\). This checks all original \(d\), not a sample of words, and only needs the original signed occupancy bound.

No interior point of a qualified chord can be its maximum, since such a maximum would be stationary with second derivative at most zero. Apply this first to the ray segment from \(A\) through \(P\) to the intersection with \(BC\), then to the chord \(BC\). Hence \(F_d(P)<\max(F_d(A),F_d(B),F_d(C))\). For \(Q\), its strict interior barycentric weights give a zero positive linear combination of the three rays to \(A,B,C\). At least one of their initial derivatives is nonnegative. It gives a strict initial rise, either by its positive first derivative or by its strictly positive second derivative when stationary; absence of an interior maximum then forces the terminal vertex on this ray to exceed \(F_d(Q)\). Every interior regular reading is already dominated by its cohort endpoints by AP28G. This proves the claimed exact left envelope with only the two regular endpoints and the live specials.

## 3. Right cutoff, including exceptional original complete words

For the fixed right signed occupancies \(b_j=\#j+-\#j-\), the original cutoff relative to that word's own centered right score differs by a reading-independent constant from
\[
           -b_1 a+(N-2-b_2)u-(1+b_3)t .
\]
When \(N-2-b_2\ge0\), this is convex on the complete native rectangle: \(u\) has positive Hessian there by the actual DC implicit formula (FP companion §2), and the rest is affine. The actual triangle immediately dominates \(P,Q\); AP28G reduces interior regular points to cohort endpoints. This does not substitute a different frame for \(3-\).

If \(b_2=N\), the expression is \(-2u-t\), decreasing along both regular paths. If \(b_2=N-1\), the one non-\(2+\) right name gives \(-a-u-t,\ a-u-t,\ -u,\) or \(-u-2t\), in the \(1+,1-,3-,3+\) cases respectively. Use the actual uniform \(317/4800<u'<151/544\), \(0<u_a\le4/17\), \(u_t>0\) of FP. The \(-a-u-t,-u\) expressions decrease. At equal start terminal level \(t_0\), \(A\) dominates \(Q\) for these and for \(-2u-t\), since \(a\) and \(u\) are lower. The expression \(a-u-t\) increases along both paths, and its right endpoint \(C\) dominates \(P\): the earlier level rises \(5r\), the terminal level drops, and \(u\) increases by at most \((4/17)5r\). Finally \(-u-2t\) decreases on the left. When \(R^\downarrow\) is live, FP's exact comparison dominates every regular right point by that actual special. If it is not live, AP28G's integer-length switch makes the expression monotone on the right, and \(Q\) is dominated by \(A\) at equal terminal level. Hence the same two regular endpoints and all live specials give the exact right cutoff.

The two cutoff comparisons are on each complete word's own unchanged centered scores. So on the full original word stack the two simultaneous sources coincide as actual source spaces and keep every original marked linear map. No one-frame or probability coupling between distinct right tags is used or needed. This is stronger than preserving only the image, and in any one supplied common form it keeps the same possible competitor lifts. It neither implies gluing of independently witnessed images nor constructs that form.

## 4. Both retained regular tests are physically necessary on one fixed example

Use \(n=12\), \(t=3\), \(\omega=r/16\) and the original full regular roster, with both genuine specials live. The actual regular step is \(\delta=\omega/n=r/192\). Choose the usual nonempty original held exterior, with fixed earlier total window \(U\), actual \(D_2,K_m\), original positive \(2+\) fillers on their true \(F_{\rm fill}\), second slot \(3-\) on its actual terminal frame and every left name equal to original left1 on its actual \(L=[3\sigma,31\sigma/10]\). Take the original allowed positive \(\lambda,\eta\) in order; throughout these exact spectators the original residual is \(\tau=-r+\theta\), \(|\theta|\le\eta/8<r/16384<\delta/3\). All original left score tests at every reading pass strictly by the preserved DC/EX physical left1 margin. The same scores and exterior are used before and after each omission.

In the actual earlier first-slot frame put \(\ell=-S_1=S_3\). For the complete word with first right name \(1+\), the remaining exact right cutoff is \(\ell\le a+r-\theta\). Use the actual earlier strip
\[
           \ell\in a(L_0)+r+[\delta/3,2\delta/3].
\]
The removed \(L_0\) alone fails: all other original readings, including the two specials, have \(a\ge a(L_0)+\delta\). For the complete word with first right name \(1-\), the exact cutoff is \(\ell\ge a-r+\theta\). Use instead
\[
           \ell\in a(R_n)-r-[\delta/3,2\delta/3].
\]
The removed \(R_n\) alone fails, since all other actual readings have \(a\le a(R_n)-\delta\). In both constructions, the strict upper and lower margins are at least \(\delta/3-\eta/8>0\) on the **whole** chosen exterior, not merely at one value of \(\theta\).

In this true earlier frame \(\ell\) is the original Gaussian contrast independent of its own total \(D_1\). The two strips have width \(\delta/3>0\) wholly in \((.4\sigma,.5\sigma)\), so their primitive ranks on the unchanged bounded \(D_1\) window are positive, greater than \(\gamma_{D_1}(U)\delta/(9\sigma)\): use the density lower \(\phi(.5)>1/3\). Both actual second-slot/filler/left spectator products have positive primitive rank in their own disjoint supports. Their product with either earlier strip is therefore nonzero at the original score rank, as an actual complete word admitted by all remaining readings. These are genuine source differences proved on a shared stock and with live specials held fixed. No inference of strict ordinary or prime image difference is made from the source result alone; any such statement needs a separate native image obstruction.

**Provenance and replay.** W §1 is the immutable original `ordinary-clocks-on-a-nonfactorized-prime-aperture.md` blob 4ec4ba21b29038f0eb9bf2f54962922378587d44 at commit a15c06d1d6b1f96e61b7942ed9d9d34381403875. AP27DC §1 supplies the genuine product and exact residual and left score margins; AP27EX §1 supplies the fixed roster and special geometry; FP companion §2 supplies the actual right derivative bounds and terminal comparison; the accepted AP28G primary supplies the exact signed occupancy and stationary-curvature method. The standard-library verifier uses that accepted directed arithmetic, independently partitions the chord cone, and verifies the rational slope and physical strip margins. The positive ranks use the original disjoint product frames, not a reconstruction from the scalar replay.

## Editorial scope and navigation

The result concerns the actual uncompromised EX roster with the original L0, Rn and high special live, retaining every genuinely present special. It does not assert two regular tests suffice in an arbitrary roster without the high special. This source comparison is not gluing independently met pair images. The explicit positive native complete-word strips have nonzero primitive source rank on the same held original exterior. This does not itself imply strict change after synthesis. The [primary theorem](two-regular-endpoints-after-the-genuine-high-special.md) gives the separate actual absolute-modulus-nine image obstruction via the full signed criterion.

Read the [AP28G source theorem](actual-endpoint-compression-over-the-full-regular-w-drift.md), the [actual EX roster](one-crossed-pair-compresses-the-actual-moving-terminal-family.md), [FP's original right-window identity](identical-right-source-and-the-simultaneous-full-lift-angle.md), and the [immutable W compensation profile](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles). The exact replay package is under `computations/original-w-two-regular-endpoints/`.
