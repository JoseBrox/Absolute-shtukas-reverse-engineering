# CP-051 / CB31–33 — Minimal stable pure carrying lattices and the marked cone

**Track:** D/main, F0.5c. **Status:** elementary local lattice and cohomology theorems under the stated Kummer and large-prime hypotheses; applications to actual finite moments use the already pinned AP42a/CB28. No AP47-dependent higher period formula is used. No independent global lower bound, AP4 or RAG-P1.

## CB31. All stable local pure-coefficient lattices in a symmetric Kummer representation

Let \(K=\mathbb Q_p\), \(q\in K^\times\) of nonzero valuation, \(H_q\) the rank-two integral Kummer representation, with bottom \(\mathbb Z_p(1)e_1\) and top quotient \(\mathbb Z_pe_0\). Write \(g(e_0)=e_0+c(g)e_1\), \(g(e_1)=\chi(g)e_1\). Let \(k\ge1\), \(p>k+2\), \(T=\operatorname{Sym}^k H_q(1)\), and let \(T_j\) be the saturated submodule spanned by the monomials of bottom degree at least \(j\), with \(T_{k+1}=0\). These are actual Galois coefficient lattices, not coordinates of a filtered de Rham module.

Choose \(a\ge0\) maximal such that \(q\in(K^\times)^{p^a}\) (equivalently the integral Kummer class has divisibility \(a\)); write \(q=q_0^{p^a}\). For odd \(p\) the integral Kummer cohomology is torsion-free. Use coherent roots, hence \(c=p^ac_0\). Choose \(g_*\) with cyclotomic character primitive modulo \(p\). Replacing the top lift by \(e_0-c(g_*)e_1/(\chi(g_*)-1)\) makes \(g_*\) diagonal, and changes \(c\) by a coboundary divisible by \(p^a\). In the resulting monomial basis \(v_j=e_0^{k-j}e_1^j\otimes\mathbb Z_p(1)\) (fix a generator of the last twist), the eigenvalues \(\chi(g_*)^{j+1}\) have pairwise unit differences. The Lagrange spectral projectors
\[
 P_j=\prod_{i\ne j}\frac{g_*-\chi(g_*)^{i+1}}{\chi(g_*)^{j+1}-\chi(g_*)^{i+1}}
\]
are integral polynomials in \(g_*\). Every full stable lattice in \(T[1/p]\) is therefore of the form
\[
 T(\mathbf n)=\bigoplus_{j=0}^k p^{-n_j}\mathbb Z_pv_j,\qquad n_j\in\mathbb Z.
\]
It is stable **if and only if**
\[
 n_{j+1}\ge n_j-a\quad(0\le j<k).
\]
Indeed all coefficients \(c(g)\) are divisible by \(p^a\), so the matrix entry from grade \(j\) to \(i\ge j\) is divisible by \(p^{a(i-j)}\), by the symmetric-power formula. This proves sufficiency. For necessity the primitive mod-\(p\) Kummer class of \(q_0\) restricts nontrivially to \(G_{K(\mu_p)}\), by restriction-corestriction of degree \(p-1\). On that subgroup the mod-\(p\) cyclotomic character is trivial, so the change of top lift does not alter this nonzero restriction. Choose \(g\) there with \(v_p(c(g))=a\). Every adjacent matrix entry then has valuation \(a\), since \(k-j\) is a unit. Stability forces the stated inequalities. For every choice of integer exponents the argument concerns the full lattice, not just its associated graded.

In the primitive case \(a=0\) this classification is intrinsic: \(n_0\le\cdots\le n_k\), and \(T(\mathbf n)=\sum_j p^{-n_j}T_j\). Fixing the original integral top quotient means \(n_0=0\). In particular all such stable lattices are enlargements. For the actual active odd Tate curve \(q=t^2\), if \(p\nmid v_p(t)\) then \(a=0\). The general nonprimitive case has the adjacent inequality above but does not have the same intrinsic monotone description; we will only use the primitive case in CB32.

## CB32. Exact least enlargement carrying a marked cohomology class

Use the primitive case of CB31 and the same large-prime hypothesis. Write \(M=\Lambda_{q,0}\) for the integral-image lattice in the zero-valuation subspace of \(H^1(K,T[1/p])\). For \(0\le r\le k\), let \(M_r\) denote the corresponding lattice for the quotient \(T/T_{r+1}\). If \(W\in M\), define
\[
 \lambda_r=\operatorname{ord}_{M_r}(W_{\le r})\in\mathbb Z_{\ge0}\cup\{\infty\},
 \qquad \operatorname{ord}_M(0)=\infty .
\]
This is the actual divisibility of the truncated class. The sequence is nonincreasing.

All the integral cohomology groups \(H^1\) of the indicated coefficient cuts are torsion-free: their mod-\(p\) Tate characters \(1,\ldots,k+1\) are nontrivial, hence the invariants of the rational representation modulo its lattice vanish (test the \(p\)-torsion). Their \(H^0\)'s vanish. The groups \(H^2(K,T_j)\) vanish for \(j\ge1\), and the same holds for cuts with all grades at least \(1\), by integral local Tate duality: the shifted dual characters \(-j,\ldots,-k\) are nontrivial modulo \(p\). These arguments apply also to any enlarged lattice of CB31, since its saturated graded pieces are the same characters. Thus the integral \(H^1\) of each cut is exact along the filtration. In the top grade take the integral unit Kummer line (logarithm \(p\mathbb Z_p\)), not the full rank-two \(H^1(K,\mathbb Z_p(1))\). Each remaining grade is rank one by the local Euler characteristic formula. There is an adapted basis \(u_j\) of \(M\), where \(u_j\) for \(j\ge1\) lifts from \(H^1(K,T_j)\) a generator of its graded cohomology, and \(u_0\) lifts a unit Kummer generator.

Write \(W=\sum c_ju_j\). Then \(\lambda_r=\min_{j\le r}v_p(c_j)\). If \(\mathbf n\) is monotone, \(n_0=0\), the adapted basis of the zero-valuation cohomology lattice of \(T(\mathbf n)\) is \(p^{-n_j}u_j\): these elements come from \(p^{-n_j}T_j\subset T(\mathbf n)\), have the required graded generators, and generate by exactness. This proves a basis statement for cohomology lattices, not an identification with an arbitrarily chosen split period lattice.

Fix an integer \(m\ge0\). Among all stable coefficient lattices with unchanged top quotient, the condition that \(p^{-m}W\) be integral has a solution if and only if \(\lambda_0\ge m\). In that case the unique smallest lattice, also the unique one of minimum index over \(T\), is
\[
 n_j^\sharp=\max(0,m-\lambda_j),\qquad
 T^\sharp=\sum_{j=0}^k p^{-n_j^\sharp}T_j,\qquad
 [T^\sharp:T]=p^{\sum_j n_j^\sharp}.
 \tag{CB32.1}
\]
To see this, integrality in the adapted basis requires \(n_j\ge m-v_p(c_j)\). Taking the running maximum together with zero is exactly the least monotone profile. The formula is independent of every lift. This solves the minimum **pure-coefficient** enlargement problem; it differs from A117's minimum class-dependent cyclic enlargement of the cohomology lattice and refines the uniform positive-grade modification of RA24 at primitive parameters.

### The actual marked relative cohomological cone

Put \(Q=T^\sharp/T\), with filtered finite graded factors \(\mathbb Z/p^{n_j^\sharp}(j+1)\), \(j\ge1\). No trivial or dual-trivial mod-\(p\) character occurs; \(H^0(K,Q)=H^2(K,Q)=0\), and the local Euler characteristic gives
\[
 \# H^1(K,Q)=p^{\sum_j n_j^\sharp}.
\]
The cone of \(R\Gamma(K,T)\to R\Gamma(K,T^\sharp)\) is \(R\Gamma(K,Q)\), concentrated in degree one. The map on zero-valuation lattices fits into
\[
 0\longrightarrow M\longrightarrow M^\sharp\longrightarrow H^1(K,Q)\longrightarrow0.
\]
Surjectivity here follows by lifting from the positive-bottom-degree submodule, whose original \(H^2\) is zero. Its marked element, the image of \(p^{-m}W\), has exact order \(p^{\max(0,m-\lambda_k)}\). Thus the correction retains a finite arithmetic class of known order; rationalizing the cone kills it, and its finite length alone gives no surviving nonzero real determinant.

### Selected collision and the growing-rank source

At a good-normalization odd prime, in the range of CB28, let \(W=\xi\) be the actual selected collision direction and \(d=v_p(t)\), \(1\le d\le k+1\). Its exact top logarithmic order is \(d-1\), and the first surviving grade modulo \(p\) is \(d-1\). For \(m=d-1\), formula (CB32.1) shows
\[
 (k-d+2)(d-1)\ \le\ \log_p[T^\sharp:T]\ \le\ k(d-1).
\]
For \(d=2\) the exact profile is \(n_0^\sharp=0,\ n_j^\sharp=1\ (j\ge1)\); the index is \(p^k\). The cone is \(R\Gamma(K,T_1/pT_1)\). Its marked element has order \(p\) and nonzero projection to \(H^1(K,\mathbb F_p(2))\). Indeed the degree-one truncation of \(W\) is primitive but its top image is divisible by \(p\), so its mod-\(p\) class lies nontrivially in the first positive grade, by the exact sequence and vanishing of \(H^0\). This is precisely the residual grade that cannot be discarded in CB30.

For the balanced family \((a,b,c)=(p^D,p^D+1,2p^D+1)\), \(D\ge2\) fixed, use all sufficiently large odd primes. Let \(h=\log c\) and \(w=\lfloor K_*/2\rfloor\) as in CB30. For every retained even \(k\ge D-1\), the actual CB16 local generator is \(p^{1-D}e_k\) at the isolated prime and the actual class map sends it to \(p^{1-D}\xi_k\). The weight-normalization factors are units for all these \(k\) when \(p\) is large (CB30's sublinear rational-height bounds). The least total pure index logarithm of **separate stable pure lattices of the retained representations with unchanged tops** carrying all these images is at least
\[
 (D-1)\sum_{2\le k\le 2w,\ k\ {\rm even},\ k\ge D-1}(k-D+2)\log p
   =(D-1)(w^2+O_D(w))\log p.
\]
For \(D=2\) all blocks contribute exactly \(k\log p\), hence the total is \(w(w+1)\log p\). The sum of pure ranks is \(w(w+2)\); its normalized loss is asymptotic to \(h/2\) on this family. This strengthens the class-line obstruction CB30 for the specified pure-coefficient remedy and gives an explicit marked cone for possible relative constructions. It does not assert that a proven genuinely relative determinant cancellation is impossible, that arbitrary coefficient-mixing objects reduce to these separate lattices, or that the balanced families meet the large-deficit hypothesis. It provides no independent global lower bound.

## CB33. Simultaneous diagonalization and smaller exceptional-prime cohomology overhead

C13/AP54 chooses a useful diagonal element for a single square Kummer parameter. A common element works for *any finite list* of square parameters over \(\mathbb Q_2\). At odd \(p\), for any list of Kummer representations, take the same \(g_*\) with cyclotomic character a primitive generator modulo \(p^2\), and perform the integral change of top lift of CB31. At \(2\) use the actual free Kummer basis of \(H^1(\mathbb Q_2,\mathbb Z_2(1))\simeq\mathbb Z_2^2\oplus\mathbb Z/2\), coming from \(2\) and \(5\) (choose integral cocycles \(c_1,c_2\)). On \(J=\ker\chi\) their pair is an additive continuous homomorphism to \(\mathbb Z_2^2\); its image \(I\) is a closed submodule. It contains \(2\mathbb Z_2^2\). Otherwise Smith normal form yields a primitive row \(\ell\) with \(\ell(I)\subset4\mathbb Z_2\). The mod-four class of \(\ell(c_1,c_2)\) inflates from \(\Gamma=\mathbb Z_2^\times\). The central element \(-1\) kills this group's \(H^1(\Gamma,\mathbb Z/4(1))\) by multiplication by \(2\): the cocycle identity for commuting elements gives \((\chi(a)-1)c(b)=(\chi(b)-1)c(a)\). By the coefficient exact sequence, twice the primitive free class would lie in \(4H^1(\mathbb Q_2,\mathbb Z_2(1))\), impossible. Choose \(g\) with \(\chi(g)=5\). Both cocycles of \(g^2\) are even since \(c_i(g^2)=6c_i(g)\). Compose on the left with an element of \(J\) canceling this pair, obtaining a common diagonal element with \(\chi=25\). Every square Kummer parameter has zero torsion component and is a \(\mathbb Z_2\)-linear combination of the chosen free classes. Compatible changes of integral top lifts give cocycles in this linear span. This proves the claimed simultaneous statement, also for the common-bottom combinations and independent-bottom systems of the marked relative legs. The square hypothesis at \(2\) matters; no analogous global elliptic diagonalization is asserted.

On homogeneous bottom-degree modules of these systems and their degree-wise saturated subquotients, \(g_*\) acts as a scalar on each graded weight in the chosen simultaneous splitting, with no off-diagonal entries. For a finite set \(S\) of nonzero Tate weights let \(b_p(S)=\max_{j\in S}v_p(\chi(g_*)^j-1)\) (maximum of the empty set is zero). The torsion of \(H^1\) of such a lattice is killed by \(p^{b_p(S)}\), using the rational-mod-integral invariant group. Similarly \(H^2\), if all weights are at least two, is killed by \(p^{b_p(S-1)}\) by local Tate duality. This replaces sums of valuations with multiplicity by maxima. More precisely, for a single cut \(0\to T_b/T_c\to T_a/T_c\to T_a/T_b\to0\), \(0\le a<b<c\le k+1\), the image of integral \(H^1\) in the rational quotient has index exponent bounded by \(b_p(\{b,\ldots,c-1\})\) in the sense that the cokernel is killed by this power. Saturating the image of the kernel incurs an exponent at most \(b_p(\{a+1,\ldots,b\})\). These follow from the two adjacent terms in the long exact sequence, with rational \(H^0\) of the quotient and rational \(H^2\) of the kernel zero. The same holds for the zero-valuation subspace if the top is included. For all such single-cut bounds use
\[
 B_{p,k}=\begin{cases}
 \max_{1\le j\le k+1,\ p-1\mid j}(1+v_p(j)),&p>2,\\
 3+\lfloor\log_2(k+1)\rfloor,&p=2 .
 \end{cases}
\]
Then \(\sum_p B_{p,k}\log p=O(k)\) by the elementary Chebyshev prime bounds. This is a bound for one cut, not an assertion that iterated splittings are free: at most \(k\) cuts give \(O(k^2)\) in summed operator-exponent budgets. At the existing cutoff the sum of those latter bounds over the weights is \(O(K_*^3)=o(h)\); determinants of higher-rank cuts also require the corresponding rank factors.

For the actual square Tate legs of RA19 the kernel of the independent-bottom lift has weights \(2,\ldots,5\); the bound on its \(H^2\) is now \(b_2=5,\ b_3=1,\ b_5=1\), zero elsewhere. Thus the old adjugate overhead \(54\log2+10\log3+4\log5\) can be replaced by \(5\log2+\log3+\log5\). The noncanonical local cohomological surjection does not become a canonical global lift. For RA12's two-leg quotient (weights \(1,\ldots,3\)) the corresponding saturation exponents are \(4,1\) at \(2,3\); for the saturated three-leg quotient (weights \(1,2\)) they are again \(4,1\), so including the already established one-power nonsaturation corrections gives \(5\log2+2\log3\). For the single-endpoint quotient and the common-bottom quotient of RA18, weights \(1,\ldots,4\), the bound is \(5,1,1\) at \(2,3,5\). These are local carrying bounds, not RAG-P1's common finite-real comparison. For C13/AP54's unconditional unselected dyadic estimate the same diagonal method corroborates the improved bottom saturation bound \(3+\lfloor\log_2 k\rfloor\). No change is made to AP47 or the genuine pure Frobenius transport cost.

**Verification and limitations.** See check_pure_profile_projectors.js for exact integer checks of stability inequalities, spectral projector numerators, minimum profiles, marked quotient orders and the dyadic exponent bound. They are algebraic model checks, not computed Galois cohomology. Dependencies: actual integral Kummer systems, standard local Tate duality and Euler characteristic, CB16/CB28–30, C13/AP54, A22/A117, E03/RA19 and E04/RA24–25. The latter branch works are used at their pinned scopes; full independent review remains pending. No new priority claim over the contemporaneous uniform positive-grade modification.
