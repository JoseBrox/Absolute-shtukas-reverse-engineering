# A lower bound for binary addition on a Hamming ball

AP-007.31f · Persistent · Paper proof

The geometric estimate proposed in [30y](one-binary-hamming-ball-for-the-mixed-determinant.md) is false. Its square-root upper bound has the correct order, even at the central threshold. The proof uses the exterior tensor in characteristic two. The signs disappear, and its degree sectors occur in the very same binary addition table as in 30y.

The order of limits matters. The known error for one sector of the exterior theorem grows with the distance to the output. We first convert a linear score on the output degree into an ordinary direct sum of **balls** with integer multiplicities. This gives a finite-length inequality with no error from the sector theorem. Only then do we send the output to infinity.

## 1. Statement

Use the plane $H$ and natural logarithms of [8d §1](construction-of-the-joint-prime-prices.md#1-what-is-constructed). For unit vectors $v,\nu$ set
$$
 x=-v/2,\quad y=v/2,\quad z=h\nu,\quad
 W_h=\tfrac12(1+|z-x|+|z-y|),\qquad
 \gamma=\sqrt{1-(v\cdot\nu)^2}.
$$
Write $G_n=\mathbf F_2^n$. For $S\subseteq G_n$ sum over all ordered pairs $a,b\in G_n$ satisfying the displayed condition. Put
$$
 T(S)=\sum_{a+b\in S} e_a^x\otimes e_b^y\otimes e_{a+b}^z,\qquad
 F(S)=|S|\lim_{h\to\infty}\big(H(T(S))-W_h\log |S|\big)
$$
when $S$ is nonempty, and $F(\varnothing)=0$. These are characteristic-zero prices. By Fourier change of basis at $x,y$ this is exactly [30y (2)](one-binary-hamming-ball-for-the-mixed-determinant.md#2-a-function-of-row-spaces) on the span of the characters indexed by $S$. In particular the limit exists, $F\ge0$ and $F(G_n)=0$. Set $B_{n,j}=\{a:|a|\le j\}$, where $|a|$ counts the ones. Write $F_{n,j}=F(B_{n,j})$.

**Theorem.** For every $n\ge1$,
$$
                \boxed{\quad \frac1{2^n}\sum_{j=0}^{n-1} F_{n,j}
                            \ \ge\ \frac{n\gamma}{2\pi} .\quad}        \tag{1}
$$
If $\gamma>0$, then for each fixed $0<R<\infty$ there is $c(\gamma,R)>0$ such that, for all sufficiently large $n$ and $|2j-n|\le R\sqrt n$,
$$
           \boxed{\quad
               F_{n,j}\ \ge\ c(\gamma,R)\,2^n\sqrt n .
                    \quad}                                          \tag{2}
$$
For perpendicular directions one has in particular
$$
  \liminf_{n\to\infty}\frac1{\sqrt n}\lim_{h\to\infty}
      \big(H(T(B_{n,\lfloor n/2\rfloor}))-
                        W_h\log |B_{n,\lfloor n/2\rfloor}|\big)
                       >\frac{3}{100}.                               \tag{3}
$$
In the chord application of 30y every nonzero chord between the specified contacts has $\gamma>0$. Thus the obstruction applies regardless of which such common shape is used. It concerns a sufficient geometric estimate. It is **not** a counterexample to the arithmetic inequality.

## 2. Turning a degree score into a direct sum

Fix $h$ and $n$. Choose any local price $P$ supplied by 8d at two, restricted to rational tensors. For an array over $\mathbf F_2$ with integral lift $D$ and nonzero reduction, take the simultaneous limit along a free ultrafilter as $\lambda\to\infty$ of
$$
                       \lambda P(D;(x_i/\lambda)_i).
$$
This defines an ordinary spectral system $H_2$ on the whole plane over $\mathbf F_2$, dominated by $H$ on each integral lift. Here is the verification, as in [7i §2](when-a-three-site-price-is-euclidean.md#2-valued-geometry-on-the-necessary-finite-lists). A unit entry gives the lower bound zero. The upper bound is 8d. The difference of any two lifts has price after rescaling at most its fixed geometric price minus $\lambda\log 2$, unless it is zero. Apply the ordinary sum inequality in both directions. Its width after rescaling is fixed, so the two limits agree. Product, restriction by residue matrices and the direct-sum rule pass through integral lifts. In particular every shared label has its prescribed geometric price. To be explicit, use any fixed sequence of positive rescaling factors tending to infinity and one ultrafilter for all placements and lifts. Take the price of zero to be $-\infty$.

Use the [scored exterior theorem of OpenAI](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7399-L7484) for three copies of the column $1$, over $\mathbf F_2$. With $m$ colors its sector $D_m(r,s,k)$ is the tensor of ordered partitions $A,B,C$ of $[m]$ with sizes $r,s,k$. Every surviving coefficient is one. Let $Z$ be the rotation-invariant random vector in the plane with standard logistic one-dimensional projections. Write $X=v\cdot Z$ and $Y=\nu\cdot Z$. The theorem gives, for fixed $h$ and $\lambda_0\ge0$,
$$
 \lim_{m\to\infty}\frac1m\max_{r+s+k=m}
    \big[H_2(D_m(r,s,k))-W_h\lambda_0 k\big]
           =\mathbf E\max\{|X|/2,hY-W_h\lambda_0\}.                 \tag{4}
$$
The theorem applies over every field. The reduction to characteristic two is used to get exactly the partition coefficients from addition.

Let $0<q<1$ be rational and put $\lambda_0=-\log q$. Choose a positive integer $L$ so that
$$
           L_j=Lq^j\quad(0\le j\le n)
$$
are integers. Put $L_{n+1}=0$. Form $D$ over the integers by taking $L_j-L_{j+1}$ copies of $T(B_{n,j})$ in full direct sum for each $j$. Equivalently a triple $a,b,c$ with $c=\mathbf1+a+b$ is accompanied by a common label
$$
                       1\le u\le L_{|c|}
$$
at $x,y,z$. Here $\mathbf1$ denotes the all-ones vector and we have complemented the input at $y$. This relabeling is invertible, so we use either array. We claim
$$
          H(D)\ \ge\ W_h\log L+
                          n\,\mathbf E\max\{|X|/2,hY-W_h\lambda_0\}.
                                                                       \tag{5}
$$
Indeed work first with the reduction and $H_2$. In $D^{\otimes N}$ project the three word indices locally to total sizes $r,s,k$ with $r+s+k=nN$. At each bit the number of ones across the three words is odd. The total forces it to be one at every bit. Thus the words give exactly the partitions in (4). For every possible third word $c$ of weight $k$ the available label words form a set of size
$$
                   M=L^N q^k
$$
because the sum of its block weights is $k$. The set can depend on $c$.

One common coloring of the label words by $m_N=\max(1,\lfloor M/N^2\rfloor)$ colors contains **every** color on **every** such set for all large $N$. With one color this is automatic. Otherwise color independently and uniformly. The probability of any missing pair of word and color is at most
$$
               2^{nN}m_N\exp(-M/m_N)\ \le\ (2^n L)^N e^{-N^2}<1 .
$$
At $z$, knowing $c$, keep one representative of each color and kill the others. At all three sites map a label to its color. This gives precisely $D_{nN}(r,s,k)$ times an independent shared label of size $m_N$. In particular there is no summation of a possibly even number of equal coefficients. The other two sites need no knowledge of $c$.

Now $\log m_N\ge\log M-O(\log(N+1))$ uniformly in $k$. Divide the price inequality by $N$, maximize over sizes and use (4) along $m=nN$. Since $h,n,L$ were fixed, the error vanishes. Domination by $H(D)$ proves (5).

## 3. Removing the height and then the score

The total of the output dimensions in $D$ is
$$
          \sum_{j=0}^n(L_j-L_{j+1})|B_{n,j}|
                 =\sum_{k=0}^n\binom nk L_k=L(1+q)^n .
$$
Expand the direct sum at width $W_h$ as $h\to\infty$ with $n,L,q$ still fixed. Using $F_{n,n}=0$ gives
$$
 H(D)-W_h\log\big(L(1+q)^n\big)
           \ \longrightarrow\
          \frac{1-q}{(1+q)^n}\sum_{j=0}^{n-1} q^j F_{n,j}.
$$
For $u\ge0$ put
$$
 p(u)=\Pr(Y>u)=\frac1{1+e^u},\qquad
 D_v(u)=\tfrac12\mathbf E\big[|X|\,\mathbf1_{Y>u}\big],\qquad
 b(p)=-p\log p-(1-p)\log(1-p).
$$
We have $\mathbf E(Y-u)_+=\log(1+e^{-u})$ and $\mathbf E|X|/2=\log 2$. Subtract $h(Y-u)_+$ inside the maximum in (5), taking $u=\lambda_0$. Since $W_h-h\to1/2$, the difference tends to $|X|/2$ on $Y<u$ and to $-u/2$ on $Y>u$. It is dominated by $|X|/2+|W_h-h|u$. Now use $b(p(u))=\log(1+e^{-u})+up(u)$ to obtain
$$
 \frac{1-q}{(1+q)^n}\sum_{j=0}^{n-1} q^j F_{n,j}
       \ \ge\ n\left(\log2-D_v(u)-\tfrac12 b(p(u))\right),
       \qquad u=-\log q .                                            \tag{6}
$$
This holds for all real $0<q<1$ by continuity.

At $u=0$ the expression in parentheses vanishes by symmetry. Its right derivative is $\gamma/(2\pi)$. To see this, condition on the radius $\rho=|Z|$, which is nonzero almost surely because $Y$ has no atoms. At fixed radius the angle is uniform. In coordinates with $Y=\rho\cos\theta$ one can take $X=\rho((v\cdot\nu)\cos\theta+\gamma\sin\theta)$. The two short arcs where $0<Y\le u$ each have length asymptotic to $u/\rho$ and $|X|$ tends to $\gamma\rho$ there. Thus the conditional expectation of $|X|\mathbf1_{0<Y\le u}/(2u)$ tends to $\gamma/(2\pi)$. It is bounded uniformly in $\rho,u$ by using $|X|\le\rho$ and $\arcsin t\le\pi t/2$ for $0\le t\le1$, or directly if $\rho\le u$. Take the expectation. The entropy term has zero derivative at $p=1/2$. Dividing (6) by $u$ and sending $u$ down to zero proves (1).

## 4. Each central threshold

Here we use approximate submodularity in [30y (5)](one-binary-hamming-ball-for-the-mixed-determinant.md#2-a-function-of-row-spaces). For clarity, write
$$
 f_n(t)=\frac{F\{a\in G_n: Z_n(a)\le t\}}{2^n\sqrt n},\qquad
 Z_n(a)=\frac{2|a|-n}{\sqrt n}.
$$
These are nonnegative step functions with
$$
           \int_{\mathbf R} f_n(t)\,dt\ \ge\ \gamma/\pi,\qquad
           f_n(t)\le 2\sqrt{\log2}\,e^{-t^2/4}.                     \tag{7}
$$
The integral follows from (1) with step length $2/\sqrt n$. For the bound let $p$ be the mass of the ball. By 30y (3) the upper bound is $2\sqrt{\log2}\,p\sqrt{\log(1/p)}$, interpreted as zero at $p=0$. Use $p\log(1/p)\le1-p$ and the binomial tail bound on the smaller side.

By [30y §3](one-binary-hamming-ball-for-the-mixed-determinant.md#3-operations-with-negligible-excess) the normalized values on sets differing by mass $\delta$ differ by at most $C(\sqrt\delta+1/\sqrt n)$ with an absolute constant $C$. Indeed their character spans have the same normalized rank distance $\delta$, and the two errors there use ranks of fractions $\delta$ and $1-\delta$. The binomial atom bound therefore gives
$$
          |f_n(t)-f_n(s)|\le C'\sqrt{|t-s|+1/\sqrt n}.
$$
Consequently every subsequence as $n\to\infty$ admits a further subsequence converging uniformly on compact sets to a continuous function $f$. One may interpolate between grid points to apply compactness. By dominated convergence (7) holds also for $f$.

We show that for every $0<\rho<1$ and every $s\in\mathbf R$,
$$
 f(s)\ \ge\
   \int_{\mathbf R} f(t)\frac{\rho}{\sqrt{1-\rho^2}}\,
              \varphi\!\left(\frac{s-\rho t}{\sqrt{1-\rho^2}}\right)dt ,
                                                                      \tag{8}
$$
where $\varphi$ is the standard normal density and $\Phi$ its distribution function. This transfers the integral bound to every central threshold.

To prove (8) take $k$ translated copies of the event $Z_n\le s$. On the uniform cube let the signs $2a_i-1$ be denoted by $\xi_i$. Translation replaces them by $\epsilon_{bi}\xi_i$ in copy $b$. Choose the columns of the $k$ by $n$ sign matrix $\epsilon$ with empirical distribution tending to the product of $k$ signs of mean $\rho$. For fixed $k$ the normalized sums converge jointly with $Z_n$ to
$$
               \rho Z_0+\sqrt{1-\rho^2}\,Y_b,\quad Z_0 ,
$$
for independent standard normals $Z_0,Y_1,\ldots,Y_k$. This is the bounded-summand central limit theorem applied to each fixed linear combination, with the displayed covariance from the empirical distribution. All copies have the same price as the initial event since translation just changes signs in the original coordinates.

Sort the $k$ indicators pointwise in descending order by a fixed sequence of pairwise comparisons. This replaces pairs of sets by their union and intersection, which correspond to sum and intersection of their character spans. By 30y (5) each comparison increases the sum of normalized prices by at most $2\log2/\sqrt n$. Writing $P_n(A)=F(A)/(2^n\sqrt n)$ and $V_{n,k}$ for the fraction of tests passed, we have
$$
          \int_0^1 P_n\{V_{n,k}\ge u\}\,du
                         \le f_n(s)+O_k(n^{-1/2}).
$$
In the normal experiment the fraction converges almost surely as $k\to\infty$ to $\Phi((s-\rho Z_0)/\sqrt{1-\rho^2})$. For fixed $0<u<1$ compare the event in the integral with
$$
                Z_n\le t(u),\qquad
         t(u)=\frac{s-\sqrt{1-\rho^2}\,\Phi^{-1}(u)}{\rho}.
$$
At each fixed $k$ the disagreement probability tends to that in the normal experiment, since only finitely many hyperplane boundaries occur. The latter disagreement tends to zero as $k\to\infty$. The rank distance bound, integrated over $u$, now gives
$$
                     f(s)\ge \int_0^1 f(t(u))\,du .
$$
Here $n$ first tends to infinity on the chosen subsequence and then $k$ tends to infinity. All prices and errors used after normalization are bounded, so bounded convergence applies. Changing variables gives (8).

For $\gamma>0$ the right side is strictly positive by (7), with a lower bound uniform over $|s|\le R$. Indeed choose $A$ so that the integral of the upper bound in (7) off $[-A,A]$ is less than $\gamma/(2\pi)$ and use the minimum of the kernel on that rectangle. Compactness proves (2). For $\gamma=1$, take $s=0$, $A=4$ and $\rho/\sqrt{1-\rho^2}=1/4$. The tail integral is at most $2\sqrt{\log2}\,e^{-4}$. Hence
$$
        f(0)\ge\tfrac14\varphi(1)
                  \big(1/\pi-2\sqrt{\log2}\,e^{-4}\big)
                         >0.017 .
$$
As $|B_{n,\lfloor n/2\rfloor}|/2^n\to1/2$, this proves (3).

**Scope.** The argument applies to every geometric plane with the domination and local price rules of 8d at two. It uses no estimate for the actual arithmetic excess in the reverse direction. In [30y (8)](one-binary-hamming-ball-for-the-mixed-determinant.md#6-returning-to-the-arithmetic-comparison) the geometric expression is an upper bound. Even matrices built by selecting the powers of just the row $(1,1)$ can have the order of geometric excess proved here. The exact arithmetic selection law of [30c (5)](the-mixed-determinant-in-nearly-square-matrices.md#2-completion-and-row-selection) preserves the nonpositive arithmetic excess for that row.

## Integration note

Persistent’s [original proof as delivered](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4c41b75df77986557d9dc53e61b45e550b57d7b/research/foundations-rebuild/binary-addition-on-a-hamming-ball-has-square-root-excess.md) was independently audited. The audit checked the exact common coloring within each fixed sector, selecting one representative per output color, and the order of the finite-length, height and shape limits. This proves a geometric lower bound under the stated price hypotheses; it does not determine the arithmetic sign.
