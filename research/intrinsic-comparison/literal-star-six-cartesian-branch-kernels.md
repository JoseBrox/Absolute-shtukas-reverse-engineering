# Zero selected slopes do not certify Cartesian kernel descent for the literal star or six-edge atlas

This tests the **actual sheared flags**, not just analogous two-input rows. The underlying ordinary chart is [CP-262, its 111-mark literal star](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/11ccee38db73bb5d62fbbc7827fcc73203296698/research/intrinsic-comparison/two-orientations-literal-three-star.md), or the literal 207-mark six-edge construction with both split orientations. It does not change either chart's real score or unshifted integral marking. What varies is the choice of genuine two-root native lattice before selecting a branch. The resulting toric countermodel is complementary to, not a contradiction of, the one-root zero-slope criterion.

## 1. A literal native chart whose every recomputed branch has the correct rank table

Let \(A=\mathbf Z_\ell\), \(B=A[z]/(z^N-\ell)\),
\[
 S=B[x,y]/(x^{dM}-z,y^{dL}-z),\quad (M,L)=1,\quad d\ge2,\quad
 X=x^M,\quad Y=y^L .
\]
Select \(X=Y\). The actual selected order is \(T=A[w^L,w^M]\) with \(x=w^L,\ y=w^M,\ w^Q=\ell,\ Q=dMLN\); write \(U=w^{ML}\). This can already be normal, e.g. \(M=L=1\). The generic root selection \(S[1/\ell]\to T[1/\ell]\) is projection to a factor. Indeed the factor \(Y-X\) is disjoint in characteristic zero from its complementary factor, which evaluates to \(dX^{d-1}\ne0\) on it.

For each physical site \(i\) choose \(0\le a_i<d\); require \(\sum_i a_i<d\) for a no-carry whole-word chart. On physical bit 0 use the invariant-to-native factor \(X^{a_i}\); on bit 1 use \(Y^{a_i}\). For the ordinary row \(e_b\) of physical word \(b\), let its actual native vector be
\[
 u_b=f_b^{-1}e_b,\qquad f_b=\prod_{i:b_i=0}X^{a_i}\prod_{i:b_i=1}Y^{a_i}.
\]
Use the same factors on every literal occurrence of the word, including each sign and cyclotomic register copy. This is the coefficient extension of genuine four two-word graded factors, with literal multiplication for both crossed pair splittings. It uses no carry: each exponent in \(x,y\) is below its respective relative root order. Before selecting any branch, each basis change is defined in \(S[1/\ell]\).

On the selected branch all \(f_b\) give the **same** monomial \(U^{\sum a_i}\). Thus the **recomputed** native chart is a uniform scalar twist of the original atlas: its 111 or 207 flags, literal bits and carried marks, all unit block pivots and all specified rank comparisons are exactly the original after coefficient extension. Its single-root site slopes are zero at *every* site. The same branchwise statement about slopes and ranks holds on all generic factors after normalization: \(X/Y\) is a root of unity there, so differences between factors are native units and may be absorbed by a common diagonal basis change in that component. This is not an assertion about images of the *original* marked submodules after branch restriction.

## 2. The genuine sheared mark and an exact local descent criterion

A chart triad at site \(i\) has source \(j\) at the lower bit and two targets \(h,k\) at the upper bit. Use \(h\) for the high target of the chosen singleton orientation, and \(k\) for its low target. In ordinary coordinates its **middle flag** is the sum of the high-target block and the graph of the original status \(c\):
\[
 \langle e_h,\ e_j+c e_k\rangle .
\]
Here \(c=0,1\) in the star and \(c=0\) or a unit in \(\mathcal O=\mathbf Z[\zeta_{30}]\) in the six-edge chart. After factoring out the high target, the actual saturated graph in the native source/low plane has row
\[
        \mathcal H_c=\ker(cY^{a_i},-X^{a_i})\subset S^2 .
\]
Indeed the source has factor \(X^{a_i}\), the target \(Y^{a_i}\), and the common spectator monomial cancels. The source-coordinate map is a **named literal moved-bit cut**: quotient by the actual high-bit block. The independent carries leave this middle graph on its own triad unchanged because its unused physical bits are fixed. Over \(\mathcal O\) use coefficient extension throughout; it is free over \(\mathbf Z\), and any nonzero status is integral and invertible.

If \(c=0\) its graph is already the source line over \(S\), hence no defect. For \(c\ne0,\ a_i>0\) put \(D_i=ML\min(a_i,d-a_i)\). The actual inherited graph on the selected branch is
\[
  w^{D_i}T(1,c)\subsetneq T(1,c)=\mathcal H_{c,T}^{\mathrm{recomputed}},
 \qquad \operatorname{coker}=T/(w^{D_i}).
\tag{1}
\]
To check the kernel before any reduction, view \(S\) as a free algebra over \(B[X,Y]/(X^d-z,Y^d-z)\). Multiplication by \(Y^{a_i}\) in the free \(Y\)-basis modulo \(X^{a_i}\) makes exactly the last \(a_i\) basis terms wrap. It follows that the allowed source coefficient ideal is \((X^{a_i},Y^{d-a_i})S\). On \(X=Y=U\) its image is \(w^{D_i}T\), proving (1); the unit \(c\) does not enter that ideal. The quotient is the actual \(\mathrm{Tor}_1^S(S/(X^{a_i},Y^{a_i}),T)\), via the two exact sequences through the image of the displayed row. Its base \(\ell\)-length is \(D_i\) and all its nonzero base Smith entries are exactly \(\ell\): compare multiplication in \(T\subset A[w]\), and use \(Q-D_i\ge(M-1)(L-1)\) for annihilation by \(\ell\). The source cut sees the whole defect, not merely a subquotient. For \(d=2,\ M=L=1,\ N=1,\ a_i=1\), it misses one \(A/(\ell)\) on each such packet although the selected branch is normal; at odd \(\ell\), both sign branches are normal and the effect does not require wildly ramified gluing between them.

More generally in this model take any two monomial gauges in the rectangular exponent ranges and suppose their selected branch exponents agree. Their bidegree difference must be \(a(M,-L)\) for a unique integer \(|a|<d\). Cancel the common monomial and apply the same formula with \(|a|\), exchanging coordinates or roots as needed. Thus **a genuine nonzero-status image descends exactly if the two bidegrees agree**, although their scalar slopes can agree without this. In the full Cartesian chart with \(0<a_i<d\), both coordinates of \(\mathcal H_c\) lie in the native maximal ideal, so its image in the ambient source/low residue is zero. This is the residue of its *inclusion*, not the dimension of \(\mathcal H_c\otimes k\) as an isolated module. After branch projection the literal image also fails the corresponding residue test, whereas separate recomputation gives the original residue line.

The positive test does not require monomials. In any local order \(S\), with regular gauge factors \(f_j,f_k\) and a nonzero **unit** status, put \(q=f_k/f_j\) in the total fraction ring. The actual graph is \(J(1,cq)\), \(J=\{s\in S:qs\in S\}\). Its two coordinate images are nonzero in the ambient residue on both axes if and only if \(q\in S^\times\): the first nonzero residue supplies a unit coefficient in \(J\), so \(q\in S\); the second then forces \(q\notin\mathfrak m_S\). Conversely a native unit makes the graph an actual split direct summand, makes its literal nonzero-status comparisons (when the status differences are units) exact upon any coefficient base change, and gives zero Tor. This checks the **actual** graph anchor. The scalar zero-slope gate alone neither checks nor implies it.

## 3. Mixed flag kernels on the same real triad

Write \(I=w^{D_i}T\), \(I_0=T\), \(I_c=I\) for \(c\ne0\). These statements also hold after coefficient extension to \(\mathcal O\), where lengths over \(A\) multiply by 8.

* **Same orientation, distinct statuses \(c,c'\).** Modulo the common high target the two recomputed graphs span the whole source/low plane. Their old branch images are \(I_c(1,c)\) and \(I_{c'}(1,c')\). The original unit \(c-c'\) diagonalizes the comparison, so the quotient of the recomputed sum by the old sum is \(T/I_c\oplus T/I_{c'}\). It costs exactly \(D_i\) for each nonzero status, and their intersection is zero in this quotient plane. If their statuses agree, their graph is the same and costs only \(D_i\) if it is nonzero.
* **Opposite orientations.** Label the two physical targets \(e_h,e_k\). The flags have respective high targets \(h,k\); their actual shared generic line in the native chart is \(j+q(c k+c'h)\), using the same physical factor \(q=Y^{a_i}/X^{a_i}\) for both targets. The branch of the true old intersection has ideal \(I\) times this line if either status is nonzero, and the whole line if both vanish. This follows because the source parameter must make both indicated target coordinates integral; at least one unit status imposes exactly the same denominator condition \(s\in J\). The sum has both targets freely and has source ideal \(I_c+I_{c'}\), so its defect is \(D_i\) if both statuses are nonzero, zero otherwise. Thus even the named opposite-orientation comparison, with **unchanged ordinary matching**, can hide an exact joint-intersection loss. Here the transported intersection also equals the intersection of the two transported flags.

These are true mixed operations on the actual middle flags, not an added off-diagonal scalar relation. The quantities are already visible with the original CP-262 pair of opposite common-bit labels on a common-population minority packet (both statuses 1), and in the all-six chart on any ordinary packet where that edge's chosen outer sign has status 1. No arbitrary thresholds or full relative-moment convergence are inferred from these three-row computations.

## 4. Exact marked packet budgets for both atlases

Write
\(\lambda_i=D_i\log\ell/Q=\min(a_i,d-a_i)\log\ell/(dN)\)
when \(a_i>0\), and zero for \(a_i=0\). Normalize by the actual selected coefficient rank times the original chart's displayed rank. Measure one literal middle-step graph defect per packet of the given mark. This is a direct sum over the established support packets, not a sum over arbitrary global cutoff levels. Free sign registers and the rank-eight cyclotomic register in the six-edge chart multiply both raw lengths and the denominator by the same factors.

**CP-262 star.** For each of its 12 quarter singletons, or any one of that singleton's four spectator variants, the common \(x\) site contributes \(sn/3+tn/2=64+372=436\) nonzero-status triads out of base rank \(n=40{,}000\). The private outer site contributes \(vn=1216\) for exactly the two labels with \(\sigma=+\) per edge, and zero for the other two. Hence the charge per mark on edge \((x,y_i)\) is
\[
 \left(\frac{s}{3}+\frac{t}{2}\right)\lambda_x
       +v\,\mathbf1_{\sigma=+}\lambda_{y_i}.
\]
The factor 8 of the three independent sign registers is already cancelled here. Other marks remain diagonal and introduce no packet graph loss in this construction.

**Full six-edge chart.** At each endpoint \(i\) of a specified quarter edge, ordinary selectors give \(sn/2=192\) nonzero statuses. A rich status is 0 for exactly one of the six incidence/other-sign choices at the moved site (hence for two of its twelve moved-site singleton labels, one per moved sign); the other statuses give all \(tn=84\) additional packets. A nonincident mark contributes none at that site. For the same named quarter mark or any of its four literal carries, the charge is
\[
 \sum_{i\in e}
 \left(\frac{s}{2}+t\,\mathbf1_{\text{its rich status at }i\ne0}\right)\lambda_i,
 \qquad n=20{,}000,\ s=.0192,\ t=.0042 .
\]
All 207 recomputed marks and both physically disjoint and adjacent rank comparisons remain those of the original chart; the direct sum of *transported* native graph images has the indicated nonzero composite defect. The formulas cover precisely the listed split, singleton and coordinate carries. They do not identify arbitrary parity or changed-alphabet kernel restrictions.


## 5. What this yields for a real transported prime budget

Summing only the declared quarter packet tests, including their four spectator variants, gives the exact positive linear forms
\[
 C_{\rm star}=48(s/3+t/2)\lambda_x+8v\sum_{i=1}^3\lambda_{y_i},\qquad
 C_{\rm six}=(24s+40t)\sum_{i=1}^4\lambda_i
\]
with their respective masses. These are **transported** graph charges, not the zero-slope signs in the recomputed rank table. Every site is detected by a positive coefficient.

Keep the same base \(B\) at each prime and refine the two relative orders \(m=dM,n=dL\) to multiples \(m'=rm,n'=sn\) by literal root powers. The full Cartesian order is finite free over the old one and the displayed native words, statuses, rows and flags base change before choosing a branch. If \(d'=\delta d\), the inherited shifts are \(a_i'=\delta a_i\). Indeed \(a_i'M'=ra_iM\) and \(a_i'L'=sa_iL\). The branch maps compose as \(w\mapsto w'^{\,Q'/Q}\), so every \(D_i\) scales by \(Q'/Q\) and every displayed \(\lambda_i\) is constant along that local ladder. Therefore **bounded summed actual transported quarter charges** imply uniform prime tightness for these packet defects along nested literal ladders: persistence yields a summable dominating family on all activated primes, and the base depth is exactly one. If whenever the selected normalization has positive cost some \(a_i>0\), its normalization cost is also bounded by \(\frac12\max_i\lambda_i\) by the same two-generator semigroup estimate, hence prime-tight with it. With all \(a_i=0\) these tests cannot detect pure scalar normalization loss, and this is no assertion about arbitrary charts, thresholds, conditioning, changed alphabets, all discarded branches, or the full project price. The zero scalar slopes or the recomputed pair covariances by themselves give no transported-price bound.

The checker forms the true source/high/low matrices and their two-flag sum and intersection HNF before and after the root selection, verifies the corresponding Smith profiles, and counts the original active-selector packets. A finite-rank result or a scalar root comparison alone would not establish these equalities.

[Exact checker](../../computations/check_literal_star_six_cartesian_kernels.py).
