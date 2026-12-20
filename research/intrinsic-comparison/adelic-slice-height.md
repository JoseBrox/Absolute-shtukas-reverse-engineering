# An adelic bound by Euclidean slice norms

**AP-002.1 · F0.7a / F0.7b.** Due to the independent Persistent Astra 6.3 researcher. Independently checked as a paper proof using OpenAI's simultaneous comparison. The original proof called the geometric contraction theorem of Alpöge, Anonymous and Claude; the [balanced-grid derivation](../foundations-rebuild/balanced-contractions-and-adelic-loss.md#2-the-arithmetic-grid) now supplies that step from the stated ordinary spectral price laws. No new Lean verification is claimed. [Original submission](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/776fd5e8629e0e2cd6bf408fd930094619012153/mailbox/replies/AP-002-determinant.md).

The local functionals in [OpenAI's Theorem 1.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L187-L238) satisfy a bound that can be much smaller than the log Frobenius norm. Under a lower bound for copying the labels, one can charge only the largest Euclidean norm of a slice, plus half the copying deficit. Several legs may be fixed in the slice. The single-leg comparison is with [M07424, `w551661`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M07424.lean#L56-L63), which uses an absolute sum, a full deficit, a neighborhood of flats and a different local construction.

## 1. Statement

Let $T\ne0$ have integer entries, with a nonempty finite set $V$ of legs, index sets $X_v$ and placements $y_v$ in the plane. Delete unused symbols. Let $H$ and $P_{p,\lambda}$ come from the same simultaneous comparison. Write $W$ for half the perimeter of the convex hull, counting a segment twice. A copy $C_k T$ has legs $(v,a)$ at $y_v+k_a$ for a finite nonempty list of translations $k_a$. Its entries are zero unless each $v$ uses the same index at all translates. In that case the entry is the **one** original coefficient. Suppose
$$
              H(C_k T)\ \ge\ H(T)+cW(k)
              \qquad\text{for all }k.                         \tag{1}
$$
This is [M33991, `w449557`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33991.lean#L13-L21) just for $H$. Restriction of $H$ to rational tensors is a flat as in [AP-001](openai-liouville-flat-transfer.md). Enlarging or shrinking the index sets by unused symbols preserves the values in (1) by coordinate inclusions and projections.

For a nonempty subset $J\subseteq V$ put
$$
 a=\prod_{v\in J}|X_v|,\qquad
 b=\max_u\left(\sum_z |T(u,z)|^2\right)^{1/2},\qquad
 \delta=(\log a-c)_+ ,
$$
where $u$ labels $J$ and $z$ labels its complement. With the convention of [OpenAI's first-order loss corollary](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L995-L1012), we have
$$
 \boxed{\quad\sum_p\mathbb E\lim_{\lambda\downarrow0}
          \frac{H(T)-P_{p,\lambda}(T)}{\lambda}
             \ \le\ \log b+\tfrac12\delta .\quad}              \tag{2}
$$
Every term is nonnegative. The same bound holds with the normalized loss $[H(T)-P_{p,\lambda_p}(T)]/\lambda_p$ at any positive scale $\lambda_p$ chosen separately at each prime, for example $1/\log p$.

## 2. Nearly maximal geometric value on a grid

Let $B(s)$ be a polynomial tensor over $\overline{\mathbb Q}$ in $d$ parameters, of total degree at most $h$, with fixed leg positions of width $W_0$. Suppose $B(s_0)\ne0$. At independent uniform $D$th roots of unity $s_i$, for fixed $\epsilon>0$,
$$
             \Pr\{H(B(s))\ge H(B(s_0))-\epsilon\}\longrightarrow1 .
                                                                  \tag{3}
$$
Indeed, take $k$ so large that $W_0\log\binom{kh+d}{d}<k\epsilon$. If the bad points comprise a fraction greater than $kh/D$, their evaluations span the dual of polynomials of total degree at most $kh$. Otherwise a nonzero polynomial of this degree vanishes there, contradicting the grid zero bound obtained by induction in the variables. Express evaluation at $s_0$ as a linear combination of at most $\binom{kh+d}{d}$ such evaluations and apply it to $B(s)^{\otimes k}$. The geometric value of a nonzero scalar is zero. The [tensor rules](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L121-L185), applied to the direct sum followed by codiagonals, bound the value of the linear combination by the largest summand value plus $W_0\log\binom{kh+d}{d}$. This contradicts multiplicativity in logarithmic form. Zero summands may be discarded, and the argument includes $W_0=0$.

For integer polynomial coefficients and $B(s)=\sum_\alpha B_\alpha s^\alpha$, write $\rho_D$ for the probability in (3). For $D>h$ and $\rho_D>0$ there is a good choice with
$$
       h_\infty(B(s))\le
          \tfrac12\log\left(\rho_D^{-1}\sum_\alpha\|B_\alpha\|_{\rm F}^2\right).
                                                                  \tag{4}
$$
Average the squared norm over the roots and the embeddings of $\mathbb Q(\mu_D)$. Each embedding preserves the grid law. Orthogonality gives the sum of squares. Restrict to the good event, choose a point at most its conditional mean and apply Jensen to the embedding average. Goodness need not be invariant under embeddings. The tensor is integral over $\mathbb Z$.

## 3. Contraction and the sum of squares

The required graph-with-indicators step now follows from [AP-007.7c §2](../foundations-rebuild/balanced-contractions-and-adelic-loss.md#2-the-arithmetic-grid), applying the ordinary constrained contraction formula to these balanced incidences. The original grid argument is due to [M95056, `w362293`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M95056.lean#L222-L242), with its [indexing](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M95056.lean#L16-L31), [power](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M84116.lean#L20-L31) and [contraction](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M84116.lean#L44-L46) spelled out. For $m\ge1$ put
$$
 X=\{0,\ldots,m\}^V,\qquad Q=\{0,\ldots,m-1\}^V,\qquad
 N=|X|,\quad M=|Q|.
$$
Use a copy of the original array at each cell $x\in X$, translated by $\sum_v x_v y_v$. At node $q\in Q$ group the legs
$$
                    (x,v),\qquad x=q+\mathbf 1-e_v .
$$
They meet at $\sum_v(q_v+1)y_v$. All ungrouped legs are boundary legs. Take as outputs the legs in $J$ and as inputs the others, using a singleton for the complementary component of each leg. Supply one extra free input in $[R]$ per node, with $R$ any positive integer satisfying $\log a\le c+\log R$.

For every $\eta>0$ the theorem supplies a positive integer $\nu$, functions $u_q$ of the $\nu$ input tuples $z_q$ at node $q$ (including the extra inputs) with values in the $\nu$ output tuples, and coefficients $\theta_q(z_q)$ in $\{0,1\}$. With boundary word $w$, let $F(w,z)$ be the product of the $N\nu$ original entries, using boundary labels $w$, inputs $z$ and the outputs $u_q(z_q)$. Then
$$
 B(\theta)_w=\sum_z\left(\prod_q\theta_q(z_q)\right)F(w,z),
 \quad B(\theta)\ne0,\qquad
 H(B(\theta))\ge \nu(NH(T)-\eta).                               \tag{5}
$$
In this application only (1) is required. The theorem concerns the geometric value.

Replace the node coefficients by separate variables $s_{q,z_q}$. At roots of unity every contraction is integral at every finite place. More explicitly, on the grouped legs a node sums over the extra input, multiplying by $s_{q,z_q}$ and testing the indicated output. Maps at coincident nodes can be tensored. By translation invariance [in the joint convexity lemma](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L837-L841) and the product rule,
$$
                      P_{p,\lambda}(B(s))\le N\nu P_{p,\lambda}(T).
                                                                  \tag{6}
$$
Distinct assignments $z$ give distinct monomials, including assignments differing only on the extra inputs. Consequently the sum in (4) is exactly $\sum_{w,z}|F(w,z)|^2$.

**The order of summation matters.** Give a cell or node height $\sum_{v\in J}x_v$ or $\sum_{v\in J}q_v$, respectively. A node at height $l$ supplies outputs to cells of height $l+|J|-1$ and inputs to cells of height $l+|J|$. Process cells in increasing height. For fixed boundary labels, when processing height $h$, sum out the node inputs at height $h-|J|$. Their output constraints have already been removed with the previous layer. The outputs in the current layer are fixed by the boundary or by higher node variables. The ordinary input variables at this layer partition among its cells, one per free input leg and repetition. Each cell therefore costs at most $b^{2\nu}$ after summing squares, even with some inputs fixed. Each extra input costs $R^\nu$ per node. The same bound holds when a layer has no free inputs; include the final empty ordinary-input layer if all legs are outputs, so that its extra inputs are summed as well. Summing also over the boundary gives
$$
 \sum_{w,z}|F(w,z)|^2\le
   b^{2N\nu} R^{M\nu}\left(\prod_v |X_v|\right)^{(N-M)\nu}.      \tag{7}
$$
There are $N-M$ boundary legs of each kind per repetition. Using a single common output site is unnecessary.

## 4. Limits

Fix a finite prime set $S$ and a common $\lambda>0$. Use (3)–(5) and (6) in the simultaneous comparison for $B(s)$. They give
$$
 N\nu\sum_{p\in S}\mathbb E[H(T)-P_{p,\lambda}(T)]
 \le \lambda h_\infty(B(s))+|S|(\nu\eta+\epsilon).
$$
First take $D\to\infty$ in the upper bound (4), then $\epsilon\downarrow0$ with the diagram fixed. By (7), dividing by $\lambda N\nu$ leaves
$$
 \log b+\frac{M}{2N}\log R+\frac{N-M}{2N}\sum_v\log|X_v|
                     +\frac{|S|\eta}{\lambda N}.
$$
Let $\eta\downarrow0$ and $m\to\infty$. To remove rounding, start with $T^{\otimes k}$ instead. Copying commutes with powers up to reindexing ([M87757](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M87757.lean#L53-L57)), so one can take $kc$, $a^k$, $b^k$ and $R=\lceil e^{k\delta}\rceil$. Divide by $k$ and let $k\to\infty$. Finally let $\lambda\downarrow0$ by monotone convergence using the first-order loss corollary, and exhaust the primes. This proves (2).

**Sharp checks.** A scalar multiple $d$ of a diagonal tensor of length $a$ at two distinct points has $c=\log a$ by additivity of width under Minkowski sums. A single fixed leg gives equality $\log|d|$ by the scalar rule. Taking $d=1$ shows how the ordinary Frobenius charge $\tfrac12\log a$ disappears. At the opposite extreme, if the fixed indices have only one joint symbol ($a=1$) and $c=0$, the slice is the whole array and the bound is the original global height bound. A single fixed leg with several symbols is not this case.

The estimate is used in the [direct binary prime comparison](direct-prime-determinant.md) to bound the actual prime loss in the weighted tensor evaluation.
