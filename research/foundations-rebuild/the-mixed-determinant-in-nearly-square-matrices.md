# The mixed determinant in nearly square matrices

AP-007.30c · Persistent · Paper proof

The number of columns may be restricted to at most $1.01$ times the number of rows. In this range the general bound has an error of order $\sqrt{\log M}$ per row, where $M$ is the row count. **Any** uniform improvement to $o(\sqrt{\log M})$ proves the sharp comparison in every size. The same test suffices on integer matrices $[I_M\mid D]$ with subpolynomial entries and subpolynomial numbers of nonzeros in each row and column. There is also a version with just one upper cut per column at a single depth of order $\sqrt{\log M}$.

The mechanism is an exact identity. Complete the rows of a matrix to a basis. In a tensor power take all row words with at least a specified number of letters from the original rows. The prime losses and the real log determinant, separately, multiply by the number of ways of being one letter short in the other positions, times the number of positions. Even a small violation would therefore grow like the square root of the logarithm of the row count in this restricted class. The calculation uses the same scores throughout each slot.

## 1. The two tests

Use the signed readings of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), with arbitrary frames and shifts, and natural logarithms. A list $X$ has one elementary score $X_i$ per column. For a full row rank integral matrix $B$ put
$$
 \begin{split}
  L_p(B,X)&=J(B;X)-f_p(B;X),\\
  h(B)&=\tfrac12\log\det(BB^t),\\
  E_S(B,X)&=\sum_{p\in S}\log p\,L_p(B,X)-h(B).
 \end{split}                                                     \tag{1}
$$
Here $J$ is total geometric volume and $f_p$ is expected total local volume at scalar price $-v_p$. The set $S$ of rational primes is finite. For one upper cut $U_i$ per column, let
$$
 r(B,U)=r\left(\sum_i B_i U_i\right),\qquad
 e_{p,n}(B,U)=n\,r(B,U)-w_{p,n}
                \left(\sum_i B_i(\Lambda_p U_i)_n\right)
$$
as in [24b (1)](one-cut-formula-for-the-full-mixed-determinant.md). Here $r$ is generic rank, $\Lambda_p$ is the primitive lift, the subscript $n$ denotes reduction to depth $n$, and $w_{p,n}$ is length. The sum inside the length is the raw image. Full and empty cuts are allowed.

Fix **any** $0<\epsilon<1$. Use sequences of matrices $C=[I_M\mid D]$ with $M\to\infty$ and at most $(1+\epsilon)M$ columns. Set $u=\sqrt{\log M}$. For a positive constant $K$ fixed along a sequence impose
$$
 \begin{array}{ll}
   |C_{ji}|\le \exp(Ku), & h(C)\le K M u,\\
   \#\{\text{nonzeros in any one row or column}\}
                               \le \exp(Ku\log(2+u)).
 \end{array}                                                       \tag{2}
$$

**Theorem.** Each of the following assertions, tested for every fixed $S,K$, is equivalent to the full sharp mixed determinant comparison.

* For any lists $X$ on these matrices,
  $$
           \limsup \frac{E_S(C,X)}{M u}\le 0 .                      \tag{3}
  $$
* For any upper cuts $U$ on these matrices with $r(C,U)\ge (1-\epsilon)M$ and any common depth $u/K\le n\le Ku$,
  $$
       \limsup \frac{\sum_{p\in S}\log p\,e_{p,n}(C,U)-h(C)}
                          {M u}\le0 .                              \tag{4}
  $$

In (3) it suffices to allow centered lists in the sense that their **average** input mean is zero, with average second moment at most $K\log M$. In (4) it suffices that the nonconstant cuts use one common threshold on a list with this centering and moment bound, up to full cuts used for padding.

One can require even more in both tests. Assign integer degrees in $[0,Ku]$ to the rows and columns. Each identity column has the degree of its row. In every other column a nonzero entry requires a strict increase of degree from column to row. Require that, for the two diagonal degree matrices $H_{\rm row},H_{\rm col}$,
$
        \operatorname{rank}(H_{\rm row}C-C H_{\rm col})\le K M/u .
$
No degree has to be chosen using the physical scores or the primes.

The full comparison means [23e (4)](the-prime-loss-of-a-whole-flag.md), with arbitrary multiplicities in the column basis polytope, optimization at each prime **inside** the expectation, and the optimized real determinant. In particular it implies both tests with zero error at finite size, by Fenchel's inequality at a supporting shift and by [24b (6)](one-cut-formula-for-the-full-mixed-determinant.md). Conversely it is enough to prove $E_S\le0$ on all integral matrices at all shifted lists. Indeed one can dilate any such list and use [24b §5](one-cut-formula-for-the-full-mixed-determinant.md#5-prices-conjugates-and-the-boundary-of-the-argument), including its argument for ties and rational rescaling. No exchange of a conjugate and an expectation is required.

For comparison, [22i (1)–(2)](a-bound-independent-of-the-number-of-columns.md) gives $O_\epsilon(Mu)$ here. The entropy of a column law is between $\log M$ and $\log M+\log(1+\epsilon)$. In the first branch of that formula take the square root of the difference of the squares. In the other branch use $|\Delta|\ge R\ell/I$ in the notation there. The bound also applies to the cut test by dilation. Thus the distinction between the two orders of error is essential to this reduction.

## 2. Completion and row selection

Suppose first that the columns of $B$ generate $\mathbf Z^m$, where $B$ has $m>0$ rows and $l>m$ columns. Write $c=l-m$. The rows extend to an integral unimodular matrix $P$ of order $l$ by Smith reduction. Call the first $m$ row indices $F$ and the remaining $c$ indices $G$. On the $l^N$ columns of $P^{\otimes N}$ use
$$
                    X_{\mathbf i}=\bigoplus_{a=1}^N X_{i_a},
$$
where $\oplus$ is the sum on disjoint supports. A slot contains a copy of the entire original list. Let $A_{N,j}$ be the submatrix keeping the row words with at least $j$ letters in $F$. For $1\le j\le N$ write
$$
 M_{N,j}=\sum_{k\ge j}\binom Nk m^k c^{N-k},\qquad
 b_{N,j}=N\binom{N-1}{j-1}m^{j-1}c^{N-j}.
$$

**Exact identities.** At every prime and for every such $N,j$,
$$
 \boxed{\quad L_p(A_{N,j},X^{(N)})=b_{N,j}L_p(B,X),\qquad
                  h(A_{N,j})=b_{N,j}h(B).\quad}                     \tag{5}
$$
The first identity holds before averaging as well, on the joint product tables. In particular it holds for any common dilation and in its limit.

Here is a useful version of the calculation. For a volume $V$ put $V_U=V(P;X)$ and $V_F=V(B;X)$. Count each retained row word with weight
$$
       \frac{k}{m} V_F+\frac{N-k}{c}(V_U-V_F)
                  \quad(k\text{ letters in }F).
                                                                    \tag{6}
$$
The sum is the selected volume. Indeed split by the first letter. If $J_0$ and $J_1$ are the suffix sets at thresholds $j-1$ and $j$, the selection is
$$
       (F\times J_0)\ \cup\ ((F\cup G)\times J_1),
                       \qquad J_1\subseteq J_0 .
$$
By [22o (2) and §5](duality-on-one-factor-suffices-for-interchange.md), the volume of this union is the sum of the two rectangle volumes minus that of $F\times J_1$. Start with the two full strips and delete only rows outside the intersection. Submodularity preserves the equality. Thus the first-letter contribution is
$|J_0|V_F+|J_1|(V_U-V_F)$ and the suffix contribution is $mV(J_0)+cV(J_1)$. Induction proves (6), with empty and full suffix sets included. This calculation applies at the geometric and individual local prices. It is the two-block version of [24k (12)](how-much-of-a-mixed-index-survives-row-projection.md#6-the-original-scores).

The same rule holds for $h$, omitting input labels. Subtract the orthogonal projections on the top row space from the bottom rows of $P$. The change on the retained words is triangular of determinant one since replacing a bottom letter by a top letter preserves the selection. Row blocks for different sets of top positions are now mutually orthogonal. Their Gram determinants multiply, and each block is a tensor product. This gives (6) using $h(P)-h(B)$ on the bottom rows.

For the full matrix $P$ both $h$ and $L_p$ vanish, by unimodularity and the row rule. In (6) the coefficient of $V_F$ summed over the retained words equals $b_{N,j}$. In each position the two terms cancel for suffixes with at least $j$ top letters among the other positions. Only those with exactly $j-1$ remain. This proves (5).

For example, at $N=2,j=1$ the retained words have both top letters or just one. Their number is $m^2+2mc$ but the multiplier is $2c$. The multiplier counts only the transitions between the two row sets.

Set $\theta=m/l$ and take $j=\lceil N\theta\rceil$ from now on. Write $M_N=M_{N,j}$ and $b_N=b_{N,j}$. The central limit theorem and Stirling's formula give
$$
 \frac{M_N}{l^N}\longrightarrow \tfrac12,\qquad
 \frac{b_N}{M_N\sqrt N}\longrightarrow
              \frac{2}{l\sqrt{2\pi\theta(1-\theta)}}>0.              \tag{7}
$$
In fact, for $j=N\theta+s\sqrt{N\theta(1-\theta)}+O(1)$, replace $1/2$ by $1-\Phi(s)$ and the second limit by $\varphi(s)/(l\sqrt{\theta(1-\theta)}(1-\Phi(s)))$, with standard normal distribution function $\Phi$ and density $\varphi$.


## 3. One cut with controlled depth

Argue by contraposition. A failure gives $E_S(B,X)>0$ for some integral $B$ and a fixed finite $S$ by §1. We can arrange
$$
                        B=[I_m\mid B_0] .                          \tag{8}
$$
In detail, for the old matrix $B'$ first multiply by a large positive integer $a$ and include the primes of $a$ in $S$. The scalar row term adds $m\log a$ to each side of the comparison and the other added losses are nonnegative. Append identity columns with constant score $-T$. Their volume contributions tend to zero as $T\to\infty$ at the geometric and expected local places, by the floor limit for the full-rank image. The real cost above $h(aB')$ is
$\tfrac12\log\det(I_m+a^{-2}(B'B'^t)^{-1})$. Choose $a$, then $T$, to retain a strict violation. Reorder columns. Translate the scores by one constant so their uniform mean is zero, which leaves all losses unchanged.

Use
$$
             P=\begin{pmatrix} I_m&B_0\\0&I_c\end{pmatrix}
$$
in §2. The selected rows on their same column indices form a unimodular upper triangular matrix in order of decreasing number of top letters. Invert this submatrix on the left to write $A_N=A_{N,j}$ in the form $[I_{M_N}\mid D_N]$, reordering the inputs with their scores. Everything in (5) is unchanged. For brevity we continue to denote the reduced matrix by $A_N$.

By (5)–(7), for some $\eta>0$ and all large $N$ we have
$$
       M_N^{-1} E_S(A_N,X^{(N)})\ge\eta\sqrt N,\qquad
                  h(A_N)/M_N=O(\sqrt N).                            \tag{9}
$$
There is a useful uniform second moment bound. Write $Y_N$ for the geometric output height and $Z_{N,p}$ for the local output height relative to the unit, with expectation over the price samples included. The heights use rank divided by $M_N$. Then
$$
            \mathbf E Y_N^2,\quad \mathbf E Z_{N,p}^2\ \le C N       \tag{10}
$$
for a constant independent of $N$. Indeed the uniform average of the second moments on the $l^N$ inputs is $N$ times the original average, by independence in a product column and the centering. The local marginal calculation for each single score is the same. For $s\ge0$, the total expectation of $(Z_{N,p}-s)_+$ multiplied by $M_N$ is bounded by the sum of the corresponding input expectations. Adjoin the unit at level $s$ to the output and bound the gain by adding the inputs one by one, using integrality. For the negative part add a floor at $-s$ to every input. Its image supplies the full output floor by integral surjectivity, and the gain is bounded by the sum of the input gains. These are the image estimates of [24k §7](how-much-of-a-mixed-index-survives-row-projection.md#7-a-single-elementary-cut-per-input). The same proof works geometrically. Integrate both bounds in $s$ and use $l^N/M_N=O(1)$. This proves (10).

We now take a second power of order $k$, **fixed independently of $N$**. Write $C_N=A_N^{\otimes k}$, $M=M_N^k$ and $\mu_N=\mathbf E Y_N=J(A_N)/M_N$. Take the upper cuts of the summed scores at
$$
            t=k\mu_N-k^{3/4}\sqrt N,\qquad
            n=\lceil k^{5/4}\sqrt N\rceil .                         \tag{11}
$$
The geometric rank fraction is at least $1-C k^{-1/2}$ by independent convolution and Chebyshev, as in [24b §2](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate). The relative output height $Z$ of the power at $p$ has mean $k f_p(A_N)/M_N$ and second moment at most $C k^2 N$ by the product law and the triangle inequality. Here and below arguments of volumes denoting the summed input list are understood. We do not need concentration of a prime average.

Apply [24b (8)](one-cut-formula-for-the-full-mixed-determinant.md#3-a-one-sided-inclusion-at-the-primes) at unit dilation. The raw primitive inputs lie in the clips of the shifted scores to $[-n,0]$, so
$$
 \begin{split}
 \frac{e_{p,n}(C_N,U)}M
 &\ge\mathbf E\min\{n,(t-Z)_+\}-n(1-r(C_N,U)/M)\\
 &\ge k\frac{L_p(A_N,X^{(N)})}{M_N}-O(k^{3/4}\sqrt N).
 \end{split}                                                       \tag{12}
$$
Indeed $\min\{n,x_+\}\ge x-x^2/n$, and (10) gives $\mathbf E(t-Z)^2=O(k^2N)$. The constants are independent of $k,N$. As $h(C_N)/M=k h(A_N)/M_N$, we obtain
$$
         \frac{\sum_{p\in S}\log p\, e_{p,n}(C_N,U)-h(C_N)}M
                  \ \ge\ (\eta k-O_S(k^{3/4}))\sqrt N .             \tag{13}
$$
Choose $k$ so large that the coefficient is positive and the missing rank fraction is below $\epsilon/4$. Thus the one-cut assertion would fail at a depth comparable to $\sqrt{\log M}$. The aspect ratio $l^{Nk}/M$ is bounded by a constant depending on $k$.

## 4. Reduction of the entries

Here is the explicit matrix in §3. On the full tensor space let
$$
     D=\sum_{a=1}^N I^{\otimes(a-1)}\otimes
                  \begin{pmatrix}0&B_0\\0&0\end{pmatrix}
                       \otimes I^{\otimes(N-a)} .
$$
It raises the number of top letters by one. The summands commute and square to zero, so $\exp D=P^{\otimes N}$. Use $a,b$ for row and column degrees, the numbers of top letters. In the block $a\ge j>b$ the off-diagonal part of the reduced matrix is
$$
 \begin{split}
   (D_N)_{ab}
      &=\sum_{d=j}^{a}\frac{(-1)^{a-d}}{(a-d)!(d-b)!}
                                                   (D^{a-b})_{ab}\\
      &=\frac{(-1)^{a-j}}{(a-j)!(j-1-b)!(a-b)}(D^{a-b})_{ab}.
 \end{split}                                                        \tag{14}
$$
Indeed the inverse on the retained indices is the exponential of the negative restricted operator. Use the partial alternating binomial sum in the second line. Entry by entry the multiplier of the product of changed letters is $(-1)^{a-j}\binom{a-b-1}{a-j}$. A term can only change bottom letters to top letters, leaving all other indices identical.

Equivalently, writing $H_+,H_-$ for the diagonal degree matrices of the retained and omitted words, respectively,
$$
          H_+D_N-D_N H_-= \exp(-D_{++}) D_{+-}\exp(D_{--}),         \tag{15}
$$
where $D_{++},D_{+-},D_{--}$ are the blocks of $D$. This follows by multiplying (14) by $a-b$. The middle block on the right maps only degree $j-1$ to degree $j$. Consequently the rank of the left side is $O(M_N/\sqrt N)$. This is a rank statement about the **difference** in (15). Solving for $D_N$ requires division by $a-b$, which can increase rank.

For example take $m=c=1$, $B_0=(1)$, $N=4$, $j=2$. The omitted words have degrees zero and one. The reduced row indexed by a subset $A$ of size $a\ge2$ has entries $(-1)^{a-2}(a-1)$ at the empty set and $(-1)^{a-2}$ at each singleton in $A$, with zero elsewhere. The five columns are independent. In fact a linear relation on pairs makes the four singleton coefficients equal, and a triple then forces all coefficients to vanish. The difference in (15) has rank four. The [finite check](check-nearly-square-matrices.py) also verifies (5) on constant-score examples at two and seven by enumerating the maximal minors.

## 5. Restriction to a central interval

In each of the $k$ blocks retain only degrees within $R\sqrt N$ of $N\theta$, with $R$ a sufficiently large **constant**. Discard the other rows and columns. Since $k$ is fixed, the number of discarded rows plus columns is at most $\delta M$, where $\delta$ can be made arbitrarily small before sending $N$ to infinity. This follows by the binomial tail bound and the bounded aspect ratio. Every retained row keeps its own identity column, so the resulting matrix still has form $[I\mid D']$. Its real log determinant cannot increase. For row deletion the full row Gram is at least the identity and hence the Schur complement of any retained principal block is at least the identity, by inverting. For column deletion use the positive semidefinite order.

Each row or column deleted costs at most one unit of generic rank and cannot increase the length of the raw image at any depth. Thus the loss in the left hand prime sum of (13) is at most $\delta M n\sum_{p\in S}\log p$. Choose $\delta$ small enough to preserve a positive constant times $M\sqrt N$ in (13) and a rank fraction above $1-\epsilon$. By (14) every retained entry is at most $\exp(O_{R,k,B}(\sqrt N))$ in absolute value. Each row or column has at most $\exp(O_{R,k,B}(\sqrt N\log N))$ nonzeros, by choosing the changed positions and letters. This proves the size estimates.

The additional degree condition follows too. Use the sum of degrees over the $k$ blocks. On one block the difference for the whole matrix $A_N$ vanishes on the identity columns and is (15) elsewhere. On the power it is the sum of $k$ tensor products with this difference in one position and $A_N$ elsewhere. Its rank is therefore $O_k(M/\sqrt N)$, and restriction to retained entries cannot increase that rank. The degrees now lie in an interval of length at most $2kR\sqrt N$. Subtract the same integer at both ends of the matrix to start the interval at zero. Each nonidentity column changes at least one degree strictly on every nonzero entry.

Finally append a block identity with full cuts until the column count is at most $1+\epsilon$ times the row count. The row count increases by at most a fixed factor, the real cost and prime losses are unchanged, and the rank fraction can only increase. In particular $u$ for the new size is still comparable to $\sqrt N$. The input scores remaining after deletion have average second moment $O_k(N)$ by the input calculation for (10) and the bounded proportion discarded. Subtract their common average mean and change the threshold by the same amount. Use degree and score zero on the padding, with full cuts specified separately. Enlarging $K$ by a fixed factor gives a violation of (4) with all the claimed restrictions.

For (3) trim directly in (9), with $k=1$. Temporarily clip every input to $[-A\sqrt N,A\sqrt N]$. By the input second moment estimate the sum of the mean absolute changes is $O(M_N\sqrt N/A)$. This bounds the change in each volume by the image inequality, since clipping in one frame has the scalar $L^1$ distance. The same estimate applies on the retained list. For these clipped inputs the output lies between the same floor and ceiling on all rows, by integrality and the identity columns. Project away the discarded rows. The kernel volume has absolute value at most $A\sqrt N$ times the number of these rows, by the floor and ceiling inclusions. Next erase the discarded columns. On the retained rows this has the same effect as putting them at the floor, since all retained identity columns are still present. The cost in volume is at most $2A\sqrt N$ times their number. Undo the clipping on the retained list. First choose $A$ sufficiently large and then $\delta$ sufficiently small in terms of $A,S,\eta$. Thus a positive multiple of $M_N\sqrt N$ in (9) survives. Center and pad by an identity with constant scores to finish (3).

**Scope.** These equivalences concern the original reconstructed signed tables. In particular (12) uses the raw modular image on the very same upper cuts. The estimates prove no strict improvement over the square-root error in (3) or (4). Establishing either improvement would settle the full determinant comparison.

## Integration note

Persistent’s original [AP-007.30c proof and checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/9e01beab882873acb8d0c8e615d779f733799234) were audited against the original signed-volume and single-cut rules. The constant-score checker was replayed unchanged; independent exact checks also covered the Gram multiplier, the signed reduction and commutator entries, and losses under raw trimming. [The supplied checker output](check-nearly-square-matrices-output.txt) is for exact finite integer controls, not arbitrary physical flags.

The multiplier (5) is a signed-volume identity on the common samples for each fixed calculation. It is not an identity for a fixed raw cap and chosen upper cut. For instance, take \(B=(1,2)\), constant scores \((0,1)\), the upper cut at 1, and prime 2. At every depth at least one, the raw deficiency is 1. For the two-slot threshold row space at \(N=2,j=1\), the upper cut at summed score 2 selects only the bottom–bottom column, whose three kept entries are \((4,2,2)\); its raw deficiency is again 1, not twice the single-slot deficiency. This does not affect the theorem: §3 uses the separate one-sided bound (12) on the actual raw primitive image. Also, the near-square aspect ratio is attained by the final identity padding, not the median selection alone.
