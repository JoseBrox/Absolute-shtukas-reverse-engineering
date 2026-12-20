# Signed contractions and the starting volumes

**AP-007.8e.** We prove the adelic slice inequality over the base field using **signed integer** coefficients. With [the prime laws constructed in AP-007.8d](construction-of-the-joint-prime-prices.md), this gives the starting matrix volumes and all their determinant inequalities. The construction from a chosen minimal blocked plane can be run over $\mathbf Q$ throughout the arithmetic selection and the slice argument.

The proof of [AP-002.1](../intrinsic-comparison/adelic-slice-height.md) used roots of unity and an external geometric grid theorem. Here we use [AP-007.7c §2](balanced-contractions-and-adelic-loss.md#2-the-arithmetic-grid) for the grid. The new interpolation argument works for arbitrary multilinear contractions and controls the individual archimedean norms at the same time.

## 1. Signs preserving geometric price and controlling norms

Let $H$ be an ordinary geometric price over a number field $K$. Fix boundary sites of width $W$. Write
$$
      B(s)=\sum_{z_1,\ldots,z_q} B_{z_1,\ldots,z_q}
                              \prod_{i=1}^q s_{i,z_i}
$$
where the coefficients are tensors on these sites, $q$ is fixed and the alphabets are finite. Suppose $B(\theta)\ne0$ for some choice of parameters over $K$. In power $n$ regroup the coefficients by words $z_i^n$ at each node, using a fresh variable for each word.
$$
           B_n(s)=\sum_{(z_i^n)}
              \left(\bigotimes_{j=1}^n B_{z_{1j},\ldots,z_{qj}}\right)
                           \prod_{i=1}^q s_{i,z_i^n}.
$$
For each large $n$ there are signs $s_{i,z_i^n}\in\{-1,1\}$ with
$$
\begin{split}
        H(B_n(s))&\ge n H(B(\theta))-O(\log n),\\
        \|\sigma B_n(s)\|_{\rm F}^2
             &\le n^{O(1)}
                \left(\sum_z\|\sigma B_z\|_{\rm F}^2\right)^n
                    \qquad\text{for every embedding }\sigma.       \tag{1}
\end{split}
$$
The signs can depend on the entire word at their own node. The same choice works for all embeddings.

**Proof.** The number $d_n$ of variables is at most $e^{Cn}$ for some fixed $C$. Choose $k=\lceil e^{(C+1)n}\rceil$ and a power of two $D=2^b$ with $b=O(n)$ and $kq/D\to0$. Then
$$
                         W\log\binom{kq+d_n}{d_n}=o(k).
$$
Independently in each variable use the uniform grid of $D$ odd integers from $-(D-1)$ to $D-1$. With probability tending to one the price is at least $nH(B(\theta))-1$. Indeed the choice of parameters consisting of products of $\theta$ gives $B(\theta)^n$. If a fraction greater than $kq/D$ of the grid were bad, their evaluations would span the dual of polynomials of total degree at most $kq$ by the polynomial grid zero bound. Express evaluation at the product parameters as a linear combination of at most the displayed binomial number of bad evaluations. Applying this to $B_n^k$ contradicts the ordinary sum inequality at width $W$, since coefficients have geometric price zero when nonzero. This is the interpolation principle of [AP-002.1 §2](../intrinsic-comparison/adelic-slice-height.md#2-nearly-maximal-geometric-value-on-a-grid) with a varying number of parameters.

Realize each grid coordinate as $\sum_{j=0}^{b-1}2^j\epsilon_j$ with independent fair signs, independent across coordinates. Expand $B_n$ by choosing **one digit per node**, using the same digit position for all variables of that node in a given summand. There are only $b^q$ signed tensors times scalar powers of two. For each digit pattern the expectation of the squared norm at $\sigma$ is exactly $(\sum_z\|\sigma B_z\|_{\rm F}^2)^n$. Two distinct tuples differ in a word at some node, so their cross term averages to zero. Markov's inequality and a union bound over the polynomially many patterns and the fixed embeddings bound every such squared norm by $n^{O(1)}$ times its expectation with probability tending to one. Choose a realization where this and the price bound on the grid both hold. The ordinary sum inequality gives one signed term within $W\log(b^q)$ of the grid price. This proves (1).

## 2. A slice inequality over the base field

Use the laws of AP-007.8d on $K$. Write $\mathcal L(T)$ for the left side of [its (1)](construction-of-the-joint-prime-prices.md#1-what-is-constructed). For a nonzero integral tensor $T$ at sites $y_i$ with leg alphabets $A_i$, $i\in V$, suppose that copying each label at every translate by the same nonempty finite set $P$ satisfies
$$
                     H(C_PT)\ge H(T)+cW(P).
$$
The original coefficient is kept once. Choose a nonempty subset $J$ of legs, put $a=\prod_{i\in J}|A_i|$, and at infinite $v$ let $b_v$ be the largest Frobenius norm of a slice fixing all labels in $J$. Then
$$
           2\mathcal L(T)\ \le\
                   2\sum_{v\mid\infty} n_v\log b_v+(\log a-c)_+.     \tag{2}
$$

To see this take $N=(m+1)^{|V|}$ cells and $M=m^{|V|}$ nodes as in [AP-007.7c §2](balanced-contractions-and-adelic-loss.md#2-the-arithmetic-grid). At each node declare the legs in $J$ outputs, the other legs inputs, with an extra free input of size $R$ where $\log R\ge(\log a-c)_+$. For each $\eta>0$ the geometric grid gives, at some power $\nu$, output functions of the node input words and indicator coefficients $\theta$ on those inputs with
$$
                  H(B(\theta))\ge\nu(N H(T)-\eta).
$$
For a boundary word $w$ and all the node input words $z$ let $(B_z)_w$ be the product of the $N\nu$ original coefficients after applying the output functions. This is exactly the format of §1, even if some input variables are extra free symbols.

For every embedding at $v$ the sum of squares obeys
$$
        \sum_z\|\sigma B_z\|_{\rm F}^2\le
             b_v^{2N\nu} R^{M\nu}
                     \left(\prod_i |A_i|\right)^{(N-M)\nu}.         \tag{3}
$$
Here a node $q$ receives leg $i$ from cell $q+\mathbf 1-e_i$. In the height $\sum_{i\in J}x_i$ its output cells are one layer below its input cells. Fix the boundary and process the cells in increasing height. Sum the variables of the nodes whose input cells are in the current layer. Their output cells have already been removed, while outputs in the current layer are fixed by later variables or by the boundary. All ordinary input slots being summed separate by cells. Hence one cell costs at most $b_v^{2\nu}$ and a free input costs $R^\nu$ per node. Sum any remaining free inputs at the end. There are $N-M$ boundary legs of each kind per repetition. This proves (3), including when all legs are outputs.

The signed evaluation of $B_n$ in (1) is an integral contraction at the actual meetings, grouping $n$ words at each node. Thus at every finite place and at every scale
$$
                         P_\lambda(B_n)\le nN\nu P_\lambda(T)
$$
by translation invariance and additivity. For a finite set of finite places and a fixed $\lambda>0$ apply the expected height inequality of AP-007.8d to $B_n$ and divide by $nN\nu$. In the limit $n\to\infty$ the sum of the normalized losses of $T$, with the local degree weights, is at most
$$
       \sum_{v\mid\infty} n_v\log b_v
        +\frac M{2N}\log R
        +\frac{N-M}{2N}\sum_i\log|A_i|
        +\frac{\eta}{N\lambda}\sum_{v\text{ in the finite set}}n_v .
$$
Let $\eta\downarrow0$, then $m\to\infty$. To remove the integer rounding apply the result to $T^l$ with copying constant $lc$ and $R=\lceil\exp(l(\log a-c)_+)\rceil$. Copying commutes with powers, and the slice norms and alphabet counts are multiplicative. Divide by $l$, let $l\to\infty$, then $\lambda\downarrow0$ and exhaust the places. This proves (2).

## 3. Application to the matrix volumes

Take one minimal homogeneous blocked plane over $\mathbf Q$, and construct the laws in AP-007.8d. The extension there permits using $\overline{\mathbf Q}$ for the geometric calculations. Use exactly the placements and real scores of [AP-007.3b §3](gaussian-physical-registers.md#3-physical-readings) on all words, with the same word-length ultrafilter for all tests. For a full row rank matrix $B$ of $m>0$ rows, the hub distance $h$ and the word count $D$, take
$$
     V_\Pi(B)=m\big(\Pi^*(T_n)-h\log(mD)\big).
$$
Here the star is the [Gauss extension by counts](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1087-L1109). For $J$ take the word limit of $V_H$ and then the limit $h\to\infty$. For $f_p$ use the same limits on $\mathbb E V_{P_{1/\log p}}$. In particular the local scalar $p$ has score $-1$.

All conclusions of [AP-007.4b](prime-volumes-on-the-full-word-space.md) hold, including the disjoint product rule and, for integral $B$, every finite prime set $S$, positive column prices $z$ and **every** subgradient $a$ of $J$ in the column shifts,
$$
  2\sum_{p\in S}\log p\,\big(J(B)-f_p(B)\big)
      \le \log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z.          \tag{4}
$$
Indeed AP-007.8d supplies precisely the functional rules, support inequalities and common laws for the matrix operations in §§1–3 there. For the arithmetic estimate take the same projection of a power $N$ onto column and row counts. [AP-007.4b (7)–(8)](prime-volumes-on-the-full-word-space.md#4-prime-loss-and-row-optimization) give a copying deficit at most $O(N/h)$ relative to its hub alphabet and the squared slice bound
$$
               \prod_i z_i^{-N_i}
                 \prod_l\left(\sum_i z_i|(AB)_{li}|^2\right)^{M_l}
$$
for the test with any nonsingular integral row change $A$. Here $N_i,M_l$ are the two count lists. Apply (2) to that *one* projection at all primes at scales $1/\log p$. This gives exactly (9) there. The proof from that inequality to (4) uses the row rule, convexity in the shifts and the infimum of the Hadamard bound over rational row changes. It therefore applies to the present choices, also at ties. The denominator correction gives the rational version for $S$ containing the denominator primes.

**Dependency boundary.** This derives the arithmetic starting volumes from a geometric blocked plane, including their normalization on the full word space. The separate simultaneous comparison theorem and the external grid theorem are no longer required as inputs. The proof still uses spectral geometry, the blocked comparison facts in [AP-007.8c §2](a-three-site-height-obstruction-over-the-base-field.md#2-precisely-which-order-is-used), and the results used for the geometric readings, in particular [scored exterior powers](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7477) in [AP-007.2a](two-clouds-and-the-dilute-exterior-power.md). OpenAI's modular plane theorem is one source of the initial geometry. Its independent construction, uniqueness of the choices and identification with the original marked comparison are separate questions. Paper proof.
