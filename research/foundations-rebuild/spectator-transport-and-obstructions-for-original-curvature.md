# Spectator transport and obstructions for original curvature

**AP27AR.** On the same original AP20d/14d paths, slicing a disjoint synchronized spectator gives a lower bound for the actual projected rank and monotonicity of its integrated center mass. It yields two distinct regularity obstructions. At the specified strictly positive shrinking gaps \(u_0/T\) in §5, the actual depth-one \(3\)-adic arc has a positive limit inferior, and the original real curvature excess is at least quadratic. At each fixed positive W baseline separation, the original generic real excess is at least cubic on the positive side and exactly zero on the negative side. This rules out a two-sided third-order expansion, not a second-order expansion at those fixed baselines.

Use the [original AP20d/14d flags](rational-projective-heights-inside-one-row.md) in the same [simultaneous normalized-copy table](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#3-one-space-for-all-word-lengths), with the original [ordinary reduction construction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md). No auxiliary Gaussian triple is identified with it. The conclusions do not estimate the fixed-W quadratic coefficient from above or decide the fixed-separated actual-anchor question.

## 1. Extend the original four-cut test, not the paid-ray theorem

For any real \(B,U\) and \(s,x\ge0\), use the same cuts
\[
 \begin{gathered}
 P_t=\{S_1\ge-t\},\quad Q_t=\{S_2\ge t\},\quad R_t=\{S_3\ge t\},\\
 E=P_B\cap Q_{B-s},\quad K=P_{U-x}+R_U .
 \end{gathered}
\]
Then \(E\) is the original primitive band from \(P_{B-s}\oplus Q_{B-s}=X\), and \(K\) is the direct primitive sum of \(R_U\) with the earlier cut \(P_{U-x}\subset P_U\), using \(P_U\oplus R_U=X\). These hold for all real thresholds by the true original opposite-pair laws. The resulting image \(\Gamma(E,K)=(E+K)/K\) therefore uses actual primitive original source and target names even at negative centers. Write \(\gamma_p=w_{p,1}(\Gamma)\) at the chosen prime, or \(\gamma_{\mathbb Q}=r(\Gamma)\) generically. The same proof works for a fixed higher depth length with no equality to depth-one times depth assumed. This extension does not extend AP27AP's original paid-ray curvature identity beyond its verified positive separated parameter region.

## 2. Slice an actual synchronized spectator, without eliminating its spill

For \(0<\lambda<1\) set \(\mu=\sqrt{1-\lambda^2}\). First take \(\lambda^2=k/q\) with \(0<k<q\) integers. Start with \(q\) **actual disjoint equal synchronized copies** of all three original paths. Group \(k\) of them as active and \(q-k\) as spectator, giving scores \(\lambda S_i^{\mathrm{act}}+\mu S_i^{\mathrm{spec}}\) with each group internally normalized by its own copy count. By the AP006.3 normalized-copy axiom the full four-cut projection equals the original \(\gamma\), as do the marked tests of either normalized group separately. The groups are disjoint, with the original primitive products of AP007.5c. No independent normal realizations of the three paths are chosen.

Choose a finite mesh of spectator \(S_1\) values with representative \(u_j\) on each bin. Use the actual pairwise primitive splits \(C_j\) of the bins in the \(S_1,S_2\) frame, and \(D_j\) in the \(S_1,S_3\) frame, ordered by increasing \(S_1\). Their common spectator tails \(F_j\) are the same actual \(S_1\) cuts, so the spectator change from the \(C_j\) to the \(D_j\) chart is triangular and its \(j,j\) block is the actual isomorphism through \(F_j/F_{j+1}\) (as in the [original triangular-grid lemma](original-triangular-grid-power-for-the-moving-projection.md)). Do not remove any \(j'>j\) components.

Approximate the full four-cut test by replacing only that spectator score in its own pair chart by \(u_j\), using the opposite score \(-u_j\) for the other path in that pair. The active cuts are still **true** original cuts, at the adjusted thresholds. Thus the gridded source is the direct sum \(E_j^{\rm act}\boxtimes C_j\), and the gridded target quotient uses the direct sum of \((X^{\rm act}/K_j^{\rm act})\boxtimes D_j\), where the active parameters at bin \(j\) are
\[
       B_j=\frac{B+\mu u_j}{\lambda},\qquad
       U_j=\frac{U+\mu u_j}{\lambda},\qquad
       s_j=s/\lambda,\quad x_j=x/\lambda .
\]
The sign comes from subtracting \(\mu u_j\) from the \(S_1\) threshold while the opposite spectator scores are \(-u_j\). The actual projection block between these decompositions remains triangular in the spectator bin indices. The \(j,j\) block is the original active projected map tensor the spectator grade isomorphism. Its actual image length or generic rank is exactly \(r(C_j)\gamma_\star(B_j,U_j;s_j,x_j)\): [AP-007.5c (1)–(2)](primitive-products-at-every-depth.md#1-statement) permits the **raw active image** because the spectator factor is primitive.

For a triangular map of these bounded direct sums, intersect its actual image with each **target tail** to filter it. On the corresponding diagonal grade the image of the matching source bin is contained in the graded image. The sum of the diagonal image lengths or ranks is therefore a lower bound for the full image length or rank. This is not a claim that the off-diagonal entries can be cleared or that they contribute additively. It applies as well to the mod-\(p\) raw ordinary projection; there is no replacement by its generic rank.

Let the finite mesh refine and its tails go to infinity at fixed \(\lambda,B,U,s,x\). In each original pair frame the true joint law on the two disjoint supports is a product of the two one-score Gaussians. Conditional on the original spectator value \(u\), replacing it by its bin representative changes the actual active scalar threshold by at most \((\mu/\lambda)|u-u_j|\). Thus the rank distance of each changed cut is at most \(\phi(0)(\mu/\lambda)\mathbb E|u-u_j|\to0\), and depth-one length distance has the same bound. Finite-depth intersection, sum and quotient-image contractions pass this to the projected ranks. The same cutwise continuity and boundedness pass the diagonal sum to the Gaussian integral. With \(\star=\mathbb Q\) or any fixed prime \(p\),
\[
 \boxed{\quad
   \gamma_\star(B,U;s,x)\ \ge\
     \int_{\mathbb R}
        \gamma_\star\!\left(
          \frac{B+\mu u}{\lambda},\frac{U+\mu u}{\lambda};
          \frac{s}{\lambda},\frac{x}{\lambda}\right)\phi(u)\,du .
  \quad}                                                               \tag{1}
\]
The canonical Gaussian in (1) is only the one actual spectator \(S_1\) marginal; no joint three-path scalar law or commutation of complements is used.

For arbitrary \(\lambda\in(0,1)\), take \(\lambda^2\) through those rational ratios. At finite thresholds the cutwise continuity applies in each actual pair. For the right side at fixed \(u\) the four threshold changes tend to zero and the length is uniformly bounded, so Gaussian dominated convergence passes (1). For the mass result below this ratio extension is made at **fixed finite \(T\)** only; no uniformity of a parameter-dependent tangent is asserted.

## 3. Exact gap monotonicity of the center-integrated thin mass

For the common center \(m\) and positive gap \(\delta\), put \(A=m+\delta/2,\ V=m-\delta/2\), and define the original moving arc on its full real-center domain by
\[
 I_{T,\star}(m,\delta)=
 \int_0^{1/2}T\,\gamma_\star\!\left(
 A+z/T,V-z/T;2z/T,(1-2z)/T\right)\,dz .
\]
At the positive W anchors this is the same arc as [AP27AI](canonical-left-conductor-from-one-original-mod-three-projection.md), [AP27AM](finite-readouts-for-the-original-moving-upper-to-paid-rank.md) and [AP27AP](original-real-curvature-and-the-fixed-anchor-budget.md). Substituting it into (1) gives the finite-scale inequality
\[
 I_{T,\star}(m,\delta)\ \ge\ \frac{1}{\lambda}
 \int_{\mathbb R} I_{\lambda T,\star}
       \!\left(\frac{m+\mu u}{\lambda},\frac{\delta}{\lambda}\right)\phi(u)\,du.
 \tag{2}
\]
The factor \(1/\lambda\) comes from scaling the common \(T\) on the true moving widths and the two moving anchors, not from renormalizing an ordinary volume. Introduce the common-center mass
\[
      M_{T,\star}(\delta)=\int_{\mathbb R}I_{T,\star}(m,\delta)\,dm .
\]
All ranks are nonnegative. At any fixed phase the source size and receiving size integrate in \(m\) to the corresponding interval widths. Thus the phase integral gives \(0\le M_{T,\star}(\delta)\le\int_0^{1/2}\min(2z,1-2z)\,dz=1/8\) at depth one or generically. Tonelli and \(dm=\lambda\,dm'\) in (2) give
\[
        \boxed{\quad M_{T,\star}(\delta)
                  \ \ge\ M_{\lambda T,\star}(\delta/\lambda).\quad}       \tag{3}
\]
Equivalently, the finite-scale integrated transport preserves the product \(T\delta\). It preserves the same original sample and prime table. Now for any \(\delta'>\delta>0\) choose the already-established finite-ratio result with \(\lambda=\delta/\delta'\) and only then pass \(T\to\infty\). **Both** \(\liminf_T M_{T,\star}(\delta)\) and \(\limsup_T M_{T,\star}(\delta)\) are nonincreasing in \(\delta\). A statement such as \(\int\liminf I_T=\liminf M_T\) is not used.

The exact limiting Gaussian marginal bound also gives
\[
 \limsup_{T\to\infty}M_{T,\star}(\delta)
 \ \le\ \frac{e^{-\delta^2/8}}8\,
                     \mathbb E\big[\operatorname{sech}(\delta G/2)\big],
                     \qquad G\sim N(0,1).
\]
Indeed at fixed center the limiting shape bound for \(I_T\) integrates
\(\min(2z\phi(A),(1-2z)\phi(V))\) to
\(\phi(A)\phi(V)/(4(\phi(A)+\phi(V)))\). The last expression has the stated common-center integral. Gaussian integrable tails for all \(T\ge1\) follow also directly from the source bound on the width-\(2z/T\) interval centered at \(-A\) and the analogous receiver bound. Thus the integrated domination is uniform at each fixed gap.

Finally (2) contains a strictly positive Gaussian kernel in \(m'\), after the substitution \(u=(\lambda m'-m)/\mu\): its density is \(\mu^{-1}\phi((\lambda m'-m)/\mu)\), with a positive minimum on each compact interval. The just-noted uniform tails imply the stronger implication
\[
 I_{T,\star}(m,\delta)\longrightarrow0
 \ \Longrightarrow\
 M_{T,\star}(\delta')\longrightarrow0
                 \quad\text{for every }\delta'>\delta .
\]
A positive larger-gap **limsup** mass would thus forbid a vanishing point arc at every center at the smaller gap; the analogous positive liminf premise gives a positive pointwise lower liminf. In the generic case, by [AP27AP's exact positive-ray identity](original-real-curvature-and-the-fixed-anchor-budget.md#2-positive-side-exact-sum-of-both-upper-strip-images) at the W anchors, such a mass would also rule out a two-sided second-order Peano expansion at those anchors. This implication is only a criterion: no positive larger-gap mass is yet known. The spectator argument is lower transport; it cannot be reversed to obtain a pointwise upper bound for W from an integrated upper bound. No actual separated-anchor conclusion follows.

## 4. Find a positive finite-scale separated moving arc on the original marks

Normalize standard deviation to one. AP-007.25p (11) at \(t=4\), applied to arms 2 and 3 along the original arm-1 zero cut, gives
\[
 r_\star\bigl(Q_4\longrightarrow X/(P_0+R_4)\bigr)
   \ge [\overline\Phi(4)-\overline\Phi(34/5)]^2/69>10^{-12},
 \tag{4}
\]
where \(\star=\mathbb Q\) or original residue prime 3. This is exactly that zero-graph defect: the other original zero arm is \(P_0\); with \(Q_4,R_4\) on their own literal paths, rank-nullity computes the image in \(P_0+R_4\), and the sum is primitive because \(P_0\subset P_4\) and \(P_4\oplus R_4=X\). In the depth-one sort AP-007.25p's normalized length is the actual raw rank, not a generic rank.

For explicit comfort with (1), Mills' inequalities give \(\overline\Phi(4)\ge(4/17)\phi(4)>4/(17\cdot3\cdot3^8)>1.19\cdot10^{-5}\), using \(e<3\) and \(\sqrt{2\pi}<3\). Likewise \(\overline\Phi(34/5)<\phi(34/5)/(34/5)<2^{-23}/12<10^{-8}\), using \(e>2,\ \sqrt{2\pi}>2,\ (34/5)^2/2>23\). Therefore the difference is \(>10^{-5}\) and its squared value divided by 69 is \(>10^{-12}\).

Fix \(0<\epsilon\le10^{-13}\). Remove the lower score collar \(Q_4/Q_{4+\epsilon}\) and the far negative \(S_1<-10\) tail of the original shared \(S_1/S_2\) frame. This retains the literal source band \(E=P_{10}\cap Q_{4+\epsilon}\subseteq Q_4\). Those two losses cost at most \(\phi(0)\epsilon+\overline\Phi(10)<4\cdot10^{-14}+2^{-50}/20\) by ordinary rank contraction, with the latter term from Mills and \(e>2\); here \(\phi(0)<2/5\). Hence for either \(\star\)
\[
 \gamma_\star(10,4;6-\epsilon,4)>\beta,\qquad
                  \beta=9\cdot10^{-13}.
 \tag{5}
\]
All ranks in the step come from the same original pair frames, using only primitive inclusions.

Take \(T_0=1/(10-\epsilon)\) and \(z_0=(6-\epsilon)/(2(10-\epsilon))\in(0,1/2)\). Then the AP moving arc at old \(A=7+\epsilon/2,\ V=7-\epsilon/2\) has the actual parameters of (5) at \(z=z_0\); its center is \(7\), gap \(\epsilon\), widths \(2z_0/T_0=6-\epsilon\) and \((1-2z_0)/T_0=4\). In particular \(M_{T_0,\star}(\epsilon)>0\). To make this quantitative, changing \(m\) and \(z\) changes each of the four original Gaussian thresholds by at most \(|m-7|+|z-z_0|/T_0\). The rank of the actual quotient image contracts separately in its two arguments, so the change in \(\gamma_\star\) is at most four times this bound times \(\phi(0)\). For \(|m-7|\le\beta/16,\ |z-z_0|\le\beta T_0/16\) this inscribed rectangle stays inside the phase interval and the rank is at least \(\beta/2\). Multiplying by the arc scale \(T_0\) and the two lengths gives
\[
          M_{T_0,\star}(\epsilon)\ge \beta^3T_0^2/128
                                     \ \ge\ \beta^3/12800>0.          \tag{6}
\]
No attempt is made to estimate the exact mass. The normalization of the real Gaussian and of the depth-one length is one per whole physical row throughout.

## 5. Transport to a true shrinking gap at every original center

Fix this seed and write \(u_0=T_0\epsilon=\epsilon/(10-\epsilon)>0\). At each finite \(T>T_0\) set \(\lambda=T_0/T,\ \mu=\sqrt{1-\lambda^2}\) and use the actual normalized spectator inequality (2), with target gap \(\delta_T=u_0/T\). After changing the variable of integration from the spectator score to \(m'\),
\[
 I_{T,\star}(m,\delta_T)
    \ge\int_{\mathbb R}
        I_{T_0,\star}(m',\epsilon)
        \frac{1}{\mu}\phi\!\left(\frac{\lambda m'-m}{\mu}\right)\,dm'.
\]
For \(T\ge2T_0\) the kernel is bounded by \(2\phi(0)\); the fixed seed density is integrable (the two explicit Gaussian marginal-width bounds, or the \(1/8\) mass bound in §3). At each fixed \(m,m'\) the kernel tends to \(\phi(m)\). Dominated convergence, and uniform convergence on compact \(m,m'\) followed by the same seed tail bound, give
\[
 \boxed{\quad
  \liminf_{T\to\infty} I_{T,\star}(m,u_0/T)
     \ge \phi(m)\,M_{T_0,\star}(\epsilon)
     \ge \phi(m)\,\beta^3/12800>0 .
 \quad}
\]
The lower bound holds uniformly on compact \(m\)-intervals. Each \(\lambda\) is admitted by the exact fixed-parameter spectator transport first; no limiting copy or word parameter is interchanged. Varying \(\epsilon\) covers every fixed \(u_0\) with \(0<u_0\le 10^{-13}/(10-10^{-13})\), with the same displayed last lower constant. This is a true positive first-order canonical residue rank in the original table even at positive W-like common centers. The separation is shrinking; no such lower bound at W's two **fixed** separations is inferred.

For \(m>0\) at large \(T\), take the actual comparison parameters \(A_T=m+u_0/(2T)\) and \(V_T=m-u_0/(2T)>0\), with real upper-offset \(d=1/(2T)\). The positive-side original real curvature identity of AP uses the two genuine opposite splittings and only the containment \(P_{V_T-a}\subset P_{A_T}\) for its source and target levels; this remains valid despite \(A_T-V_T=u_0/T\), as \(A_T>V_T\) and for the shifted center \(V_T-d\) the old strict section exists. Therefore the original generic excess \(G(d;A_T,V_T)-G_{\rm str}(d;A_T,V_T)\) is \(\Omega_m(d^2)\) along this genuine coalescing path, by the original real shadow and the positive lower rank just proved. A uniform little-o of \(d^2\) extending to these shrinking gaps is false. This neither settles two-sided second-order Peano behavior at any fixed separated baseline nor clears the fixed actual-anchor allowance.

## 6. Exact coincident four-cut arc (no need to extend the paid ray)

One can take \(\epsilon=0\) in the same seed proof: trim only \(S_1<-10\). The selected original bands touch at \(-4\), and their common boundary has zero Gaussian rank. In the exact primitive all-real four-cut definition the moving-arc mass \(M_{T_0,\star}(0)\) is positive by the same rank-distance estimate, where \(T_0=1/10\). The finite spectator inequality extends at \(\delta=0\) directly (or by ordinary cut continuity at the fixed finite parameters). It therefore gives
\[
  \liminf_{T\to\infty} I_{T,\star}(m,0)
    \ge\phi(m)M_{1/10,\star}(0)\ge\phi(m)\beta^3/12800>0
\]
for the actual coincident four-cut arc at every common center. This statement concerns the four-cut projection only; it does not extend the negative-sided paid-curvature reference through the exact coincident aperture and is not needed for the strictly positive coalescing real consequence above.

## 7. One actual nonzero separated block, then an arbitrarily large separation

By [AP-007.25p (2)](why-original-magnitude-cuts-do-not-align.md#1-statement-and-normalization), or its single-level bound (11), there is some positive \(v\) at which the original generic transported positive rays disagree. Use the label order \(2,3\) via the actual GL₂(F₂) permutations and put \(P_0=U_1(0)\), \(Q_v=U_2(v)\), \(R_v=U_3(v)\). In the AP-007.25p notation this says that the **original** projection
\[
           Q_v\ \longrightarrow\ X/(P_0+R_v)
\]
has strictly positive rank \(r_0\). Its source lives on the literal \(S_1/S_2\) negative half tail \(S_1\le-v\); its target is the literal \(S_1/S_3\) gap \((-v,0)\).

Choose \(0<\epsilon<v/2\) small. Replacing the source by \(Q_{v+\epsilon}\) and the target by the interval \((-v+\epsilon,0)\) deletes original same-frame strips of total rank \(O(\epsilon)\). Choose the constant small enough that the new projected rank is still greater than \(r_0/2\). Truncate the lower source end at \(S_1=-L\), \(L\) large, losing only the corresponding single-frame Gaussian tail. Thus there are bounded actual source/target intervals \(J_R=[-L,-v-\epsilon]\) in the \(S_1/S_2\) chart and \(J_L=(-v+\epsilon,0)\) in the \(S_1/S_3\) chart such that every receiving score exceeds every source score by at least \(2\epsilon\) and their projected generic image has rank \(r>0\). Each rank decrement bound is an elementary inclusion inequality for that actual projection. No joint three-path magnitude distribution is invoked.

In \(k\) true disjoint equal synchronized copies, take the normalized old score sum. The two interval boxes \(J_R^k,J_L^k\) in their respective opposite pair frames are actual primitive products. The projection between them is precisely the product of the original restricted projections: disjoint product commutes with the primitive source inclusion, the genuine target-band projection, and their images by [AP-007.5c](primitive-products-at-every-depth.md#1-statement). Its generic image rank is \(r^k>0\). The source box is contained in the full normalized sum-score interval \(\sqrt{k}J_R\); the target box is contained in \(\sqrt{k}J_L\). Enlarging either interval in its actual chart cannot lower that projected block rank: the new source contains the old, and the receiving-band projection onto the old smaller product box recovers the marked map. By full AP006.3 normalized-copy equality, the corresponding single-original projected block at these two bounded **sum intervals** has rank at least \(r^k\). The separation is at least \(2\epsilon\sqrt k\). Thus the original generic array has a bounded rectangular projected block of strictly positive rank, with separation above any prescribed finite gap. Only its generic rank is multiplied in this step; the argument does not assume multiplicativity for two raw reduced images at a prime.

## 8. A positive separated block implies a quadratic-in-width lower bound

Fix any compact set of desired common centers \(m\) and gaps \(\delta>0\), bounded away from zero. Pick \(k\) above to give one bounded broad block whose minimal score separation is strictly larger than the **largest** desired gap; call its rank \(r_*>0\). Keep this same block throughout.

For \(0<s,x\) sufficiently small let \(\theta=\min(s,x)/4\). Cover the original broad input and output intervals by their consecutive full cells on one common real \(\theta\)-grid, enlarging the intervals by at most \(2\theta\). They remain positively separated by more than any of the desired gaps. In the actual two pair charts this is a finite direct-sum account of the full projected matrix (at Gaussian endpoints there is no atom). The sum of the individual grid-cell block ranks is at least \(r_*\), by ordinary generic rank subadditivity over the row/column blocks. There are at most \(C/\theta\) different values of the difference of the two cell left endpoints, since all cells lie in fixed bounded intervals and on the **same grid**. Therefore there exists a positive gap \(\delta'>\delta\) such that the sum of ranks \(r_i\) of the grid-cell pairs at precisely that gap is at least \(c_0\theta\), for \(c_0>0\) depending on the fixed broad block. This group may change with \(\theta\); all its gaps and centers stay in fixed bounded ranges, and its gap stays a fixed positive distance beyond the desired gap range.

Write the two cells in a given pair as \([a_i,a_i+\theta]\), \([b_i,b_i+\theta]\) with \(b_i-a_i=\delta'\), in the source and receiver charts, respectively. Their upper-to-paid parameter centers are \(m_i'=-(a_i+b_i)/2\); distinct pairs at the fixed gap have centers spaced by at least \(\theta\). Put \(\lambda=\delta/\delta'\) and use the exact original spectator inequality (1) for the desired \(\gamma_{\mathbb Q}(m+\delta/2,m-\delta/2;s,x)\). Its active widths are \(s/\lambda,x/\lambda\ge4\theta\). For any active center \(m'\in[m_i',m_i'+\theta/2]\), both active score intervals start to the left of the original cell endpoints by at most \(\theta/2\) and contain the respective whole cells. Hence the active projected rank is at least \(r_i\) throughout that center interval, by the genuine nested interval inclusions/projections. This uses width slack, not merely a Lipschitz estimate at one high point; the intervals for different pairs in the group are disjoint.

Under the Gaussian change of variable \(m'=(m+\mu u)/\lambda\), the kernel in (1) is
\[
         \frac{\lambda}{\mu}\phi\!\left(\frac{\lambda m'-m}{\mu}\right),
         \qquad \mu=\sqrt{1-\lambda^2}.
\]
It has a positive uniform lower bound on these center intervals: \(m,m'\) remain in fixed compact sets and \(\lambda\) stays in a compact subinterval of \((0,1)\). Integrating the cell lower bounds then gives
\[
 \boxed{\quad
   \gamma_{\mathbb Q}(m+\delta/2,m-\delta/2;s,x)
       \ \ge\ c\,\min(s,x)^2
 \quad}                                                               \tag{7}
\]
for a constant \(c>0\) on the chosen compact set, for both widths sufficiently small and positive. The constant may be extremely small, since it includes a high power of the initial nonalignment block's rank. The argument does not assume a density or monotonicity of individual center-wise cross ranks. It combines one exact finite matrix partition, a single gap from it, and real-ratio transport already proved at finite scales.

## 9. Consequence at both fixed original W baseline centers

Take either fixed baseline \(A=A_1\) or \(A_3\), \(V=\Phi^{-1}(2/3)\), on the [original compensated pair](critical-depth-meets-on-the-original-compensated-pair.md). Along the actual AP moving arc, the common center \(m=(A+V)/2\) is fixed and its gap is \(\delta_z=A-V+2z/T\). For \(z\in[1/8,3/8]\) and large \(T\), these parameters remain in a single compact set of positive gaps as used above, while both widths \(2z/T,(1-2z)/T\) are at least \(1/(4T)\). It follows from (7) that \(I_{T,\mathbb Q}(m,A-V)\ge c_1/T\). By the [exact marked generic curvature relation](original-real-curvature-and-the-fixed-anchor-budget.md#2-positive-side-exact-sum-of-both-upper-strip-images),
\[
 G(d;A,V)-G_{\rm str}(d;A,V)
   =T^{-2}I_{T,\mathbb Q}(m,A-V)\ \ge\ c_2 d^3,\qquad d=1/(2T)>0 .
\]
In the opposite direction [AP27AP proved](original-real-curvature-and-the-fixed-anchor-budget.md#3-explicit-neighborhood-and-least-regularity-used) this excess is exactly zero for \(d<0\) near zero, with the same smooth reference \(G_{\rm str}=g(A)+g(V-d)+d\). Thus a two-sided third-order Peano expansion of this one genuine affine real score ray is impossible: after subtracting the smooth reference, every Taylor coefficient through degree three would vanish from the negative side, giving \(o(d^3)\) on the positive side in contradiction to the lower bound. The original amount is still bounded above by \(O(d^2)\); a two-sided second-order Peano expansion remains possible. In particular this exact fixed-gap cubic obstruction does not evaluate the quadratic excess, orient any comparison of the two actual \(\eta\)-tolerance anchors, or lower-bound their intrinsic debit.
