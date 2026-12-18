# One literal Beal root across 2 and 3: exact protection, nested support, and carry

**Status.** Gives a common finite *scalar* protective presentation over the same integral projective/real-opposition chart, with sharp conditional degree and explicit native versus cross-prime conductors. Exact successive receiver deletions and root carry force enlargements. This does not identify the two slope rows, arbitrary ramified canonical scalars with integral Witt lifts, or prove the source arithmetic height inequality.

**Source and dependencies.** OpenAI, *Beal's conjecture and primes of order three*, pin d8a83e95f2784780115951f4e26343f0de305676 (raw SHA-256 186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a), especially [original cover and flags](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L722-L829), [actual slot profiles](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1154-L1217), and [compatible Witt roots and readings](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1418-L1510). We use the [real and arithmetic opposition chart](openai-beal-shared-opposition-chart-and-native-two-jet-boundary.md), its [finite protective closure](openai-beal-protective-linked-orders-and-successor-ports.md) and the [minimal native one-prime presentations](openai-beal-successive-witt-restrictions-and-root-tower.md). The literal scalar test is the actual \(Y_2=0,w=0\) restriction. Native one-prime exact kernel calculations are reused, not replaced with independent scalar approximations.

## 1. A common literal root of sharp degree 13

Write \(f_p(Z)=p-(p-Z)^p\), \(F=f_2,\ G=f_3\) (monic signs are immaterial), and \(S=Z^2,\ P=F^2(Z+2),\ Q=G^2\). At \(2\) the simultaneous scalar source profile for \(D\) and \(X\) uses widths \((2,2,1)\): with the **literal** generator \(Z=\xi_1\), these lower/middle/last receivers are cut out by \(F^2,Z^2,Z+2\). At \(3\) their joint width is \((2,2)\), cut out by \(G^2,Z^2\). Thus the marked local presentations are completions of
\[
 L_2=\mathbb Z[Z]/SP,\qquad L_3=\mathbb Z[Z]/SQ,
 \quad S_0=\mathbb Z[Z]/S .
\]
Here \(S_0\) names the shared exact zeroth/conormal receiver of the symbolic root (the same parameter, not an identified \(2\)- and \(3\)-adic completion). Their source profile cuts are the appropriate polynomial subproducts. For a good prime use the one-slot quotient \(S_0\) with \(Z\) mapped to that prime's \(\xi_0\), not an unnecessary refinement to \(\xi_1\).

The literal common algebra is
\[
 L=\mathbb Z[Z]/SPQ.
\]
All the indicated maps are honest ring quotients. \(P,Q\) are rationally coprime. Any competing finite rational algebra with **one fixed element** mapping to these literal native \(Z\)'s and these full local marked algebras has rank at least \(13\): the rational minimal polynomial of that element must be divisible by \(SP,SQ\), hence by their least common multiple \(SPQ\). The local divisibilities hold even over \(\mathbb Q_p\) since each factor is the actual separate center/width from the native presentation; monic division descends the divisibilities to \(\mathbb Q\). Degree \(13\) is attained. This is not the rank minimum for nonlinear gauges, unrelated local roots, or data not retaining the literal parameter.

**Same real opposition chart.** Let \(\mathcal G\) carry the primitive projective \(D\) and \(X\) fibre graphs over the common rank-two opposition \(R^2=-BC\), with the monic real extension \(Y^3=W,\ Z_{\mathrm{arch}}^3-3YZ_{\mathrm{arch}}-Q'=0\) and its positive marks. Take the finite flat closure of the generic fibre graph if both raw covers are included at 2: one can form the image of the finite normalization of the reduced generic marked fibre product in the product of the projective targets, over the Dedekind integer base, and then attach the monic rank-nine real extension over the opposition order. Its finite flatness there is as in the protective-closure construction; do not use the raw vertical line at 2. Tensoring \(L\) or any successor below with \(\mathcal G\) keeps both archimedean roots and the actual branch/projective restrictions on the same marked base. The new scalar \(Z\) is **not** \(Z_{\mathrm{arch}}\). This tensor-marked statement means scalar evaluation in the native jets and marked geometric evaluation in their genuine projective/metric factors; it does not assert an integral canonical scalar embedding of every ramified algebraic coefficient into \(A_{\inf}\). Relative module effects below tensor unchanged; unrestricted mixing of geometric marks is outside the rank minima.

## 2. Saturation and sharp ranks for nested support

The full cross-prime fibre product with this same exact shared receiver is \(E_2=L_2\times_{S_0}L_3\). There is an exact sequence
\[
 0\to L\to E_2\to\mathbb Z[Z]/(P,Q)\to0.
\]
Indeed for a compatible pair choose polynomial lifts, subtract and divide by \(S\), then reduce modulo \((P,Q)\). Changing lifts does not change the resulting class, every class occurs, and class zero means the lifts can be made equal. Thus the additional conductor here is cross-prime, **not** a change to the native one-prime lengths (which remain \(8\) for the joint \(2\)-chart and \(4\) for the joint \(3\)-chart).

The cross-prime cokernel has nontrivial Smith invariant factors \(68,292500368\). To see the local exponents, first \(|\operatorname{Res}(F,G)|=34\), \(|G(-2)|=122\), and \(|\operatorname{Res}(P,Q)|=34^4 122^2\). At \(2\) only the simple \(G\)-root reducing to zero meets \(P\). Its lifted root \(a\) satisfies \(v_2(a)=3\), so \(v_2(P(a))=3,\ v_2(P'(a))=2\). On the doubled root the matrix of multiplication by \(P\) is triangular with diagonal \(P(a)\) and off-diagonal \(P'(a)\); the two orders are \(2,4\). At \(17\) the common simple root is \(-4\) mod 17; \(F(a)\) has order one by the resultant and the other primitive factors are units there. This gives orders \(1,3\). At \(61\) the common simple residue is \(-2\) from the linear factor; derivative of \(P\) is a unit while \(P(a)\) has order one, giving \(0,2\). There are no other primes. In particular even literal common-root interpolation can add a conductor at *good* primes 17 and 61 without asserting any extra native receiver there. Exactly two extra additive generators are necessary and sufficient to saturate \(L\) to \(E_2\).

**Exact nested restriction formula.** Suppose retained factors are \(A_i=Z^{u_i}P_i'\) with \(P_i'\mid P\) on branch 2 or \(P_i'\mid Q\) on branch 3, \(0\le u_i\le2\), and put \(S'=Z^{\min(u_2,u_3)}\). In the new recomputed fibre product over \(S'\), the image of \(E_2\) has exact defect
\[
 \frac{S'(\mathbb Z[Z]/S)}{(A_2,A_3)(\mathbb Z[Z]/S)}.
\tag{1}
\]
Take any representatives for the retained pair. Their difference is in \(S'\) modulo \(S\). Lifting back to the old orders changes the two representative residues by the ideals \((A_2)\) and \((A_3)\) in the shared receiver, and these are exactly the allowed changes; any difference in \(S'\) occurs. Thus (1) measures *actual* exact liftability, not dimension-count speculation.

* Both genuine \(D\) cuts replace the shared \(Z^2\) by \(Z\). Their factors are \(ZP,ZQ\). Now \(P(0)=8,\ Q(0)=576\), so (1) is \(\mathbb Z/8\). In particular the retained pair \((Z,0)\) agrees at the ordinary common value and still has no inherited lift.
* If the shared receiver is removed entirely on side 2 and kept on side 3, then (1) is \((\mathbb Z[Z]/Z^2)/(P)\), with Smith factors \(4,16\) since \(P(0)=8,\ P'(0)=-28\). In the opposite direction multiplication by \(Q\) gives factors \(144,2304\) since \(Q(0)=576,\ Q'(0)=-1296\). These are induced-chart obstructions to sharing the exact old receiver, not statements that the native individual projectors fail.

The **minimal rank repairs** in this literal scalar model are now exact. Replace \(E_2\) by \(E_1=L_2\times_{\mathbb Z[Z]/Z}L_3\), of rank \(14\), to protect the simultaneous \(D\) cuts, or by \(E_0=L_2\times L_3\), of rank \(15\), to allow deletion of a shared receiver on only one side while the other side keeps it. Both are saturated in their respective rational spans inside the full product; for \(E_1\) the simultaneous \(D\) lift condition is already the recomputed one, and \(E_0\) allows independent restrictions. To prove minimality, rationally split off the coprime \(P,Q\) factors, which any extension contains by the old idempotents. In the remaining pair of dual-number factors \(\mathbb Q[Z]/Z^2\) any intermediate subalgebra containing the diagonal consists exactly of pairs whose difference lies in an ideal of that algebra (subtract the diagonal; multiply by diagonal elements). The only ideals are \(0,(Z),(1)\), giving \(E_2,E_1,E_0\) rationally. Saturation gives the maximal integral representatives of those ranks. The original rank \(13\) fails the \(D\) cut by \(\mathbb Z/8\); rank \(14\) still fails the one-sided removal, already at the retained common **constant** since \(P(0)\) or \(Q(0)\) is a nonunit. This ranks actual lift models preserving the old literal factors. It is not a claim about changing the coefficients independently by local gauges. Over the common real-chart module these are the same exact lift obstructions, tensored with the marked base rather than erased by retaining only an archimedean average.

## 3. The genuine carry after further root refinement

Refine both primes to a common declared depth \(h\ge2\), retaining the same actual slot profiles. Define \(f_{p,r}(Z)=p-(p-Z)^{p^r}\), including \(f_{p,0}(Z)=Z\), and put
\[
 P_h=f_{2,h}^2 f_{2,h-1}^2 f_{2,h-2},\qquad
 Q_h=f_{3,h}^2 f_{3,h-1}^2.
\]
These are exact native protected orders in the refined root \(Z=\xi_h\). They are rationally coprime: for positive \(r\) the Eisenstein polynomial degrees \(2^r,3^s\) cannot agree, and a possible linear factor at depth 2 belongs only to the \(2\)-chart. The sharp common literal \(Z\)-degree is now \(2\cdot2^h+2\cdot2^{h-1}+2^{h-2}+2\cdot3^h+2\cdot3^{h-1}\). At depth \(2\) it is \(37\). These degrees reflect chosen deeper root marks with the same actual receiver profiles, not newly observed physical slots.

To retain the *previous* actual parameter at depth \(h-1\), its carry is \(H=(f_2(Z),f_3(Z))\) in the two actual quotient orders, not a single integer polynomial in \(Z\) unless
\[
 \delta=f_2-f_3=-Z^3+8Z^2-23Z+22
\]
is zero in \(\mathbb Z[Z]/(P_h,Q_h)\). Its additive order in that module is the smallest integral multiplier allowing that carry as a single polynomial. At depth \(2\) this class has exact 2-primary order \(2^{19}\) and 3-primary order \(3^4\). For an exact certificate compute the unique \(u\in\mathbb Q[Z]/P_2\) such that \(Q_2u=\delta\), verify that equality by polynomial division, and read the maximal denominators in its power basis. Already the constant term at 2 forces a coefficient denominator of valuation at least \(15\), because \(v_2(Q_2(0))=16\) whereas \(v_2(\delta(0))=1\). The full \(19\) is independently checked in the complete rational solution.

The extra carry variable \(H\) suffices as one generator without increasing the rational degree. The image of \(\mathbb Z[Z,H]\) in the two exact orders is their fibre product over
\[
 \mathbb Z[Z]/(P_h,Q_h,\delta).
\]
Indeed apply the two-ideal fibre product sequence to \((P_h,H-f_2)\) and \((Q_h,H-f_3)\). At \(h=2\) the residual defect is cyclic of order \(4624=2^4 17^2\), as witnessed by the exact \(3\)-row Smith matrix of multiplication by \(P_2,Q_2\) in the monic cubic basis of \(\delta\). Thus naming the carry makes all carry-preserving polynomial restrictions surjective onto their plainly recomputed two-variable images, but does not magically give independent prime completions as a literal simultaneous integral pair. Splitting the pair supplies the remaining torsion ports without increasing rational degree (the rational factors are already disjoint).

## 4. Stable good control of the 2-part in the entire higher carry tower

Only the residue \(Z=0\) mod \(2\) is relevant to \(P_h\). Each \(f_{3,r}\) has a simple root \(a_r\in8\mathbb Z_2\), since \(f_{3,r}(0)\) is divisible by \(8\) and its derivative is odd, for every \(r\ge1\). After discarding the other local unit factors the ambient comparison is the free rank-four \(\mathbb Z_2\)-module
\[
 M_h=\mathbb Z_2[Z]/((Z-a_h)^2(Z-a_{h-1})^2).
\]
In it \(Z^4\in8 M_h\). For \(r\ge2\), \((2-Z)^{2^r}\equiv Z^{2^r}\bmod4\) by the binomial formula, so \(f_{2,r}/2\) is an integral unit in \(M_h\). For \(h\ge4\), all five factors of \(P_h\), counted with multiplicity, have this form. Thus the uncarried conductor at \(2\) is exactly \((\mathbb Z_2/32)^4\); since \(\delta\equiv Z+Z^3\bmod2\) is nonzero in \(M_h/2\), its carry order is exactly \(32\).

At \(h=3\) one \(f_{2,1}\) factor remains. The others give \(2^4\) times a unit. The residual multiplication by \(f_{2,1}\) on \(M_h\) is \(2-Z^2\bmod4\), with \(Z^4=0\bmod4\). Its determinant has valuation four, since the factor has valuation one at both roots \(a_h,a_{h-1}\), counted twice. Modulo four the two blocks on \(1,Z^2\) and \(Z,Z^3\) have Smith \((1,4)\), hence its exact orders are \((0,0,2,2)\). The uncarried conductor therefore has orders \((4,4,6,6)\). In the odd block \(2\delta\bmod4=2Z+2Z^3\) is not divisible by \(2-Z^2\): its \(Z\) coefficient forces an odd multiplier coefficient of \(Z\), while the \(Z^3\) coefficient would then be odd. Thus the carry class after the factor \(2^4\) uses the full residual exponent two, and has exact order \(64\).

For every \(h\ge2\) the **carried** conductor at 2 is exactly cyclic of order \(16\). The simple zero \(\rho\) of \(\delta\) reducing to zero has \(v_2(\rho)=1\), since \(\delta(0)=22\) and \(\delta'(0)=-23\). Other residue factors of \(\delta\) are units on the support of \(P_h\). Thus the carried conductor is \(\mathbb Z_2/(P_h(\rho),Q_h(\rho))\). Every \(f_{2,r}(\rho)\) for \(r\ge1\) has valuation one, and the possible linear top factor at \(h=2\) does too. Also \(f_3(\rho)=f_2(\rho)\equiv2\bmod4\), so \((3-\rho)^3\equiv1\bmod4\), giving \(v_2(f_{3,r}(\rho))=1\) for every \(r\ge1\). The two evaluations have valuations five and four. At \(3\) for \(h\ge3\) there is no conductor: \(Q_h\) reduces to a power of \(Z\) while every remaining \(f_{2,r}(0)\) is a unit. These limits are about cross-prime carry, not about the original paired conormal pivots in one prime.

Run **python3 check-openai-beal-common-literal-protection-and-carry-obstruction.py** for exact Smith and restriction controls, the depth-two rational carry certificate, and independent modular computations at higher refinements. All real-root choices remain the marked ones of the previous chart. No source global height or comparison inequality is inferred from this polynomial presentation alone.
