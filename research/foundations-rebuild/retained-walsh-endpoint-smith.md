# AP-007.34n · Exact endpoint Smith data for retained Walsh words

This is a fixed-word-length result on the actual prefix-valid, all-name [Walsh matching source](common-filtration-nonstationary-walsh-secants.md), with the original optional full word records at the origin. It concerns its two endpoint flattenings, not the unrestricted mixed determinant sign. Use the [author's paired word convention and prefix test](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L355-L409) and [both roster marginals](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L751-L792). We use the integral source after clearing the common denominator once, with \(g\) registers, \(N\) slots on each side per register, and \(1\le c\le k_i\le N\) matched slots per register. Assume the integral source is nonzero.

## Exact support and image lattice

Let \(D_i\) be the number of words in register \(i\), and \(G_i^+,G_i^-\) the two word projections of its actual retained triples \((x,\pi_zx,z)\); write \(e_i^\pm=|G_i^\pm|\). An upper word tuple \(x\) is feasible exactly when at least \(c\) slots are good simultaneously in every register, where good means \(x_{i,s}\in G_i^+\). A lower word tuple \(y\) is feasible exactly when in every register \(i\) at least \(c\) slots among the original first \(k_i\) have \(y_{i,t}\in G_i^-\). Indeed, each such choice of matched slot sets on the specified side occurs in an actual roster by the corresponding full marginal. On each matched pair choose a genuine counterpart and name on the other side. These choices are independent across the matched pairs. The unmatched factors have no word restriction, including the extra lower slots.

Order endpoint rows by word tuple and then by binary row tuple. Every column has at most one word tuple sector: the origin records the full words, including on matched slots, and the original roster fixes their placement. Consequently the image lattice is a direct sum over feasible word tuples, zero on the others.

Fix a feasible word tuple and a feasible roster. After the one common clearing of \(2^{g(N-c)}\), the coefficient is the product of the matched binary Kronecker symbols and the genuine unmatched Walsh signs. Each column in this sector is a sign times a tensor product of coordinate vectors at matched slots and Walsh columns at unmatched slots, or zero. Conversely, fix one actual legal word/name packet. Varying the opposite row at each match and the local origin sign label on each unmatched slot realizes all these products; the opposite unmatched rows and labels can be fixed to zero so their signs are \(+1\). This changes neither the chosen original word tuple nor the actual roster.

Use the same unimodular basis \(f_0=(1,1), f_1=(0,1)\) of the row lattice at each slot, for every roster. The matched image in a slot is the whole lattice; the unmatched image is spanned by \(f_0,2f_1\) since the second Walsh column is \(f_0-2f_1\). Index the common product basis by subsets \(S\) of slots across the \(gN\) binary coordinates, marking the positions that use \(f_1\). A roster with matched coordinate set \(M\) has diagonal image exponents \(|S\setminus M|\) in this basis. Summing over feasible (and distinctly tagged) rosters therefore gives the exact diagonal lattice with entries
\[
  2^{\,|S|-\max_{M}|S\cap M|}.
\]
It follows that the displayed powers, sorted, are the nonzero integer Smith factors. No free local Fourier operation is used; the column-lattice computation uses an integral basis and the same original normalization.

On the upper side take the sum of the \(c\) largest counts \(\#\{i:(i,s)\in S\}\) over common-good slots. This is the maximum in the formula. On the lower side the maximum is \(\sum_i\min(c,\#\{t\le k_i:(i,t)\in S,\ y_{i,t}\in G_i^-\})\), because the joint lower roster marginal is the full product. In particular every nonzero Smith factor is a power of 2. At 2 all prime-depth images of these individual flattenings can be read from the exponents; at other primes each active word sector is saturated. At depth \(a\ge1\) the image modulo \(2^a\) has size \(2^{\sum_S(a-e_S)_+}\) in each feasible word sector, where \(e_S\) is the displayed exponent; multiply over the sectors. This is not a joint native marked-lattice assertion.

## Rank and order of limits

Each feasible word tuple contributes rank \(2^{gN}\) over characteristic zero. Put \(D_*=\prod_iD_i\), \(E_*=\prod_i e_i^+\). The two ranks are exactly
\[
\begin{aligned}
 R_U&=2^{gN}\sum_{j=c}^N {N\choose j}E_*^j(D_*-E_*)^{N-j},\\
 R_L&=2^{gN}\prod_i\left[D_i^{N-k_i}\sum_{j=c}^{k_i}{k_i\choose j}(e_i^-)^j(D_i-e_i^-)^{k_i-j}\right].
\end{aligned}
\]
The word exponent in each formula counts an actual slot, not a purported independent matched name. If a positive test in any register uses a nonfull name prefix, every constant word in that register is excluded on both sides: all permutations send it to itself, a competing name has the same prefix, and only a constant word can be sent to a constant by a position permutation. Therefore both ranks are strictly below the nominal \(R_*=2^{gN}D_*^N\).

For fixed \(n\), roster, and opposite hub, the ordinary price of the actual tensor with one receding hub at distance \(h\) is \(h\log R+O(1)\), with \(R\) its corresponding endpoint rank. Move the other legs to the origin and back using the finite wires on their original sites; these costs do not depend on \(h\). The resulting two-site matrix has precisely that rank, giving the geometric two-site value. At a fixed positive local scale its finite Smith sum gives the same linear slope, with a bounded correction. The original common score is fixed in this limit and does not change the slope. Thus nominal centering by \(h\log R_*\) diverges to minus infinity whenever the prefix obstruction applies. If both hubs recede at fixed word length, delete only identically zero endpoint coordinates and keep both active endpoint dimensions. With cloud legs joined at the origin at bounded cost, the two wires give the upper bound \(h\log R_U+b\log R_L+O(1)\), sufficient for simultaneous **nominal** divergence. We do not assert a matching joint slope, uniformity in word length, a failure of the word-first relative copying theorem, or anything about the separate LATIN XOR source.

## Small check

Take two registers, \(N=4,c=1,k_i=2\), and the actual sparse roster format. For a two-letter binary word, use the four position-permutation names (identity, swap, identity, swap) with a single tested length-one name prefix. Each prefix bin contains identity and swap. The two nonconstant words pass for all names; the constants pass for none. This is a fixed finite prefix diagnostic, not the asymptotic recommended prefix length. The numbers of upper and lower feasible word tuples are respectively \(16^4-12^4=44800\) and \([4^2(4^2-2^2)]^2=36864\). The field ranks are \(11468800\) and \(9437184\). Even with the same eligible word sets, the two distinct roster marginals give different endpoint ranks.

The original source format and Walsh pairing are Persistent's AP-007.34n. This endpoint consequence was independently audited in the constructive and hostile lanes; no Lean compilation is claimed.
