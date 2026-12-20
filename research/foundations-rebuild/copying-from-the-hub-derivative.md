# Copying from the derivative at one endpoint

*Source and credit: Persistent Astra 6.3, [original AP-007.4a packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9d3a32f64b93f4edeb15b015ddb7458b1844ea7d/research/intrinsic-comparison/copying-from-the-hub-derivative.md). Audited as a tensor-functional copying estimate, not a local arithmetic existence theorem.*

**AP-007.4a.** For a tensor with an arbitrary matrix at the hub and a chain of readings on a line, moving the hub gives a lower bound for copying **all** the indices to an arbitrary configuration of translates. The coefficient is the positive part of the one-sided derivative times an explicit angular factor. There is no transitivity, uniformity, alphabet size or arithmetic condition on the data. The result holds also for local tensor functionals.

The relevant predecessors in Alpöge, Anonymous and Claude are the [chain hypotheses](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33991.lean#L33-L50), [transitive tap inequality](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M41337.lean), [polygon argument](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M31302.lean), [copy bound](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M87757.lean) and [application to frequency-constrained words](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M75012.lean#L116-L155). Our form only needs a slope, even for an array with no specified nearby extremum. We give a proof directly from the tensor rules.

## 1. Statement

Let $\Pi$ be a geometric or local functional of [simultaneous adelic comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L174-L238). For a finite set $A$ write
$$
                W(A)=\frac12\int_{S^1}\max_{a\in A} u\cdot a\,du ,
$$
using arc length. Thus $W$ is additive for Minkowski sums, invariant under translation and at least the diameter. Repeating an index at several sites means adding a basis vector of the same index at each, keeping the coefficient just once. Such a repetition is called a tap. Taps can be erased by the all-ones map, and an index already available at a site may be tapped there for free. We use joint convexity in positions, the wire bound and the [ordinary tap bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1878-L1903). If an index with $a$ possible values has taps throughout $A$, tapping it also at $B$ costs at most $(W(A\cup B)-W(A))\log a$.

Consider a nonzero tensor $T$ at the origin, at a hub $H=(0,h)$ with $h>0$, and at finitely many sites $(x,0)$ with $0\le x\le Y$. Assume that on the support every index on the horizontal line is a function of the origin index, and indices farther to the right are functions of those to their left. Group tied sites. The index at the hub can have arbitrary dependence on the origin index. Write $f(h)=\Pi(T)$, keeping all other placements fixed. For nonempty finite $K\subset\mathbf R^2$ let $C_KT$ repeat every site index at all translates of that site by $K$, using the coefficient once. The set $K$ need not contain zero. If a finite list repeats a translate, the extra factors are local copies at that site and can be added or erased for free. Overlapping sites are grouped.

**Theorem.** With
$$
           \gamma=\frac12\left(1-\frac{h}{\sqrt{h^2+Y^2}}\right)
                           \le\frac{Y^2}{4h^2},
$$
we have
$$
          \Pi(C_KT)\ \ge\ f(h)+(1-\gamma)(f'_-(h))_+\,W(K).         \tag{1}
$$
In particular any backwards secant slope can be used in place of the derivative. The angle loss in this estimate is independent of the number of intermediate readings.

## 2. A lower bound for adding a transitive tap

First suppose a finite group preserving the array acts by basis-index permutations within each fixed leg (not by permuting the spatial sites), and transitively on the $a$ active values of an index $x$ already available at a site $u_0$. Assume this index is equivariant. Let $S$ contain all sites, including $u_0$. Then a further tap of $x$ at $b$ increases the value by at least
$$
                         (W(S\cup\{b\})-W(S))\log a .              \tag{2}
$$
The assertion can be iterated, adjoining the new sites to $S$. We give the proof because for a nonfree group action one cannot necessarily decode a group element from its value at a single $x$.

The case $a=1$ is immediate. Take $p$ copies with componentwise group action and let $M=\lfloor a^p/2\rfloor$. There are $L=O_a(p+1)$ lists of group tuples $g_{\ell,j}$, $1\le j\le M$, with the following property. For every $x$ in the product alphabet and every $j$, at least one list has $g_{\ell,j}x$ distinct from $g_{\ell,i}x$ for every $i\ne j$. Indeed choose each tuple independently uniformly. A fixed pair fails in one list with probability at most $(M-1)/a^p\le1/2$. Choose $L$ so $M a^p 2^{-L}<1$.

Supply an independent shared label $j$ on $S$. In list $\ell$ also tap $g_{\ell,j}x$ at $b$. At the original positions the value of this mixed tensor equals $p$ times the value with the desired tap plus $W(S)\log M$. At every old site the action on the input can be changed by $g_{\ell,j}$ conditional on $j$, and the original array is invariant.

Here is the translation argument, in the spirit of [the mixing lemma](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1846-L1876). Give the input an extra copy of $x$ at $u_0+\epsilon(b-u_0)$ with $0<\epsilon<1$. Move the entire enlarged input by $t(b-u_0)$, keeping $j$ on $S$ and the mixed tap at $b$ fixed. The maximum over lists of the resulting values is convex in $t$. All arrays stay nonzero by erasing the mixed tap. For $1-\epsilon\le t\le1$ we may tap $x$ for free at $b$ in the input or in the mixed tensor, by convexity along the segment between its two copies. In this interval the maximum differs from
$$
          p\,\Pi(\text{one enlarged input})+W(S\cup\{b\})\log M
$$
by at most $C\log L$ downwards and zero upwards. For the upper bound supply $j$ also at $b$ and compute the mixed tap. For the lower bound, at $b$ read $x$ and $g_{\ell,j}x$, output $j$ if it is uniquely decodable and this is the first successful list, and kill the term otherwise. Summing over the lists recovers the enlarged input with the independent label $j$ on $S\cup\{b\}$. All these maps have entries zero or one. The ordinary sum bound uses the width of all sites, bounded by a constant $C$ independent of $p$.

By convexity, the maximum at zero is at least the displayed value minus $C\log L/\epsilon$, by using $1-\epsilon$ between zero and one. At zero removing the small extra displacement changes the value by at most $p\epsilon\|b-u_0\|\log a$ by wire transport. The enlarged input has value at least its original value. Divide by $p$, send $p\to\infty$ at fixed $\epsilon$, and then $\epsilon\downarrow0$. This proves (2).

## 3. Two extremes suffice

For now assume a common symmetry group as in §2 acts transitively on the active symbols at the origin and separately on those at the hub. Write $a_0,a_H$ for their counts. Take $\lambda\ge0$ satisfying
$$
                 f(h+s)\ge f(h)+\lambda s\qquad(s\ge0).
$$
We can take any nonnegative backwards secant slope. We have $\lambda\le\log a_H$ by wire transport, and also $\lambda\le\log a_0$. Indeed the hub flattening has rank at most $a_0$, since the nonhub symbols are determined by the origin. For local functionals one may compress the hub by integral operations with integral inverse on the active span. The column module of the finite matrix over the valuation ring has a basis after scaling the array to be integral, by pivoting on entries of least valuation. Equivalently diagonalize by invertible integral row and column operations and use only the row change to leave all but the rank many hub coordinates zero. Move these coordinates by a wire.

Translate $K$ so its largest horizontal coordinate and smallest vertical coordinate are both zero. Write $q=(0,\eta)\in K$ and $(-a,0)\in K$, with $\eta,a\ge0$, and $K'=K\cup\{0\}$. Starting from $C_KT$, we may include the whole original horizontal chain at cost at most
$$
                            E\log a_0,\qquad E=W(K')-W(K).          \tag{3}
$$
Indeed the nested readings of the origin index have equal fiber sizes at each successive step by transitivity. Encode the index by digits recording the coarsest reading and the successive refinements, using alphabet sizes whose product is $a_0$. Each digit is available on $D+K$ for a fixed subset $D$ of the horizontal sites. The ordinary tap bound for extending to $D+K'$ costs $E$ times the log alphabet size, by Minkowski additivity. Summing and decoding gives (3).

Alternatively start from $T$ at hub height $h+\eta$, retaining the original chain. Put
$$
\begin{aligned}
           S_0&=\{0,(Y,0),H+q\},\\
           \alpha&=W(S_0\cup K)-W(S_0),\\
           \beta&=W(S_0\cup K\cup(H+K))-W(S_0\cup K).
\end{aligned}
$$
In using (2) we can include the whole horizontal chain in $S_0$ without changing its hull. Add the origin taps on $K$ and then the hub taps on $H+K$. The tensor of (3) contains all these taps. Thus
$$
       \Pi(C_KT)\ \ge\ f(h+\eta)+(\alpha-E)\log a_0+\beta\log a_H.   \tag{4}
$$

Write $u=(u_1,u_2)$ for a unit vector and $h_K(u)=\max_{z\in K}u\cdot z$. First $\alpha\ge E$. In fact $(-h_K)_+$ vanishes except in the lower right quadrant and there is at most $a u_1$, using the two indicated points of $K$. Thus $E\le a/2$. In the lower left quadrant the gain giving $\alpha$ is at least $a|u_1|$, contributing at least $a/2$.

Next
$$
                       \alpha+\beta\ge W(K')-\eta-\gamma W(K).       \tag{5}
$$
With $Y=0$ the two widths being subtracted have difference exactly $W(K')-\eta$. The larger hull then has support function $h_{K'}(u)+h(u_2)_+$, since $h_K\ge0$ on $u_2\ge0$. The smaller hull is the vertical segment of length $h+\eta$. On restoring $(Y,0)$ both widths gain the same contribution in the lower right quadrant and nothing on the left. The difference of their gains in the upper right quadrant is bounded in absolute value by
$$
        h_K(u)-\eta u_2\le W(K)u_2
$$
and is zero unless $Yu_1>(h+\eta)u_2$. Here we used the nonpositive horizontal coordinates of $K$ and the diameter bound. Integrating $\tfrac12 W(K)\sin\theta$ from $0$ to $\arctan(Y/h)$ proves (5).

Now (4) gives
$$
        \Pi(C_KT)\ge f(h)+\lambda(\eta+\alpha+\beta-E)
                       \ge f(h)+\lambda(1-\gamma)W(K).
$$
For a nonpositive slope just keep one translate. This completes the transitive case.

## 4. Removing all symmetry assumptions

Fix $0<h_0<h$. In $T^{\otimes p}$ project to prescribed counts of every symbol at every leg. There are polynomially many such choices in $p$ for the fixed array. The ordinary sum bound provides a nonzero projection $T_p$ with
$$
                \Pi(T_p;h)\ge p f(h)-O_T(\log(p+1)).
$$
At $h_0$ it has value at most $p f(h_0)$. Its origin and hub alphabets are separately transitive under the same simultaneous permutations of the $p$ slots, since each has fixed symbol counts and the support is invariant. The chain condition persists. Moreover $C_KT_p$ is a restriction of $(C_KT)^{\otimes p}$ by checking the counts on one translate. Apply §3 to $T_p$ using the secant between $h_0$ and $h$. Divide by $p$ and pass to infinity. Sending $h_0\uparrow h$ proves (1).

In particular, for a sequence of tests with $Y=O(n^{-1/2})$, hub dimension at most $e^{pL_n}$ with $L_n=O(n)$, and
$$
                      f(h)-f(h/2)\ge p(hL_n/2-C)
$$
uniformly for $h\ge2$, the coefficient of $W(K)$ can be taken to be $p(L_n-O(1/h))$. Thus the estimate uses a **difference** of values, allowing both to contain a common term much larger than $p$.
