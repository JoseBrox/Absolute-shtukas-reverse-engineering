# IR45 — An archimedean saving in the weight-four discriminant

**BN-06.** This note sharpens the real-place estimate (6) of [IR37](39-weight-four.md). The result is a **negative** cubic leading term in the upper bound for the logarithm of the discriminant. It is independent of the prime-by-prime estimates. We use the parity bases and the pencil $M(T)=A+TC_3$ of IR37 §1, with $C=C_3$ the cubic principal coefficient sum. The estimates on individual minors are designed to survive the addition of rational zeros and evaluation rows.

## 1. Statement

Let $0<\beta<\alpha\le1$, $\alpha+\beta\ge1$, and take

$$
A_0=\lfloor\alpha m\rfloor,\qquad B_0=\lfloor\beta m\rfloor,
 \qquad s_a=1+\mathbf1_{a\le A_0}+\mathbf1_{a\le B_0}.
$$

Write $D=m+A_0+B_0$. Form the $D$-square pencil $M(T)$ using all $E_{a,r}$ and $O_{a,r}$ of IR37 with $1\le r\le s_a$. Use integral projections $U_0,V_0$ with polynomially bounded entries to a square pencil $U_0^tM(T)V_0$ of size $n=D-O(1)$ whose determinant $f(T)$ has degree $n$ and nonzero discriminant $\Delta$. The projected determinants in IR37 are examples when $(\alpha,\beta)=(1,3/4)$. More generally the same argument works whenever $A_0+B_0\ge m$. The choice of projections will play no role in the bound.

For an interval $[l,r]\subset[0,J]$ of positive length $L=r-l$, take any fixed nonzero finite real vector $w=(w_1,\ldots,w_N)$ and put

$$
q_w=\sum_{j=1}^N j w_j^2,\qquad
 g(x)=\sum_{j=1}^N w_j\sin(j\arccos(1-2x/J)).
$$

Define

$$
P_w(y)=\min_{E\subset[l,r],\ |E|=y}\int_E g(x)\,dx,
 \qquad
 \mathcal F(l,r,J;w)=\frac4{q_w}\int_0^L P_w(y)_+^2\,dy.
\tag{A1}
$$

The minimum is over measurable subsets, equivalently integrating the increasing rearrangement up to mass $y$. One may use different vectors on the two intervals in the theorem.

For the third contribution set $h=1-\alpha$, $L_\infty=h+\beta$, and

$$
M=\frac{\beta^2}{\alpha^2(\alpha^2-\beta^2)} .
$$

If $\alpha=1$ and $8(1-\beta^2)\ge\beta^3$, set

$$
Q(z)=z^2\left(\frac32+\log\frac{8}{M z}\right),\qquad 0\le z\le L_\infty.
\tag{A2}
$$

Terms $z^2\log z$ at zero are set to zero. If $\alpha<1$, put

$$
V=\alpha^2(1-\alpha^2),\quad
 \lambda=1-\frac{h\alpha}{\pi V},\quad
 G=\frac14\log\frac{16}{M V},\quad H=\frac12\log\frac1{M V},
 \qquad P=G+\log V+\frac32+\log\frac{2\lambda}{\alpha}.
$$

Use this case when $\lambda>0$, $MV\le1$, $P-\log\beta\ge1/2$ and $P-\log(\beta-h)\ge3/2$, the last condition omitted at $\beta=h$. Write

$$
Q(z)=Gz^2+Hzk+(P-\log k)k^2,\qquad k=(z-2h)_+ .
\tag{A3}
$$

Both choices of $Q$ are nonnegative, nondecreasing and convex on the indicated interval by differentiation. Outside these sufficient conditions one may always replace that contribution by zero.

**Theorem.** Under these conditions

$$
\log|\Delta|\le -m^3\left(
  \mathcal F(0,\beta,\alpha;w_3)
  +\mathcal F(\beta,\alpha,1;w_2)
  +2\int_0^{L_\infty} Q(z)\,dz
  \right)+o(m^3).
\tag{A4}
$$

The coefficient on the right in parentheses is greater than $1.512$ at $(1,3/4)$ and greater than $0.473$ at $(3/4,1/2)$ with the finite vectors in the checker. The third term alone at $(1,3/4)$ is

$$
\frac{2\beta^3}{3}\left(\frac{11}6+\log\frac{8}{M\beta}\right)>1.11 .
$$

## 2. A local coefficient estimate for the discriminant at the complex place

Let $f(T)=a\prod_{i=1}^n(T-\xi_i)$ have degree $n\asymp m$, with simple roots and coefficient logarithms bounded above by $O(m\log m)$. Let $\tau$ run over a fixed finite set of distinct complex numbers, possibly including infinity. Use $f_\tau(X)=f(\tau+X)$ at finite points and $X^n f(1/X)$ at infinity. Suppose

$$
\log|[X^j]f_\tau(X)|\le O(m\log m)-Q_\tau(j),
 \qquad 0\le j\le n,
\tag{A5}
$$

where $Q_\tau$ is nonnegative, convex, nonincreasing, and zero for $j\ge N_\tau$. If $\sum N_\tau\le n-1$, then

$$
\log|\operatorname{disc} f|\le
             -2\sum_\tau\sum_{j=1}^{N_\tau} Q_\tau(j)+O(m^2\log m).
\tag{A6}
$$

To prove this, put $b=\log|a|+\sum_i\log^+|\xi_i|$. The corresponding logarithmic Mahler measure at $\tau$ is $b+O(n)$, with equality at infinity, by the root formula. It is bounded above by $O(m\log m)$ by the coefficient bound. For each $\tau$ sort $w_i=(-\log|\xi_i-\tau|)_+$ in decreasing order, or $w_i=\log^+|\xi_i|$ at infinity. At most one $w_i$ can be infinite. For $s\ge0$, Jensen's formula on the circle of radius $e^{-s}$ and (A5) give

$$
b-\sum_i\min(w_i,s)\le O(m\log m)-\min_j\{Q_\tau(j)+s j\}.
$$

Choose $-s$ a supporting slope to $Q_\tau$ at $j\ge1$. Since the first $j$ terms of the sum on the left cost at most $js$, we get

$$
\sum_{i>j}w_i\ge b+Q_\tau(j)-O(m\log m).
$$

In the root formula for the discriminant use the distances
$|\xi_i-\xi_j|/(\max(1,|\xi_i|)\max(1,|\xi_j|))$.
Within a fixed small neighborhood of $\tau$, each is at most twice the larger of the two local distances, also using reciprocal coordinates at infinity. Choose the neighborhoods disjoint. Truncating $w_i$ to zero outside them costs $O(n^2)$ in the pair sums because the removed values are bounded. Hence

$$
\log|\operatorname{disc} f|\le
 (2n-2)b-2\sum_\tau\sum_{j=1}^{N_\tau}\sum_{i>j}w_i+O(n^2).
$$

The remaining coefficient of $b$ after substitution is nonnegative, proving (A6). In particular no lower bound for the leading coefficient is needed.

## 3. Four distinguished finite parameters

Let $x=1/4,1/3$ with respective jumps $h_x=1,-1$. Write

$$
L(t)=\sum_{j\ge0}\sum_x h_x
       \left(\frac1{t+j+x}+\frac1{t+j+1-x}\right).
$$

The sum converges locally uniformly away from its poles by cancellation of the two jumps. The germs from (3) of IR37 are

$$
L_a(t)=Q_T(t-a)-L(t),\qquad Q_T(z)=L(z)-Tz^2
\tag{A7}
$$

for every signed nonzero integer $a$. Indeed $L(t)-L(t+1)$ is exactly the rational difference there, and the formula gives the prescribed reflection at negative centers.

Set $p_1(z)=\pi/\sin(\pi z)$, $p_j=(-1)^{j-1}p_1^{(j-1)}/(j-1)!$ for $j=2,3$. These are antiperiodic under translation by one. Their principal terms at zero are exactly $z^{-j}$. Every $p_i p_j$ has residue zero at zero by the residue theorem on a period strip and exponential decay on the horizontal sides. For $s=2,3$ consider

$$
K_s(T)_{ij}=\operatorname{Res}_{z=0}Q_T(z)p_i(z)p_j(z)\,dz,
                 \qquad 1\le i,j\le s.
$$

Both determinants have two distinct simple roots, and the four roots are distinct. Here are the details. Put $c=\pi^2/6$, $e=7\pi^4/360$, $p=-4c$, $q=-64c^2$, $r=750\zeta(5)$, $u=-(26432/35)c^3$, $y=30\zeta(3)-T$. Then

$$
K_3(T)=\begin{pmatrix}
 p&y&q+cp\\
 y&q-2cp&r-cy\\
 q+cp&r-cy&u+6ep
 \end{pmatrix}
$$

and $K_2$ is its leading block. Indeed the Taylor coefficients of $Q_T$ in degrees 1 through 5 are $p,y,q,r,u$, by the sums $(4^i-2^i-3^i+1)\zeta(i)$ for $i\ge2$ and the even zeta evaluations. Use $p_1(z)=z^{-1}+cz+ez^3+O(z^5)$. The quadratic for $K_2$ has two real roots. The determinant for $K_3$ is

$$
912 c^3 y^2-144c^2 r y+86016 c^6+4c r^2
$$

with discriminant $6144c^4(r^2-51072c^5)<0$, as follows already from $\pi>3.14$ and $\zeta(5)\le1+2^{-5}+3^{-5}+1/(4\cdot3^4)$.

Fix a root $\tau$ belonging to $s$. Take a nonzero kernel vector $(u_j)$ for $K_s(\tau)$, with $u_s\ne0$ by invertibility of the preceding block, and let $U=\sum_{j\le s} u_j p_j$. There is a combination $V_0$ of the same $p_j$ such that

$$
Q_\tau^*(z)U(z)-V_0(z)=O(z^s),
           \qquad Q_\tau^*(z)=L(z)-\tau z^2.
\tag{A8}
$$

Choose $V_0$ to match the principal part. The kernel equations and $\operatorname{Res}p_i p_j=0$ then give the first $s$ regular Taylor coefficients as zero. We use $Q_\tau^*$ to distinguish the germ from the convex coefficient bounds of §2.

## 4. A family of columns with a common holomorphic extension

Take $I=\{a:s_a=s\}$ and put $J_0=A_0$ for $s=3$, $J_0=m$ for $s=2$. Thus the available multiplicity at $1\le |b|\le J_0$ is at least $s-1$. Write

$$
B(z)=\frac{\sin\pi z}{\pi}U(z),\qquad
 B_1(z)=\frac{\sin\pi z}{\pi}V_0(z).
$$

These are periodic meromorphic functions with poles of order at most $s-1$ at the integers and bounded away from fixed neighborhoods of those poles.

For each $a\in I$ form the odd part by subtraction

$$
F_a^+(t)-F_a^+(-t),\qquad F_a^+(t)=\frac{B(t)}{t-a}.
$$

Keep its principal terms at $\pm b$ only through the available orders $s_b$, $1\le b\le m$, and sum these terms as rational functions to get a column function $f_a$. This replaces the original order-$s$ columns at centers in $I$. Indeed the coefficient of order $s$ at a positive center in $I$ is $u_s$ at $a$ and zero at all others. The other basis coefficients are uniformly bounded by unit spacing. The change and its inverse have polynomially bounded entries since the replaced block is a nonzero fixed scalar times the identity, up to sign.

The column $M(\tau)f_a$ is the value at parameter $z=a$ of a common vector function $Y(z)$ such that

$$
Y\left(\frac{J_* w^2}{1+w^2}\right),\qquad
            J_*=J_0+1/2,
\tag{A9}
$$

is holomorphic and bounded in norm by $m^{O(1)}$ on $\operatorname{Re} w>m^{-2}$.

Here is a residue proof. Each row functional on the odd column is the negative sum of the residues of $L_b(t)E(t)f_a(t)\,dt$ over positive centers. For the untruncated meromorphic odd part one can equivalently use $F_a^+$ and sum over all signed centers by reflection. By (A7)–(A8) this latter sum, before the overall minus sign, is exactly the sum of the residues at the signed centers of

$$
(B_1(t)-L(t)B(t))\frac{E(t)}{t-a}\,dt .
\tag{A10}
$$

Indeed the difference in the numerator vanishes to order $s+1$ at each integer by periodicity and (A8). The row pole order at $a$ is at most $s$, and at every other center it is at most $3\le s+1$.

Move the sum in (A10) to the complementary poles by the residue theorem. Large squares with vertical sides through half-integers and horizontal sides of comparable height suffice. On these contours $B,B_1,L$ are bounded, the latter by the summable differences after grouping the jumps. The factor $E(t)/(t-a)$ gives vanishing boundary integrals. The complementary poles are integers outside the signed interval, including zero, and negative noninteger poles of $L$. The residues depend on the parameter $a$ only by linear combinations of $(c-a)^{-1},(c-a)^{-2}$ at these poles $c$. Their coefficients have norm at most $m^{O(1)}/(1+|c|)$ by the row evaluations and their derivatives. This bound uses the uniform distances of the nonintegers from the integer poles and the bounded regular jets of $L$ at integers.

The truncation corrections have exactly the same description, now also allowing integers $|c|>J_0$ inside the signed interval. In detail $F_a^+(t)$ is the sum of its integer principal parts by the same contours applied to $F_a^+(z)/(z-t)$, with locally uniform convergence away from the poles. At each omitted integer $c\ne a$ the omitted coefficients are linear combinations of $(c-a)^{-1},(c-a)^{-2}$. The functional on the omitted powers is a finite sum of residues at the signed centers, bounded by $m^{O(1)}/(1+|c|)$ by unit spacing and the bounded local jets. The center $a$ has no omitted powers. This gives the asserted common description with all $c$ outside $(0,J_*)$.

For $z=J_* w^2/(1+w^2)$ the denominator satisfies

$$
(c-z)^{-1}=\frac{1+w^2}{(c-J_*)\big(w^2+c/(c-J_*)\big)}.
$$

The second quadratic factor has its zeros on the imaginary axis. Its absolute value is at least $m^{-4}$ in the indicated half-plane. Subtracting numerator and quadratic factor shows that the reciprocal is bounded by $m^{O(1)}/(1+|c|)$ there. Thus the series of residue expressions converges uniformly and proves (A9).

## 5. Finite-root contributions

For a selection of $k$ distinct columns with parameters $a\in I$ put

$$
z_a=\sqrt{a/(J_*-a)},\qquad
 \theta_a=\arccos(1-2a/J_*).
$$

The logarithm of their Euclidean volume is at most

$$
O(m\log m)-\sum_{a<b}
       \log\frac{z_b+z_a}{z_b-z_a}.
\tag{A11}
$$

Indeed Gram–Schmidt projects (A9) onto the orthogonal complement of earlier columns. This vector function vanishes at all earlier $z_b$, so by the Schwarz lemma in the half-plane its value at $z_a$ costs at most the initial uniform bound times
$\prod_b |z_a-z_b|/(z_a+z_b-2m^{-2})$.
Apply the scalar result to norm-one linear functionals, using the disk automorphisms for the zeros. Since the smallest $z_a$ is $\gg m^{-1/2}$, replacing the denominators by $z_a+z_b$ costs $O(m\log m)$ in the entire sum.

Now $z_a=\tan(\theta_a/2)$. The pair sum in (A11) is at least

$$
\sum_{j=1}^N \frac1j\left(\sum_a\sin(j\theta_a)\right)^2
                  -O(m\log m).
\tag{A12}
$$

The log ratio is
$\log|1-e^{i(\theta_a+\theta_b)}|-\log|1-e^{i(\theta_a-\theta_b)}|$.
Insert a radius $r_*=1-m^{-3}$ inside both exponentials. The distinct angles are separated by $\gg m^{-1}$ and are $\gg m^{-1/2}$ from both endpoints, so the change is $O(m^{-2})$ per pair. Expand the two logarithms into convergent power series. Summing gives nonnegative squares with factors $r_*^j/j$ after allowing for the diagonal, whose cost is $O(m\log m)$. Keeping $j\le N$ proves (A12).

For fixed weights $w$, let $P_m(k)$ be the sum of the $k$ smallest values of $\sum_{j\le N}w_j\sin(j\theta_a)$ on $I$, and $P_m(0)=0$. Cauchy–Schwarz in (A12) bounds the volume by

$$
\exp\left(O(m\log m)-P_m(k)_+^2/q_w\right).
$$

The function $k\mapsto P_m(k)_+^2$ is nondecreasing and convex on the grid, with linear interpolation, since the increments of $P_m$ are sorted. Expanding the fixed projections by minors after the column change in §4, the coefficient of degree $j$ in $f(\tau+X)$ uses at least $(|I|-(D-n)-j)_+$ of these columns at $\tau$. All other columns have polynomial norm and the number of terms is $\exp(O(m\log m))$. This gives (A5) with

$$
Q_\tau(j)=P_m\big((|I|-(D-n)-j)_+\big)_+^2/q_w.
$$

The two roots for this $s$ make the same contribution. Since $m^{-1}P_m(k)$ converges uniformly to $P_w(k/m)$ on the corresponding grid up to $o(1)$ endpoint changes, (A6) gives $\mathcal F$ from (A1) in the cubic coefficient. The uniform convergence follows by replacing $g$ on intervals of length $1/m$ by its sampled values, using uniform continuity. Sorting or minimizing integrals over sets of a given measure changes the resulting integrals by at most the $L^1$ error.

## 6. The coefficient at infinity and an exterior Cauchy integral

Normalize the signed bases by multiplying $E_{a,r}$ by $(-1)^r$ and $O_{b,l}$ by $(-1)^{l+1}$, so the principal coefficients at the positive centers are one. In $C$ first eliminate the rows and columns of orders one and two at all $a\le A_0$. Their block is exactly $\left(\begin{smallmatrix}0&I\\ I&0\end{smallmatrix}\right)$. The remaining indices are single-pole indices $A_0<c\le m$ and triple-pole indices $a\le B_0$. After dividing each remaining row by its center, the Schur complement has the form

$$
\begin{pmatrix}0&H\\ H^t&S\end{pmatrix},
 \qquad H_{ca}=\frac{2}{a^2-c^2}.
\tag{A13}
$$

The changes and their inverses have entries of polynomial size. The high block satisfies

$$
S_{ab}=\frac2{a^2 b^2}+
 4\sum_{c>A_0}\left(\frac{t}{(a^2-t^2)(b^2-t^2)}\right)'_{t=c}.
\tag{A14}
$$

For verification write $D_j(a,c)=(a-c)^{-j}$ for $c\ne a$ and put $D_j(a,a)=0$. The triple-triple block before elimination is zero since contributions at the two centers cancel. Before row division the correction is the negative sum over $0<|c|\le A_0$ of

$$
D_1(a,c)\big(D_2(b,c)+D_2(-b,c)\big)
 +D_2(a,c)\big(D_1(b,c)+D_1(-b,c)\big).
$$

The complete sum over $c\in\mathbb Z$ vanishes by reflecting $c\mapsto a+b-c$ on the $b$ terms and $c\mapsto a-b-c$ on the $-b$ terms. Thus take the positive sum over the complement instead. At $c=0$ this gives $2/(a b^2)$ and combining $\pm c$ outside the interval gives the derivative in (A14) times $4a$.

Set $a_*=A_0+1/2$. Integrate the rational function inside the derivative in (A14) times $\pi^2/\sin^2(\pi t)$, closing the line $\operatorname{Re}t=a_*$ to the right through half-integer real parts. Only the integer double poles occur in the right half-plane, giving

$$
S_{ab}=\frac2{a^2 b^2}-
  2\pi\int_{\mathbb R}
  \frac{(a_*+iy)\operatorname{sech}^2(\pi y)}
       {(a^2-(a_*+iy)^2)(b^2-(a_*+iy)^2)}\,dy.
\tag{A15}
$$

The rank-one term costs only one index in all ensuing bounds.

## 7. Bounds for the mixed minors

Select a square minor of (A13), omitting the first term of (A15). Suppose it uses $u$ single-pole rows, $v$ single-pole columns and has total size $l$. A nonzero term requires $k=l-u-v\ge0$. There are $u+k$ triple-pole columns and $v+k$ triple-pole rows. The minor is an integral of a product of two Cauchy determinants with $k$ common integration variables and $u$ or $v$ fixed single-pole nodes, against the product of the $k$ weights in (A15), up to constants of size $\exp(O(m\log m))$. This follows by expanding the two single-pole blocks by minors and applying the integral determinant identity to the remaining $k\times k$ block, or just by determinant multilinearity followed by symmetrizing the variables.

Divide all nodes by $m$, absorbing powers of $m$ in $\exp(O(m\log m))$, and write $a'=a_*/m$. The variable nodes are $z_j=a'+iY_j$ and the fixed nodes are $z_j=c_j/m$, $A_0<c_j\le m$. The other Cauchy coordinates are $x_i=b_i/m\le B_0/m$. In a determinant of size $t=u+k$ the absolute Cauchy formula for $(z_j^2-x_i^2)^{-1}$ is

$$
\frac{\prod_i r_i\, |\operatorname{Vdm}(r)|\,
      |\operatorname{Vdm}(\delta)|}
       {\prod_{i,j}|1+r_i\delta_j|},
 \quad r_i=(a'^2-x_i^2)^{-1},\quad \delta_j=z_j^2-a'^2 ,
$$

where $\operatorname{Vdm}$ is the Vandermonde product. For real nodes $|1+r_i\delta_j|\ge1+\delta_j/a'^2$. For the vertical nodes the corresponding inequality with absolute values follows by squaring, using

$$
\frac{|(a'+iY)^2-x^2|^2}{(a'^2-x^2)^2}
     =1+\frac{2(a'^2+x^2)}{(a'^2-x^2)^2}Y^2+
                \frac{Y^4}{(a'^2-x^2)^2}\ge(1+Y^2/a'^2)^2.
$$

Since $|1+\delta_j/a'^2|\ge1$, the determinant is at most

$$
\prod_i r_i\,|\operatorname{Vdm}(r)|\,
           |\operatorname{Vdm}(v(z_j))|,\qquad
              v(z)=a'^2(1-a'^2/z^2).
$$

The $r_i$ occupy an interval of length $M+O(1/m)$ and the fixed $v(z_j)$ occupy one of length $V+O(1/m)$ if $\alpha<1$. On an interval of length $L$, $t$ points have Vandermonde product at most $(L/4)^{t(t-1)/2}\exp(O(t\log(2t)))$. This follows by replacing the monomial columns by monic Chebyshev polynomials and applying Hadamard. The variable-node diameter bound $|v(a'+iY)-v(a'+iY')|\le 2a'|Y-Y'|$ follows by differentiating on the line. For a fixed node $v_0\in[0,V+O(1/m)]$, $v(a'+iY)$ has nonnegative real part, so

$$
|v(a'+iY)-v_0|\le (V+O(1/m))\exp\left(\frac{a'|Y|}{V+O(1/m)}\right)
$$

by $\sqrt{1+t^2}\le e^{t/2}$ for $t\ge0$. In the two determinants together $u+v\le2hm+O(1)$. Absorb these exponential factors in the weight $\operatorname{sech}^2(\pi mY)$, leaving a bound by a constant times $e^{-2\pi\lambda' m|Y|}$ for any fixed $0<\lambda'<\lambda$, including the linear factors $|a'+iY|$ in (A15). In the case $\alpha=1$ there are no fixed nodes and any $\lambda'<1$ works.

The remaining integral of the squared Vandermonde satisfies

$$
\log\int_{\mathbb R^k}|\operatorname{Vdm}(Y)|^2
       \prod_{j=1}^k e^{-2\pi\lambda' m|Y_j|}\,dY_j
   \ \le\ k^2\left(\log\frac{k}{4\lambda' m}-\frac32\right)+O(m\log m).
\tag{A16}
$$

Indeed dominate the weight by $1/\cosh(2\pi\lambda'mY)$. For $dx/\cosh(\pi x)$ the coefficients of
$(1+z^2)^{-1/2}\exp(2x\arctan z)$ are orthonormal, since integrating a product with variables $z,w$ gives $(1-zw)^{-1}$ by $\int e^{2u x}\,dx/\cosh(\pi x)=1/\cos u$ for small real $u$, the beta integral. The leading coefficients are $2^j/j!$. Thus after rescaling, expansion of the determinant in monic orthogonal polynomials gives the upper bound

$$
k!(2\lambda'm)^{-k}\prod_{j=0}^{k-1}\frac{(j!)^2}{(4\lambda'm)^{2j}} .
$$

Stirling's formula proves (A16).

For $\alpha=1$ we have $l=k$. Combining these estimates and letting $\lambda'\uparrow1$ gives $-m^2Q(l/m)+o(m^2)$ for the log minor, with (A2). For $\alpha<1$, write $a=\log(4/M)$ and $b=\log(4/V)$. The negative log minor is bounded below, up to $o(m^2)$ after $\lambda'\uparrow\lambda$, by

$$
\frac{(u+k)^2+(v+k)^2}{2}a
 +\frac{u^2+v^2}{2}b+k(u+v)\log(1/V)
 +k^2\left(\frac32+\log\frac{2\lambda m}{\alpha k}\right).
$$

Since $a+b=4G>0$ the lower bound is weakest at $u=v=(l-k)/2$. Substitution gives $Gl^2+Hlk+(P-\log(k/m))k^2$. The hypotheses of (A3) ensure the minimum over $(l-2hm-O(1))_+\le k\le l$ occurs at the lower end. Indeed $k/m\le\beta$ by the number of triple-pole indices, so differentiation gives $Hl+k(2P-2\log(k/m)-1)\ge0$. This proves the claimed bound with (A3). All errors are uniform in the size and row and column selections, by first fixing $\lambda'$ and then letting it tend to its endpoint.

To use (A5) at infinity, the coefficient of degree $j$ of $X^n f(1/X)$ contains minors of $C$ of size $n-j$. After the block changes of §6 and removing the rank-one term, a residual minor uses at least $(n-j-2A_0-1)_+$ indices. The other blocks have polynomially bounded entries. Thus we can take $Q_\infty(j)=m^2 Q((n-j-2A_0-1)_+/m)$ up to $o(m^2)$ in (A5). A bounded change in the index, including rounding at the ends, costs $o(m^2)$ uniformly. The slack in (A5) may everywhere be $o(m^2)$ instead of $O(m\log m)$ with the conclusion of (A6) changed to an $o(m^3)$ error.

Finally the four finite widths sum to at most $2A_0$, and the infinite width is at most $n-2A_0-1$. Therefore §2 applies. Summing the finite contributions of §5 and the infinite one proves (A4).

## 8. Numerical certification

The standard-library file [check_arch.py](../../computations/CP-IR45/check_arch.py) evaluates (A1) using $N=6$ and the following integer weights in order.

| $(\alpha,\beta)$ | $w_3$ | $w_2$ |
|---|---|---|
| $(1,3/4)$ | $(10000,1923,-100,603,-110,-315)$ | $(10000,-7011,3533,-893,-272,213)$ |
| $(3/4,1/2)$ | $(10000,2698,-152,443,262,-432)$ | $(10000,-2456,-2159,1748,364,-912)$ |

Partition $[l,r]$ into $n_*=8192$ equal cells, and replace $g$ on each cell by its midpoint value rounded down to within $10^{-8}$. Integer square roots suffice by $\sin(j\theta)=\sin(\theta)U_{j-1}(\cos\theta)$ with the Chebyshev polynomials of the second kind. For this step function the minimum integral over subsets of measure $kL/n_*$ is the sum of the $k$ smallest values times $L/n_*$. To obtain a lower bound for $P_w(kL/n_*)$, subtract

$$
\frac{22L}{7n_*}\sum_{j=1}^N j|w_j|.
$$

Indeed, the angle $\theta=\arccos(1-2x/J)$ increases by at most $\pi<22/7$ over the whole interval. The sum of the cell oscillations is therefore at most $(22/7)\sum j|w_j|$ by the mean value theorem. The rounding is downward. Taking squared positive parts on the left endpoints of the cells in $y$ bounds the integral from below by monotonicity.

The infinite contribution is evaluated using $\pi>3.14$ in $\lambda$ and rational lower bounds for the logarithms from the $\operatorname{arctanh}$ series after extracting powers of two. The resulting certified lower bounds are

| $(\alpha,\beta)$ | $\mathcal F_3$ | $\mathcal F_2$ | $2\int Q$ | total |
|---|---|---|---|---|
| $(1,3/4)$ | $0.385335$ | $0.016825$ | $1.110696$ | $1.512858$ |
| $(3/4,1/2)$ | $0.119185$ | $0.027062$ | $0.326843$ | $0.473091$ |

Each column is rounded down independently. The same file checks the local determinant identity of §3 by weighted homogeneity and interpolation and tests the Schur elimination of §6 on small blocks.

[Verification and dependency record](../../checkpoints/CP-IR45-archimedean-discriminant.md)
