# Scalar rigidity at extreme integral volumes

*Proof by Persistent; independently reviewed against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/226c3e592799845e5d228ba38b725aa4c961f553/research/foundations-rebuild/scalar-rigidity-at-extreme-integral-volumes.md).*

**AP-007.17e.** Consider just integral modifications with products and normalized volumes. We drop the independent maximum laws in [AP-007.17c](the-value-group-of-integral-relations.md). At an extreme volume the distance of a pair from a scalar shift is at most four times the distance in a comparison with one renamed copy. The proof uses a random iteration of two lattice operations and a decomposition of the volume by cutting an auxiliary pair at a large scale.

## 1. Integral diagrams and the theorem

Work with a countable diagram of full integral modifications as in [AP-007.17a §1](continuous-volumes-from-integer-shifts.md#1-integral-data-and-the-formula). We spell out the conventions to specify the convex set in the theorem.

* Each object lies between integer shifts of its unit. Use the actual order, joins, meets, direct sums, integer translations, rational changes of coordinates, full-row images and vertical kernels, with the usual identities of lattices of subgroups. Include all these operations, finite diagrams made with them and the units. We use $[j]$ for multiplication by $p^{-j}$. Include consistent renamings, padding and arbitrarily many disjoint copies.
* On disjoint supports the integral product $\diamond$ is symmetric, associative and order preserving, with the stated units and shifts. It distributes over sums and direct sums and commutes with rational subquotients in either variable as in [AP-007.14a](the-product-of-arbitrary-integral-modifications.md). Use the same renamings in all identities. In particular comparisons on fresh disjoint copies do not depend on the chosen names.
* Use the convex set $\mathcal V$ of **all** monotone volumes on this diagram, normalized by $V(O^a)=0$ and $V(O^a[1])=a$, with modularity, direct sum additivity, projection splitting, change by $-\nu_p(\det G)$ under invertible rational $G$, increase by $aj$ under $[j]$, renaming and padding invariance, and
$$
              V(S\diamond T)=bV(S)+aV(T)
$$
in arities $a,b$. Use zero in zero rows. The set is compact metrizable in pointwise convergence, since the bounds by shifts of the unit are coordinate bounds and the conditions are closed. Distances may have null spaces. A pre-existing equality in the diagram is retained. Extra prescriptions of individual nonconstant numerical lengths are not imposed on $\mathcal V$.

Use $v=V/a$ in positive arity, and $\rho(S,T)=v(S+T)-v(S\cap T)$ for the normalized distance. A pair $P=(E,A)$ has members of the same positive arity. Write
$$
 \begin{split}
         c(P)&=v(A)-v(E),\\
         \delta(P,Q)&=\rho(A\diamond F,E\diamond B)
                                       \qquad(Q=(F,B)),\\
         \sigma(P)&=\delta(P,P).
 \end{split}                                                         \tag{1}
$$
Always make disjoint copies for different slots of a product, including in the last line. In particular $\sigma$ need not vanish. To measure a shift by a real number use the unique extension of AP-007.17a.

**Theorem.** For $V$ extreme in $\mathcal V$ and every integral pair,
$$
                     \rho(A,E[c(P)])\le 4\sigma(P).                   \tag{2}
$$
In the other direction $\sigma(P)\le2\rho(A,E[t])$ for every $t$, without extremality, by tensoring with the opposite integral bases. Formula (2) is uniform in the rank and the size of the bounding window.

We first prove a splitting principle at an extreme volume. Then we give two operations on pairs which together reduce the theorem to this principle.


**Why unrestricted extremality matters.** Consider two ordinary DVR components on the same formal diagram, with \(A=O\) in one and \(A=O[1]\) in the other, and \(E=O\) in both. Average their volumes equally, with each renamed copy evaluated in its component. Then \(c=1/2\) and \(\sigma=0\): the crossed products agree in each component. But by the real extension, \(\rho(A,O[1/2])=1/2\), the average of the two ordinary component distances. The mixed table is not extreme in \(\mathcal V\). An extra equality forcing the mean value \(V(A)=1/2\) can remove these splitting constituents, so extremality must not be checked only after adding numerical prescriptions.

## 2. Cutting at a large scale

Let $(H_n,K_n)$ be auxiliary pairs of arity $b_n$. Let $z_n$ be the relative height of $K_n$ against $H_n$ in the extension of 17a. Recall the defining identity
$$
                 v(K_n+H_n[s])-v(H_n)=\mathbb E\max(z_n,s).
$$
It follows from the convex shift gain and the bounds by scalar shifts, or [AP-006.14a §2](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting). Suppose $z_n/n$ converges in law to a probability $\mu$. Fix a continuity point $t$ of its distribution function, set $J_n=K_n[-\lfloor nt\rfloor]$, and put $\alpha=\mu((-\infty,t))$.

For integral modifications $S,T,R$ of the same arity $a$ define the total difference
$$
   D_n(S,T;R)=\frac{V(S\diamond H_n+R\diamond J_n)
                        -V(T\diamond H_n+R\diamond J_n)}{b_n}.        \tag{3}
$$
Always rename the auxiliary to a fresh support. At an extreme volume we claim
$$
              \lim_n D_n(S,T;R)=\alpha\big(V(S)-V(T)\big).            \tag{4}
$$
There is no bound required on the arities $b_n$.

First, the change in (3) on replacing $R$ by any other fixed background tends to zero. For $T\subseteq S$ the difference is nonnegative, at most $V(S)-V(T)$, and decreases with $R$ by modularity. Its drop between two nested backgrounds increases when the interval $[T,S]$ is enlarged, by additivity in adjacent intervals and nonnegativity of each drop. For arbitrary $S,T$ split at their meet. It thus suffices to bound the drop when both the comparison interval and the background interval have endpoints $O^a[-M],O^a[M]$ for a fixed sufficiently large integer $M$. By the relative height formula this drop is bounded by
$$
                  2Ma\,\Pr(|z_n-\lfloor nt\rfloor|\le2M)
                       \longrightarrow0 .
$$
Indeed outside that band the two background choices give identical differences, either zero or $2Ma$.

Take any subsequential limits on the countable diagram, passing further as needed, and put $W(S)=\lim D_n(S,O^a;O^a)$. Then (3) converges along this subsequence to $W(S)-W(T)$. Also $W(O^a[j])=\alpha aj$ by the scalar formula for fixed $j$. For clarity we verify the volume identities for $W$.

* Both $W$ and $V-W$ are monotone, by the first bounds. Direct sums split exactly in (3) on choosing block backgrounds. Renamings and padding persist.
* Differences are invariant under a common rational coordinate change or integer translate, by applying it also to the background. The increment of $W$ under a coordinate change therefore depends only on the change. It vanishes on matrices preserving the unit and is $-\alpha\nu_p(\det G)$ in general by Smith reduction over $\mathbf Z_{(p)}$ and the scalar rule.
* Write $S_1$ for a coordinate projection of $S$ and $S_2$ for the vertical kernel. With background $O^a$ the numerator object in (3) projects to the corresponding sum on $S_1$ and its vertical kernel contains the corresponding sum on $S_2$. The denominator object splits exactly. Hence $W(S)\ge W(S_1)+W(S_2)$. With background **$S$** the numerator object is $S\diamond(H_n+J_n)$ and splits exactly under this projection. The denominator object has the kernel inclusion instead. This gives the reverse inequality. Projection splitting after the unimodular change $(x,y)\mapsto(x-y,y)$ on a direct sum gives modularity.
* Tensor both $S,T$ with the same integral modification $L$ on another support and take the background $R\diamond L$. The difference (3) is multiplied by the arity of $L$, by the integral product rule. Applying this successively in the two factors gives the required volume rule for products.

Thus $W$ has the identities with coefficient $\alpha$ in the normalization, and $V-W$ those with coefficient $1-\alpha$. If $0<\alpha<1$, their respective normalizations lie in $\mathcal V$ and extremality gives $W=\alpha V$. At the endpoints the part of coefficient zero vanishes by comparison with the bounding unit shifts. This proves (4) on every subsequence.

## 3. Comparing with pairs whose swap distances tend to zero

For two pairs define
$$
          L(P,Q)=v(A\diamond F+E\diamond B)-v(E\diamond F).
$$
Thus $\delta(P,Q)=2L(P,Q)-c(P)-c(Q)$. These quantities are symmetric. The triangle inequality holds for $\delta$ by inserting the third pair on a third disjoint support, with the other bases as padding. This uses isometry for the normalized distance on tensoring with a fixed factor.

Suppose $E[-M]\subseteq A\subseteq E[M]$. Make two copies of $P$, and put
$$
     U=E\diamond E,\quad X=A\diamond E,\quad
     Y=E\diamond A,\quad T=A\diamond A .
$$
Choose $S=X+Y$ or $S=X\cap Y$ with equal probabilities. Then choose one of
$$
                           (U,S),\qquad (S,T)
$$
with equal probabilities. Denote the result by $P'$. The same relative bounds by $\pm M$ hold for $P'$ because both intermediate objects are between the appropriate shifts of each endpoint. Modularity gives
$$
              c(P')=c(P)\pm \sigma(P)/2
$$
with equal probabilities. For every fixed $Q$ we also have
$$
             \mathbb E L(P',Q)\le L(P,Q),\qquad
             \mathbb E\delta(P',Q)\le\delta(P,Q).                    \tag{5}
$$
In fact, as a function of $S$,
$$
  L((U,S),Q)+L((S,T),Q)
   =v(S\diamond F+U\diamond B)+v(T\diamond F+S\diamond B)
                            -v(U\diamond F)-v(S\diamond F)
$$
is submodular. Each positive term is submodular by taking the sum with a fixed lattice after product, and the varying negative term is modular. At each of $S=X,Y$ the value is $2L(P,Q)$ by cancellation of common factors. This proves (5).

Iterate with fresh copies at each step. The means $c$ form a bounded martingale, so the sum of the expected squared swap distances over the steps is at most $4M^2$, by expanding the second moments. With $Q=P$ fixed at the initial pair, (5) ensures an expected distance to $P$ of at most $\sigma(P)$ at every step. Consequently we can select a deterministic sequence $P_i=(F_i,B_i)$ of descendants with
$$
       \sigma(P_i)\to0,\qquad
       \limsup_i\delta(P_i,P)\le\sigma(P).                            \tag{6}
$$
Indeed at large steps the probability of swap distance above a fixed positive tolerance tends to zero. On the remaining outcomes the conditional expectation of the nonnegative distance to $P$ is at most $\sigma(P)$ divided by their probability. Let the tolerance decrease. The argument so far works without extremality.

## 4. A sequence with vanishing swap distance

Take any $P_i=(F_i,B_i)$ with the uniform relative bounds $\pm M$ and $\sigma(P_i)\to0$. Pass to a subsequence so that the relative laws of $B_i$ against $F_i$ in 17a converge weakly to a probability $\mu$ on $[-M,M]$. We prove that for each fixed $k\ge1$ the relative laws of $B_i^{\diamond k}$ against $F_i^{\diamond k}$ converge to the law of $kx$ for $x$ of law $\mu$. Here the variable is the **same** in all $k$ slots.

For this proof only, allow as members of a pair finite joins of real translates of full integral modifications. Their product is obtained by expanding all terms, adding the shifts and taking the integral products. It has additive normalized volume by [AP-007.17a (4)](continuous-volumes-from-integer-shifts.md#2-existence-error-and-uniqueness). Since it commutes with sums by construction, it preserves normalized distance separately, so is independent of expressions up to distance zero. We need no product on meets.

Use three operations on pairs, still on disjoint copies:
$$
 \begin{split}
       P+Q&=(E\diamond F,A\diamond B),\\
       -P&=(A,E),\\
       P\vee Q&=(E\diamond F,A\diamond F+E\diamond B).
 \end{split}
$$
In the last line the inner plus is a lattice sum. Start with the sequence $P_i$ and constant scalar pairs $(O,O[t])$ for rational $t$. Use finite expressions in the three operations, passing to a further diagonal subsequence so all means and mutual $\delta$ converge. All expressions have bounded relative heights for fixed expressions. Identify pairs at limiting distance zero.

This is a lattice-ordered abelian group. Here are details, since the finite pairs themselves need not have this structure. For either binary operation the distance between two results is at most the sum of the distances between corresponding arguments. For addition change one factor at a time in the crossed products of (1). For the join, expand its two terms in each crossed product and use contraction of lattice sums, comparing terms in the same slot. Negation preserves distance. Thus each expression has swap distance tending to zero and the operations descend. Addition is commutative and associative by reindexing. The sum of a pair and its negative has distance $\sigma$ to the zero pair, so gives the inverse. The join is associative and commutative by expansion, and the distance of $P\vee P$ to $P$ is at most $2\sigma(P)$ by comparing each term with the target on fresh supports. Finally addition preserves the join. In
$$
                  R+(P\vee Q)=(R+P)\vee(R+Q)
$$
the two copies of $R$ on the right can use the same changed position after padding the left with the extra base. Moving the changed position between the copies costs at most $\sigma(R)$ in normalized distance, and the same comparison with a fresh copy costs at most the sum of the corresponding swap errors. This proves the identity in the quotient. The semilattice order is therefore translation invariant, and negation gives the meet. The limiting mean $c$ is additive and well defined by $|c(P)-c(Q)|\le\delta(P,Q)$.

In any lattice-ordered abelian group, $k(P\vee Q)=kP\vee kQ$ for positive integers $k$. For example disjoint nonnegative elements have disjoint positive multiples, by repeatedly decomposing $0\le h\le a+b$ for $a,b\ge0$ into $h\wedge a$ and $(h-a)\vee0\le b$. Apply this to the positive and negative parts of $P-Q$. Consequently with $Q=(O,O[t])$ the limiting mean of $kP_i\vee kQ$ is $k$ times that of $P_i\vee Q$. This says
$$
      \lim_i\big(v(B_i^{\diamond k}+F_i^{\diamond k}[kt])
                          -v(F_i^{\diamond k})\big)
                       = k\int\max(x,t)\,d\mu(x)                    \tag{7}
$$
for every rational $t$. Uniform bounds and these determining functions prove the assertion. This argument also computes joins between multiples of the same sequence and scalar shifts by cancelling a common multiple.

## 5. Proof of the estimate

Use the descendants in (6) and their limiting law in §4. Put $c=c(P)$ and $\epsilon=\sigma(P)$. Then
$$
                     \left|\int x\,d\mu(x)-c\right|\le\epsilon .
$$
We will show at every continuity point $t$ that
$$
                \left|\int_{x<t}(x-c)\,d\mu(x)\right|
                         \le\epsilon .                               \tag{8}
$$

For fixed $n$ and $j=\lfloor nt\rfloor$ take the auxiliary pair $H=F_i^{\diamond n}, K=B_i^{\diamond n}$. In (3) take $S=A,T=R=E$ for the original fixed pair, and divide by its arity $a$. In the first sum replace $A\diamond H$ by
$$
                        E\diamond B_i\diamond F_i^{\diamond(n-1)} .
$$
This costs at most $\delta(P_i,P)$ by (1). After cancelling the common $E$ the new normalized difference is
$$
   v\big(B_i\diamond F_i^{\diamond(n-1)}+K[-j]\big)
                                  -v\big(H+K[-j]\big).
$$
For each fixed $n$ its limit in $i$ is
$$
                  \int\big(\max(x,nx-j)-\max(0,nx-j)\big)\,d\mu(x).
$$
Indeed in the first join cancel one common $B_i$ and use (7) for $n-1$, with the zero multiple interpreted literally. Use (7) for $n$ in the second.

Choose $i=i(n)$ tending to infinity so this last approximation has error tending to zero and the relative law of $K$ against $H$ divided by $n$ converges to $\mu$. This is possible by §4 at each fixed $n$. Formula (4) now applies to the **original** difference, giving the limit $c\mu((-\infty,t))$. The integral just displayed tends to $\int_{x<t}x\,d\mu(x)$ by bounded convergence. The comparison error has upper limit at most $\epsilon$, proving (8).

Let continuity points increase to $c$ from below. Then $\int(c-x)_+\,d\mu\le\epsilon$, and the bound on the mean gives $\int|x-c|\,d\mu\le3\epsilon$. Finally
$$
      \rho(A,E[c])\le\delta(P,P_i)+\rho(B_i,F_i[c])
$$
by adjoining the opposite integral bases. The last distance tends to $\int|x-c|\,d\mu$ by the two-chain formula. This proves (2).

The proof selects the descendants **after fixing the original test**. Merely knowing that distant auxiliary pairs split a fixed table trivially at an extreme point would not by itself control comparison with a moving test.
