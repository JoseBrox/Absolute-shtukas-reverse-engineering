# One cut for the full mixed determinant

AP-007.24b · Persistent · Paper proof

## 1. Statement

Use the original signed two-ended geometry of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), with arbitrary recodings, numbers of scores, shifts and overlaps. Use total volumes $J$ and $f_p$, scalar prime price $-v_p$, and natural logarithms. For a full-row-rank **integer** matrix $B$ of size $m$ by $l$ and one elementary upper cut $U_i$ on each column put
$$
 \begin{split}
       r(B,U)&=r\left(\sum_i B_i U_i\right),\\
       e_{p,n}(B,U)&=n\,r(B,U)-w_{p,n}
                   \left(\sum_i B_i(\Lambda_p U_i)_n\right).
 \end{split}                                                         \tag{1}
$$
Cuts may include zero and full. There is only one raw image at one depth. Its length is taken **before** saturation. In particular (1) is nonnegative.

Given actual scores $X_i$ including shifts on the columns, set $\mu=J(B;X)/m$. In $N$ disjoint copies use $B^{\otimes N}$ and put
$$
 \begin{split}
 X_{\mathbf i}&=X_{i_1}\oplus\cdots\oplus X_{i_N},\\
 U^{(N)}_{\mathbf i}&=\{X_{\mathbf i}\ge N\mu-N^{3/4}\},\qquad
 n_N=\lceil N^{5/4}\rceil .
 \end{split}
$$
An entire copy of the list occupies each slot. All occurrences in a slot retain their original common supports. There is no assumption of independence between the columns.

**One-cut formula.** For every prime,
$$
 \boxed{\quad
 \lim_{T\to\infty}\big(TJ(B;X)-f_p(B;TX)\big)
      =\lim_{N\to\infty}\frac{e_{p,n_N}(B^{\otimes N},U^{(N)})}
                                  {N m^{N-1}} .
 \quad}                                                               \tag{2}
$$
The rank fraction on the right is $1-O(N^{-1/2})$. The same identity holds for any sum weighted by $\log p$ over any set of primes. Thus one explicit sequence of **single** cuts captures all the ordered losses of [23e](the-prime-loss-of-a-whole-flag.md), with the ordinary row term when needed.

**Uniform criterion.** The following three assertions are equivalent.

1. The sharp mixed determinant comparison of 23e (4) holds in all ranks, with all individual prices and the optimization inside the expectation.
2. For every $B,U$ as in (1), every finite prime set $\mathcal P$ and every common depth $n$,
   $$
              \sum_{p\in\mathcal P}\log p\, e_{p,n}(B,U)
                              \le \tfrac12\log\det(BB^t).             \tag{3}
   $$
3. For each fixed finite $\mathcal P$, even the following weaker asymptotic test holds. Take any sequence of integral matrices $C$ of row counts $M\to\infty$, with
   $$
        CC^t=q^2 I_M,\qquad q\in\mathbf Z_{>0},
        \qquad r(C,U)/M\longrightarrow1 ,
   $$
   where the column count and $q$ are polynomially bounded in $M$ with any fixed exponent. Use one cut per column and $1\le n\le(\log M)^2$. Then
   $$
    \boxed{\quad
        \limsup\frac{M^{-1}\sum_{p\in\mathcal P}\log p\,e_{p,n}(C,U)
                                 -\log q}{\log M}\ \le\ 0 .
    \quad}                                                            \tag{4}
   $$

Thus a fixed additive cost per row, or even $o(\log M)$ per row, would suffice in (4). It suffices to test powers of one rectangular matrix at a time, with the particular cuts in (2) on active columns and empty cuts on any added columns. The criterion is a reduction. We do not assume or prove (4) in general.

## 2. Geometric concentration and the upper estimate

Write $S(x)=\sum_i B_i\{X_i\ge x\}$. In the geometric volume its normalized ranks $r(S(x))/m$ are the upper tails of an output height $Y$ with mean $\mu$ and finite variance. This is the flag integral of [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word). For the tails use a sum of the input ranks at the positive end and a fixed basis at the negative end. The input marginals are shifted Gaussians or constants.

The output law of the power is the law of a sum of $N$ independent copies of $Y$. Here are details on the disjoint product used in this assertion. The cut of a sum on two disjoint supports is the join of the products of cuts with levels adding to at least the threshold, in rank completion. Use the rectangle rule of 11d and the sum of the scores on separate registers, or approximate by finite lower and upper grids. Two nonconstant independent Gaussian inputs give no boundary mass, as does a sum with just one nonconstant term. Constant pairs are treated literally. Taking the image, the finite sum over columns commutes with the join over the grid. Products distribute over sums in each argument and commute with the rational images, by [5c §1](primitive-products-at-every-depth.md#1-statement) on the generic fibre, or by the product ranks and the inclusions. Thus the output flag is the disjoint convolution of the two output flags. Finite chains give ordinary convolution of the laws by taking successive rectangle differences. Truncate and round the output flags, then pass to the limit. Threshold atoms, if any, are kept by the upper-cut convention, or one can use the law at continuity points for the concentration bound.

With $M=m^N$, $s_N=N\mu-N^{3/4}$, and $r_N=r(B^{\otimes N},U^{(N)})$, Chebyshev gives
$$
                 1-r_N/M=O(N^{-1/2}).                                \tag{5}
$$
This concentration argument uses the geometric product only. The local laws can have mixtures.

Let $\Delta_p(B;X)=\lim_{T\to\infty}(TJ(B;X)-f_p(B;TX))$, finite by [23e](the-prime-loss-of-a-whole-flag.md). For any level $s$ and depth $n$ we have
$$
              e_{p,n}(B,\{X_i\ge s\})\le\Delta_p(B;X).              \tag{6}
$$
For columns generating $\mathbf Z^m$, this is the one-level term of 23e (2). In general write $B=P B_0$ with $P$ integral nonsingular and $B_0$ generating $\mathbf Z^m$. At depth $n$ applying $P$ to any image lowers its length by at most the length of the kernel on the full ambient, at most $v_p(\det P)$ by Smith reduction. Its geometric rank is unchanged. This proves (6) by the row rule. Notice that no primitivity of $B$ is required.

The disjoint product law for matrix volumes gives
$$
      \Delta_p(B^{\otimes N};X^{(N)})=N m^{N-1}\Delta_p(B;X),
$$
where $X^{(N)}$ denotes the list $X_{\mathbf i}$. The matrix identity holds for the expected volumes as well as geometrically, as in [23h §3](isometry-on-the-geodesic-hull-of-the-scores.md#3-a-power-that-preserves-the-size-of-the-presentation). Thus (6) gives the upper estimate in (2) at every $N$.

## 3. A one-sided inclusion at the primes

Fix $T>0$ first. Let $Z_N$ be the height of the local image of $B^{\otimes N}$ with inputs $T X_{\mathbf i}$ relative to the unit in its $M$ rows, using volume per row for the relative law. Then
$$
          \mathbf E Z_N=N f_p(B;TX)/m,\qquad
          \|Z_N\|_2\le N\,\|Z_1\|_2 .                               \tag{7}
$$
The mean is the product rule. For the norm, change one product factor at a time to the unit and use the triangle inequality and the isometry for a common factor, [5b (4)](convolution-for-arbitrary-linear-systems.md#2-interchange). The second moment is finite by the pivot and image bounds there. In particular (7) needs no concentration of a prime average.

In each input clip $T(X_{\mathbf i}-s_N)$ to $[-n_N,0]$ in the one-row lattice. This contains the primitive cut of (2) at depth $n_N$. Indeed in the one-frame calculation the clip dominates the function zero on that upper cut and $-n_N$ elsewhere. The latter is the limiting clip as the dilation tends to infinity, including at a constant score on the threshold. This is precisely the finite window construction of [23e §2](the-prime-loss-of-a-whole-flag.md#2-a-finite-list-with-integer-gaps).

The image of these clipped inputs, with the output floor adjoined, is contained in the clip of the whole output shifted by $-T s_N$. The bound by the ceiling uses integrality of $B$ and the other inclusion uses the original image with the same shift. Thus for $e_N=e_{p,n_N}(B^{\otimes N},U^{(N)})$,
$$
       \frac{e_N}{M}
         \ \ge\ \mathbf E\min(n_N,(T s_N-Z_N)_+)
                               -n_N(1-r_N/M).                        \tag{8}
$$
Here the missing length on the **full** output has to be corrected by the missing geometric rank. Omitting that correction would charge zero rational directions at every depth.

Use $\min(n,z_+)\ge z-z^2/n$. By (5) and (7), the two errors in the lower bound on $e_N/M$ are $O_T(N^2/n_N)$ and $O(n_N N^{-1/2})$, both $o(N)$. Consequently
$$
       \liminf_N\frac{e_N}{N m^{N-1}}
                 \ge T J(B;X)-f_p(B;TX).
$$
Send $T$ to infinity. Together with (6) this proves (2). For sums over primes, the upper majorant $\Delta_p(B;X)$ is summable with weights $\log p$ by the dilation-uniform bound of 11d and nonnegativity. This also proves the assertion for arbitrary prime sets.

## 4. Recovering the sharp bound from the rough test

Assertion 1 implies (3) by (6) and the ordinary bound at unit prices under dilation. Each list of cuts is a threshold list at zero after putting its individual levels into the shifts. Use constant positive and negative scores for full and empty. Assertion 2 immediately gives 3.

Assume now (4). First take $m\ge2$ and an integral $m$ by $l$ full-row-rank $B$. Fix $\mathcal P$. Choose a rational $q_0>\|B\|_{\rm op}$. The positive rational matrix $q_0^2 I-BB^t$ is $W W^t$ for a rectangular rational $W$, by rational diagonal elimination and the four-square theorem on the positive rational diagonal entries. Clear denominators by a positive integer $c$. Thus
$$
      C=c[B\ W],\qquad CC^t=q^2 I,\qquad q=c q_0\in\mathbf Z .
$$
Use (4) for the fixed set enlarged by all primes dividing $c$ and the powers $C^{\otimes N}$. Use the cuts of (2) for the columns of $(cB)^{\otimes N}$ and empty cuts on every other column. Hence the rank and raw image are exactly those for the active columns. All size conditions hold, since the base matrix is fixed and $n_N\le(\log m^N)^2$ eventually. The geometric mean used for the cuts is unchanged by $c$.

Divide the inequality by $N$ per row and apply (2) to $cB$. Since $\log(m^N)/N=\log m$ is fixed, the allowed error disappears. The term $m\log c$ cancels by the scalar rule at its primes. Discard the extra primes for $B$ by nonnegativity and let $q_0\downarrow\|B\|_{\rm op}$. We obtain
$$
             \sum_{p\in\mathcal P}\log p\,\Delta_p(B;X)
                            \le m\log\|B\|_{\rm op}.                  \tag{9}
$$
A block sum of two identical copies, retaining the very same labels, gives the rank-one case by additivity and the unchanged operator norm.

For $P\in\mathrm{GL}_m(\mathbf Q)$ use (9) on $cPB$ with $c$ clearing denominators and with $\mathcal P$ enlarged by all primes in $c$ and in $\det P$. Subtract the row term by the product formula. Thus the original left side is at most
$$
                     m\log\|PB\|_{\rm op}-\log|\det P|.
$$
Take rational approximations to $(BB^t)^{-1/2}$ to obtain $\tfrac12\log\det(BB^t)$. Exhaust the primes. Clearing a common denominator then gives this all-prime inequality for rational $B$ with signed terms at denominator primes.

## 5. Prices, conjugates and the boundary of the argument

For clarity the last inequality has no $d$ and no prices. It applies to every shifted list. For a fixed list use $J^\star(d),\phi_p^\star(d)$ for the conjugates in additional individual shifts. At a differentiable support with gradient $d$, [23e §5](the-prime-loss-of-a-whole-flag.md#5-conjugates-and-ties) gives
$$
             \mathbf E\phi_p^\star(d)-J^\star(d)\le\Delta_p(B;X)
$$
when the supporting shifts are included in $X$. Conjugate differences are invariant under these translations. Thus we get the unit-price conjugate bound at such gradients. The closed convex argument of that section on each supporting face, followed by relative interior and boundary approximation, gives the unit-price bound for the entire column basis polytope. One may do this for finite sets containing the denominator primes and then exhaust, or first normalize to integral columns.

Finally multiply column $i$ by a positive rational $s_i$. The geometric function is unchanged. The local conjugate increases by $\sum_i d_i v_p(s_i)$ by translation. Applying the all-prime unit-price bound to the new matrix gives
$$
 2\sum_p\log p\ \big(\mathbf E\phi_p^\star(d)-J^\star(d)\big)
      \le \log\det(B\operatorname{diag}(s_i^2)B^t)
                                   -\sum_i d_i\log s_i^2 .
$$
Continuity on the right permits all positive prices. This proves assertion 1.

The cap in (1), a **single** integer depth, is essential in the lower comparison (8). No uniform theorem on successive refinements, changing subgradients, or choices of relative prime depths is needed to deduce the sharp bound. What remains is the sublogarithmic estimate (4) for these one-level images. An error proportional to $\log M$ per row would survive, so the existing general estimate with that size of error does not settle the test.
