# AP27FK. Exact two-prime cycle pricing and a cheaper genuine twenty-digit graph

On the exact even AP27FI allocation keep the same 128 physical source names in the observed block \(\{1,2\}\), its four literal clipped graph rows, and both other blocks unchanged. Measure the squared coefficient-source volume by \(V=\prod_i(a_{i,1}^2+a_{i,2}^2)\), in the inherited original orthogonal copies of each name, before applying the output map. The unrestricted minimum with the required uncut equalities at \(2,7\) is \(342787017884704\). No realization of that minimum attains the true uncut loss twenty at \(2221\). With the twenty-digit constraint retained, a necessary stronger lower is \(43876738289242112\), and the explicit literal coefficient list of §4 attains
\[
  V=18346654646865335022705681456865280
     =2^9\,17^8\,2402^4\,5\,2417\,113^2 .
\]
This is a genuine jointly admissible upper, not a purported optimum with the \(2221\) constraint. It improves the old exact graph by a factor strictly between \(9\cdot10^{89}\) and \(10^{90}\) in squared source volume. There is no claim of uncut comparison at other primes or of an optimized target coarea.

## 1. Literal residue pairs and the complete two-prime test

Write \(q=14\) and use the exact AP27FI even observed block. The ordinary original coefficients for name \(i\) are the integer pair \(v_i=(a,b)\). They multiply its two physical word offers \(q^{k(i)}v_{i,1}^{\rm phys},q^{k(i)}v_{i,2}^{\rm phys}\), not any rescaled target basis. The true least multipliers \(m_{i,1},m_{i,2}\) in FI's original raw lattice impose \(m_{i,1}\mid a\), \(m_{i,2}\mid b\). Each name occurs once. The fixed four coefficient pairs are
\[
  v_{422}=(0,1),\quad v_{436}=(1,0),\quad
  v_{439}=(8,7),\quad v_{446}=(7,8).
\]
No equivalent line representative is substituted for these pairs.

The observed block has 128 names and exact charge \(\sum_i k(i)=384\), twice the original sheet charge \(192\). Thus an ordinary admissible graph gives uncut equality at \(p=2\) or \(7\) if and only if its normalized physical determinant (after removing only the literal \(q^{k(i)}\) scalar from each row for this test) is a \(p\)-unit. Indeed, the true target inclusion has \(p\)-valuation 384; the removed row scalar determinant has that very valuation, and the graph is contained in the true target by the \(m_{i,s}\) rules. A unit determinant relative to the actual raw target retains equality at every positive \(p\)-depth and not merely at the first one.

At \(2\) and \(7\) each normalized local physical tensor is supported on just one residue coordinate: \(r=1_{M,K}\) for each constituent bit at \(2\), and \(c=1_{M,H}\) at \(7\). In the eight original local address slots the four-coordinate values are therefore
\[
 r=(0,0,2,2,1,1,3,3),\qquad c=(0,1,0,1,3,2,3,2).
\]
Only for indexing the residue seats invert the actual physical swap on a band-B factor. The leftover nonzero scalar of this residue agrees across the two sheets, since the true two \(K\)'s agree at these two primes, and on band B only the physical positions switch before inverting that indexing swap. This scalar is a unit. We do not make this replacement at \(2221^2\).

Exactly two assigned names occupy each of the 64 seats of each prime; this is checked on the actual FI address set. Each normalized determinant then decomposes into sixty-four \(2\)-by-\(2\) tests, with the two rows on each seat equal to their common nonzero residue tensor times their coefficient pairs modulo \(p\). Hence for each matched pair of names, both coefficient pairs must be nonzero at the matching prime and their lines in \(\mathbb P^1(\mathbb F_p)\) must be different. Conversely, these line inequalities on every pair are sufficient for uncut exactness at \(2,7\), subject to the actual least multipliers. The two perfect matchings on the 128 literal names have union the disjoint sum of eight alternating length-four cycles and twelve length-eight cycles. No frozen pivot choice is needed; both components of a pair may be nonzero modulo either prime.

If a graph row is pure on one sheet, that occurrence must have zero native raw surplus at both primes. To see the necessity, any nonzero determinant term on the actual two-prime residue matrices selects exactly one normalized seat per coordinate and always must use a pure row's single available sheet. A selected component has unit coefficient at that prime; in the original raw generator coordinates its surplus is nonnegative. The true 384 charge says the sum of those selected surpluses is zero, so every selected surplus is zero at that prime. The exact local table is the one in AP27FH §1, and its sums independently give the true multipliers in the accepted FI replay. This extra pure eligibility test only discards states that cannot participate in any graph already passing both line tests.

## 2. Finite exact price, including all minimizing supports

For each name use the state
\[
 (s_2,s_7,B),\qquad
 s_p=[a:b]\in\mathbb P^1(\mathbb F_p),\quad
 B=(1_{a\ne0},1_{b\ne0}).
\]
The projective part has at most \(3\cdot8=24\) possibilities. Marked \(B\) concerns literal ordinary coefficients, not coefficients reduced at either prime. In each state and each name, retain the least possible \(a^2+b^2\) among its actual multiplier-allowed integer pairs (the four fixed rows have only their actual pair). This local minimum is finite and exact: put \(a=m_{i,1}u,b=m_{i,2}v\). The two field lines depend only on \(u,v\) modulo 14. For a nonzero residue a closest lift has absolute value at most 7; a zero residue can use 0 if its support is absent, and a nearest nonzero lift of absolute value 14 if its support is present. Simultaneous sign reversal on a free ordinary pair preserves both lines, its support, admissibility and price. Thus \(0\le u\le14\), \(-14\le v\le14\) with \(v\ge0\) when \(u=0\) cover all state minima. This observation proves the finite local search even for unbounded integral graph coefficients. Retaining one least pair in a given state does not discard distinct supports because the support is itself part of that state.

Walk each actual alternating cycle in order, starting with its \(2\)-edge from the least as yet unvisited original address. For a fixed starting projective state, a recurrence over successive names multiplies by the new state cost, minimizes over valid consecutive distinct projective lines at the prescribed edge prime, and checks the closing edge. The recurrence takes the union of all support strings at equal minima. Its correctness is induction along the path for fixed start, followed by the closing test and minimum over starts. Cycles are independent for these tests, so their scalar minima multiply and their support strings combine freely. The only nonunit cycle prices are \(4834,34,4804,12769,34\) in the resulting order, giving
\[
 V_{2,7}=342787017884704.
\]
Every graph attaining this number must attain its local coefficient cost in every chosen state and the minimum on every cycle; otherwise an admissible replacement confined to a cycle reduces the product while retaining the four fixed rows. Conversely every chosen state of a minimizing path has an admissible ordinary least pair, which yields an actual global graph on this block with the two uncut equalities and unchanged clip. The other actual blocks are held at their original FI choices.

There are exactly \(128\) combined support patterns of minimizing states. Their first-\(2221\) rank cannot be inferred by pretending their actual signs or ratios are irrelevant. Instead let \(D\) be the actual 104 type-1/2 names of FI, with the other 24 separated. For each of the 128 patterns, enlarge the span of the \(D\) graph rows to the sum of the spans of their *supported pure offers*, independently on each sheet. Replacement by a larger span makes the bound valid for all signs and all ratios, even ones not chosen by the local replay. Exact rank of these two separate linear spans on the true first-\(2221\) residue factors has total at most \(73\) on every pattern. This gives
\[
       \operatorname{rk}_{2221} G \le 73+24=97
       \qquad\text{for every graph of price }V_{2,7}.
\]
In this calculation ambient and actual target coordinates differ by an invertible local basis change, as FI proves. It is an upper by a support enlargement, not a claim that the first-prime rank of a minimizing graph equals the sum of the two projections.

## 3. A stronger necessary lower for attaining the twenty digits

The actual FI cylinder contains the 104 names \(D\) in a 42-dimensional residue subspace of each sheet. To reach total rank \(108\), the \(D\)-rows have to span all \(84\) dimensions of this two-sheet cylinder: the other 24 rows add at most 24. This uses precisely the rank condition detected by the first layer, without replacing the needed second-layer test for feasibility.

All possible pure \(D\)-rows on each sheet lie among 65 true zero-surplus original offers, after using the literal conditions on the four fixed rows. Their actual residue span has dimension \(36\) on each sheet. The replay verifies these two ranks directly on the original words. Consequently the entire pure \(D\) part has rank at most \(72\), and rank \(84\) requires at least \(12\) mixed \(D\)-rows. Outside \(D\), four original names \(209,280,472,494\) have no simultaneous zero-surplus pure sheet. All four must be mixed. In total at least \(16\) actual mixed coefficient rows are necessary, and the two separate quotas are available for pricing.

Augment the exact cycle recurrence with the number of mixed rows from \(D\), capped at 12, and the number of mixed rows from outside \(D\), capped at 4. Each path step records its ordinary support, and minimum convolution over the cycles yields the exact least price among all two-prime graphs satisfying these two necessary quotas. The same attainable-state proof as §2 applies to the augmented table. Its value at the doubly capped pair is
\[
     V_{\mathrm{quota}}=43876738289242112=128V_{2,7}.
\]
This is a **lower** for the problem with the twenty-digit constraint; quota alone is not certified sufficient for attaining rank \(108\) or FI's higher-depth profile. In particular it does not fill the still open global optimization gap.

## 4. A single literal all-depth witness at much lower price

The accompanying checker fixes all 128 coefficient pairs reproducibly in the original address order. Its initial signed array is the rowwise shortest actual pair with the old independent zero-versus-nonzero status on each sheet at \(2\) and at \(7\), with the fixed four kept, first coordinate nonnegative for a free pair, and lexicographic tie break on the pair. Then its listed 53 ordinary literal replacements are applied simultaneously. This is a fixed specification of one coefficient list, not a request to optimize or rerun a search. Both other blocks are kept at exactly their original FI allocation and original coefficients. No source name is added, omitted, moved between blocks, or changed in the tensor factors. The exact resulting sorted 128 name-to-pair list, rendered by Python as the representation of the list of pairs, has SHA-256 `a98eadb7ffaaa3228ed43ac93671863d0172894d7df18062dc258727b7ff6cd3`.

There are 103 pure rows and 25 mixed rows, including the two originally fixed mixed rows. All rows obey their true integer multipliers and all prime seat tests; the independent exact relative rank reads are \(128,128\) at \(2,7\), and \(192,192\) on each unchanged triple. The observed four clipped rows in \(q^5\) units are exactly
\[
(0,2),\quad (2,0),\quad (-248696,49),\quad (49,-248696).
\]
They retain their actual ordinary image, not just its reduction or determinant. Their clipped target equality is inherited literally from FI/FH.

To certify the uncut all-depth loss at \(2221\), one uses the actual original two \(K\)'s, actual row powers \(q^{k(i)}\), actual precise physical swaps and actual raw generators. In both the actual ambient and the true relative matrix there are \(108\) unit pivots modulo \(2221\); the complementary \(20\)-by-\(20\) Schur floor, computed modulo \(2221^2\), is divisible by \(2221\) with invertible divided residue. This proves that the true local Smith profile consists of 108 units and exactly twenty factors with valuation one. It gives ambient raw loss twenty at every positive depth for reduction of this ordinary graph. It does not merely check that first-layer rank happens to be \(108\), infer a saturation, or solve unrelated fresh equations at each depth. FI provides the matching arithmetic lower on this exact allocation.

The coefficient product of this witness is the \(V\) displayed above. The old positive graph has product \(113^{44}2465^{10}\), and both the inequality \(9\cdot10^{89}<113^{44}2465^{10}/V<10^{90}\) and the displayed factorizations are checked by integer arithmetic. These prices concern one inherited physical source metric: different original names have orthogonal coefficient slots, with Euclidean sum of squares in the two copies of each. Thus the product is the determinant of their source Gram, i.e. **squared** source volume. It is not the covolume of the target or of an image under any newly chosen norm, and it proves neither an all-prime norm identity nor exact uncut equality away from the listed primes. The joint minimum remains bounded only between \(V_{\mathrm{quota}}\) and this witnessed \(V\).

## 5. Replay and provenance

The standard-library replay takes the immutable repository directory, the accepted AP27FI checker, and the accepted AP27FH companion checker. It pins 9,777 and 9,778 bytes respectively, checks the exact accepted FI transcript, and uses that verified physical stock to build new cycle prices, support ranks, count quota and witness checks. The two accepted checks themselves pin the original AP26B.2/AP26J.3/AP26M.3b sources at `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`. Their exact checker SHA-256 digests are `15a7533b7d1574c03470d1667cb9849caf6befde8dc1e5f58c633cb4f0be51de` and `a399561f4cf00ad62f21b5220ac24661d52c98c09b8ef228be5f6332e0bac381`. To replay, run `python3 -I verify.py REPO FI-verify.py FH-companion-verify.py`. Alternatively give `REPO -` and a JSON two-element array of those two exact source texts on stdin. The witness certificate is exact and deterministic; no optimizer, float, or search for a suitable graph is used in the replay.

## Scope and navigation

The exact two-prime cycle minimum and exact mixed-quota relaxation are not all-depth optima. The cap for its minimizing supports is a necessary first-layer obstruction. The 53-replacement graph, separately checked at the second 2221 layer in the literal original physical target, gives an attained all-depth upper. These are squared source volumes on the same physical occurrence axes and not a target covolume comparison or an all-prime repair.

See the [fixed-role exact minimum and analytic mixed-line lower](exact-fixed-role-price-and-native-mixed-lower.md), the [original two literal FH rosters](two-complete-original-graph-rosters-for-permitted-clipped-pairs.md#2-two-full-literal-rosters-and-their-graph-coefficients), and [the original marked clipped restriction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md#the-two-literal-restrictions). The [exact replays and input paths](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-even-crt-source-pricing/README.md) reproduce the volume bounds and the attained 2221 profile.
