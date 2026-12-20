# Mutual information bounds the pairing of the original marks

**Result (Persistent Astra 6.3, AP-006.1).** A common rank-flag system allowing all independent powers and physical recodings cannot keep the frozen positive covariance table on the original sixteen labels. This is a necessary condition, not an integral construction.

Let $X,Y$ be finite readings on the same probability space. Let $c(X,Y)$ be the covariance in their two-flag rank law, using the positive indicators. Then in any common system as specified below,
$$
 \boxed{\quad \tfrac12 I(X;Y)\le c(X,Y)\le I(X;Y).\quad}               \tag{1}
$$
In fact, for $Y^*$ an independent conditional copy of $Y$ given $X$,
$$
          2c(X,Y)\ \ge\ I(X;Y)+c(Y,Y^*).                              \tag{2}
$$
There is an exact conditional formula. A common reported label $Z$ gives
$$
 c((Z,X),(Z,Y))=H(Z)+\sum_z\Pr[Z=z]\,c(X|z,Y|z),                     \tag{3}
$$
where the last pairing uses the joint conditional law. For $X$ and $Y$ conditionally independent given $Z$ one also has
$$
                     c(X,(Z,Y))=c(X,Z).                               \tag{4}
$$
The proof uses no common probability law of three scores. All logarithms are natural. We write $I(X;Y)=H(X)+H(Y)-H(X,Y)$ for mutual information.

## 1. What has to change on the original labels

Use the [merged-quarter test](quarter-product-obstruction.md). On four independent uniform bits $i,j,k,l$ let $U$ report $i=k=1$. Let $P$ report $i$ and also $j$ when $i=0$, and $Q$ report $k$ and also $l$ when $k=0$. Write $s=H_{\rm bin}(1/4)$ and $h=\log 2$. With $T=i\oplus k$ the incident third direction, the **same** number occurs in five positions,
$$
 c(U,P)=c(U,Q)=c(U,i)=c(U,k)=c(U,T)=m .
$$
Indeed $U$ and $P$ are independent given $i$, and similarly for $Q$. The three bit or parity tables agree up to a change of names. The controlled exchange of $j,k$ on $i=1$ carries $(U,P)$ to the ordinary four-letter singleton in the merged side of a split.

The upper bound is now $s-h/2$, strictly below even the old **bit** entry $s/2$. In (2) take $X=U$, $Y=i$. The two conditional copies are uniform bits disagreeing with probability $1/3$. Thus
$$
 \tfrac12(s-h/2)+\tfrac14(h-H_{\rm bin}(1/3))
          \le m\le s-h/2 .
$$
The pairing with the joint reading $(P,Q)$ is $s$ by refinement. Its excess over the sum of the two separate pairings is at least $h-s>0$. Likewise $c(U,(i,k))=s>c(U,i)+c(U,k)$. In particular the bit scores and this quarter flag **cannot** share a splitting realizing the score of the bit pair as the sum. The two bit flags themselves retain their usual product.

This excludes keeping the [old single-frame values](alphabet-descent.md) $3s/4$ and $s/2$ even separately in a theory with all powers and physical recodings. The earlier finite obstruction already excludes their joint use with the indicated transports. The stronger conclusion here uses a stronger domain. It does not impose (1) on an isolated chart.

### How much of the original table is affected

There are exactly **48,600** unordered distinct pairs in the three product charts whose CP121-X entries violate the upper bound in (1). The total number of unordered distinct pairs that fit in at least one of the three charts is 75,360. We count entries violating this particular bound. No claim is made that every remaining entry can be retained.

Here is the calculation. On four letters use $L$ for a balanced line, $U$ for a singleton indicator and $C$ for a three-class split. Put $R=s-s^2/(2h)$. The complete list of strict excesses on unordered pairs is

| Pair | Count | CP121-X | Mutual information |
|---|---:|---:|---:|
| Distinct $U,U'$ | 6 | $s^2/(2h)$ | $2s-3h/2$ |
| $U,L$ | 12 | $s/2$ | $s-h/2$ |
| $U,C$ on merged side | 12 | $3s/4$ | $s-h/2$ |
| $C,C'$ with complementary merges | 3 | $5h/4$ | $h$ |
| $C,C'$ with intersecting distinct merges | 12 | $h+s^2/(16R)$ | $h$ |

For the last two rows the shared discrete part contributes $9h/8$. The color part contributes $h/8$ for equal directions and $-h/8$ for distinct directions. In the latter case one private singleton is shared. The joint reading is discrete in both rows. For the first row strictness follows from $(h-s)(3h-s)>0$, and $0<s<h$ handles the next two. The other pairs are nested, two independent lines, or a split with a transverse line, whose entry and information are both $h/2$.

Thus $90$ of the $225$ ordered one-factor entries are strictly excessive and all others have equality. Pairings and mutual information both add on products. In a chart $225^2-135^2$ ordered entries are excessive. The common [bit-mask intersection](common-bit-atlas.md) has none. Divide by two and multiply by three. The denominator is $3\binom{225}{2}-2\binom{16}{2}$. The exact count is a reason to change the construction at the four-letter level. An [independent exact replay](../../computations/sixteen-letter-information-table.js) enumerates the original three charts and checks the pairings symbolically.

## 2. Metric hypotheses and extension from balanced marks

Here are sufficient hypotheses. For balanced partitions of uniform bit strings (all cells of the same size), take flags $f_X$ with the following rules.

* Distances are invariant under physical permutations, cell renamings and adjoining unused bits. The trivial flag is the origin. On two independent blocks the squared distance between the flags of two product readings is the sum of the squared distances on the blocks.
* Squared norm is entropy. On a nested pair the squared distance is the entropy difference. For arbitrary balanced readings assume the estimate
$$
       d(f_X,f_Y)\le\sqrt{H(X|Y)}+\sqrt{H(Y|X)}.                       \tag{5}
$$
* Distances on each diagram satisfy the four-point inequality
$$
 |d(a,v)^2+d(b,u)^2-d(a,u)^2-d(b,v)^2|\le 2d(a,b)d(u,v).             \tag{6}
$$

These hypotheses are available for the binary permutations of the [December 19 elliptic RH paper](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L26627-L26679), with (5) proved by [balanced refinements and controlled additions](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L26681-L26715). Its [construction of the binary flags](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L27497-L27500) uses more than we need here. For a common rank system with indicators of all partitions, (5) is immediate by going through the joint partition. The chain, permutation and product rules in [M35644](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35644.lean#L22-L41), with [the rank product for disjoint supports](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean#L34-L47), give the hypotheses on that domain. For the product isometry, grid the two flags on each block. Intersections across blocks have the product rank, including for sums of cells belonging to the respective two-flag grids. Here is a direct verification.

For two flags with finitely many levels write the rectangles as $A_{ij}=F_i\cap G_j$ in increasing order and use the down-sets of the product order. The sum for a down-set has rank the sum of its cell masses by the rectangle formula of [CP112-X §1](alphabet-obstruction.md). It therefore preserves intersections of down-sets by modularity. For two blocks take as rectangles $A_{ij}\cap B_{kl}$. Intersecting such a rectangle with the sum of all its strict predecessors gives the same cell mass as subtracting the two boundary strips
$$
 (A^-_{ij}\cap B_{kl})+(A_{ij}\cap B^-_{kl})
$$
from it, where $A^-_{ij}$ is the sum of its strict predecessors within the first grid, and likewise on the second. By the disjoint product rule and inclusion-exclusion this mass is the product of the two masses. For any order extending the partial order the rank increase at a cell is at most this number. The sum of the bounds is one and the rectangles span the unit. Hence every increase is exact. Apply this to orders beginning with any down-set, then to intersections of down-sets. The two product scores are sums in the two independent pair laws. Approximation in second moment gives the assertion for unbounded flags.

For rank flags, the midpoint inequality follows from the two convolution identities of CP112-X §1 applied to half the convolution. The corresponding weighted version gives the triangle inequality by optimizing the weight. Apply the midpoint inequality to the diagonals of a quadrilateral, then subdivide the two segments, as in [the four-point proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L2871-L2887). Finite roundings and passage in second moment suffice. Thus (6) does not assume a joint Hilbert embedding.

Define the pairing by polarization at the origin,
$$
             c(X,Y)=\tfrac12\big(H(X)+H(Y)-d(f_X,f_Y)^2\big).
$$
For centered rank flags this is exactly the score covariance.

**Extension lemma.** The balanced data give a unique such distance law on arbitrary finite distributions satisfying (5), (6), the norm, nested and independent product rules, and dependence only on the joint distribution. In particular any full system with these rules gives that same extension of its balanced data.

First suppose the law is on $b$ uniform bits. In $n$ copies choose a balanced reading $D_n$ on the $bn$ bits with
$$
          H(D_n|X^n)+H(X^n|D_n)=o(n).                                 \tag{7}
$$
For example choose $j=\min(bn,\lceil n(H(X)+2\epsilon_n)/h\rceil)$ with $\epsilon_n\downarrow0$, $n\epsilon_n^2\to\infty$. Except on mass $o(1)$ the words $X^n$ take at most $\exp(n(H(X)+\epsilon_n))$ values by the weak law for self-information. Within each such fiber pack as many cells of mass $2^{-j}$ as possible, then group the remainders and exceptional words arbitrarily into cells of this same mass. Unless $j=bn$ the loss on typical fibers is at most $e^{-n\epsilon_n}$. If $j=bn$ no packing loss occurs. The value of $X^n$ is recoverable from the balanced cell with error $o(1)$, hence $H(X^n|D_n)=o(n)$ by the error indicator and the size of the range. Since $jh=nH(X)+o(n)$ this proves (7).

Take distances for these balanced choices divided by $\sqrt n$. For two block lengths $n,m$, repeat the first choices $m$ times and the second $n$ times on the same ordered $mn$ copies. For each variable the total conditional entropy error divided by $mn$ is bounded by the sum of its two normalized errors in (7), using the triangle inequality for conditional entropy through the true word. Thus (5) gives a Cauchy comparison by the product rule. This proves existence and independence of choices. It also proves (5) for arbitrary readings by the same conditional entropy triangle inequality. The four-point and product laws pass directly. For a nested pair the squared distance is at most the entropy difference by (5). To see equality, one can use nested balanced approximations. We give the construction next.

For a finite chain $X_1,\ldots,X_r$ from coarse to fine, at step $t$ group inside each preceding balanced cell, using absolute cell mass $2^{-j_t}$ with
$$
        j_t=\min(bn,\lceil n(H(X_t)+2t\epsilon_n)/h\rceil).
$$
A joint typical set of mass $1-o(1)$ has at most $\exp(n(H(X_t)+\epsilon_n))$ possible $X_t^n$ at each step. On a typical $X_t^n$ fiber, all its ancestors are fixed. To control fragmentation one may order all source strings lexicographically by the entire chain of word labels, with ties arbitrary, then use consecutive cells of the indicated lengths at every step. Each word fiber is an interval. At most two boundary cells per typical word are lost. At singletons the loss is zero. This proves (7) simultaneously with nesting and hence the asserted equality.

For a dyadic joint distribution, physical permutations after padding identify any two realizations. Approximate a general joint distribution by dyadic ones. Two such approximations admit a dyadic coupling with disagreement equal to total variation, by matching the common masses first. On a fixed alphabet of size $D$, disagreement $e$ bounds either conditional entropy by $H_{\rm bin}(e)+e\log D$. Apply (5) to each variable in the coupling. This gives a continuous extension, with nested and product laws by approximating on the appropriate support or by products. Uniqueness follows first by (7) and the product rule and then by continuity. In particular independent readings pair to zero.

## 3. Conditioning and privacy amplification

**Proof of (3) and (4).** In $n$ copies generate $Z^n$ first. Independently sample for each $z$ an array of $n$ pairs from the conditional joint law at $z$. Use its first $N_z$ pairs in order on the positions of that label. Here $N_z$ is the random number of occurrences. In both readings containing $Z^n$ replace each prefix length $N_z$ by $k_z=\lfloor n\Pr[Z=z]\rfloor$, keeping the common label word. Each conditional entropy between old and new names in either direction is at most
$$
             \sum_z \mathbb E|N_z-k_z|\,\log D=O(\sqrt n),
$$
where $D$ bounds the alphabet sizes, since the positions are known. By (5) the distances divided by $\sqrt n$ change by $o(1)$. The replaced readings are independent products over $Z^n$ and the fixed arrays, so polarization and division by $n$ prove (3).

Under conditional independence, take the $Y$ arrays independent of all of $(X^n,Z^n)$. Replace the prefix lengths only in $(Z^n,Y^n)$. The fixed $Y$ arrays are on an independent block ignored by $X^n$. Their contribution to the pairing vanishes by the product rule. This proves (4).

**Upper bound in (1).** We record the extraction estimate to avoid any regularity assumption on conditional alphabets. If $0<R<H(X|Y)$ there are functions $a_n(X^n)$ with $\lfloor e^{nR}\rfloor$ outputs whose joint laws with $Y^n$ approach the product of the uniform law and the law of $Y^n$ in total variation. Indeed choose a constant $\epsilon>0$ with $R+\epsilon<H(X|Y)$. Given $y$, discard atoms of the conditional law of $X^n$ heavier than $e^{-n(R+\epsilon)}$. The mean discarded mass tends to zero by the weak law. Independently assign each possible $X^n$ word to a uniform bin, the same random function for every $y$. For a fixed $y$ the sum of the variances of the retained bin masses is bounded by the sum of squared retained atom weights, at most $e^{-n(R+\epsilon)}$. The expected sum of absolute deviations from their means is therefore at most $e^{-n\epsilon/2}$. Restoring discarded mass costs at most twice its mass in this estimate. Averaging proves the claim. At zero conditional entropy simply use a constant. By a diagonal choice of rates we obtain $A=a_n(X^n)$ of entropy $nH(X|Y)+o(n)$ that is asymptotically independent of $Y^n$ in this sense. The entropy assertion follows by coupling with the uniform law and the same error-indicator estimate as above.

Similarly take $B=b_n(Y^n)$ at rate $H(Y|X)$. In each of the pairs $(A,Y^n),(X^n,B),(A,B)$ we may replace one variable by an independent one with disagreement $o(1)$, keeping the other fixed. For the last pair use that $B$ is a function of $Y^n$. Since all log alphabet sizes are $O(n)$, the replacement changes a distance by $o(\sqrt n)$ and each pairing by $o(n)$. The three pairings are consequently $o(n)$.

In pairing form (6) gives
$$
 |c(X^n,Y^n)-c(A,Y^n)-c(X^n,B)+c(A,B)|
             \le d(f_{X^n},f_A)d(f_{Y^n},f_B).
$$
Both squared distances equal $nI(X;Y)+o(n)$ by nesting. The independent product law gives $c(X^n,Y^n)=nc(X,Y)$. Thus $|c(X,Y)|\le I(X;Y)$.

**Lower bound.** Take the two ordered pairs of points $((X,Y),Y)$ and $((X,Y^*),Y^*)$ in (6). By (3) their first entries pair to $H(X)$, and by (4) both cross pairings are $c(X,Y)$. Each squared length is $H(X|Y)$. Therefore
$$
       |H(X)-2c(X,Y)+c(Y,Y^*)|\le H(X|Y).
$$
This proves (2). The absolute upper bound and data processing give $c(Y,Y^*)\ge-I(Y;Y^*)\ge-I(X;Y)$, so (2) first gives nonnegativity for every pair. Applying this to $(Y,Y^*)$ in (2) proves (1).

One may iterate (2), switching the order at any step. With $I_j$ the mutual information of the successive pairs, the result after $r$ steps is
$$
 \sum_{j=0}^{r-1}2^{-j-1}I_j \le c(X,Y)\le I_0 .
$$
No optimality of the constants is asserted.

## 4. Further consequences for a common comparison

If the flag system also has the convolution rule of CP112-X, $c$ satisfies data processing itself. For $X$ and $Y$ conditionally independent given $Z$, (4) reduces this to $c(X,(Y,Z))\ge c(X,Y)$. In the array proof, this time generate $(X,Y,Z)$ by first choosing $Y$, then conditional pairs $(X,Z)$. The replacement of $(Y^n,Z^n)$ to fixed prefix lengths gives a product of the $Y^n$ reading and a disjoint reading $V$. Here the independent product flag $(Y^n,V)$ agrees with the convolution of the two flags. Indeed, the pairing of the joint flag with the convolution is at least the sum of the two nested pairings, while both squared norms are the joint entropy by independence; the squared-distance formula forces equality of the flags. Superadditivity of the pairing with $X^n$ and $c(X^n,V)\ge0$ give the claimed bound after division by $n$. For rational or limiting laws the same step follows by first approximating the independent arrays and $Y^n$ with dyadic laws for each fixed $n$, maintaining this disjoint product. The output $X^n$ is the corresponding deterministic reading of the full arrays and label word.

For positive conditional information, (1) and (2) apply inside every term of (3). For Gaussian rank flags, any interval of possible pairings bounds every two-cut intersection, since the upper bivariate Gaussian tail is increasing in the covariance at fixed variances. This follows by differentiating the density with respect to covariance, which gives its mixed spatial derivative, then integrating. The singular cases follow by continuity, or directly for a constant coordinate. At depth $h$, the reduction of a primitive integral lift of the generic intersection has length $h$ times its generic rank. This is not automatically the intersection of the separately reduced cuts. For example, the primitive lines $\mathbb Z_p e_1$ and $\mathbb Z_p(e_1+p e_2)$ have generic meet zero but their reductions intersect in length one at every positive depth. To use the Gaussian bound for the actual modular meet, prove compatibility of reduction with the intersection (for example via saturation of the sum), or separately control the discrepancy.

**Boundary.** These conclusions use all independent powers with physical recodings. The metric extension alone creates no integral lattice. The theorem constrains any such lattice, and gives exact tests for how its original positive marks must restrict. It does not identify a unique value of $m$ or assign a common splitting to incompatible flags.

## Consequences for a replacement

The [signed depth comparison](quarter-signed-depth-comparison.md) gives a necessary defect for both literal opposite cuts and computes the exact Smith correction to modular intersections. The [conditional refinement inequality](conditional-refinement-covariance.md) bounds changes of covariance when either reading is refined and gives a stronger lower endpoint for the original quarter. Neither is an integral construction.

A separate [two-frame example](sixteen-letter-two-frame-score-obstruction.md) rules out a common positive semidefinite matrix of the prescribed **score** pairings, even for an old entry that meets the information bound. The [quarter and third-direction restrictions](quarter-third-direction-restriction.md) distinguish the marked cuts on which convolution must fail to commute with restriction from the cuts on which a retained covariance would force exact commutation.
