# Nonlinear common taps on two, three and five original letters

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Construction and proof by the Astra 6.2 Ultra native-bridge worker, checked independently by the Callens-audit worker and the maintainer.

On the exact four readings \(a,b,c,e=c+a\odot b\), two letters admit three common tap states, with both full original hubs retained in every state. This is sharp at two letters by the [prior nonlinear state-count bound][upper]. Repeating the two-letter construction beats the sharp rate of the [full-diagonal linear subgroup][linear]. A separate certified five-letter block improves the rate again to \((\log_2 17)/5\). Its word price can be evaluated directly by digit gathering: the loss improves on the linear construction but does not vanish.

## One literal physical relation

For the two-letter block identify a two-bit string with \(0,1,2,3\) in binary, and write \(x=(a,b,c)\), \(y=(a',b',c')\). In the formulas \(\oplus\) is bitwise XOR, \(a_{\rm hi},b_{\rm hi}\) are the high bits and \(\odot\) is bitwise product. Use these three graphs:
\[
\begin{array}{c|ccc}
 \text{state}&a'&b'&c'\\ \hline
 0&a&b&c\\
 1&a\oplus1&b\oplus1&c\oplus2\\
 2&a\oplus2&b\oplus2&c\oplus1\oplus2(1\oplus a_{\rm hi}\oplus b_{\rm hi}).
\end{array}
\]
Every graph has full left and right hub projections. In state 2 the simultaneous high-bit flips preserve \(a_{\rm hi}\oplus b_{\rm hi}\), so applying the map twice restores \(c\) as well as \(a,b\); the other maps are also involutions. The same \(y\) is used for all four readings, rather than relabelling words differently in different rows.

The following sets list *all* attainable two-bit XOR differences of the actual paired readings in each state:
\[
\begin{array}{c|cccc}
 &a\oplus a'&b\oplus b'&c\oplus c'&e(x)\oplus e(y)\\ \hline
 0&\{0\}&\{0\}&\{0\}&\{0\}\\
 1&\{1\}&\{1\}&\{2\}&\{2,3\}\\
 2&\{2\}&\{2\}&\{1,3\}&\{1\}.
\end{array}
\]
For state 1 the product's high bit is unchanged, so the high \(e\)-difference is one; the low product changes by \(1\oplus a_{\rm lo}\oplus b_{\rm lo}\), taking both values. For state 2 the low product is unchanged and the low \(c\)-difference is one. The high product changes by \(1\oplus a_{\rm hi}\oplus b_{\rm hi}\), exactly canceled by the high \(c\)-difference. Each column's three sets are disjoint, so the state is recovered from any one original paired reading. An exact finite replay checked all 64 physical input words in each of the three graphs, their output bijections, and all four difference tables.

At \(n=2\) the prior upper bound excludes four states, so three is optimal in the full-hub-per-state model. Forming independent two-letter blocks produces a tap state string recovered by any one full paired reading, with \(3^{\lfloor n/2\rfloor}\) states; on an unused last letter use the literal diagonal. The state rate approaches \((\log_2 3)/2\) bits per letter. In the coefficient-one uniform law on this explicit support, the tap is uniform and independent of either full hub separately, since every state is a bijection. That law by itself would not evaluate the price. Here one can use the stronger fact that either complete hub word together with the state determines the entire coefficient-one tuple.

## Exact price of this word factor

Put \(D=8^n\) and \(m=3^{\lfloor n/2\rfloor}\). Use the two full hub words at heights \(h,-b\) with \(h,b>0\), and record the common state at the origin and positive tap \(\epsilon=M/\sqrt n\). Take the same index at both hubs for a separate row factor; the state and the word relation do not use that index. At a cloud origin where both input words are held, test membership in the relation; a retained pair has a unique state. At a cloud tap retaining the original paired \(f\)-reading, compute the same state by the table above. A stationary input may instead transmit the state from the origin. This calculation is for the stated copied-word format, not a way to make any absent partial observation available for free.

In a direction \(\xi\), the higher hub has nonnegative projection and the maximal state projection is \((\epsilon\xi_1)_+\). In their order of appearance, the hub word and the state are digits of sizes \(D,m\), readable separately at their own indices. Their cartesian choices enumerate the full \(Dm\) distinct tuples, since each state is a permutation graph. The original [digit-gathering bound][gather] therefore gives the word lower price \((h+b)\log D+\epsilon\log m\). Conversely, send the two full hub words to the origin at total cost \((h+b)\log D\); retain exactly these pairs there and extend the \(m\)-valued state to the positive tap at cost \(\epsilon\log m\). This gives equality without appealing to the abelian subgroup formula.

With the same paired source debit \(-\epsilon n\log2\), this factor falls short of the desired price by
\[
 \epsilon\bigl(n\log2-\lfloor n/2\rfloor\log3\bigr).
\]
Thus the explicit nonlinear construction improves the linear loss coefficient \(1/2\) to \(1-\tfrac12\log_2 3\), but this still leaves an order-\(\sqrt n\) loss at fixed positive \(M\). No optimality beyond two-letter state count, unrestricted common tensor, or conclusion about the coupled real comparison is claimed.

## A five-state control on three letters

The same construction can be written with bit masks \(I,J\) partitioning a difference mask \(d\), and a centre string \(v\). Put \(a'=a\oplus d,\ b'=b\oplus d\), and set
\[
 \delta=(a\odot d)\oplus(b\odot d)\oplus d,\qquad
 c'=c\oplus v\oplus(\delta\odot I).
\]
Then \(\delta\) is unchanged by the simultaneous endpoint flip, so this is an involution; its two \(c,e\) difference sets are \(v+\operatorname{span}(I)\) and \(v+\operatorname{span}(J)\), where the spans use the coordinate bits of the masks. Distinct \(d\)'s distinguish the \(a,b\) pairs. For three letters, the five choices
\[
 (d,I,J,v)=(0,0,0,0),\ (1,0,1,3),\ (2,0,2,4),\ (4,4,0,1),\ (3,1,2,7)
\]
have disjoint subcubes in each of the \(c,e\) columns. They give a five-state three-letter block, and may replace the idle tail by combining with two-letter blocks for odd \(n\ge3\). The two-letter block still has the higher rate per letter. The price calculation uses only the actual number of states and the fact their graphs are permutations, so it applies to this control as well.

## A seventeen-state control on five letters

The same \((d,I,J,v)\) notation gives this certificate, with masks printed as decimal integers:
\[
\begin{gathered}
 (0,0,0,0),\ (7,1,6,3),\ (8,8,0,9),\ (1,1,0,4),\ (5,1,4,6),\\
 (24,16,8,24),\ (2,0,2,10),\ (3,2,1,18),\ (4,4,0,26),\\
 (10,2,8,20),\ (9,8,1,23),\ (6,2,4,17),\ (12,8,4,29),\\
 (18,2,16,27),\ (20,4,16,15),\ (17,16,1,12),\ (16,0,16,14).
\end{gathered}
\]
The \(d\)'s are all distinct. The \(c\)-subcubes are disjoint and cover every five-bit string except \(13\); the \(e\)-subcubes partition the whole five-bit alphabet. Independent exact replay checked 557,056 physical input/state pairs, the distinct output words per state, and each literal pair decoder. Repeating this block gives common-state rate \((\log_2 17)/5\approx0.8175\) bits per letter. In the exact word-price formula this lowers the loss coefficient to \(1-(\log_2 17)/5\), still strictly positive. This is a lower construction bound on common-state capacity, not an optimality claim for five letters or general nonlinear couplings.

[gather]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L405-L445

[upper]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0d459a45dd0ba7723d8951e166a02204469ee475/research/foundations-rebuild/audits/nonlinear-common-tap-state-count.md
[linear]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bbd2590db3ef747eb09246b94bf3465da0ea6bd5/research/foundations-rebuild/audits/sharp-cost-of-linear-diagonal-common-taps.md
