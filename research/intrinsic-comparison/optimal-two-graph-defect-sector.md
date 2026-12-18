# Optimal simultaneous graph defects with the four singleton covariances pinned

A two-split shared sector can preserve **all six covariances of four original singleton labels**, and need not stop at defect \(1/3\). There is a closed-form sharp disk of the two simultaneous defects under the marked common-splitting condition. The same construction can leave the earlier edge's own comparable paths intact. An exact failure test below explains why this still does not extend by the natural additive completion to the later edges.

## Sector: controlled two-split defects

Fix any desired distinct-label unit covariance \(r_0\in(-1,1)\) and put \(\lambda=(1-r_0)/2\). In the compensation type of mass \(1-\lambda\) all four outside half flags \(U_i\) equal the half indicator \(U_A\) from the earlier gadget. In the misaligned type of mass \(\lambda\), choose four distinct primitive lines \(L_i\) in a rank-two cyclotomic module, with pairwise unit determinants; for instance take $L_i=R(1,q^i)$ for $0\le i<4$, $q=\zeta_{35}$ and $R=\mathbf Z[q]$, since every difference $q^{j-i}-1$ for $1\le j-i\le3$ has norm one; the four upper halves are \(L_i\oplus L_{i+1}\) across the two latent copies, with indices taken cyclically. All distinct \(U_i,U_j\) there are integral complements, and each is an integral complement to the full diagonal graph \(G\). Use centered unit half-indicator scores. Then for every distinct pair
$$
 \langle U_i,U_j\rangle=1-2\lambda=r_0.
$$
Their normalized convolution \(X\) is the same flag for every pair: it is \(U_A/\sqrt{1-\lambda}\) in the compensation type and zero in the misaligned type.

Define a centered split direction \(F\) by
$$
 F=\sqrt{\lambda/(1-\lambda)}\,U_A\quad\text{in compensation},
 \qquad F=\sqrt{(1-\lambda)/\lambda}\,G\quad\text{in misalignment}.
$$
Here \(G\) denotes the centered unit half flag. It is genuinely graph-mixed on the latter type. Then \(\|F\|=1\), \(\langle U_i,F\rangle=0\) for every label, and \(\langle X,F\rangle=\sqrt\lambda\). For an independent centered unit scalar \(V\), take \(C=(F+V)/\sqrt2,\ D=(F-V)/\sqrt2\) in the common split grid. Both new scores have unit variance, zero pairing with every \(U_i\), zero mutual covariance, and
$$
 \langle X,C\rangle=\langle X,D\rangle=\sqrt{\lambda/2}.
$$
Each triple \((U_i,C,D)\), together with \(X\), splits integrally by the indicated pivots, with no claim that all \(U_i\) split together on the misaligned type. Independent scalar registers and rational latent multiplicities give the finite arithmetic model; irrational weights are limits of rational multiplicities. Sums of independent copies yield the asserted simultaneous Gaussian triple laws by ordinary multivariate CLT in their respective splittings. No common four-singleton simultaneous distribution with both splits is used.

More generally the two normalized defects \(\delta_C,\delta_D\) can be set anywhere in \(\delta_C^2+\delta_D^2\le\lambda\): assign their coefficients on \(F\) to \(\delta_C/\sqrt\lambda,\delta_D/\sqrt\lambda\) and complete them to an orthonormal pair by two independent scalar coordinates. This disk is **sharp among extensions with the simultaneous marked splitting of \(X,U_i,C,D\)**: \(\langle X,U_i\rangle=\sqrt{1-\lambda}\), and \(U_i,C,D\) are orthonormal in that actual split. Bessel gives \(1-\lambda+\delta_C^2+\delta_D^2\le1\). The result is not an application of Bessel to unrelated rank flags.

## Retaining the earlier edge's original fine/merged and mixed paths

Use \(r_0=(4q_0-1)/3\) from the [old six-anchor repair](quarter-anchor-repair.md), \(q_0=\sqrt2/(24+\sqrt2)\). In an independent private factor keep its singleton residuals \(U_i^{\rm old}\), and replace each outside singleton by
$$
 U_i^{\rm tot}=\sqrt t\,U_i+\sqrt{1-t}\,U_i^{\rm old}.
$$
Both factors have all distinct-label covariances \(r_0\), hence so does this mixture. For the earlier edge's own split use its unit private prototype of fine/merged pairings \(\pm c_0\), where \(c_0=(2\sqrt{46}+\sqrt2)/(24+\sqrt2)>\rho\). Scale this prototype by \(\rho/(\sqrt{1-t}\,c_0)\) and fill the remaining variance privately; this is possible when \(0<t\le1-\rho^2/c_0^2\). It restores the earlier edge's \(\pm\rho\) signs exactly. The old compatible local pair still splits on its factors; the graph part splits simultaneously with either named outside input and both later splits. Thus a path through the earlier singleton, an earlier compatible split, and then the two successive later coordinate splits with carried bits has the asserted common residual splitting. The new splits are orthogonal to the earlier split, which is private. Their normalized defects against the full outside convolution are \(\sqrt t\,\delta_C,\sqrt t\,\delta_D\), since both component pair convolutions have the same norm \(\sqrt{2+2r_0}\).

This preserves the earlier edge's four singleton-pair data and singleton–split comparable/merged data, not all of its incomparable split–split values. It does not construct the later edges' own singleton geometries.

## Exact failure of a completion avoiding the earlier private factors

Suppose a proposed late unit singleton $Y$ does not use any of the earlier edge's private factors, and demand that it be disjoint from two earlier labels with the common prescribed adjacent covariance $\eta=r_0+\rho^2$. No decomposition of $Y$ by latent state or assumptions on its pairings with $C,D$ are needed. The earlier-private factor is independent of every test using $Y$ and the shared graph sector, so the two pairings with the graph singleton inputs are both $\eta/\sqrt t$. Their graph convolution has norm $2\sqrt{1-\lambda}$ and its normalized score is $X$. [Rank-convolution superadditivity](quarter-product-obstruction.md) and rank Cauchy–Schwarz give
$$
     1\ge \langle Y,X\rangle
       \ge \frac{\eta}{\sqrt{t(1-\lambda)}}.
$$
This is false for the stipulated constants. The inequality $3^{306}<2^{485}$ gives $\rho^2>331/970$. Rational brackets for $\sqrt 2$ and $\sqrt{46}$ give $-0.2592<r_0<-0.259$ and $c_0<0.5894$. Consequently $\eta>331/970-0.2592>0.082$, whereas
$$
 t(1-\lambda)\le\left(1-\rho^2/c_0^2\right)(1+r_0)/2
 <\left(1-\frac{331/970}{0.5894^2}\right)\frac{1-0.259}{2}
 <0.082^2 .
$$
The [exact rational controls](../../computations/check_optimal_shared_defect.py), run with Python 3.12.16 and SymPy 1.14.0, verify the displayed brackets, separation and finite cyclotomic unit control. The obstruction is to this specific restored earlier-edge sector when the later label omits its private factors, even if the late flag otherwise mixes the two latent types or the common scalar. One must change the architecture, let the later labels interact with those nominally private registers, or recover more variance slack in the earlier edge. No general six-edge obstruction follows.
