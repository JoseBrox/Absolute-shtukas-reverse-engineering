# Arbitrary recodings by permutations of positions

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d23a07a453ccb5d2c44d450bb077fba4764c32d6/research/foundations-rebuild/arbitrary-recodings-by-permutations-of-positions.md).*

**AP-007.11k.** Every family of letterwise recodings at one end can be replaced by **products in the symmetric group** recorded at the other end. This works in the geometric and all the original prime tables, for a whole coefficient matrix. It gives a formula for the signed values using just finite raises. On separate words any raises making the readings nonnegative already suffice, including zero on nonnegative lists.

The size of the new alphabet is $n!$ at word length $n$. We take the hub limit first. Only the logarithm of the number of letter-count classes, of order $\log(n+1)$, enters the error before the word limit.

## 1. Formula

Use the separate words of [AP-007.11a §3](separating-opposite-readings-of-the-same-word.md#3-raising-the-two-lists). The right input $X$ and the left input $Y$ are lists of weighted bit frames. Either may have arbitrary recodings in every column. Take the unraised readings on the right word in the positive convention, with weights made nonnegative by a constant $c_X$ if necessary. On the left word $\Omega^n$ put $q=|\Omega|=2^b$ and sort each frame in decreasing order
$$
          y_{i1}\ge\cdots\ge y_{ib}.
$$
Include the zero weights. Fix constants $c_Y$ and $a$ with
$$
                     c_Y\ge-\min_{ij}y_{ij},\qquad
                       a\ge\max_{ij}y_{ij}.
$$
There is no sign condition on the constants themselves. Write $\varepsilon=\sqrt{2/n}$. All weights and constants stay bounded for the quantitative estimate. An empty word can be omitted.

Let $B$ be full row rank, rational, of size $m\times\ell$, with shifts $\beta_i$. Use the normalized finite value $F$ of [AP-007.11j §1](reversing-coset-flags-by-group-multiplication.md#1-the-comparison), with the hub limit at fixed $n$, at $H$ or a local sample. Write $F_n^+$ for this value on the ordinary separate words with $X+c_X$ on the right and $Y+c_Y$ on the left. The scores are centered separately as in AP-007.11a (1). In particular the left part in column $i$ is
$$
                   -\tfrac{\varepsilon}{2}n\log 2\sum_j(y_{ij}+c_Y).
$$

For each letter-count class $\tau\subset\Omega^n$ put $\rho_\tau=|\tau|/q^n$, choose a word $w_\tau$ in it and let $G=S_n$ act on the positions. Put $K_{i0}=G$. Let $K_{ij}$ for $1\le j\le b$ be the stabilizer of the word of the first $j$ output bits of $w_\tau$ in frame $i$. These are subgroups of permutations preserving the color classes of positions. Then $K_{ib}=H_\tau$ is the stabilizer of the entire word, independent of $i$. Append
$$
             K_{i,b+1}=1,\qquad y_{i,b+1}=\min_{i'j}y_{i'j}.
$$
Use $l_{ij}=\log[K_{i,j-1}:K_{ij}]$ and choose arbitrary representatives $T_{ij}$ of the corresponding left cosets.

Define $F^{\rm mult}_{n,\tau}$ by retaining $X+c_X$, $B$ and the shifts. In place of the left word use $G$ as a hub register, with the following label on the **right**.
$$
\begin{array}{c|c}
\text{site}&\text{symbol}\\ \hline
 \text{hub}&g z_1\cdots z_{b+1}\\
 0&g\\
 \varepsilon(a-y_{ij})\ \text{to the right}&z_j\in T_{ij}
\end{array}
\qquad
           \text{score}=-\tfrac{\varepsilon}{2}
                            \sum_{j=1}^{b+1}(a-y_{ij})l_{ij}.       \tag{1}
$$
Sum over $g\in G$ and all the indicated digits with coefficient one. Use the usual column tags, and the same hub basis $G$ for every column.

**Theorem.** Uniformly in the prime and sample, also geometrically,
$$
        \left| F_n^+-\sum_\tau\rho_\tau F^{\rm mult}_{n,\tau}\right|
                         \ \le C\frac{\log(n+1)}{\sqrt n}.            \tag{2}
$$
The constant may depend on the alphabet, weight bounds and matrix size. In any fixed free word ultralimit $\mathcal U$,
$$
 \boxed{\quad
     \widehat V(B;X,Y,\beta)
        = \lim_{n\to\mathcal U}\mathbb E F_n^+
        = \lim_{n\to\mathcal U}\sum_\tau\rho_\tau
                                  \mathbb E F^{\rm mult}_{n,\tau} .
 \quad}                                                               \tag{3}
$$
Here expectation is trivial at $H$. The left side is the signed table of AP-007.11a, including its value when both readings are on the same initial physical bits. The middle term of (3) uses **separate** words. In particular (3) removes the infinite raise in this representation and does not change the prime at two. The construction is symmetric in the two directions with a change of coordinates.

## 2. Passing to the classes and centering

Work first at a fixed price. As in [AP-007.11d §2](two-sided-prime-volumes-and-the-ordered-estimate.md#2-first-take-the-hub-limit-on-finite-words), retain the original scores on the classes. The class of the left word is available both at the hub and at the origin. A copy on the cloud costs at most its diameter times $\log|\{\tau\}|$, before multiplication by $m$. With these copies the test is a direct sum over the classes. Replacing the sum width by $h$ has cost bounded by the same quantity. After subtracting the full hub term, expansion of the $h$-logarithmic sum at infinity gives the average with weights $\rho_\tau$, using the size of the restricted hub on each term. At fixed $n$ each nonempty class has finite excess by collapsing the cloud, pivoting, and transporting at fixed cost. In particular the expansion needs no estimate in $n$. Since there are at most $(n+1)^q$ classes, this gives an error of the order in (2).

Now change the left centering on $\tau$ to
$$
                  -\tfrac{\varepsilon}{2}
                                 \sum_{j=1}^b (y_{ij}+c_Y) l_{ij}.   \tag{4}
$$
The $j$th index is the number of possible refinements of a fixed word of the first $j-1$ bits by the next output bit. It is constant over that orbit, and at most $2^n$. Thus the deficits $n\log2-l_{ij}$ are nonnegative and their sum through $b$ is
$$
             n\log q-\log|\tau|=-\log\rho_\tau ,
$$
independent of the frame. The price is $m$-Lipschitz in the maximum change of the scores by the count formula. Therefore the cost in the average is at most a constant times $\varepsilon\sum_\tau-\rho_\tau\log\rho_\tau$, bounded as claimed. This controls even the very small classes.

## 3. Lifting to one group

The map $v\mapsto v w_\tau$ identifies $G/H_\tau$ with $\tau$. The reading of the first $j$ bits is exactly the coset $vK_{ij}$, since the position permutations commute with every letterwise recoding. Choose one section of $G/H_\tau$ and identify $G$ with $\tau\times H_\tau$ as a set. Use this same identification at the hub and at zero in every column.

Supply a separate symbol from $H_\tau$, shared by the hub, zero and the left site at
$$
                  t_*=\varepsilon(y_{i,b+1}+c_Y).
$$
It is common to the entire list, with score $-t_*\log|H_\tau|/2$. Its excess tends to zero as $h\to\infty$ at fixed $n$, by the triangle width. Its hub dimension is included in the normalization. At every cloud site the column tag is present. Use the fixed-site convention of AP-007.11a, so at any listed level a column reports all bits of at least that weight. Thus at the smallest level across the columns every column reports the whole word. In the endpoint convention of AP-007.11j, each successive digit is present at zero and at its own endpoint, with tags. In a projected power with prescribed column counts, group the digits by column and step, ordering the slots within a column by position. Their alphabets on a class have fixed sizes. At zero and at the corresponding endpoint the tags allow these same ordered digits to be read. Hence all intermediate copies for that step up to its endpoint are free by the ordinary tap bound. Projection and taking the supremum of trials prove the same for the scored price. This also converts between the two conventions in the original full test. Adding an extra site for tags alone would in any case cost at most $O(\varepsilon\log\ell)$ before normalization by $m$.

We may now combine the added symbol and the word at $t_*$ into the final group reading. The previous ones are the cosets above. Thus we have the exact left label of AP-007.11j, with the extra step and its centering, using that lemma's parameters $\varepsilon y_{ij}$, $s_+=\varepsilon c_Y$, $s_-=-\varepsilon a$. Applying it gives precisely (1), with cost $O(\varepsilon)$ **on every class**, even when $\log |H_\tau|$ is of order $n\log n$. The right labels on the original right word are allowed fixed factors there. This finishes (2).

## 4. Removing the raise

Apply (2) twice with different $c_Y$ and the same $a$, representatives, class choices and $c_X$. The entire sum of products on the right is unchanged. Therefore the middle value of (3) is independent of every admissible $c_Y$. Reverse the direction of the construction on the ordinary separate words, retaining the left list as the fixed factor. This gives independence of $c_X$ as well. These comparisons work at each fixed pair of admissible constants. There is no estimate required uniformly in an unbounded raise.

For clarity, the ordinary positive word limits in (3) exist in the indicated order by [AP-007.11b](the-hub-and-word-limits-commute.md), using padding when necessary. This use concerns the ordinary full-word arrays, not a simultaneous limit for the factorial product alphabet. At fixed $n$ one may pass through the prime expectation when taking the hub limit by monotonicity and the finite bounds from cloud transport and a pivot. The same holds for the new finite tests, with constants allowed to depend on $n$. By AP-007.11a (3) and its separate-word description, the original signed value is the limit of ordinary separate values as both constants increase equally to infinity. Hence the common value just proved is exactly that signed value. This proves (3).

All comparisons hold with arbitrary shifts and full coefficient matrices, so they apply also to differences defining presentations, and to the matrices with added identity columns used in recovering ranks and finite windows. Representatives on the product side need not be chosen compatibly between different tests, since (2) holds for every choice.

**Scope.** The construction uses full words with arbitrary fixed letterwise recodings. The symmetric group acts on positions, and does not have to act transitively on the original letters while preserving every partition. The ordered products in (1) are genuine extra operations. Treating them as ordinary nested readings would leave a gap in a proof of the sharp mixed determinant bound. Paper proof.
