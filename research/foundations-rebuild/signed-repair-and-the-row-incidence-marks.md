# Signed repair and the row-incidence marks

**AP-007, coefficient comparison · Euler's team.** In the [literal pivot example](prime-by-prime-pivots-need-not-balance-together.md), signed combinations repair the arithmetic only after forgetting a row-incidence marking. Independently, signed tables at actual chain joins need not satisfy the selector norm bound. This is a restriction on transfer of the existing proof, not a no-repair theorem for all choices of marks and real prices.

## A marked restriction retains a divisor

Take the three coefficient columns, the unimodular four-row basis, and the full minor table computed in the literal pivot example. Take an even number $a$ of slots of each of the three column types. A balanced schedule uses each row $3a/2$ times. In a fixed incidence class let $n_{ij}$ count the occurrences of row $j$ at column type $i$, and put $x=n_{14}$, $s_i=n_{i2}+n_{i4}$. At type 1, every incidence of row 4 forces pair $14$, with determinant of absolute value two. At type 2 or 3 the only pair using both rows 2 and 4 is $24$, with absolute determinant five or three, respectively. If the total incidences of this subset of rows at type $i$ exceed $a$, at least $(s_i-a)_+$ copies must use pair $24$. Hence every determinant in the class is divisible by
$$
                         2^x5^{(s_2-a)_+}3^{(s_3-a)_+}.
$$
Balance gives $x+s_2+s_3=3a$, so the sum of these forced exponents is at least $a$. The divisor applies to every signed integral combination in **that same class**. The bound $a\log2$ for the log divisor is attained by taking type 1 always $14$, type 2 half $12$ and half $34$, and type 3 always $23$.

Mark these incidences by independent coordinate projectors, or by monomials in separate tags $t_{ij}$. Under a signed integral row mixing the Cauchy–Binet expansion is a sum of the same literal minors. If the incidence class is preserved, divisibility survives coefficient by coefficient. The argument concerns a comparison in which these incidences are specified; it does not assert that every AP chain automatically has this extra marking.

## Forgetting the incidence can repair the index

With two slots per column type, consider the two balanced exterior witnesses
$$
                 A=(13,13;\,12,34;\,24,24),\qquad
                 B'=(13,14;\,12,24;\,23,34).
$$
Their determinants at column word $112233$ are $9$ and $10$. Both use every physical row three times but they lie in different incidence classes. After forgetting which column reads each row, subtracting produces a unit. It does not produce a unit after restricting to either of the original classes. The real coefficient cost of this integral combining vector in the orthonormal literal-basis word metric is $\sqrt2$, the minimum possible since a single balanced word cannot be a unit.

There is also a direct exterior coefficient test. Keep the two specified row-pair words fixed and vary the column word through all words with two of each column type. The only words with a nonzero entry in either row are
$$
 \begin{array}{c|rrrrrr}
 &112233&112323&112332&113223&113232&113322\\ \hline
 A &9&15&15&-15&-15&-25\\
 B'&10&12&6&-20&-10&-12 .
 \end{array}
$$
Each entry is the product of six minors from the preceding example. Carrying the two row-pair labels separately gives squared norm $2530$; folding with the indicated signs gives squared norm $310$. This is an exterior coefficient comparison after erasing marks. It is not the unchanged chain geometry.

## A signed chain table needs a new norm bound

In the [AP-007.25b chain](passing-row-indices-along-a-chain.md#3-application-to-a-matrix) a join prescribes a single row, possibly omitting a word. If it instead inserts a signed integral row vector $w$ that depends on the next column word, its local coefficient is the pairing of $w$ with the previous column. Let $C$ be the one-layer fixed-type coefficient matrix. Its squared local mass at fixed prices is $w^tC Z^{\mathrm{type}} C^t w$. It need not agree with the single-row mass even when all weights are optimal. The signed contraction is still an integral map supported at the same join, but is no longer a coordinate restriction. It preserves the allowed row type through its support, not necessarily the finer incidences. The norm identity and derivative comparison must use the new signed coefficients.

Here is an exact test with $B=(e_1,e_2,e_1+e_2,e_1-4e_2)$, column type one of each in four slots, row type two of each, and prices $z=(5,20,4,1)$. The Gram matrix is $\operatorname{diag}(10,40)$. All leverages are $1/2$, so these prices optimize the real determinant for the stated profile. Order the six row words by the positions $12,13,14,23,24,34$ of their first row. Directly multiplying the four matrix entries for each column permutation gives $CC^t=68I-8D$, where $D$ has entry one for distinct two-subsets with one common position and zero elsewhere. For example its diagonal is the sum of the 24 squares and its nonzero off-diagonal entries are the sums over overlapping row words, with signs retained. All typed column weights equal $5\cdot20\cdot4\cdot1=400$. The constant signed table $w=(1,1,-1,-1,1,1)^t$ has unweighted squared mass $472$; a single row has mass $68$.

This already exceeds the relaxed one-layer bound when used at a signed join: $400\cdot472=188800>10^2 40^2=160000$. To see that the effect persists in the actual fixed-type limit, take $N=4s$ and the table $w^{\otimes s}$ supported on words whose individual four-slot blocks are row-balanced. This support has the correct aggregate row type. For a lower bound restrict the column sum in a signed layer to words having each column exactly once in each block. Those words have the actual required aggregate type. Their contributions factor by blocks and give at least $188800^s$. The relaxed upper bound of a single-row layer is $160000^s$.

All final row words of the chosen balanced type remain, with equal masses by slot permutations. The final row factor therefore cancels in the ratio of types. For a fixed final row, the tilted column laws for rows 1 and 2 are $(1/2,0,2/5,1/10)$ and $(0,1/2,1/10,2/5)$. Their mean is uniform. At $N$ divisible by $20$ the exact indicated counts in each row part give the aggregate column type and have probabilities bounded below by an inverse polynomial, by the multinomial formula. So the final-row type restriction costs $o(N)$ in log mass compared with its relaxed bound. For fixed $k\ge2$ layers, the signed table at each of the first $k-1$ joins thus beats the old normalized bound by at least $(1-1/k)\log(59/50)/4$ in the limit. The common word data can be chosen column-independent, so their factors cancel in this comparison. Nothing here rules out a newly paid signed criterion for the marked chain; it rules out keeping the old norm bound without such payment.
