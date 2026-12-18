# Opposite native split biases obstruct a full adjacent two-edge rank calibration

**Scope.** Keep the native coefficient layer of CP113-X / CP121-X and the rank-residual model with carried-bit additivity: adding the independent bit to a three-class mark leaves that mark's auxiliary residual as the only residual in the refined observation. Require the equal-table comparisons and comparable entropy pairings for the observations below. In this regime, even arbitrary noncommuting rank flags cannot realize all native signs on **two** adjacent coordinate edges. The same contradiction holds for a sequence of approximate finite sheets with the stipulated pair limits and uniformly square-integrable score marginals. This is not a theorem against changing the coefficient layer, changing carried-bit composition, or restricting the symmetry/domain. In particular it does not invalidate the one-bias or selected-path constructions.

## 1. Which native requirements are actually compelled

Take adjacent edges \(f=(x,y)\), \(g=(x,z)\), with a fourth independent bit supplying sixteen letters. Write \(C_i^\sigma\), \(\sigma\in\{0,1\}\), for the observation on edge \(i\) which reveals \(x\) always and the other bit only if \(x=\sigma\). Put
\[
 h=\log 2,\quad p=H_{\rm bin}(1/4)/(2h)=1-\tfrac38\log_2 3,\quad
 R=2p(1-p),\quad \rho=p/\sqrt R .
\]
Covariances in this note's coefficient layer are divided by \(h\). The bit coefficient vectors of \(U_f,U_g\) on their own two coordinates are \((p,p)\); those of \(C_f^\sigma,C_g^\sigma\), in common-bit-first order, are \((1,1/2)\), for either bias. The auxiliary split flags have norm \(1/2\), the auxiliary singleton flags have norm \(\sqrt R\), and below **unit** flags mean their rescalings. Bits themselves have zero auxiliary residual. Coefficient and residual comparisons add.

For every \(\sigma,\tau\), the finer observation \((B_y,C_g^\tau)\) determines \(C_f^\sigma\), since it always knows \(x,y\). Its coefficient comparison with \(C_f^\sigma\) is \(1/2+1=3/2\), already the entropy of \(C_f^\sigma\) divided by \(h\). Thus the unit auxiliary comparison of \(C_f^\sigma,C_g^\tau\) is zero, for **all four** choices. The same argument applies to any singleton on \(f\): its coefficient comparison with \((B_y,C_g^\tau)\) is \(p+p=2p\), already its entropy. Swapping \(f,g\) gives all the reverse singleton/split zeros. These implications explicitly use carried-bit additivity; equality of partitions alone would not force an auxiliary comparison if that layer changed when a bit was carried.

The within-edge pair \(C_f^0,C_f^1\) and the adjacent pair \(C_f^0,C_g^1\) have the same table, up to rows and columns:
\[
   \begin{pmatrix}0&0&4\\0&0&4\\4&4&0\end{pmatrix}.
\]
Their coefficient comparisons are \(5/4\) and \(1\), respectively. The adjacent residual is already zero, so the within-edge auxiliary covariance is \(-1/4\), i.e. its **unit** value is \(-1\). The same applies on \(g\). This is the opposite-bias comparison of CP113-Q §3, now only an input to a rank argument, not a scalar Gram assumption.

The own fine singleton is comparable to its split, giving unit auxiliary \(+\rho\) (coefficient \(3p/2\) versus required \(2p\)). The own merged singleton/split table is, up to ordering,
\[
  \begin{pmatrix}0&0&4\\4&4&4\end{pmatrix}.
\]
It equals the table of a merged-side singleton and the adjacent split. The latter has coefficient comparison \(p\) and zero residual. Thus the within-edge merged unit auxiliary value is \(-\rho\) (coefficient \(3p/2\) versus required \(p\)). Finally every same-edge distinct pair of quarter singletons, and every adjacent cross pair having different common-bit values, has table
\(\bigl(\begin{smallmatrix}0&4\\4&8\end{smallmatrix}\bigr)\).
The corresponding coefficients are \(2p^2\) and \(p^2\). Consequently if the common within-edge distinct-label unit covariance is \(r_0\), then all these disjoint cross-edge unit covariances equal
\[
             \eta=r_0+\frac{p^2}{R}=r_0+\rho^2.
\]
These are exactly the finite input tests used below. The [exact table checker](../../computations/check_native_antipodal_tables.py) enumerates the tables without a symmetry assumption about higher products.

### Carried additivity can itself be forced in two familiar regimes

The scoped hypothesis about the lifted \(L=(B_y,C_g^\tau)\) is automatic if its **native lifted coefficient** is the usual \((y,x,z)=(1,1,1/2)\) and the comparison \(C_g^\tau\le L\) and entropy norms are retained. The normalized entropy norm squared of \(L\) is \(5/2\), its coefficient norm squared \(9/4\), hence its auxiliary norm \(1/2\), just as for \(C_g^\tau\). Their comparable total pairing is \(3/2\) and their coefficient pairing \(5/4\). The auxiliary pairing is \(1/4\), saturation of pairwise Cauchy. In their actual pair grid the two auxiliary scores are therefore identical; this proves the asserted carried-bit rule without a separate lift choice. The same argument works asymptotically by small pair-grid norm difference and the covariance Lipschitz estimate of §4.

There is also a total-flag version not requiring advance specification of the lifted coefficient. Let \(B,C,L\) be realized as **actual total rank flags**, where the carried bit and the original mark \(B,C\) are independent at the level of total covariance, \(\langle B,C\rangle=0\). If both \(B\le L\) and \(C\le L\) retain the comparable entropy pairings, and the entropy norm of \(L\) satisfies \(\|L\|^2=\|B\|^2+\|C\|^2\), then \(L=B*C\) as a flag. Indeed \(\|B*C\|^2=\|B\|^2+\|C\|^2\) in an actual pair grid, and
\[
   \langle L,B*C\rangle
        \ge \langle L,B\rangle+\langle L,C\rangle
        =\|L\|^2
\]
forces equality in pairwise Cauchy. This uses rank-convolution superadditivity, not an assumed common triple basis. With bounded norms and these identities only in the limit, the analogous pair-grid norm difference tends to zero. To conclude additivity of subsequent comparisons one still needs the native bit's actual independent scalar/tensor splitting with the relevant marks (or the equivalent coefficient-plus-residual hypothesis above): a formally orthogonal but noncommuting extra flag need not enjoy it. Neither argument removes the need for the named comparability and norm laws.

## 2. Zero complementary-cut defect is actual reduction, not scalar analogy

Work first in an exact finite-rank module over a field. For centered real score flags, the rank covariance is the ordinary dot product normalized by rank in any basis simultaneously splitting the **pair** at hand; equivalently it is intersection-rank layer cake. Any pair admits a common basis over the field. For unit flags \(D,D'\) with covariance \(-1\), equality in ordinary Cauchy in this pair grid means that their scores there are literal negatives. The two flags specify complementary cuts \(A_j,B_j\) at every internal score jump. Their common grading slots are \(A_j\cap B_{j-1}\), with endpoint conventions. No basis simultaneously splitting a third flag has been assumed.

For an arbitrary upper flag step \(K\), the integer
\[
 \delta(K;A_j,B_j)=\dim K-\dim(K\cap A_j)-\dim(K\cap B_j)
\]
is nonnegative; it vanishes precisely when \(K\) reduces the indicated complementary projection. For another score flag \(F\), intersection-rank layer cake gives
\[
 -\bigl(\langle F,D\rangle+\langle F,D'\rangle\bigr)
    =\frac1n\sum_{i,j}\Delta F_i\Delta D_j\,\delta(F_i;A_j,B_j).
\]
One can equally integrate over real cut thresholds for \(F,D\), since the complementary cut is the cut of \(D'\) at the negated threshold, except at endpoints. Positive score jumps give every nontrivial term positive weight. An exact zero thus makes **every actual score step** of \(F\) reduce every complementary projection, and hence makes \(F\) split over the complete grading slots of \((D,D')\). Zero weighted defect does not say all such flags have one common complete basis inside each slot.

Apply this to the antipodal pair on \(f\) and every singleton from either edge: same-edge sums are \(\rho-\rho=0\); adjacent sums are \(0+0=0\). Also apply it to both split flags on \(g\), by the four adjacent zeros. The same applies in reverse. In particular the upper and lower cuts of the \(g\)-pair are stable under every projection of the \(f\)-pair. A projection preserving a subspace and its specified complement commutes with that complementary projection. The two grading decompositions therefore commute and have common slots \(\mathcal V_{ab}\) given by their intersections. All singleton flags reduce those slots. This is a compelled block decomposition, not a Gram hypothesis about all singletons.

## 3. The two-edge contradiction

Use the bias on \(f\) which is fine at \(x=0\), and the bias on \(g\) which is fine at \(x=1\). Let \(U_1,U_2\) be the two fine singleton flags of the former and \(V_1,V_2\) the two fine singleton flags of the latter. All four cross pairs are disjoint. Let \(\ell=(1+r_0)/2\); the two half-convolutions have squared norm \(\ell\) because their inputs split in each pair. Their positive fine signs imply \(\ell\ge\rho^2>0\) by rank-convolution superadditivity and Cauchy. Normalize them:
\[
   X=(U_1*U_2)/(2\sqrt\ell),\qquad
   Y=(V_1*V_2)/(2\sqrt\ell).
\]
The two inputs of each half-convolution split slotwise from §2, so the half-convolutions reduce the same slots. Inside each slot \(X,Y\) admit a common pair basis. Thus \(X,Y\) and the two chosen split marks do have an actual common grid for this calculation. By scalar additivity in these specified splittings, \(X\) pairs with the two chosen unit splits by \((\rho/\sqrt\ell,0)\), and \(Y\) by \((0,\rho/\sqrt\ell)\); the two splits are orthogonal. Subtract these two scalar projections in the common grid and apply Cauchy:
\[
                   \langle X,Y\rangle\le 1-\rho^2/\ell .
\]
Double rank-convolution superadditivity against the four disjoint inputs instead gives \(\langle X,Y\rangle\ge\eta/\ell\). Hence
\[
       \eta\le\ell-\rho^2,\qquad
       \rho^2\le\ell,\qquad
       \eta=2\ell-1+\rho^2.
\]
Together these imply \(3\rho^2\le1\), whereas \(\rho^2=p/[2(1-p)]>1/3\), since \(p>2/5\) follows from \(3^5<2^8\). In particular neither adjusting \(r_0\) nor replacing the private palettes can help if these exact native input constraints all stay in place. No simultaneous scalarization of the four singleton labels has been used.

## 4. Stability for approximate finite sheets

Suppose a sequence of finite-rank flags has the unit norm and comparison limits of §1; assume uniform \(L^2\) tails of the score marginals. For Gaussian-normalized sheets this tail assumption follows from their weak Gaussian limits and convergent second moments. First replace each almost-antipodal \(D'\) by the actual negative of \(D\) in their pair grid. The norm of the change tends to zero since \(\|D+D'\|^2\to0\) there. We use this basic Lipschitz observation repeatedly: if \(F,G\) co-split, the difference of their pairings with a third \(H\) has magnitude at most \(\|H\|\|F-G\|\), even if \(H\) does not co-split with them. Use \(F=G*(F-G)\) and \(G=F*(G-F)\) in the actual pair grid and apply rank-convolution superadditivity and pairwise Cauchy. Thus all tested pair limits are unchanged by the antipode replacements. By §2 the integrals of the relevant nonnegative cut losses tend to zero.

The half-convolutions \(X,Y\) can be formed on the original sheets without any grading repair of the singleton flags. Their norms are asymptotically one after the stated normalization (or normalize each stage). The same fine-sign lower bound makes \(\ell\ge \rho^2>0\). Their pairings with each of the four split flags already have the projection limits of §3. For example
\[
 \langle X,D^+\rangle\ \ge\ (\langle U_1,D^+\rangle+\langle U_2,D^+\rangle)/(2\sqrt\ell);
\]
the analogous bound for \(D^-\), and the nonpositive sum for \(X,D^+,D^-\) by §2, squeeze \(\langle X,D^+\rangle\) to the indicated average. This also applies to the zero comparisons and to \(Y\). The four disjoint input comparisons give \(\liminf\langle X,Y\rangle\ge\eta/\ell\). The new split marginal tails stay controlled, and those of \(X,Y\) are uniformly \(L^2\)-controlled because in the two constituent pair grids they are normalized sums of two uniformly \(L^2\)-tailed scores, with \(\ell>0\).

Only the **two split gradings** must now be repaired. Fix a bounded interval and a finite mesh, and choose one threshold in each cell for each of the two main split flags (opposed thresholds for their respective antipodes). Choose thresholds independently between the two grids. The expected sum of the finitely many required **normalized** cut defects tends to zero, since each is bounded in expectation by the integrated cut loss divided by the product of the two cell lengths. Include upper and lower defining \(g\)-cuts tested against each \(f\)-cut. This gives deterministic choices with total defect \(o(1)\), avoiding the actual score levels.

Write \(A_a,B_b\) for the resulting \(f,g\) grading slots. For a subspace \(K\), the map \(v\mapsto P_av\bmod K\) from \(K\) to \(V/K\), with \(P_a\) the cumulative \(f\)-projection, has rank exactly the cut deficit. Intersect its kernels over the cutoffs: the resulting subspace is precisely \(\bigoplus_a(K\cap A_a)\), of codimension in \(K\) at most the sum of these deficits. For a \(g\)-slot \(B_b\), an intersection of an upper and a lower \(g\)-cut, its deficit against \(P_a\) is at most the sum of those for the two larger cuts; the quotient by \(B_b\) injects into the direct sum of their two quotients. Thus \(W=\bigoplus_{a,b}(A_a\cap B_b)\) has relative codimension \(o(1)\). It reduces both coarse split grids, which commute **on this repaired subspace**. No claim of exact reduction on the original sheets follows from asymptotically small loss.

On \(W\) keep the two coarse split flags and their exact opposite scores, and merely restrict suitable bounded approximants to \(X,Y\) by taking intersections of their cuts with \(W\). No singleton-cut repair is required. At fixed bounded mesh every normalized cut rank for these finitely stepped scores changes by \(o(1)\) on restriction, since the loss in any intersection is at most the codimension of \(W\), and the denominator \(\dim W\) differs relatively by \(o(1)\). Pairing changes by \(o(1)\) via layer cake, including the centering terms. Before restriction the step approximants can be chosen \(L^2\)-close to the original scores, using clipping to the bounded interval, a bounded mesh and the uniform tails; compare their pairings by the compatible perturbation estimate. Letting the mesh size tend to zero and the bounded interval grow, a diagonal selection makes all pair and norm limits persist on the repaired sheets.

For completeness the contradiction on these repaired sheets does **not** presume that the restricted \(X,Y\) split with the two repaired split gradings. Instead define \(H=D_f^+*D_g^-\) in their actual common grid, with literal opposite \(H^-=D_f^-*D_g^+\) in that grid. Then \(\|H\|\to\sqrt2\). Superadditivity against \(X\), applied to both \(H,H^-\) as these convolutions, squeezes \(\langle X,H\rangle\) to \(A=\rho/\sqrt{\ell}\) by the same nonpositive-sum argument, and squeezes \(\langle Y,H\rangle\) to \(-A\). The pair-grid Lipschitz bound between \(X,Y\) now gives
\[
 2A\le \sqrt2\limsup\sqrt{\|X\|^2+\|Y\|^2-2\langle X,Y\rangle},
 \qquad\text{so}\qquad
 \liminf\langle X,Y\rangle\le 1-A^2.
\]
Combine with the independently transferred lower limit \(\eta/\ell\) to obtain the same contradiction as in §3. Every approximation estimate was in normalized ranks; no approach to a limit implied exact simultaneous gradings before the repair.
