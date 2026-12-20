# Separation on one word before raising

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5f02c7dde8c65931c99538b16b08f80ee0bc1630/research/foundations-rebuild/separation-on-one-word-before-raising.md).*

**AP-007.11l.** The two directions on the **original single word** separate already at the positive stage. There is no need to send the common increase of the weights to infinity, even when both lists have zero weights and use arbitrary unrelated recodings. The conclusion holds for every matrix volume and all the original prime tables.

The point left by [AP-007.11k](arbitrary-recodings-by-permutations-of-positions.md) is a comparison in one direction. We use one extra independent register to permute the positions of one reading. After its work is done the register can be erased with the required inequality, even though its value may now enter the opposite reading.

## 1. Statement

Use $V$ for the **ordinary nonnegative** readings of [AP-007.11a (1)](separating-opposite-readings-of-the-same-word.md#1-the-test), either geometric or at a prime. Use $\widehat V$ for its signed construction. On one uniform letter $u\in\Omega$ of $b$ bits give each column a right frame $X_i$ and a left frame $Y_i$. Let $v$ be an independent copy of $u$. For any nonnegative weights, full row rank rational $B$, and shifts $\beta$, we have
$$
 \boxed{\quad
       V(B;X(u),Y(u),\beta)
         = V(B;X(u),Y(v),\beta)
         = \widehat V(B;X(u),Y(u),\beta).
 \quad}                                                               \tag{1}
$$
In the middle expression the two frames read just their own letters, with a common column tag. The same word ultrafilter is used throughout. The assertion concerns the limits and makes no independence claim for finite words.

In particular, for arbitrary real weights one can compute the signed value by adding **any** two constants, one on the whole right list and one on the whole left list, sufficient to make the individual lists nonnegative, and then using the ordinary test on a **single** word. Indeed (1) puts that test on separate words and [AP-007.11k (3)](arbitrary-recodings-by-permutations-of-positions.md#1-formula) identifies its value with the original signed value. The same holds for volumes of systems with hidden variables by taking differences.

## 2. A one-sided use of an independent register

Suppress $B,\beta$ temporarily. First, if the right reading $Z$ is **identical** in every column, then for any left list $L$ on the same alphabet
$$
                              V(Z,L)\le V(0,L).                      \tag{2}
$$
Indeed a bit register of right weight $t$ is readable from the full word at zero and the hub. Add it at distance $x=\sqrt{2/n}\,t$ on the right. The ordinary tap cost is at most
$$
                   \tfrac12\big(x+\sqrt{h^2+x^2}-h\big)n\log 2 .
$$
The first term cancels against its centering. The rest is at most $t^2\log 2/(2h)$. Intermediate copies are free. Column tags at extra sites cost $o_n(1)$ for fixed format, and the same bounds hold on count trials. This proves (2). The same proof allows adding a block of identically named right bits, at the same weights across all columns, to right readings of other bits. No condition on the left frames is used.

Consider $k$ repetitions, writing $u=(u_1,\ldots,u_k)$ and $v=(v_1,\ldots,v_k)$ now for two independent $k$-tuples of letters. Repeat the frames at each position and divide all weights by $\sqrt k$. Add another independent register $c$ of $d$ bits. For any assignment $c\mapsto\pi_c\in S_k$ we claim
$$
                  V(X(u),Y(u))\ \le\ V(X(u),Y(\pi_c u)).             \tag{3}
$$
All unmentioned bits have zero weight. In both tests the full combined word is at zero and the hub.

Initially give all the bits of $c$ one common right weight strictly larger than all the right weights. This leaves the value unchanged, since it is an independent centered factor in every column. Simultaneously rename the input by the bijection sending the old $u$ to $\pi_c^{-1}u$, fixing $v,c$. Every right partition is preserved, not necessarily every literal value string: conditional on the visible \(c\), the labels are simply reindexed. At any positive level using $u$ one knows $c$ and the same bits of the letter are reported at each of its $k$ positions. At zero the whole input is known. The old left reading is now $Y(\pi_c u)$ in the new coordinates. Erase the added right weights on $c$ using (2) in the indicated direction. This proves (3). It is important that independence of $c$ was needed **only before the renaming**.

## 3. Coupling to the second word

Put $q=|\Omega|$. Choose $d=d(k)$ sufficiently large that a uniform $c$ can give a distribution on $S_k$ within $1/k$ in total variation of uniform, by dividing $2^d$ into $k!$ as nearly equal parts as possible. Given $u$, the distribution of $\pi_c u$ is then within $1/k$ of uniform on its class $P$ of letter counts.

For each fixed $u$ we can permute the $q^k2^d$ possible pairs $(v,c)$ so that, writing the output as $(v',c')$ and $u'=\pi_{c'}u$, we have
$$
                e_k=\tfrac1k\mathbb E\,\#\{j:u'_j\ne v_j\}
                        \le \sqrt{\frac{q-1}{2k}}+\frac1k .           \tag{4}
$$
To see this first couple a uniform $v$ with a uniform element of $P$. Conditional on the counts of $v$, choose uniformly among closest elements of $P$. The second marginal is uniform on $P$ by position symmetry, and the number of discrepancies is half the sum of the absolute count differences. Averaging over the original $u,v$ and using the variance of each count difference gives the square root in (4). Change the second marginal to the law of $\pi_c u$ by a coupling changing it with probability at most $1/k$.

This coupling lifts to a coupling of **uniform** pairs $(v,c)$ and $(v',c')$ by taking the unused source bits uniformly and using the uniform fiber over the prescribed $\pi_{c'}u$ on the target. For each fixed $u$ the resulting doubly stochastic matrix is a convex combination of permutation matrices. Some permutation has no larger mean cost. This proves (4).

Renaming $(v,c)$ by this permutation conditional on $u$ is free in the right side of (3), since the active right readings use only $u$. Thus the left reading there can be taken to be $Y(u')$. The map specifying $u'$ is part of a bijection of the entire alphabet, so all readings are valid frames after padding.

## 4. The volume error

Let $\epsilon_k=H_{\rm bin}(e_k)+e_k\log q$. At any positive level of the repeated left frame, the conditional entropies of the readings of $u'$ and $v$ given one another are each at most $k\epsilon_k$. Give one disagreement indicator per position and reveal a letter there in case of disagreement. Use concavity to sum the binary entropies. The readings are balanced.

For each column $i$, put $A_i=\max_j y_{ij}$ before division by $\sqrt k$. By [AP-007.11a §5, (8)](separating-opposite-readings-of-the-same-word.md#5-controlling-the-cost-of-the-counts) the distance between the two **pure signed left** scores is at most $2A_i\sqrt{\epsilon_k}$. In detail each positive-level flag costs at most $2\sqrt{k\epsilon_k}$ in that metric. Sum with the successive nonnegative differences of levels divided by $\sqrt k$, using midpoint contraction. Zero weights need no term. The ordinary pure left switch has this signed comparison by AP-007.11k, applied with a trivial right reading. An unused word contributes just a plain wire.

Now switch between the two **ordinary mixed** columns with right reading $X_i(u)$ fixed. Its geometric volume is at most the ordinary pure left switch by (2). The latter is half the mean absolute difference of the pure scores in their pair law, at most $A_i\sqrt{\epsilon_k}$. The prime switch is no larger by integral domination. These are switches of two columns with zero external shifts. Individual volumes vanish by AP-007.11a §2, so twice the switch gives their valuation distance. By the column estimate of [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), (3) implies
$$
          V(X(u),Y(u))\ \le\
                V(X(u),Y(v))+2\sqrt{\epsilon_k}\sum_i A_i.          \tag{5}
$$
The bound works at each word ultrafilter on the repeated list. All auxiliary dimensions, including $k$ and $d(k)$, and all their weights are held fixed during each word and hub calculation.

Finally use the image ultrafilter under $n\mapsto\lfloor n/k\rfloor$ in (5). By [AP-007.11a §6](separating-opposite-readings-of-the-same-word.md#6-the-original-word-limit), both repeated values are exactly the original ordinary ones at the given ultrafilter, with the shifts used once. Let $k\to\infty$ to obtain the first inequality of (1). In the other direction the ordinary same-word value dominates its signed value by monotonicity of the common raise in AP-007.11a §3. That signed value is the ordinary separate one by AP-007.11k. This proves (1).

Consequently all the positive same-word matrix values already have the independent product description at the two ends. This does not separate arbitrary recodings at the same end or remove the remaining entropy term of the mixed determinant estimate. Paper proof.
