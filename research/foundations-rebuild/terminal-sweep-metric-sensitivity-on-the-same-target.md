# Terminal-sweep metric sensitivity on the same target

**AP27BB companion.** This terminal-only result measures the relative volumes of the two literal inverse sections on one common marked target.

Use two actual [compensated W readings](ordinary-clocks-on-a-nonfactorized-prime-aperture.md) from the global AZ cube, with fixed \(t_1,t_2\) and \(t_3^0<t_3^1\), left compensators unchanged from their own prescribed W values. These need not lie on the distinct localized AZ balanced subfamily. The actual original right coefficient list is fixed; use the [AZ full strict inverse](full-right-common-output-and-source-curvature.md#1-full-actual-right-flag-all-thresholds) with its genuine terminal \(Q\) complement. Here the metric claims are on any supplied faithful finite common physical realization of the indicated diagrams with the stipulated forms. They are not a construction or assessment of a previously unspecified Gaussian Hilbert metric.

## 1. Exact inverse difference and two-way relative volume

Write \(P_j=\{S_1\ge-t_j\}\), \(R_j=\{S_3\ge t_j\}\) for the unchanged first two marks, \(\pi_j\) for the true \(P_j\)-projector along \(R_j\), \(P_i^T=\{S_1\ge-t_3^i\}\), \(Q_i=\{S_2\ge t_3^i\}\), and \(\rho_i:H\to P_i^T\) along \(Q_i\). These terminal projections commute in their original \(S_1,S_2\) frame. Thus \(K=\rho_1-\rho_0\) is the literal ordinary projector onto \(D=P_1^T\cap Q_0\), with rank \(r\); on the true native rank normalization the fraction of one H-row swept is the change in \(a_3\).

Let \(I_0,I_1\) be the actual strict inverses, both landing in the SAME external ambient sum of the six original word-label spaces, with their inherited forms. In original label order \(a,b,c,d_{\rm source},e,f\), subtracting the full AZ inverse, including the terminal spill, gives
\[
  \delta I(y)=I_1(y)-I_0(y)
    =\big(p,(p-z)/3,-2p,0,(z+2p)/3,-z\big),
  \qquad z=Ky_3,\quad p=\pi_1 z .
\]
This is a real difference formula; division by 3 is not assumed to be a unit in the ordinary lattice. Its rank is exactly \(r\), since the projection onto the last component reads \(-z\). The forward ordinary map \(F\) from the six original label carriers to \(H^3\) is fixed, \(FI_i=\mathrm{id}\), \(F\delta I=0\). For right coefficient Euclidean sums with the same physical H on each label and row its operator norm satisfies \(\|F\|\le\sqrt{21}\), the square root of the total squared scalar column lengths. Use its actual inherited norm instead when different declared coefficient weights are part of the metric; do not reset those weights.

For a common target subspace \(Y\), let \(W=Y\cap\ker\delta I\), \(M=I_0W=I_1W\). In the SAME induced quotient norms, \(\overline I_i:Y/W\to S/M\) and \(\overline{\delta I}:Y/W\to S/M\) are the induced maps, where \(S\) is the common original source ambient. The fixed induced \(\overline F:S/M\to H^3/W\) has norm at most \(\|F\|\) because \(F(M)=W\), and \(\overline F\overline I_i=\mathrm{id}\). Their coarea ratio over \(Y\) equals the quotient coarea ratio: choose an orthonormal adapted target basis and split the image Gram determinant by its Schur complement along the identical image of \(W\). On the \(\overline I_0\) image,
\(\overline I_1\overline I_0^{-1}=\mathrm{incl}+\overline{\delta I}\,\overline F\); on the other image the inverse is \(\mathrm{incl}-\overline{\delta I}\,\overline F\). The singular min-max inequality \(s_j(\mathrm{incl}+A)\le1+s_j(A)\) applies both ways. Hence exactly the following uniform-in-\(Y\) quantitative criterion holds:
\[
 \left|\log\frac{\operatorname{vol}(I_1|Y)}{\operatorname{vol}(I_0|Y)}\right|
   \le \sum_{j=1}^{r_Y}\log\bigl(1+\|F\|\,s_j(\overline{\delta I})\bigr),
 \qquad r_Y=\operatorname{rank}(\delta I|Y)\le r.
\]
There are no hidden global inverse-condition numbers: both left inverses are the same bounded forward map on different images. One may bound \(\overline{\delta I}\) by the actual singular values of the full difference (restrict and then orthogonally quotient; its kernel was already removed). Thus bounded norms of the true swept projector \(K\) and earlier projector \(\pi_1\) give the expected rank times a constant; the displayed positive-log sum is a weaker volume-scale condition.

The estimate extends with inherited genuine product metrics. On the full strict lifted graph write \(T=I_1 I_0^{-1}\), and apply the same \(\mathrm{incl}\pm\delta I F\) bounds to the positive logarithms of \(T,T^{-1}\). If \(n=\dim H^3\), then the positive logarithm sum for \(T^{\otimes N}\) is at most \(Nn^{N-1}\) times that for \(T\), by the product singular values and \(\log^+(ab)\le\log^+a+\log^+b\). Any restriction of the tensor comparison to the first lifted image of a *same* target subspace is bounded in both directions by those two full positive log sums. In particular its absolute log-volume ratio is at most \(Nn^{N-1}\sum_{j\le r}\log(1+\|F\|s_j(\delta I))\). This is a relative estimate for these actual strict sections, not a transfer of an absolute coefficient Gram to the least actual lift. Division by \(Nn^N\) yields the full ambient-volume normalization, not a bound normalized by an arbitrarily small target subspace.

## 2. Original same-target 3-conductor and exact hostile metric family

Use the single same target \(Y_D=e_3\otimes D\). On \(z\in D\) the old strict inverse is the pure literal minus3 component \(f=z\) and all others zero, since \(D\subset Q_0\). The high inverse is
\[
             I_1(0,0,z)=\big(p,(p-z)/3,-2p,0,(z+2p)/3,0\big),
             \qquad p=\pi_1 z .
\]
In the [original AP20d zero graph coordinates](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) \(U_1=(a,0), U_2=(0,a), U_3=(a,a)\), a \(z=(0,u)\in D\subset Q_0\subset U_2\) has \(U_1\)-component \((-u,0)\) when projected to \(P_1\) along \(R_1\subset U_3\). Indeed \(P_1=U_1\oplus(P_1\cap U_3)\), and removing the \(R_1\) part changes only the second term of this complement decomposition. The restriction \(\pi_1:D\to P'=\pi_1 D\) is thus a primitive injective graph over its actual identified \(U_1\)-component. In particular \(P'\) is primitive inside \(P_1\) and inside \(P_0^T\). The same-frame terminal decomposition \(Q_0=D\oplus Q_1\), and \(H=P_0^T\oplus Q_0\), give \(D\cap P'=0\) and \(D\oplus P'\) genuinely primitive. One may choose a complement \(C\) to \(P'\) in the actual finite lattice \(P_0^T\), so the total finite physical lattice is \(D\oplus P'\oplus Q_1\oplus C\). This algebraic splitting is not presumed orthogonal in a prescribed metric.

The old strict ordinary image intersects \(Y_D\) in all of \(D\). In the high inverse, the divisibility of \(z+2p\) by 3 forces \(z\in3D\) by the actual integral \(D\oplus P'\) split; that condition also suffices for both divisions by 3. Thus the new strict ordinary image on the same target, and the common strict ordinary image there, are exactly \(3D\) at \(p=3\), and all of \(D\) at other primes. This is the ordinary intersection before reduction (a fresh finite-level solution is not used). In particular all compared sections have literal integral lifts on the **same raw target lattice** \(3D\).

Let \(z,p\) be as above. In ANY given common inherited metric with orthogonal word sum and each label carrying the common induced H form, the exact old and high squared norms are
\[
 \begin{aligned}
 \|I_0(0,0,z)\|^2
   &=\|z\|^2,\\
 \|I_1(0,0,z)\|^2
   &=\tfrac{50}{9}\|p\|^2+\tfrac29\|z\|^2+\tfrac29\operatorname{Re}\langle p,z\rangle\\
   &=\tfrac{50}{9}\|p+z/50\|^2+\tfrac{11}{50}\|z\|^2 .
 \end{aligned}
\]
This is a polarization identity on the same target, not a norm assigned to a Smith axis. In particular the ratio high/old of the \(r\)-dimensional volumes is at least \((11/50)^{r/2}\) in any such metric.

There is NO rank- or covolume-only upper bound. In the *actual* finite marked diagram above, construct one common testing metric for each parameter \(\lambda>0\), used identically for both readings and all original word domains. Keep the norm on \(D\) itself fixed, take \(D\perp P'\), assign the norm on \(P'\) pulled back from \(D\) by \(\pi_1\) with length multiplier \(\lambda\), and take the other carriers orthogonal. Compensate by multiplying lengths in \(Q_1\) by \(\lambda^{-r/\dim Q_1}\) (this nonzero terminal carrier is disjoint from \(D,P'\)); keep \(C\) fixed. Then total physical covolume is unchanged and the metric on the same target is unchanged, as are all original lattices, diagrams and raw 3-depth data. The high-to-old log-volume ratio of the two literal strict inverse lifts on \(3D\) is exactly
\[
                     \tfrac r2\log\bigl((50\lambda^2+2)/9\bigr).
\]
Using \(3D\) instead of \(D\) changes both volumes by the same basis factor and thus does not change this ratio. One may also approach the one-sided lower bound: choose a common metric on \(D\oplus P'\) realizing \(p=-z/50+\epsilon z^\perp\) in isometric Euclidean coordinates, with the original D metric fixed and \(z^\perp\) an orthogonal isometric copy of \(z\); adjust \(Q_1\) for total covolume as before. This gives per-axis squared ratio \(11/50+50\epsilon^2/9\); it does not identify the two actual independent subspaces. No specific prescribed canonical metric or additional unitary flag symmetry is asserted to be preserved by this family. Each member is a SINGLE physical metric across both readings (and uses the inherited product and orthogonal word sum), not a different metric for each reading. The variation refutes only metric-independent upper control from primitive sweep rank and fixed total/target covolume.


**Optional strengthening: keep the actual terminal frame orthogonal.** Suppose a supplied common base form \(G_0\) actually makes the original \(S_1,S_2\) frame's tested spectral projections orthogonal (all levels if such a full spectral frame is given). Scale lengths on the entire actual \(P_1\) by \(\lambda\), on the later \(Q_1\) by \(\lambda^{-\dim P_1/\dim Q_1}\), and leave the intervening spectral carrier unchanged. These are disjoint genuine spectral bands of this same \(S_1,S_2\) frame, so all of its supplied spectral projections commute with the scaling and remain orthogonal. In particular \(K\) remains an orthogonal projector. The metric on \(D\) and the total covolume still do not change; \(\pi_1D\subset P_1\) is orthogonal to \(D\). If \(s_j^0>0\) are the singular values of the genuine map \(\pi_1:D\to P_1\) in \(G_0\), the exact high-to-old log-volume ratio in this one common new form (used for *both* readings) is
\[
       \tfrac12\sum_{j=1}^r\log\big((50\lambda^2(s_j^0)^2+2)/9\big).
\]
Thus even orthogonality of the genuine terminal frame alone does not provide a rank-only bound: the earlier projector belongs to the other original frame. This preserves the stated **orthogonality** conditions, not the prescribed numerical form \(G_0\) itself, nor its unrelated symmetries or angles.

## 3. Genuine actual two-score lifts of the same target, and limits

The compared strict sections also give literal lifts of the same marked target in the true original AZ/W actual two-score images. For \(N\ge2\) keep one active \(3D\) slot, and use the identical original filler \(3+\) on the other right slots, each with a genuine common \(S_1\) band, e.g. \([3\sigma,31\sigma/10]\). Take the identical original left label1 on every slot/tag with a genuine positive common left \(S_1\) band, e.g. \([\sigma,11\sigma/10]\); its full unprojected left coefficient is the original \(e_1\), independent of every \(q_r\). All original active right terms of the two sections lie in their own actual nonnegative right strict source domains. The positive fillers already surpass the actual full right cutoff even at \(N=2\): \(\alpha_R<(.98+.8)\sigma\), each filler scores above \((3+.96)\sigma\). Likewise label1 on the left band gives \(>\!1.95\sigma\) in every slot while the actual \(\alpha_L<1.75\sigma\). The pair uses the same literal filler and left target factors and the same original full active e3 coefficient. Products with these fixed fillers and prescribed left domains carry the restricted volume ratio in the inherited product metric, with the expected multiplicity by the filler/left dimensions. This is a common ordinary output obtained with the two own strict preimages; no original word-basis reset or saturated replacement is involved.

The true *least* norm of an arbitrary actual lift can be smaller: in particular high fillers may also admit nonstrict original active words. The exact raw \(3D\) assertion above is about the restricted strict-image comparison, not about the raw image of all such nonstrict true words. Thus neither the norm-ratio counterexample nor the relative bound purports to decide a least actual cost, a numerical original coefficient Gram payment, or a full normalized cost of the ambient AZ common image. They locate the additional same-metric conditioning gate on the genuine swept source difference.

## Exact checks

The [independent exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/fixed-inherited-swept-transport/README.md) checks the marked finite integer splitting, the literal strict inverse, ordinary divisibility on the common target, and the metric ratio formulas with rational arithmetic. The finite diagram checks the formulas with the original named coefficients and complement structure; it does not supply a faithful Gaussian Hilbert realization or identify a prescribed metric.
