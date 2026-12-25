# AP28A. An unsaturated quotient gives a 173-name lower bound

**Theorem.** On the same exact original old AP26J.3/new FJ roster, fixed raw targets and literal clipped rows used in FO and FU, suppose an ordinary raw-contained graph gives the full basis at \(2,7,2221\). Count a name once if any nonzero coefficient lies on a physical sheet outside its own old assigned block. The numbers of such names in the three new blocks are at least \(42,75,56\), hence at least **173**. The first bound is FO's. The two stronger bounds use the same named carriers and keep all three original held rows \(436\mapsto1,\ 438\mapsto0,\ 439\mapsto1\), with unit coefficients. No real payment assumption or optimum is asserted. In particular this lower bound applies to each ordinary all-prime or jointly paid completion. It does not by itself construct a 173-name mask or graph.

## 1. Slack in a fixed projected quotient

Work at \(k=\mathbb F_{2221}\). An allowed pure offer is the actual least-integer-multiplied tensor contribution in the corresponding sheet's raw basis. Its integer coordinate content is not divided out. The 2 and 7 conditions give the original compulsory names and the original five middle pairs of FO. Pick any one of the two names in each pair that actually changes, allowing both to change. These chosen names and the compulsory names give a set \(M\) of 44 required changes in the middle block. Optional hereafter means outside \(M\), not independently erasable in the lattice.

In each singleton-safe sheet \(s\) let \(J_s\) be the optional names whose original allowed overlap is that sheet. Put \(S_s\) equal to the span of their actual pure relative vectors in the sheet. No saturation by the actual retained names is assumed: we project by the whole fixed direct sum \(S=\bigoplus_s S_s\). In the middle block write
\[
 d=192-\sum_s\dim S_s.
\]
If \(m\) names change, the unchanged rows are independent, lie in these singleton-safe pools, and number \(192-m\). Thus \(m\ge d\). All unchanged rows project to zero in the fixed quotient. The projected rows of a complete ordinary basis still span its \(d\)-dimensional quotient, regardless of which safe rows were actually retained. Choose \(d\) independent projected rows and expand a nonzero minor of those rows as sums of allowed sheet contributions. At least one term chooses one projected pure offer from each selected name and gives \(d\) independent quotient columns. This is a linear test on the actual graph; the selected pure offers are not asserted to form a new full integral graph.

For every mandatory name use one auxiliary unit coordinate, shared by its alternative sheet offers. For each optional singleton pool \(J_s\), use the columns of the relation space of the exact pure-vector map \(T_s:k^{J_s}\to S_s\), in disjoint auxiliary coordinates for different pools. Let \(D_s\) be the optional names in this pool that actually change, and let \(L_s=J_s\setminus D_s\). The vectors indexed by \(L_s\) are independent since their unchanged graph rows are nonzero scalar multiples of their original singleton offers. Restriction \(\ker T_s\to k^{D_s}\) is therefore injective. The full collection of auxiliary deletion columns from \(D_s\) has rank \(|J_s|-\dim S_s\), and its column-rank deficiency is exactly \(\dim S_s-|L_s|\). The deficiency of any subcollection is at most that value. Consequently, among the \(d\) selected projected pure offers we can discard at most
\[
 \sum_s(\dim S_s-|L_s|)=m-d
\]
to obtain an auxiliary-independent set. Those remaining offers are still quotient-independent. A deleted singleton name's original sheet contributes zero in this fixed quotient; only its genuine exterior sheet offers appear. No hypothesis that a nonzero coefficient in a changed row must survive at 2221 is needed: the argument only chooses terms of an already nonzero minor.

Let \(G\) be the exact finite set of allowed offers having both quotient and auxiliary columns nonzero. Any split \(G=X\sqcup Y\) bounds the size of a simultaneously independent selection by the rank of the auxiliary columns on \(X\) plus the rank of quotient columns on \(Y\); call this bound \(r\). The discarded offers cannot have remained in a simultaneously independent selection if either column is zero, so using precisely \(G\) is justified. The consequence is
\[
 m\ \ge\ 2d-r.
\]
This test charges missing safe rank rather than forcing the safe spans to be saturated. That distinction is what allows FU's saturation argument to yield new lower bounds.

## 2. Middle block: exhaustive pair choices

Use the exact original choices from FO, one selection from each disjoint pair
\[
 (3,17),\quad (41,185),\quad (42,98),\quad (269,413),\quad (295,302).
\]
There are 32 possibilities for the chosen set in §1. The dimensional values \(d=71,72,73,74,75,76\) occur respectively \(1,5,10,10,5,1\) times. For the one \(d=76\) case the capacity inequality alone exceeds 75. For each other choice an explicit independently verifiable offer split gives the following distribution of certified bounds: 75 in four cases, 76 in twelve more cases by the split and one by capacity, 77 in twelve cases, and 78 in three cases. These are certificate bounds, not statements of equality for the graph minimum. Each split is separately re-ranked using the actual quotient and deletion coordinates; the source data do not consist of a solver status or an assertion about search exhaustion. Thus every graph has at least 75 changes in the middle block.

At exactly 75 the only possible five-name choices are
\[
\begin{gathered}
 (3,41,42,269,295),\quad (3,41,42,269,302),\\
 (17,41,42,269,295),\quad (17,41,42,269,302).
\end{gathered}
\]
These are candidate pair covers, not complete masks or witnesses. In particular 41, 42 and 269 must change; 185, 98 and 413 cannot be the respective sole changed name of their pair. The conclusion follows by taking any available choice in each actual pair; when both members change no extra restriction on which was actually used in a determinant term is assumed.

## 3. Terminal block: a direct bound from the FU split

The terminal block has 42 compulsory names \(F\), 86 optional cylinder names \(Z\), 16 other optionally safe old-\(D\) names \(N\), and 48 optional old-\(E\) names. Use exactly the fixed FU subspaces: dimension 42 on each of sheets 5 and 6 from the full old-\(D\) cylinder, and dimension 41 on sheet 7 from the full optional old-\(E\) pool. They are in disjoint physical sheet summands, so the fixed quotient has dimension 67. These original ranks are checked in the exact relative coordinates. Never assume that the graph's unchanged rows span these subspaces.

Let the counts of changed names in \(Z,E,N\) be \(2+e_Z,\ 7+e_E,\ e_N\), respectively. Independence of unchanged rows gives \(e_Z,e_E,e_N\ge0\), by the same individual safe caps as FU. Thus the total terminal number is \(51+e_Z+e_E+e_N\). Let \(c_E\) count the changed old-\(E\) coloops of the full optional sheet-7 configuration (a coloop is a row whose deletion lowers the full rank). Then \(c_E\le e_E\): deleting \(c_E\) coloops lowers the total rank by at least \(c_E\), whereas the independent retained old-\(E\) rows number \(41-e_E\).

Project a full unit onto the fixed quotient and choose 67 independent row classes. Expanding one nonzero minor gives 67 independent pure projected offers, one per contributing address. The exact FU split's first part uses only the same 38 compulsory names, all \(N\), and the \(Z\) offers, which project only on sheet 7. Its second part contains all noncoloop \(E\) exterior offers and the remaining compulsory incidences. The rank of the entire second part's quotient vectors is 6. These explicit properties of the split are verified by the replay, including the first part's name classes, the inclusion of every nonzero offer in the designated lists, and the rank of the second part.

For arbitrary masks the new possibilities omitted from the original split are \(N\) offers on sheet 7, and \(E\)-coloop exterior offers. Assign those to the first part. This adds no new \(N\) names beyond the same 16. There can be at most \(c_E\) selected \(E\)-coloop offers, since each chosen offer has a distinct name. Unchanged \(Z/E\) rows contribute no quotient class and the nonselected old sheets do not add options. Therefore the selected 67 offers are bounded by
\[
 67\le 38+16+(2+e_Z)+c_E+6=62+e_Z+c_E.
\]
Since \(c_E\le e_E\), the terminal count is at least 56. This proof allows any number of additional changes and uses number of names, not number of their occurrences; it uses only the quotient rank in the second part. In particular it does not depend on a conjectural extension or optimality result.

At 56, equality forces \(e_N=0\) and \(c_E=e_E\). All 16 \(N\) names stay old-safe. Exactly seven changed \(E\) names are noncoloops, and any excess \(E\) losses are actual sheet-7 coloops. In addition the original raw relative singleton sheet-7 \(E\) rows satisfy a nonzero dependence modulo 3 with support
\[
 \{36,84,220,292,428,476\}.
\]
At least one must change in an ordinary all-prime unit. Exactly 84 and 428 in that support are coloops at 2221; if neither of these moves, at least one of the other four must move among the seven noncoloop losses. The test at 3 is an extra surviving-window condition; it is not used to obtain 56 or 173.

## Replay and provenance

The sibling standard-library verifier runs the exact accepted FU verifier with original pinned stock and exact accepted FO/FL/FM/FU data, rechecks its 1,366-byte output, reconstructs the original field vectors, and independently ranks each part of the 31 new explicit middle partitions. It checks all possible pair choices and checks the exact terminal split structure and the additional mod-3 relation. The middle certificates store only the first offer-index subset; the other part is the complement in the independently reconstructed ground set. This verifies candidate rank bounds without invoking any optimizer. The accepted FU proof owns the full data model, original split construction, and lower 167; this AP28A companion adds the exact unsaturated-quotient argument, 31 middle rank witnesses, and terminal name-class accounting. No release or pricing claim is made by this companion.

## Editorial scope and navigation

The three notes give the accepted interval **[173,178]** on the exact fixed original roster and literal clipped carrier. The finite-prime lower is ordinary and does not require price. Inclusion-minimality of the preceding 179 masks does not imply a global lower of 179. The new witness exchanges permissions and replaces the pair comparison term, preserving the original global same-name reserve comparison and both triple parts. There is no optimum, general varying-cut comparison, or claim about freshly solved congruence kernels. The exact replay package is staged under `computations/original-paid-roster-unsaturated-gap/`.

- [AP27FO: original safe spaces and the terminal one-name accounting](the-marked-old-support-rank-debit-on-the-new-paid-roster.md#3-exact-safe-space-ranks-and-the-one-name-terminal-cut-at-2221).
- [AP27FU: preceding three-prime bound and the fixed terminal quotient](three-prime-support-lower-167.md#3-terminal-block-51-impossible).
- [Original AP26J.3 assignment and raw stock](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md#exact-integral-witnesses-and-common-real-budget).
- [AP28A: nested obstruction for the prior masks](fu-pair-permissions-are-inclusion-minimal.md#exact-rank-obstruction-on-the-new-pair).
- [AP28A: actual nonnested paid 178 witness](different-pure-reserve-and-paid-178-name-unit.md#1-one-actual-nonnested-exchange-a-full-signed-certificate).
