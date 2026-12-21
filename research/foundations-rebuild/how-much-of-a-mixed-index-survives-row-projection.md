# How much of a mixed index survives row projection

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b2a5e166c925667acb9ee670cbfb59592a6a0876/research/foundations-rebuild/how-much-of-a-mixed-index-survives-row-projection.md).

**AP-007.24k.** On an explicit two-row array, no primitive scalar projection of **any** disjoint power detects any of the index on its basis of cuts. This includes alternating row combinations when the resulting projection is primitive. More generally, projecting $N$ copies to $2^k$ rows retains at most $k/N$ of the **uncapped** loss per row, and this fraction is sharp. The capped loss at a fixed depth is given separately below. There is an exact answer at each intermediate rank and depth. The bound also controls the scored volumes on the original words, with the full power's mean as reference.

The underlying calculation works over every discrete valuation ring with a single elementary divisor of positive valuation. It measures the matrix rank of the missing equation after reduction, independently of the size of that elementary divisor.

## 1. The array and the exact answer

Use the three contrasts $D_1,D_2,D_3$ on four letters from [23d §1](a-mixed-prime-invisible-to-every-scalar-minor.md#1-a-six-column-test-on-the-original-word). Thus on the bits $x,y$ take $x,y,x+y$ over $\mathbf F_2$ in turn as the first bit and any of the other two as the second, with weights $(1,-1)$. Put $S_i=(D_i,D_i)$ using both ends of the same word. A common raise by one suffices. Use
$$
       C=[e_1,\ e_2,\ e_1+e_2,\ e_1+q e_2],\qquad
       Y=(S_1,S_2,S_3,S_1),\qquad q\ge2\text{ integral}.\tag{1}
$$
In particular one can take $q=14$, or specify $v_2(q)$ and $v_7(q)$ separately. Put $U_i=\{Y_i\ge0\}$. Every $U_i$ has rank $1/2$. Let $\mu$ be the common conditional mean on the positive half of the score, so $\mu=2\sqrt{\log 2}\sqrt{2/\pi}$.

Use $C_N=C^{\otimes N}$ with the sums $Y^{(N)}_{\mathbf i}$ on $N$ disjoint copies of the original marked input. Put
$$
               V_{\mathbf i}=U_{i_1}\boxtimes\cdots\boxtimes U_{i_N}.
$$
For an integer $r$ by $2^N$ matrix $P$ of full row rank, primitive at $p$ (onto over $\mathbf Z_p$), define the loss at depth $n$ on these products by
$$
        D_{p,n}(P)=nr-w_{p,n}\left(
             \sum_{\mathbf i}(PC_N)_{\mathbf i}(\Lambda_p V_{\mathbf i})_n
                                      \right),\qquad
        D_p(P)=\sup_n D_{p,n}(P).
$$
All these images are full generically. Write $s(j)$ for the number of ones in the binary expansion of $j$, let $Z_b$ have distribution $\operatorname{Bin}(b,1/2)$ and put $\alpha=v_p(q)$.

**Theorem.** For every $1\le r\le 2^N$ and every $n\ge1$,
$$
 \boxed{\begin{split}
        \max_P D_{p,n}(P)&=\sum_{j=0}^{r-1}\mathbf E\min(n,\alpha Z_{s(j)}),\\
        \max_P D_p(P)&=\frac{\alpha}{2}\sum_{j=0}^{r-1}s(j)
                                   \le \frac{\alpha r}{4}\log_2 r.
 \end{split}}\tag{2}
$$
One integer projection attains both maxima simultaneously for **every** prime and depth. Take the first $r$ rows, in binary order starting at zero, of
$$
             \begin{pmatrix}1&0\\1&-1\end{pmatrix}^{\otimes N}.
\tag{3}
$$
In the second line the last inequality is an equality at every power of two. In particular the unprojected loss is $\alpha N/4$ per row. Any sequence retaining all but $o(N)$ of this loss per row at a prime dividing $q$ needs at least $2^{N-o(N)}$ rows.

Here are two connections to the sharp comparison. Use total volumes $J,f_p$ and preserve the original scores. For $T\ge0$,
$$
 \begin{split}
       J(PC_N;Y^{(N)})&\ge rN\mu,\\
       rNT\mu-f_p(PC_N;T Y^{(N)})&\le D_p(P).\tag{4}
 \end{split}
$$
For (3) the first is equality and the second tends to equality as $T\to\infty$. Thus at fixed rank the second maximum in (2) is also the exact supremum over $P,T$ of this deficit relative to $rNT\mu$. The same projection simultaneously realizes the limit at all primes. A general projection can change the geometric mean. We do not replace the reference in (4) by that new mean.

On the single elementary cuts of [24b (2)](one-cut-formula-for-the-full-mixed-determinant.md#1-statement) for this power, put
$$
       W_{\mathbf i}=\{Y^{(N)}_{\mathbf i}\ge N\mu-N^{3/4}\},\qquad
       n_N=\lceil N^{5/4}\rceil .
$$
Then, uniformly for $1\le r\le2^N$,
$$
          \max_P e_{p,n_N}(PC_N,W)
             =\frac{\alpha}{2}\sum_{j=0}^{r-1}s(j)+o(Nr).\tag{5}
$$
Here $e_{p,n}$ is $n$ times the actual geometric image rank minus the raw reduced image length. Formula (5) concerns a single **sum threshold** on each column, even though (2) uses products. We prove (4)–(5) in §§6–7.

## 2. A single missing equation

For $p\nmid q$ the lattice in (6) below is full, so every primitive projection has zero deficit. In the subsequent layer calculation assume $p\mid q$.

The three upper half cuts of $S_1,S_2,S_3$ are pairwise complementary at the generic point and on all primitive reductions. This follows by the common frame on each pair, as in [23d §2](a-mixed-prime-invisible-to-every-scalar-minor.md#2-computing-the-integral-determinant). Use the graph coordinates of [20d §§1–2](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). The three directions are $f_1,f_2,f_1+f_2$ on two copies of a common object of rank $1/2$. Consequently the image on the four inputs in (1) is represented by the ordinary integral lattice spanned by
$$
     e_1 f_1,\quad e_2 f_2,\quad
          (e_1+e_2)(f_1+f_2),\quad (e_1+q e_2) f_1 ,
$$
where juxtaposition denotes tensor product. In matrix coordinates it is precisely
$$
                  L=\{x:x_{12}-x_{21}\in q\mathbf Z\}.\tag{6}
$$
In particular the four cuts form a basis generically. On $N$ disjoint copies use [5c](primitive-products-at-every-depth.md). Each coordinate now counts $2^{-N}$, and $D_{p,n}(P)$ is $2^{-N}$ times the sum of the Smith valuations of $(P\otimes I)L^{\otimes N}$ capped individually at $n$. The factor $P$ acts on the $e$ indices only. In this calculation everything is on the given integral reductions, including at two.

We prove a general estimate. Let $\mathcal O$ be a discrete valuation ring with uniformizer $\pi$, residue field $k$, and put $A=\mathcal O^m$, $V=\mathcal O^D$. Let $L\subset A\otimes V$ be full, with quotient $\mathcal O/(\pi^\alpha)$, $\alpha>0$. Write $d$ for the matrix rank of the functional defining $L$ after reduction modulo $\pi$. Equivalently, the image of $L$ over $k$ is the kernel of this nonzero bilinear form. Take an arbitrary surjection $P:A^{\otimes N}\to\mathcal O^r$. If $\lambda_j$ are the $rD^N$ Smith valuations of the projected lattice, then for $d\ge2$
$$
    \boxed{\quad \frac1{rD^N}\sum_j\lambda_j
               \le\frac{\alpha}{dD}\log_d r .\quad}\tag{7}
$$
For $d=2$ we have also, for every $n$,
$$
     D^{-N}\sum_j\min(n,\lambda_j)
          \le\sum_{j=0}^{r-1}\mathbf E\min(n,\alpha Z'_{s(j)}),
                  \qquad Z'_b\sim\operatorname{Bin}(b,1/D).\tag{8}
$$
For example (7) is sharp for $m=d$, the trace equation on the first $d$ coordinates of $V$ and $r=d^a$, $0\le a\le N$. Keep all rows on $a$ slots and take the first coordinate in each remaining slot. Each of the latter projections is onto the whole $V$ on $L$, by compensation at another diagonal entry. The Smith valuations add on tensor products. In contrast a rank-one equation can keep its full one-coordinate charge under a scalar projection in every factor.

## 3. Reduction to coordinate subsets

Work in the residue spaces and write $H$ for the hyperplane obtained from $L$. In $(k^m\otimes k^D)^{\otimes N}$ let $G_t$ be spanned by products with at most $t$ arbitrary factors and all others in $H$. Use $G_t=0$ for $t<0$. These subspaces describe the layers of $L^{\otimes N}$. Indeed choose an integral basis in which $L$ is spanned by all basis elements except the last together with $\pi^\alpha$ times the last. For an integer $b\ge0$, divide the elements of $L^{\otimes N}$ divisible in the ambient by $\pi^b$ by this scalar and reduce. The result is $G_{\lfloor b/\alpha\rfloor}$.

Projecting first can only enlarge the result of this operation. Counting the remaining codimensions in the target gives
$$
    \sum_j\min(n,\lambda_j)\le
      \sum_{b=0}^{n-1}\operatorname{codim}
             (\overline P\otimes I)G_{\lfloor b/\alpha\rfloor}.\tag{9}
$$
This inequality allows arbitrary cancellations introduced by the projection. The codimension at layer $b$ for the actual projected lattice equals $\#\{j:\lambda_j>b\}$ by Smith reduction.

Use bases in which the missing equation is $\sum_{i=1}^d x_{ii}=0$. Every diagonal rescaling of the row factors separately in each slot preserves each $G_t$ when accompanied by inverse rescaling of the matched $V$ coordinates. Hence the dimensions in (9) are unchanged on multiplying the columns of $\overline P$ by the corresponding products of scalars. The compensating operation is invertible on the retained $V$ factors.

Take these multipliers to be powers of an indeterminate $z$ with distinct total exponents for all row words, for example their base-$m$ numbers. In increasing order of these exponents take reduced row echelon form of $\overline P$ **before** scaling. After scaling divide each row by its pivot multiplier. The entries are polynomials in $z$ and the specialization at zero just selects the $r$ pivot coordinates $J$. Passing to $k(z)$ loses no rank, and specialization can only decrease the ranks in (9). Thus for upper bounds we may use the **same coordinate projection** $\operatorname{pr}_J$ for every layer, in every residue characteristic.

## 4. Counting the layers

Write
$$
      c_J(t)=D^{-N}\operatorname{codim}
                     (\operatorname{pr}_J\otimes I)G_t .
$$
For $t<0$ this is $|J|$. Split $J$ by the first row symbol into subsets $J_i$ of length $N-1$. Among the first $d$ choose a symbol $a$ with $r_a=|J_a|$ smallest. For $t\ge0$,
$$
 c_J(t)\ \le\ \sum_{i\ne a} c_{J_i}(t)
          +(1-1/D)c_{J_a}(t)+D^{-1}c_{J_a}(t-1).\tag{10}
$$
In the first slot every coordinate other than the first $d$ diagonal positions is available freely in $H$. For diagonal $i\le d$, $i\ne a$, use $e_i f_i-e_a f_a$ and for the remaining diagonal use $e_a f_a$ at cost one unrestricted factor. Pair the free choices with lifts of bases of the corresponding projections of $G_t$ on the suffix, and the last choice with lifts for $G_{t-1}$. These vectors are independent after projection. Every free choice has its own output position, with possible additional terms only in position $(a,a)$, where the last choices are independent. This proves (10).

Sum (10) over $t\ge0$. The right side telescopes to the sum of the corresponding suffix totals plus $r_a/D$. In length zero all totals are zero. With $r_i=|J_i|$ and $p_i=r_i/r$,
$$
         -\sum_i p_i\log p_i\ge d p_a\log d ,
$$
since the law contains mass $d p_a$ times the uniform law on the first $d$ letters. Entropy concavity proves the inequality, including zero and unit masses. Induction therefore gives
$$
          \sum_{t\ge0}c_J(t)\le\frac{r\log_d r}{dD}
$$
with zero for an empty set. In (9) each layer is used at most $\alpha$ times, proving (7).

For $d=2$ we claim the stronger pointwise estimate
$$
                  c_J(t)\le \sum_{0\le j<r}\Pr(Z'_{s(j)}>t).
\tag{11}
$$
The following binary count is useful. On any integer interval $[x,x+y)$ with $x,y\ge0$, the multiset of bit counts dominates the multiset on $[0,y)$ after both are sorted in increasing order. If $x\ge y$ it even dominates the latter counts increased by one.

Here is a proof of both facts by induction inside $[0,2^k)$, starting with $k=0$ and allowing empty intervals. Let $c=2^{k-1}$. An interval in the first half uses induction, and one in the second half uses the first assertion there with one added bit. For $y>c$ only the weak assertion is possible. Cancel the common interval $[x,y)$ and compare $[y,y+x)$ in the second half to $[0,x)$. Otherwise, in the crossing case put $u=c-x$, $v=y-u$. The upper piece already has the counts on $[0,v)$ increased by one. Compare $[c-u,c)$ with $[v,y)$ by reflecting the first half via $j\mapsto c-1-j$. Counts become their complements in $k-1$. Thus it suffices to compare $[c-y,c-v)$ to $[0,u)$ in the same sense required in the claim. In the strong case $x\ge y$ gives $c-y\ge u$, so both follow by induction.

In (10) the last two terms on the right replace $Z'_b$ in the induction bound for $J_a$ by $Z'_{b+1}$. Merge this list with the other of the first two lists using the strong binary count, with $y=r_a$ and $x$ the larger size. Then merge any remaining lists by the weak count. The tail probability is increasing in $b$, so this proves (11) from the length-zero case. Summing over $b$ in (9) proves (8). Letting the cap tend to infinity gives the first expression for the upper bound in the second line of (2). The bound on the digit sum also follows directly by splitting the initial interval in two at its largest power of two below $r$, using the entropy inequality above with $d=2$.

## 5. Equality at every depth

Return to (6), and index the two row and two word coordinates by $0,1$. Applying the unimodular matrix in (3) to **both** coordinates of a factor preserves (6), since the alternating functional is multiplied by the determinant. The change on the word coordinate does not affect the index. We may therefore compute the image of the first $r$ ordinary rows of the power.

Let $J$ be this initial interval of binary words. Its two suffix sets satisfy $J_1\subseteq J_0$. Write $L_i$ for the image of the suffix lattice under the row projection to $J_i$, and $\rho:L_0\to L_1$ for restriction. In the first slot order the positions as $00,11,01,10$. The projected lattice is the direct sum in the first two positions of $L_0,L_1$ and in the last two positions the lattice
$$
                   \{(x,\rho(x)+q y):x\in L_0,\ y\in L_1\}.
$$
Indeed use $e_0 f_0,e_1 f_1,e_0 f_1+e_1 f_0,q e_1 f_0$ in (6). The map $\rho$ is also defined on the whole ambient module by restriction. An integral shear thus leaves the four blocks $L_0,L_1,L_0,qL_1$. This argument includes an empty suffix set.

In the Smith list each initial zero bit therefore duplicates the suffix list. An initial one bit makes two copies of that list with $\alpha$ added to just one. Starting at the empty word proves the binomial formula in (2), simultaneously at all depths and primes. The mean is $\alpha s(j)/2$ on the $2^N$ entries associated in this recursion with index $j$. For $r=2^k$ the bit counts sum to $k\,2^{k-1}$, with zero used at $k=0$.

## 6. The original scores

At fixed $P,p$, the $4^N$ products $V_{\mathbf i}$ each supply a primitive input of rank $2^{-N}$ in the source of the calculation in §2. They are not asserted to remain distinct coordinates after projection. Choose $r2^N$ of the projected columns which form an integral basis of the **actual image** over $\mathbf Z_p$. Such a subset exists by selecting a basis modulo $p$ in that image as a free module, then using Nakayama's lemma. Equivalently select a minor of least valuation. The corresponding products map isomorphically to the output at the generic point. Their section index at $p$ equals $D_p(P)$.

Apply [24j §5](testing-the-volume-on-one-integral-section.md#5-a-basis-of-products-of-cuts) to this subset. This proves (4). In particular all these projected images have at least the original mean, with a possible downward local correction of at most the single projected index. The subset may depend on the prime, as (4) has no subset on either side.

For equality use the rows in (3). Each of the two one-row projections $(1,0),(1,-1)$ of $C$ has volume $T\mu$ both generically and at every prime with scores $TY$. Indeed the first uses $S_1,S_3$, the second $S_1,S_2$, a complementary opposite pair in each case with unit coefficients available on both. Repeated terms with integral multipliers can be erased. The one-frame maximum has mean $T\mu$.


Here we can say more at **finite** $T$. For a subset $J$ of rows of (3) write $P_J$ for their projection and use
$$
     b_T(J)=|J| NT\mu-f_p(P_J C_N;T Y^{(N)}),\qquad
     c_p(T)=T\mu-\tfrac12 f_p(C;TY).
$$
For any downward closed subset $J$ in the bitwise partial order,
$$
      b_T(J)=2c_p(T)\sum_{j\in J}s(j),\qquad
                   D_p(P_J)=\frac{\alpha}{2}\sum_{j\in J}s(j).\tag{12}
$$
The second claim follows from §5 since the suffix sets are nested at every step. The corresponding geometric volume is $|J|NT\mu$.

To prove the first claim split the rows as
$$
          (\{0\}\times J_0)\ \cup\ (\{0,1\}\times J_1),
                       \qquad J_1\subseteq J_0 .
$$
By the [two-strip identity, 22o (2)](duality-on-one-factor-suffices-for-interchange.md#2-two-strips), the volume of this union is the sum of the rectangle volumes minus that of their intersection. Indeed complete the independent row sets in each factor to invertible rational matrices. Apply the identity with $\{0\}$ and $J_1$ as the selected rows, then delete all unwanted rows outside the intersection $\{0\}\times J_1$. This preserves equality by submodularity, as in [22n §2](scalar-factors-with-vertical-observations.md#2-interchange-on-the-indicated-factors). The cost of the first row alone is $T\mu$ and of both rows $2T\mu-2c_p(T)$, since the change in (3) is unimodular. The product law on rectangles thus gives
$$
         b_T(J)=b_T(J_0)+b_T(J_1)+2 c_p(T)|J_1|,
$$
with the two terms on the right computed on the suffix power. This proves (12) by induction. Use the same calculation with $c=0$ for the geometric value, since $J(C;TY)=2T\mu$ by the cut basis.

Finally $c_p(T)\to\alpha/4$ by [23c (3)](the-entire-prime-loss-of-a-basis-of-cuts.md#1-statement) and (6). Thus (4) tends to equality on every downset, in particular on the first $r$ rows.

## 7. A single elementary cut per input

Choose the basis of $r2^N$ products from §6. On each selected product the conditional score is a sum of $N$ independent positive half normals. Its mean is $N\mu$, and its variance is $O(N)$. This calculation concerns just one column tuple in its own frame. Hence
$$
     r(V_{\mathbf i})-r(V_{\mathbf i}\cap W_{\mathbf i})
                       \le 2^{-N} O(N^{-1/2})
$$
by Chebyshev, writing $r(\ )$ for rank. Using these intersections on the selected tuples loses at most $O(r N^{-1/2})$ of the total rank. On the primitive reductions it loses at most $O(n_N r N^{-1/2})$ of the available image length, since each inclusion of primitive lifts has exactly $n_N$ times the generic rank difference. In particular
$$
 \begin{split}
       r(PC_N,W)&\ge r(1-O(N^{-1/2})),\\
       n_N r-w_{p,n_N}(PC_N,W)&\le D_p(P)+O(rN^{3/4}),\tag{13}
 \end{split}
$$
where $w_{p,n_N}(PC_N,W)$ denotes the raw image length. This proves the upper bound in (5), even when there are exponentially more original tuples than selected ones.

For the lower bound take the first $r$ rows $J$ in (3). Fix $T>0$. Write $Z$ for the relative local output height with scores $T Y^{(N)}$, measured per row and averaged over the samples. We have
$$
           \mathbf E Z=NT\mu-\frac{2 c_p(T)}{r}\sum_{j<r}s(j),
                 \qquad \|Z\|_2=O_T(N).
$$
The mean is (12). For the norm, the matrix $P_J C_N$ is integral and has an integral right inverse, by using the first two columns of $C$ in each factor and the unimodular row change. Consequently for $x\ge0$ the two expectations of $(\pm Z-x)_+$ are each at most the sum of the corresponding input expectations. For the upper tail augment the output by the unit shifted by $x$ and bound its gain by the sum of the gains on the inputs. For the lower tail add the floor at $-x$ to every input. Its image adds exactly the output floor by integral surjectivity, and the gain is bounded by the sum of the input gains by [the volume change estimate](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses). Each input has centered normal law of variance $O_T(N)$. Thus the probabilities of $|Z|>x+1$ are at most $\min(1,C_T 4^N\sqrt N\exp(-c_T x^2/N))$ with suitable positive constants, proving the norm bound.

With $s_N=N\mu-N^{3/4}$, we have
$$
  n_N-r^{-1}w_{p,n_N}(PC_N,W)
       \ \ge\ \mathbf E\min(n_N,(T s_N-Z)_+)
       \ \ge\ \frac{2c_p(T)}r\sum_{j<r}s(j)-O_T(N^{3/4}).\tag{14}
$$
The first step is the same inclusion as in [24b (8)](one-cut-formula-for-the-full-mixed-determinant.md#3-a-one-sided-inclusion-at-the-primes). Each primitive input at the threshold lies in the clip of its shifted scaled score to $[-n_N,0]$, so the raw image lies in the clip of the shifted output. For the second step use $\min(n,z_+)\ge z-z^2/n$. No independence between prime samples has entered.

Remove the missing directions by (13) and use $c_p(T)\to\alpha/4$. The shortfall in (5) divided by $Nr$ has upper limit at most $\alpha/4-c_p(T)$ for each fixed $T$, by (2). Send $T$ to infinity. All estimates are uniform in $r$.

**Scope.** The obstruction concerns keeping the original per-row loss by projection to substantially fewer coefficient rows. It persists for primitive alternating forms on the rows, even when the primitive form involves all slots. It does not rule out using kernels together with quotient images, or moving the marked inputs. The example itself satisfies the sharp comparison at its half multiplicities by [23d §3](a-mixed-prime-invisible-to-every-scalar-minor.md#3-the-real-determinant-in-arbitrary-rank). Paper proof.
