# AP-007.34n: sharp common-name tape in the exact held-word architecture

The [signed half transfer](sparse-half-signed-sharp-transfer.md) attains the true leading copied gap on the complete one-name actor, and the [whole-array price calculation](sparse-half-actual-copied-price-gap.md) gives the same order of price gap for the original prefix-valid all-name actor. There is a significant distinction between those assertions. On the original actor, any exact transfer implemented **block by block in the literal endpoint words**, using only paid shared labels to communicate across spatial cuts, needs an additional diverging name tape. In that architecture its leading amount is computable and is sufficient. It is not a lower bound on the net geometric price or on unrestricted transformations mixing word blocks.

## Fixed architecture and actual fibres

Use the original per-register position permutations \(\pi_z\), actual retained triples \((u,v,z)\) with \(v=\pi_z u\), and the actual optional full paired words at every origin copy. The positive reading is full and common, so that both original words are physically available at \(O+K\) and \(X+K\). Use square Walsh pivots with the same score on both cast choices, and the original sparse half source and target counts \(N=4c,a_i=k_i=N/2\), with total pairs \(\rho=2c,\alpha=\sum_i a_i\). Put
\[
 f_i(u,v)=|\{z\text{ actually retained}:v=\pi_z u\}|,\qquad
 f_i^*=\max_{u,v} f_i(u,v).
\]
No duplicated or new name is allowed.

By a **held-word transfer** here we mean an exact coefficient map respecting each literal endpoint word block, up to the declared whole-slot permutations. In particular, if every upper slot has the same specified word \(u_i\) and every lower slot has the same specified \(v_i\) in register \(i\), that block of the target is produced from that same block of the source. It may use sums, signed linear maps and conditional routing inside a block. Across a cut the only additional resource is finite shared labels or their taps, charged by the old width rule; all operations apart from these are local to the two sides. An auxiliary branch shared across sides counts as a label. The claim is about the **gross added communication cost** of such a map, before any independent message refund. It is not a restriction assumed in the whole-array price axioms.

The true full-read prefix test gives
\[
 c_q\gamma_n n^{(q-1)/2}\ \le\ f_i^*\ \le\ 2^{a_n}
\]
on a fixed \(q\)-letter register for large \(n\), with the original \(a_n=O(\log n)\) and retained fraction \(\gamma_n\to1\). For the upper bound, two retained names in the same tested prefix bin cannot both send the fixed literal \(u\) to \(v\); the whole observed word is available at the tested positive site. For the lower bound the actual table has \(\gamma_nD^2\) retained triples, but every admissible pair lies within one literal full-letter type. If the class sizes are \(D_\tau\), at most \(\sum_\tau D_\tau^2\le D\max D_\tau\) pairs can carry names. The maximal multinomial class size is \(O_q(D\,n^{-(q-1)/2})\). Pigeonholing actual retained triples gives the stated bound. In particular it uses an actual high-fibre pair, not a constant word that could have failed the prefix tests.

## Sharp leading gross tape

Fix for each register an actual maximizing word pair \(u_i,v_i\), and hold all upper words equal to \(u_i\) and all lower words equal to \(v_i\). Whole-slot permutations do not change this block. For every hyperplane cut that separates two literal origin copies in \(O+K\), the source block's cut flattening rank is at most
\[
 C_N\prod_i(f_i^*)^c ,
\]
where \(C_N\) accounts for just its finite row, cast and roster possibilities and is independent of word length \(n\). This follows even by bounding rank by the number of source terms in the frozen block. The independent retained names in its old matched pairs are all counted here; they cannot be silently counted again as a new name resource. The target block has cut rank at least
\[
 \prod_i(f_i^*)^{a_i}.
\]
Indeed project to one actual target profile, fix its row bits to zero and fix any other unneeded cast tags. Every literal target paired name remains free in its actual fibre and is read on both sides of the cut as a diagonal label. Thus those name choices give that many independent rank-one diagonal components. On cuts also splitting the upper and lower hubs there is a stronger exact count for both arrays: the rank is actual roster size times \(2^{2T-\beta}\prod_i(f_i^*)^{\beta_i}\) for the corresponding pair counts \(\beta_i\), by the Bell row and signed Walsh copy factors. The crude bounds above avoid needing the hubs to be on different sides.

All cut-local linear transformations, including signed sums and changes of basis, are rank nonincreasing on that fixed block. A new shared alphabet of \(d\) values crossing the cut can multiply rank by at most \(d\). Thus each cut splitting \(O+K\) must receive total new log-alphabet at least \(\sum_i(a_i-c)\log f_i^*-\log C_N\). When a label already present on a support \(A\) is tapped to \(A\cup B\), it contributes a new rank resource only at cuts that split \(A\cup B\) but not \(A\); if the cut already splits \(A\), each side can perform its local decode. The same holds for a new common label created with no prior split.

Use the [AP-007.24r cut normalization](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/an-entropy-formula-for-finite-copies.md#L18-L43): the mass of cuts splitting a finite support is its mean width, since its directional split interval has length \(\max u\cdot x-\min u\cdot x\). Integrating the new-cut indicator of a tap gives exactly \(W(A\cup B)-W(A)\), its standard charged width. The mass splitting \(O+K\) is \(w\). Hence the gross added-wire charge of any such held-word transfer is at least
\[
 w\sum_i(a_i-c)\log f_i^*-w\log C_N .
\]
This derivation does not assume the cuts separate the large hubs. Free signs and ordinary local scalar gains have no effect on the rank lower bound.

To attain the leading bound on the very same old actor, use the signed transfer's actual profile/path, permutation/phase tape and once-only row contraction. Add one shared **vector of ordered name ranks** at all origin replicas, with one rank \(1,\ldots,f_i^*\) for each actual new pair in register \(i\), listed in physical routed order. The old names for old pairs are left unchanged. Tap the rank vector to \(X+K\) at the ordinary horizontal increment \(a=s/\sqrt n\). At each such replica both words of the new pair are the original observed full words. Given their actual \(u,v\) and supplied rank, read the corresponding actual retained \(z\) in a fixed order of the old name alphabet, and reject nonexistent ranks by a \(0/1\) restriction. All replicas consequently read the same old name, preserving its actual labels and original score. For any one original target term the rank vector is uniquely determined by the actual names; it is not an extra coefficient multiplicity. There is no name tape to the lower hub.

That copied name resource costs
\[
 (w+a)\sum_i(a_i-c)\log f_i^*.
\]
The remaining signed controls and any old message are bounded in size for fixed \(N\) and independent of \(n\); even their gross costs are \(O_{N,h,b,K}(1)\). Because \(a\log f_i^*=o_n(1)\), the optimal leading gross wire cost in this architecture is \(w\sum_i(a_i-c)\log f_i^*+O_{N,h,b,K}(1)\). In the symmetric half it is of order \(wN\log n\) in the word-first order, in contrast to the actual \(O(N)\) whole-array price gap. The witness is a paid fallback, not an optimal net-cost transfer.

The precise obstruction is therefore to taking the sharp one-name table and adding only its fixed-slot controls while preserving every literal word block. A way to hit the unchanged all-name price rate would need a different mechanism, such as a genuinely joint reblocking or a verified refundable name resource; this result does not rule those out. No arbitrary differing-read, zero-width or general determinant claim is made. Independent cut-rank and actual-name routing audits; no Lean compilation.

A separate [deterministic endpoint quotient test](all-name-deterministic-word-lumping.md) allows a genuine word change in a single-pair sector. It repairs a tiny original low-retention menu with no new tape, but at high retention the exact allocation criterion still forces a growing shared fibre. It does not cover coherent signed word mixing.

The [separate nested refund](all-name-nested-word-refund.md) is a positive construction outside this model: the raw lower word depends on the literal name and the independent word message, and the controlled lower word map is erased during routing. It attains the true leading geometric price gap without the held-word name debit on the original common-full-read square actor. The gross lower above remains valid inside its own architecture.
