# Sharp tradeoff for bounded original word prices

**AP-007.26h.2a.** In the fixed native tensor family of [AP-007.26g](original-price-gates-and-tensor-index.md), the exact worst logarithmic lift-price slope at index budget \(q^K\) and log-price spread \(\Lambda\) is \(\Lambda\delta_K\), for arbitrary independent original word prices, not just factored or level prices. One explicit fixed raw output lattice attains this with actual integral lifts and a price-independent \(O(N3^N)\) real constant. The source lifts are permitted to adapt to the order of the prices, while the output lattice and supporting name profile do not change. The difference if one requires a **single fixed source section** is also exact on a simple opposing pair of price rays. This is the arbitrary-word companion to the native two-level and level-cone calculations in the other AP-007.26h note.

## 1. Fixed actual data and what is minimized

Use the original rank-three local coefficient chart, raw maps, and genuine thin affine selector windows of [AP-007.26g, §§5–7](original-price-gates-and-tensor-index.md), without changing apertures, centres, or names. In the two primitive physical patterns the original name \(a\) offers \((e_1,q e_3)\) or \((e_2,q e_3)\), and \(b\) offers \((d,e_3)\) in both, where \(d=e_1+e_2\). The two entries for a name are its two declared original source occurrences. Fix an integer \(q\ge2\); no primeness or squarefreeness is used. At \(q=1\) every correction is trivial and the optimal slope is zero. In \(N\ge1\) disjoint copies use all \(2^N\) predeclared actual windows. The true two-end thresholds on the narrow, centred primitive magnitude boxes select exactly their matching physical patterns, and the same original full support is realized by literal unimodular bases. Thus the literal meet and all actual raw windows are the primitive full \(M=(\mathbb Z^3)^{\otimes N}\) of rank \(D=3^N\), with no ordinary prime deficit or fresh common-output deficit. The genuine common original-word profile is \(\rho_\omega=2^{\# b(\omega)}\) for \(\omega\in\{a,b\}^N\), of total \(D\); it comes from the actual supported full unit basis in each matching pattern and is not fitted to the prices. In the present comparison only a *retained sublattice* \(L'\subseteq M\), of full rank and index at most \(q^K\), is allowed to be selected once for all prices. Here \(K\ge0\) is real.

For an exact integral basis lift \(\sigma\) of \(L'\) into the literal equality graph of the original window sources, let \(\operatorname{vol}_{u}^{2}(\sigma)\) be its squared Euclidean wedge norm in original source coordinates, weighting a coordinate of name \(\omega\) by \(e^{-u_\omega}\), \(u_\omega=\log z_\omega\). Energy is summed over actual window copies. Use the same specified coefficient metric and coordinate normalization throughout. Put
\[
  \mathrm{Cost}_{L'}(u)=\inf_\sigma\log\operatorname{vol}_{u}^{2}(\sigma)
                                          +\sum_\omega\rho_\omega u_\omega .
\]
At fixed raw \(L'\) the infimum is over true integral sections of that lattice in all original sources. It is not a fresh modular solve, and no new weights are assigned to common output coordinates. A common shift of all \(u_\omega\) cancels since the total profile is \(D\). If the measure uses lift covolume relative to the output covolume, the fixed output factor is merely a price-independent additive constant; the stated slopes are the same.

For \(\Lambda\ge0\) define the fixed-lattice worst-price budget
\[
 A(K,\Lambda)=
       \inf_{[M:L']\le q^K}\ 
           \sup_{\max u-\min u\le\Lambda}\mathrm{Cost}_{L'}(u).
\]
The sharp result is
\[
\begin{gathered}
 \Lambda\delta_K\le A(K,\Lambda)
       \le\Lambda\delta_K+ND\log(4q^2),\\
 \delta_K=\min\left\{\delta\in\mathbb Z_{\ge0}:
   \sum_{j=1}^N(r_j-\delta)_+\le K\right\},
 \qquad r_j=\sum_{h=j}^N\binom Nh2^{N-h}.
\end{gathered}\tag{1}
\]
Thus “exact” means the optimal price slope, with an explicit uniform height constant, not an asserted exact finite-\(\Lambda\) formula for the volume optimum. The formula below makes the entire original-word price vector relevant, not just the number of \(a\)'s.

## 2. A general finite-chart price-region criterion

For an original name set \(S\) let \(I(S)\) be the literal intersection over windows of the raw images of the allowed names in \(S\). Let \(p(S)\) be the maximum primitive rank of \(I(S)\cap L'\) in the exact output \(L'\) (the number of unit Smith factors relative to \(L'\)). Order the original prices \(u_{\ell_1}\ge\cdots\ge u_{\ell_m}\), and write \(S_j=\{\ell_1,\dots,\ell_j\}\). Define the non-homogeneous-in-profile but price-homogeneous defect
\[
 \Delta_{L'}(u)
    =\sum_{j<m}\bigl(\rho(S_j)-p(S_j)\bigr)
                                     (u_{\ell_j}-u_{\ell_{j+1}}).               \tag{2}
\]
For a fixed finite chart and \(L'\),
\[
                 \Delta_{L'}(u)\ \le\ \mathrm{Cost}_{L'}(u)\
                             \le\Delta_{L'}(u)+C_{\rm chart,L'} .              \tag{3}
\]
The lower bound uses the prescribed original Euclidean source coordinates; fixed norm changes add just a price-independent constant.

To verify the lower bound in (3), take an actual integral splitting, and let \(k_j\) be the dimension of its lift space using only coordinates with names in \(S_j\). This is at most \(p(S_j)\): that coordinate intersection is primitive in the integral lift lattice, and evaluation identifies it with a primitive subgroup of \(L'\) in \(I(S_j)\). Choose independent coordinate rows of the lift matrix in increasing order of \(u\) (start with the most expensive coordinates in the source metric). Greedy extension takes the full row rank before the boundary of each \(S_j\); the resulting nonzero **integer** maximal minor has exactly \(k_j\) selected rows in \(S_j\). Its price weight has exponent
\[
                 -D u_{\ell_m}-\sum_{j<m}k_j(u_{\ell_j}-u_{\ell_{j+1}}).
\]
One such squared minor, of integer unpriced coefficient at least one, proves the lower bound regardless of the choice of section. For the upper, the nested subgroups \(I(S_j)\cap L'\) admit nested primitive subgroups of their maximal possible ranks \(p(S_j)\): split the preceding primitive subgroup off \(L'\) and use Smith on the remaining part of the next larger group. Choose an exact \(L'\)-basis adapted to the chain and true original joint lifts at each prefix. Each new basis vector has its entire lift among names priced at least \(u_{\ell_j}\); source norms and Hadamard give the right power of the prices. There are finitely many orders and a fixed lift list per order, giving the uniform constant in (3). No conclusion concerning the size of that constant in a growing family follows from (3) alone.

In particular for a general allowed region \(\mathcal R\) of true log prices the exact necessary and sufficient finite-chart normalization is that \(\sup_{u\in\mathcal R}\Delta_{L'}(u)\) be finite, or have the desired quantitative bound for that region. For an unbounded cone of rays one needs \(\Delta_{L'}\le0\) on the cone (test within its order chambers). Bounded log gaps on prefixes whose defects are nonpositive are not needed. For the entire spread region of width \(\Lambda\),
\[
        \sup_{\operatorname{osc}u\le\Lambda}\Delta_{L'}(u)
                   = \Lambda\max_S\bigl(\rho(S)-p(S)\bigr)_+.                  \tag{4}
\]
The upper bound follows from the telescoping total of the nonnegative log gaps; one actual two-level original-name subset ray attains the largest positive deficit. If all deficits are nonpositive the flat price does. These assertions are about the full original profile, not about arbitrary pricing of an artificial output basis.

## 3. Exact arbitrary cheap subgroups in one common integral tensor basis

Identify an original word with its subset of positions carrying \(a\). Let \(\Theta\) be **any** collection of such original words. In the output take the one integral basis \((e_1,d,e_3)^{\otimes N}\). Index its coordinate words by \(v=(J,A)\) where \(J\subseteq[N]\) occupies \(e_3\) and \(A\subseteq J^c\) occupies \(e_1\) (the rest occupy \(d\)). Write
\[
 \begin{aligned}
 f_{J,A}&= e_3^J e_1^A d^{[N]\setminus(J\cup A)},\\
 m_J(C)&=\min\{|B|:B\subseteq J,\ C\cup B\in\Theta\},\\
 M_J(A)&=\max_{C\subseteq A}m_J(C).
 \end{aligned}
\]
Tensor factors are in the original site order. A minimum over nothing is \(\infty\); \(q^\infty\mathbb Z\) means zero. Then the exact raw literal subgroup is
\[
                     I(\Theta)=
           \bigoplus_{J,A} q^{M_J(A)}\mathbb Z f_{J,A}.                          \tag{5}
\]
There is no rational saturation or implicit extra prime in (5).

Proof: split each actual window image by the positions \(J\) occupied by \(e_3\). On the all-plus physical window its raw ideal on the coordinate \(C\subseteq J^c\) is \(q^{m_J(C)}\): an \(a\) at a position in \(J\) gives \(q e_3\), a \(b\) gives \(e_3\), and the other positions use their actual basis \(e_1,d\). In a flipped window the actual basis change on the remaining positions is the involution \(e_1\mapsto e_2=d-e_1\), \(d\mapsto d\), in the physical flip subset \(F\); it fixes \(e_3\). The transformed \(C\)-coefficient of a vector with coefficients \(x_A\) is
\[
                  (-1)^{|C\cap F|}
                     \sum_{C\subseteq A\subseteq C\cup F}x_A .
\]
The sign is constant across the summed \(A\). Demanding membership for every original physical pattern means that all these sums are in \(q^{m_J(C)}\mathbb Z\). Integral Boolean inversion (or induction on \(|F\setminus C|\) by subtracting proper subsums) puts **each** \(x_A\) in that ideal for every \(C\subseteq A\), and this is sufficient as well. This works over the integers and uses no division, including at a composite \(q\). It proves (5) in the named chart. In particular with any integer diagonal exponents \(s_v\ge0\), on \(L'=\bigoplus_v q^{s_v}\mathbb Z f_v\) one has
\[
                  p_{L'}(\Theta)=\#\{v : M_v(\Theta)\le s_v\}.                 \tag{6}
\]
The rational common rank is the number of finite \(M_v(\Theta)\). The original nominal profile satisfies \(\rho(\Theta)\le\operatorname{rk}I(\Theta)\) for every subset by the all-original-label rank induction in [AP-007.26g, §7](original-price-gates-and-tensor-index.md), not by an assumption of separate endpoint marginals.

## 4. Sharp arbitrary-price lower bound under the index budget

For the specific subsets \(S_j=\{\omega:\#a(\omega)\ge j\}\), (5) gives \(I(S_j)=q^j W_{\ge j}\), where \(W_{\ge j}\) is the coordinate lattice of output words with at least \(j\) copies of \(e_3\). Indeed \(m_J(C)=\max(j-|C|,0)\) if feasible, and its maximum is achieved at \(C=\varnothing\); feasibility at the empty set is \(|J|\ge j\). Thus \(\rho(S_j)=\operatorname{rk}W_{\ge j}=r_j\).

For **any** finite-index \(L'\subseteq M\), not necessarily diagonal, write \(p_j=p(S_j)\). A cheap primitive subgroup of rank \(p_j\) in \(L'\) lies in \(q^jM\) and extends to a basis of \(L'\). For any prime \(p\mid q\), reduction modulo \(p^{jv_p(q)}\) kills those \(p_j\) basis columns, so at least \(p_j\) Smith exponents of \(L'\subseteq M\) are at least \(jv_p(q)\). Summing levels and primes yields
\[
             \sum_j p_j \le \log_q[M:L'] \le K .
\]
Since \(p_j\le r_j\), if all the deficits on the \(S_j\) were at most \(\delta\) then necessarily \(\sum_j (r_j-\delta)_+\le K\). Therefore one of these actual original subsets has deficit at least \(\delta_K\). A true two-level price ray of spread \(\Lambda\) on this subset gives the lower bound in (1), by the integer minor argument (3)–(4). The raw lattice has been fixed for the region; allowing it to vary with the particular price is a different minimax question.

## 5. One lattice attains the entire arbitrary-word bound with actual lifts

Order output coordinates \(f_v\) by the height \(h_v=|J|\). Leave the \(\delta_K\) highest-height coordinates unscaled and fully correct every other one:
\[
  s_v=0\ \text{on the chosen axes},\qquad
  s_v=h_v\ \text{on all others},\qquad
                        L_\delta=\bigoplus_v q^{s_v}\mathbb Z f_v.              \tag{7}
\]
For \(K\ge0\), \(\delta_K\le r_1\), so the removed axes can all be taken of positive height (and there is no removal if \(\delta_K=0\)). The number removed from each height tail is exactly \(\min(\delta_K,r_j)\), even with ties. Hence
\[
                  \log_q[M:L_\delta]=\sum_j(r_j-\delta_K)_+\le K .
\]
On every fully corrected axis, every finite \(M_J(A)\) is at most \(|J|=h_v\). By (5)–(6) the at most \(\delta_K\) removed axes are the only possible lost primitive ranks, **for every original name subset \(\Theta\)**. Thus \(p_{L_\delta}(\Theta)\ge \operatorname{rk} I(\Theta)-\delta_K\ge\rho(\Theta)-\delta_K\), with equality of the deficit on \(S_1\). This proves the sharp all-orders slope optimization. Another description is to start from the full AP-007.26g correcting lattice, and enlarge it on only \(\delta_K\) original integral coordinate axes; any primitive cheap subgroup can lose at most that many ranks under the inclusion. It is not necessary to guess that optimal lattices have diagonal form in order to prove the lower bound.

There is an explicit integral lift construction with the required uniform height. For any vector \(q^{s_v}f_{J,A}\) of the fixed basis (7), take the highest log-price threshold \(\tau_v\) whose set of original words \(\Theta_\tau=\{\omega:u_\omega\ge\tau\}\) satisfies \(M_J(A)\le s_v\). It exists because the least threshold admits all words. The numbers at these thresholds satisfy
\[
                 \#\{v:\tau_v\ge\tau\}=p_{L_\delta}(\Theta_\tau).
\]
In each actual window, expand the \(e_1\) positions in \(A\) that have flipped by \(e_1=d-e_2\). Each resulting term has \(e_\gamma\) on a subset \(C\subseteq A\), \(d\) at the remaining non-\(J\) positions, and \(e_3\) on \(J\). By \(M_J(A)\le s_v\) choose a subset \(B\subseteq J\), \(|B|\le s_v\), with the original word \(C\cup B\) in \(\Theta_{\tau_v}\). Use \(a\) on \(C\) for its actual \(e_\gamma\) offer, \(a\) on \(B\) for its actual \(q e_3\) offer, \(b\) on \(J\setminus B\) for \(e_3\), and \(b\) elsewhere for \(d\). The coefficient of this actual word is \(\pm q^{s_v-|B|}\), an integer. In each window there are at most \(2^N\) such terms, with distinct original names for distinct \(C\). They give the same displayed basis vector in every window. These are true original integer lifts of the raw \(L_\delta\), not an arbitrary abstract basis in the equality space.

Their individual squared stacked weighted source norms are at most \((4q^2)^N e^{-\tau_v}\), since there are \(2^N\) actual windows, each term has price at least \(e^{\tau_v}\), and the coefficient bound is \(q^N\). Hadamard gives at most \(ND\log(4q^2)-\sum_v \tau_v+\rho\cdot u\) for the normalized log squared lift covolume. Prefix summation and the just-proved bound on every subset deficit make the remaining price term at most \(\Lambda\delta_K\). This proves the upper in (1) with an explicit height, not just a finite maximum over abstract section choices. The chosen **output basis** is independent of \(u\); the selection of cheap original lifts within each actual source can depend on the ordering of \(u\).

The same proof computes the paid slope for an arbitrary fixed diagonal exponent list \(s_v\): the exact price threshold of its \(v=(J,A)\) coordinate is
\[
      \min_{C\subseteq A}\ \max_{\substack{B\subseteq J\\ |B|\le s_v}}
                                      u_{C\cup B}.
\]
Thus the criterion can be evaluated directly on the original word prices, without replacing them with independent site means. For allowed monotone **level** prices with jumps supported on \(J_0\subseteq\{1,\ldots,N\}\), (2) also gives the familiar exact unbounded-cone budget: one needs \(p(S_j)=r_j\) for \(j\in J_0\). By nonincreasing cheap ranks, the least possible index exponent is \(\sum_{j\in J_0}(j-j_{\rm prev})r_j\), with \(j_{\rm prev}\) the preceding allowed jump or zero. It is attained by choosing diagonal exponents to satisfy exactly that nested tail envelope. This restricted cone observation should not be substituted for the full arbitrary-word minimax (1).

## 6. One genuinely fixed source section is a different requirement

At the fully corrected AP-007.26g lattice \(L'_0=(e_1,e_2,q e_3)^{\otimes N}\) the order-adapted comparison has \(\delta_K=0\) and pays the nominal profile at every original price. A single fixed exact lift graph generally cannot do so, even allowing further index corrections. Here is an explicit quantitative distinction in the very same native chart.

Price just by the first original letter: the two groups are all words starting with \(a\) and all words starting with \(b\). Put \(m=3^{N-1}\), so their nominal counts are \(m,2m\). Their rational common spaces are respectively
\[
        e_3\otimes V_{\rm rest}\ \subset\
        \langle d,e_3\rangle\otimes V_{\rm rest},
\]
of ranks \(m,2m\). For one fixed lift section let \(k_a,k_b\) be the dimensions lifted solely in the corresponding separate original blocks. Their images are linearly independent across these two lift-subspaces (the section is injective), and both lie in the second rational common space. Thus \(k_a+k_b\le2m\). The two opposite price rays therefore have worst normalized slope at least
\[
                   \max(m-k_a,2m-k_b)\ \ge\ \lceil m/2\rceil .
\]
At \(L'_0\) this is sharp for this opposing two-group family: on its integral basis of first-site \(q e_3,d,e_1\) tensored with a fixed basis of the remaining lattice, choose half (rounded to either nearest integer) of the \(q e_3\)-vectors with actual first-\(a\) lifts, the remaining \(q e_3\)-vectors and all the \(d\)-vectors with actual first-\(b\) lifts, and the \(e_1\)-vectors by the original mixed lifts. These choices are made once. They give the two cheap ranks needed for the matching upper slope by Hadamard along either ray. This is a fixed-source obstruction of order the output rank, even though (1) has zero slope after full correction with order-adapted lifts. The comparison's essential fixed objects are the supported **profile**, raw output lattice, original score thresholds, and metric; a fixed source graph is an additional condition, not a consequence.

## 7. Exact checks and boundaries

The same fixed original affine boxes and physical transports are used throughout; all reductions of the original raw window images and their meet remain primitive, and the only index paid is the explicit output correction (7). No auxiliary prime or independent real calibration is introduced. This is a result in the given native fixed-array power chart, not a solution to a general arbitrary mixed-window determinant inequality.

Independent exact arithmetic replay checked the Boolean ideal equivalence over \(q=2,6,9\), all original word subsets and coordinate blocks at \(N\le3\), with 62,019 comparisons (25,440 deterministic sampled vectors plus decisive scale tests). Direct calculation also checked the spread optimum for all 37 integral budgets and all 7,288 (budget, original-subset) cases in those lengths. These checks supplement the integral Boolean inversion and Smith-tail proofs; the sharp slope and the lift constant do not rely on a finite search.
