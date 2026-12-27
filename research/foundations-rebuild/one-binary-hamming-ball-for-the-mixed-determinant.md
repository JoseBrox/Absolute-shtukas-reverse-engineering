# One binary Hamming ball for the mixed determinant

AP-007.30y · Persistent · Paper proof of a sufficient criterion

To prove the sharp arithmetic comparison for every matrix and every number of scores, it suffices to estimate one sequence of geometric tensors with coefficients zero and one. The two inputs are binary words. The output is their sum modulo two, and we keep it exactly when at most half of its bits are one.

The reduction uses the [selection of rows in a completed power](the-mixed-determinant-in-nearly-square-matrices.md) and a different observation about the geometry of the resulting row spaces. Their excess over the price of an independent basis is approximately submodular. Consequently the class of row spaces with negligible excess is closed under sums and intersections, in a precise asymptotic sense. This is what permits the passage from one binary test to arbitrary rational equations.

## 1. The test

Use the ordinary geometric price $H$ on the plane in [24d](paying-for-the-information-at-each-end.md). Positions and logarithms have the same normalizations. Fix the upward unit vector $\nu$. For a unit vector $v$ and a height $h>1$ take the sites
$$
          x=-v/2,\qquad y=v/2,\qquad z=h\nu,\qquad
          W_h=\tfrac12(1+|z-x|+|z-y|).
$$
A diagonal tensor with $r$ terms on the three sites has price $W_h\log r$. For fixed $v$ we have $W_h=h+1/2+O(1/h)$ at infinity.

Let $G_n=\mathbf F_2^n$, write $|c|$ for the number of ones of $c$, and put
$$
 \begin{split}
      S_n&=\{c\in G_n:|c|\le n/2\},\qquad r_n=|S_n|,\\
      T_n&=\sum_{\substack{a,b\in G_n\\a+b\in S_n}}
                  e_a^x\otimes e_b^y\otimes e_{a+b}^z .
 \end{split}
$$

**Theorem.** A sufficient condition for the full sharp mixed determinant inequality [23e (4)](the-prime-loss-of-a-whole-flag.md) is
$$
 \boxed{\qquad
   \lim_{n\to\infty}\frac1{\sqrt n}\lim_{h\to\infty}
                \big(H(T_n)- W_h\log r_n\big)=0 .
 \qquad}                                                          \tag{1}
$$
It suffices to assume (1) at the direction $v$ of the chord between the two lowest extreme contacts of one common shape in 24d. If that chord has length zero the sharp comparison already holds. One can instead test all fixed directions, without uniformity in $v$. The inner limit in (1) exists, is nonnegative and is $O(\sqrt n)$. The proposed improvement to $o(\sqrt n)$ is disproved for nonzero common chords by [AP-007.31f](binary-addition-on-a-hamming-ball-has-square-root-excess.md). The implication proved here is still valid.

In particular if the arithmetic bound fails, the expression before the outer limit in (1) has positive upper limit. The test has no variable coefficient matrix, prime, recoding, choice of row frequencies or scalar weights. Its inputs still interact. Replacing the sum condition by independent restrictions on $a,b$ changes the problem.

## 2. A function of row spaces

Work over $\mathbf Q$. For a subspace $U\subseteq \mathbf Q^{d}$ of dimension $r>0$, choose any basis as the rows of a matrix $A$. With $A_i$ its columns put
$$
      Q_U=\sum_{i=1}^d e_i^x\otimes e_i^y\otimes A_i^z,\qquad
      F(U)=r\lim_{h\to\infty}\big(H(Q_U)-W_h\log r\big).
                                                                    \tag{2}
$$
Set $F(0)=0$. This definition is independent of the row basis by local invertibility at $z$. Permuting the coordinates or multiplying them by nonzero scalars preserves $F$, by operations at the first two sites. Appending zero coordinates has no effect either.

Here and below the ordinary tensor price rules are used at finite $h$ before passing to the limit. Transporting the last index shows $H(Q_U)-h\log r$ is nonincreasing. Restricting the first two indices to a set of independent columns gives the diagonal lower bound. For $0<t<h$ send the column label first to $t\nu$ and from there send its $r$-dimensional vector to $z$. Thus
$$
        H(Q_U)\le W_t\log d+(h-t)\log r ,\qquad
        W_t\le 1/2+\sqrt{t^2+1/4}.
$$
The second inequality uses the quadratic mean. Here $W_t$ is given by the same formula also for $0<t\le 1$. These are the wire and shared-label estimates of [22i §2](a-bound-independent-of-the-number-of-columns.md#2-paying-for-the-row-at-the-hub). With $D=\log(d/r)$, optimizing $tD+(\log d)/(8t)$ gives
$$
 0\le \frac{F(U)}r\le \frac D2+\sqrt{\frac{D\log d}{2}},
 \qquad
 \frac{F(U)}{d\sqrt{\log d}}\le
             2\,\frac rd\sqrt{\log(d/r)}\quad(d>1).                 \tag{3}
$$
In particular the normalized upper bound tends to zero both for rank fraction tending to zero and for rank fraction tending to one. Coordinate subspaces have $F=0$.

For direct sums on disjoint coordinate sets and for tensor products we have
$$
 \begin{split}
 F(U\oplus V)&=F(U)+F(V),\\
 F(U\otimes V)&=(\dim V)F(U)+(\dim U)F(V).                         \tag{4}
 \end{split}
$$
The second assertion follows by additivity of $H$. For the first take $r=\dim U,s=\dim V$ positive. The tensor is a direct sum with a sector label at all three sites. Apply the logarithmic sum rule at width $W_h$. In its exponential sum the two terms are
$r+F(U)/W_h+o(1/W_h)$ and $s+F(V)/W_h+o(1/W_h)$. This gives the first identity.

For two subspaces of the same coordinate space of dimensions $r,s$, the main inequality is
$$
 \boxed{\quad F(U+V)+F(U\cap V)\le F(U)+F(V)+(r+s)\log 2\quad}                 \tag{5}
$$
To prove it, start from the direct sum in (4), keeping the sector at $x,z$ and erasing it at $y$. At $x$ use the same invertible change on the two sector coordinates for every $i$. In row coordinates this sends $(u,w)\in U\oplus V$ to $(u+w,w)$ in two copies of the ambient space. After a basis change at $z$ the two kinds of rows are
$$
            (a,L a)\quad(a\text{ in a basis of }U+V),\qquad
            (0,b)\quad(b\text{ in a basis of }U\cap V),
$$
using any linear section of the sum map to define $L$. Multiply the second sector at $x$ by a parameter and the second kind of row at $z$ by its inverse. The constant term retains $(a,0)$ and $(0,b)$ and deletes $L a$. Taking this leading coefficient cannot increase $H$. Indeed in a power of order $k$ one can extract the constant term from $k+1$ nonzero evaluations by interpolation, at price cost at most $W_h\log(k+1)$ before division by $k$.

Restore the two-sector label at $y$ from $x$ by a wire of price $\log 2$. The result is the full direct sum for $U+V,U\cap V$. Both direct sums have total last dimension $r+s$. The expansion for (4) proves (5). In particular the cost in (5) uses **only** the distance between the first two sites.

## 3. Operations with negligible excess

Use ambient dimension $d=L^N$ for a fixed alphabet size $L\ge2$. For this proof, call a sequence of subspaces *negligible* if $F(U_N)/(d\sqrt N)\to0$. This concerns only the price. Even a sequence with dimension close to $d$ is negligible. By (3) and (5) a fixed finite number of sums and intersections preserves this property.

There is also continuity in the rank distance on this scale. If $U\subseteq V$ and $\dim(V/U)=\delta d$, take a complement $C$ of $U$ in $V$. Inequality (5) on $U,C$ bounds $F(V)-F(U)$ above by $F(C)+d\log 2$. For the reverse take $D$ a complement of $V$ in the ambient space. Then $V\cap(U+D)=U$, and (5) bounds $F(U)-F(V)$ above by $F(U+D)+2d\log 2$. The ranks in the two errors are $\delta d$ and $(1-\delta)d$. Consequently by (3), after division by $d\sqrt N$ the two errors tend uniformly to zero as $\delta\to0$ and $N\to\infty$. For an arbitrary pair use the common intersection. In particular a sequence approximable within arbitrarily small limiting rank distance by negligible sequences is negligible. The normalized rank distance is $\dim((U+V)/(U\cap V))/d$.

## 4. From one central cut to every binary threshold

For a subspace $A$ of the letter space $E=\mathbf Q^L$, let
$$
   \mathcal U_N(A,j)=
      \sum_{\substack{J\subseteq [N]\\ |J|\ge j}}
         \bigotimes_{b=1}^N E_{b,J},\qquad
   E_{b,J}=\begin{cases} A & b\in J,\\ E & b\notin J .\end{cases}      \tag{6}
$$
In a basis starting with a basis of $A$ it is spanned by the words containing at least $j$ letters from that part of the basis. In particular (6) does not depend on the other basis vectors.

Take $L=2$ and $A$ spanned by $(1,1)$. Choose the other basis vector $(1,-1)$. In the resulting character basis the rows of $\mathcal U_n(A,\lceil n/2\rceil)$ have entries $(-1)^{c\cdot i}$ for $c\in S_n$, $i\in G_n$. The Fourier changes at $x,y$ in (2) give $T_n$ up to scalar, since the sum over $i$ vanishes unless $a+b=c$. As $r_n/2^n\to1/2$, (1) is precisely negligibility of this one sequence. Bound (3) also gives the unconditional $O(\sqrt n)$ assertion in §1.

**Claim.** Under (1), $\mathcal U_n(A,j_n)$ is negligible for every integer sequence $j_n$.

It is enough to argue along subsequences with
$$
                \frac{2j_n-n}{\sqrt n}\longrightarrow s
                        \in[-\infty,+\infty].
$$
The infinite cases follow from (3) and the binomial tail bound. Suppose $s$ finite. Use **just one** additional block of length $n$. In the character basis let $\xi_b$ on the first block and $\eta_b$ on the second be $1$ for the first letter and $-1$ for the other. For uniform basis words all $2n$ signs are independent. For a fixed integer $k$ choose signs $\epsilon_{ab}$, $1\le a\le k, 1\le b\le n$, such that the $k$-tuples in the columns occur in asymptotically equal proportions. Put
$$
     Z=n^{-1/2}\sum_b\xi_b,\qquad
     Y_a=n^{-1/2}\sum_b\epsilon_{ab}\eta_b .
$$
For each fixed $k$ the variables $Z,Y_1,\ldots,Y_k$ converge jointly to independent standard normals. Indeed the covariances tend to the identity and the independent summands in each fixed linear combination are uniformly $O_k(n^{-1/2})$ with a constant depending on that combination.

Each event $Z+Y_a\ge0$ spans a negligible subspace by (1) at length $2n$. Interchanging the two character basis vectors in a position just multiplies the second original coordinate there by $-1$, which preserves (2). Let $\Phi$ be the standard normal distribution function. The event that at least $\lceil k\Phi(s)\rceil$ of these tests pass also spans a negligible subspace by §3. It is a finite union of intersections in the same basis.

For each fixed $k$ the disagreement probability with the desired cut on the first block converges to that for the normal variables, since all boundaries are contained in finitely many hyperplanes of measure zero. Conditional on $Z=z$ in the limiting experiment each test has success probability $\Phi(z)$ independently of the others. Thus as $k\to\infty$ the disagreement probability with $z\ge s$ tends to zero by the law of large numbers. The two spans have normalized rank distance exactly the disagreement probability.

This proves negligibility of the desired cut padded by the whole second block, by §3. Removing the padding is valid by (4). The factor between the normalized answers is only $\sqrt2$, independently of $k$, because all the tests used the same second block. This proves the claim.

## 5. From two coordinates to all equations

For fixed $L$ consider the subspaces $A$ of the letter space for which **every** sequence of cuts (6) is negligible. Equivalently, the normalized bounds tend to zero uniformly in $j$, by choosing a worst threshold at each length. Coordinate subspaces belong to this class. Here are two closure rules.

* If $A,B$ are in the class and $A\cap B=0$, so is $A+B$.
* If $A,B$ are in the class and $A+B=E$, so is $A\cap B$.

Indeed choose one basis adapted to the two subspaces, by extending a basis of their intersection first inside each and then to $E$. In the first case the count for the sum is the sum of the two counts. In the second the count for the intersection is the sum of the two counts minus $N$. Thus in either case we must test $a+b\ge t$, with $a,b$ the respective counts. The two counts may be dependent.

Under the uniform law in this basis, $a$ has binomial law of mean $\mu=N\dim(A)/L$. In the interval $[\mu-R\sqrt N,\mu+R\sqrt N]$ take integer grid points with spacing $\lceil\delta\sqrt N\rceil$, starting at the floor of its left end. Use the union over these grid points $g$ of
$$
                         \{a\ge g\}\cap\{b\ge t-g\} .
$$
The union uses a bounded number of operations for fixed $R,\delta>0$, so its span is negligible. It is contained in the desired event. Apart from the tails of $a$, disagreement requires $a+b$ to lie in an interval of length at most $\delta\sqrt N+2$ at the threshold. In either closure rule $a+b$ is a binomial count plus a constant. If that count is deterministic, the desired space is zero or full. Otherwise every atom has mass $O_L(N^{-1/2})$ by Stirling's formula. The limiting disagreement is at most $O_L(R^{-2}+\delta)$ by Chebyshev and the atom bound. Apply §3 and let $R$ tend to infinity and $\delta$ to zero.

Every line supported on two coordinates belongs to the class. By scaling and permuting the coordinates use the line $(1,1)$ on the first two. For $L>2$ split the basis words according to the positions occupied by those two coordinates and the exact complementary letters elsewhere. This is a direct sum on disjoint original coordinate sets. For a part with $b$ binary positions the subspace is the binary test of §4 with threshold $j$. By (4) its contribution divided by $L^N\sqrt N$, summed over parts, gives exactly
$$
          \mathbf E\left[\sqrt{b/N}\,
                \frac{F(\mathcal U_b(\langle(1,1)\rangle,j))}
                           {2^b\sqrt b}\right],
                     \qquad b\sim{\rm Bin}(N,2/L)
$$
with zero contribution for $b=0$. It tends to zero uniformly in $j$ by §4 and (3).

Every hyperplane is a direct sum of lines of support at most two. Solve its equation for any variable of nonzero coefficient and set the remaining free variables to the successive standard basis vectors. Apply the first rule one line at a time. Finally write any subspace as an intersection of hyperplanes with independent equations. Each new hyperplane sums with the previous intersection to the full space. The second rule completes the proof that **all** subspaces belong to the class.

## 6. Returning to the arithmetic comparison

Here we use the [displacement estimate 24d (4)](paying-for-the-information-at-each-end.md#2-two-descriptions-of-a-column). We include the constants because a fixed change of the coefficient of $\log r$ would invalidate this application.

Let $B$ be an integral matrix of row rank $r$ with $r$ rows, $U$ its row space. Write $q=\ell v$ for the chord in §1, $\Delta=-q\cdot\nu$ and $s$ for the length of the lower boundary between its contacts. Put $R=\log r$. Use any rational relative interior profile $a$ of the column basis polytope, with $I$ the Shannon entropy of $a/r$. Thus $I\ge R$. Use the full column as both names in 24d, and take row position $h\nu-q/2$ in its coordinates. Translating all sites by $q/2$ gives precisely the positions in (2), after scaling the two inputs by $\ell$. The fixed-count tensor in 24d is a restriction of a power of this tensor, by a projection at the first site. Thus for the excess $e$ per row in 24d, homogeneity and (2) give
$$
 \begin{split}
 e &\le \tfrac{s+\Delta}{2}R-\tfrac{s+\ell}{2}I
           +\lim_{h\to\infty}
            \left[H(Q_U;-q/2,q/2,h\nu)-(h+\Delta/2)R\right]\\
   &=\ell\,F(U)/r+\tfrac{s+\ell}{2}(R-I)
     \ \le\ \ell\,F(U)/r .                                         \tag{7}
 \end{split}
$$
The limit follows from (2) at height $h/\ell$ when $\ell>0$. At zero chord the input sites coincide and the excess is nonpositive directly. The final bound in (7) is independent of the profile, so it extends to the boundary as in 24d §2. Zero columns can be discarded.

In particular for any list $X$ of elementary mixed scores including shifts, any finite prime set $S$, and the total geometric and expected local volumes $J,f_p$, we have
$$
           2E_S(B,X):=
           2\sum_{p\in S}\log p\,\big(J(B;X)-f_p(B;X)\big)
                   -\log\det(BB^t)
                          \le\ell F(U).                              \tag{8}
$$
Indeed use a supporting profile in the shifts. Fenchel's inequality at those shifts bounds the ordinary loss by the conjugate difference in 24d, and the column price infimum there is at most the value at unit prices. This uses the same $H$ and a common copying shape throughout.

If the sharp inequality fails, [30c §§1–3](the-mixed-determinant-in-nearly-square-matrices.md) provide a fixed full-row-rank integer matrix $B_*$ of size $m$ by $L$, $0<m<L$, having an identity block and a strict violation $E_S(B_*,X)>0$. Complete its rows to a unimodular basis. In its $N$th power retain the rows with at least $\lceil Nm/L\rceil$ letters from the first $m$ rows and put on each column the sum of its scores in disjoint slots. The row space is exactly
$$
                     \mathcal U_N({\rm row}(B_*),\lceil Nm/L\rceil).
$$
By [30c (5)–(7)](the-mixed-determinant-in-nearly-square-matrices.md#2-completion-and-row-selection) the excess is the original excess multiplied by
$$
                  N\binom{N-1}{j-1}m^{j-1}(L-m)^{N-j},
                        \qquad j=\lceil Nm/L\rceil .
$$
This multiplier divided by $L^N\sqrt N$ tends to a strictly positive constant. But under (1), §5 makes the right side of (8) divided by $L^N\sqrt N$ tend to zero. This contradiction proves the criterion.

**Scope.** Submodularity with the error in (5) is proved here for geometric prices of row spaces. It does not impose a simultaneous splitting of the arithmetic flags. The sufficient condition (1), in the indicated order of limits, fails on nonzero common chords by [AP-007.31f](binary-addition-on-a-hamming-ball-has-square-root-excess.md). This is not a counterexample to the arithmetic inequality.

## Integration note

Persistent’s [original proof as delivered](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4c41b75df77986557d9dc53e61b45e550b57d7b/research/foundations-rebuild/one-binary-hamming-ball-for-the-mixed-determinant.md) was independently audited. The letter spaces here are over the rational field used for the row-space functional. The subsequent lower bound defeats the geometric test, not the conditional reduction.
