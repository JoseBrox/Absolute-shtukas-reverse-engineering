# The original live residual cannot all fit in the fixed-place two-right quotient

**AP-007, 2 January 2027.** Independently checked on the actual named high cuts of the [two-right symmetric comparison](AP-007-symmetric-measured-residual-two-old-rights.md). This is a relative-rank obstruction on the measured positions. It does not construct a fixed reduction of the moving last-point read.

Use the original [last-point setup](AP-007-positive-moving-last-point-residual.md), with \(D=q_f(P_2)\), \(L=q_f(P_2\cap(l_2)_\ell)\), \(E=q_f(W_0\cap P_2)\), and \(R_M=E\cap L\). Keep the original tuple, thresholds other than the two interval endpoints below, and central slab \(1/\sqrt2\le s\le512\). Let \(u,v\) be the actual two old high rights, both of conditional standard deviation \(s d_u\), and set \(r=d_u/2\). For a fixed \(\delta>0\) put \(a=r+3\delta/4,\ b=r+\delta/4\). The lower cut is \(B=u_a\cap v_r\). Remove its intersections with the two upper cuts \(u_{r+\delta},v_b\); the retained ordered interval \(F_\delta\) is
\[
  a\le u<r+\delta,\qquad r\le v<b .
\]
This choice of finite thresholds is made before the prescribed moving limits; the published two-right construction permits an arbitrary fixed \(\delta\). It is not a statement for every preselected small interval.

## Localize the original codimension before estimating it

Write \(P_{2,a}=P_2\cap B\) and define
\[
  D_a=q_f(P_{2,a}),\qquad L_a=q_f(P_{2,a}\cap(l_2)_\ell),\qquad
  E_a=q_f(W_0\cap P_{2,a}) .
\]
Then \(E_a\cap L_a\subset R_M\) by inclusion of the actual images; no interchange of a projected meet and a meet of projections is needed. The subspace \(Q_{2,a}=P_{2,a}\cap(T_2)_\Omega\) is in the old killed denominator. Thus
\[
 [D_a:L_a]\le
 \operatorname{rk}\bigl(P_{2,a}/((P_{2,a}\cap(l_2)_\ell)+Q_{2,a})\bigr).
\]
In the admitted last-point \((l_2,T_2,C_2^*)\) flat with the two high rights adjoined, this is the old low-tail probability on the second rectangle times \(H_\delta(s)=\Pr(B\mid s)\), integrated on the common slab. The high factors are conditionally independent of the second rectangle on that position. Let \(z_M(s)\) be the original second-rectangle and \(x_{0,2}\)-strip probability before the tail subtraction. The existing uniform Gaussian ratio gives
\[
 [D_a:L_a]\le c_M\int z_M(s)H_\delta(s),\qquad c_M\longrightarrow0
\]
as \(M\) grows. The important change is that the **same lower high cut** multiplies the old codimension; using the unlocalized \([D:L]\) here would not give a comparison uniform in the window width.

The first-rectangle estimate of the two-right calculation gives a constant \(c_0>0\), independent of \(M,\delta\), multiplying \(\int z_M(s)\Pr(F_\delta\mid s)\) for the image of \(E_a\) under the further quotient \(q'\) by the enlarged denominator. It uses the actual strip and first-rectangle lower bound; the old low \(A\) is controlled by its conditional Gaussian regression there, not assumed independent of the retained first row. The second-strip, first-rectangle, and high-window estimates refer to the same central conditional law. For large \(\delta\), independent Gaussian upper-tail ratios for \(u,v\) give
\[
 \Pr(F_\delta\mid s)\ \ge\ \tfrac12 H_\delta(s)
\]
uniformly on the compact slab. For example, for \(t\ge0\), the ratio \(\Pr(Z\ge t+\lambda)/\Pr(Z\ge t)\) for a normal of variance \(\sigma^2\) is at most \(\exp(-\lambda^2/(2\sigma^2))\). Each removed upper event here is at least \(\delta/4\) beyond its lower cut and \(\sigma\le512d_u\). This handles the shrinking window without requiring its absolute probability to be uniformly positive as \(\delta\) grows.

Choose \(M\) **once**, so large that \(c_M\le c_0/4\). The old second-strip law has positive continuous probability on the compact slab for this fixed \(M\), so \(z_*=\min_s z_M(s)>0\). The modular rank estimate now yields, for sufficiently large fixed \(\delta\),
\[
 \operatorname{rk}q'(E_a\cap L_a)\ \ge\ (c_0/4)\,z_*\int H_\delta.
\]
This is a positive actual subimage of \(R_M\) in the original two-right comparison. It is not the whole intersection of separately projected high images.

## A strictly smaller fixed-place target

In the fixed inert model the high pair \(u,v\) alone has its old joint conditional law, since its two sorted orbit supports are distinct. Its lower and upper grid agrees under depth-one reduction by monotonicity and equality of ranks. To bound the rank on the same interval after imposing the fixed measured denominator, use **only** the fixed compatible list \((T_1,u,v)\): the first total is a summand of \(H_J\). The two fixed high cross-covariances with \(T_1\) are nonnegative, and that with \(u\) is strictly positive by the actual [inert sorting calculation](AP-007-fixed-inert-total-right-meet-defect.md). On \(F_\delta\), the standardized conditional first-total mean is therefore at least \(\theta_u a/(512d_u)\) with \(\theta_u>0\) its fixed correlation with \(u\), and its conditional variance is at most one. Since \(\Omega<0\), the conditional part below \(\Omega\) has probability at most \(\Phi(-\theta_u a/(512d_u))\), where \(\Phi\) is the standard normal lower CDF. Thus the rank of the **entire** fixed target on this interval after dividing by the fixed \(H_J\) is at most
\[
  \Phi(-\theta_u a/(512d_u))\int H_\delta .
\]
No joint flat with \(l_1,u,v\) is used: [that joint flat fails](AP-007-fixed-inert-mixed-trace-one-right.md). Dropping all other denominator conditions only enlarges the target and is valid for this upper bound.

With \(M\) fixed, choose the fixed \(\delta\) large enough for the last coefficient to be smaller than \((c_0/4)z_*\). The whole fixed target then has smaller rank than the displayed subimage of the original live residual. No rank-preserving comparison can send that entire subimage into this same fixed spectral high quotient retaining both marked cuts. This does not identify a particular class in a canonical fixed kernel, define a fixed reduction of the moving \(l_2\), prove factorial-depth survival, or compute an inherited real quotient metric or a height bound.

## Conditional test for a fixed-cap-vanishing channel

The fixed rank bound applies to the actual primitive target if one is given a faithful **common** finite outer stage. For \(K=H_J+u_{r+\delta}+v_b\) its primitive depth-one image contains each individually reduced killed step, so the bound above still applies. Equality of the reduction of the entire sum with the sum of those reductions is not required.

At such a stage, with common DVR lattice \(L_0\), write \(V=B\), \(A_0=V\cap L_0\), \(B_0=K\cap L_0\), and let \(q\) denote quotient by \(K\). Use the actual image \(I=q(A_0)\), not a saturated image formed in a different lattice. There is a surjection
\[
  I/SI\longrightarrow(\bar A_0+\bar B_0)/\bar B_0,\qquad
                  q(a)\longmapsto\bar a\bmod\bar B_0 .
\]
Changing the lift changes it by \(A_0\cap B_0\), and any \(S\)-multiple maps to zero. Choose a residue basis adapted to the kernel and lift it to a basis of \(I\) over the DVR. Let \(D\) be the span over the DVR of the kernel basis lifts. It is an actual direct summand, not a resaturation of \(I\). Take \(Z\subset V\) to be the preimage of the fraction-field span of \(D\) under \(q|_V\). Then \(q(Z\cap L_0)=D\) by saturation of that direct summand in \(I\), so the image of \(Z\) at the fixed first cap is killed by \(\bar B_0\). The codimension of \(qZ\) in \(qV\) equals the rank of the fixed target.

If this very same \(Z\) is carried by the common moving representation with its actual inclusion and quotient ranks, the strict rank comparison above implies its moving image meets the old live residual image in positive rank: the latter has rank greater than the codimension of the channel. This test needs a faithful outer representation only, not a pre-existing fixed horizontal lift of the moving \(l_2\) read itself. It is conditional on the marked relative realization and transport of \(Z\), not merely faithfulness on the ambient pair \(V,K\). In an arithmetic realization pick the adapted basis over the actual native localization; an arbitrary basis in a completed local space is not thereby admissible in the moving one. For varying stages the induced ranks and strict gap must survive the same normalization. The channel need not be canonical, and this calculation still supplies neither an actual representation of it nor an arithmetic or physical quotient norm.
