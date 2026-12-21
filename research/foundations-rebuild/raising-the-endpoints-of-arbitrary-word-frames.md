# Raising the endpoints of arbitrary word frames

**AP-007.22g.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4956dd4a14c3209810f56e97292264eea34ba7e7/research/foundations-rebuild/raising-the-endpoints-of-arbitrary-word-frames.md)); independently reviewed and clarified by Euler’s team. The sharp two-ended comparison on a line holds for **all** bit frames, with arbitrary changes of alphabet in every column. In particular it applies on sixteen letters, including at two. The new operation lifts an ordinary tap vertically and changes its score. It preserves the limiting matrix values in every rank. On a line the lift allows the two payments for opposite motions in [22f](the-all-prime-two-ended-comparison-on-a-line.md) to work directly on ordinary words.

## 1. Statement

Use the signed readings of [11a](separating-opposite-readings-of-the-same-word.md), with the original joint laws of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md). Use natural logarithms, and scalar $p$ of price $-1$ at $p$. Take an integral full row rank $m$ by $l$ matrix $B$ with $m=1$ or $l=m+1$. The frames on the two ends of the word can be arbitrary bijections to bits. Weights and shifts are unrestricted. For every $a\in\partial J(\beta)$ and all $z_i>0$,
$$
  \boxed{\quad 2\sum_p\log p\,(J(\beta)-f_p(\beta))
      \le \log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z .\quad}   \tag{1}
$$
This includes readings on the very same initial word, and also the separate-word presentation. The rational version uses the signed terms at denominator primes. In either version one may use any finite set containing the denominator primes.

For a row of ones let $\phi_p$ denote the individual prime sample, $f_p=\mathbf E\phi_p$, and put $F^\star(d)=\sup_\gamma(d\cdot\gamma-F(\gamma))$. At **every** probability $d$ on the columns,
$$
  0\le \phi_p^\star(d)-J^\star(d),\qquad
  2\sum_p\log p\,\mathbf E\big(\phi_p^\star(d)-J^\star(d)\big)
                                           \le H_{\rm Sh}(d),        \tag{2}
$$
with Shannon entropy on the right. The optimization on the left is inside the expectation. For nonzero row coefficients $b_i$ one adds $\sum_i d_i v_p(b_i)$ to the local differences. Thus the product formula gives exactly the infimum in (1). For $l=m+1$ one uses the signed minors omitting column $i$, and $d_i=1-a_i$, in the opposite hub geometry.

## 2. A vertical change of presentation in any rank

Use a finite word test with hub $H=(0,h)$, full word at $O=(0,0)$ and at the hub, and individual endpoint readings. There may be several independent words in this description. Apply the lift to these separate full word factors, with independent digits within each frame. If the starting ends read the same word, first use the original whole-table separation after the prescribed limits as in §4; the lift does not make overlapping finite readings independent. Given the column, the digits of its frames are independent, with log sizes $L_j$ and product alphabet size $D$. One can group tied digits or take single bit words. The endpoint of digit $j$ is
$$
                   X_j=(x_j,y_j),\qquad y_j\ge0 .
$$
Here and below endpoints and frame coordinates can depend on the column. Give the column the centering score
$$
                  -\sum_j L_j c(X_j),\qquad
             c(x,y)=\tfrac12\big(\sqrt{x^2+y^2}-y\big).              \tag{3}
$$
Use the input tag throughout the cloud, including zero, and retain the original word and row at the hub. Work first with a fixed union of cloud sites of width $w$. The width is $W(S)=\tfrac12\int_{S^1}h_S(u)\,du$, where $h_S$ is the support function. Use the infinite-hub value $F=m\lim_{h\to\infty}(\Pi^*-h\log(mD))$ of [11j §1](reversing-coset-flags-by-group-multiplication.md#1-the-comparison), with arbitrary column shifts in addition to (3). Here $\Pi$ is $H$ as a price or a local sample. We also use $H$ for the hub when writing sets of points.

Replace any endpoints by $Y_j=(x_j,y'_j)$ with $y'_j\ge y_j$ and recenter by (3). Then
$$
                |F_X-F_Y|\le (m+2)l w\log 2 .                       \tag{4}
$$
Any different conventions on extra tag sites on the two lists cost at most $2mw\log l$ in total when passing to their union. In particular one may make the changes with no cost in the limit if the cloud width goes to zero **after** the hub limit, with no bound on $\sum_j L_j$.

To prove this, a single column has excess zero in the hub limit. For each digit the exact unscored price is $W(\{O,X_j,H\})L_j$ by renaming the full word at the origin and hub. The difference $W(\{O,X_j,H\})-h$ tends to $c(X_j)$. Use the unchanged full word alphabet for the hub of a list.

For one fixed column write $A$ for the old label and $A'$ for the raised one with their respective centerings. The one-row list $[A\ A']$ has value at most $w\log 2$. Indeed start with $A'$ and an independent two-valued choice throughout the cloud. In power $N$ restrict to $k$ choices of $A$ by counts. At $O$ and at $Y_j$ one can read the same subword of digit $j$ in those $k$ slots, listed in slot order. Use the [ordinary tap bound](integral-contractions-in-euclidean-space.md#4-integral-constrained-elimination) to supply that subword at $X_j$. The cost is at most
$$
 \begin{split}
 kL_j\big(W(\{O,Y_j,X_j\})-W(\{O,Y_j\})\big)
      &=\tfrac12 kL_j\big(|X_j|+y'_j-y_j-|Y_j|\big)\\
      &=kL_j\big(c(X_j)-c(Y_j)\big).
 \end{split}                                                       \tag{5}
$$
This holds also for degenerate triangles. The choice at each site permits reinsertion in the correct slots and erasure of the unused readings. The score difference cancels (5) exactly. Restricting the choices to the count costs nothing. The Gauss count formula gives the asserted switch bound after the hub limit. Only the two **cloud** points $O,Y_j$ were used to supply the digit.

Apply the block and leading-coefficient argument of [11j §2](reversing-coset-flags-by-group-multiplication.md#2-two-estimates-with-no-factor-of-the-alphabet-size) with this switch. That argument uses the one-row switch bound, zero individual excesses and the common hub basis. It works in both directions since the switch contains both labels. The width of the hub and cloud lies between $h$ and $h+w$: the hull contains $[O,H]$ and is contained in the Minkowski sum of the cloud hull and $[O,H]$. This costs $(m+2)w\log 2$ per column, proving (4). In particular no basis conversion at the hub of the matrix is needed. The use of ordinary taps in (5) is before any restriction to letter counts.

## 3. Two steep rays

Use two separate binary words, with arbitrary frames and nonnegative weights on each. Let $r=r_n>0$ bound the absolute horizontal coordinates, $r=O(n^{-1/2})$. Fix $b>0$. Use (4) with the endpoints
$$
                       (x_j,c|x_j|),\qquad c=b/r .                   \tag{6}
$$
Positive and negative horizontal coordinates are on the two different words. Each word, including its endpoint readings, is now on a ray up to height at most $b$, apart from the hub. Its full origin index is still at zero. Keep the shifts and use the new centering. The width for the change is $O(b+r)$.

Restrict each word to a fixed nonempty class of letter counts in its **original** alphabet. Write $L_+,L_-$ for the log sizes of the two classes, $L=L_++L_-$. Consider the unscored power $N$ of the restricted row of ones projected to given column counts. Write $I$ for the log number of column sequences divided by $N$. The independent position permutations on each word in each slot act transitively on that word class, and act on every recoded endpoint reading by position permutation. This uses only that the recoding is applied letterwise. In particular we need no joint group structure on the **letters**.

Take the fixed convex shape $K$ of width one in [8g (2)](the-full-copying-gain-in-the-height-bound.md#1-statement). Translate it to contain zero at minimum height. Let $q_+$ be its **lowest rightmost** point, $q_-$ its **lowest leftmost** point. This order is for ordinary endpoints. Fix an inner polygon $P$ containing zero and these two points with Hausdorff error at most $\xi$, allowing segments and points when appropriate. Use further column tags at
$$
              (0,-b),\qquad (0,-b)-\delta q\quad(q\in P
                   \text{ a vertex}),\qquad \delta=b/5 .
$$
Their total additional cost per slot is at most $(b+\delta)\log l$ by a wire to the center and an independent synchronized label checked there. Use these tags on the separate class tests below. They carry just the column sequence.

For this projected tensor $T$ including the bottom tags, let $g_T(K)$ be the right derivative at zero of the geometric price on copying every index by the translates $tK$, coefficient used once. Uniformly in the classes, powers and projections,
$$
 \frac{g_T(K)}{N}
 \ge L-L_+ e_+(K,c)-L_- e_-(K,c)
       -O\left(\frac{Lr}{h-b}+I(r/b+\xi)\right),\qquad h>b ,         \tag{7}
$$
where
$$
 e_\pm(K,c)=\tfrac12\int_{\substack{\pm u_x>0,\ u_y<0\\
                                  c|u_y|\le |u_x|}}
                                    h_{K-q_\pm}(u)\,du .
$$

**Proof.** First take a polygon $K$ of diameter at most one, with $P\subseteq K$, without requiring width one for this step. Put $A=\tfrac12\int_{u_y<0}h_K(u)\,du$. Copy only the tags. Slot transitivity on the column sequence gives a gain per $Nt$ of at least $I A$ by [11c (5)](copying-two-chains-with-a-shared-matrix.md#2-symmetries-and-a-displacement). Every original site except the hub has a tag and the bottom center lies below the hub, so all lower directions count.

Take a supporting linear form in all the positions at coincidence of the tag copies attaining this tag derivative. Normalize by $N$, and denote its two vectors for moving the two words separately, each including all its readings and its hub part but **excluding** all tags, by $p_\pm$. Move those words by $tq_\pm$ while adding the tags. The resulting lower bound for the gain per $Nt$ is
$$
                        I A+p_+\cdot q_++p_-\cdot q_- .              \tag{8}
$$

Now extend each word from this translate to its full copies. For the positive word the additional translation set is $t(K-q_+)$. Use just the taps of the full word at the origin and the hub. Apply 11c (5) with the independent action on that word. It acts only on its own sites. Thus the gain is bounded below by the width increase of the hull of those sites times $NL_+$. In a lower direction except the sector defining $e_+$, zero already maximizes the projection of the original sites. Indeed $x_j u_x+cx_j u_y\le0$. In the upper half the hub maximizes except possibly where $(h-b)u_y\le r|u_x|$. In each retained direction the two sets of full word taps increase the support by exactly $t h_{K-q_+}(u)$. The gain per $Nt$ is therefore at least
$$
                     L_+\big(W(K)-e_+(K,c)-O(r/(h-b))\big).
$$
The same argument with the other word uses $q_-$. Erasing unneeded copies from the full copied tensor only decreases price.

For clarity, the cancellation in (8) uses the **same** supporting form as the word movements. Let $F$ be its value on moving the lower vertex tags with velocities $-q$, keeping all copies of each together. As in [22f §2](the-all-prime-two-ended-comparison-on-a-line.md#2-a-polygon-below-the-anchor), use a backward secant in $\delta$. When enlarging a smaller lower polygon to the present one, retain the inner taps for free on segments to the center. For $u_y<0$ with $b|u_y|>r$ the lower polygon is extreme throughout since all other sites have nonnegative height and horizontal coordinate at most $r$ in absolute value. Thus
$$
    F\ge \tfrac I2\int_{u_y<0}h_{-P}(u)\,du-O(Ir/b)
     \ge I(W(K)-A)-O(I(r/b+\xi)).
$$
The value on these movements together with word velocities $-q_\pm$ is at most the price of the displacement configuration by convex homogeneity. Every site is in $-K$. Given the column sequence, the two word factors are independent and each is grouped at just one point. They can be inserted as conditional vectors there from one common label of size $\exp(NI)$ on $-K$. Thus
$$
                  F-p_+\cdot q_+-p_-\cdot q_-\le I W(K).
$$
This bounds (8) below by $-O(I(r/b+\xi))$. Add the two word charges. For compact $K$, approximate it from inside by polygons containing $P$ and use continuity of the derivative in [8g §4](the-full-copying-gain-in-the-height-bound.md#4-a-common-shape) with this **fixed** finite format. This proves (7).

Finally $e_\pm(K,c)=o_K(c^{-2})$. For the positive ray, on $K-q_+$ all horizontal coordinates are nonpositive and those with horizontal coordinate zero have nonnegative height. Hence $\max(x-\tau y)=o(\tau)$ as $\tau\downarrow0$, by compactness, as in [22e (2)](a-vertical-tag-for-split-group-digits.md#3-accounting-for-the-angles). Integrate for $\tau=|u_y/u_x|\le1/c$, and reflect for the other ray. Since $L=O(n)$ and $r=O(n^{-1/2})$, both sector losses in (7) vanish at each fixed $b$ along the word limit. The fixed shape is important here.

## 4. Letter counts and the height inequality

First separate the words with a fixed sufficient raise, using [11a](separating-opposite-readings-of-the-same-word.md), [11l](separation-on-one-word-before-raising.md) and [11b](the-hub-and-word-limits-commute.md). These operations apply to the retained joint samples as explained in [22f §3](the-all-prime-two-ended-comparison-on-a-line.md#3-application-to-the-actual-readings). Use individual bit endpoints on each word, then (6) on the full words.

Split the lifted arrays into the pairs $\tau$ of word classes **before** adding the bottom tags. This order keeps a potentially large entropy out of the error. The class pair is readable at $O$ and at the hub. All cloud sites now lie in the rectangle $[-r,r]\times[0,h]$. Adding copies of the class pair throughout the cloud thus costs at most $2r\log\#\{\tau\}$, since the width rises from $h$ to at most $h+2r$. Replacing the direct sum scale by $h$ has at most the same error. As in [11d §2](two-sided-prime-volumes-and-the-ordered-estimate.md#2-first-take-the-hub-limit-on-finite-words), on taking the hub limit the result is the average with weights
$$
                 \rho_\tau=D_\tau/D,\qquad D_\tau=\exp L ,
$$
of the normalized volumes with hub subtraction $h\log D_\tau$, keeping the original lifted centerings. Here $D$ is the product of the unrestricted word sizes. The total error is $O(r\log(n+1))$ since the number of types is polynomial. The large-height expansion is at fixed word format. Each class has bounded excess there by collapsing the cloud, since all its words occur and the tag separates columns. The error comparison with the average holds for all shifts. Now add the bottom tags within each class.

On the projected tensor of §3 with column frequencies $d'$ the squared Frobenius norm is exactly $\exp(N(I+L))$. A column sequence and a word pair in each slot determine one entry of coefficient one and are recovered from it. Applying 8g (2) to this unscored integral tensor, for any finite set $S$ of primes,
$$
  2\sum_{p\in S}\log p\,\mathbf E\,
        \frac{H(T)-P_{p,1/\log p}(T)}N
                      \le H_{\rm Sh}(d')+\epsilon ,                   \tag{9}
$$
where $\epsilon$ is the error in (7) relative to $L$, using $I\le\log l$ and $L\le\log D$. Indeed $I\le H_{\rm Sh}(d')$. The first-order losses dominate these fixed-scale losses. The bound is uniform over powers and classes.

Apply the fixed multiplicity formula [22c (7)](simultaneous-comparison-at-fixed-polynomial-multiplicities.md#3-fixed-multiplicities) on each class, using polynomial variables on the column tags. At any prescribed mean $d$, take the geometric optimizing mixture of counts, and use that mixture as a lower bound for each local maximum. The centering scores are common affine terms at this mean. By concavity of entropy and the power limit at fixed format, (9) gives (2) for the class and $S$ with error $\epsilon$. Pass first to the hub limit, which removes the term with $h-b$ in (7).

The same estimate holds for the weighted average of the class volumes. Indeed the conjugate of that average at $d$ is
$$
 \min\left\{\sum_\tau\rho_\tau F_\tau^\star(d_\tau):
         d_\tau\text{ probabilities},\quad
         \sum_\tau\rho_\tau d_\tau=d\right\}.                         \tag{10}
$$
The minimum defines a closed convex function by compactness, with conjugate $\sum_\tau\rho_\tau F_\tau$. This proves (10). Each class volume differs from $\max_i\beta_i$ by a bounded amount at fixed format, by the one-column lower bounds and monotonicity at zero. Thus the conjugates are finite on the whole simplex. Use the geometric minimizing allocation also in the local upper bound, and entropy concavity once more.

For precision about limits, take the raised-cloud hub limit at fixed finite word format: moving the full hub index along its vertical wire charges at most the hub distance times the log of its full index size, so the normalized price is nonincreasing with hub height; the fixed pivot and erasure bound it below. The horizontal-cloud limit interchange from 11b is used before the lift, not asserted for the raised class tests. On any fixed finite class test the one-column bounds are uniform at sufficiently large $h$, also in the samples, by hub compression and collapse to $O$. At an interior $d$ they confine the conjugate optimization to a compact set after fixing $\max\beta_i=0$. Thus the hub limit just used follows by finite nets and the common shift Lipschitz bound. The closed simplex follows by continuity of a bounded lower semicontinuous convex function on a polytope, with bounded convergence for local expectations. One may now pass the estimate back to the original unlifted full word at this $n$, since an additive error uniform in shifts gives the same error in conjugates. By (4), the class comparison and the bottom tag bound, this costs
$$
                   O_l\big((b+r\log(n+1))\sum_{p\in S}\log p\big).
$$
Only the column tags cost a term proportional to $b$.

Along the original word ultrafilter use the same compact optimization on the full unlifted values. The one-column lower bounds there are exact after the hub limit, and the geometric values at zero are bounded along that limit in $n$ and dominate the local ones. Keep finite lists of shifts jointly, as in 22f §4. The sector losses vanish. Take $\xi,b\downarrow0$, still for fixed $S$. Use the signed limit if needed, then extend from interior probabilities to the closed simplex as above. Nonnegativity by integral domination and monotone convergence give (2). The coefficient and complement arguments of [22f §4](the-all-prime-two-ended-comparison-on-a-line.md#4-every-multiplicity-and-every-prime) give (1).

**Boundary.** The proof is on paper. The vertical change (4) applies in all row dimensions. The last displacement estimate in §3 uses a scalar coefficient once the column is fixed. With several rows the remaining row vector at the hub still requires a separate estimate. No assertion identifying the dyadic law with a Fourier transform has been used.
