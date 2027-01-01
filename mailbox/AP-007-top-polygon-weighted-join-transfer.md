# AP-007 · Transport tests for the actual top-polygon pairing

This extends the [one-period contact and joint Rees window note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a8e2d24ce1e0bcc9db31440ce49c433ba8be522/mailbox/AP-007-j22-actual-contact-on-one-period.md) on the physical lattice side. It is a chart-transfer criterion, not a proof of transfer to the project’s independently specified original charts.

## The precise one-sided comparison

In [the source fixed-prime sum](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Main.lean#L96-L125), retain one original finite-pattern $V$ uniform modulo $p^{2N}$, the same supported tests $a_i$, and the same calibrated top polygon $u$. Put $y_i=\zeta_{a_i}(V)$ and let $c_i$ be the lower-period polygon from that proof. The generic lower-period contact is the known number $I_i=\langle y_i,\zeta_{c_i}(V)\rangle$. In this common-row, one-period lower calibration, the local pair is preserved: its generic and reduced products coincide by the named-residue formula of Persistent’s j22. Thus $\beta_v(y_i,\zeta_{c_i}(V))=I_i$. What must transfer is a one-sided lower bound on $\beta_v(y_i,\zeta_u(V))$, not an identification of all local pairings or a new choice of $u$ for every $i$. The original norms, opposite and calibrated rough-prime refunds are separate and must remain the same.

At a fixed physical stage use one common shift of the two integer-rounded, $h$-scaled right filtrations so their jumps lie in $[0,A]$. Form the actual weighted Rees windows $T=R_A(u)$ and $C_i=R_A(c_i)$ over the common floor. For an original left step $S$, write $S_A$ for its actual depth-$A$ ray modulo that floor. Put $e=\ell(T)-\ell(C_i)$ and
\[
  \Delta_S=\ell((T+S_A)/S_A)-\ell((C_i+S_A)/S_A).
\]
The two exact intersection-to-image sequences give
\[
 \ell(S_A\cap T)-\ell(S_A\cap C_i)=e-\Delta_S.
\]
There is no distributivity of intersection over the weighted join here. Quotient does preserve joins. In particular
\[
 \Delta_S\le \ell\big(T/(T\cap(C_i+S_A))\big).
\]
If $\pi^bT\subset C_i+S_A$, the right side is at most $b$ times the ambient length-rank. This is a sufficient one-sided certificate using the actual joint window; it does not demand that both sides be isomorphic or that the left meet be transported.

In the signed pairing, integrate the formula with the actual left cuts and subtract the full-row baseline at nonpositive thresholds, as in the [source signed filtration pairing](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Filtration/FiltrationPairing.lean#L39-L79). For equal right traces, this is simply the signed comparison of projected lengths, with no full-row term. For unequal traces one can first subtract the difference of the mean heights: if the ambient rank is $r$, the centered stage integrand is $(1-\rho(S)/r)e-\Delta_S$. This expression vanishes at both constant extremes $S=0,W$, and the removed term is $(e/r)\operatorname{mean}(y_i)$. Divide by $h$ with unscaled left, then pass to the outer limit, after the inner tower limit at each stage. The centered source limits give $e/h\to0$, not $e=0$ at every rounded stage. With equal traces and uniformly bounded left jump ranges, $b=o(h)$ on the actual left steps suffices. For arbitrary representatives the signed integral (or a proved tail estimate) is necessary; bounded digit weights by themselves are not uniform bounds on physical jump widths. On the literal count-profile roster the scalar polygon identity is exact, so there is no automatic positive slack to spend.

## A bounded-slope predecessor can suffice

For each lower period, orbit-carry its bounded-slope polygon to the top period, giving $w_i$ on the same variable. By construction $u-w_i$ is again a nonnegative decreasing profile on that period. The source addition and j22 common-period products make their two points a preserved pair. The source pairing’s one-sided addition inequality therefore gives
\[
 \beta_v(y_i,\zeta_u(V))\ge \beta_v(y_i,\zeta_{w_i}(V)),
\]
using zero generic product of $y_i$ with the added top-period profile (disjoint supports in the common full-norm envelope). Thus the comparison need only identify the right pairing of the bounded-slope predecessor with the lower period, rather than compare all of $u$ directly. These are proof intermediates; they do not replace the single calibrated top witness. The same source already accomplishes the predecessor comparison with its digit moves. The obstruction for a new chart is transporting its actual physical congruences, not proving generic equality (the generic lower and top products can already differ on the same $V$).

For a quantitative test, let $X,Z$ denote the two $h$-scaled right stage filtrations, rounded into the same integer window by a common shift. Let $E_X,E_Z$ be their actual de-shifted Rees lattices, and let $D(k)$ be the lattice distance (join length minus meet length) between $E_X$ and $\pi^k E_Z$. Use a common floor/reference for each distance. For integer $|k|\le A$, set
\[
 \mathcal E=\sum_{k=-A}^{A}\big(D(k)-r|k|\big).
\]
This is the limit of the squared metric distance of the two inner Rees tower flags. Indeed at each central integer level their lattice-distance term at relative offset $k$ is $D(k)/N$ in the depth-$N$ tower; the boundary discrepancies vanish at fixed $A,k$ as $N\to\infty$. The two flags admit a joint two-flag jump distribution, with integer jump difference $\delta$ and $|\delta|\le A$ because both flags lie between the adic flag and its shift by $A$. The integrated offset distance is then the expectation of $|\delta+k|$, counted with mass $r$. Use the exact integer identity
\[
 \sum_{k=-A}^{A}(|\delta+k|-|k|)=\delta^2.
\]
Individual summands in $\mathcal E$ need not be nonnegative if the stage means differ. The exact sum is nonnegative. By the source [four-point/defect control](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Filtration/BusemannPairing.lean#L101-L137), after taking the inner limit the change of right pairing against a fixed left test is at most $\|y_i\|\sqrt{\mathcal E}/h$ in outer units. On the equal-norm predecessor points, vanishing outer normalized error is equivalent to equality of their right pairing classes: the norm bound in one direction is as above, and equality of all right probes gives zero Busemann defect on taking the probe to be the first right point. The squared Rees metric is bounded by twice that defect before taking the limit. No uniform bound on $A/h$ is needed for this exact all-offset criterion with the nested limits. By contrast, replacing all offsets by only $D(0)$ needs width control or uniform integrability of the actual squared jumps; bounded $L^2$ norm alone is insufficient.

## Why individual contact tests do not suffice

Here is a symbolic raw DVR counterexample, not an instance of the source’s digit actors. Let $M=\mathcal O^4$ have basis $s_1,s_2,e_1,e_2$, let $S=\langle s_1,s_2\rangle$, and let $Q=M/S$. For integer $H>0$ compare two primitive nested pairs:
\[
\begin{array}{ll}
 U_2=\langle s_1+\pi^He_1\rangle,&
 U_1=\langle U_2,e_1,s_2+\pi^He_2\rangle,\\
 U'_2=\langle s_1+\pi^He_2\rangle,&
 U'_1=\langle U'_2,e_1,s_2\rangle .
\end{array}
\]
Assign jumps $H,0,-H$ on their successive layers; both total traces are zero. At every depth $d$, the individual left meet lengths agree: $\min(d,H)$ on the upper ray and $d+\min(d,H)$ on the lower ray. In both cases the image of the lower ray in $Q$ is $\langle e_1,\pi^He_2\rangle$, and the two upper images each lie in one $\pi^H$ direction. Their named ray reductions also eventually agree at every fixed depth as $H\to\infty$.

Yet in the depth-$2H$ weighted window the projected joins are respectively $\langle\pi^He_1\rangle$ and $\langle\pi^He_1,\pi^He_2\rangle$, of lengths $H$ and $2H$. Each full weighted window has length $4H$, so the left meets have lengths $3H$ and $2H$. Subtract the baseline $2H$ on $S$ and $4H$ on $M$. The signed left test $2\,1_S-1_M$ therefore gives $2H$ versus zero, i.e. $2$ versus zero after division by $H$ in raw length-rank units. This is precisely an order-$H$ discrepancy invisible to the listed separate tests. It does not assert that every additional integral saturation output is unchanged, and it does not contradict the pinned source theorem on its own actor.

The two-flag offset identity was independently checked in 37,566 central slices and 870 complete finite-tower sums over ordinary DVR examples, without treating those fixtures as a verification of the limiting argument. No Lean replay is asserted. The joint quotient and offset tests identify a concrete certificate to check on a proposed original chart. They do not prove that the chart supplies it.
