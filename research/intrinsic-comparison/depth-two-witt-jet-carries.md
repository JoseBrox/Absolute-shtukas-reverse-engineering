# Common depth-two Witt jet charts and a genuine carry correction

**Scope.** This is a finite Hasse-jet calculation in the marked arithmetic direction of [CP101-R](arithmetic-ranks-on-witt-grids.md). It does not prove the approximate transport across all prime-selection rules in [the pinned M67108](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M67108.lean#L65-L76). In particular, no proof of an $abc$ inequality follows.

Let $k$ be any field of characteristic $p$. In the coordinate ring $k[X,Y]$ of length-two $p$-typical Witt vectors, give $X,Y$ weights $1,p$. Write $A_{\le D}$ for the span of the monomials of weight at most $D$; a strict normalized cutoff $<N$ with weights $(1/p,1)$ corresponds to $D=\lceil pN\rceil-1$. At a center $(a_i,b_i)$ use local Witt coordinates
$$
 X=a_i+u,\qquad Y=h_i(a_i+u)+v,\qquad
 h_i(a_i+u)=b_i+S_p(a_i,u),\quad
 S_p(a,u)=(a^p+u^p-(a+u)^p)/p ,
$$
where the last polynomial is formed integrally before reduction. The full jet through order $m_i$ is the quotient by the monomials $u^\alpha v^\beta$ of weight $\alpha+p\beta>m_i$. All ranks below are unnormalized.

## A common shear for small total cuts

Assume the bottom digits $a_i$ are distinct and $\sum_i\min(p,m_i+1)\le p+1$. By ordinary Hermite interpolation there is a polynomial $g(X)$ of degree at most $p$ agreeing with $h_i$ modulo $(X-a_i)^{\min(p,m_i+1)}$. The change to $W=Y-g(X)$ and its inverse preserve the ambient weights. At a center with $m_i\ge p$ the difference between $W$ and $v$ has $u$-order at least $p$, so the weighted monomial jet ideal is unchanged, by substitution in both directions. At a center with $m_i<p$, both second coordinates vanish in the quotient and their difference vanishes modulo $u^{m_i+1}$. Thus one common change of coordinates works at all these centers. For each $W$-exponent $b$ the remaining test is ordinary Hermite interpolation at the distinct $a_i$. The joint rank is exactly
$$
 \sum_{b\ge0}\min\big((D-pb+1)_+,\,\sum_i(m_i-pb+1)_+\big).
$$

## Two shallow centers outside that shear range

With two distinct bottom digits and $0\le m_0,m_1<p$, put $r_i=m_i+1$. For every $D\ge0$ the true joint rank is
$$
                 \min(r_0+r_1,\,\dim_k A_{\le D}).
$$
Indeed translate the first Witt center to $(0,0)$ by a weight-preserving map. Write the second center as $(a,b)$ with $a\ne0$. Ordinary Hermite interpolation handles $D<p$, and the bottom polynomials suffice if $D+1\ge r_0+r_1$. In the remaining case write $D=p+k$, $0\le k\le p-2$. Bottom polynomials inject into the two jets. Those vanishing at the first center are $X^{r_0}$ times the polynomials of degree at most $D-r_0$; at the second center divide by the local unit $(a+u)^{r_0}$. They then span all powers through degree $s+k$, where $s=p-r_0$.

The additional inputs $Y$ times polynomials of degree at most $k$ vanish at the first center. Since $(a+u)^{-r_0}\equiv a^{-p}(a+u)^s\bmod u^p$, their new rows at the second center, above $s+k$, come from $(a+u)^s h_1(a+u)$ times those polynomials. The constant second digit does not contribute there. Use rows $j=s+k+1,\ldots,r_1-1$ and columns $i=0,\ldots,k$, in the local coordinate $u$. Up to nonzero row and column scalings the entry is $(j-i-s-1)!/(j-i)!$. In fact the nonconstant carry is $-a^p\log(1+u/a)$ truncated below $u^p$, and the coefficient of degree $n>s$ in $(1+t)^s\log(1+t)$ is $(-1)^{n-s-1}s!(n-s-1)!/n!$, by differentiating the binomial coefficient at upper index $s$; all factorials used have index below $p$.

Let $t_*=\min(k+1,r_1-1-s-k)$. On the first $t_*$ columns multiply each row $j$ by $j!/(j-s-t_*)!$. The resulting columns are polynomials $(j)_i(j-s-i-1)_{t_*-1-i}$, where $(x)_r$ is the falling factorial. Their degrees are at most $t_*-1$. Evaluation at $j=0,\ldots,t_*-1$ gives a triangular matrix with diagonal $i!(-s-1)_{t_*-1-i}$ nonzero modulo $p$, since $s+t_*-1<p$. Thus they are independent on any $t_*$ distinct rows. The additional rank equals $t_*$, giving the formula.

For $r_0=r_1=p$, the new matrix is Cauchy up to scalings and the true rank at $D=p+k$ is $\min(2p,p+2k+2)$. At centers $(0,0),(1,0)$, erasing the carry would give just $p+k+1$ for $0\le k\le p-1$. For $k/p\to\lambda$ with $0<\lambda<1/2$, the missing rank divided by $p$ tends to $\lambda$: it is not a vanishing error in that regime. For $p=3,k=0$ the ranks are five and four. The [exact mod-prime checker](../../computations/check_depth_two_witt_pair.py) uses literal binomial carries and elimination and checks the shallow two-center formula on 4,332 configurations over four prime fields and reproduces the carry-drop example. These controls are separate from the proof, not a local Lean replay.

## A multicolumn injectivity regime from the carry derivative

For pairwise distinct bottom digits, shallow cuts $m_i<p$, and $D=p+k$ with $0\le k<p$, the joint map is injective whenever $\sum_i m_i>p+2k-1$. A kernel element has form $f(X)+Yg(X)$ with $\deg f\le p+k$ and $\deg g\le k$. At center $i$, $T_i=f+h_i g$ vanishes to order $m_i+1$ in $X-a_i$. In characteristic $p$,
$
 h_i'(X)=(X-a_i)^{p-1}-X^{p-1}.
$
Hence $g f'-g'f-X^{p-1}g^2$ vanishes to order at least $m_i$ at $a_i$, by subtracting $g'T_i$ from $gT_i'$ and discarding the term in $(X-a_i)^{p-1}$. Its degree is at most $p+2k-1$, so it is zero. If $g\ne0$, this gives $(f/g)'=X^{p-1}$, impossible in characteristic $p$: the coefficient of $X^{p-1}$ in the derivative of a Laurent series about zero is zero. Thus $g=0$, and ordinary Hermite interpolation gives $f=0$. In particular three complete shallow jets suffice when $k\le p-2$, regardless of their second digits.

**Boundary.** These are direct characteristic-$p$ jet ranks on their actual polynomial inputs. They depend on the prime and do not provide a prime-uniform finite product witness for the full direct Witt jet language. The higher-depth jet comparison, common arithmetic degrees, all-rule marked transport and efficient selection of a prime remain separate.
