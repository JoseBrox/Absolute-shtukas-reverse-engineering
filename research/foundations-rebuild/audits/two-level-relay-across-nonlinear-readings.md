# A common relay for two genuinely different nested readings

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Construction and proof by the Astra 6.2 Ultra native-bridge worker, checked independently on literal words and on the two tap costs.

A common relay can reach the word-price target for a specific pair of **two-site**, non-affinely related matched profiles. A coarse coordinate-permutation state is read at the late tap; a translation in a shared hidden coordinate supplies an additional fine state at the earlier tap. Each early decoder uses only its own actual paired reading, not the combined late data of both profiles.

## No common Latin operation on the early readings

In fact the two early partitions fail the original common-Latin requirement at *every* word length. Suppose a Latin quasigroup product on physical words descends through both early readings. The induced operations on the finite quotient alphabets are Latin too: lift the fixed input to the original word space, apply its surjective left or right translation there, and use quotient finiteness. Left and right divisions then descend as well.

Use the term \(p(x,y,z)=(x/(y\backslash y))\cdot(y\backslash z)\), with the usual right and left division of the quasigroup. It satisfies \(p(x,y,y)=x\) and \(p(y,y,z)=z\). Choose any nonzero word string \(v\) and the three physical words \(x=(v,0,0)\), \(y=(0,0,0)\), \(z=(0,v,0)\). The first early quotient has identical values on \(y,z\), so the first reading of \(p(x,y,z)\) must be \((v,0)\). The second has identical values on \(x,y\), so the second reading must also be \((v,0)\). But the simultaneous readings \(a=b=v,\ c=e=0\) are impossible: \(e=c+a\odot b=v\). Thus the shared factor is not a relabelled common Latin operation on the full words.

## The physical words and both decoders

Use \(n\) letters \(x=(a,b,c)\) in \(\mathbf F_2^3\), and set \(e=c+a\odot b\) on the word strings. The profiles are
\[
  \text{early }(a,c),\quad\text{late }a;
  \qquad
  \text{early }(b,e),\quad\text{late }b .
\]
They are actual binary flags: complete the first to \((a,c,b)\), the second to \((b,e,a)\). They are not affinely related as pair partitions. In one letter the bipartite incidence of the four \((a,c)\)-cells and the four \((b,e)\)-cells is an eight-cycle. Distinct affine line directions in three bits would instead give two disjoint \(K_{2,2}\)'s (within cosets of their common direction plane), or repeated parallel incidences for the same direction. The two profiles therefore do not merely use different affine coordinates of the same kind.

Choose common coordinate permutations \(\sigma_u\) by the [almost-full construction][sparse], using just the two balanced late readings \(a,b\). Keep \(m=2^{n-O(\log n)}\) coarse labels \(u\); each retained permutation graph discards at most \(n^{-2}\) of the physical first words, and either literal late pair recovers \(u\). For the independent fine label \(v\in\mathbf F_2^n\) use the actual map
\[
 T_v(a,b,c)=(a,b,c\oplus v),\qquad y=\sigma_u(T_v(x)).
\]
Keep the same trimmed first-word set for a given \(u\) for **every** \(v\). This does not alter either of the late pairs. On the first profile the early pair reads \(u\) through \(a\), then obtains \(v=c(x)\oplus\sigma_u^{-1}c(y)\). The second reads \(u\) through \(b\), then obtains \(v=e(x)\oplus\sigma_u^{-1}e(y)\): the same translation changes \(e\) by \(v\) since it does not change \(a,b\). The origin can keep the full pair and compute both labels. The late tap holds only \(u\); the early tap holds \((u,v)\). All assignments are actual functions on the supported physical pairs. In a finite exact control with three letters, use the three cyclic position shifts, retain the six nonconstant possibilities for each of \(a,b\), and allow all eight fine strings. The 6,912 physical pairs are distinct and decode without collisions on both early and both late profiles. The lower words used by the two profiles are the same words, not row-dependent renamings.

Every fixed \((u,v)\) is a partial permutation with the same near-full coverage as the coarse graph. Both a complete upper word with \((u,v)\), and a complete lower word with \((u,v)\), determine the same tuple. Conversely no physical pair gets two states, by exact late and early decoding. With \(D=8^n\) the true coefficient-one support size \(K\) consequently satisfies
\[
 (1-n^{-2})D m 2^n\le K\le Dm2^n .
\]

## Actual two-level price

First put the tap sites at \(s/\sqrt n,t/\sqrt n\) with \(0<s<t\), and hub heights \(h,-b\) as before. Keep both state labels at the origin. A direction reads the positive-height complete hub, the coarse label at its highest projected occurrence among origin/early/late, and the fine label at its highest occurrence among origin/early. These three separate local digits have nominal sizes \(D,m,2^n\), respectively. They determine the actual tuple in every order. Thus the finite-copy gather estimate of the [almost-full word proof][sparse] applies with \(\log(Dm2^n/K)=O(n^{-2})\) and fixed number of sites. The direct wire upper moves both words to the origin and uses one wire of length \(t/\sqrt n\) for the coarse label and one of length \(s/\sqrt n\) for the fine label. Hence, up to \(O_{h,b,s,t}(n^{-1})\) from gathering, the unscored price is
\[
 (h+b)\log D+\frac{t}{\sqrt n}\log m+\frac{s}{\sqrt n}\,n\log2 .
\]
The printed nested AP34k source convention charges the matched pair \(-(s+t)n\log2/\sqrt n\). The price after that debit reaches \((h+b)\log D\) up to \(O(\log n/\sqrt n)\). This calculation does not pretend that the early site sees the other row's late string, or that a hidden new label can be broadcast from a site where nobody can read it.

For fixed profiles at unequal site pairs \((s_i,t_i)\), with \(s_i\le t_i\), the same word factor may use \(S=\max_i s_i\), \(T=\max_i t_i\). Send the decoded fine label from its original early site to \(S\) and the coarse label from its original late site to \(T\). The budget
\[
 (S-s_i)n\log2/\sqrt n+(T-t_i)\log m/\sqrt n
 \le ((S+T)-(s_i+t_i))n\log2/\sqrt n
\]
is the original source-to-target debit difference. The coarse label is also available at the early site: the paired early read contains the corresponding late coordinate and hence decodes \(u\); if another coarse copy at \(S\) is needed between origin and \(T\), its duplication adds no interval width. This is a geometric word-level observation within the fixed two-level format, not a way to omit the transfer debit for new or mismatched profiles.

## The arithmetic comparison for this two-level group

Use these two nested profiles (and, if needed, stationary arms) as a single AP34k matched group, with the original ordinary-frame hypotheses, integral matrices, equal hub heights and \(c=0\). The source shift signs and two-site debit cancel or pay transposition and state transport exactly as above. The literal origin selector, exact early and late functions, and unchanged row index then implement the signed conversion used in the [pre-copy comparison][padding]. For the reverse complementary comparison transpose the sparse relation; the ordered decoders simply take the two input readings in reverse order. Both geometric and local sample values obey these maps and the same deterministic bound on the \(o_n(1)\) word-price error at fixed heights. The ordinary competing blocks are not masked. Thus the original centered comparison survives the two unreplicated sandwiches, with the same word limit followed by the height limit.

Upon copying by a body of width \(w\), the three nominal digits shift together by the maximal copy projection. Use the same fixed-width original-site refinement as in the [copied price argument][copied], now with nominal product \(Dm2^n\). The actual tuple count yields the increment \(w\log K\) up to \(O(n^{-2})\). In the second-choice format apply the signed conversion before copying and pad **only** the standalone middle factor at its origin by an independent \(L=\lceil D^2/K\rceil\)-label. This adds \(w\log L\) after actual copying and preserves all unreplicated values. The normalized middle Frobenius mass is \(K Lr/D^2\to r\); the ordinary product blocks remain unchanged. The original direct middle rows/columns type selection therefore recovers AP34k's second-choice slope and norm constant, without a subset-selection entropy term.

It follows that the [same scoped arithmetic inequality][padding], with \(\log((K_0-\|C\|_F^2+r)/(Nr))+\rho\log r\) on the right, holds for this literal two-level group. It covers unequal fixed site pairs with the paid widening above. It is not a general classification of two-level frames, a sharp real coupled-cost bound, or a comparison on all original marked prime images.

[padding]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c8e3c572b599a0bc7fa2465ae3568ab33e2d0b8f/research/foundations-rebuild/audits/precopy-padding-for-the-sparse-common-word-comparison.md
[copied]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17fbd0083676221a60afa13a01d7ed5d5266d41d/research/foundations-rebuild/audits/copied-price-of-the-sparse-common-word-factor.md

[sparse]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/82e9d279bed5b558d7ef9f601daae4b11565c81f/research/foundations-rebuild/audits/almost-full-shared-word-tap-at-original-score.md
