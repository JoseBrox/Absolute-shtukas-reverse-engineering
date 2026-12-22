# The two literal left-aperture graphs

**AP-007.26s.1b.** On the original unequal-aperture left carrier, the two newly exposed physical bands complement the same earlier band but cannot both be cells of one direct-sum refinement. Keeping the two original last-band graphs yields a single integral target frame instead. The raw meet gains an exact aperture-width prime correction when both presentations carry the same prime. This is a calculation of the two strict left images before their use in the right section; it is not the [weighted Gram estimate](unequal-apertures-on-the-cyclic-rectangular-orbit.md).

## 1. The actual aperture switch

Use the [original strict bump range](sharp-score-transport-in-a-three-pair-cycle.md#3-sharp-positive-gain-and-the-fixed-profile), \(0<a<t_2-t_1\), and put \(W=U+a/2\), with \(W>U>V>0\). At the high center \(a/2\), the actual high scores become \(S_1+W,S_2-W,S_3-V,S_1+V\); the low version uses \(U\) in place of \(W\). Thus the [original asymmetric positive domains](exact-prime-rates-for-asymmetric-marked-cuts.md#1-one-shifted-section) are, in each case labelled \(1,2,3,4\),
\[
   (P_U,Q_U,R_V,P'),\qquad (P_W,Q_W,R_V,P'),
\]
where \(P_t=\{S_1\ge-t\},\ Q_t=\{S_2\ge t\},\ R_t=\{S_3\ge t\}\) and \(P'=P_V\). The actual coefficient columns are \(e_1,e_2,w=e_1+e_2,e_1+q e_2\), using nonzero integers \(q_L,q_H\) in the two presentations. In the following, ranks of physical bands are normalized in the unit left row \(M_L\).

Put \(H_U=P_U\cap R_V\) and define
\[
  D=P_W\cap R_U,\qquad E=P_W\cap Q_U,\qquad
  \delta_{\mathrm{ap}}=r(D)=r(E)=a_W-a_U,\qquad
  a_t=\Phi(t/\sigma_L).
\]
Here \(\delta_{\mathrm{ap}}\) is a physical band rank, not a sector weight or capacity in the Gram comparison. In the original \(S_1,S_3\) and \(S_1,S_2\) opposite frames, respectively, the literal primitive identities are
\[
 \begin{split}
 P_U&=P'\oplus H_U,\qquad P_W=P_U\oplus D=P_U\oplus E,\\
 R_U&=D\oplus R_W,\qquad Q_U=E\oplus Q_W.
 \end{split}
\]
They hold on the original ordinary prime-depth towers. The third opposite pair gives \(Q_U\cap R_U=0\) at the positive thresholds, so \(D\cap E=0\). Thus \(P_U,D,E\) are pairwise disjoint inside \(P_W\), and their ranks sum to \(a_U+2\delta_{\mathrm{ap}}>r(P_W)\). No single physical direct cell decomposition of \(P_W\) can have all three as sums of its cells. In particular equal marginal ranks do not identify the two newly exposed primitive subcuts.

## 2. One integral frame with both original last-band lifts

Use the primitive target frame
\[
                    M_L=P'\oplus H_U\oplus D\oplus Q_W.
\]
Under \(P_W=P_U\oplus D\), the original \(E\) is the graph \(e(d)=d+\kappa(d)\) over \(D\), with \(\kappa:D\to P_U\) integral on the primitive towers: projection along \(P_U\) is an isomorphism by the two actual splittings of \(P_W\). Write \(r_W(x)=x+g_W(x)\), \(x\in Q_W\), for the original \(R_W\) graph lift over \(Q_W\), with \(g_W(x)\in P_W\). Let \(r_U\) be the original \(R_U\) graph lift over \(Q_U=E\oplus Q_W\). The literal identities are
\[
   r_U(e(d))=d,\qquad
   r_U(x)=r_W(x)-\pi_D g_W(x)\quad (x\in Q_W).
\]
Indeed \(R_U=D\oplus R_W\), and subtracting the indicated \(D\)-coordinate leaves \(x+\pi_{P_U}g_W(x)\), with exactly output \(x\) on the old quotient. Neither equality replaces one of the source domains by an equal-rank substitute.

There is one common integral ambient shear on \(\mathbb Z^2\otimes M_L\) which clears \(w\otimes r_W(x)\). In the coefficient basis \((w,e_2)\), subtract \(w\otimes g_W(x)\) using the \(Q_W\) component of the \(w\)-coefficient. The correction lands in \(w\otimes P_W\) and has square zero, so the opposite shear is its inverse. The same \(R_V=H_U\oplus D\oplus R_W\) is the whole original label-3 source for both apertures. This one shear therefore gives the exact strict-source columns on their transported domains:
\[
\begin{array}{c|c|c}
\text{label}&\text{low}&\text{high}\\\hline
1&e_1(P'\oplus H_U)&e_1(P'\oplus H_U\oplus D)\\
2&e_2(E\oplus Q_W)&e_2Q_W\\
3&w(H_U\oplus D\oplus Q_W)&w(H_U\oplus D\oplus Q_W)\\
4&(e_1+q_Le_2)P'&(e_1+q_He_2)P'.
\end{array}
\]
The real metric of any comparison is transported by the actual shear; its integrality does not supply a short-lift norm estimate.

## 3. Primitive complement and ordinary sum and meet

Let \(\kappa'=\pi_{P'}\kappa:D\to P'\). This is primitive injective at all ordinary depths, not just generically. Indeed \(D\subset R_V\), so \(\kappa'(d)\) is precisely the projection of \(e(d)\) along \(R_V\) in \(M_L=P'\oplus R_V\). In the original \(S_2,S_3\) frame, \(Q_U\) and \(R_V\) are the opposite tails \(S_2\ge U\) and \(S_2\le -V\); their sum is primitive, with the original middle interval \(-V<S_2<U\) as complement. Inside \(Q_U\), the literal \(E\) is primitive with complement \(Q_W\). Consequently \(E\oplus R_V\) is primitive. Projecting the displayed primitive decomposition along \(R_V\) gives the isomorphism from \(E\simeq D\) to \(\kappa'(D)\) inside \(P'\), with complement the projections of the actual middle interval and \(Q_W\). Denote this complement by \(F\), so \(P'=\kappa'(D)\oplus F\).

Write \(y\) for the standard \(e_2\)-coefficient on \(P'\), and \(b\) for the \(e_2\)-coefficient on \(D\) in basis \((w,e_2)\) (thus the difference of the two standard coefficients on \(D\)). The exact high and low raw images, in the same fixed integral coordinates, are
\[
             \text{high}: y\in q_H P',
             \qquad
             \text{low}: y-\kappa'(b)\in q_L P'.
\]
For the low condition, \(e_2E\) contributes its \(D\) vector and the actual earlier vector \(\kappa(d)\). Its \(H_U\) component is absorbed by the earlier literal primitive span \(e_1H_U+wH_U\), leaving precisely \(\kappa'(d)\) in the earlier paid band. All untested coordinates and both indicated congruences are attained by those same source lists. No new finite-depth equations are solved.

In the split \(P'=\kappa'(D)\oplus F\), write \(z\) for the \(D\)-coordinate of \(y\) on \(\kappa'(D)\). On the paired block \((z,b)\) the two requirements are \(z\in q_HD\) and \(z-b\in q_LD\). The integral map \((z,b)\mapsto(z,z-b)\) puts them on the two different coordinates. On \(F\) they are the two ordinary ideals \(q_H,q_L\) on the same coordinate. Let \(v_L=v_p(q_L),v_H=v_p(q_H)\), and let \(C_h\) denote the ordinary cap in the full left target at depth \(h\) (the missing length of its reduction, not a fresh solution). For the two strict left images \(L_{\mathrm{low}},L_{\mathrm{high}}\) this gives
\[
 \begin{split}
 C_h(L_{\mathrm{low}}\cap L_{\mathrm{high}})
   &=a_V\min(h,\max(v_L,v_H))
        +\delta_{\mathrm{ap}}\min(h,\min(v_L,v_H)),\\
 C_h(L_{\mathrm{low}}+L_{\mathrm{high}})
   &=(a_V-\delta_{\mathrm{ap}})\min(h,\min(v_L,v_H)).
 \end{split}
\]
Indeed on the paired block the meet imposes the two scalings independently and the sum fills. On \(F\) the meet takes the least common multiple of the two ideals' generators, while the sum takes their greatest common divisor. For these two images the reduction of their ordinary meet also equals the meet of their reductions at every depth: the paired constraints use independent coordinates, and the reductions of the two ideals on \(F\) are nested at a fixed prime. This does not assert such an interchange for arbitrary further original cuts.

At equal \(q\) the two separate raw images each have cap \(a_V\min(h,v_p(q))\), while their meet gains the additional aperture digit \(\delta_{\mathrm{ap}}\min(h,v_p(q))\). At coprime \(q_L,q_H\) the extra term vanishes, but the physical refinement obstruction in Section 1 persists. When \(W=U\) the graph discrepancy disappears. These statements compare the original strict left images before the right section is applied. They do not assign an independent real volume to each prime, infer a Gram bound from this index, or identify any further proper shifted source subcut with a companion of the same rank.

**Exact replay.** The integer verifier (`computations/unequal-left-aperture-graphs/verify.py`) checks the two last-band lift identities, the common shear and the raw source lists in a finite integral model of the proved graph identities, including equal, coprime and composite coefficient cases. The finite model checks the coefficient algebra; the primitive complement and the left bands in the cyclic orbit are established by the original opposite-frame geometry above.
