# Exact index costs for a two-level original price

**AP-007.26m.2b.** The rare \(1+1+n\) two-balance window has one raw Smith factor \(d\) per 25 output dimensions. An honest preference among the original names can force an additional index whose logarithm per dimension grows linearly with \(n\), even though this preference costs no rank and uses a genuine supporting profile. On the main block, the exact price-slope versus capped-index tradeoff is attained at every prime and depth by one common integral lattice. The simultaneous construction uses sums of original lifts, not one original word for every resulting basis vector.

The native window and unpriced control are [AP26L's rare-class proof](rare-class-raw-loss-in-two-score-windows.md), §§1–2. The companion [AP26M rare-label price computation](exact-native-price-and-eigenspace-gluing.md) treats all three rare-label prices on the unaugmented rare block and separates the weighted determinant, its source realization, and raw coarea. Here the two price levels are assigned to individual original whole words by a new equality condition among their existing marks. They are not prices on newly introduced labels.

## 1. The original slice and its two genuine raw output lattices

Use AP26L's actual four original upper tests, \(1+1\) rare sites and \(n\) shared sites. In the retained all-high chamber the two original rare names coincide, \(i=i'\), and the shared original names have unit score \(-a_i\), where \(a_{-},a_0,a_+=-1,0,1\). The ambient local lattice is
\[
 V=C\oplus A,\qquad
 A=\mathbb Z\langle u,x,y\rangle,\qquad
 U_-=C\oplus\langle u,x\rangle,\quad U_0=C\oplus\langle u,y\rangle,\quad
 U_+=C\oplus\langle u+d y,z\rangle,\qquad z=x+y .
\]
Here \(C\) is the original common two-coordinate summand, with its original lifts at every name, and \(d=2\) (unit-entry chart) or \(14\) in the fixed companion chart. The formulas for the ordinary lattices below hold in this same integral coefficient model for each fixed integer \(d\ge2\). No other application of a general \(d\) is assumed.

Designate \(m\) disjoint pairs of shared physical sites, and call an original whole word *cheap* if it uses the same original arm name at both sites of every designated pair. Keep the original window and every admissible original word. The price is \(T\ge1\) on cheap names and \(1\) on other names. For an original source direct sum metric, the convention is to divide each source block's squared norm by its price. No endpoint score is changed.

For the other \(r=n-2m\) shared sites use their actual \(C/A\) direct-sum masks. A mask is good if it has at least \(2m+2\) genuine \(C\) sites. Let \(M_f\) be its free tensor target with all its actual original marks. Any residual required shared score \(b\) has \(|b|\le 2m+1\), both with and without the cheap constraint. The core of a good mask has a **literal** unimodular original basis with score in \([-1,1]\). Construct it in physical order on the \(A\) sites: for running score \(s\ge0\), use \((u,x,y)\) with names \((-,-,0)\), and for \(s<0\), use \((u,y,z)\) with names \((0,0,+)\). Each is an actual integral basis and the updated score stays in \([-1,1]\). The prefix-adapted tensor choices give an integral basis by successive decompositions along the prefix basis and, in each summand, its chosen next basis. The genuine \(C\) labels then pad the final score to \(b\), since \(|b-s|\le2m+2\); their vectors and old maps are unchanged. This works independently for every desired residual \(b\).

Set
\[
 L_\Delta=\sum_i U_i\otimes U_i\subset V^{\otimes2}.
\]
Thus on **each actual good mask** the full ordinary raw image and its cheap subgroup are exactly, in the same fixed target \(M=V^{\otimes(2m+2)}\otimes M_f\),
\[
 L=L_\Delta\otimes V^{\otimes 2m}\otimes M_f,\qquad
 J=L_\Delta^{\otimes(m+1)}\otimes M_f\subset L.                      \tag{1}
\]
Containment in the right sides follows from the actual original names. For the reverse containment, choose actual vectors of the specified rare and designated-pair names, then the original free basis and its genuine \(C\) padding for their residual score. Conversely, when the designated pairs need not use the same name, separate original arms span each ordinary \(V\). This is an equality of raw integer images, not a factorization hypothesis on the permitted word list.

For clarity a literal named basis of \(L_\Delta\) is the four \(C\otimes C\) coordinates at label \(-\); in each of the four individual \(C/A\) blocks use \(u,x\) at label \(-\) and \(y\) at 0; in \(A\otimes A\) use the four \((u,x)^{\otimes2}\) axes at \(-\), the three remaining \((u,y)^{\otimes2}\) axes at 0, and \(z\otimes z,z\otimes(u+d y)\) at \(+\). The last two columns project to \((1,1),(d,0)\) on the missing axes \(x\otimes y,y\otimes x\). Hence the basis has determinant \(\pm d\) and named counts \((16,7,2)\). In the target coordinate frame with
\[
 f_1=x\otimes y+y\otimes x,\qquad f_2=x\otimes y
\]
and the other 23 old axes, \(L_\Delta\) scales only \(f_2\), by \(d\). There are uniform bounded original lifts of this diagonal frame. In particular
\[
 f_1=z\otimes z-x\otimes x-y\otimes y,\qquad
 d f_2=z\otimes(u+d y)-x\otimes u-y\otimes u-d\,y\otimes y.             \tag{2}
\]
Each displayed term uses one same original arm at both sites; no common \(u\) across different arms has been substituted. In the unrestricted pair, \(f_2\) itself has split labels \((-,0)\). Tensoring these expansions and padding each literal term separately by the previous construction supplies the true integer source preimage in the native window.

Write \(D=\operatorname{rk}M\) on a good mask or sum of such masks. The same integral target frame gives
\[
 M=\bigoplus_j\mathbb Z f_j,\quad
 L=\bigoplus_jd^{b_j}\mathbb Z f_j,\quad
 J=\bigoplus_jd^{b_j+a_j}\mathbb Z f_j,                                  \tag{3}
\]
where \(b_j=0,1\) records the \(f_2\) coordinate in the rare pair and \(a_j\) counts the \(f_2\) coordinates of the \(m\) other pairs. Under a uniform output coordinate, \(b\) is Bernoulli with parameter \(1/25\) and \(a\) is independently \(\mathrm{Bin}(m,1/25)\), with exact integer multiplicities. In particular
\[
 [M:L]=d^{D/25},\qquad [L:J]=d^{mD/25}.                                \tag{4}
\]
The two literal bases underlying (1) can use the same rare-pair marginal \((16,7,2)D/25\). They may have different complete whole-word marginals. In the cheap basis the complete profile is specified by the actual chosen literal words and their counts, including the actual padding names. On the retained all-high chamber all admitted names have the same four endpoint readings, separately, since the two shifts vanish on the original words. For the uncut original array the positive supporting normal here has equal right and left weights **within each opposed pair** (the two pairs' positive weights can differ). At that normal the all-high total score maximizes the weighted sum and the balancing shifts cancel. A full-rank actual cheap basis on these marked cells thus gives an actual supporting profile, not a matching of probabilities or a claim for arbitrary unequal endpoint directions.

## 2. Arbitrary integer sections and the sharp slope of this price ray

Keep one inherited real metric \(H_M\) on the target, and the original source direct-sum metric \(H_E\), whose blocks are the actual labelled source spaces. In the following lattice assertion \(H_E,H_M\) are never changed by prime, depth, or selected completion; only the declared price factors vary. Let \(F:E\to L\) be the actual addition map, \(E_C\) the direct sum of the cheap original source blocks, \(J=F(E_C)\). A section of a full-rank output sublattice \(L'\subset L\) means a choice of integral lifts of a basis of \(L'\), which induces an injection with left inverse \(F\) onto \(L'\). Define
\[
 p_{L'}(J)=\#\{\text{unit Smith factors of }J\cap L'\hookrightarrow L'\}.
\]
Equivalently it is the largest rank of a primitive sublattice of \(L'\) lying in \(J\cap L'\), **not** its rational rank. For these lifts let \(w\) be their exterior product and put
\[
       \Gamma_T(w)=\log\|w\|^2_{H_E(T)}+D\log T .
\]
The exact asymptotic price slope is \(D-p_{L'}(J)\) when minimizing over integral lifts and bases; this is valid even if the choices depend on \(T\). Indeed, let \(W\) be the rational span of the lifted section. Put \(c=\dim(W\cap (E_C)_{\mathbb Q})\). The lift lattice intersected with \(E_C\) is primitive inside that lift lattice, because \(E_C\) is an original direct summand, and its image under the section identification is primitive in \(L'\) and lies in \(J\). Hence \(c\le p_{L'}(J)\). The lowest nonzero cheap degree of \(w\) is exactly \(c\): use a basis of \(W\cap (E_C)_{\mathbb Q}\) and lifts of a basis of the projection of \(W\) to \(E/E_C\). Its nonzero integer Plücker coordinate has norm bounded below uniformly for all integral sections in the fixed unweighted metric. As the original price blocks are orthogonal in the source direct-sum metric,
\[
 \Gamma_T(w)\ge (D-p_{L'}(J))\log T-C_{E,D}.
\]
For the native fixed tensor metrics \(C_{E,D}=O_d(ND)\), \(N=n+2\), by the fixed local minimum eigenvalue and the integer coordinate. The same argument for one fixed finite inherited metric gives a finite constant without a tensor hypothesis. Conversely, extend a maximal primitive subgroup of \(L'\) inside \(J\) to a basis of \(L'\) and lift those basis vectors inside \(E_C\). The other vectors have actual integral lifts in \(E\). Their wedge gives the claimed upper slope, with fixed finite intercept. This argument uses all possible original integral lifts, not just the diagonal or literal ones. A budget of slope at most \(k\) is therefore equivalent to \(p_{L'}(J)\ge D-k\). In particular \((L'+J)/J\) is generated by at most \(k\) elements, by passing to a basis extending a primitive cheap subgroup. Conversely when \(L'\supset J\), that generator condition implies \(p_{L'}(J)\ge D-k\) by ordinary Smith form.

Here covariance, source determinant and actual lattice coarea are different assertions. The weighted real covariance on a good block is \(T G_C+G_U\) with \(G_C\) positive definite (the cheap actual columns span), so its log determinant minus \(D\log T\) tends to the finite \(\log\det G_C\). The explicit literal cheap basis also bounds its size in the native product chart: on the one hand it supplies a genuine minor, with target Gram determinant \(\operatorname{covol}_{H_M}(J)^2\) and source Gram determinant at most \(\exp(O_d(ND))\); on the other hand the norms of the original local maps are fixed and there are at most \(3^N\) names, giving an operator norm upper \(\exp(O_d(N))\) for \(G_C+G_U\). Taking determinants gives the real bound in that one chart. This real covariance does not give a basis of the unpriced raw lattice paid at the cheap exponent. Exactly, \(\log\operatorname{covol}_{H_M}(L')-\log\operatorname{covol}_{H_M}(L)=\log[L:L']\) in the same target metric.

## 3. Exact ordinary finite-depth caps at the allowed slope

Take \(0\le k\le D\). Among all actual output sublattices with the slope condition, one may replace \(L'\) by \(L'+J\) for finding minima of ordinary losses: the containing lattice only decreases the losses, and its quotient over \(J\) is generated by at most \(k\), so still satisfies the same price condition. This uses full integer lattices, not presumed reduced kernels. Let \(v=v_p(d)\) and \(h\) be a positive ordinary depth. For a finite quotient \(Q\), write \(e_{p,h}(Q)=\log_p|Q/p^hQ|_{(p)}\).

**Relative to the original raw image \(L\).** With \(a_j\) as in (3), the exact minimum is
\[
 \min_{L'} e_{p,h}(L/L')=\sum_{\text{all but the }k\text{ largest }a_j}\min(h,v a_j).
                                                                         \tag{5}
\]
**Relative to the full target \(M\).** This is a different cap, not the sum of the old raw cap and (5). Sort the following gains in decreasing order:
\[
 g_j(p,h)=\max\{0,\min(h,v(a_j+b_j))-v b_j\}.
\]
The exact minimum is
\[
 \min_{L'} e_{p,h}(M/L')=\sum_j\min(h,v(a_j+b_j))
                           -\sum_{\text{the }k\text{ largest gains}}g_j(p,h).
                                                                         \tag{6}
\]
For (6), put \(G=M/J\), and project \(L/J\) into \(G/p^hG\) on the \(p\)-part. Its actual diagonal cyclic factors have lengths \(g_j\). The selected subgroup \((L'/J)\) projects into it, with at most \(k\) generators. A \(k\)-generated subgroup of a finite abelian \(p\)-group has length at most the sum of the \(k\) largest invariant lengths: intersect its \(p\)-power torsion layers with the ambient ones, or apply Smith to the subgroup. Its image has this maximum when generated by the \(k\) displayed cyclic generators of largest length. Quotienting \(G/p^hG\) subtracts exactly the image length. This proves the bound for arbitrary integer sections and gives the fixed-\((p,h)\) optimizer as actual coordinate lifts. The same proof in \(G=L/J\) gives (5) with gains \(\min(h,v a_j)\).

In fact **one lattice attains both formulas at all primes and all depths simultaneously**. Divide the \(L\) basis into lists \(b=0\) and \(b=1\), each sorted by decreasing \(a\). Take the first \(k\) of each, padding by zero. In slot \(i\) sum the \(i\)-th axis of the \(b=0\) list and the \((k+1-i)\)-th of the \(b=1\) list, and adjoin these same integral vectors to \(J\). In ambient \(M\) coordinates the second axis has its factor \(d\). The slot supports are disjoint. In each list the gains are decreasing for **every** \((p,h)\), and the cyclic gain of a sum on two disjoint axes is the larger of its two gains. A selection of the \(k\) largest across both lists uses a prefix of each, of lengths \(t\) and \(k-t\) (allow zero ties). The chosen gains therefore occur in disjoint slots, giving exactly the sum of \(k\) largest as the sum of the slot maxima. This argument applies to both the ambient and the relative gains, even though their optimizing **pure coordinate** choices may differ. The supports remain the same for all primes, including \(p\nmid d\) where both losses are zero.

One can see the depth issue without another fixture: when \(m=2\), take \(k\) one more than the number of \(b=0,a=2\) axes of one good mask. At deep depth an optimal choice of \(k\) pure unscaled axes must use at least one of the \(b=1,a=2\) axes; at depth \(h=1\) at \(p\mid d\) its gain is zero and pure optimality instead needs \(k\) axes with \(b=0,a\ge1\), of which there are enough. The sums above eliminate this conflict. They need not be single literal columns and are not an all-directions independent word-price claim.

The constructed lattice has an actual short basis. On a two-axis slot, in the basis of \(L\), the subgroup \(J+\mathbb Z(1,1)\) has basis \((1,1)\) and \(d^{\min(a_0,a_1)}\) times the axis of smaller height. The second is a cheap lift, and the first is a sum of at most two allowed actual \(L\) lifts. Single-axis slots and unselected axes keep their evident diagonal bases. Equation (2), its unrestricted counterpart, and literal C-padding give fixed bounded local expansions. There are at most exponentially many original terms per such tensor axis and coefficients and their native norms are exponentially bounded in \(N\), so each constructed basis lift has unweighted norm \(\exp(O_d(N))\). In a two-axis block at most one lift uses noncheap words; Hadamard gives \(\Gamma_T\le k\log T+O_d(ND)\) for this same lattice and the original common metric. The index-minimal cheap kernel is therefore actually realized, not only known via an abstract Smith diagonalization.

At full depth, (5) gives the index factor \(d^{\sum_{\ell=1}^m(R_\ell-k)_+}\) where \(R_\ell=\#\{a_j\ge\ell\}\). The original raw index \(d^{D/25}\) is still present in the ambient index and log covolume (exact multiplicativity of index). At finite depth one must use (6), not add the two capped losses. At zero slope the extra relative cap on the good block is exactly \(D\,\mathbb E[\min(h,v\,\mathrm{Bin}(m,1/25))]\).

## 4. Normalization on the entire original rare window

Suppose \(m\le(1/7-\epsilon)n\) for fixed \(\epsilon>0\). Under counting of ordinary target ranks on the free sites, the mask count of genuine \(C\) sites is exactly a binomial with parameters \(r=n-2m,2/5\). Its mean exceeds \(2m+2\) by a positive linear margin for sufficiently large \(n\). The bad target rank \(D_B\) is thus exponentially small relative to \(D_{\rm amb}=5^{n+2}\), and the good rank is \(D_G=D_{\rm amb}-D_B\). These are actual direct-sum masks respected by both the original whole source word maps and their cheap subgroup; no common buffers are claimed on bad masks. The original coframe from AP26L kills both raw quotients inside their saturations by \(d^{n+2}\), so bad masks contribute at most \(O(ND_B\log d)\) to all-prime raw log index and do not alter the leading estimates.

On the full actual raw lattice take the cheap-rank supporting price exponent \(r(J)\): on good masks use the literal cheap basis, on bad ones take a maximal rationally independent list of actual cheap columns and complete with actual original columns. This determines one complete original supporting profile on the retained totals. Its possible noncheap rank is \(k_B=r(L)-r(J)\le D_B\). For any integral section retaining this price exponent, the preceding lift argument gives a primitive cheap subgroup of rank at least \(r(J)\), hence at most \(k_B\) generators after projection to \(L_G/J_G\). Since its exponent divides \(d^m\) and its order is \(d^{mD_G/25}\), the forced added output index is at least \(d^{mD_G/25-m k_B}\). The literal supported selection just described attains \(d^{mD_G/25}\) on good masks and adds only \(\exp(O_d(ND_B))\) on bad ones: use the actual integer coefficient columns in their rational span, their bounded local norms, Hadamard, and the positive lower bound 1 for the coordinate covolume of its primitive ambient lattice. Other primes can appear in those bad literal completions, but their combined contribution is included in this bound. This estimate does not change the inherited physical real metric, since the index ratio is metric independent.

Thus for \(m\) proportional to \(n\) the added log-index per actual output rank is \(m\log d/25+o(1)\), while the unpriced raw log-index per rank is \(\log d/25+o(1)\). This is a genuine common-price obstruction despite identical endpoint support on the true named chamber and no generic-rank loss on its main block. Exact interpolating cap formulas (5)–(6) are asserted on the good block, not silently on the rare bad tail. The lower bound applies to the coarse two-level slope and hence to any purported stronger uniformly bounded lift retaining the complete original cheap supported profile. The reverse-paired optima only assert that coarse slope; they do not retrofit independently prescribed prices to their summed source lifts.

**Independent checks.** Exact integer replay found determinant \(\pm d\) and original-count profile \((16,7,2)\) for the actual 25-column basis at \(d=2,3,6,9,14,51\). The running-score construction and native pad were exercised in 1,623,820 finite assignments. Reverse pairing was checked in 17,280 finite three-axis instances with \(a=0,1,2,\ b=0,1,\ k=0,1,2,3,\ p=2,3,\ v=1,2,\ h=1,\ldots,5\), including short lists, ties, and \(k>D/2\). For 648 of them, all two-generated subgroups were enumerated independently in the corresponding finite diagonal groups and their maximal orders matched formula (6). The variable-\(N\) assertions above use the explicit lattice and subgroup proof, not those finite tests.

