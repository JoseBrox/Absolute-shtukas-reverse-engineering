# IR37 — The first two digits at weight four

**BN-06.** We study the unsmoothed order in [IR26](28-prime-order-statistic.md). We retain only $k=4$. The inputs on actual cyclotomic orders are [CB62b](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md) and its cited integral Coleman isomorphism. The argument uses the two-endpoint interval of [Bachmann](https://arxiv.org/html/2612.09531v1), following [Matsusaka](https://arxiv.org/abs/2611.36287v1), the isolated-pole correction of [IR29](31-overlapping-poles.md) and the difference determinant of [IR33](35-many-primitive-weights.md). The principal additions are a matrix pencil that leaves the cubic moment free, a nonzero discriminant with controlled height and a rank estimate modulo $p^2$ using an exact restriction identity for the interval measure.

**Theorem.** For the unsmoothed intrinsic order,

$$
\liminf_{X\to\infty}
 \frac{\#\{5<p\le X:j^0_{p,4}\le1\}}{\pi(X)}
 \ \ge\ \frac{2\eta}{33\cdot17}>\frac1{600},
 \qquad \eta=\frac{342907}{725760}.
\tag{1}
$$

This allows infinite orders at the other primes. The estimate does not by itself give infinitely many primes with $B_{p-5}\not\equiv0\bmod p$. We obtain a more precise weighted alternative between the first and second digits in §7. The [exact finite checks](../../computations/CP-IR37/check_weight4.py) include the counting constants and the local rank bounds.

## 1. The rational pencil

Let $m$ tend to infinity through multiples of four and put

$$
s_a=2+\mathbf1_{a\le3m/4},\qquad
 D=\sum_{a=1}^m s_a=d m,\qquad d=11/4.
$$

For each $1\le a\le m$, $1\le r\le s_a$ define

$$
E_{a,r}(t)=(t+a)^{-r}+(-1)^r(t-a)^{-r},\qquad
 O_{a,r}(t)=(t+a)^{-r}-(-1)^r(t-a)^{-r}.
$$

Each entry uses $F=E_{a,r}O_{b,l}$. By oddness and decay it has the partial fraction expansion

$$
F=\sum_{u,i}c_{u,i}O_{u,i},\qquad C_i(F)=\sum_u c_{u,i}.
$$

Here $u\in\{a,b\}$, $1\le i\le6$, and the $c_{u,i}$ are its principal coefficients at $-u$. At $+u$ the coefficients are $(-1)^{i+1}c_{u,i}$. Since $F=O(t^{-3})$ at infinity, $C_1(F)=0$.

Use the jumps $h_{1/4}=1$, $h_{1/3}=-1$ and let $x$ range over these two endpoints. Define

$$
A(F)=-\sum_{u,i}c_{u,i}\sum_x h_x
       \sum_{j\in\mathbb Z,\ |j-x|<u}|j-x|^{-i},
 \qquad C(F)=C_3(F).
\tag{2}
$$

Write $A,C$ for the resulting $D\times D$ matrices and $M(T)=A+TC$. In particular the coefficient of the cubic moment is kept as a free parameter. We will apply the product formula to the discriminant of a polynomial of degree $D-O(1)$ obtained from this pencil.

## 2. A squarefree determinant of degree $D-9$

We first show that $M(T)$ has nullity at most eight for every complex $T$, including $M(\infty)=C$.

For integers $a>0$ put

$$
G_a(t)=\sum_x h_x\sum_{j=0}^{a-1}
 \left(\frac1{t-j-x}+\frac1{t-j-1+x}\right),\qquad
 G_{-a}(t)=G_a(-t),\qquad G_0=0.
$$

The Taylor coefficient of $(t-a)^{i-1}$ at $a>0$ is
$(-1)^{i-1}\sum_x h_x\sum_{|j-x|<a}|j-x|^{-i}$. For finite $T$ take germs $L_a(t)=G_a(t)-T(t-a)^2$, and at infinity take $L_a(t)=-(t-a)^2$. Thus each matrix entry is the negative sum of the residues of $L_u(t)F(t)\,dt$ over $t=u$, $1\le u\le m$. We have for all integers $a$

$$
L_{a+1}(t+1)-L_a(t)=R(t),\qquad
 R(t)=\sum_x h_x\left(\frac1{t+x}+\frac1{t+1-x}\right)
\tag{3}
$$

at finite $T$, and $R=0$ at infinity. For negative $a$ the formula follows by reflection and $R(-t-1)=-R(t)$.

Set $P(z)=\prod_{a=1}^m(z-a^2)^{s_a}$. The row and column function spaces consist respectively of $U(t^2)/P(t^2)$ and $tV(t^2)/P(t^2)$, with degrees of $U,V$ below $D$. This follows from parity, decay and independence of their principal parts. Every column null vector gives a polynomial $V$ and a polynomial $W$ of degree less than $D$ such that

$$
V(t^2)L_a(t)=W(t^2)+O((t-a)^{2s_{|a|}})
                          \qquad(1\le|a|\le m).
\tag{4}
$$

Indeed first interpolate $V(t^2)L_a(t)$ at the positive centers to these orders using a polynomial $W(z)$ of degree less than $2D$ in $z=t^2$. The Chinese remainder theorem applies since $2a\ne0$, and the negative centers follow by reflection. The null-vector equations say that the sum of the finite residues of $U(z)W(z)\,dz/P(z)^2$ is zero for all $\deg U<D$, by $dz=2t\,dt$. If $\deg W\ge D$, take $U=z^{2D-1-\deg W}$ to contradict the residue at infinity. This also shows that $W$ depends linearly on $V$ in the kernel.

If the nullity exceeded eight, we could impose four extra leading zero coefficients on each of $V,W$, obtaining $V\ne0$ and $\deg V,\deg W\le D-5$. Consider

$$
V(t^2)W((t+1)^2)-W(t^2)V((t+1)^2)
            -R(t)V(t^2)V((t+1)^2).
$$

Clearing the four simple poles gives a polynomial of degree at most $4D-16$. By (3) and (4) it vanishes at every consecutive pair of centers $a,a+1$ of the same sign, at $t=a$ to order at least $2\min(s_{|a|},s_{|a+1|})$. These orders sum to $4(D-3)$, so the polynomial vanishes identically. Hence $H(t)=W(t^2)/V(t^2)$ satisfies $H(t+1)-H(t)=R(t)$. At finite $T$ this is impossible, since each pole of $R$ lies in its own orbit modulo integer translation, with nonzero residue, whereas residues of a rational difference sum to zero in each orbit. At infinity $H$ is a periodic rational function, hence constant. Then (4) requires at least $2s_a-2$ zeros with multiplicity of $V(z)$ at each $a^2$, a total of $2D-2m>D-1$. This proves the claimed nullity bound.

Write $n=D-9$. There exist integer matrices $U_0,V_0$ of size $D\times n$ with entries between $0$ and $4n^2$ such that

$$
f(T)=\det(U_0^t M(T)V_0)
\tag{5}
$$

has degree $n$ and nonzero discriminant. Here is a justification of genericity and size. Homogenize $M$ in two variables. First choose $V_0$ over $\mathbb C$ with algebraically independent entries over $\mathbb Q$. At every projective parameter the matrix $M V_0$ has rank $n$. Otherwise $M V_0 v=0$ for some nonzero projective vector $v$ of length $n$. The parameter and $v$ use at most $n$ independent scalars, and the equation imposes at least $D-8=n+1$ independent linear conditions on the entries of $V_0$ over that field. This contradicts algebraic independence. Next choose the first $n-1$ columns of $U_0$ algebraically independent over the preceding field of coefficients. Their transpose times $M V_0$ has rank $n-1$ at every parameter by the same argument with a left vector of length $n-1$, giving $n$ conditions and at most $n-1$ independent scalars.

Varying the last column now gives a linear system of homogeneous forms of degree $n$ with no common projective zero. Choose one nonzero form and a second avoiding its finitely many roots. Their ratio is a nonconstant rational map, with only finitely many critical values in characteristic zero. A general linear combination therefore has simple roots and avoids infinity. Consequently the leading coefficient times the discriminant is a nonzero polynomial in the matrix entries of total degree at most $2n(2n-1)$. By successive univariate interpolation the grid $\{0,\ldots,4n^2\}$ in each variable contains a nonzero choice. Fix it.

Write $\Delta=\operatorname{disc} f\in\mathbb Q^\times$. The partial fraction coefficients in (2) are bounded in absolute value by an absolute constant using unit minimum pole spacing and bounded orders. Endpoint sums cost $O(\log(2m))$. Expanding (5), and then its discriminant, gives

$$
\log|\Delta|\le O(m^2\log m).
\tag{6}
$$

For instance the coefficients of $f$ have logarithmic height at the real place at most $O(m\log m)$, and one may use the integer discriminant polynomial of degree $2n-2$. Its coefficient norm is at most $\exp(O(n\log n))$ by the Sylvester determinant of $f,f'$ with the leading coefficient removed as a formal factor.

## 3. Two digits of the interval identity

Off endpoints take

$$
v(y)=\lfloor4y\rfloor-\lfloor3y\rfloor-\lfloor2y\rfloor,\qquad 0\le y<1.
$$

On the first half this is the indicator of $(1/4,1/3)$. Extend it by odd reflection and put $v(0)=0$. For $p>5$, the assignment
$\lambda(a+p^e\mathbb Z_p)=v(a/p^e)$ for $0\le a<p^e$ defines a bounded odd $\mathbb Z_p$-valued measure. Indeed

$$
\sum_{b=0}^{p-1}\left\lfloor\frac{c(a+bQ)}{pQ}\right\rfloor
  =\lfloor ca/Q\rfloor+(c-1)(p-1)/2
$$

for $Q=p^e$, $p\nmid c$, by permuting $cb\bmod p$, and the constants cancel. Write

$$
M_i=\int_{\mathbb Z_p^\times} t^{-i}\,d\lambda(t).
$$

In particular

$$
M_i=(3^i+2^i-4^i-1)G_{p,i-1},\qquad
 v_p(G_{p,i-1})=j^0_{p,i-1},\qquad i=3,5.
\tag{7}
$$

To verify this, for an even integer $w\ge2$ the full level sum for a single floor is

$$
\sum_{a=0}^{Q-1}\lfloor ca/Q\rfloor a^{w-1}
 =\frac{(c-1)B_w(Q)-\sum_{j=1}^{c-1}B_w(\lceil jQ/c\rceil)}w.
$$

As $e\to\infty$ it tends $p$-adically to $(c-c^{1-w})B_w/w$ by permutation of $jQ\bmod c$, reflection and Bernoulli multiplication. Combining the three floors and removing multiples of $p$ gives the unit moment of degree $w-1$ as

$$
(3^{1-w}+2^{1-w}-4^{1-w}-1)(1-p^{w-1})B_w/w .
$$

Let $w=(p-1)p^e-(i-1)$. On units the powers converge uniformly. By CB62b, for a primitive root $a$ modulo $p$ the scalar $G_{p,k}$ is $\int t^{-k}\,d\mu_a/(a^{-k}-1)$, where $\int t^w\,d\mu_a=(a^w-1)(1-p^{w-1})B_w/w$ for even positive $w$. The denominator $a^{-k}-1$ is a unit for $k=2,4$ here. This proves (7). In particular $M_5=-750G_{p,4}$.

We need the following congruence for **all** $F$ whose centers are $<p/2$, for $p>7$. It is a congruence modulo $p^2\mathbb Z_p$ between rational or $p$-adic values that may individually have denominators:

$$
A(F)+M_3 C_3(F)+M_5 C_5(F)
 \ \equiv\ \sum_{1\le c<p/2}\sum_{x<c/p} h_x F(c-px)\pmod {p^2}.
\tag{8}
$$

For the proof put $\widetilde F$ equal to the function obtained by setting each signed principal term $(t-u)^{-i}$ to zero on $t\equiv u\bmod p$ and leaving it unchanged elsewhere. On a pole class this is the regular part of the Laurent expansion since the signed centers are distinct modulo $p$. First, shift the partial fractions in $\int \widetilde F\,d\lambda/2$. For $O_{u,i}$ this half integral is the integral of $(t+u)^{-i}$ cut off where $p\mid t+u$, by oddness of the measure. At level $Q=p^e$, shifting by $u$ gives the unshifted unit moment and, at each full-period jump $y=x$ or $1-x$, the correction

$$
-h_x\sum_{yQ<j<yQ+u,\ p\nmid j}j^{-i}.
$$

There is no wrap contribution for $Q$ large. Replacing $j$ by $j-yQ$ modulo $Q$ and pairing the two reflected jumps gives the distances in (2), after folding the fractional parts $\{Qy\}$ into $(0,1/2)$. This uses the preservation of the two jumps up to reflection by $Q$. The omitted nonunits among the distances are precisely $p x<u$ for $x=1/4,1/3$, with the corresponding jumps. Indeed dividing any such distance by $p$ preserves the denominator and leaves a number in $(0,1/2)$. The coefficients $c_{u,i}$ are integral at $p$ here. Thus on passing to the limit, the difference between $A(F)+M_3 C_3(F)+M_5 C_5(F)$ and $\frac12\int\widetilde F\,d\lambda$ is

$$
-\sum_{u,i}c_{u,i}\sum_{x<u/p}h_x(px)^{-i}.
\tag{9}
$$

The even unit moments vanish and the simple-pole term cancels.

For $0<c<p/2$ the measure on $c+p\mathbb Z_p$, pulled back by $z\mapsto c+pz$, is exactly

$$
\lambda + \sum_{x<c/p} h_x\delta_{-x}.
\tag{10}
$$

Indeed on the grid $j/P$ with $P=p^e$, the argument in the weight is shifted by $c/(pP)$. A full-period jump $y$ is crossed exactly when $j=\lfloor Py\rfloor$ and $\{Py\}<c/p$. These fractional parts in the first half are again $x$ with their original jumps and $j\equiv-x\bmod P$ in $\mathbb Z_p$. For $c=0$ the pulled-back measure is $\lambda$, and negative $c$ follow by oddness.

Applying (10) with signed representatives $|c|<p/2$ leaves the common term

$$
\frac12\sum_{|c|<p/2}\int\widetilde F(c+pz)\,d\lambda(z)
$$

and the right side of (8) with $\widetilde F$ in place of $F$. The common term vanishes modulo $p^2$. Constants integrate to zero, and for each principal term the sum of the regular linear coefficients is a multiple of $\sum_{u\in\mathbb F_p^\times}u^{-i-1}=0\bmod p$ since $i+1\le7<p-1$. All higher Taylor terms already have two powers of $p$. Finally (9) exactly restores the deleted principal parts at $c=u$, since $(-1)^{i+1}c_{u,i}(-px)^{-i}=-c_{u,i}(px)^{-i}$. This proves (8).

## 4. Two bounds on all coefficients at every prime

For each prime $p>2\sqrt m$ write $t=p/m$. We use the following real functions on $0\le t\le33$:

$$
b=3/4,\qquad v=\min(1,(t-1)_+),\qquad v_b=\min(v,b),\qquad c=21/2,
$$

$$
\begin{aligned}
 U(t)={}&c-6v-6v_b+
 4(v-t/4)_++2(v-t/3)_+\\
 &\qquad+2(v_b-t/4)_++2(v_b-t/3)_+,\\
 V(t)={}&c-2\min(v_b,t/4).
 \end{aligned}
\tag{11}
$$

Here $v$ denotes the length of the initial interval of isolated centers, measured in units of $m$. Let $f_j$ be the coefficient of $Z^j$ in $f(T_0+Z)$ for any $T_0\in\mathbb Z_p$. Then

$$
v_p(f_j)\ge\max\{-mU(t),\ 3j-mV(t)\}-O(1).
\tag{12}
$$

The error throughout is absolute. By expansion in minors of the two fixed integer projections it suffices to prove such bounds for every $n$-rowed minor of $M$.

Every signed pole difference and numerator of a distance in (2) is bounded in absolute value by $4m$, so positive valuations are at most one. The expansion at distinct poles uses $r+l-i$ pole-difference factors in the denominator of $c_{u,i}$. At a coincident pole the leading order $r+l$ term uses none. Scaling both row and column of index $(a,r)$ by $p^r$ therefore makes $A$ integral and $C$ divisible by $p^3$. The full scaling cost is $\sum_a s_a(s_a+1)=cm$. At an isolated center $a<p-m$ with $a<p/4$, all signed differences to the other poles and all its own distances are units. At each such center with $s_a=3$ we may scale the order-three row and column by $p^2$ instead of $p^3$. Indeed any other center with a nonunit distance still has its own full scaling, while $C$ is integral at an entry involving a reduced index and the combined scaling there has at least three powers of $p$. This saves $2m\min(v_b,t/4)+O(1)$. It gives the second bound of (12), also after translating by $T_0$.

For the first bound of (12), leave all isolated centers unscaled and retain the original scalings on the others. Let $J$ be the initial interval of isolated centers, $D_J=\sum_{a\in J}s_a$, and $P$ this diagonal scaling. Put $t_a=\#\{x:x<a/p\}$ and $T_* =\sum_{a\in J}t_a$. For $p\le m$ take $J$ empty. Write

$$
H(T)=P M(T)P-\sum_{a\in J}\sum_{x<a/p}
      (-h_x)P E(-a+px)O(-a+px)^t P ,
\tag{13}
$$

where $E,O$ denote columns of all basis values. The coefficients of $H$ are integral. Indeed, at each isolated center the distances of positive valuation are precisely $px<a$. The corresponding principal parts of $F$ at $-a$, evaluated at the indicated points, differ from its whole value at $-a+px$ by an integral regular part since the other signed poles differ by units. This also holds if the pole is absent. The other centers are fully scaled, and $P C P$ is integral since at any entry involving an isolated center all signed cross differences are units.

In a determinant expansion by minors the $t_a$ outer products at each isolated center can incur a total cost of at most
$2\sum_{j=1}^{t_a}(s_a-j+1)$. Indeed each is used at most once, the negative row valuations are supported at $a$ with lower bounds $-r$, and the evaluation minor uses each row at most once. The same applies to the column side. Here $t_a\le2\le s_a$. Thus the full cost is at most

$$
\sum_{a\notin J}s_a(s_a+1)+
      2\sum_{a\in J}\sum_{j=1}^{t_a}(s_a-j+1)
             =mU(t)+O(1).
$$

This proves (12), since $|J|=mv+O(1)$ and the two isolated layers occur at $a>p/4$ and $a>p/3$.

## 5. Additional translated bounds when $j^0_{p,4}\ge2$

Call $p$ bad if $j^0_{p,4}\ge2$, allowing infinity. Define

$$
\begin{aligned}
 I(t)&=2v+v_b,\qquad T(t)=(v-t/4)_++(v-t/3)_+,\\
 B(t)&=\begin{cases}
           1-t/2,&0\le t<2,\\
           t/12-(\min(1,t/3)-t/4)_+,&2\le t\le33,
          \end{cases}\\
 R_1(t)&=(I(t)-T(t)-B(t))_+,\\
 R_2(t)&=\begin{cases}
               0,&t<2,\\
               (d-5t/12)_+,&t\ge2.
              \end{cases}
\end{aligned}
\tag{14}
$$

At a bad prime $p>2\sqrt m$ take $T_0=M_3$. Besides (12) one has

$$
v_p(f_j)\ge -mU(t)+(mR_1(t)-j)_++(mR_2(t)-j)_+-O(1).
\tag{15}
$$

The first gain in (15) also holds when $j^0_{p,4}=1$.

First let $p>2m$. In (8) all centers qualify. The $M_5$ term vanishes modulo $p^2$ by (7). Since $F$ is odd, the subtracted outer products of (13) exactly remove the evaluations with $c\le m$. Thus $H(T_0)$ modulo $p^2$ factors through at most

$$
5p/12-T_*+O(1)
$$

generators. Indeed each evaluation at $c>m$ has integral factors, and the full count of pairs $(c,x)$ is $(1/2-1/4+1/2-1/3)p+O(1)$. Modulo $p$, the two evaluations for a given $c$ combine, and only $c>m$ with $p/4<c<p/3$ contribute. Their count is $mB(t)+O(1)$.

For $m<p<2m$ only the rank modulo $p$ is needed. On the isolated square block (8) still applies since all its centers are less than $p/2$. Again subtracting (13) leaves evaluations only at $c>\max J$ when $J$ is nonempty. On the isolated rows, a column indexed by a nonisolated $b,l$ is modulo $p$ a scalar multiple of the column $E(-b)$ restricted to those rows. Indeed every signed difference between the two centers is a unit. The isolated principal terms after their evaluation subtraction are integral even before the additional column factor $p^l$, and hence vanish modulo $p$ afterwards. At $-b$ only the order $l$ coefficient can survive this scaling since the singular distances have valuation one. It is $E_{a,r}(-b)$. The $T_0C$ term vanishes on this mixed block after scaling. As $p-m\le b\le m$ and $E(-b)=E(b)$, there are at most $(2m-p+1)/2$ evaluation columns up to reflection. They include every remaining evaluation in the isolated block. Thus the rank modulo $p$ is at most $D-D_J+mB(t)+O(1)$, valid also for $p>2m$ by the previous paragraph. When $p\le m$ both $R_i$ vanish.

For clarity, expand an $n$-rowed minor using at most $T_*$ of the subtracted outer products, followed by extracting coefficient $j$ from the remaining minor of $H(T_0+Z)$. This leaves minors of $H(T_0)$ of size at least $n-T_*-j$, with integral coefficients apart from the valuation costs already included in $mU(t)+O(1)$. A matrix of rank at most $r_1$ modulo $p$ that factors through $r_2$ generators modulo $p^2$ has every $l$-rowed minor divisible by at least $(l-r_1)_++(l-r_2)_+$ powers of $p$. This follows from Smith exponents, since the image modulo $p^2$ needs one generator per exponent below two, and a submodule of an $r_2$-generated finite $\mathbb Z_p$-module has at most $r_2$ generators. Applying this bound and using $n=D-9$, $D_J=mI(t)+O(1)$ and $T_*=mT(t)+O(1)$ gives (15). The first rank bound used only $p\mid M_5$.

## 6. Passing to the discriminant

If a squarefree polynomial $g$ of degree $n$ has coefficient valuations bounded below by a convex function $\phi(j)$, then

$$
v_p(\operatorname{disc}g)\ge
                           2\sum_{j=1}^{n-1}\phi(j).
\tag{16}
$$

Indeed write $g=a_n\prod_{i=1}^n(Z-\alpha_i)$ with $v_p(\alpha_i)$ in increasing order. The lower Newton polygon at abscissa $n-j$ is $v_p(a_n)+\sum_{i=1}^j v_p(\alpha_i)$. This follows by the elementary symmetric sums with equality at the ends of each group of equal root valuations. A possible simple zero root only affects the final infinite valuation. The polygon dominates $\phi$ by convexity. Now use $v_p(\alpha_i-\alpha_l)\ge v_p(\alpha_i)$ for $i<l$ in the root formula for the discriminant and sum. Translation preserves the discriminant.

Put

$$
W(t)=(3d-V(t)+U(t))_+ .
$$

On $[0,33]$ one has $0\le R_2\le R_1\le d$ and $3R_1\le V-U$. The breakpoints below give a direct check. Thus the extra positive parts of (15) and the improvement $3j-mV(t)+mU(t)$ in (12), when positive, occupy disjoint interiors in $j$. Their maximum together with the constant bound is convex, and summation in (16) gives

$$
v_p(\Delta)\ge m^2\bigg(-2dU(t)+\frac{W(t)^2}{3}
       +\mathbf1_{j^0_{p,4}\ge1} R_1(t)^2
       +\mathbf1_{j^0_{p,4}\ge2} R_2(t)^2\bigg)-O(m)
\tag{17}
$$

uniformly for $2\sqrt m<p\le33m$. The three squared terms are twice the areas of the corresponding triangles in the scaled coefficient index $j/m$. The bounded errors per index and $n=D-9$ only cost $O(m)$.

All $p>33m$ contribute nonnegative valuations since the entries of the pencil are integral there. For $p\le2\sqrt m$, every entry of $A,C$ has valuation at least $-6\lfloor\log_p(4m)\rfloor$ by the pole differences and the distances in (2). The projections are integral. The discriminant polynomial is integral of degree $2n-2$ in the coefficients of $f$, so these primes cost at most $O(m^{5/2}\log m)=o(m^3)$ in weighted negative valuation.

## 7. Exact surplus and prime counting

The continuous functions $U,W,R_1$ are piecewise affine. The following table gives their values at a common subdivision, together with the nonnegative separation in (17). For $R_2$ use zero before 2, the line $d-5t/12$ on $[2,33/5]$, and zero thereafter.

| $t$ | $U$ | $W$ | $R_1$ | $V-U-3R_1$ |
|---|---|---|---|---|
| $0$ | $21/2$ | $33/4$ | $0$ | $0$ |
| $1$ | $21/2$ | $33/4$ | $0$ | $0$ |
| $8/7$ | $123/14$ | $191/28$ | $0$ | $10/7$ |
| $4/3$ | $13/2$ | $59/12$ | $2/3$ | $4/3$ |
| $3/2$ | $21/4$ | $15/4$ | $9/8$ | $9/8$ |
| $7/4$ | $97/24$ | $8/3$ | $79/48$ | $31/48$ |
| $2$ | $10/3$ | $25/12$ | $23/12$ | $5/12$ |
| $9/4$ | $21/8$ | $3/2$ | $33/16$ | $9/16$ |
| $3$ | $1$ | $1/4$ | $5/2$ | $1/2$ |
| $13/4$ | $3/4$ | $0$ | $119/48$ | $13/16$ |
| $4$ | $0$ | $0$ | $29/12$ | $7/4$ |
| $33/5$ | $0$ | $0$ | $11/5$ | $12/5$ |
| $33$ | $0$ | $0$ | $0$ | $9$ |

In particular the integrals on $[0,33]$ are

$$
\int U=19,\quad \int W^2/3=\frac{158057}{5184},\quad
 \int R_1^2=\frac{3331249}{48384},\quad
 \int R_2^2=\frac{12167}{2160}.
$$

For a line with endpoint values $a,b$ the average of its square is $(a^2+ab+b^2)/3$. This gives

$$
\int_0^{33}(-2dU+W^2/3+R_1^2+R_2^2)\,dt
                 =\eta=\frac{342907}{725760}>0.
$$

Summing (17) by the prime number theorem, and using (6) and the product formula, proves the weighted estimate

$$
\sum_{5<p\le33m}
    \left(\mathbf1_{j^0_{p,4}=0} R_1(p/m)^2+
          \mathbf1_{j^0_{p,4}\le1} R_2(p/m)^2\right)\log p
                      \ge (\eta-o(1))m .
\tag{18}
$$

One has $R_1^2+R_2^2\le17/2$ by convexity on the indicated pieces, with the maximum at $t=3$. This gives (1) by taking $m=4\lfloor X/132\rfloor$, using $\log p\le\log X$ and the prime number theorem.

The distinction in (18) matters. If primes with $j^0_{p,4}=0$ had density zero, the primes with $j^0_{p,4}=1$ in the fixed relative interval $[2m,33m/5]$ would alone have log mass at least $(144\eta/529-o(1))m$ by the maximum of $R_2^2$. Neither an assertion on all primes at this weight nor the required high-order tails in IR26 is obtained.
