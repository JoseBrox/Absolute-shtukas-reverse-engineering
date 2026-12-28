# Conditional position orbits at two positive taps

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Orbit bound and constructive checks by the Astra 6.2 Ultra score-projection worker, independently verified. This is a result for a specified class of nested position permutations, not a universal bound on common tensors.

A second positive tap behaves differently from the single-tap construction: a permutation of letters that must preserve the **joint** late word can only use the conditional type inside each late cell. For the written pair of nonlinear flags below, a coloring and partial matching recovers the full early rate in this class. Adding one more late reading eliminates all its early freedom.

## Capacity within joint late cells

Take a fixed finite physical letter alphabet and actual late observations \(F_i\), with at most \(2^\ell\) values per letter, and extra early observations \(G_i\) with at most \(2^e\) values per letter. Write \(F=(F_i)_i\) for the joint late letter. A coarse label \(T\in[m_L]\) applies a fixed position permutation \(\sigma_T\) to \(x\), then the fine label \(S\in[m_E]\) applies a position permutation within the cells of the **joint** word \(F(\sigma_Tx)\). The latter permutation may depend on the input. Require exact decoding of the same coarse label from each actual late pair, and of both labels from each actual early pair. The two labels are held jointly at the origin and early tap; only the coarse label is held at the late tap. Let \(D\) be the complete physical-word alphabet size and assume \(K\ge(1-\delta)Dm_Lm_E\) distinct actual tuples with a deterministic output word per \((x,T,S)\).

For fixed \(x,T\), let \(k_{\lambda,z}\) be the number of letters with joint late value \(\lambda\) and early value \(G_i=z\) in \(x\). Write \(k_\lambda=\sum_z k_{\lambda,z}\). The number of possible early words reachable by these within-cell permutations in arm \(i\) is exactly
\[
 R_i(x)=\prod_\lambda \frac{k_\lambda!}{\prod_z k_{\lambda,z}!}.
\]
It does not depend on \(T\), since a global position permutation preserves the joint type. The fine decoder makes the early output injective in the retained fine labels at fixed \(x,T\), hence
\[
 K\le m_L\sum_x\min(m_E,\min_iR_i(x)).
\]
For uniform physical words on a fixed alphabet, typical empirical letter frequencies deviate by \(O(\sqrt{\log n/n})\); supported probabilities are bounded away from zero and structural zeros never occur. Thus on the typical set \(R_i(x)\le\exp(nH(G_i\mid F)+O(\sqrt{n\log n}))\), with natural-log entropy. If the atypical fraction is \(\eta=o(1)\), the density bound gives
\[
 \log m_E\le n\min_i H(G_i\mid F)+O(\sqrt{n\log n})-\log(1-\delta-\eta).
\]
Independently, at fixed \(x\) each designated late pair has at most \(2^{n\ell}\) distinct outgoing words, and each decoded \(T\) then has at most \(m_E\) fine labels. This gives \(m_L\le 2^{n\ell}/(1-\delta)\).

For this literal origin-completed format, the direct wires give raw price at most \((h+b)\log D+\epsilon_L\log m_L+\epsilon_E\log m_E\), where \(0<\epsilon_E<\epsilon_L\) are the early and late horizontal sites. The paired source debit is \(n(\epsilon_L\ell+\epsilon_E e)\log2\). Thus at fixed base heights, \(\epsilon_j=s_j/\sqrt n\) and density bounded away from zero, a strict entropy deficit \(\min_i H(G_i\mid F)<e\log2\) costs order \(\sqrt n\) in this class. This upper uses actual word wires with both label values readable at the origin, not price inferred from a chosen stochastic entropy.

For example, add the profile with late \(c\), early \((c,a)\) to the [two-profile fixture][two]. The joint late letter becomes the whole \((a,b,c)\), so all \(R_i=1\) and \(m_E\le1/(1-\delta)\) exactly. If \(\delta<1/2\) only one fine label is possible. The leading loss \(s_E\sqrt n\log2\) is sharp within this class: take the [almost-full outer family][sparse] for the three late readings, use a single fine state, and the same reproduced word-digit calculation. This does not exclude joint physical changes that are not position permutations inside the late cells.

## A matching construction for the original two profiles, within position orbits

Return to the pair of profiles with individual late readings \(a,b\), early readings \((a,c),(b,e)\), \(e=c+a\odot b\). Take the almost-full coarse family \(\sigma_T\) for \(a,b\). Let \(Z=\sigma_T X\) and fix its joint late word \((a,b)\). For its fixed \(c\)-weight in each of the four \((a,b)\)-cells, let \(\mathcal O\subseteq\mathbf F_2^n\) be the conditional orbit of its \(c\)-word. Every move inside \(\mathcal O\) is realized by literal positions permuted within those cells. On physical words whose eight full-letter counts differ from \(n/8\) by at most \(\sqrt{2n\ln n}\), the product of the four binomial counts is at least \(2^n/\operatorname{poly}(n)\). For instance, for large \(n\), each cell size is at least \(n/8\), and its log-size loss from half density is at most \(64\ln n+\ln(n+1)\); the type count bound gives \(|\mathcal O|\ge2^n/(16n^{260})\). The exceptional full-word mass is \(O(n^{-4})\).

Color each binary difference string in \(\mathbf F_2^n\) independently and uniformly with one of \(m_E=\lfloor2^n/n^{270}\rfloor\) colors. For every typical orbit \(\mathcal O\), in the bipartite graph on its two copies, the edge \(u\to v\) has the color of \(u\oplus v\). At each vertex the incident differences are distinct, so the degree of any given color has a binomial law of mean \(|\mathcal O|/m_E\ge n^{10}/16\). With relative tolerance \(n^{-3}\), the failure probability is \(\exp(-\Omega(n^4))\). There are at most \(8^n\) full-word vertices over all conditional orbits, and at most \(2^n\) colors; the union bound also covers the other side. Fix a coloring meeting every bound. In each typical orbit and color, the ratio of minimum to maximum degree is at least \((1-n^{-3})/(1+n^{-3})\). Counting edges from any left subset gives at least that fraction of neighbors. The bipartite matching criterion with deficiency then gives a partial bijection covering at least \(1-O(n^{-3})\) of each side.

Choose these matchings once. For state \((T,S)\) send \(X\) first to \(Z=\sigma_TX\), and then use the chosen color-\(S\) partial bijection of its conditional \(c\)-orbit, retaining the actual \(a,b\) words. Intersect its domain with the almost-full coarse trim and the typical words; the resulting coverage is \(1-O(n^{-2})\) in each state. Either late arm decodes \(T\); each early arm then reads the same color from
\[
 c(Y)\oplus\sigma_T c(X)=e(Y)\oplus\sigma_T e(X),
\]
since \(a\odot b\) is unchanged within the joint late cell. The equation uses only the left-hand string in the \((a,c)\) arm, and only the right-hand string in the \((b,e)\) arm. No local decoder must know the other's late string. The choice of an actual inner permutation is allowed to depend on the complete word, which is held at the origin.

These are disjoint partial permutation graphs for the full state; the actual support size is within \(1-O(n^{-2})\) of \(Dm_Lm_E\). The finite digit-gather argument of the almost-full proof uses a full hub digit, the coarse digit at its best origin/early/late site, and the fine digit at its best origin/early site. Upper wires match that lower price up to vanishing retained-arity and gathering errors. Both state sizes have \(n\log2-O(\log n)\) log-size, so the actual two-site debit leaves only \(O(\log n/\sqrt n)\) loss in this two-profile word format. This is a realization by conditional position rearrangement, not a requirement that every whole joint cell use one fixed inner permutation. A finite replay on eight-letter schedules with two occurrences of every late cell checked 294,912 literal edges, both directions of the local decoding, and recovery of the original upper word from the opposite hub and two labels. This was an exact small-orbit check, not the proof of the high-rate coloring. Neither the negative third-arm result nor this construction settles an arbitrary coupled real matrix problem.

[two]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/01edc32feb8369391ec049bd7822bfeadf6b6e09/research/foundations-rebuild/audits/two-level-relay-across-nonlinear-readings.md
[sparse]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/82e9d279bed5b558d7ef9f601daae4b11565c81f/research/foundations-rebuild/audits/almost-full-shared-word-tap-at-original-score.md
