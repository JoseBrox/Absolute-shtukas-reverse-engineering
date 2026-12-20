# An exact quarter–mixed obstruction with a literal fine spectator

On the original two-positive word \(++--\), retain the actual quarter anti-quantile input and its accepted native output law on edge \(12\). Retain also the one-edge fine-spectator comparisons on the pure mixed edge \(13\). These requirements are incompatible with full adjacent quarter–mixed upper domination on a **common scalar score model**. The mixed output need not be independent of the quarter first score: it is enough that a particular mixed upper cut has at least its literal product mass with the actual fine positive score at site 2. Thus changing only the output tie is not the fundamental restriction.

A [later construction](sixteen-letter-full-second-score-panels-with-quarter-exteriors.md) removes the adjacent second-score failure by replacing the quarter first-score input, rather than preserving the old unconditional anti-quantile flag. The limitation proved here applies to the present input rule.

## Which earlier comparison is used

Write \(x_1,x_2\) for the actual positive half-normal scores and \(a_3,a_4\) for the actual negative magnitudes on the specified word. The literal scores are \(Q=(x_1+x_2)/\sqrt2\) and \(M=(x_1-a_3)/\sqrt2\). The adjacent equal-threshold comparison at level \(d>0\), with exact individual scores, forces \(M'>d\) to imply \(Q'>d\) almost surely: the literal upper intersection already has the maximal possible mass \(\Pr(M>d)\).

In the pure mixed edge \(13\), site 2 is a literal fine spectator, not an endpoint. The original [quarter contextual comparison](sixteen-letter-quarter-conditional-comparison.md#an-exact-image-length-inequality-with-the-original-quarter-as-context) allows the genuine spectator cuts and their complements, and the [four-sign-cell version](sixteen-letter-four-sign-cell-comparison.md#image-lengths-on-the-original-arrays) retains the fine slice comparison for the selected sign cell. In a scalar realization, take one row with a unit column on each contextual complement and only the active \(D>d\) column otherwise. The complement columns already fill the row outside the context. The source inequality therefore bounds the auxiliary upper count **inside** that context above by the literal count. Split the two spectator sites into their actual sign cells and the positive site-2 cell at the specified fine threshold, and apply the same comparison on each piece. Their union is the pure mixed sign cell. Exact one-edge \(D\) margins make the total auxiliary and literal counts equal, so every contextual inequality must be equality. This justifies the fine-spectator product count used below in the stated old scalar comparison scope. It would not follow from independence of opposite auxiliary tuples or spectator signs alone.

## A fixed pair of cuts

Take \(x_2\ge100\) and \(d=75\), and set \(m=68\tau\), where \(\tau^2=1-\rho^2\) is the accepted native conditional variance. On this spectator event the literal quarter sum is at least \(100/\sqrt2\). The actual quarter input is the reversed percentile of that sum, read in the native first-score law \(\pi_Q\). We show that its actual input is at most \(-m\) throughout the event.

On the accepted [left exterior allocation](sixteen-letter-four-cell-explicit-tail-seams.md), the quarter selector is one at \(U=-s\) and \(Y\ge s^{-2}\) for \(s\) in the working left tail. Before selection the first-score density is \(\phi\) and the conditional second-score law is \(N(-\rho s,\tau^2)\). Integrate \(s\) over \([m,m+.01]\), and lower-bound its row tail by a standardized Gaussian interval of length \(.01\) starting above \((\rho(m+.01)+m^{-2})/\tau\). This gives
\[
 \pi_Q((-\infty,-m])\ \ge\
 \frac4{100^2}\phi(m+.01)
   \phi\!\left(\frac{\rho(m+.01)+m^{-2}}{\tau}+.01\right)
 >10^{-5}e^{-2313.5}.
\]
Indeed the second density argument is \(<68\rho+.019\), and the sum of the two squared arguments is below \(4627\), using \(\rho^2+\tau^2=1\), \(.636<\rho<.638\) and \(.770<\tau<.772\). The literal quarter sum tail above \(100/\sqrt2\) is at most \(4e^{-2500}\) by Gaussian rotation and restriction to the positive orthant. The left input rank interval is therefore strictly larger than the requisite reversed literal rank interval. In particular \(x_2\ge100\) implies \(U_Q\le-m\).

The protected mixed upper product on that fine cut is bounded below by
\[
 \Pr(M>75)\Pr(x_2\ge100)>e^{-10753}.
\]
For the mixed count use \(a_3\le1\) and \(x_1\) in a length-\(.01\) interval above \(75\sqrt2+1\); for the spectator count use \(x_2\in[100,100.01]\). Their Gaussian exponents are below \(5740\) and \(5002\), and the product of the interval prefactors times \(\Pr(a_3\le1)\) exceeds \(e^{-11}\). On the other hand, the native quarter pair is dominated by four times the unrestricted standard bivariate normal law. Conditioning the first score on the second yields
\[
 \Pr(Q'>75,\ U_Q\le -68\tau)
 \le4 T(75)T(68+75\rho/\tau)
 <4e^{-11197.625},
\]
since \(\rho/\tau>.82\). The adjacent containment would force the larger protected fine-spectator product to be no greater than this smaller native quarter count, a contradiction.

All cuts are fixed and have atomless limiting boundaries. The strict comparison of rank-interval lengths also allows finite anti-quantile ties when passing to refining stages. No tail threshold tending to infinity on one fixed finite carrier is needed.

This rules out keeping these exact fine-spectator comparisons **and** adding full adjacent scalar domination with the accepted native quarter input. It does not rule out a replacement quarter input or a comparison in a different, noncoordinate model. If only coarser spectator data are required, the fine cut comparison is an additional hypothesis and the obstruction is conditional on it. The [proved range of adjacent quarter–mixed upper cuts](sixteen-letter-quarter-mixed-max-tie-upper-cuts.md) remains valid; it does not include the equal-threshold cut used here.

## The corresponding test for noncoordinate subspaces

The same contradiction does not require scalar-valued auxiliary thresholds if the **same rank readings inside the fixed word** are imposed. In that case let \(C\) be the actual fine coordinate cut and \(F\) the actual lower quarter-input cut above; the literal anti-quantile still gives \(C\subseteq F\). Write \(M_d,Q_d\) for the auxiliary upper subspaces, and require the one-row contextual comparison \(r(C+M_d)\le r(C+M_d^{\rm lit})\), the exact individual mixed rank, the exact native quarter joint reading \(r(Q_d\cap F)\), and the saturated adjacent rank \(r(M_d\cap Q_d)=r(M_d)\) (or errors tending to zero). The contextual sum bound and equal mixed ranks give \(r(M_d\cap C)\ge r(M_d^{\rm lit}\cap C)\). Quotienting \(M_d\cap C\) by its intersection with \(Q_d\) gives
\[
  r(M_d\cap C)\le r(Q_d\cap F)+r(M_d)-r(M_d\cap Q_d).
\]
The same strictly separated literal and native tail counts contradict these inequalities. This formulation applies to noncoordinate subspaces **when those contextual ranks and joint readings are actually retained**. It does not assert that every noncommuting filtered comparison has these readings.
