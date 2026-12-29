# AP-007.34n: a signed transfer attains the sparse half's unavoidable copied debit

On the original unchanged **complete single-class one-name** square Walsh half fixture, the [absolute price computation](sparse-half-actual-copied-price-gap.md) gives a net gap of \((wN/2)\log2+o(N)\) at the AP-007.11g copy body. A new exact signed table realizes a transfer with that leading debit, rather than buying a full extra profile tape. This is an attainment statement for that literal one-name/common-read actor. The corresponding sharp physical conversion on the untrimmed all-name actor is **not** asserted.

## Original slots and one retained phase convention

Take \(N=4c\), two registers, \(a_i=k_i=2c\), the actual sparse roster \(\mathcal B\) and its uniform \(I\) and product \(K_1,K_2\) marginals. Write \(P^*\) for the actual source with the original extra lower slots, \(T^*\) for the original full exact-half trial, both in the earlier complete single-class one-name format. Use the binary Walsh matrix \(H_2\), its actual upper pivot \(H_2/2\), and matched identity rows. All ordinary casts at the positive site have the **same full original word observation and the same cast score**; at that site and the origin the deterministic selected original matched name is computed from its two actual words. Thus two ordinary scores sum to the original paired score and no choice of another name is needed. The coefficient is still supplied once across copies. Let \(K\) be the fixed copy body, \(w=W(K)>0\), and use geometric price.

For each message choose independent uniform upper permutations \(\pi_1,\pi_2\) as in the original [slot and table construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L799-L925), **before** any profile is given. For a profile \(x=(A'_1,A'_2)\) accept at this first step only an **exact** intersection of size \(c\). Its intersection \(I\) is then the old upper matching set, and \(S_i=\pi_i(A'_i)\setminus I\) are disjoint \(c\)-subsets of the \(3c\) unused upper slots. Conditional on the exact hit, \(I\) is uniform, and the ordering of preimages of its slots remains independently uniform in each actual \(A'_i\).

## Exact disjoint Walsh cells on the upper board

A template is a uniformly relabeled list of \(c\) ordered triples of the \(3c\) free upper slots. For each register separately preassign a uniform ordered injection of \(c\) lower query slots into its literal extra positions \(>k_i\). Also supply an independent uniform binary mask \(t_{\rm mask}\) on **all** extra lower slots in both registers. Fix two distinguished ordered first-register choices in each triple. In the first triple use its first distinguished vertex in register 1; in each subsequent triple use the distinguished vertex selected by the **preceding** register-2 bit. Probe the parity of that upper cast and the preassigned lower cast, with the corresponding mask bit added. This bit chooses one of the two remaining vertices of the same triple in register 2. Probe its cast/lower parity the same way, using a distinct preassigned lower slot in register 2. Repeat through the triples and require the very last register-2 bit to be zero.

This is a fixed deterministic decoder on the actual replicated cast tags and the template, **not** a random bit attached to a word. It has exactly \(2^{2c-1}\) accepted paths. Each path supplies disjoint new upper sets \(S_1,S_2\), and different paths give different set pairs: each register-1 bit is recovered from the register-2 vertex of its triple and each nonfinal register-2 bit from the next triple's register-1 vertex. The original cast assignments compatible with two distinct paths never overlap: at the first differing bit they query the same upper and lower ports and demand opposite parities. At one fixed leaf the only constraints are on one disjoint upper/lower pair for each query. The upper cast on every new pair is still free, with lower cast equal to it plus the prescribed mask-adjusted phase bit. This freedom is essential for the signed row contraction.

## Sharp residual alphabet and actual lower symbol law

Use \(A=\binom{4c}{c}\), \(L=\binom{2c}{c}^{2}\), \(R=\binom{3c}{c}\binom{2c}{c}\). Given an exact hit \(I\), a uniformly relabeled template covers any fixed disjoint \((S_1,S_2)\) with probability
\[
 t=\frac{2^{2c-1}}{R}.
\]
Let \(p_I(K_1,K_2)\) be the actual conditional roster law, and \(d=L/A\). The full uniform lower marginal implies \(d\,p_I(K_1,K_2)\le1\), including when \(d>1\). For each actual candidate lower tuple at this \(I\) and each \(r\in[B]\) draw an independent template and mark it active with probability \(d\,p_I(K_1,K_2)\). Here
\[
 B=\left\lfloor\frac1{4dt}\right\rfloor
   =\left\lfloor\frac{\binom{4c}{2c}}{4\cdot2^{2c-1}}\right\rfloor,
 \qquad
 \log B=\tfrac N2\log2-\tfrac12\log N+O(1).
\]
The identity used in the middle is \(AR/L=\binom{4c}{2c}\). We take \(N\) sufficiently large so \(B\ge1\). The same actual \(B\)-valued shared input label \(r\), not the profile, will be provided to the copied cloud.

For any fixed disjoint pair, accept when exactly one active template covers it over all candidate lower tuples and all \(r\). The covering events are independent, their sum of probabilities is \(\mu=Bdt\), and the one-hit probability lies between \(\mu(1-\mu)\) and \(\mu\), by the two-term union bound on all other hits. For large \(N\), \(\mu\in[1/8,1/4]\). The total one-hit contribution with a specified lower tuple is at most \(\mu p_I(K_1,K_2)\). Thus after acceptance the actual joint \((I,K_1,K_2)\) law is dominated by \(1/(1-\mu)\) times the original exact-hit roster law, which has the prescribed two marginals. The selector does not use upper preimage orderings, lower query placements or phase masks.

At an accepted leaf complete the original lower permutation \(\sigma_i\). The first \(k_i\) places keep exactly the old hit pattern and old ordered pairs; send each ordered query lower place to the original preimage of its selected upper slot, and choose a uniform completion of the rest. The uniformly ordered lower injection is independent of the structural acceptance. Given the ordered distinct preimage labels of the selected new slots, mapping their uniform lower query positions to them is precisely the uniform extra-hit preimage law. Therefore the original [lower-symbol spread calculation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L832-L885) applies with at most a constant domination factor, so each \(\sigma\) atom is at most \(O(Q_N)/|\Sigma|\) with \(Q_N\) polynomial.

On query positions let \(p\) be the mask plus the leaf's path bit, and off the query positions let it be the mask itself (zero on the first \(k_i\) old positions). Conditional on the structural choices and \(\sigma\), the whole extra phase string \(p\) is uniform, since the template selection and permutation completion did not use this mask. Hence the lower symbol \((\sigma,p)\) really has full alphabet
\(\Omega=\Sigma\times\{0,1\}^{N}\), since \(k_1=k_2=2c\), with atom bound \(O(Q_N)/|\Omega|\). A success in the exact-hit step has probability \(L/\binom{4c}{2c}=\Theta(N^{-1/2})\); the structural one-hit success multiplies it by a fixed positive constant. Construct independent assignments for different messages and retain only messages whose symbol is unique for that profile within the table, exactly as in the original collision argument. Taking a message alphabet \(M\) a fixed polynomial factor below \(|\Omega|\) makes the collision probability at most \(1/2\). Polynomially many independent tables then cover all entries by the same union bound, since \(\log M=O(N\log N)\) and the survival probability is inverse polynomial. Assign each entry to its first table. Thus \(\log(|\Omega|/M)=O(\log N)\) and \(\log q_0=O(\log N)\) for the actual count of tables \(q_0\). No equality of the post-acceptance roster law was assumed.

## Physical signed conversion and its true debit

At each actual \(O+k\) the needed raw cast tags, roster, message and **the same** supplied \(r\) compute a leaf by the template procedure. Read its \(x,\sigma,p\) there; use only the ordinary cloud width increment \(w_n\) to supply those controls where needed at other cloud points. Require the exact assigned table route, so failed paths or unassigned routes do not contribute. Tap \((\sigma,p)\) to the lower copies at the original additional width \(W(\mathcal C\cup\{L\})-w_n\). The old upper/lower permutations use \(j,\sigma\) as before.

At **one** original lower hub copy, multiply the amplitude by \((-1)^{\sum p_\ell r_\ell}\), where \(r_\ell\) is the corresponding raw lower row bit after undoing its permutation for the phase. At all cloud copies relabel each still-unmatched extra lower cast by \(d_\ell\mapsto d_\ell\oplus p_\ell\). Its original sign is thereby restored with the new label and the original full common word reading and score unchanged. Old marked pairs have zero phase mask and are untouched. For each newly converted edge our actual allowed names satisfy \(d_\ell=a_s\oplus p_\ell\); the one lower phase cancels the last sign in the original contraction
\[
 \sum_{a_s\in\{0,1\}}
   \tfrac12(-1)^{a_s r_U+(a_s\oplus p_\ell)r_L}
                 (-1)^{p_\ell r_L}
       =\mathbf 1_{r_U=r_L}.
\]
The fixed path allows all values of the absorbed \(a_s\), independently on the disjoint converted pairs; no valid Walsh coefficient is truncated. Read and erase each common replicated tag once. Distinct leaf paths have disjoint actual cast restrictions; the exact table and original roster specify the route for \((x,j)\). Reverse the known permutations and retain all original target term labels. For each desired target coefficient the only eliminated cast freedom is exactly the displayed Walsh sum, so there is no spurious coefficient multiplicity. Phase is not applied once per replicate. The complete one-name conversion on common full words uses the actual selected name and original matching score.

The copied message refund applies to the actual zero-score lower symbol \((\sigma,p)\) just as to \(\sigma\); its proof uses only injectivity of \(j\) for any fixed \(x\) in the table. Undo the conditional upper permutation on the target prior to the displacement, so the displaced target has no residual phase or score change. Both added tape costs are explicit: the phase-containing symbol is paid to the lower copy and refunded with \(j\); its unrecovered amount is \(O((b+w_n)\log(N+1))\), since \(\log(|\Omega|/M)=O(\log N)\). The original control-to-cloud extension costs \(o_n(1)\) at fixed format. The only new leading independent residual cost is the shared alphabet \(r\), supplied on the copied cloud at width cost \((w_n+w)\log B\). With the same \(\epsilon\)-displacement table estimate as in the [copied-transfer comparison](copied-transfer-and-matching-capacity.md), this gives the actual scored geometric inequality
\[
 H(C_KT^*)-H(C_KP^*)\le
 (w_n+w)\log B+
 O((h+b+w+w_n)\sqrt{N\log(N+1)})+o_n(1).
\]
Take the word limit first at fixed format, then large \(N\) and the two high hubs in the order of the companion absolute comparison. The leading paid transfer per slot is \(w\log2/2\), attaining its independent geometric lower bound on this exact fixture. This is a geometric signed transfer, not uncharged phase information, arbitrary unequal reads, a zero-width derivative, or a method for the additional all-name word-name synchronism. Independent checks of the combinatorial coverage, atomic symbol law and physical signed coefficient identity; no Lean compilation.

Exact finite template and sign checks: `node computations/support/sparse-half-signed-template.js`.

The [all-name held-word tape boundary](all-name-held-word-tape-boundary.md) now measures the extra original-name resource exactly to leading order in a literal-block, cut-local implementation. It also gives an actual ordered-rank fallback; neither is a sharp net geometric transfer on the original all-name actor.

The [nested literal word refund](all-name-nested-word-refund.md) now extends the signed sharp transfer to the unchanged common-full-read original all-name square actor. It changes the raw lower words by controlled translations and refunds those word controls inside each fixed structural table before the original structural refund. It is not a fixed-word reconstruction or a result for different readings.
