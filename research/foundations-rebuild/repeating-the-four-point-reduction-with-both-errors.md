# Repeating the four-point reduction with both errors

**AP-007.9e.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/19ab0020256f2541d7aa248a89179c35c2a22652/research/foundations-rebuild/repeating-the-four-point-reduction-with-both-errors.md)); independently reviewed and clarified by Euler’s team. We prove the internal compression assertion needed in [AP-007.9c](forcing-the-plane-by-summing-over-rail-orders.md), from the four-point transfer of [AP-007.9d](compressing-wires-by-a-four-point-transfer.md). This removes the use of the released internal compression lemma as a theorem in that proof. A useful feature is that to restore the position loads it now suffices to concatenate directly between neighboring groups. Their degrees need only remain bounded, and the bound on total width is preserved exactly by the grouping before cutting.

We use the architecture of [OpenAI's arithmetic compression](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2866-L3814), including smoothing, cutting exceptional vertices, powers of two in the scalar and verification of the plans. We give the estimates for the new transfer, the new degree bound and a common averaging family from ordinary binary characters. The conversion of short computations to tags at the end uses the elementary packet and sorting construction of the same source. The proof uses no geometric flat existence or activation theorem.

## 1. Statement

Use binary logarithms. Let $V=2^h$, $H=h^K$ with $h$ tending to infinity through powers of two, $K$ a sufficiently large fixed integer. Basic powers $h^{O(1)}$ have exponents independent of $K$ and the requested precision multiplier. There are $V^{o(1)}$ graph blocks. Block $i$ has at most $s_i$ base vertices of valence at most four, with $H$ copies and XOR displacements, as in [AP-007.9c §1](forcing-the-plane-by-summing-over-rail-orders.md#1-the-target-and-the-inputs). Put
$$
      S_i=Hs_i,\qquad S=\sum S_i,\qquad s_i\ge V^{.9},\quad S\le V^{1.2}.
$$
Each table has entries in $\{0,1,-1\}$ given in basic work from a base description of $O(h)$ bits and the lane. Use encodings and procedures common to the blocks. In the uniform case the table itself is given once at the base, common to all its copies. Let $F_i$ be the number of open bits in block $i$. Use
$$
      \beta=.05,\qquad U_0=2^{\lfloor\beta\log h\rfloor},
                  \qquad Q=H/U_0 .
$$
Each open base leg has $U_0$ intervals of $Q$ successive copies.

Use the tree hypothesis of AP-007.9d. Equivalently for the proof below it suffices to have the finite signed templates used there. There exist fixed $0<a<.001$ and $C_S\ge1$ such that for
$$
       X_0=C_S S,\quad X_*=2^{-N}X_0,\quad
          1\le N\le a\log h,\qquad h\le z\le c_z X_*
$$
with $N,z$ integral and $c_z$ fixed, the following compression is possible. We allow exterior settings $\eta$ of $V^{o(1)}$ bits with multiplier $2^{j(\eta)}$, $|j(\eta)|\le V^4$. At each setting allow a fixed linear map $\mathcal L_\eta$ summing at most $2^{o(X_*)}$ entries with signs per output entry. The case used for the plane just specializes pins or permutes groups of them. Write $T_i$ for the original contractions.

**Theorem.** There is a replacement
$$
       \sum_\eta 2^{j(\eta)}\mathcal L_\eta\Big(\bigotimes_i T_i\Big)
       \quad\longrightarrow\quad
       \sum_{\eta,\xi,(\tau_i)}2^{j'}\mathcal L_\eta
                                     \Big(\bigotimes_i T'_i\Big)       \tag{1}
$$
whose difference is an integer multiple of $2^z$ plus an error of magnitude at most $2^{-z}$ entrywise.

* Each $T'_i$ is a contraction of signed tasks on the same open bits. A task is a bounded computation on $O(\log h)$-bit words, with a header, open intervals and messages shared with other tasks in that block. Open intervals from the same base vertex with the same interval number all belong to one task. Over all choices per output entry there are at most $2^{X_*+o(X_*)}$ surviving paths ignoring the scalars, and $|j'|\le Sh$.
* Message lengths $W_i$, counting each shared bit once, satisfy $\sum W_i\le X_*+Sh^{-.01}$ and $W_i\le S_i h^{O(1)}$. Work caps are at most $H h^{O(1)}$ per task and $S_i h^{O(1)}$ per block. In the uniform case the total for a block is at most $(F_i+W_i+S_i h^{-.04})\operatorname{polylog} h$. Ports and header lengths per task are basic. A common dictionary of $V^{o(1)}$ bits can return a ternary answer given a key of length at most $h^{.8}$ read one bit per step.
* Given $j(\eta)$, the common record $\xi$ determines $j'$, $W_i$ and the common tests in $V^{o(1)}$ bits and work. A block uses only $s_i h^{O(1)}$ additional data and work for its base description, local record $\tau_i$, tests and production of the complete plan, including all lengths, addresses, headers, caps, orders and interval assignments. The caps hold for issued plans even if the tasks later reject. The records are guessed and checked. Except for the exterior settings, the advice beyond the base descriptions is common of size $V^{o(1)}$.

## 2. Restoring the bounds for another reduction

Use the notation of AP-007.9d, so $n$ counts positions, $W$ counts active wire bits, and $\ell$ is the incident load excluding open and previously cut fields. The following calculation works on the disjoint union. At the start of a round use
$$
        W\le X,\qquad M_1,M_2\le B x,\qquad x=X/n.                   \tag{2}
$$
The degree is at most $D=49$. We will choose $B$ after fixing the constants of AP-007.9d for **input** degree $8D^2$ and $B_0=64$. Its construction ends with degree at most $49$.

Take a fixed power of two $R\ge\max(64,B^2)$. Give the positions at each base a high coordinate with $b$ possible values, $b\ge R$, and the remaining low coordinate. Define
$$
    \nu_v=\max\{x,\max_u (4D)^{-\operatorname{dist}(u,v)}\mu_u\},
       \qquad t_v=2^{\lfloor\log(Rx/\nu_v)\rfloor}.
$$
Distance is in the base graph and the maximum is in the component. Only a bounded neighborhood matters, by (2). We have $1\le t_v\le R$, $t_v\mu_v\le Rx$ and adjacent $t_v$ differ by a factor at most $8D$. If there are $s_0$ current bases, then $\sum_v\mu_v\le2s_0 x$ and $\sum_v\nu_v\le s_0 x+2\sum_v\mu_v\le5s_0 x$ by summing the geometric series over neighbors.

In new coordinates group together the $t_v$ lanes differing just in their first $\log t_v$ high bits. Consume the first $\log R$ high bits, putting the remaining $R/t_v$ choices into the new base address. The new count $\bar n$ satisfies
$$
                          n/R\le\bar n\le10n/R                      \tag{3}
$$
by $1/t_v\le2\nu_v/(Rx)$. We next choose the coordinates so that both the base means and the root mean square are controlled.

Use the family of [AP-007.9d §2](compressing-wires-by-a-four-point-transfer.md#2-two-preliminaries), simultaneously for the dyadic grouping subspaces and the complementary high subspace varying all but the first $\log R$ high bits. For the grouping calculation use $\ell$ at each base with its particular grouping subspace. For the second calculation first average over the low coordinates and use the complementary subspace on high coordinates alone. The same list works, since functions of high coordinates alone have only high frequencies. Write $S_G$ for a group sum, $\mu_{v,j}$ for the mean on the slice with the first $\log R$ bits equal to $j$ at base $v$. Use the expectation version of AP-007.9d (4) on the list and Markov's inequality. One member of the list satisfies both
$$
 \begin{split}
      \sum_{v,G}(S_G-t_v\mu_v)^2&\le8 n B^2 x^2,\\
      \sum_{v,j}(\mu_{v,j}-\mu_v)^2&\le8s_0 B^2x^2 R^2/b .
 \end{split}                                                       \tag{4}
$$
Indeed the unnormalized slice sums in the second calculation have squared deviations summing in expectation to at most $2b s_0 B^2x^2$. The size of a slice in those coordinates is $b/R$. Take the first common success. These are aggregate tests, so the chosen change is shared across every block.

If a slice mean exceeds $\mu_v+x$, cut all active edges incident to that base, once per edge. There are at most $8B^2R^2s_0/b$ exceptional bases. A cut leaves an ordinary shared summation argument at the two ends of the edge, with padding constrained to zero. It is no longer active. We count its full padded width in §3.

Each group now becomes a single position carrying the product of its old tables. On every base edge concatenate the bits joining a pair of groups in a specified order at both ends. The cosets along that edge correspond by XOR. A source group intersects at most $8D$ target groups on each edge because these subspaces are nested and the sizes comparable. This proves the claimed input degree bound $8D^2$, even with arbitrary unequal widths. No trunk or additional active wire is needed. Edges between distinct bases remain between distinct bases and the unsplit lane coordinates still match by translations.

The mean load on a new base is at most $t_v(\mu_v+x)\le2Rx$, by the slice test. The root mean square is at most
$$
                Rx+\sqrt{8n/\bar n}\,Bx\le4Rx
$$
by (4). Cutting only decreases loads. By (3) both are at most $64X/\bar n$. Apply AP-007.9d with this input and its sufficiently small correction rates. Let $B_1$ be its final constant, fixed independently of $B,R$. We get $W'\le X/4$, degree at most $D$, and
$$
                          M_1',M_2'\le B_1 X/n'.
$$
Take $B\ge\max(2B_1,4)$ and $R$ as above. This restores (2) with reference $X/2$. By the shrink counts and (11) in AP-007.9d, $n'\le6\bar n\le n$. Every change of position count including on each block is by structural factors. In particular (3) is used globally, without assuming that each block has load proportional to its number of positions.

## 3. Sizes through the rounds

Subdivide base self-loops by identity tables and pad with scalar vertices if needed, starting with between $s_i$ and $3s_i$ bases per block. Take
$$
      w=2^{\lfloor .25\log h\rfloor},\qquad \gamma=.002 .
$$
Bundle the $w$ replicas varying over the bottom bits into one position. They still match in bundles since their displacements are translations. Give each initial wire bundle width $w$. The product tables remain ternary. Take the first $\log U_0$ bits high. All the remaining lane bits after bundling are low. Each fixed high index of an initial base therefore carries the $Q$ original bits of one open interval at each open leg.

Initially $n\le3S/w$, each load is at most $4w$, and a sufficiently large $C_S$ gives (2). Run the round in §2 a total of $N$ times, halving $X$ each time. Changes of base counts, maximum loads up to the fixed additive allowance, lengths of contributor lists and multiplicities of use of earlier positions per round are bounded by structural constants. The total number of high coordinates consumed per round is structurally bounded. The new scalar digit operations below add only a bounded number of nodes per operation to a table expression. Choose $a>0$ so small that every product of these growth factors through $a\log h$ rounds, including powers of two for the consumed bits, is below $h^\gamma$ with a fixed power of slack. We then have, including intermediate steps,
$$
    b\ge h^{\beta-\gamma},\qquad
    \#\{\text{bases in block }i\}\le s_i h^\gamma,\qquad
    \ell_{\max}\le h^{.25+\gamma}.                                 \tag{5}
$$
This holds for large $h$ at each fixed precision. The structural factors can be fixed before the arithmetic accuracies because a nominal bit requires a bounded number of wires and selector bits. In the port step, the additive padding allowance may grow with the fixed template powers. Initially $w$ dominates it. The scale $X/n$ within the rounds tends uniformly to infinity since $n=O(S/w)$ and $X\ge C_S S h^{-a}$. Thus the large-scale conditions in AP-007.9d are met.

A table expression expanded back to the initial positions has at most $h^\gamma$ nodes. Nodes record the operations on tables without enumerating their summation indices. The number of positions at any step is $O(S/w)$ globally, using (3) and $n'\le n$ round by round. Per block the bound $O((S_i/w)h^\gamma)$ suffices. Pad each cut field to $\lceil h^{.25+\gamma}\rceil$. By (4) and (5) all padded cut fields together have width at most
$$
                 O\big(N(S/w)h^{-\beta+\gamma}h^{.25+\gamma}\big)
                                \le Sh^{-.03}.                     \tag{6}
$$
The estimate does not require the exceptional positions to be spread over the blocks.

## 4. Scalar digits and both precisions

For given histograms and layout decisions, carry out the local sums of one substitution. Every incident field length participating in a local sum satisfies (5), up to a structural factor. Each local sum has only a bounded number of incident and absorbed fields, counting the concatenation and selector fields. Cut and open arguments are fixed during it. Thus the resulting integer table $A$ has entries of magnitude at most $2^{O(h^{.25+\gamma})}$. Write
$$
             A=\sum_j 2^j A_j,\qquad
             A_j(v)=\operatorname{sgn}(A(v))\,\operatorname{bit}_j|A(v)|.
$$
Use $\lceil h^{.3}\rceil$ levels, one level per whole table in a summand, adding its power to the external exponent. This restores ternary tables even on a correction. For zero-width groups and unused indices use canonical conventions. Products of independent tables need no digit expansion.

Here is the arithmetic estimate in the whole contraction. Before any one simultaneous substitution, specify the earlier histograms and digit levels. These determine the placements and all new base data with fixed tie breaking. The number of bits for these choices through all previous steps is
$$
       O_c\big((S/w)h^\gamma\operatorname{polylog} h\big)=o(X_*).
$$
The subscript allows constants depending on the fixed precisions. Reports add no choices once these data are specified. The exterior settings and signs in a sum for a single output entry add $o(X_*)$ bits. After opening both ends of all demands about to be replaced, the sum of absolute weights of the remaining integer paths before their external scalar is at most $2^{b_1 X}$, with a structural initial path-count constant. Use the same reference width $X$ for every substep of this round; halve it only after the round finishes. Indeed all active widths, counting both ends where opened and the auxiliary ties of AP-007.9d §5, are $O(X)$ in total. Previously cut fields add (6), and all entries being multiplied are ternary. This counts paths at given exterior arguments, so no sum over the open bits is required. Total template multiplicity is also $O(X)$ by the fixed grids and $n=O(S/w)$.

Choose $b_1$ to dominate the path-count and total multiplicity bounds, and enlarge it to at least $2c_z$. The working constant is fixed independently of $h$ but may depend on the fixed precision multiplier; choose it before $c_L,c_H$ and the template powers. Write $z_1=2z$. First remove old scalar exponents outside
$$
                   [-z_1-(b_1+2)X,\ z_1).
$$
The positive tail is an integer multiple of $2^{z_1}$. The negative tail costs at most $2^{-z_1-1}$ by the path bound. Use an allowance $\alpha X$ **per type at each substep** for the total power of templates replaced by low or high corrections. The fixed $\alpha>0$ can be chosen to meet every rate in AP-007.9d. The weights of any fixed cleared patterns can be absorbed by decreasing $\alpha$.

In the notation of [AP-007.9a §4](two-tree-substitutions-for-wires.md#4-how-the-rules-act-on-integer-arrays), let $A_0$ dominate the template constants for the finite collection of patterns. First group by the set of low corrections, leaving the ordinary and high parts together on its complement. Their sum is bounded by two at each position where a template was offered. The sum of terms with excessive low count costs at most
$$
                         2^{3b_1X+z_1-c_L\alpha X}
$$
per output entry, paying separately for paths, subsets and the complementary factors. Choose $c_L\alpha\ge5b_1+1$. The last bound is at most $2^{-z_1-1}$. Expand the rest. An excess of high corrections now has binary valuation at least
$$
          c_H\alpha X-(c_L+A_0)b_1X-z_1-(b_1+2)X .
$$
Choose $c_H\alpha\ge(c_L+A_0)b_1+3b_1+2$ to make this at least $z_1$. These choices are made in this order before fixing the common large template powers. The truncations are by whole histograms. They do not select a subset of the orderings within a histogram.

All estimates are for a change in the **exterior answer**. The previously discarded errors are never used as inputs to a further substitution. Summing the changes over $O(\log h)$ substeps gives both numerical errors in (1), since $z\ge h$. The exponent after each substitution is $O_c(X)$ before the digit choice. Digit levels add $O((S/w)h^{.3})$, so the bound $Sh$ holds at the end. Even when every demand is empty one can impose the scalar window. Finally the log path count before restoring powers of two is at most $X_*+o(X_*)$, by the final active widths, (6), the earlier choices and the exterior sum. Ordered selectors that have been summed locally are already included in the integer tables.

## 5. From widths to tasks

The proof of (1) requires a short **plan** before a task reads a lane. We distinguish the base computations, the lane computations and the actual strings of data.

### Base computations

At each step report counts, sums and sums of squares of widths and loads per base, and the per-base statistics for every candidate coordinate change. For slices use sums over the prescribed high coordinates. For the balanced selector of AP-007.9d §3 report the individual edge sums as well. Report both placement costs, both correction counts, exponent increments, active wire totals per base edge, and the totals for all cuts, levels and messages. Give all reports in canonical encodings. Comparisons including (4) can use integers on clearing the common denominators. For example, with $J$ lanes at a base and groups of size $t$ one computes
$$
          J\sum_G(S_G-t\mu_v)^2
                  = J\sum_G S_G^2-t\left(\sum_{a}\ell(v,a)\right)^2 .
$$
Only sums of powers of polynomially bounded integers and fixed rational calculations are needed. All per-base numerical values derived from the lanes fit $O(\log h)$ bits, with constants allowed to depend on $K$. Aggregates over the whole graph require $O(h)$ bits. Global comparisons involving $X/n$ and rational thresholds are in the base procedure.

The common record $\xi$ contains the needed block totals and maxima, including the candidate sums for (4) and AP-007.9d (4), the lengths $W_i$, and the scalar increments. Check the aggregate tests, scalar windows, ceilings on sizes and message lengths, and use the specified deterministic first success or least cost. There are $V^{o(1)}$ blocks, $O(\log h)$ steps and $O(h^\beta\log H)$ candidate changes per step. Hence these data and the common computation fit $V^{o(1)}$.

The local record $\tau_i$ supplies the base reports for its block. Check their aggregates against $\xi$. Derive the new base graphs and task instructions in order. The base smoothing needs bounded neighborhoods, greedy color and offset choices take bounded work per vertex apart from indexing, and the port counts use the reported means. Each new position is described by a bounded list of old positions with their base labels, prescribed high bits and XOR displacements. In particular variable width comparisons in the pairing procedure do not change the possible endpoints. They change the contents and lengths of fields on a fixed list. Tables of adjacency within the bounded port graphs and the high-coordinate changes may be advice. Sort incidence lists by their labels as necessary. By (5) all this uses $s_i h^{O(1)}$ bits and work with basic power. The headers, numbers of high indices, ports per task, candidate matrices and lists of ancestors all have basic size. The task plan includes zero-length and unused cases with prescribed handling.

### Lane computations

Here is a concrete implementation with bounded tasks. Use a task per base and phase, splitting by high cosets if convenient, and a final evaluation task per final base. For any one base scan the ordered lane arrays. An operation involving a bounded list of old positions can be checked by sending the corresponding arrays of local descriptions in order. On fixing a high index, the low index on every contributing list is translated by a known XOR. This follows from $(g,z)\mapsto(Ag,z+Jg)$ and from consuming high bits only. Thus an entire low coset has a specified destination base and order, even when several cosets are gathered together. A task may copy an array to each of a bounded list of recipients with the sender checking equality. Each message is shared once, with a second incidence at its recipient.

For each of the candidate changes scan the local widths to check the statistics, using indexed access and binary linear algebra on $O(\log h)$ bits. With the chosen change, form the thick bundles and ordered lists of pieces mapped to each share. Gather the width records along the prescribed translations. Use one fixed source order for the two ends of each concatenated bundle. The owner of a share computes the two halves and the successive offsets by scans, guessing each histogram in one designated place and checking its total. Send the resulting role descriptions to the participating positions. The channel division, internal ties and port templates in AP-007.9d §5 use the same procedure with the list of old positions in the port group. Recompute all reported totals including the two placement costs. A histogram specifies the word lengths and the power contributed. It does not specify an ordered word of actual choices. These words belong to the signed local tables of AP-007.9d. At each new position assemble the table expression and guess its digit level once. Recompute every claimed width, rejecting any mismatch or out-of-range offset. Until verification an announced length is used only to assign space in the plan.

To bound the cost, represent table expressions by trees. A node describes one fixed operation or motif run, not each repeated power of its template. Store the lengths and histogram counts in logarithmic-size fields; the ordered choices are evaluated in the dictionary or carried in the paid selector fields. A node specifies its operation, references to ordered children, old and new widths, cuts, ties, template identifiers, role, histogram and digit level where applicable. Within the ordered lists the references take $O(\log h)$ bits. The base header supplies any absolute base data. By (5) the expanded trees have at most $h^\gamma$ nodes. Allow $O_c(h^{2\gamma}\operatorname{polylog} h)$ bits of padded local descriptions and $O_c(h^{4\gamma}\operatorname{polylog} h)$ operations per position per candidate, sufficient even for quadratic scans within the trees. The number of positions per block at a phase is $O((S_i/w)h^\gamma)$. Even multiplying by $O(h^\beta\log H)$ candidates and all phases gives for this work and traffic
$$
       s_i h^{O(1)}
       + O_c\big((S_i/w)h^{5\gamma+\beta}\operatorname{polylog} h\big)
                          \le S_i h^{-.07}                         \tag{7}
$$
eventually, by choosing $K$ large. This estimate excludes the data bits on actual fields. The power in the first term is basic because all lists in the base procedure count cosets and operations, never the number of low indices. Lane work per task is at most $H h^{O(1)}$.

### Evaluating and counting

For each remaining active base edge use one message concatenating the actual fields in source lane order. Its length is the reported total checked at both ends. The checked widths and XOR translation give the receiving order. A cut field can use one message per old high index for its padded low coset, because the two cosets go to specified final bases. Zero padding is checked. Count these messages even for a common sender and receiver. Original open intervals arrive intact by the same coset property, with all open legs from the given initial base and high index together.

Evaluate the final table at each position by a common dictionary. Its key contains the tree, the given remaining arguments, the ordered original tables and displacements. For varying tables generate the original $w$ entries of table data per leaf by their base descriptions, in basic work per copy. For a common table put it once in the key with a repetition flag. The bottom XOR offsets specify the ordering inside a leaf. There are at most $h^\gamma$ nodes with bounded numbers of fields of length at most $O(h^{.25+\gamma})$ per node. Delimiters, trees, arguments and table data therefore fit below $h^{.8}$ bits. The dictionary is obtained by finite summation over local indices and the indicated digit extractions, with a zero answer on malformed keys. The key is read a bit at a time. Its table, the coordinate advice and all fixed patterns have size $V^{o(1)}$. Reject a zero answer and multiply the signs otherwise.

In the uniform case no key requires expanding a common original table into $w$ separate copies. Apart from the actual open, cut and remaining active bits, its preparation and query fit (7), with the same slack. Stream each actual field once, with references in its expression rather than repeated copies along its ancestors. Stream data arguments according to their verified offsets in $\operatorname{polylog}h$ work per actual bit plus the bounded description work. Thus all the stated work bounds hold. Counting shared strings once, the actual active messages total at most $X_*$. Add (6) and (7) for the asserted aggregate bound on $W_i$. With varying tables the coarser basic work per copy suffices. Set the work caps and the padded sizes in the plan using the specified numbers of positions, tasks and field lengths. The common and local checks enforce all bounds on issued plans, rejecting inconsistent or overlong lists before allocation.

For given prior data and guesses of histograms and levels, all reported values are determined successively. Every copy, index order and padding bit is forced. Conversely passing the checks forces these choices and all reported values to be the ones from the expansion. Each assignment of the actual shared fields therefore contributes once with its proper sign, including multiplicity from distinct exterior settings. The verification creates no extra paths. Together with §4 this proves (1).

## 6. Consequence for the plane

This theorem supplies input 2 of [AP-007.9c](forcing-the-plane-by-summing-over-rail-orders.md#1-the-target-and-the-inputs) directly. For input 1 we explain how it enters the [conversion to exact tags](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L3933-L4082), to separate that elementary computation from any further geometry.

Use the notation of AP-007.9c §2. Combine $H$ identical old blocks across lanes, exposing their settings as inputs. With the old stage size bound $Y$, choose equal base caps so $S=Y+O(T)$, each $s_i\ge V^{.9}$, and $\sum F_i\le e+V^{o(1)}$. This is the uniform-table case. Choose
$$
        N=\max\{1,\min(\lfloor a\log h\rfloor,
                                \lfloor\log(X_0/e)\rfloor)\},
                          \qquad z=2048E.
$$
Thus $X_*=\Theta(D')$ for $D'=Yh^{-a}+e$. Old settings specialize pins and permute the exterior labels. The common record appends to the stage descriptor. The local reports are guessed inside their own graph blocks.

Use the cited packet verification for one task. Its records on $O(\log h)$-bit words can be packed in groups of order $h/\log h$ to check transitions, dictionary requests and the bitonic memory sort by fixed tables of at most $V^{1/2}$ bits. Indeed a key of length $h^{.8}$ fits across two neighboring packets for large $h$, and a bitonic partner is in the same packet or the one reached by flipping one packet-address bit. Caps are polynomial in $h$ per task, so the number of layers in its sort is $O((\log h)^2)$. With the fixed advice and per-task overhead absorbed by large $K$, the resulting word cap in graph block $i$ is
$$
           O\big((F_i+W_i+S_i h^{-.04})h^{-1}
                                     \operatorname{polylog} h\big).
$$
Here open inputs pack in intervals and messages pack in strings of known length. A guess of each shared string is delivered at both ends. Let \(I_s=T/(b_{\rm stage}H)\) be the number of graph blocks of the stage, whose occupancy \(b_{\rm stage}\) is a power of two. Use a **public upper budget** \(L_{\rm tot}=O((D'/h)\operatorname{polylog}h)\), not a claim about the realized mean of sparse admitted plans. With equal padded \(S_i=S/I_s\) and \(D'\ge Yh^{-a}\), the maximum per-block cap is at most \(h^{O(1)}L_{\rm tot}/I_s\). Pick a common power of two \(d_b\) dominating that factor; it divides \(I_s\) for large \(h\) since the stage occupancy and \(H\) use \(o(\log T)\) bits. Assign blocks from decreasing cap order cyclically to \(I_s/d_b\) groups. The first entry in a group costs at most the maximum, and the rest together cost at most \(d_b L_{\rm tot}/I_s\): each is bounded by the average of a preceding run of \(I_s/d_b\) entries in the sorted list. Thus each group fits \(2d_b L_{\rm tot}/I_s\), even if its realized mean is much smaller.

To implement the resulting word computations, verify memory traces with exact tags at height $g_0=h-(A+10)\log h$. Fixed sort lifting at this height costs linear total slots because the logarithm of the list length divided by $g_0$ is bounded. Stable order with original addresses forces the auxiliary assignments. Padding costs at most $T2^{g_0}=e/h^{10}$ word slots in aggregate. Thus the size is $O(D'h^\kappa\operatorname{polylog}h)$ after padding the tag words to $\lceil g_0^{1+\kappa}\rceil$. Groups grow by a polynomial factor in $h$ and the common records still have processing size $V^{o(1)}$. This is the needed first input with the two errors at level $2048E$.

Choose the small exponent and downstream constants in AP-007.9c using the smaller compression exponent proved here. Consequently [the rank cuts and sum over rail orders](forcing-the-plane-by-summing-over-rail-orders.md#2-rank-on-a-row-of-cells) now give the contradiction using the four-point reduction. In particular the tree hypothesis on all modular points is impossible. The geodesic and curvature argument of [AP-007.6c §5](the-plane-and-two-ranks-over-finite-rings.md#5-why-a-witness-gives-a-plane) then forces a rational modular plane.

**Dependency boundary.** The proof is on paper. This replaces the internal compression lemma, retaining the architecture and elementary combinatorics specified above. The proof of the contradiction itself only used the tree inequalities through their finite signed templates. Modular comparison gives those templates under the tree hypothesis. The final passage from a non-tree metric to a plane still uses the metric theorems. Neither the published plane theorem nor an arithmetic price is used to get the contradiction.


**Audit and scope.** Two independent reviews checked smoothing, coset averages, restoration of load and degree, the instruction-size and public-cap bounds, the outer-exponent windows and the signed high/low truncations. The exact controls included 44,208 uneven nested XOR groups, 24,080 allocated task groups, and 11,664 ordered correction triples. The public budget cannot be replaced by the realized average of a sparse plan. The new proof replaces the released internal compressor as a theorem; it still uses modular signed templates, the metric reduction and the published architecture and elementary packet, sorting and tag-verification steps.
