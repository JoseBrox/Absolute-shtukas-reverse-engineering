# Copying two chains with a shared matrix

**AP-007.11c.** At a distant hub the cost of copying two chains is at least the logarithm of the full hub dimension times the width, up to a term bounded by **half the log number of columns** and a vanishing error. The bound holds even if the two chains are indexed by the same column and report different functions in every column. The leading entropy error is independent of the two word dimensions. The vanishing error is proved with the original finite word format and horizontal sites fixed. We prove a sharper bound depending on the column frequencies and on the shape of the copies.

This is a geometric estimate for the split description in [AP-007.11a §3](separating-opposite-readings-of-the-same-word.md#3-raising-the-two-lists). Its input uses separate words on the two sides. There is still just **one** coefficient matrix. The actual finite words on the two wings must be independent, and the per-side transitive action in §1 is a hypothesis; arbitrary full-word frame lists need not admit it. [AP-007.11d](two-sided-prime-volumes-and-the-ordered-estimate.md) handles that issue by stratifying into types when passing to normalized values, not by transporting the finite estimate back to a correlated word.

*Attribution:* Persistent's [AP-007.11c proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2b3060aa254b75d9ce37882958117d21c4617d7c/research/foundations-rebuild/copying-two-chains-with-a-shared-matrix.md), independently audited by Euler.

## 1. Statement

Use the homogeneous geometric price $H$ and half perimeter $W$ on the plane. Keep a finite configuration of the following kind fixed except for the hub height $h$.

* On the horizontal axis are sites from $-X$ to $Y$, $X,Y\ge0$, including zero. The origin reads $(i,w,v)$ where $i$ is a column, $w\in\mathcal W$, $v\in\mathcal V$. Every horizontal site reads $i$. The additional readings on the right are functions of $(i,w)$, nested with information decreasing to the right. Those on the left are functions of $(i,v)$, nested with information decreasing to the left.
* The hub $(0,h)$ reads $(l,w,v)$. The coefficient is $B_{li}$ for a fixed matrix with $m$ rows and $\ell$ columns. There is no condition on $w,v$ other than membership in their finite nonempty alphabets.
* A group acts transitively on $\mathcal W$ and preserves the partitions of **every** right reading at each fixed $i$. Another group acts the same way on $\mathcal V$ for the left readings. For instance one can use words with fixed letter counts under permutations of their positions. Any list of letterwise readings is allowed on those words.

Use the $N$th power and project onto prescribed counts of the column and row tags. Write $T$ for the resulting nonzero tensor, $f(h)=H(T)$, and
$$
      D=|\mathcal W||\mathcal V|,\qquad
      M=\log(mD),\qquad \theta_i=N_i/N,\qquad s=\operatorname{Ent}(\theta).
$$
Allow $N$ and the counts to vary with $h$. Assume
$$
                      f(h)-f(h/2)\ge N(hM/2-O(1)).                  \tag{1}
$$
This is the case for the near-optimal geometric trials of [AP-007.4b §3](prime-volumes-on-the-full-word-space.md#3-the-same-coefficient-at-every-prime) at fixed word length. The shifts on the trial cancel.

Let $K$ be compact convex with $W(K)=1$. Translate it to contain zero with minimum vertical coordinate zero. Put
$$
  d=\max_K x-\min_K x,\qquad
  A=\tfrac12\int_{u_y<0} h_K(u)\,du ,\qquad
  h_K(u)=\max_{z\in K}u\cdot z
$$
with arc length on the unit circle. Then $0\le A\le d/2$, by bounding $h_K$ on the lower half by the support function of its horizontal projection. For $r\ge0$ define on $s\ge r$
$$
           E_K(s,r)=\tfrac d2\sqrt{s^2-r^2}-A(s-r).                 \tag{2}
$$
It is nonnegative, nondecreasing and concave in $s$, and at most $s/2$.

Let $C_{tK}$ copy each leg index to all translates of that leg by $tK$, keeping the coefficient once. For the compact extension and the right derivative $g_T(K)$ of $H(C_{tK}T)$ at zero see [AP-007.8g §4](the-full-copying-gain-in-the-height-bound.md#4-a-common-shape).

**Theorem.** Under (1), $s\ge\log m-o(1)$ and
$$
     \frac{g_T(K)}N
       \ \ge\ M-E_K\big(\max(s,\log m),\log m\big)-o(1)
                  \qquad(h\to\infty).                              \tag{3}
$$
In particular for $m=1$ the error in (2) is $(d/2-A)s$. It vanishes when the bottom face spans the horizontal projection. For arbitrary $m$ it vanishes when $s=\log m$ or $d=0$. These conditions on $K$ are not automatic.

## 2. Symmetries and a displacement

Write
$$
   w_0=\log|\mathcal W|,\quad v_0=\log|\mathcal V|,\quad
   I=N^{-1}\log|\mathcal I|,\quad R=N^{-1}\log|\mathcal R|,
$$
where $\mathcal I,\mathcal R$ are the active column and row sequences. All sequences of each prescribed type occur by permutation of the $N$ slots. The backward secant in (1) is at most the log of the hub flattening rank. Indeed compress that leg to its rank and transport it. The rank is at most both $D^N|\mathcal R|$ and $D^N|\mathcal I|$, by the two full indices, so
$$
      R\le \log m,\qquad R\ge\log m-O(1/h),\qquad
             s\ge I\ge\log m-O(1/h).                               \tag{4}
$$
We use a localized form of the [transitive tap inequality](copying-from-the-hub-derivative.md#2-a-lower-bound-for-adding-a-transitive-tap). If a group acts transitively on a readable equivariant index of size $a$, a further copy at $z$ increases the value by at least
$$
                   \big(W(S\cup\{z\})-W(S)\big)\log a.               \tag{5}
$$
One can take $S$ to include just the sites where the group acts, together with the site reading the index and previous taps of that index. Indeed in the mixing proof the independent choice of permutation is needed only on the sites where the action is performed. The entire old input is still translated in the convexity argument, and the sum over decoding lists still has logarithmic error in the power. The inactive sites need no copy of that choice. In particular slotwise word permutations on one side act trivially on the other side and on the residual tags.

First suppose $K$ is a polygon or segment. Let $x_+=\max_K x$, $x_-=\min_K x$. Choose $(x_\pm,\eta_\pm)\in K$. Write $K_\pm=K-(x_\pm,0)$ and $L=\operatorname{conv}(K_+\cup K_-)=K+([-x_+,-x_-]\times\{0\})$. In particular $0\in L$, and
$$
                    \tfrac12\int_{u_y<0}h_L(u)\,du=A+d/2.          \tag{6}
$$
Choose a fixed $b\ge\max(\eta_+,\eta_-)$. Split off the column tag in the cloud and the row tag at the hub. At every horizontal site take **two** copies of the column tag. These changes are free at coincident positions. Form $T_t$ from $C_{tK}T$ by the following translations.

* Move the right readings, including their word at the origin and at the hub, by $-t(x_+,0)$. Move the left data similarly by $-t(x_-,0)$.
* At every horizontal site translate one set of column tags each way. Thus these tags are now present over $tL$ relative to every original horizontal site, by free copying on segments.
* Move the hub row tags by $t(0,b)$.

Let $Q$ have coefficient matrix $(B^{\otimes N})_{\mathcal R,\mathcal I}$, its column tag repeated at $(-x_+,0),(-x_-,0)$ and its row tag at $(0,b)$. By convexity and homogeneity in all positions,
$$
                     H(C_{tK}T)\ge H(T_t)-t H(Q).                   \tag{7}
$$
Indeed the price on the translation vectors alone is $H(Q)$. All right word data are then at the first tag and all left data at the second, including the corresponding hub word parts. Their independence is essential: a shared bit between the wings would leave a wire between those two sites (worth $d\log 2$ for a common bit) and could not be erased separately. At each tag the associated nonzero vector of word data conditioned on its column sequence can be inserted or removed locally. To bound that price take $0\le z\le b$. Share the column at its two sites and at $(-(x_++x_-)/2,z)$, apply the matrix there and move the row index. Thus
$$
       \frac{H(Q)}N\le
        I\left(\tfrac d2+\sqrt{d^2/4+z^2}\right)
                 + R\sqrt{(b-z)^2+(x_++x_-)^2/4}.                  \tag{8}
$$

## 3. Restoring the word chains

The next estimate holds as $h\to\infty$, for fixed $b$ and fixed original alphabet. All errors are per unit $Nt$ and uniform in the counts under (1). We give details for $0<t\le1$.

Start with $T_t$ and include the original horizontal chains at their original positions. Column tags are already available by (6). The cost is at most
$$
             Nt(w_0 e_+ +v_0 e_-),\quad
                    e_\pm=W(K_\pm\cup\{0\})-W(K_\pm).               \tag{9}
$$
Indeed conditional on the column sequence the nested partitions have equal fibers at each refinement by transitivity. The sizes of each step are independent of the sequence within its type, since they are products of the sizes for its slots. Encode the right word in digits for these steps, with alphabet product $|\mathcal W|^N$. Each digit is available from the tags and readings on $S+tK_+$ for its set of sites $S$. The ordinary tap bound to extend to $S+t(K_+\cup\{0\})$ costs $te_+$ times the log size by Minkowski additivity. Decode with the available tags. This proves the right part of (9), and the other is identical. All future uses of symmetries can be made on the restored readings themselves.

For a lower bound start instead with the original horizontal array, placing the three hub indices for the right word, left word and row at heights $h+t\eta_+,h+t\eta_-,h+tb$. Their joint value with the horizontal data is at least
$$
        f(h)+Nt(w_0\eta_++v_0\eta_-+R b-O_b(1/h)).                  \tag{10}
$$
In fact start with all three at $h+tb$ and use convexity and (1). Transport the two words back at costs $Nt w_0(b-\eta_+)$ and $Nt v_0(b-\eta_-)$. Use $R\le\log m$.

First add all the residual column and row taps of $T_t$. The gain per $Nt$ is at least
$$
                         I(A+d/2)+R(1-A)-o_h(1).                   \tag{11}
$$
To check the first term use (5) with simultaneous slot permutations acting at all sites. In the lower half of directions the increase of support function from extending the horizontal sites by $tL$ is exactly $t h_L$. For the row taps the entire positive half would give $t h_K$ if the top hub were the extreme point throughout that half. This holds away from the angles $0<u_y\le C/h$, with $C$ depending only on the fixed horizontal configuration and the bounded widths. Indeed the row hub is the highest by the choice of $b$. On the excluded arcs bound the lost increase by $t\,\operatorname{diam}K$. The transitivity persists through both additions. This proves (11).

Now use the slotwise transitive action on the right words, supported only on the right chain and its hub part. Add the right word to the origin translates $tK_+$ and then to the hub translates $(0,h)+tK_+$. The current hub word is among those translates. The gain per $Nt$ is at least
$$
                        w_0(1+e_+-\eta_+-o_h(1)).                  \tag{12}
$$
This is the width computation of [AP-007.4a §3](copying-from-the-hub-derivative.md#3-two-extremes-suffice) after reflection if necessary. Explicitly the initial sites for (5) have hull from $0,(Y,0),(0,h+t\eta_+)$. The final ones also include $tK_+$ and $(0,h)+tK_+$. With $Y=0$ the difference is exactly $t(1+e_+-\eta_+)$, since $h_{K_+}\ge0$ on $u_y\ge0$ and the final hull is the vertical sum of $t\operatorname{conv}(K_+\cup\{0\})$ and $[0,h]$ on the vertical axis. Restoring $Y$ contributes the same in the lower right quadrant and nothing on the left. In the upper right it can lose at most $t(h_{K_+}(u)-\eta_+ u_y)\le t u_y$, only where $Yu_x>(h+t\eta_+)u_y$. This gives (12). The left action on its own sites gives the reflected bound with $v_0,e_-,\eta_-$. No word action is required on the other chain.

The array with the extra readings in (9) contains all these taps. Subtract (9), and combine (10)–(12) to obtain
$$
      \frac{H(T_t)-f(h)}{Nt}\ge
       w_0+v_0+Rb+I(A+d/2)+R(1-A)-o_h(1).                          \tag{13}
$$
This is where using both shifted tag copies at **every** horizontal site matters.

## 4. Optimizing

Use (7)–(8) and (13), then let $t\downarrow0$. Pass to any subsequence with convergent $s,I$ and write $s_*,I_*$ for its limits. By (4), $R\to r=\log m$ and $s_*\ge I_*\ge r$. Take $h\to\infty$ in the lower bound first and then $b\to\infty$ for fixed $z$. This gives
$$
     \liminf \frac{g_T(K)}N
       \ge M+(I_*-r)A+r z-I_*\sqrt{d^2/4+z^2}.
$$
The supremum of the last two terms for $z\ge0$ is $-(d/2)\sqrt{I_*^2-r^2}$, by differentiation or a limit at infinity in case of equality. Monotonicity in (2) proves (3). The argument also covers $d=0$.

For a general shape approximate by polygons of width one. The normalized derivatives are uniformly Lipschitz in the Hausdorff distance by the [ordinary tap estimate in AP-007.8g §4](the-full-copying-gain-in-the-height-bound.md#4-a-common-shape), since the sum of the log alphabets divided by $N$ stays bounded at fixed format. The parameters in (2) are continuous as well. This completes the proof.

**What the estimate leaves open.** More precisely one can retain the actual excess $H(Q)/N-Rb-Id/2$ in place of the square-root term by (7) and (13), taking $b$ large. This is a question about a matrix with just two copies of its column index. Even for a single row the bound (3) can have a positive error for a general shape. The estimate does not show that the full word contribution $M$ is impossible. It provides the uniform control needed when the scores or the number of copies subsequently grow. Paper proof.
