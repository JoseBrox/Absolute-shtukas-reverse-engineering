# The exact cost of the auxiliary equalities

AP-007.24h · Persistent · Paper proof

[Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f87d84b033e978075f5b8c78feda043783c4bf95/research/foundations-rebuild/the-exact-cost-of-the-auxiliary-equalities.md).

## 1. A graph with one active end on each column

The two cuts in [24c](rectangular-cuts-at-one-supporting-direction.md) can be presented with **one end per column**. At the primes every auxiliary equality cancels, including before the limit in depth. In the ordinary real determinant the cancellation misses one binary entropy per omitted index. We compute this difference and prove that even after price optimization it can grow exponentially per original row on the powers of 24c. The obstruction holds for every fixed aspect ratio greater than one.

Use a full-row-rank integer matrix $B$ of size $m$ by $l$. Use one right cut $U_i$ and one left cut $V_i$ on separate words, extended by the full unused factor. Write $P_i=U_i\cap V_i$ and
$$
          A=\begin{pmatrix} I_l&-I_l\\ B&0\end{pmatrix}.
$$
Thus the auxiliary rows compute $x-y$ and the remaining rows compute $Bx$. Write $e_{p,n}(C,W)$ for the depth $n$ charge of [24b (1)](one-cut-formula-for-the-full-mixed-determinant.md#1-statement) on a matrix $C$ and a list $W$ of cuts. It is $n$ times the generic image rank less the length of the raw image modulo $p^n$ of their primitive lifts.

**Integral identity.** At every prime and every depth,
$$
        \boxed{\quad e_{p,n}(A,(U,V))=e_{p,n}(B,P).\quad}              \tag{1}
$$
There is no assumption on relations among different columns on the same word.

**Proof.** Project the graph image onto the first $l$ rows. The projected image is the direct sum of $U_i+V_i$. The kernel is exactly $\sum_i B_i P_i$. In the raw calculation at depth $n$ the identical statements hold with the actual reduced inputs in place of the cuts. In particular the intersection on column $i$ is the reduction of the primitive lift of $P_i$, by the joint frame on the two disjoint supports of that column. The length of its projected sum is $n\,r(U_i+V_i)$ by the same calculation. These are the rectangle and primitive reduction rules used in [24c §§1–3](rectangular-cuts-at-one-supporting-direction.md). Rank and length add in their respective projection sequences, giving (1).

In fact (1) holds whenever each pair of input lifts meets in the prescribed primitive reduction and its sum has the full generic length at that depth. No saturation of the image of $B$ occurs in the proof.

## 2. Real calculation and individual prices

For any full-row-rank real matrix $C$ use its column basis polytope $\mathcal P_C$ and the squared determinant price
$$
     C_C(d)=\inf_{z_j>0}\left(
             \log\det(C\operatorname{diag}(z) C^t)-d\cdot\log z
                              \right).
$$
All logarithms are natural. For a profile $d=(d^+,d^-)$ on $A$ put $a_i=d_i^++d_i^--1$. Then
$$
 d\in\mathcal P_A
     \quad\Longleftrightarrow\quad
     a\in\mathcal P_B,\qquad a_i\le d_i^\pm\le1\quad(1\le i\le l).
$$
Indeed any basis must take at least one member of each pair. The indices taken twice must form a basis $J$ of $B$ and the absolute determinant is $|\det B_J|$, by adding paired columns and expanding. Conversely, first draw $J$ with mean $a$. When $i$ is omitted choose the first member with probability $(d_i^+-a_i)/(1-a_i)$. This realizes the desired means, ignoring the choices of probability zero at $a_i=1$.

Write $h(x)=-x\log x-(1-x)\log(1-x)$, continued at zero and one. For every such profile,
$$
 \boxed{\quad C_A(d)=C_B(a)+
      \sum_{i:a_i<1}(1-a_i)\,
                   h\left(\frac{d_i^+-a_i}{1-a_i}\right).\quad}       \tag{2}
$$
In particular at unit prices, before optimizing,
$$
              \log\det AA^t=\log\det BB^t+(l-m)\log2 .              \tag{3}
$$
To prove (2), put $x_i,y_i>0$ on the two members, $t_i=x_i y_i/(x_i+y_i)$ and $p_i=x_i/(x_i+y_i)$. The determinant of the weighted Gram matrix is
$$
                  \prod_i(x_i+y_i)\det(B\operatorname{diag}(t)B^t)
$$
by the basis description. In the log objective the term for $t$ is exactly the objective for $B,a$. The remainder is the sum of
$$
                 -(1-d_i^-)\log p_i-(1-d_i^+)\log(1-p_i).
$$
Minimize separately, since $t_i>0,\ 0<p_i<1$ are free. This proves (2) also at boundary profiles. Equality (3) follows by setting $x_i=y_i=1$ in the determinant.

The difference in (2) is invariant under invertible row operations on $A$ after subtracting their log squared determinant. In fact every full-row-rank real presentation on these $2l$ coordinates with kernel
$$
                     \{(x,x): Bx=0\}
$$
and no redundant rows differs from $A$ by such an operation. Diagonal rescalings of the columns change the price by the known linear term in $d$ and hence cannot improve (2) after removing that term.

## 3. The whole score and the forced choices

Take elementary scores $X_i,Y_i$ on the two ends respectively, including shifts, with $U_i=\{X_i\ge0\}$, $V_i=\{Y_i\ge0\}$. In the two-chain chart of a pair write $Z_i=\min(X_i,Y_i)$. This is an allowed one-row lattice expression, even if it is not an elementary score.

Both for the geometric volume and for the mean local volume one has
$$
     V(A;X,Y)=\sum_i\mathbf E\max(X_i,Y_i)+V(B;Z).                   \tag{4}
$$
This follows by projecting the entire lattice image as in §1. The first volume is the sum of the join volumes by the one-frame rule on each disjoint pair, and the kernel uses the meets. Thus the loss of $A$ is exactly the loss on the list of minima, including under simultaneous dilation. In (4) the expectations use just the individual pairs and are the same in both calculations.

Let $d\in\partial J(A;X,Y)$ be any geometric subgradient in the $2l$ individual column shifts. Then
$$
        d_i^+\ge \Pr(X_i>Y_i),\qquad d_i^-\ge \Pr(Y_i>X_i).          \tag{5}
$$
Indeed decrease the shift of $X_i$ by $\epsilon>0$. The last term of (4) cannot increase, by monotonicity of the image. The quotient for the decrease in the join term tends to $\Pr(X_i>Y_i)$, and the supporting inequality bounds the quotient for the full decrease above by $d_i^+$. Interchange the two ends for the other inequality.

The profile belongs to $\mathcal P_A$ by the ordinary shift rule. With
$$
     c_i=\min\{r(U_i)-r(P_i),\,r(V_i)-r(P_i)\}
$$
we thus have the profile-independent lower bound
$$
         \boxed{\quad C_A(d)-C_B(a)
                      \ \ge\ 2\log 2\left(\sum_i c_i-m\right).\quad} \tag{6}
$$
In the respective events $X_i\ge0>Y_i$ and $Y_i\ge0>X_i$ the comparisons in (5) are strict. Thus both $d_i^\pm$ are at least $c_i$. Use $h(p)\ge2(\log2)\min(p,1-p)$ in (2), and sum using $\sum_i a_i=m$. In particular the bound holds under arbitrary separate positive changes of scale preserving the two cuts. The same proof applies to other elementary score presentations of the pairs on the same equality graph, satisfying (4) and retaining the two individual cuts.

## 4. An exponential gap at every aspect ratio

Fix $l>m\ge1$, the original $B$, and any elementary right and left scores $X_i,Y_i$ with standard normal marginals on separate words. The different columns can overlap arbitrarily within each end. Put
$$
      \psi(u,v)=m^{-1}J(B;uX+vY).
$$
Take a differentiability point $(u,v)$ in the positive quadrant, and let $(\alpha,\beta)=\nabla\psi(u,v)$. In the power $B_N=B^{\otimes N}$, of size $M=m^N$ by $L=l^N$, use the two cuts
$$
 \begin{split}
 U_{\mathbf i}&=\left\{\bigoplus_{j=1}^N X_{i_j}
                                       \ge N(\alpha-o(1))\right\},\\
 V_{\mathbf i}&=\left\{\bigoplus_{j=1}^N Y_{i_j}
                                       \ge N(\beta-o(1))\right\}.
 \end{split}                                                         \tag{7}
$$
This includes the actual rectangular test [24c (1)](rectangular-cuts-at-one-supporting-direction.md#1-statement) for $uX+vY$, by dividing the thresholds by $u,v$ respectively. Use the same vanishing tolerances across columns. Write $A_N$ for the graph built from $B_N$, with one equality per word, and use any supporting profile $d$ as in §3 for (7).

Let $\rho=m/l$, let $G$ be standard normal, choose $b$ with $\Pr(G>b)=\rho$ and put $\gamma=\mathbf E(G\mid G>b)$. Then
$$
 \kappa=\log(1/\rho)-\gamma^2/2>0,
 \qquad
 \boxed{\quad
     \frac{C_{A_N}(d)-C_{B_N}(a)}{M}
                  \ \ge\ \exp\big(N(\kappa-o(1))\big).
 \quad}                                                               \tag{8}
$$
In contrast, $\log\det B_N B_N^t$ divided by $M$ is only $(N/m)\log\det BB^t$. For $m\ge2$ one can take $B$ with pairwise nonproportional columns and all its maximal minors nonzero. For $m=1$ the obstruction still applies with all columns nonzero. No exceptional incidence among the coefficients is needed.

**Proof.** For every real $s,t$,
$$
                     \psi(s,t)\le\gamma\sqrt{s^2+t^2}.
$$
Indeed at each level the normalized rank of the output is at most one and at most $1/\rho$ times the common input tail. The input law is $\sqrt{s^2+t^2}\,G$ by the separate supports. The pointwise upper bound on the tails is exactly the law restricted and renormalized to its top fraction $\rho$. Integrate the tails, subtracting the unit step on the negative axis. By convexity and positive homogeneity, $(\alpha,\beta)$ is a linear minorant of $\psi$, so $\alpha^2+\beta^2\le\gamma^2$. The strict inequality for $\kappa$ follows already from
$$
     \rho e^{\gamma^2}\le\mathbf E\big[e^{\gamma G}\mathbf 1_{G>b}\big]
                           <\mathbf E e^{\gamma G}=e^{\gamma^2/2}.
$$

Within each column of (7) the two sums are independent with law $\sqrt N\,G$. The Gaussian tail formula gives
$$
 \begin{split}
 r(U_{\mathbf i})-r(U_{\mathbf i}\cap V_{\mathbf i})
          &=\exp\big(-N((\alpha_+)^2+(\beta_-)^2)/2+o(N)\big),\\
 r(V_{\mathbf i})-r(U_{\mathbf i}\cap V_{\mathbf i})
          &=\exp\big(-N((\beta_+)^2+(\alpha_-)^2)/2+o(N)\big)
 \end{split}
$$
where $x_\pm=\max(\pm x,0)$. Both are at least $\exp(-N\gamma^2/2+o(N))$. Apply (6) to all $L$ pairs. This proves (8). Since $B_N$ is integral, $C_{B_N}(a)\ge0$ by expansion over bases and any distribution on them with mean $a$. Thus even the optimized graph price itself is exponentially large per original row.

## 5. The remaining estimate on the graph

Here is a precise equivalent of the general sharp bound. Take **all** the two-end tests of 24c (1) with the tolerances specified there, including shifts and general variances. Use $B_N,A_N,M,L$ as above. Write $W_N=(U,V)$ for the $2L$ separate cuts, $n_N=\lceil N^{5/4}\rceil$, and $\mathcal S$ for any fixed finite set of primes. The required estimate is
$$
 \boxed{\quad
   2\sum_{p\in\mathcal S}\log p\, e_{p,n_N}(A_N,W_N)
        \ \le\ \log\det A_N A_N^t-(L-M)\log2+o(NM).
 \quad}                                                               \tag{9}
$$
In fact by (1) and (3), the limit comparison in (9) is exactly the unit-price bound
$$
     2\sum_{p\in\mathcal S}\log p\,\Delta_p(B;X+Y)
                                   \le\log\det BB^t
$$
by [24c (2)](rectangular-cuts-at-one-supporting-direction.md#1-statement) and the determinant of a tensor power. Here $X,Y$ include the two parts of the shifts. Necessity follows from the sharp comparison by dilation. Conversely such comparisons at differentiable decompositions suffice. Perturb the two scales to positive differentiability points tending to $(1,1)$, apply the estimate at any fixed dilation by monotonicity of the loss in dilation, then pass by continuity at this finite scale and take the supremum. The conjugate and arbitrary-price assertions follow from [24b §5](one-cut-formula-for-the-full-mixed-determinant.md#5-prices-conjugates-and-the-boundary-of-the-argument).

It would also suffice to prove the one-cut bound with right side $C_{A_N}(d)$ less the exact sum in (2), up to $o(NM)$, for some supporting profiles as in §3. Indeed $C_{B_N}(a)\le\log\det B_N B_N^t$.

**Boundary.** The calculations prove (1)–(8) and the equivalence in §5. They do not prove (9). In particular even a proof of the ordinary sharp determinant inequality for every array having only one active end per column, used directly at the graph's supporting profiles, would leave the large real term in (8). This conclusion concerns this fixed equality presentation and its row and price changes. It does not exclude other presentations, or arguments using more than the ordinary determinant of the graph.
