# AP28F. Name charges and one-exchange capacity force 177

**Theorem.** On the exact original fixed old AP26J.3/new FJ roster, with the original ordinary raw target and three literal clipped rows, any raw-contained graph whose relative determinant is a unit at 2, 3, 7, 11 and 2221 changes at least \(44,76,57\) distinct names in the three new blocks, hence at least **177**. A name changes if any of its nonzero coefficients lies outside its own old assigned block. This improves the AP28A arithmetic lower \(173=42+75+56\). It applies regardless of real price, but supplies no optimum, no new paid upper, and no unrestricted gluing result.

## 1. Common-name rank staircase

As in FO, for each new original block \(B\) let \(I_B\) be its exact name set. Let \(F_B\) be its compulsory moves from the original marks and the 2 and 7 seat tests. Choose a set \(M\) consisting of these compulsory names and, for the middle block only, one actually changed name in each of FO's five disjoint pairs. If both members change, choose either. Their exact counts are \(33,44,42\).

Work in the actual relative coordinates over \(k=\mathbb F_{2221}\). For each permitted sheet \(s\) and name \(i\), let \(v_{i,s}\in k^{64}\) be the actual least-integer-multiplied raw offer, with no division by integer content. The retained clipped names continue to have only their literal marked sheets. A nonzero whole relative determinant has a nonzero term when expanded over the pure offers of the names. The term chooses one actual sheet \(s(i)\) per name. Since different sheets are in a direct sum of 64-dimensional spaces, exactly 64 names are assigned to each sheet, and their vectors are independent there. A nonzero term chooses a nonzero coefficient in the graph; no converse about ordinary graphs is being assumed.

Give each available name–sheet incidence the indicator
\[
 c(i,s)=1_{\{i\in M\ \text{or}\ s\notin\operatorname{old}(i)\}}.
\]
Every counted incidence of a term is a genuinely changed name of the graph, since the names in \(M\) were already necessary and any other counted incidence uses an exterior component with nonzero coefficient. Let \(v_i\) be any integral score depending only on the name. Put \(w(i,s)=c(i,s)-v_i\); for each sheet define \(r_s(t)\) to be the dimension of the span of all its actual offers of adjusted cost at most \(t\), including only the unchanged literal held-sheet choices for the clipped names.

If all adjusted costs are in the integer interval \([a,b]\), at most \(r_s(t)\) of the 64 selected sheet rows can have cost at most \(t\). Counting upper thresholds, and adding back the common name score once for every name, gives
\[
 \#\text{changed names}\ \ge\
 |I_B|b+\sum_{i\in I_B} v_i
    -\sum_{s\in B}\sum_{a\le t<b}r_s(t).
\]
Indeed each adjusted cost \(w\) equals \(b-\sum_{a\le t<b}1_{\{w\le t\}}\). The common score cancels even if a different determinant term is chosen. It is an auxiliary integer charge, not the real same-name weight and not a selection of new rows. The method retains dependence between old-safe and exterior choices through whole rank subspaces in the same actual sheet; it does not require the unchanged rows to span a prescribed safe quotient.

## 2. Two short exact new staircases

The compact certificate gives the same one original-address score for **all 32** allowable choices of one name in each original middle pair. Their raw-vector rank profiles coincide:

| New block | Cumulative levels | Sheet rank lists in order | Sum of scores | Lower |
|---|---|---|---:|---:|
| 0,1 | 0 | 41; 45 | 0 | 42 |
| 2,3,4 | -2,-1,0 | (27,36,62); (27,36,64); (0,54,62) | 252 | 76 |
| 5,6,7 | -3,-2,-1,0 | (0,45,45,64); (0,45,45,64); (27,27,47,64) | 338 | 57 |

In every case \(b=1\). The improvement comes from \(192+252-368=76\) and \(192+338-473=57\). The pair uses FO's original \(128-41-45=42\). The triple rows neither assume unchanged pools are saturated nor force one selected offer to satisfy multiple primes. The roles of 2 and 7 are their exact compulsory support and pair-cover conditions; 2221 supplies the actual sheet ranks. Both rank calculations use the same held original objects.

## 3. Tight pair equality is incompatible with the same names at 3

For the pair \((0,1)\), the staircase alone gives 42; suppose a graph changes exactly 42 names. Every nonzero pure determinant term at 2221 then has cost exactly 42: it cannot cost less by the pair staircase, and every charged name genuinely changes. In particular every *optional* changed name occurs on its exterior sheet in every such term. The compulsory names are charged regardless of which sheet is selected for them.

Fix the certificate's one actual 42-cost 2221 selector. In each sheet its 64 vectors are an independent basis. Form a directed graph on all 128 original names. An arrow \(i\to j\) for the candidate sheet of \(i\) means its vector has nonzero coefficient at the selected basis vector of name \(j\) in that sheet. The arrow's increment is the candidate cost for \(i\) minus the selected cost for \(j\). The replay verifies every increment is nonnegative, in both coordinate descriptions. This graph is formed from the literal permitted vectors, with the three clipped rows kept fixed.

Now express any other nonzero 42-cost pure term in the reference bases. Expanding its determinant in those bases gives a permutation from its names to the reference names along these nonzero arrows. The sum of increments is the difference of the two costs, so it is zero. Every used arrow has zero increment; the permutation is a union of directed cycles. An optional exterior incidence of that term must therefore have an arrow within a strongly connected component of the **zero** increment graph. This is a necessary restriction only. It applies to all possible 42-name graph supports, because every optional changed name has to appear in the 2221 term.

The full relaxed menu from this restriction has the 33 compulsory moves and 38 and 12 exterior choices respectively from the old-safe sheet-0 and sheet-1 pools. Do not select one preferred menu within it. In this entire larger menu, the following set of 28 names has allowable-offer span of dimension 13 on sheet 0 and 14 on sheet 1, now at \(p=3\):
\[
\begin{gathered}
 72,73,75,77,78,79,107,108,122,124,200,206,329,331,\\
 333,335,344,350,361,362,363,364,365,367,378,458,460,492 .
\end{gathered}
\]
The graph rows at those names, regardless of their coefficients, lie in the same direct sum of dimension 27. They cannot be independent. This contradicts the actual unit at 3 on the same pair and rules out 42. A separate 2221 selector is not a simultaneous witness, so no change in graphs, clip, or marks is inferred from exchanging the prime used to test them.

## 4. The one-exchange budget rules out pair 43

Suppose now that exactly 43 names change in the pair. A pure determinant term at 2221 costs either 42 or 43 by the same rank limit. If it costs 42, its exterior optional names are in the tight menu above and at most one more optional name changes in the actual graph without being used by the term. In that case enlarge the tight menu by one arbitrary optional name.

If the term costs 43, every optional changed name occurs in the term. Its permutation against the same reference basis has exactly one increment-one arrow and all other arrows have increment zero. The exceptional cycle goes through this arrow and returns on a path of zero arrows. Collapsing the strongly connected components of the zero graph, that return follows a single path in a directed acyclic graph; within each component every exterior incidence used is already in the tight menu. On each cross-component edge record its originating name if its candidate incidence is optional exterior outside the tight menu; otherwise record nothing. Record the optional exterior originating name of the one positive arrow in the same manner. This forms a finite exact list of enlarged menus: one label choice at each successive component edge of a path. A path is not a proposed graph, and allowing all of the tight menu at once is an upper bound on the actual choices. Positive arrow increments are only 1, since the pair indicator is binary and the reference potential is zero.

There are 54 distinct additions to the tight menu: one empty, 45 singletons, and eight pairs. The original p=3 Hall set detects 48 immediately. One fixed 27-name Hall set at \(p=11\), with ranks 12 and 14, detects five further menus. The only remaining addition is \(\{122,297\}\). It cannot come from the case of one hidden move. Both names actually occur on their exterior sheets in the positive-cycle permutation term, by the construction of the edge labels.

In this one remaining enlarged menu, allowing every possible move except 103 gives a 49-name Hall set of sheet ranks 22 and 26 at 3. At 11, forbidding respectively 188 and 408 gives 46 and 61 names with respective sheet ranks \((21,24)\) and \((31,29)\). In each case its full row span has at least one fewer dimension than names, even after allowing every other move in the enlarged menu. Therefore the same graph must change all five of \(103,122,188,297,408\) in addition to the original compulsory set. The two old-safe pools after removing these compulsory names have ranks **39 and 44** at 2221. Thus there are at most 83 unchanged independent rows among the 128, requiring at least 45 changes in this last window, contrary to 43. This is a conditional contradiction in the menu derived from a budget of 43, not an unconditional lower of 45.

## 5. Replay and scope

The standard-library replay verifies exact earlier stock, FO/FL checkers, FM literal and transcript identities. It reruns FO's original compulsory names and pair conditions. For every relevant level, it independently re-ranks the literal original relative-coordinate offers and the normalized ambient offers, eliminating in opposite coordinate orders; these agree in the table. It also rebuilds the tight pair coordinate supports by two opposite-order inversions, recomputes zero-graph reachability, enumerates the one-positive condensation path labels, and verifies all the Hall rank deficiencies and the final safe ranks in both coordinate descriptions. The calculation does not run the optimizer that discovered the scores or the selector/cut. The certificate stores scores as one digit per name in increasing original address order.

Separate literal 2221 selectors certify that 175 can be attained **in this single-prime selector relaxation**: they keep the literal clipped sheet choices, respect the compulsory support budget, and each consists of 64 genuine independent vectors per sheet. They need not be the same mod 2 or 7 and prove neither a full ordinary integral graph nor payment. Consequently 175 is sharp for the first isolated relaxation, while the pair 42 and 43 budgets fail after adding the actual tests at 3 and 11. Retaining AP28A's independently verified paid 178-name graph gives the interval \([177,178]\) for the corresponding fixed-roster paid minimum unless separately improved. Neither optimality nor an independent real form is asserted.

## Editorial scope and navigation

This proof and the [actual AP28A paid 178-name graph](different-pure-reserve-and-paid-178-name-unit.md) give the interval **[177,178]** on the exact fixed original roster and literal clipped carrier. The arithmetic lower is valid on every candidate satisfying the named finite-prime conditions. The paid upper remains AP28A's original signed graph and whole same-name reserve. This release adds neither an improved paid witness nor an optimum. Its low-cost argument uses the same original names at all five tested primes; it does not extend the comparison to unrestricted overlapping cuts or determine an inherited real metric.

For derivation and provenance, see [FO's exact compulsory supports and five pair covers](the-marked-old-support-rank-debit-on-the-new-paid-roster.md), [FU's preceding fixed-roster bound](three-prime-support-lower-167.md), [AP28A's unsaturated quotient bound](support-lower-173-via-unsaturated-quotient.md), and the [immutable original paid assignment and stock](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/three-whole-original-pattern-blocks.md#exact-integral-witnesses-and-common-real-budget). The exact replay package is under `computations/original-paid-roster-one-exchange-lower/`.
