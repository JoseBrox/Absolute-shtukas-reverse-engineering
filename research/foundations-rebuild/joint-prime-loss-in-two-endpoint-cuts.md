# Joint prime loss in two endpoint cuts

**AP-007, two-flag comparison · Euler's team.** Two endpoint tests can each have zero prime loss, while their joint test uses the entire available determinant cost. Below are an exact tensor-power calculation for constant scores and a ratio arbitrarily close to one for a genuinely fluctuating signed two-ended chart. They rule out charging the joint loss from the two marginal *losses* alone, not from the full marked flags. They are consistent with the sharp mixed determinant inequality.

## Constant rectangular cuts

In the [AP-007.24c rectangular test](rectangular-cuts-at-one-supporting-direction.md), take the integral coefficient matrix
$$
 B=(e_1,e_1+A e_2,e_2,e_1+e_2),\qquad A\in\mathbf Z,\quad A\ge2.
$$
The constant right and left scores are $(1,1,1,0)$ and $(1,1,0,1)$, respectively. All columns are primitive, and every two-column minor is nonzero. On the right, columns $1,3$ give an integral basis at the high score. On the left, columns $1,4$ do so. The common high columns $1,2$ give exactly $\mathbf Z e_1+A\mathbf Z e_2$.

Let $k$ be the number of copies; allow at most $a$ misses on the right and $b$ on the left, where $0\le a,b\le k$. The column words are then restricted by $\#4\le a$ and $\#3\le b$. On an output coordinate with $s$ occurrences of $e_2$, the common integer image is the direct sum of the coordinate ideals
$$
                         A^{(s-a-b)_+}\mathbf Z .                     \tag{1}
$$
Indeed, a restricted column word has at most $a+b$ exceptional slots. At each of the other $e_2$ slots only the second column can contribute, and it contributes a multiple of $A$. Conversely use $e_2=B_3$ at up to $b$ slots and $e_2=B_4-B_1$ at up to $a$ other slots, using as many of these slots as possible. Use $A e_2=B_2-B_1$ at the remaining $e_2$ slots and $e_1=B_1$ elsewhere. In the expansion of this tensor every word obeys both bounds. This gives each coordinate ideal independently with one integral signed combination.

It follows that the exact finite-depth loss at $p$ is
$$
  e_{p,n}=\sum_{s=0}^k {k\choose s}\min\{n,v_p(A)(s-a-b)_+\}.           \tag{2}
$$
Each endpoint alone has zero loss at every depth, by tensoring its high unimodular basis. In the two-scale geometric function, columns 1 and 2 have the highest total score $u_R+u_L$ for every $u_R,u_L>0$ and span the whole rational output. Thus the normalized value is $u_R+u_L$ and its derivative is $(1,1)$. The prescribed windows of 24c can consequently use $\eta_k=2k^{-1/8}$ and $a=b=\min(k,\lfloor k\eta_k\rfloor)$. At its depths $n_k=\lceil k^{5/4}\rceil$, the cap in (2) is eventually inactive at each fixed prime. The sum without the cap lies between $v_p(A)(k2^{k-1}-(a+b)2^k)$ and $v_p(A)k2^{k-1}$. Its quotient by $k2^{k-1}$ tends to $v_p(A)$.

For the combined scores $(2,2,1,1)$, the unique top basis gives shift gradient $d=(1,1,0,0)$. In the [real determinant price](the-prime-loss-of-a-whole-flag.md#1-statement), the term of columns $1,2$ in Cauchy–Binet gives $C_B(d)\ge 2\log A$; sending the prices of columns 3 and 4 to zero gives equality. Thus the limiting twice-weighted all-prime loss is exactly the real price.

The same calculation applies to a block-diagonal sum of these charts, with the same four scores on corresponding columns. On a tensor block with parameters $A_t$ in the different slots and $e_2$-support $S$, the generator is
$$
             \gcd_{\substack{W\subseteq S\\|W|\le a+b}}
                         \prod_{t\in S\setminus W}A_t,                \tag{3}
$$
Here $W=S$ is allowed exactly when $|S|\le a+b$, and the empty product is one. Every coordinate term is divisible by this gcd. Conversely the expansion above realizes each product as a pure witness, and Bézout's identity realizes the gcd using the same allowed domain. In a block with $A_1=2,A_2=3$, $S=\{1,2\}$ and one allowed miss, the paid products can be $2$ or $3$, so no single such assignment is a unit at every prime, but their difference is a unit. One common integral witness need not come from one common choice of pivots.

## A fluctuating signed chart

Choose relatively prime positive integers $u,v$ and the coefficient columns
$$
               B=(e_1,(u,v)^t,e_2,(v,-u)^t).
$$
Take one nonconstant centered signed score $X$ on one end and another $Y$ on the other end. Use the independent two-end scalar law on these two fixed frames, as in [AP-007.11a](separating-opposite-readings-of-the-same-word.md) and [AP-007.11e](scalar-disintegration-from-residue-ranks.md). On each end the positive and negative readings are named scores in a single frame. Disintegration can therefore be applied twice, using positive rescalings of the indicated signed readings. For $0<\epsilon<1$ put the four combined scores in order
$$
                  X+\epsilon Y,\quad \epsilon X+Y,\quad
                  -X+\epsilon Y,\quad \epsilon X-Y.
$$
On one end alone the two scores of smaller absolute magnitude are tied between the outer scores. Each threshold image is primitive. For the $X$ end this uses that one axis together with the two tilted columns spans $\mathbf Z^2$: their off-axis coordinates have gcd one. For the $Y$ end both axes accompany one tilted column as soon as the middle scores enter. A lone top column on either end is primitive.

With both ends present, the top pair almost surely consists of the axis chosen by the sign of $X$ and the tilted column chosen by the sign of $Y$. The cross comparisons use $|X|+|Y|>\epsilon|X-Y|$. All four sign pairs have probability $1/4$. Two top bases have determinant of absolute value $u$, and two have determinant of absolute value $v$. Each determinant is the second Smith factor, since the first selected column is primitive. For scalar scores $z_i$ at one point of this probability law, the unshifted geometric and prime values at scale $T$ are the respective maxima over two-element bases $I$:
$$
 \max_I T\sum_{i\in I}z_i,\qquad
 \max_I\left(T\sum_{i\in I}z_i-v_p(\det B_I)\right).
$$
For a direct proof, choose a maximizing basis $I$ in the prime formula. If the $i$-th coordinate of $B_j$ in this basis is nonzero, Cramer's rule and comparison with $I-i+j$ give $Tz_j-v_p((B_I^{-1}B_j)_i)\le Tz_i$. Thus every shifted column is contained in the direct sum of the shifted chosen lines, which is already present among the inputs. The volume is the displayed maximum. With valuations omitted the same argument gives the geometric identity. Disintegration gives the expectations. Their difference lies between zero and the valuation for the top pair, since all coefficients are integral. At each point off the ties it eventually equals this valuation as $T\to\infty$ because the top pair has a strict positive score gap. Bounded convergence gives
$$
                \Delta_p=\tfrac12\bigl(v_p(u)+v_p(v)\bigr).
$$
The [whole-flag formula](the-prime-loss-of-a-whole-flag.md#1-statement) identifies this with the supremal ordered loss of the actual flags. No separate disintegration of raw joint flag samples is needed.

The shift gradient is $(1/2,1/2,1/2,1/2)$ from the unique top pair off the null set of ties and the equal sign probabilities. Prices $1,(u^2+v^2)^{-1},1,(u^2+v^2)^{-1}$ give Gram $2I$ and all leverages $1/2$. The gradient condition in log prices is sufficient for optimality because the log determinant is a log sum of exponentials by Cauchy–Binet. Consequently
$$
 2\sum_p\log p\,\Delta_p=\log(uv),\qquad
 C_B(d)=\log\bigl(4(u^2+v^2)\bigr).
$$
With $v=u+1$ the difference tends to $\log 8$ and the ratio tends to one, even though the two individual losses are zero. The test is therefore genuinely joint even in rank two. It neither disproves a common allocation using the actual joint flags nor constructs one.
