# Integral repairs for a fixed matrix of original scores

**AP-007.26n.1.** Suppose a fixed finite collection of opposed score tests reads the same original arm name at every site. On the specified high chamber, the retained words satisfy a system of integer equations on their class sums. We prove that, when every class has positive limiting lower density, bounded relations on those very names remove all but an exponentially small correction per output rank. The bound holds in the original metric and at every prime and ordinary depth. There are two ingredients: conformal integer moves must be lifted by genuine common vectors, and a class whose allowed scores all have one sign must still be counted in *two*, not three, output letters. Neither a real intersection test nor a bound independent of the score matrix suffices.

## 1. The original window and the estimates

Use the actual three local arms of [the overlapping-score construction](two-overlapping-original-score-equations.md), including the original right spectators. Suppress only the common primitive high-line factors from the notation. Thus \(C=\mathbb Z\langle w_2,w_3\rangle\), \(V=C\oplus\mathbb Z\langle u,x,y\rangle\), \(z=x+y\), and
\[
 U_-=C+\langle u,x\rangle,\qquad
 U_0=C+\langle u,y\rangle,\qquad
 U_+=C+\langle u+d y,z\rangle .
\]
Here \(d=2\) is the original unit-entry chart; \(d=14\) is the fixed companion chart. There is no change of maps or metric by prime. Divide \(N\) sites into \(t\) nonempty classes \(G_i\) of sizes \(n_i\). A physical arm name has score \(a_-=-1,\ a_0=0,\ a_+=1\); the charge of a word is \(q_i=\sum_{j\in G_i}a_{\omega_j}\).

Let \(A\) be a fixed integer matrix with \(t\) columns. For each row use an opposed pair of the original CP105 readings on disjoint control factors as in [AP-007.26l.1a, §1](two-overlapping-original-score-equations.md): the first right carrier retains the actual three high arms, and the other controls use genuine common primitive high lines. All controls at site \(j\in G_i\) read the **same** \(\omega_j\); row \(\ell\) adds \(A_{\ell i}a_{\omega_j}\) on its right and subtracts it on its left. Condition on the joint original chamber where, in each control, the all-high total is within \(\delta_N/8\) of its own nominal value and every amplitude is at least \(\delta_N=1/(100N^2)\). Use its nominal threshold minus \(\delta_N/4\), translated by \(b_\ell\) on the right and \(-b_\ell\) on the left. Adding the two actual inequalities cancels the named shifts and excludes any low sign. On the high branch integrality forces \((Aq)_\ell=b_\ell\), and conversely that equality passes the pair. Thus precisely the integral words with \(Aq=b\) occur. We assume \(b\in A\mathbb Z^t\) fixed and choose \(c\in\mathbb Z^t\) with \(Ac=b\); take \(c=0\) for the unshifted window. This is a pointwise chamber statement, not an unconditional simultaneous law for the rebuilt route.

Write \(E\) for the actual labelled source, \(L\) for its raw image in \(V^{\otimes N}\), \(K\) for its ordinary kernel, and \(P\) for the lattice of literal pair relations. Write \(\operatorname{Sat}L=(L\otimes\mathbb Q)\cap V^{\otimes N}\). For a finite abelian group \(T\), use the ordinary cap \(e_{p,h}(T)=\log_p|T/p^hT|\), \(h\ge1\). Let \(n_*=\min_i n_i\).

**Theorem.** There is an explicit enlargement \(P\subset P^+\subset K\) by integral relations on a bounded number of variable original sites, the bound depending only on \(A\). There are polynomials \(Q_0,Q_1\) depending only on \(A,b,c\) such that, with \(\eta_{p,h}=\min(h,Nv_p(d))\),
\[
\begin{aligned}
 \operatorname{rk}L &\ge 5^N\bigl(1-Q_0(N)(2/5)^{n_*}\bigr),\\
 e_{p,h}(\operatorname{Sat}L/L)&\le \eta_{p,h}\,5^N Q_0(N)(2/5)^{n_*},\\
 e_{p,h}(K/P^+)&\le \eta_{p,h}\,5^N Q_1(N)(3/5)^{n_*},\\
 \log[K:P^+]&\le N\log(d)\,5^N Q_1(N)(3/5)^{n_*}.
\end{aligned}
\]
The last quantity is precisely the difference of the log covolumes of \(P^+\) and \(K\) in **one and the same** inherited source metric, also at common positive source prices. It is not the raw output cap. All three corrections divided by the actual rank are exponentially small if \(n_*\ge\epsilon N\) for fixed \(\epsilon>0\), and tend to zero if \(n_*/\log N\to\infty\).

## 2. Admissible degrees and actual padding

Two inputs from [the literal pair calculation](two-overlapping-original-score-equations.md) apply to any retained sublist on this chart. First, the proof coframe \(y^*,x^*,y^*-x^*-d u^*\) has determinant of absolute value \(d\) on the three-dimensional summand; clearing denominators on the occupied tensor coordinates and on their pair intersections gives \(d^N\operatorname{Sat}L\subset L\) and \(d^NK\subset P\). Second, for \(p\mid d\) the reductions of all three *integral* pair intersections have common part \(C_{\mathbb F_p}\oplus\mathbb F_pu\), while the three labelled color lines are \(x,y,z\). In the pair-source quotient over \(\mathbb F_p\) one may fix a degree by selecting the common positions and one of three common axes there. Each remaining position retains a colored name. Common-name representatives with the same colored names and common axes are identified by reduced literal pairs. No kernel of newly solved equations modulo \(p^h\) is used.

In class \(i\), let \(m_i\) be the number of common positions, \(k_i=n_i-m_i\), and \(s_i\) the score of the particular colored word. Its precise name admission criterion is
\[
 r\in\mathbb Z^t,\qquad Ar=b,\qquad
        s_i-m_i\le r_i\le s_i+m_i\quad(1\le i\le t).
\]
Indeed the \(m_i\) actual common names realize each integer compensating shift in \([-m_i,m_i]\). Existence of a name assignment is weaker than existence of **one integral vector** usable at all its different names.

For an actual relation, suppose its different terms in one class require shifts with integer extrema \(a,a+w\) in \([-m,m]\), \(w\le m\). Keep \(m-w\) names fixed. The other \(w\) positions may each use a lower adjacent pair \(\{-1,0\}\) or an upper adjacent pair \(\{0,1\}\). Their minima range through \([-w,0]\), and the held sum through \([-m+w,m-w]\). Their total minimum can therefore be \(a\), and then all required shifts occur. At a common \(u\)-axis the lower pair uses the very same \(u\) in its two arms, the upper pair the very same \(u+dy\) in its two arms. Both represent \(u\) at each \(p\mid d\); at a genuine \(C\)-axis retain its fixed vector. Every held site keeps its original lift at its fixed name. This supplies one integral padding tensor throughout each repair with at most \(w\) variable common sites.

## 3. Conformal moves and their lifts

Let \(\mathcal H(A)\) be the nonzero elements of \(\ker_{\mathbb Z}A\) minimal under comparison of absolute coordinates in a common closed sign orthant. This is the [Graver basis](https://doi.org/10.1007/BF01681344). We use only the elementary conformal decomposition: the coordinatewise order on \(\mathbb N^t\) has finite antichains, since in any infinite sequence one can successively pass to infinite subsequences nondecreasing in each coordinate. In each orthant any nonzero kernel vector dominates a minimal one. Subtract it; the signs do not reverse, the difference is integral and its \(\ell^1\) norm strictly decreases. Iteration terminates at zero.

Put \(H_j=\max_{v\in\mathcal H(A)}\|v\|_j\) for \(j=1,\infty\), setting empty maxima to zero, and let
\[
 B=\max(2,\|c\|_\infty,H_\infty),\qquad S=\max(4,2H_1).
\]
A degree class is called good when \(m_i\ge B\). Suppose first that all classes are good, and take an actual admissible colored word with integral witness \(r\). If \(r\ne c\), choose \(v\in\mathcal H(A)\) dominated by \(r-c\) in the same orthant and set \(r'=r-v\).

In a decreasing coordinate write \(j=v_i>0\), \(s=s_i\), \(m=m_i\). If the new charge is below the present feasible interval, set \(D=s-m-r'_i>0\); otherwise set \(D=0\). Then \(D\le j\). When \(D>0\) we have
\(s=m+r'_i+D\ge D\), since \(r'_i\ge c_i\ge-m\). At least \(D\) colored positions are \(z\). Expand those positions by the integral identity \(z=x+y\). In each term the score decreases by some \(\Delta\in[D,2D]\). Now \(s-\Delta-m\le r'_i\) and \(s-\Delta+m\ge r'_i+2m-D\ge r'_i\). For \(D=0\) the new charge was already feasible. Relative to the old common shift, the new shifts differ by \(-j+\Delta\); the spread of these values **together with zero** is at most \(j\), since \(0\le D\le j\). Reflect an increasing coordinate by \(x=z-y\), retaining its signs. Stationary coordinates do not change.

Tensor all the indicated expansions and their actual adjacent-pair padding. This is a true relation from one old term at \(r\) to terms at \(r'\), each with its own retained integral name but identical total output after summation. More precisely, the padding can choose any representative of the old symbol, because all representatives with its colored names are already identified in the reduced pair quotient. The integral relation being added uses the chosen actual representative, not an arbitrary modular lift. If no expansion is needed the old symbol itself already has a representative at the closer charge. At most \(2\|v\|_1\) original sites vary, and at most \(1+2^{\|v\|_1}\) names appear. Induction on \(\|r-c\|_1\), applied separately to each output term, reduces every symbol to charge \(c\).

At \(c\), the class \(i\) colored sums lie in the strip \([c_i-m_i,c_i+m_i]\). All these strips contain zero. The [unit-strip presentation](opposed-window-integral-repairs.md), in the asymmetric form of [the weighted-strip argument](balanced-weight-classes-repair.md), gives the full two-letter color tensor on each class. Its inside and boundary identities below use at most two colored sites and at most two adjacent buffers, hence at most four original sites. These fixed class strips tensor legitimately because their actual charges have now been fixed to the single integral vector \(c\). On any all-good degree the repaired field source has dimension at most \(2^{\sum_i k_i}\), and its raw field image has exactly this dimension. The reduction argument has not assumed that each degree word was present, only that each *admitted* word has an integral witness to start from.

## 4. A unit strip which does not contain zero

Here is the fact needed on the remaining degrees. Let \(k\) colored letters range over \(x,y,z=x+y\) of scores \(-1,0,1\). Restrict to words of total score between integers \(\ell\) and \(u'\), with \(u'-\ell\ge2\). On one site take \(z-x-y\) when all terms are in the strip. On two distinct sites, juxtaposition denoting the tensor in those positions, use the two upper boundary relations
\[
 xz+yz-zx-zy=0,\qquad xz+yx-zx-xy=0,
\]
when the associated double-\(z\) word has score \(u'+1\), respectively \(u'+2\). Use reflected lower boundary identities under \(x\leftrightarrow z,\ y\mapsto-y\) with the opposite scores. These are exact tensor identities. An inside relation has score spread two; each boundary relation has spread at most one.

**Lemma.** The resulting strip module over \(\mathbb Z\) maps injectively to the two-letter tensor under evaluation. If \(\ell>0\), its image has basis the \(y,z\) words with at least \(\ell\) copies of \(z\). If \(u'<0\), it has basis the \(x,y\) words with at least \(-u'\) copies of \(x\). When \(0\in[\ell,u']\) it is the full two-letter tensor. In particular every strip has dimension at most \(2^k\) in every residue field.

**Proof.** In the positive case start with *only* the lower bound \(t\ge\ell\) on the word score. Elimination of \(x=z-y\) increases the score in both terms and terminates. The evaluated \(y,z\) words are independent, and exactly those with at least \(\ell\) occurrences of \(z\) are admitted in this half-space. Inside ternaries therefore present their integral span.

Now impose the upper bound. Whenever \(t>u'\), there is a \(z\), since \(u'\ge\ell>0\). Replace it by \(x+y\); both scores decrease and neither can fall below \(\ell\). The resulting reduction into the strip is choice-independent modulo the listed identities. For \(t\ge u'+3\), after either of two first choices the other can still be made, and the double expansions commute; induction uses smaller scores. At \(t=u'+1\) the difference of first choices is the first displayed identity. At \(t=u'+2\), expand once more only on each still-outside \(y\) branch; the \(yy\) terms cancel and the difference is the second displayed identity. The surviving terms at both boundaries have score \(u'\) or \(u'-1\), including at minimum strip width. Every ternary valid in the half-space reduces to zero: if its largest term already lies in the band use the inside relation; otherwise reduce that term at its indicated \(z\), producing the other two before further reductions. Thus reduction descends to an inverse to the map from the strip into the half-space presentation. Any additional lower boundary identity preserves output and hence does not change this presentation. The span is a coordinate summand in the actual \(y,z\) basis, so the injection persists after reduction modulo a prime. Reflection proves the negative case. For a strip containing zero the cited unit-strip proof reduces both upper and lower outside words and proves that all ternaries from the unrestricted two-letter presentation descend. This also follows by the same two-boundary induction: an outside positive (negative) word has some \(z\) (respectively \(x\)), and a decrement (increment) of size at most two cannot jump across the strip. \(\square\)

## 5. Counting the residual at every depth

Let \(P^+\) be obtained by including all the integral recentering and strip lifts just specified, including strip lifts at the fixed admissible charges used below. The support bound for additional relations is \(S\); no support bound is imposed on the already supplied pair maps.

If some class is bad, span the repaired field source by the sum of its fixed *feasible integer* class-charge slices \(r\). There are at most \((2N+1)^t\) of them. This is a spanning bound: no assertion that different slices give independent subspaces is needed. Fix all bad-class names. In every good class the fixed-charge strip is \([r_i-m_i,r_i+m_i]\), possibly entirely positive or entirely negative. The lemma compresses it to dimension at most \(2^{k_i}\), using the original adjacent-pair lifts with all other names and vectors held fixed. No common center is required on a bad degree.

Summing the choices for a good class costs at most \(5^{n_i}\): three common axes or two line dimensions per site. For a bad class, with \(m_i<B\), choosing positions, axes, and even fixing all their precise names costs at most
\[
 3^{n_i}\sum_{j<B}\binom{n_i}{j}3^j .
\]
Here the colored positions have three named choices, and each common position has three axis choices and at most three fixed names. Summing over the at most \(2^t-1\) nonempty bad-class sets and the polynomial number of charge slices bounds the bad source dimension by \(5^NQ_1(N)(3/5)^{n_*}\). One must **not** apply the charge-slice multiplicity factor to the all-good contribution.

Different all-good degrees give disjoint full field target sectors. The missing target dimensions are at most
\[
 D_0=5^N\sum_{i=1}^t(2/5)^{n_i}
             \sum_{j<B}\binom{n_i}{j}(3/2)^j.
\]
Thus the actual field image has rank at least \(5^N-D_0\), and the same lower bound holds for the ordinary rank of \(L\). The number of \(p\)-nonunit Smith factors of \(L\hookrightarrow\operatorname{Sat}L\) is at most \(D_0\), since the saturation is primitive in the ambient target. For the source, the ordinary exact sequence from \(E/P^+\) onto \(L\), with kernel \(K/P^+\), splits as abelian groups because \(L\) is free. Consequently the number of generators of the \(p\)-part of \(K/P^+\) is \(\dim_{\mathbb F_p}((E/P^+)\otimes\mathbb F_p)-\operatorname{rk}L\). The all-good source upper bound cancels against the actual rank contributed by those same target degrees; only the bad-source bound remains. These comparisons do not substitute the kernel of a reduced map for the ordinary integral kernel. Both finite quotients are killed by \(d^N\) by §2. Multiplying the generator bounds by \(\eta_{p,h}\), and summing the untruncated source lengths against \(\log p\), proves the theorem.

For the four columns of [the original integral polygon](four-class-original-charge-polygon.md), a concrete difference is \(n=(m,m,m,97m)\). The earlier estimate includes \(3^{2m}6^{98m}\), larger than \(5^{100m}\). Here the per-rank relation bound is a polynomial times \((3/5)^m\). Thus a bad class need not force its other classes to be counted as unrestricted formal words. Nothing in this conclusion eliminates the raw losses on [genuinely rare classes](rare-corners-of-original-charge-polygon.md).

## 6. An optional improvement using the extreme pair

The proof above uses only adjacent-name buffers. The literal extreme intersection offers another choice: \(u-dx=(u+dy)-dz\) lies in both extreme arms and reduces to \(u\) at \(p\mid d\). For spread \(w>0\) use \(a=\lfloor w/2\rfloor+1\) adjustable positions, provided \(m\ge a\). Take \(a-1\) extreme pairs and one adjacent pair. Their attainable sums are precisely the full interval \([-a,a-1]\) or \([-a+1,a]\), according to which adjacent pair is chosen: the extreme positions run through a single parity, and the last two consecutive options fill its gaps. Translating by the held total, the possible lower endpoints of such intervals range over every integer from \(-m\) to \(m-2a+1\). Any required interval of width at most \(2a-1\) inside \([-m,m]\) fits. For \(w=0\) no adjustable site is needed.

In §3 feasibility after the color change used only \(D\le 2m\), since the new upper endpoint is at least \(r'_i+2m-D\). Thus one can instead use
\[
 B'=\max\{2,\|c\|_\infty,1+\lfloor H_\infty/2\rfloor\}.
\]
The new support bound is the larger of four and the largest of
\(\sum_{i:v_i\ne0}(|v_i|+\lfloor |v_i|/2\rfloor+1)\) over the conformal moves \(v\). This is sufficient, not claimed optimal. In the purely common-\(u\) sector a single product of fixed vectors cannot in general cover both extrema and the opposite parity: using both \(\pm m\) forces every adjustable site to admit both extreme names, and the triple intersection is only \(C\). One genuine \(C\) position can use all three names; this is a different case.

For a signed test, let \(A\) have rows \((1,1,1)\) and \((0,2,3)\), with \(b=0\). Its kernel is generated by \(v=(1,-3,2)\). At \(m_i=3\) and \(s=(4,-6,5)\) the conservative construction takes \(r=v\) to zero by expanding six colors with six adjacent buffers. At \(m_i=2\), \(s=(3,-5,4)\), the middle class needs the common shift \(2-j\) after \(j\) of its three \(x\)-expansions take the \(z\) branch. An extreme pair \(u-dx\) uses the upper name for \(j\le1\) and the lower name otherwise; the adjacent \(u+dy\) pair uses the upper name for even \(j\), the middle for odd \(j\). This yields an eleven-site lift instead of twelve, still with 65 distinct retained names and the actual signs in \(x=z-y\).

## 7. Two separate limitations

**A real feasible interval need not contain an original charge.** Give the same three columns \((1,0),(1,2),(1,3)\) equal class sizes \(2m+1\), \(m\ge1\), with \(m\) common and \(m+1\) colored positions per class. Choose colored totals \(s=(0,m+1,m-1)\) by all middle, all plus, and \(m\) plus with one minus, respectively. The real kernel is \(r=(-t,3t,-2t)\). Its intersection with the three intervals of radius \(m\) is exactly \(1/3\le t\le1/2\). Integral \(r\) forces integral \(t\), and hence no word realizes this degree, even though the last two columns have determinant one. This remains an empty **word** degree, not a leading lower bound on the full raw index.

**The support depends on the matrix, not just its largest entry.** For \(r\ge4\) classes impose \(q_2=q_1\) and \(q_{i+2}=q_{i+1}+q_i\). The rows have at most three nonzero entries, all \(\pm1\), but \(q=t(F_1,\ldots,F_r)\), \(t\in\mathbb Z\), where \(F_1=F_2=1\). On the unit chart \(d=2\) select an integral summand with one fixed genuine \(C\) coordinate in each class and all remaining positions in the three-dimensional complement. Its raw output is primitive and full: the subclass \(q_i=0\) in each class already spans, by the genuine one-buffer argument in [AP-007.26j.1b](two-weight-charge-locality-obstruction.md).

In this summand fix an extreme output basis word in \(x,z\) on the nonbuffer sites after killing \(u\) modulo 2. Read its coefficient only from the source terms of charge \(t=0\). Every same-charge pair cancels. In a different-charge pair some class needs a change at least \(F_4=3\); changing only its unique buffer is insufficient. A changed nonbuffer name forces the true pair intersection into the discarded common coordinates there, so all literal pairs are annihilated. On a slice of original names a nonzero selected coefficient can use only \(\{-,0\}\) for its \(x\) sites and \(\{0,+\}\) for its \(z\) sites. Thus each varying nonbuffer can contribute charge width at most one and the one varying buffer at most two. To see two different \(t\)'s requires at least
\[
 S_r=\sum_{i=1}^{r}\max(1,F_i-1)=F_{r+2}+1-r
\]
variable sites. Below that threshold, every nonzero contribution has one \(t\), and its sum vanishes by actual target cancellation. The test applies to arbitrary tensor coefficients, not only decomposable line tensors.

The threshold is attained **for detecting a charge exchange**. In each class use the explicit signed transfer of [AP-007.26j.1b, “An exact lift at the required support”](two-weight-charge-locality-obstruction.md) for increment \(F_i\ge3\), with \(F_i-1\) sites; for increments one or two use the corresponding two names of the genuine buffer. Add fixed names in that class to make the lower and upper charges \(0,F_i\). Tensoring the two presentations across classes and subtracting gives an actual relation changing \(t=0\) to \(t=1\). Its common output has some odd extreme coefficient by the displayed original transfer identities. Thus a selected coefficient detects this relation but no combination of pairs and shorter slice relations. In particular the remaining finite ordinary relation quotient has at least one dyadic digit at depth one, by the original exponent bound. This shows that a support bound depending only on bounded entries and row sparsity cannot cover arbitrary numbers of equations. It does not show that \(S_r\) generates the entire kernel or force a leading rank-normalized loss.

**Reproduction and dependencies.** Run each of the following with standard Python.

* `score-matrix-repairs-verify.py` checks 168 exact field ranks (63 at width two), 3,419 inside or boundary instances, and the 65-name original expansion at \(d=2,14\), with 780 active arm preimages in each chart.
* `score-matrix-repairs-mixed-buffers.py` checks the shorter original expansion with 715 active arm preimages in each chart.
* `score-matrix-obstructions-replay.py` independently checks the integer hole and the five-class signed Fibonacci fixture.

These are finite checks; the caps and sufficiency at every ordinary depth use the lattice proofs above. The conformal decomposition is classical; the input on native pairs and exponent bounds is from AP-007.26h/l, the central strip and one-class transfer from AP-007.26i/j, and the original charge-polygon and rare-class comparisons from AP-007.26m. The use of these moves with literal original padding and the off-center strip count are the additional steps here.

**Reference.** J. E. Graver, [On the foundations of linear and integer linear programming I](https://doi.org/10.1007/BF01681344), *Mathematical Programming* **9** (1975), 207–226.
