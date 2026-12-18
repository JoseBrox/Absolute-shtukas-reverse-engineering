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

Suppose a sequence of finite-rank flags has the unit norm and comparison limits of §1; assume uniform \(L^2\) tails of the score marginals. For Gaussian-normalized sheets this tail assumption follows from their weak Gaussian limits and convergent second moments. First replace each almost-antipodal \(D'\) by the actual negative of \(D\) in their pair grid. The norm of the change tends to zero since \(\|D+D'\|^2\to0\) there. If \(F,G\) co-split, the difference of their pairings with a third \(H\) has magnitude at most \(\|H\|\|F-G\|\): use \(F=G*(F-G)\) and also its reverse in the grid, then rank-convolution superadditivity and pairwise Cauchy. Thus all tested pair limits are unchanged by the antipode replacements. All relevant nonnegative integrated cut losses from §2 tend to zero.

Fix a bounded score interval, a finite mesh of subintervals, and choose one cutoff in each cell for each marked flag (opposed cutoff signs for an actual antipode). Choose them independently for distinct flags/indices. The expected sum of all required **normalized** cut losses tends to zero, because each one is bounded in expectation by the integrated loss divided by the product of the two cell lengths. Include both the upper and lower defining \(g\)-cuts tested against each \(f\)-cut, and all singleton steps against both grids. With finitely many such terms there is a deterministic choice where their sum tends to zero. Complementary cuts can be selected off the finite score levels.

Here is the rank repair for these coarsened grids. If \(P_a\) are the cumulative complementary projections for an \(f\)-grid, the codimension in \(K\) of \(\bigoplus_a(K\cap A_a)\), for its slots \(A_a\), is at most the sum of its cut deficits: the map \(v\mapsto P_a v\bmod K\) has rank exactly its deficit, and the intersection of all the kernels consists of the vectors whose slot components belong to \(K\). For each \(g\)-slot \(B_b\), an intersection of a cumulative upper and a cumulative lower \(g\)-cut, its deficit against \(P_a\) is at most the sum of their two deficits. Indeed the map \(B_b\to V/B_b\), \(v\mapsto P_a v\bmod B_b\), embeds into the two quotient maps for those larger spaces, and rank is subadditive for a tuple of maps. Thus \(W=\bigoplus_{a,b}(A_a\cap B_b)\) has codimension \(o(n)\). It reduces both coarse grids. Restrict to \(W\); any chosen singleton cut \(K\) loses at most \(o(n)\) on restriction. Its inherited grid deficits cannot increase, by the same quotient-map description. The two coarse grids now commute. A second repair, using the sequential argument below, gives \(\bigoplus_{a,b}(K\cap A_a\cap B_b)\) with another codimension \(o(n)\). The replacements are nested flag steps.

In the last kernel argument, joint reduction may equivalently be obtained **sequentially** to avoid identifications of kernels of intersecting grids. First put \(K_A=\bigoplus_a((K\cap W)\cap A_a)\). For a \(g\)-projection \(Q_b\) commuting with the \(f\)-grid, \(Q_b(K_A)\) lies in the span of the corresponding \(f\)-slots, but its loss modulo \(K_A\) is at most \((\text{number of }f\text{-slots})\) times the deficit of \(K\cap W\) against \(Q_b\). In each \(A_a\), for sources in \(K\cap W\cap A_a\), the quotient \(W\cap A_a/((K\cap W)\cap A_a)\) embeds in \(W/(K\cap W)\), and \(Q_b\) preserves \(A_a\). Sum these bounds across the finitely many slots and then reduce \(K_A\) over the \(g\)-grid. This proves the asserted codimension bound and gives the common-slot intersection formula without assuming that the first kernels are stable under the other grid.

Score quantization on a bounded mesh changes marginals in \(L^2\) by at most the mesh plus the tails; use separate exact compatible pair perturbations to compare each covariance. At fixed mesh and bounded scores, all replacements on \(W\) change normalized intersection ranks of boundedly many cut pairs by \(o(1)\), since replacing a subspace by one of codimension \(k\) changes any intersection dimension by at most \(k\); normalizing by \(\dim W\) instead of \(n\) adds \(o(1)\). The layer-cake expression therefore changes each bounded score covariance by \(o(1)\), including the mean-centering terms. Taking successively finer bounded meshes, then removing truncation (or diagonalizing), produces flags in a true common grading of the two split pairs, with all the stipulated covariance limits. They need not satisfy comparison equalities exactly at intermediate stages. In these repaired flags scalar projection and double convolution give the inequalities of §3 up to errors tending to zero (one can directly subtract the projections onto both nearly orthonormal split directions in their common grid). This reaches the same contradiction. Approximate rank losses do not force exact common gradings on the original finite stages, only on the repaired large-rank approximants.
