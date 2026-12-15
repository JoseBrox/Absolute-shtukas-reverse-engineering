# CP101-G. Multiplicity and the size of Witt interpolation grids

15 December 2026 · Main/D · [CP-101](../../checkpoints/CP-101-witt-grids-and-seven-flags.md) · [Application to simultaneous ranks](arithmetic-ranks-on-witt-grids.md)

## Target and provenance

We study the polynomial interpolation assertion of Alpöge, Anonymous and Claude, [project-11 M18430, `w158538`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M18430.lean#L19-L34) and [M65210, `w600693`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M65210.lean#L12-L23). We count **values per coordinate**, so a grid with maximum index $B$ has side $L=B+1$. The number of grid points in dimension $d$ is $L^d$.

The interpolation problem, the Witt Hasse operators and the use of elimination come from the release. In particular [M81580](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M81580.lean#L38-L125) already uses factor splitting, differentiation and elimination for the recursive bound of M35199, then the pullback of Hasse coefficients. Here we give a direct moment estimate with a padded resultant, a tensor argument and a matching lower exponent. One further upper bound explicitly uses the released one-parameter theorem. [CP096](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md) records the source limitations. No claim of priority.

Work over an algebraically closed field of characteristic $p$. Give the variables of a length-$n$ Witt vector raw weights $1,p,\ldots,p^{n-1}$, and divide by $p^{n-1}$ for normalized weights. Degree means largest weight. Order at $a$ means least weight after the actual Witt substitution $x\mapsto a+x$, with order infinity for zero. Selected order gives unselected labels weight zero. These are [M36453](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M36453.lean). Orders and degrees add under products of nonzero polynomials by the domain property. Translation preserves degree and the highest weight part since the Witt sums are homogeneous in the two inputs together. This homogeneity and the corresponding bihomogeneity for multiplication follow by induction in the integral ghost equations.

For integers $d,n,M\ge1$ let $L_{\min}$ be the least side working in `w158538` for these parameters for **every** prime $p\ge L$. Explicitly, let $\Xi$ be any list of integral polynomials in $d$ parameters of degrees at most $e_0$. Label depths are at most $n$. Suppose a digit polynomial of normalized degree at most $N$ has selected order $>\theta'+\theta$ at every $\Xi(g)$ for $g\in\{0,\ldots,L-1\}^d$, with $\theta>0$ and $e_0N\le M\theta$. It must have selected order $>\theta'$ at every $\Xi(z)$ for integer $z$. The inputs are cast into the Witt ring. Depth-zero labels have no coordinates.

**Results.** In all dimensions,
$$
 M^n\le L_{\min}\le (M+1)^{2^{n-1}} .
$$
At depth one $L_{\min}=M$. At depth two,
$$
                M^2\le L_{\min}\le M^2+M.                         \tag{1}
$$
In fact $M^2+1$ suffices for $p\ge M^3-M^2+M$. For $M=1$ the answer is one at every depth. With the released one-parameter input we further obtain
$$
 L_{\min}\le 1+(n-1)!(2nM+1)^n .                                  \tag{2}
$$
Thus the order of growth in $M$ is $M^n$ at each fixed depth, with constants uniform in $d$. Equation (2) drops $d$ from inside the power in the explicit `w892680` bound of M18430. The implementation in [M96034](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M96034.lean#L184-L205) takes the minimum with a separate recursive estimate. The new estimates can likewise be used in a minimum. This is a grid estimate only. No global Diophantine constant has been recomputed.

## 1. Direct one-parameter estimate

For a nonzero polynomial $F$ of raw degree $D$ on $W_n$ let $a_i$ be its raw orders at any $L\le p$ points with distinct bottom coordinates. Put $h_n=2^{n-1}$ and $C_n=1+\sum_{j=2}^n L^{1/h_j}/p^{j-1}$. Then
$$
           \|(a_i)\|_{h_n}\le C_n D, \qquad
           C_n\le 1+\sqrt L/(p-1).                                \tag{3}
$$
The norm uses the sum, without division by $L$. At depth one this is the univariate root bound. By factorization over the algebraic closure and the triangle inequality for norms it suffices to prove the induction for an irreducible $F$. If it does not involve the last digit, use the preceding depth, since the norm decreases with increasing exponent.

Write $P=p^{n-1}$, $Y=x_{n-1}$, $m=\deg_Y F>0$, and $b$ for its leading coefficient. Use the invariant derivation $\partial$ given by taking the coefficient of $t$ in $F(x+_W(t,0,\ldots,0))$. It commutes with translation, has weight $-1$ and lowers order by at most one. Moreover $\partial F\ne0$. Here are details of this last point. Over the integers the invariant derivation sends the first ghost to 1 and all higher ghosts to zero. Its value on the $j$-th coordinate at the origin after $p^j$ iterations is $(p^j)!c_j$, where $c_0=1$ and
$$
 c_j=-p^{-j}\sum_{l<j}p^l c_l^{p^{j-l}} .
$$
Indeed, in rational ghost coordinates the integral curve through zero has ghost tuple $(t,0,\ldots)$ and coordinates $c_j t^{p^j}$. With $s_j=(p^j-1)/(p-1)$ one has $v_p(c_j)=-s_j$. The valuation of term $l$ after division by $p^j$ is $-s_j+s_{j-l}-(j-l)$, uniquely minimal at $l=j-1$. The factorial has valuation $s_j$ by counting multiples of prime powers. Thus in characteristic $p$, $\partial^{p^j}$ is a derivation by the binomial formula, zero on earlier digits and a nonzero constant on digit $j$. Together these derivations are triangular with invertible diagonal. A polynomial killed by $\partial$ has all ordinary partial derivatives zero, hence is a $p$-th power over this field. This excludes irreducible $F$.

### The padded determinant

Set $G=\partial F$ and take the Sylvester determinant $R$ in $Y$ with **both** degrees padded to $m$. The actual degree of $G$ is at most $m$ by triangularity. The determinant is nonzero. Over the coefficient fraction field $F,G$ are coprime by primitivity, irreducibility and the smaller raw degree of $G$. Padding multiplies the usual resultant by a power of $b$ up to sign. Equivalently a kernel relation $UF+VG=0$ with both multiplier degrees below $m$ forces $F\mid V$. By counting $Y$ exponents in each determinant term,
$$
 \deg R\le m(2D-1-mP),\qquad \deg b\le D-mP .                     \tag{4}
$$
These are raw degrees on $W_{n-1}$. Translation on $W_n$ translates the lower variables and replaces $Y$ by $Y$ plus a lower polynomial. This shear preserves the padded determinant by unit triangular basis changes on multipliers and outputs. The leading coefficient translates on the lower variables too.

At a point of raw order $a$ put $r=\operatorname{ord} R$ and $b'=\operatorname{ord} b$ at its lower truncation. After translation the coefficients of $Y^i$ in $F,G$ have lower orders at least $(a-iP)_+$ and $(a-1-iP)_+$ respectively, and $b'\ge(a-mP)_+$. For a determinant term the cost in column $k$ of the row shifted by $j$ is bounded below by
$$
          (a+jP-kP)_+ \quad\text{or}\quad (a-1+jP-kP)_+ .
$$
Sort the row offsets and the column weights in the same increasing order to minimize this lower bound. Swapping an inversion decreases the sum by convexity of the positive part. Zero entries can be ignored in this relaxed minimization. Thus
$$
 r\ge \sum_{j=0}^{m-1}\big[(a-1-jP)_++(a-(j+1)P)_+\big],
 \qquad a(a-1)\le Pr+b'(b'-1).                                    \tag{5}
$$
For the second assertion, extend the sum to infinity. At $a=tP+u$, $0\le u<P$, the full sum is $Pt^2+2tu-t+(u-1)_+$, at least $a(a-1)/P$. If $a\le mP$ there is no tail. Otherwise the truncated sum is $m(2a-1-mP)$ and the difference after multiplication by $P$ is exactly $(a-mP)(a-mP-1)$. This proves (5) with no smoothness assumption on the leading coefficient.

Write $h=h_{n-1}$, $C=C_{n-1}$, $X=\|a\|_{2h}$. Apply the $h$-norm to $a^2\le Pr+(b')^2+a$, use induction, (4), and $\|b'\|_{2h}\le\|b'\|_h$. This gives
$$
 X^2\le PCm(2D-1-mP)+C^2(D-mP)^2+L^{1/(2h)}X
      \le C^2D^2+L^{1/(2h)}X .
$$
Consequently $X\le CD+L^{1/(2h)}$. Since $D\ge P$, this proves (3). The final bound in (3) sums a geometric series.

### Depth two and the two centers

Here $\sum_i b'_i(b'_i-1)\le (D-mp)(D-mp-1)$ by the root bound. Summing (5) gives for an irreducible involving $Y$
$$
           \sum_i a_i(a_i-1)\le D(D-1).
$$
Indeed the $-mp$ term from (4) combines with $-(D-mp)$. With $x$ the mean order, $Lx(x-1)\le D(D-1)$. For $L>M^2$ we have $x\le D/M$ whenever $D/M\ge1$ and $(L-M^2)D\ge LM-M^2$. The new irreducibles have $D\ge p$, so the stated choices in (1) and just after (1) suffice. Irreducibles using only the bottom coordinate already have mean at most $D/L$. Add the individual mean bounds over all factors. At $L=2$ this gives mean at most
$$
                   \left(1/\sqrt 2+1/(2p)\right)D,                 \tag{6}
$$
since $x\le (1+\sqrt{1+2D(D-1)})/2\le 1/2+D/\sqrt2$. This works at the actual centers 0 and 1, with the full carry polynomial.

## 2. Passing to all parameters without increasing the side

For a fixed finite set $S$ of choices in one parameter write $v_S$ for the minimum of the translated orders there. Cut the one-parameter polynomial space at any finite degree containing all needed terms. Use a basis adapted simultaneously to the increasing degree filtration and the decreasing $v_S$ filtration. Such a basis exists by choosing complements in each intersection of the flags modulo the sum of its two preceding intersections, then inducting on the two indices. There are finitely many jumps.

For the product grid, the resulting tensor basis measures total degree by the **largest sum** on its support, and minimum grid order by the **smallest sum**. For degree this follows by the independence of initial forms at each grade. For grid order, map the space into the direct sum over $S$ of translated polynomial spaces. At each grade the first nonzero homogeneous lists of the adapted basis elements of that grade are independent by definition of the filtration. On tensoring, different tuples of grades occupy different multidegrees in the list of translations over $S^d$. Thus no cancellation removes the least total grade. This also proves the assertion for different finite sets in different parameters.

By Hölder and (3), $v_S(F)\le C_n L^{-1/h_n}\deg F$ for the one-parameter sets above. The basis argument gives the same estimate in any dimension for minimum total grid order. The mean estimates in depth two give corresponding upper bounds on minimum order with the same constants. In particular with $L=(M+1)^{h_n}$, $n\ge2$ and $p\ge L$, we have $M\sqrt L\le L-1$ and $C_n L^{-1/h_n}\le1/M$. The depth-one choice is immediate, as is $M=1$ by preservation of degree.

### Pullback and selected jets

Use a length-$n$ universal Witt tuple of parameters. For a label of depth $m>0$ evaluate $\Xi_l$ by Witt ring operations, apply $n-m$ Frobenius maps and truncate at $m$. In characteristic $p$ this raises each digit to $p^{n-m}$, fixing integer Witt constants. This construction converts normalized degree at most $N$ to at most $e_0N$. Moreover, after expanding about an integral parameter point the increment on any output digit has normalized order at least that digit's weight. Indeed $\Xi_l(t+h)-\Xi_l(t)$ is a sum of products containing at least one increment factor each. Bihomogeneity of multiplication and homogeneity of addition give the stated lower bound, including carries. The Frobenius power precisely compensates for the change of normalization. Consequently the selected order lower bound at an image point implies the same total order lower bound in the parameters.

To conclude `w158538`, take any coefficient of the Witt increment expansion of the input polynomial with selected weight $\le\theta'$. If $\theta'<0$ the assertion is automatic. This Hasse coefficient has degree at most $N$ and selected order $>\theta$ at each grid point by associativity and homogeneity of addition. Pull it back as above. Its degree is at most $M\theta$, so the minimum-order estimate forces the pullback to be the **zero polynomial**. Evaluation at every integral parameter tuple proves the claim. This proof includes unselected variables, since their Hasse exponents are unrestricted. For $e_0=0$ the image is constant and the claim is immediate.

### The sharper all-depth transfer with a released input

Here alone take [M85002 `w550384`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M85002.lean#L30-L40) at **one parameter**, identity polynomial, depth $n$ and full selection. We use the theorem as stated, without presupposing a zero-polynomial version. Write $v_{\mathbf Z}$ for minimum order over all integer Witt inputs. For $L$ in (2), a one-parameter polynomial of normalized degree $D$ satisfies
$$
                     v_S(F)\le v_{\mathbf Z}(F)+D/M.                \tag{7}
$$
Otherwise apply that theorem with $\theta'=v_{\mathbf Z}(F)$ and $\theta=D/M$ for $D>0$, contradicting the attained minimum. Constants are immediate.

For each tensor basis word, the minimum order over integer tuples adds over its factors. For a linear combination it is at least the minimum on the support. Hence (7) holds in every dimension by the same two-filtration argument. Apply it to each pulled-back Hasse coefficient in the preceding proof. Its minimum grid order exceeds $\theta$, so its minimum integer order is positive. This suffices for (2). One cannot infer polynomial identity from this argument alone. For instance $x_0^p-x_0$ vanishes at every integer input.

The tensor argument also shows that the least **uniform** grid side for every positive parameter dimension is exactly the one-parameter least side. The reverse implication uses inputs depending only on the first parameter. It is important to allow the full range of $\theta'$ in this assertion.

## 3. Necessary grid size at every depth

We prove the lower bound for the actual conclusion about integer inputs, strengthening the single bottom-coordinate test in [CP100-W](finite-arithmetic-rule-and-vanishing.md). Suppose $L<M^n$. Use one identity parameter and full selection. Fix a positive rational $\delta$ so that $L(1+\delta)^n<M^n$. Take $\theta=t$, $\theta'=\delta t$, $N=Mt$ and $e_0=1$.

Choose $p\ge L$ so large that $C_n(p,p)p^{-1/h_n}M<\delta$, where $C_n(p,p)$ means (3) with $L=p$. Fix that prime. For large integer $t$, the space of polynomials of normalized degree $\le Mt$ has dimension greater than $L$ times the number of monomials of normalized weight $\le(1+\delta)t$. Indeed the number of monomials up to weight $T$ is asymptotic to
$$
 \frac{T^n}{n!\prod_{j=0}^{n-1}p^{j+1-n}} .
$$
This follows by covering a simplex with unit lattice boxes, changing the weight cutoff by at most the sum of the weights. The prime is fixed before this comparison. Setting all the indicated low coefficients to zero in the $L$ translations leaves a nonzero polynomial. Its order at each grid point is strictly larger than $(1+\delta)t$. But (3) on the $p$ integer points from 0 to $p-1$ gives one of order $<\delta t$. This contradicts the required conclusion. A dimension count without the last step would only disprove a polynomial identity, a weaker obstruction.

For two arbitrary distinct bottom centers at depth two the same counting argument, with degree bound $D$ and required order $\lambda D$ at both, gives nonzero examples for every $0<\lambda<1/\sqrt2$ and sufficiently large $D$ at fixed $p$. Together with (6) this identifies the limiting best ratio of the minimum of the two orders to degree as $p$ tends to infinity, allowing the degree to vary. It gives no claim about every fixed cutoff.

## 4. Example and checks

At $d=3,n=2,M=10$, the `w892680` side is 14,642. The one-parameter transfer gives 1,682. The direct bound gives 110, or 101 for primes at least 910. At least 100 are necessary uniformly. In this example the recursive M35199 bound is larger. All figures refer to side, including the endpoint 0.

For a finite obstruction with $d=1,n=2,M=2,L=3$ take $p=13$, raw degree 39, $N=3$, $\theta=3/2$, $\theta'=0$ and the identity parameter. The three systems setting raw orders above 19 have 81 independent equations on 82 coefficients. Evaluation at the integer Witt input 3 increases the rank to 82. The saved coefficient vector, in increasing second-digit exponent and then increasing bottom exponent, evaluates to 4 there. This is a failure of the actual integer conclusion.

[Exact checks](../../computations/CP-101/check.py) test the discrete determinant optimization, the invariant derivative coefficients, actual translated jets and the lower-bound distinction. No kernel replay or independent approval.
