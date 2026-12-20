# Unit prices on binary incidence matrices

**AP-007.7g.** The full arithmetic determinant inequality is equivalent to its **unweighted** case on zero-one matrices with at most three ones per column. This includes the assertion at **every** subgradient. The auxiliary labels can be copies of the original labels and the auxiliary shifts need rise by just one. In this statement unweighted means that the positive column prices in the determinant are all one. The label shifts remain variable.

The two mechanisms are different. An incidence presentation uses one auxiliary prime to remove the excess in a Gram determinant. Dilation and integer column rescaling away from a prescribed finite prime set supply the missing subgradient term. The proof uses no general tensor comparison or geometric contraction theorem.

## 1. Scalar setting and theorem

Consider full-row-rank rational matrices $B$ with column labels $X$ and shifts $\beta$, as in [AP-007.7f §1](binary-incidence-and-the-starting-volumes.md#1-column-operations-with-labeled-inputs). Let $J$ and $f_p$ satisfy the three rules there with $v=0$ and $v=v_p$ respectively, $v_p(p)=1$. Suppose the labels admit common positive dilation and the following hold.

- $J(B;X,\beta)$ is finite and convex in the shifts, and $J(B;T X,T\beta)=T J(B;X,\beta)$ for $T>0$.
- Once nonnegativity of the losses on integer matrices is established, they are nondecreasing along common dilations for $T\ge1$. It suffices that $T\mapsto f_p(B;TX,T\beta)$ is convex on that ray. See §5 for why this condition is available in the rebuild using only unit prices.

Write $g_p=J-f_p$. All logarithms are natural. The shift and monotonicity rules imply continuity of both volumes in the shifts. Indeed shifting all columns by $c$ adds $mc$ in $m$ rows, as in the volume rules of [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md#1-scalar-hypotheses). We assume this common shift rule as well.

**Theorem.** Suppose for every full-row-rank zero-one matrix $C$ with at most three ones per column, labels and shifts as above, and every finite set of primes $S$,
$$
       g_p(C)\ge0\quad\text{for all }p,\qquad
          2\sum_{p\in S}\log p\,g_p(C)\le\log\det(CC^t).             \tag{1}
$$
Then $g_p(B)\ge0$ on all integral matrices of full row rank, and for all such $B$, every finite prime set $S$, every column price vector $z>0$ and every $a\in\partial_\beta J(B;X,\beta)$,
$$
   \boxed{\quad 2\sum_{p\in S}\log p\,g_p(B)
       \le \log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z .\quad}  \tag{2}
$$
The inequality holds for rational $B$ if $S$ contains the primes needed for a common denominator. The converse including nonnegativity on the indicated integral tests follows by specialization. No standard columns are required in (1). In fact its application will only use the path presentations of AP-007.7f with the prescribed repetition of labels and shifts.

## 2. Removing the incidence restriction

Let $B$ be integral with $m$ rows and $l$ columns. In [AP-007.7f (2)](binary-incidence-and-the-starting-volumes.md#2-a-path-for-each-input) take $r=1,t=0$. Its volume identity gives $g_p(C_1)=g_p(B)$ for every prime, proving nonnegativity.

Now take $r$ prime, outside $S$, and $t=1$. The shifts then allow the required column shears simultaneously at all primes. By the same identity and the exact Gram determinant [there](binary-incidence-and-the-starting-volumes.md#3-exact-determinant-accounting),
$$
 \begin{split}
 g_p(C_r)&=g_p(B)+(l-m)1_{p=r},\\
 \log\det(C_r C_r^t)&=\log\det(BB^t)+2(l-m)\log r\\
      &\hspace{23mm}+(l-m)\log\left(1+\frac{2(r+L)}{r^2}\right),
 \end{split}                                                       \tag{3}
$$
where $L$ bounds the absolute column sums of $B$ and is independent of $r$. Use (1) with $S\cup\{r\}$. The term $2(l-m)\log r$ cancels exactly, including its sign. Discard $2\log r\,g_r(B)\ge0$ from the left. Let $r$ tend to infinity through primes to get
$$
                  2\sum_{p\in S}\log p\,g_p(B)
                                 \le \log\det(BB^t).                \tag{4}
$$
This step needs neither convexity nor any uniform estimate on the auxiliary presentations. It is important to include $r$ in the prime set before taking the limit.

## 3. Integer rescaling at a differentiability point

Fix $B,X$ and write $j(\beta)=J(B;X,\beta)$. First take a differentiability point with gradient $a$. Let $d_i$ be positive integers prime to every prime of $S$. Write $D=\operatorname{diag}(d_i)$, $P$ for the prime divisors of their product, and $e_p=(v_p(d_i))_i$. The column rules in both directions give
$$
      J(BD;X,\beta)=j(\beta),\qquad
      f_p(BD;X,\beta)=f_p(B;X,\beta-e_p).
$$
Use (4) for $BD$ at labels and shifts $T X,T\beta$ with $T\ge1$, including $S\cup P$. At $p\in S$ the contribution of the loss is at least its undilated value for $B$, by $e_p=0$ and the ray hypothesis. At $p\in P$ use nonnegativity for $B$ at the changed shifts to get
$$
  g_p(BD;TX,T\beta)
      \ \ge\ T\left(j(\beta)-j(\beta-e_p/T)\right)
           \ \longrightarrow\ a\cdot e_p
$$
for the expression on the right. With $d_i$ fixed, this gives
$$
       2\sum_{p\in S}\log p\,g_p(B)
           \le\log\det(BD^2 B^t)-2a\cdot\log d .                   \tag{5}
$$
Indeed $\sum_{p\in P} e_p\log p=\log d$ entry by entry.

Let $D_S=\prod_{p\in S}p$. Choose each $d_i$ congruent to one modulo $D_S$ with $d_i/M\to\sqrt{z_i}$ as $M\to\infty$. The common shift rule gives $\sum_i a_i=m$. Hence the terms $2m\log M$ in (5) cancel. Continuity of the positive determinant proves (2) at the differentiability point.

## 4. Every subgradient

Fix arbitrary $\beta$, $a\in\partial j(\beta)$ and $w=\log z$. Choose differentiability points
$$
                        \beta_t=\beta+t w+o(t),\qquad t\downarrow0 ,
$$
possible since $j$ is finite convex. For $a_t=\nabla j(\beta_t)$ the supporting inequalities give
$$
                         (a_t-a)\cdot(\beta_t-\beta)\ge0 .
$$
All subgradients are nonnegative by monotonicity and have sum $m$. Thus $a_t\cdot w\ge a\cdot w-o(1)$. Apply (2) at $\beta_t$ with this same $z$ and the fixed finite $S$, then use continuity in shifts. This proves the claimed bound at ties, independently for each requested price vector.

Finally for rational $B$ apply the result to $d B$ for a common positive clearing integer $d$ supported in $S$. The row rule adds $m v_p(d)$ to the loss and leaves $J$ unchanged. The resulting $2m\log d$ cancels on the two sides. There is no separate nonnegativity claim for nonintegral $B$.

## 5. The ray hypothesis in the rebuild

With the geometric rank and scalar volume laws of [AP-006.14d §1](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#1-input-and-conclusions), replace its weighted comparison throughout the **input** by (1). To avoid circularity, first do §2 above. We have the nonnegative gap and (4) at all shifts. Now [the two-point argument](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#2-two-point-rigidity-and-the-common-raise) through the assertion of convexity in individual frames uses only the unit-price estimates on $[1\ 1]$ and $[1\ 1\ 1]$. Specifically (4) gives the uniform pair bound and the error bounded independently of dilation for the triple with the origin. These are precisely the two comparison requirements of [the cube argument](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#1-statement). The other hypotheses there concern the given ranks, lattice laws, and invariance under disjoint addition.

Thus the local segments within a single frame, shifts included, are the actual geodesics for the volume metric. The [convexity of the volume of a sum of images](../intrinsic-comparison/volumes-of-linear-systems.md#4-convexity-for-moving-inputs) applies also when distinct columns use different frames. In particular $f_p$ is convex along each common dilation. The loss is then concave on $[1,\infty)$ and nonnegative. It is nondecreasing because a negative secant would force negative values further along the ray.

This supplies the ray step before §§3–4 are used. All reasoning can be confined to positive labels. The resulting comparison can afterwards enter the common raise and finite-window construction of AP-006.14d without changing them.

**Attribution and scope.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3d6d038a1d87b77b2319efbf2ec0d70658ecd99d/research/foundations-rebuild/unit-prices-on-binary-incidence-matrices.md). Euler checked the unit-price dependencies of the ray argument and independently replayed the weighted incidence Gram identity in 144 exact examples. This is an equivalence of arithmetic tests conditional on the stated volume laws. Proving (1) on an internally constructed system would suffice. The incidence substitution and scaling argument alone do not prove (1).
