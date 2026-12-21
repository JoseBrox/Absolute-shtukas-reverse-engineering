# A column copy between the words and the row

**AP-007.22l.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a85e5ec4038633a0285ae4ad0b24fd3e76cea5e4/research/foundations-rebuild/a-column-copy-between-the-words-and-the-row.md)); independently reviewed and clarified by Euler’s team. Attach a copy of the column index a distance $t$ above the origin, toward the row output. As $t$ tends to infinity the speed of increase tends to the entropy of the column minus that of the row. The speed near zero is the quantity to determine. We bound the error in the two-ended comparison by the **deficit in this vertical speed**, measured on the actual matrix and the actual word classes. The bound also uses the integral of the difference of the geometric and prime speeds. It has no universal quantifier over unrelated three-site tensors.

## 1. Statement

Use the signed readings and conventions of [22i §1](a-bound-independent-of-the-number-of-columns.md#1-statement) with matrix $B$ of rank $m$ and a finite nonempty prime set $S$ containing the denominator primes. Use a width-one shape $K$ valid for $S$. Write $\nu$ for the unit direction of the hub, $q$ for the chord between the two lowest extreme contacts, $\ell=|q|$ and $s$ for the length of the lower boundary between them. The case $\ell=0$ already has the sharp estimate by 22i. We take $\ell>0$.

Take rational $a$ in the relative interior of the column basis polytope. Set
$$
      I=H_{\rm Sh}(a/m),\qquad R=\log m,\qquad D=I-R,\qquad
      L_S=\sum_{p\in S}\log p .
$$
Write $C_B(a)=\inf_{z>0}[\log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z]$. Define the excess per row
$$
      e=\frac1m\left(2\sum_{p\in S}\log p
             \mathbf E(\phi_p^\star(a)-J^\star(a))-C_B(a)\right),
$$
with the same convention for conjugates in the shifts as in 22i.

Use a separate word for each end and any fixed strict raises. This computes the original readings by [11l](separation-on-one-word-before-raising.md). On the tests with prescribed column counts in [22h §4](conditional-entropy-and-a-single-word-class.md#4-a-single-transitive-coefficient-test-at-fixed-means), add **only a copy of the column sequence** at $t\nu$. Let $c(t)$ be the geometric price increase per slot, and $c_p(t)$ the mean local price increase per slot with scalar $p$ of value $-1$. Use the limits specified below. In particular take these differences before sending the word length to infinity. Define
$$
                   A(t)=D t-c(t),\qquad A_p(t)=D t-c_p(t).
$$

Let
$$
 \begin{split}
 b_p&=\min_\pi \sum_J\pi_J v_p(\det B_J),\\
 M_2&=\sum_i\frac{a_i}{m}\,(\log 2)\sum_j u_{ij}^2 .
 \end{split}
$$
In the first line take distributions on the column bases with mean indicator $a$. In the second use all bit weights $u_{ij}$ on both words after the chosen strict raises.

**Theorem 1.** Each of $A,A_p$ is increasing in the weak sense, concave, zero at the origin and $D$-Lipschitz. Their limits at infinity are
$$
       A(\infty)=-J^\star(a)/m,\qquad
       A_p(\infty)=(b_p-\mathbf E\phi_p^\star(a))/m.                  \tag{1}
$$
For either one, denoted by $U$, we have
$$
             0\le U(\infty)-U(t)\le M_2/(2t)\qquad(t>0).             \tag{2}
$$
In particular the mean local modification per row of [13b](prime-modifications-of-the-weighted-determinant-line.md) is exactly
$$
     \frac{\mathbf E\phi_p^\star(a)-J^\star(a)-b_p}{m}
                        =\int_0^\infty \big(c_p'(t)-c'(t)\big)\,dt.  \tag{3}
$$
We use right derivatives, including at zero. The integral is absolutely convergent. No inequality of the two speeds at a given height is assumed.

**Theorem 2.** At every $t\ge0$ put $\delta(t)=A'_+(t)=D-c'_+(t)$. Then
$$
 \boxed{\quad e\ \le
     \tfrac{\ell}{2}\sqrt{2I\delta(t)-\delta(t)^2}
       -\tfrac{s}{2}D
       +2\sum_{p\in S}\log p\,\big(A(t)-A_p(t)\big).\quad}           \tag{4}
$$
One may replace the sum with its factor two by $2L_S A(t)$. In particular a sufficient test for the **sharp** comparison at $a$ is
$$
      2I\delta(0)-\delta(0)^2\ \le\ s^2D^2/\ell^2 .                   \tag{5}
$$
If the speed starts at its terminal value $D$ then (5) holds. The criterion permits a smaller initial speed even on a segment. It concerns a single **vertical** motion in the geometric price. A positive excess would force a quantitative delay along that motion by (4).

The same upper estimates on excess apply to the loss $J(\beta)-f_p(\beta)$ at any $a\in\partial J(\beta)$ covered by the result, since this loss is at most the conjugate difference in expectation. If the sharp comparison follows on the rational relative interior, it extends to the whole polytope as in 22h. One can also test the complementary matrix in the opposite hub geometry by [22i §4](a-bound-independent-of-the-number-of-columns.md#4-the-complementary-test).

## 2. Definition of the curves

Use a single class of each word at length $n$, with frequencies tending to uniform. Use the steep rays of [22g §3](raising-the-endpoints-of-arbitrary-word-frames.md#3-two-steep-rays). Thus each bit of weight $u$ has endpoint
$$
      X=(x,y),\quad x=\pm\sqrt{2/n}\,u,\quad y=b|x|/r,\qquad
                   0<|x|\le r=O(n^{-1/2})
$$
at fixed $b>0$. Use the actual maximum for $r$. Omit empty words. Its contribution to the centering score of the column is $-n(\log2)\kappa(X)$ with $\kappa(X)=(|X|-y)/2$. At each endpoint read the whole prefix in order of decreasing absolute horizontal coordinate on its side. Include the column at all cloud sites. Let $L$ be the log product of the two class sizes.

Let $T_t$ be the **unscored** power of order $N$ restricted to column counts $Na_i/m$ with the extra column copy at $t\nu$. The row sequence is still unrestricted. Denote by $I_N$ the log number of column sequences divided by $N$. Use the differences
$$
                        \frac{\Pi(T_t)-\Pi(T_0)}{N}
$$
for $H$ and for the individual local prices with their expectations. Use $N\to\infty$ through admissible orders, $h\to\infty$ for the hub height, the prescribed word limit, then $b\downarrow0$. One may use a further subsequence or ultralimit in $b$ common to the curves. No uniqueness for these intermediate-height curves is needed. The differences are nonnegative by erasure and are $I_N$-Lipschitz by transporting the column. They are convex by position convexity. Hence simultaneous limits on bounded intervals can be taken from limits on a countable dense set. For fixed word format, hub and $t$, each of the two prices separately has a power limit by superadditivity on the prescribed-count template: concatenate two admissible count sequences and restrict to the given counts on each block. Then take the hub limits of the two prices separately after subtracting their common linear hub term. Transport of the full hub index gives centered monotonicity and a retained matrix basis gives a lower bound, as in 22h §4. The extra fixed-height tag does not change the hub index and has cost at most $t I_N$ per slot. Subtract these limits before the word limit. At $t=0$ the original scalar laws are recovered through the prescribed comparisons; no finite native-graph identification is used.

When centering is needed, add the mean of the column scores, weighted by $a_i/m$, and subtract $h(L+R)$ from the price per slot. At $t=0$ the centered limits are $-J^\star(a)/m$ and $-\mathbf E\phi_p^\star(a)/m$ by 22h. At any fixed $t$ the additions to those limits are exactly $c(t),c_p(t)$. These additions are invariant under invertible rational row operations. Indeed the hub row rule in [13b §2](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples) applies before the word limit. The bounded extra tap leaves the asymptotic hub dimension and uniform row frequencies unchanged. The two centered prices change by the same determinant term. This is important for optimizing the real metric below.

## 3. Recovering the line at large heights

Fix $t>b$, and take $h>t$. First erase the entire cloud except the full words and the column at the origin. Keep the extra column at $t\nu$ and the hub. Write $B[N]$ for $B^{\otimes N}$ with just the specified column sequences retained. For the shortened test the exact price per slot is
$$
                 hL + t I_N + \Pi_{h-t}(B[N])/N.                    \tag{6}
$$
Here the matrix has sites at distance $h-t$ on the vertical. The words are independent wires from zero to the hub. Start the column at $t\nu$ and copy it to zero. This costs at most $N t I_N$ by wire and at least that much by [transitive tapping](copying-from-the-hub-derivative.md#2-a-lower-bound-for-adding-a-transitive-tap), since simultaneous slot permutations on the columns and rows act transitively on the column sequences. The group proof works also at the local prices as in [22d §1](directional-symmetries-and-the-full-cost-of-group-products.md#1-the-directional-inequality).

After subtracting $h(L+R)$, without any endpoint centering yet, (6) tends to $tD$ geometrically and $tD-b_p/m$ locally. Indeed the matrix has the zero-reading volume. Its local conjugate at $a$ is $b_p$ by the scalar basis formula, or by the minimizing integral normalization in [13b §3](prime-modifications-of-the-weighted-determinant-line.md#3-local-positivity). In that normalization the volume at zero is zero by integral domination and a unit basis, and the conjugate is bounded above by the minimum basis mixture, also zero. The geometric argument has all valuations zero. The count calculation is again 22h §4.

We claim that reinstating the endpoints, **with** their centering, increases this limiting quantity by a number in $[0,M_2/(2t)]$.

For the upper bound the full words can be read also at $t\nu$ for free on their segment. With the column at both zero and $t\nu$, list the bit strings to be sent to each endpoint in slot order and bit order. Their sizes depend only on the fixed counts. For a bit going to $X$, the ordinary copying bound per log symbol is
$$
  \tfrac12(|X|+|X-t\nu|-t)
  =\kappa(X)+\tfrac12\left(\sqrt{x^2+(t-y)^2}-(t-y)\right)
  \le\kappa(X)+\frac{x^2}{4(t-b)} .
$$
The column tags on the rays can be supplied for $O((b+r)I_N)$ per slot. All intermediate copies of an endpoint bit toward zero are free on its segment. Subtract the centering and use $n x^2=2u^2$. The remaining cost has upper limit at most $M_2/(2t)$.

For the lower bound add the endpoint readings **from near to far** on each ray. At horizontal distances $0=x_0<x_1<\cdots<x_k$ in absolute value write $X_j$ for the ray points with $X_0=0$. At $X_j$ tap the prefix still active there. For each column sequence the number of possible prefixes over the $N$ slots is the same. In one slot of column $i$, if $d_{ij}$ bits are active, its log size is
$$
                       n d_{ij}\log 2+o(n).
$$
Indeed the class projected onto those bits is the entire class of their induced letter counts, which tend in frequency to uniform. The error is uniform over this fixed finite menu.

Independent permutations of the $n$ positions in every slot act on the original word, its hub copy and the already tapped prefixes on this ray. They do not move the other word, any tags or the entries of the matrix. The new prefix can be read at zero, using the column there. The tap estimate holds with its conditional alphabet size just calculated. To see the conditioning explicitly, use the raw prefix strings, with inactive places padded by a separate symbol. A uniform group element sends each such value uniformly onto an orbit of the same size, since the total column counts are fixed. The list argument of [4a §2](copying-from-the-hub-derivative.md#2-a-lower-bound-for-adding-a-transitive-tap) uses just this collision probability. In the union bound one can use the size of the whole padded alphabet, still exponential in the power, so the number of lists is still linear in that power. The decoding uses the actual prefix and its moved version. If needed, adjoin the bare column tags before the taps, at nonnegative gain. They do not belong to the moving support.

Consequently the gain per log symbol at this step is at least the width increment of $\{0,h\nu,X_{j-1}\}$ on adding $X_j$. All previous points on this ray are already in its hull. As $h\to\infty$ the increment tends to $\kappa(X_j)-\kappa(X_{j-1})$. Summing with the active prefix sizes pays exactly the centering in the word limit. Indeed each bit is paid up to its own endpoint, and the $o(n)$ in the log size is multiplied by $O(1/(nb))$ at fixed $b$. This proves the claim.

Combining the claim with (6) and subtracting the centered answer at zero gives
$$
 \begin{split}
   0&\le -J^\star(a)/m-A(t)\le M_2/(2t),\\
   0&\le (b_p-\mathbf E\phi_p^\star(a))/m-A_p(t)\le M_2/(2t).
 \end{split}
$$
This proves (1) and (2) for every fixed $t>0$ after taking $b\downarrow0$. The functions on the left of (1) are limits of concave functions of $t$. A concave function bounded at infinity is nondecreasing. Their slopes are at most $D$ since the original increases are convex and nonnegative with value zero at zero. Integrating their derivatives proves (3), with absolute convergence because both derivatives are nonnegative and integrable separately.

## 4. Using the vertical speed in the comparison

Take $t>0$ first. Keep the extra tag at $t\nu$ and use the bottom tags of [22i §2](a-bound-independent-of-the-number-of-columns.md#2-paying-for-the-row-at-the-hub), this time with the velocity segment $[-q/2,q/2]$. Thus the bottom has its center at $-b\nu$ and also points $-b\nu\pm \epsilon q/2$ with $\epsilon=b/5$. Their extra cost per slot is $O(bI_N)$. Use $b<t/2$, and the row-count projection of 22h §5 maximizing the geometric value with these sites and the upper tag. As before the loss in this projection is at most the total width times $m\log(N+1)$. The upper tag, bottom tags and all other tests are identical at all places.

Translate $K$ so the contacts are $\pm q/2$. Take the supporting form for the copying derivative of the column and row tags as in 22i §2, dividing by $N$. Let $p_\pm$ denote its values as vectors for translating respectively the two data families with their hub parts, excluding all tags. Let $p_0$ be for the row tag, $p_t$ for the column at $t\nu$, moving all their copies together. Let $F$ be the value for moving the bottom tags at the specified velocities $\pm q/2$ with center at rest.

The following bounds on $p_0,F,p_t\cdot\nu$ use limiting notation, with errors tending to zero in the order of §2. We will not require convergence of the two word slopes $p_\pm$: their contribution cancels when the finite displacement and copying inequalities below are combined. The secant bounds are
$$
             p_0=R\nu,\qquad
             F\ge I\ell/2,\qquad
             p_t\cdot\nu\ge c'_-(t).                                \tag{7}
$$
The first two are the hub and bottom secants of 22i. The upper tag lies above all bottom sites, at horizontal coordinate zero, so it leaves the lower sectors for the bottom bound unchanged. For the last estimate use a backward secant in the height of the upper tag, from $t-\eta$ to $t$ at fixed $0<\eta<t$. At $t$ the chosen projection achieves the optimum up to a vanishing error. At $t-\eta$ the **same** projection is bounded above by the unrestricted price there. The bottom tags cost $O(bI_N)$ at both heights. The limiting lower bound is $(c(t)-c(t-\eta))/\eta$. Now let $\eta\downarrow0$.

Put $P=(p_+-p_-)\cdot q/2$. The tag and word taps used for [22i (5)](a-bound-independent-of-the-number-of-columns.md#2-paying-for-the-row-at-the-hub) give, before applying the displacement estimate,
$$
               g_T(K)/N\ \ge\ L+R+D s/2+P-o(1).                   \tag{8}
$$
Indeed the lower support integral of the centered shape is $s/2$. The upper sector is still at the hub up to vanishing arcs. In the word taps only the actual word sites enter the moving group action, so the extra column tag never affects the two steep-ray errors. The chosen origin is the midpoint of the chord, so it belongs to the convex shape.

For $y\ge0$ use the displacement in which the two groups of word data go to $-q/2,q/2$ respectively. Move the bottom tags as in (7). Give **both** the row and the upper column tag velocity $y\nu$. All other tags have velocity zero. A synchronized column throughout this triangle suffices. At the two ends of the chord prepare the conditional word vectors locally. At the apex prepare the conditional row vector, including the row-count projection. This works even for dependent or nonorthogonal directions of the columns. By convex homogeneity the supporting value is at most the price of this displacement. Thus
$$
     F-P+y(p_t+p_0)\cdot\nu
         \le \frac I2\left(\ell+|y\nu+q/2|+|y\nu-q/2|\right).
$$
Eliminate $P$ between (8) and this displacement inequality at the finite stages, with each $y$ fixed. Insert the secant bounds (7) only in the passage to the indicated limits. At a differentiability point of $c$, the resulting reduction of the copying gain in (8) is bounded by the following quantity:
$$
 \inf_{y\ge0}
       \big(I\sqrt{y^2+\ell^2/4}-(R+c'(t))y\big)
              =\tfrac\ell2\sqrt{2I\delta(t)-\delta(t)^2}.            \tag{9}
$$
We used the quadratic mean for the two distances. The infimum follows by differentiating, or by a limit as $y\to\infty$ when $R+c'(t)=I$. The inequalities hold for each fixed $y$ before this optimization.

Apply the arithmetic bound of [8g](the-full-copying-gain-in-the-height-bound.md) to this test. By (8) and (9) the correction per row for the augmented test is at most the first two terms on the right in (4). The extra tags do not change the squared Frobenius norm. The same row optimization as in [22h §5](conditional-entropy-and-a-single-word-class.md#5-reduction-to-a-copying-inequality) applies by §2. Relative to the excess $e$ the augmented excess is
$$
              e+2\sum_{p\in S}\log p\,\big(c(t)-c_p(t)\big).
$$
Rearrange to get (4). Approach any $t\ge0$ from above by differentiability points. Convexity gives convergence of the derivatives to the right derivative there, and the functions are continuous. This proves the theorem, including (5).

**Scope.** These bounds and integral identities are paper results. The speeds at positive heights use the extra column in precisely the same comparison at each place. The original signed comparison is recovered at zero height. The large-height argument does not imply the speed test (5) at zero. In (3) the two speeds approach the same limit and their accumulated difference need not vanish.
