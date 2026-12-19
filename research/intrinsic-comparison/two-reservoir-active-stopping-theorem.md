# An exhaustive stopping theorem for two-reservoir active orbits

Consider the fixed [292-mark, rank-four active chart](active-overlap-cone-and-seventh-orbit.md), not growth of all conceivable common observations. A **reservoir** is a physical output fiber of size at least two; all other fibers reveal their word. There is **no** new six-member, named-ray physical orbit with at most two reservoirs in the linear-literal-center active family below. In fact, for every eligible new orbit, its single specified base partition already fails against the old marked chart: extending the proposed grade equivariantly is not needed for the contradiction. This includes exchanged reservoirs, all nonnegative amplitudes in the old five-sector class, and arbitrary extra old-invisible fill admissible in that family. The old 292 themselves are not a claimed maximum outside this scope.

## 1. Precise active and equivariance scope

Use the usual word square \(A,B\in\{++,+-,-+,--\}\) (that order in each block), \(J=J_A+J_B\). For the base \(A\)-flag the tested pure ray is \(B_0\). Its physical partition must be invariant, up to renaming output labels, by the other block's full \(S_3\) and this block's tested-ray stabilizer \(C_2\). Its two other local phases and exchanged arm must give six distinct physical partitions; the old charts transport the grade and its labels accordingly. This excludes an orbit on unrelated receiver tags, an orbit of a different stabilizer type, and merely repeated copies of one partition. The two large fibers may be permuted. No requirement of stationary compatibility with every private projector is imposed.

The proposed actual grade has centered literal part \(xJ_A+yJ_B\), the same local private ray \(\chi_{A,\xi}\) with a nonnegative sector amplitude, and a centered scalar fill independent of the private factor. A full orbit construction would share and transport the new amplitude and fill across phases and arms. The stronger base test below does not assume these other five proposed grades exist. It retains the old chart’s transported amplitudes, fills and phase labels, and the specified base grade’s pairings against them. The fill has zero pairing with the privately constant old 250, in particular with the disclosed old incidence residuals and older nonlinear fills; it may pair with the old antisymmetric fills of \(T\) and \(R_7\). The old physical tensor cuts and the comparison grids are those in the seven-orbit construction. Thus the literal part pairs with the old 240 rows of [the exact catalogue](../../computations/check_invariant_nonlinear_word_scores.py) by
\[
             x(a+p c)+y(b+p d),\qquad p=1-\tfrac38\log_2 3 .
\tag{1}
\]
Here \((a,b,c,d)\) is the corresponding old row vector. The proof uses (1) rather than assuming it for arbitrary newly coupled grades. It never uses the sign or monotonicity of \(x,y\) as an exclusion. For the private terms we use the exact same-ray/different-ray coefficients \(+1,-1\) and zero across arms, computed in primitive paired-ray bases. The argument does not require the proposed amplitude to vanish off the old five sectors. Any more finely varying amplitude that retains those comparison formulas and the separations/orthogonality above is also subject to the exclusion.

The actual comparison of physically comparable partitions is the smaller partition entropy. Comparison values are invariant under physical row/column table isomorphism (and swapping axes). Every proof below is either such an equality, the comparable rule, or a Cauchy bound in the disclosed common grade sectors. No global bilinearity between arbitrary unrelated flags is needed.

## 2. Completeness of the physical census

The stabilizer splits the sixteen words into six cell orbits of sizes \(1,3,1,3,2,6\): distinguish \(A=++\), the other tested-ray-positive \(A\)-word, and the two tested-ray-negative \(A\)-words, and cross these with \(B=++\) or any other \(B\). If the two reservoirs are individually stable, assign each cell to revelation or to one of the two reservoir labels, then forget reservoir names. For a single reservoir there are 64 masks, giving 62 distinct partitions (a size-at-most-one reservoir is full revelation).

If the two reservoirs are exchanged, their permutation action is a nontrivial homomorphism \(C_2\times S_3\to C_2\). Any character involving the spectator \(S_3\) sign is impossible: each word stabilizer contains a spectator transposition, which would exchange the reservoirs while fixing a word in their union. Therefore only the tested \(A\)-swap can exchange them. The union is contained in the tested-ray-negative cells, and each selected such cell is split in two, with the two signs unique up to orientation. Selecting only the size-two cell gives singleton labels instead of reservoirs. Selecting just the size-six cell gives one partition; selecting both gives two relative orientations. These exhaust exactly three genuine exchanged-reservoir partitions. An [independent arbitrary-fiber checker](../../computations/check_two_reservoir_final_witnesses.py) also enumerates the orbits of all \(2^{16}\) possible subsets and reproduces the same exact list without starting from the six-cell decomposition.

| Physical scope | Distinct partitions | Old or constant | Not six-member | Excluded by old 240 rows | Exceptions |
|---|---:|---:|---:|---:|---:|
| At most one reservoir | 62 | 4 | 13 | 44 | 1 |
| At most two reservoirs | 305 | 13 | 27 | 257 | 8 |

Counts are base orientations, not orbit counts modulo the whole chart group; the three local phases and exchange are used to recognize the physical orbit size. Only the base orientation enters the old-row equations; independent-pair equations are unnecessary. Old/constant is removed before the genuine-six test. The [exact old-row certificate](../../computations/check_two_reservoir_old_gate.py) has no floating-point comparison. The full-joint comparable row gives \(y=H/2-x\). Every further comparable or equal-table test of the **base orientation alone** against the old 240 yields \(Ax+B=0\) with \(A\) affine in \(p\); the coefficient \(B\) uses exact linear combinations of partition entropies and their products with \(p\). If \(A\) is identically zero the certificate rejects only when its rational interval for \(B\) avoids zero. Otherwise every proven nonzero \(A\) supplies a closed rational enclosure for \(x=-B/A\), and the checker rejects only when these intervals have empty intersection. It encloses logarithms by the elementary positive atanh series and exact geometric tail. It does not infer nonvanishing of a polynomial in logarithms from formal independence, or interpret failure to reject as existence. Full table canonization is equivalent to row/column permutation: after ordering equal-size nonsingleton rows, singleton rows are exactly recorded by their count in each column, because each has a sole entry equal to one.

## 3. All eight exceptions are impossible in the complete 292

Use \(H_i\) for the corresponding old orbit entropy, \(H_T=4-(11/16)\log_2 11\), \(H_7=27/8-(5/8)\log_2 5\), and \(H\) for the candidate. A partition's key renames its labels by first occurrence, as in the actual table checks.

1. **0000012340005000**, the only new one-reservoir exception. It has entropy \(H_T\). The full-joint comparison pins \(x+y=H_T/2\), so its literal comparison with every old \(R_7\) is \(C=H_TH_7/4\), without requiring \(x=y\). It is physically coarser than \(R^A_{7,\xi}\). Each of the other five pair tables with the \(R_7\) family is the already fixed table \((T^A_\xi,R^A_{7,\xi'})\) for distinct rays. It has required value \(H_T H_7/4\): the old \(T\) and \(R_7\) private supports are disjoint, and the two old antisymmetric fills are orthogonal. Write \(E\) for the candidate's fill correlation with \(R_7\) on the same arm, and \(W\) for its scaled private overlap with \(R_7\) on the same ray. An opposite-arm comparison gives \(-E=0\) after subtracting the literal value. A different same-arm ray gives \(E-W=0\). Therefore the same-arm same-ray comparison is still \(H_T H_7/4\), strictly below the required \(H_T\). There is also a quantitative obstruction. Relative to the fixed literal value, the three types of comparisons (same ray, different ray on the same arm, opposite arm) are \((E+W,E-W,-E)\), whereas their targets are \((D,0,0)\) with \(D=H_T-C\). The linear combination of the three offsets with weights \((1,1,2)\) vanishes identically; the combination of the targets equals \(D\). At least one absolute comparison error is therefore \(\ge D/4>1/5\), since \(H_T>8/5\) and \(H_7<2\) follow from \(11^{55}<2^{192}\) and \(5^5>2^{11}\). The coefficient \(1/4\) is optimal for the unconstrained two-variable affine model (take \(E=D/4,W=D/2\)), not necessarily for realizable grades. For intuitive verification of the alias: the two five-word reveal sets for this candidate and \(T\) meet the relevant six-word reveal sets in exactly one word, and the table of two one-reservoir partitions is determined by their reveal sizes and overlap.

2. **0111122231114111** and **0111123401110111**. The first is physically coarser than the old marked joint of the \(B\)-quarter \(++\) with both \(A\)-bits, the second than the old joint of the \(A\)-quarter \(+-\) with both \(B\)-bits. These impose \(2x+2py=H\) and \(2px+2y=H\), respectively. Hence their literal coefficients are respectively \((H/2,0)\), \((0,H/2)\). Both are coarser than same-ray \(R_7\), so their required hidden comparison is \(H(1-H_7/4)\). The candidate hidden squared norm is \(H-H^2/2\), the old \(R_7\) hidden squared norm \(H_7-H_7^2/4\). The exact interval test proves
\[
       (H-H^2/2)(H_7-H_7^2/4)<H^2(1-H_7/4)^2 .
\]
Equivalently, after factoring the positive common factor \(H(1-H_7/4)\), the violation is \(H>4H_7/(4+H_7)\). This violates Cauchy regardless of amplitude location or allowable fill correlations.

3. **0111123450006000** and **0123400054446444**. In each, an old \(B\)-quarter \(++\) and one marked cross quarter give equal tables, hence \(2py=p(x+y)\) and \(x=y=H/4\). Each has the same physical pair table with the first literal \(A\)-bit as the incumbent \(U^A_{5,\xi}\). The incumbent pairs with that bit at \(1\), whereas the new mark would pair at \(H/4<1\). These witnesses are independent of every active-private amplitude.

4. **0123044450006000** is the [previous saturation countertest](active-overlap-cone-and-seventh-orbit.md#3-an-overlap-saturation-obstruction-from-the-complete-existing-table). The two positive split aliases pin \(x=y=H/4\); the candidate–\(Z\) table is the old \(U_6\)–\(Y\) table. After removing the literal part its required comparison with the \(Z\) residual is the product of their entire hidden norms, forcing the candidate residual to be precisely the corresponding scalar multiple of the \(Z\) residual on the double-middle sector. But the physically coarser \(T\) needs a strictly positive hidden part, and its bottom private support and old fill pair at zero with that residual. Equivalently, writing the candidate pairing with \(Z\) in the actual same-ray private and orthogonal fill coordinates, equality in Cauchy forces all candidate hidden norm into that one amplitude direction.

5. **0123444450006000**. It refines the old \(A\)-quarter \(+-\), whose comparable value \(2p\) pins \(x=1\) by (1). Thus \(y=H/2-1\). It also refines \(T\), requiring hidden comparison \(H_T(1-H/4)\), while the exact intervals give
\[
  \bigl[H-2(1+(H/2-1)^2)\bigr](H_T-H_T^2/4)
                 < H_T^2(1-H/4)^2 .
\]
Here the hidden squared norm factors as \((H-2)(4-H)/2\); the displayed strict inequality simplifies to \(H<16/(8-H_T)\). Once again Cauchy excludes the comparison.

6. **0123444456667666**. This refines the first literal \(A\)-bit, so \(x=1\), and the old nonlinear \(X^A_\xi\), which has center \(\xi+(H_X-1)J_B/2\). Its comparison with \(X^A_\xi\) in the declared old-invisible family is \(1+(H_X-1)y\), strictly below the required \(H_X\) since \(H_X>1\) and \(y=H/2-1<1\). This is a comparable-row failure against the old 250, not a prime-dependent private defect.

All physical identities and strict logarithmic inequalities of this section are checked in the [second certificate](../../computations/check_two_reservoir_final_witnesses.py). Its comparison assertions use an independently exhausted universe of reservoir fibers; the algebra above supplies why those few precise table identities force the impossibilities. In the Cauchy arguments one can apply ordinary \(L^2\) Cauchy separately to the shared sector amplitude and to the fill, then combine the two by the two-coordinate Euclidean inequality. There is no assumption of a simultaneous diagonalization of incompatible ray flags.

**Boundary.** This is a stopping theorem for the tested named-ray family with one or two ambiguous outputs, not a global cap on the shared integral geometry. New candidates within the same center/comparison scope must introduce at least three nonsingleton fibers, or change the stabilizer/orbit type. Candidates that pair nontrivially with the old incidence residuals/fills or change the physical transport can escape the hypotheses, not the proof. In particular there is no assertion that finite numerical matching, native receiver transport, or arithmetic descent becomes automatic for such candidates.

## 4. A smaller witness for the one-reservoir survivor

The first exception in §3 already fails on four old marks: the full literal joint,
the same-ray $R_7^A$, the exchanged same-ray $R_7^B$, and a reveal-five
$T^B$ on a different ray. The full joint fixes the literal value $C$.
The candidate is coarser than $R_7^A$ and shares one singleton with $R_7^B$.
The latter table aliases the old pair $(T^B,R_7^B)$, which shares one singleton
and has the same two reveal counts. Its hidden comparison is zero by the old
disjoint private supports and orthogonal fills. The two comparisons thus
require $C+E+W=H_T$ and $C-E=C$, so $E=0$ and $W=D$.

Put $N_T=H_T-H_T^2/4$ and $N_7=H_7-H_7^2/4$. The joint moment gives
$x+y=H_T/2$ and hence the new hidden squared norm is at most $N_T$.
The old $R_7$ private mode has squared norm $2N_7/3$. Thus
$|W|\le\sqrt{2N_TN_7/3}<D$ by Cauchy. More precisely, the two errors
sum to $W-D$, and at least one absolute error exceeds $1/50$:
the [independent exact certificate](../../computations/check_two_row_reservoir_witness.py)
checks $D>1/25$ and $2N_TN_7/3<(D-1/25)^2$ along with the physical table
identity. The three-row witness remains stronger numerically and does not
use this private norm bound. This smaller witness does not alter the
stopping theorem's scope.
