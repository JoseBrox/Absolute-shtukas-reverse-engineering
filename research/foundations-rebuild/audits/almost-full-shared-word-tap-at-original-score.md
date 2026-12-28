# An almost-full shared word tap at the original score

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Proof by the Astra 6.2 Ultra score-projection worker, with independent checks of the combinatorics and the finite projection-order estimate.

For the literal four readings \(a,b,c,e=c+a\odot b\), a common tap of nearly full rate is possible once we permit a vanishing fraction of exclusions in each state. In the coefficient-one word factor with the full pair held at the origin, it pays the target price up to \(o(1)\). Exact uniformity of each state at both hubs, by contrast, imposes a linear loss in state bits. Neither statement gives the coupled real matrix estimate or the unrestricted simultaneous-masks proof.

## A uniformly balanced state law is genuinely restrictive

Put \(Q=\mathbf F_2^n\), \(N=|Q|=2^n\), \(V=Q^3\), \(D=|V|=8^n\). Require a literal decoder of the state \(S\) from each ordered pair \((f(X),f(Y))\), \(f=a,b,c,e\). Suppose, conditional on **each** positive-mass state \(s\), both \(X,Y\) are uniform on \(V\). They need not be independent.

For each state consider the possible outgoing \(a,c,e\) readings \(A_s,C_s,E_s\) when the corresponding incoming reading is zero. Across states, each of these three families of sets is disjoint. The slice \(X=(0,b,0)\), \(b\in Q\), has mass \(N^{-2}\) in every state, and each full \(Y\) has mass \(N^{-3}\); thus it must reach at least \(N\) distinct full \(Y\) words. For outgoing \((a,c,e)=(\alpha,\gamma,\eta)\), there are at most \(N2^{-|\alpha|}\) choices of the full \(Y\), since \(\alpha\odot b(Y)=\eta+\gamma\). The same bound applies if each state support admits a full physical perfect matching; the size condition just proved for this slice is enough. With \(z_s=\sum_{\alpha\in A_s}2^{-|\alpha|}\), we have \(1\le |C_s||E_s|z_s\). Hölder therefore gives
\[
 |T|\le\sum_s (|C_s||E_s|z_s)^{1/3}
 \le\bigl(N^2(3/2)^n\bigr)^{1/3}=6^{n/3}.
\]
Thus exact balance permits at most \((\log_2 6)n/3\) state bits. In this explicit word format, the full-pair origin upper construction described below also gives an order-\(\sqrt n\) loss under that state bound. The argument uses mass in a specific rare slice of complete words, not just full projections of the fibre.

## Almost all words suffice for exact decoders

Take \(m_0=\lfloor 2^n/n^{13}\rfloor\) independent uniformly chosen coordinate permutations \(\sigma_t\) of the \(n\) letters. Interpret \(\sigma_t X\) as permuting the same physical positions in all three coordinate strings. It commutes with **each** of the four original readings, including \(e\).

For a fixed state \(t\), a fixed first reading \(u=f(X)\) of weight \(w\), and fixed \(\sigma_t\), another independent label matches \(\sigma_t u\) with probability \(1/\binom nw\). If \(|w-n/2|\le\sqrt{2n\ln n}\), the binary type bound gives
\[
 {n\choose w}\ge \frac{2^{n h_2(w/n)}}{n+1}
 \ge \frac{2^n}{2n^9}
\]
for sufficiently large \(n\); here \(1-h_2(w/n)\le4(w/n-1/2)^2\) in this window. Each \(f(X)\) is uniform for uniform \(X\), so Hoeffding bounds the exceptional probability by \(2n^{-4}\). Combining tail and collision bounds, the mean bad fraction for any single reading is at most \(4n^{-4}\); for the four readings it is at most \(16n^{-4}\) by a union bound, without assuming independence between the readings.

Fix a family attaining that average. Discard states with more than \(n^{-2}\) bad first words, removing at most a \(16n^{-2}\) fraction of labels. In every remaining state retain only the good \(X\) and set \(Y=\sigma_t X\). The good condition excludes collisions with *every* original label on every paired reading, so the exact decoders remain valid. There are \(m\) surviving states with \(\log_2 m=n-O(\log n)\). Each retains at least \(1-n^{-2}\) of each physical hub alphabet because each \(\sigma_t\) is a permutation. Under the uniform law on a surviving graph, the two hub marginals have total variation at most \(n^{-2}\) from uniform. This is not exact balance or full coverage in every state.

## Finite gathering for the actual retained tuples

Use the positive heights \(h,-b\) for the two hubs. Retain the full pair at the origin and record the state at a side tap of displacement \(\epsilon=M/\sqrt n\), or record the state at both origin and side. The two origin records make the same state locally readable: the retained paired readings determine it. The state at the positive tap is the same literal label regardless of the paired reading used there. The tensor at these sites has coefficient one on exactly \(K\) retained tuples; by construction
\[
 (1-n^{-2})Dm\le K\le Dm .
\]
An active hub word and the state together determine the tuple (the reverse permutation recovers \(X\) if the active hub holds \(Y\)). The nominal digit alphabet sizes are \(D,m\), even though not every combination occurs.

Use the finite-\(t\) proof of [AP34k §8's digit gathering][gather], retaining the difference between the true arity \(K\) and the nominal product \(Dm\). Here is the full accounting. Choose a centrally symmetric zonotope \(P\) using all normalized differences of the distinct site positions, plus coordinate axes, with a fixed large common scale. Its widths and vertex norms are uniformly bounded in \(n\), for fixed \(h,b,M\); choose the coordinate box large enough that \(h_P(g)\ge\max_i|g\cdot z_i|\). Its normal cones refine projection orders. Copy the actual tuples to \(tP\) at the customary cost \(tW(P)\log K\), then gather the two digits corresponding to each vertex's projection order at the translated vertex \((t+1)v\). The two digits identify the actual tuple, so the destination diagonal has arity \(K\), not \(Dm\).

For almost every \(g\), the maximizing vertex contributes the difference between its projection and each chosen site projection. With the nominal digit sizes the resulting cost is
\[
 W(P)\log(Dm)-\bigl((h+b)\log D+\epsilon\log m\bigr).
\]
The usual Gaussian normalization is the reciprocal of the mean positive unit projection. Any nonmaximizing vertex can contribute only if \(t(h_P(g)-g\cdot v)\le C\|g\|\). Such a vertex disagrees with a maximizing vertex on at least one signed unit generator of the zonotope. Hence this event lies in a fixed finite union of angular strips \(|g\cdot u|\le C'\|g\|/t\) of measure \(O(1/t)\), uniformly even when a difference direction depends on \(n\). Each remaining positive part is at most \(C''\|g\|\); the summed digit logs are \(O(n)\). Nonmaximizing contributions are therefore \(O_{h,b,M}(n/t)\). Subtracting the copying and gathering bounds from the destination diagonal value gives
\[
 \Pi(T_{\rm retained})\ge
 (h+b)\log D+\epsilon\log m
 -W(P)\log(Dm/K)-O_{h,b,M}(n/t).
\]
Thus the missing combinations cost \(O(n^{-2})\) in this lower estimate, and taking \(t=n^2\) leaves an \(O(n^{-1})\) finite-gather error. The lower bound is not obtained by replacing a valuation by the Shannon entropy of the trimmed law.

The direct upper construction sends both words to the origin at cost \((h+b)\log D\), rejects the other tuples there, and sends the state to the tap at cost \(\epsilon\log m\). This is an upper for the stated format with the full pair at the origin. In a matched input with the paired \(f\)-reading already at the tap, that reading decodes the retained state there; in a stationary input one may use the origin-to-tap wire at the stated cost. No row-dependent reindexing of \(X,Y\) and no free unseen observation is used. On applying the original paired debit \(-\epsilon n\log2\), the price lies between
\[
 (h+b)\log D-O_{h,b,M}\!\left(\frac{\log n}{\sqrt n}\right)
 \quad\text{and}\quad (h+b)\log D .
\]
This proves existence of one common word factor at the target limiting price **for the specified four-reading, origin-completed format and allowed exclusions**. It does not show that an arbitrary prescribed tensor or frame profile admits such exclusions, that the matrix real norm is preserved, or that a full-word-per-state or exactly balanced realization has this price.

[gather]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L405-L445
