# Routing tagged words with two tree rules

**AP-007.9b.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b9e4889f91e34f5f94c5b596217b86d19570765f/research/foundations-rebuild/routing-tagged-words-with-two-tree-rules.md)); independently reviewed and clarified by Euler’s team. We prove the one-dimensional case of [OpenAI's one-layer routing assertion](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4390-L4418) under the tree hypothesis of [AP-007.9a](two-tree-substitutions-for-wires.md). We give a different construction of the saving. It uses two simultaneous substitutions, independently of the subdivision depth, with no iteration to force distances and no activation theorem. In the second substitution we join **unequal** widths greedily. A bound on the number of shortcuts as well as their total width is important here.

We keep the tagged permutation, error convention, public records and shorter calls of the cited paper. We specify the combinatorial ingredients that we use from that construction. In particular we use its stage subdivision and sort lifting. The proof does not use a result asserting that the plane exists. The argument for the whole accelerator and the final identity contradiction is separate.

## 1. Statement

Use bits as units throughout. Put $V=2^h$, $T=2^{(\log_2 h)^4}$, $(\log_2 h)^2\le g\le h$, $n=2^g$, $w=w(g)=\lceil g^{1+\kappa}\rceil$, $R=nw$, with $0<\kappa<1$ fixed. The tensor $A_g$ takes $n$ input words of $w$ bits, $n$ output words and one $g$-bit tag per output. It is the indicator that the tags form a permutation and each output equals its indicated input. A switchable call at flag one implements $A_g$. At zero it enforces zero words and identity tags.

There are $r\le T$ cells, each with $m\ge1$ independent parents, $V^{0.9}\le U=rmR\le V^2$. There are three sites per cell, $-,0,+$ at positions $-1,0,1$. Put all parent ports at zero and give each parent an identity $I$ on $N$ bits from $-$ to $+$. Fix any sufficiently small dyadic $t=2^{-W}$. There exist $M\ge1$, $b_0\ge0$, $0<d<1/10$ and a reserve $N=O(R)$ as above. Write
$$
      g'=\lfloor tg\rfloor-b_0,\qquad
       (t/2)g^{1-d}\le \ell\le (2/t)g^{1-d},
$$
where $\ell$ can be any integer in range.

**Theorem.** Assume every modular point on every finite list has a tree metric. For every fixed positive integer $c$ and all sufficiently large $h$ there is an equality
$$
      (A_g\otimes I)^{rm}
           = G+L+\sum_\zeta 2^{a(\zeta)}
                                 \bigotimes_{i=1}^r D_i(\zeta).        \tag{1}
$$
Here $G$ is entrywise an integer multiple of $2^{cU}$, $|L|\le 2^{-cU}$ entrywise, $a$ is an integer of magnitude $O_c(U)$, and each $D_i$ is integral. Each record $\zeta$ uses $O(h)$ bits per cell. Boolean circuits of size $V^{o(1)}$ test validity, classify the record and compute its exponent, counts and settings. There are two classes.

* **Set aside.** Give the cells arbitrary, possibly different, ordinary real spectral prices $H_i$ in bits on unit lines with these three positions. Then
$$
                     \sum_i H_i(D_i)\le 2rmN-U/(2M).                \tag{2}
$$
  The same bound holds for the sum over cells of the **two** log ranks separating $-$ and $+$ respectively from the other sites. We use $\log_2 0=-\infty$.
* **Retained.** Identical configurable hardware per cell uses $O_c(mR\operatorname{polylog} h)$ trivalent signed Boolean vertices and incidences, counting also the ports at calls. Switchable calls at $g'$ have total installed volume $O(mR)$ per cell and enabled volume at most $25U$ globally. Their enabled count in each cell is prescribed and checked even with the calls removed. Unswitched calls at $\ell$ have installed volume $o(mR)$ per cell. Volume at height $j$ counts $2^jw(j)$ bits per call. With all calls removed and all their incidences and exterior ports free, there are at most $2^{B mR}$ nonzero assignments in each cell.

Constants called structural, in particular $M,b_0,d$, the constants in $N$ and the installed $g'$ volume, and $B$, are independent of $c$. The threshold in $h$ can depend on $c$.

## 2. Layout and first substitution

Put $s=18(t^{-1}-1)+1$ and $M=8(s+1)$. Choose the permitted $t$ small enough that $5s t^{1+\kappa}<1/2$. Multiply all three site positions by $M$ for the accounting. A vertical bit is charged its length between layers. A horizontal transfer of a bit within a group along a variable link is charged one. Fixed connections within a layer are free in this accounting. Each such connection used below has a predetermined pair of endpoints with a structural width bound. At fixed tags and fixed histograms all same-layer operations are local at the corresponding site for the price and rank estimates.

First sum over the permutations, pinning the exterior tags. We use the [subdivision lemma](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/two.tex#L1-L113) with divisor $1/t$. Each of the $n$ matched words follows a path of $s$ tiles, one tile at each successive stage. A tile matches an input to an output of the same group. The two lists of a group have equal size $l=2^{tg+O_t(1)}$. In a stage the sum of the $l$ is at most $C_s n$, including unoccupied positions. Distinct paths occupy distinct positions at each boundary, and the identifications between stages are fixed. The lists and connections are given by advice. The tiles are computed deterministically from the matching in $O_s(n)$ word operations on $O(g)$ bits. In this application each address list is checked by a marker array.

At every boundary position use a column of three layers, reserving $w$ long bits from negative to positive. Also reserve a fresh column of $w$ long bits at every input and output position in every stage. Connections between a position and its copies within a layer are fixed. These positions including unused ones determine $N=O_s(R)$. Unused long bits pass unchanged.

Use [rule (1) of AP-007.9a](two-tree-substitutions-for-wires.md#2-two-rules) for each path, with its $s+1$ boundary columns and the demanded word transfer. For either rule we work with a fixed large template for $u$ copies after clearing the denominator by $M$, hence on bundles of width $Mu$. There are finitely many template types, and $u$ can depend on $c$. Apply as many whole bundles as fit. The residual fewer than $Mu$ bits travel directly along all $s$ tiles and keep their long bits.

In an ordinary template summand every elementary main alternative shifts a negative or positive half-wire across **every** tile along that path with the same sign. The other wires are vertical. The cross-layer cost is preserved. Each fallback uses only vertical wires or only horizontal wires along one tile. Its horizontal volume is at most the reduction in cross-layer cost. The two arithmetic corrections have separate vectors at the sites and no wires before communicating the choice. Thus each tile has two outstanding shifted widths $b^-,b^+$, with $b^-+b^+\le w$. In particular these widths do not include the fallbacks.

## 3. Greedy chains with varying widths

In each group fix a bounded-degree graph of joins from outputs to inputs as in [AP-007.9a §5](two-tree-substitutions-for-wires.md#5-counting-the-necessary-short-transfers). Take $0<\eta<1/(100s^2 C_s)$, increasing $C_s$ to at least one. Every pair of sets of size at least $\eta l/3$ meets a join.

For each sign separately, scan the lists of $s$ distinct tiles connected successively by joins, in a fixed order. Whenever all their current widths are positive, take a chain of width equal to their minimum, and subtract it from each. A single scan suffices, since widths only decrease. With the given matching and bounded degree this is $O_s(l)$ word operations by enumeration from each starting tile. At least one tile loses all its remaining width at every acceptance. Fewer than $s\lceil\eta l\rceil$ tiles retain positive width at the end, by the ordered-list argument in the cited section. Make these last tiles chains of length one.

The number of chains of either length for each sign is at most the number of tiles initially positive for that sign. The number through a given position is structurally bounded, since the degree and $s$ are fixed and a particular list can be accepted at most once per sign. Let $J$ be the sum of the widths of all the chains. Summing over the groups, stages and parents, we get
$$
   \begin{split}
      \#\text{chains}&\le 2srmn,\\
      J&\le \frac{sU}{s}
               + 2s w\sum_{\rm groups}\lceil\eta l\rceil
           \le (1+2s^2 C_s\eta+o(1))U < 2U .                       \tag{3}
   \end{split}
$$
The group sum includes all stages in all parents. The first term for $J$ uses that a full chain consumes $s$ times its width. The ceilings cost $o(U)$ since every group size tends uniformly to infinity. In the first line the factor $n$ counts **occupied** positions only.

Apply [rule (2)](two-tree-substitutions-for-wires.md#2-two-rules) to each chain. Identify the output triple of a tile with the next input triple along their fixed join, gathering the indices within their respective layers. Take the fresh long bits from the input of every tile and the final output. No position needs more than $w$ of these, since its assigned pieces across both signs partition at most its outstanding width. Any unused reserve is unchanged. For residual bits below the template size implement the shifted half-wire by a vertical half-wire then the actual tile, using fixed joins when needed.

The main alternative now uses only vertical wires and **one** center shortcut within the group. For every fallback the same cost inequality as in §2 holds, using the shifted wires and fresh long bits as the cross-layer demand. No shifted wires remain. If $C$ is the cross-layer cost, $F$ the horizontal bit total and $K=2MrmN$, this gives before communicating choices
$$
                             C+F\le K+J+o(U).                        \tag{4}
$$
Indeed in both rounds costs telescope, with only the shortcuts and residual bits additional. The total residual cost is $O_c(rmn)=o(U)$ by the count in (3).

## 4. Histograms, the choices themselves, and arithmetic errors

At each path or chain record the counts of each of the finitely many signed template summands, including the individual correction choices. The histogram takes $O_c(\log g)$ bits. It determines the counts and widths of all types of output wires, scalar exponent and corrected widths. At an endpoint, order output wires in consecutive bundles by type and pair of endpoints, breaking ties by occurrence order. The **positions inside** these bundles depend on the word of actual choices. The released widths and allocation to later chains depend only on the histogram. This permits the second substitution on fixed bundles while the first choices are still summed inside the local maps.

For each path or chain transmit the word of actual choices along its tiles and fixed joins at the center, with copies to the three layers at each column. The signed tables and code checks at the sites implement the indicated summand once, with invalid encodings rejected. Use a fixed type field per occurrence (ordinary, high or low), then fields of length at most $\lceil\rho u\rceil$ for ordinary choices and $\lceil A u\rceil$ for corrections by [AP-007.9a §4](two-tree-substitutions-for-wires.md#4-how-the-rules-act-on-integer-arrays). The total length is known from the histogram. One can sum over a word at a single site and copy it by equality wires. Require the histogram there, and at every site use the same deterministic decoding. Distinguish the two corrections even when their table entries agree.

The cost of communicating one bit is bounded by a structural constant depending on $M,s$. The total nominal width across paths and chains is at most $U+J\le3U$. Take $\rho$ small, each $u$ large, and allow at most $\alpha U$ corrected width of each kind per round with $\alpha>0$ small. Since $A$ is structural the entire increase in $C+F$ is at most $U/2$. The bounds on the rates and on $\alpha$ are fixed before the arithmetic precisions. We then take the template powers large enough for both the rates and the precisions. Update $C,F$ to include these communications. Every kept history then satisfies
$$
                               C+F\le K+3U .                         \tag{5}
$$
Within a single position the widths are bounded structurally by $O(w)$ even before imposing correction cutoffs. This follows from bounded incidence, the structural wire counts per nominal bit in the finite menus of AP-007.9a, and the same bound on code lengths. Fixed joins can use separate buffers for each incident edge.

Here are details justifying the cutoffs. At each of the two rounds cut the selected wires, leaving the two sets of ends free. Before applying the exterior scalar, all integer paths for any one output entry have total absolute weight at most $2^{bU}$ for structural $b$. Indeed the address and histogram fields use $O_c(rmn(g+\log g))=o(U)$ bits. The indices on both sides of the cuts, the remaining wire indices, the bits at signed tables and the words specifying their choices have structural total size $O(U)$ by the preceding bounds. Each local weight is $0,1,-1$. No expansion of a local table into extra summation indices is necessary. For the second round one fixes the first-round histograms before choosing its cuts: the canonical endpoint ordering fixes the physical cut ports and the outer scalar, while the actual choice words and their paid copies stay outside these cuts.

Increase $b$ to dominate $c+1$ and the total template multiplicity divided by $U$. Put $z=(c+1)U$. At each round first remove old exponents outside
$$
                           [-z-(b+2)U,\ z).
$$
The upper tail is divisible by $2^z$ and the lower costs at most $2^{-z-1}$. In the window use the low cutoff first, retaining the ordinary plus high parts together in all other slots. With $c_L,c_H$ the two precision parameters of AP-007.9a, an excess of $\alpha U$ corrected bits uses multiplicity $>\alpha U/M$. Thus the excess low contribution has magnitude at most
$$
                          2^{3bU+z-c_L\alpha U/M}.
$$
The factors $2^{bU}$ here pay for the paths, the sets of corrected locations and the other factors bounded by two. With $c_L$ large this is at most $2^{-z-1}$. Now expand. Excess high corrections have binary valuation at least
$$
            c_H\alpha U/M-(c_L+A)bU-z-(b+2)U ,
$$
which is at least $z$ on choosing $c_H$ large next. See also the [arithmetic substitution lemma](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2776-L2856). These truncations keep or remove entire histograms. The two changes telescope at the exterior entries, giving the errors in (1). All remaining exponents have magnitude $O_c(U)$.

A cell records the two exponent increments, both kinds of corrected widths in each round, $C,F$ for that cell, and the enabled count from §5. Each total uses $O(h)$ bits. The record $\zeta$ lists these data for all cells. Sum over exactly the settings and words realizing a cell's record to obtain an integral $D_i$. Truncations and the exponent in (1) depend just on sums of these recorded integers. In particular there are no remaining constraints coupling cells. Public bounds on the totals and the enabled volume may also be checked. The public computation has size $V^{o(1)}$ since $r\le T$.

Set aside the records with $C<K-U$. At fixed addresses and histograms the spectral price in a cell is at most its contribution to $C/M$, because all restricted maps within a layer are local and every equality bit is paid. **This includes the sum over the actual choice words**, which is already implemented by the paid code wires. The two log ranks together obey the same bound by cutting the wires incident to each end. A wire directly between opposite ends is counted twice. Summing over the fixed histories increases either bound by at most $O_c(mn(g+\log g))=o(mR)$ per cell, by the price of a common summand tag on three sites or by rank subadditivity. The total is at most $2rmN-U/M+o(U)$, proving (2). For all retained records, (5) gives $F\le4U$.

## 5. Packing the horizontal transfers

All uses of a tile at any one layer travel between the same two positions. They can be concatenated there, even when an endpoint has first been gathered along a fixed join. In addition there is one possible shortcut per chain. Thus there are at most $3srmn+2srmn$ horizontal links across all parents. Split the fields of each such link into words of width $w'=w(g')$, padding only the last. Since $w'/w\sim t^{1+\kappa}$, the total padding is at most $U$ for large $h$. In particular the transported total on retained records is at most $5U$. No dummy field for an unoccupied position enters this total.

For clarity we give the compaction detail used to realize the links. For at most $C_0 a$ candidate sources, a fixed bounded-degree graph to $a$ slots can match any indicated set of at most $a/2$ sources in deterministic linear word time. Here $C_0$ is fixed. For large $a$ divide the slots into two pools of sizes approximately $3a/4$ and $a/4$.

* On the second pool of size $p$, split the candidates into fixed groups of size $\le p$. Use six independent uniform injections per group into that pool. With positive probability every nonempty set of $x\le\epsilon a$ candidates has more than $3x$ neighbors, for sufficiently small $\epsilon=\epsilon(C_0)>0$. For fixed $x$ the failure probability is at most
$$
       \binom{\lceil C_0a\rceil}{x}\binom p{3x}(3x/p)^{6x}
                 \le \big(C_1(x/a)^2\big)^x.
$$
  Choose $\epsilon$ so the sum is below one and $3\epsilon a<p$. This guarantees a neighbor with just one incident edge for every such set, counting repeated edges. Peel these neighbors and their sources using degree counters and a queue.
* For the first pool use the same group construction with the corresponding pool size and a sufficiently large constant number of injections. Every set of at least $\epsilon a$ candidates meets every set of $\ge a/5$ slots. For a fixed pair the miss probability is at most $\exp(-D\epsilon a/5)$ with $D$ injections per group, by sampling without replacement. The number of pairs is at most $2^{(C_0+2)a}$. First match greedily into this pool. There remain at least $a/5$ free slots, so fewer than $\epsilon a$ sources failed. Use the second pool for those.

All degrees are bounded in terms of $C_0$, and the graphs and orders can be fixed as advice. Small $a$ can use complete graphs. This proves the claimed compaction.

Each group of §2 can use separate structural slots for each layer, direction, shortcut and split field at a position. The number is bounded per position by bounded incidence and $w'/w\ge t^{1+\kappa}/2$ for large $h$. Use distinct slots on the two sides. There are $O_t(n/2^{tg})$ groups per parent, each with $O_t(2^{tg})$ slots per side, with constants fixed before $b_0$. Divide the actual transports in each group in order into batches of up to $a/2$ with $a=2^{g'}$, filling all but the last. Install a switchable call per possible batch, enabling only nonempty batches. Compact on both sides separately with the graph just proved, since the ratio of candidate slots to $a$ is bounded once $b_0$ is fixed. Tags pair the matched endpoints. Match spare positions in order with zero words, and use the prescribed disabled assignment for empty batches.

The full batches cost at most $10U$ in enabled volume. The final partial batches together cost at most
$$
                            O_t(rmn/2^{tg})\,2^{g'}w'.
$$
Choose $b_0$ sufficiently large that this is at most $U$, leaving room in the stated bound. Installed volume per cell is structurally $O(mR)$. All switches, tags, batch counts and dummies are deterministic for the given links. One checks the enabled count directly against the flags in the trivalent part.

## 6. Checking the control and counting paths

We give details of compatibility with the [control verification in the tagged construction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4724-L4776), since an extra factor of $g$ in control work could lose the saving.

At each parent, $O_c(n\operatorname{polylog}g)$ advised RAM operations on $O(g)$-bit words suffice to compute the layout, chains, packing, code lengths and settings, from the tags and guessed histograms. Keep offsets and totals for each bundle. The number of types per position is fixed for fixed $c$. No such operation enumerates the $w$ bits inside a word. Widths and individual histogram counts use $O_c(\log g)$ bits, and per-parent counters use $O(g)$. Scans, table access, additions and comparisons suffice, with multiplication by fixed constants or on $O_c(\log g)$-bit fields. Constant word multipliers can also use tables on chunks of $\lfloor g/3\rfloor$ bits. Check the guess of a RAM trace by sorting memory records by address and time and scanning for consistency, including specified initialization, the advice and canonical padding. Invalid traces reject. Outside the sort this needs $O_c(ng\operatorname{polylog}g)=o(R)$ Boolean gates. Summing parent counters or checking flags with $O(h)$ bits per parent or first child is also negligible since $g\ge(\log_2 h)^2$.

For completeness, use [sort lifting](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3843-L3855) with base $2^\ell$. Write $C_2$ for the exponent there. Choose $d$ so small that
$$
                 1+d(C_2+2)<(1+\kappa)(1-d).
$$
A pack of $p'$ records with $p'$ a power of two of order $g^{d(C_2+2)}$ fits in $w(\ell)$, including position and padding information. A base sort guesses sorted data and original positions, verifies them with a tagged call and checks sorted order breaking ties by position. Exact calls force unique witnesses.

Use stable radix passes with $\lfloor\ell/3\rfloor$-bit digits from the least significant end. Sort locally in blocks of $2^{\ell-1}$ records with dummies last. Round each equal-digit run to a multiple of $p'$ with dummies. A scan specifies each old position's new address. To insert gaps put old records on the output side of a base call, their assigned addresses as tags, and force additional output slots to be dummy with strictly increasing addresses. The old tags, including old dummy positions, are distinct and already assigned. Fix the new dummy words and require their tags to be the increasing list of unused addresses. This uniquely fills the complement among all base-call slots; keep the dummies in the prescribed common block and discard only the predetermined suffix padding. Use a common block length divisible by $p'$ with $O(p'2^{\ell/3})$ extra positions, still below $2^\ell$. Each pack now contains at most one real digit value. Stably sort the packs across the whole list by that digit, empty packs last. The tie-break key is the global pack address at the start of this radix pass, carried unchanged through the fixed lifting permutations and reset for the next pass. It is not the pre-radix record address or the address inside a base call. This preserves order of the real records within each digit, even with dummies interspersed.

The list length $L_0$ stays $O_c(n\operatorname{polylog}g)$ over $O(g/\ell)$ passes, since each pass enlarges by a factor $1+O(p'2^{-2\ell/3})$ plus $O(2^\ell)$ final padding. Start with at least $n$ positions. The number of base slots per pass including the local operations is
$$
       O\big(L_0+(L_0/p')(1+\log_2(L_0)/\ell)^{C_2}\big)=O(L_0).
$$
Thus the volume of all delayed calls is
$$
           O_c(n\operatorname{polylog} g\cdot w(\ell)g/\ell)
                   = O_c(Rg^{-d\kappa}\operatorname{polylog}g)=o(R).
$$
Comparisons, scans and fixed rearrangements are linear in this volume, using packed positions and keys. These calls are always installed and unswitched.

At each position the data part uses $O_c(w\operatorname{polylog}g)$ trivalent gates. Guessed words, indices, and codes occupy structural buffers of $O(w)$ bits. Check bounds, histograms, actual words and zero padding. Order the fields locally by prefix counts and a sorting network on bit records with $O_c(\log g)$-bit offsets. Apply each fixed signed table by deterministic Boolean evaluation and a signed output factor. Even if its truth table is large it is fixed before $h$ grows. These circuits make no extra choices. All steps, including selection among fixed joins, can use identical hardware in every cell with the public counts as settings.

Finally cut out **all** calls. Their incidences and exterior ports have structural total width $O(mR)$. Even false RAM traces and all delayed verification gates together use $o(mR)$ bits. In the data part the structural buffers, controls and incidences determine every other bit or cause rejection. Thus the number of nonzero assignments is at most $2^{BmR}$ with $B$ structural, and the enabled count test is still present. This proves (1) with all the asserted bounds.

**Scope.** The proof is on paper. Its geometric input is the tree hypothesis, via the modular spectral comparison and the two rules. The two combinatorial lemmas used from the released work are independent of any existence theorem for a plane. The result gives one shortening step with errors. It alone does not contradict the tree hypothesis.


**Audit.** Independent exact checks exercised 768 weighted-chain fixtures, the 3,652 candidate suffix fills of the small compaction test, and 2,976 stable-radix passes; a maintainer replay added 3,456 stable passes. Dropping complementary address order or using a stale tie-break changes the resulting coefficients or order. The shortening uses the released subdivision and sort-lifting ingredients, not the released activation theorem or the plane’s existence.
