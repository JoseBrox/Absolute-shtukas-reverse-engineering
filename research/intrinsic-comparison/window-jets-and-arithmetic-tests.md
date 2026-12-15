# CP105-J/A. Analytic window modules, one spectral test and coupled sheets

[Checkpoint](../../checkpoints/CP-105-star-saving-and-crossing-obstruction.md) · [Earlier arithmetic comparison](artin-and-periods.md) · [Earlier Witt calculation](cyclotomic-jets-and-seven-flags.md)

Sections 1–4 give an internal analytic construction on a mixed-characteristic disc. Sections 5–7 give two independent acceptance tests in the applications. There is no claim of a general transfer between the three.

## 1. An analytic reading with two equations

The benchmarks are [OpenAI, Simultaneous adelic comparison, N1 and its data](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10515-L10699). Use $q=p^f$, the unramified complete integers $\mathcal O=W(\mathbb F_q)$, $v=\kappa\log p>0$, $1\le j\le k$, $L>k+E/v$. Take $D=[D_-,D_+]$ of positive radii, $D_+/D_-\le q$, $0\le D_+(t-a)\le E$ with $t\ge a$. Sector measure is $\omega$. Use the bounded analytic functions given by integral power series on the open unit disc. On the finite cover $P=u^e$ put
$$
 A=\mathcal O[[P]],\quad A_e=\mathcal O[[u]],\quad
 X=p-P,\qquad m=\lceil e r(t-a)/v\rceil,\quad r\in D.
$$
Read a function modulo
$$
                      I_{j,m}=(X^j,u^m)\subset A_e .
$$
Thus the difference $z$ of two readings is invisible precisely if $z-X^jy$ vanishes to order at least $m$ in $u$ for some integral analytic $y$. This simultaneously uses a jet on the divisor $P=p$ and vanishing at $P=0$. All readings are relative to the floor, meaning no incremental information at $m=0$. A cover of relative degree $b$ carries the ideal to $I_{j,bm}$ by free base change. Rounding afresh can change the integer endpoint by fewer than $b$.

The quotient is killed by $p^L$, by expansion of $(P+X)^L$ and $e(L-j+1)> eE/v$. Its length over $\mathcal O$ is **exactly $jm$**. In $A_e/(X^j)$, multiplication by $u$ is injective by cancellation since $u$ is prime and does not divide $X$. Its cokernel has length $j$. Add the successive lengths. Equivalently this is the finite free $\mathcal O$-module of rank $ej$ before cutting at $u^m$, by division by the monic distinguished polynomial $(u^e-p)^j$.

One can eliminate the existential variable. Modulo $(p^L,u^m)$ multiply by
$$
             Y_j=\sum_{i=0}^{L-j}\binom{j+i-1}{i}p^{L-j-i}P^i .
$$
Then $Y_j z=0$ if and only if $z\in I_{j,m}$. Indeed $X^jY_j=p^L$ modulo $P^{L-j+1}$ from the inverse binomial series. The image of $Y_j$ has length at least $jm$ by the $u$-filtration, since on the $s$th graded piece the multiple $u^sY_j$ gives the ideal of $p^{L-j}$ for $0\le s<m$. It has length at most $jm$ by factorization through the preceding quotient. This gives an explicit finite multiplier on the Witt coefficient disc.

Measure length in base $q$ and divide by cover degree. The integrated capacity is
$$
 \lim_{e\to\infty}\int_I\int_D \frac{v}{er}
              \ell_\mathcal O(A_e/I_{j,m})\,\frac{dr}{r}\,d\omega
             = j\,\omega(I)\log(D_+/D_-)(t-a).
$$
The rounding error is bounded by $jv\omega(I)(D_-^{-1}-D_+^{-1})/e$. The radial weight is the energy-to-height conversion $v/r$ times logarithmic measure, fixed already by the order-one length. Intervals glue by taking the list of their readings, ignoring endpoints. Restriction, vertical translation and monotonicity at fixed floor are immediate. For $j=1$ the quotient reads an ordinary value on $u^e=p$ to the specified valuation. The constants inject into $A_e/(X^j)$ before cutting.

## 2. Scalars, small slabs and collisions

Multiplication by any integral analytic scalar preserves the kernel. Modulo $X^j$, $p^n$ is divisible by $P^{(n-j+1)_+}$ by expansion. Conversely $P^{n+j-1}\in(p^n,X^j)$ for $n\ge1$ by expanding $(p-X)^{n+j-1}$. Multiplication by $p^n$ is injective on the jet before cutting. Consequently knowing $x$ gives $p^nx$ with a top increased by up to $(n-j+1)_+v/D_+$, and knowing $p^nx$ gives $x$ with a loss of $(n+j-1)v/D_-$, whenever admissible. For $n=0$ use identity. These implications hold exactly with ceilings.

If $D_+(t-a)\le v$, then $m\le e$ and the ideal is $(p^j,u^m)$. For $m>0$ its contraction to constants is exactly $(p^j)$, also over every indicated unramified subring. Thus the finite equivalence relation for an entire positive-width small period on constants is the required quotient. Over all analytic functions on the cover, applying order $j$ to $p^{j-1}x$ is equivalent to applying order one to $x$ in this slab. For constants the CP103-U Witt coefficient recovery can now be applied **after** identifying the kernel. The coefficient by itself would not show the analytic capacity.

For constants suppose two assignments are related by $\bar y-\bar y'=(\bar x-\bar x')^{p^d}$ with $d\ge1$. Equality of the order-$j$ readings of $y,y'$ at any positive depth forces $p\mid x-x'$ by reduction at $(p,u)$. At radius $r/p^d$ the order-one reading on $x$ consequently agrees up to height
$$
           a+\min\{t-a,\min(j,p^d)v/r\}.
$$
Indeed the requested depth is at most $e$. This verifies the collision implication as a statement about differences of constants. No analogous implication on arbitrary analytic trajectories is being presumed.

## 3. Multiplication and the exact survival budget

Take common cover and common floor. At a multiplication gate use the same coefficient ring. At a root radius $r$ the leaf radii satisfy $b_i r\le r_i\le B_i r$, by multiplying the share bounds along each path. The identity below concerns each such equilibrium, with the input windows covering these radii. For a designated set of vanishing inputs $i\in A_0$ write the actual factor as $X^{j_i}y_i+u^{m_i}z_i$. The other inputs are integral. The product belongs to $I_{j,m}$ if
$$
       t-a\le \sum_{i\in A_0\setminus S} b_i(t_i-a)
            \qquad\text{for every } S\subseteq A_0
                       \text{ with }\sum_{i\in S}j_i<j.                  \tag{1}
$$
In the product expansion select the correction terms on $S$. They already vanish if the order sum reaches $j$. Otherwise (1) gives $\sum_{i\notin S,\ i\in A_0}m_i\ge m$. The exact integer criterion with actual $m_i$ is necessary as well. If it fails, choose the pure factors $X^{j_i}$ on $S$, the pure $u^{m_i}$ on its designated complement, and units elsewhere. In the first surviving $u$-graded piece the coefficient is $p^{\sum_{S}j_i}\ne0$ modulo $p^j$. This also proves asymptotic sharpness with the actual shares. Simultaneous attainability of the separate lower bounds is not guaranteed.

More generally if factor $i$ has all orders $1,\ldots,k_i$ with weakly decreasing depths $m_{i,h}$, put $m_{i,k_i+1}=0$. It is a sum of pieces in $X^h u^{m_{i,h+1}}A_e$, $0\le h\le k_i$. To see this take successive approximants $c_h\in X^h A_e$ congruent to it modulo $u^{m_{i,h}}$, start with the actual factor $c_0$ and end with zero. Then $c_h-c_{h+1}$ lies in the intersection of the two principal ideals, which equals their product. Conversely every such piece satisfies every reading. The necessary and sufficient truncated product depth is therefore
$$
              \min_{\sum_i h_i< j}\sum_i m_{i,h_i+1} ,
$$
with $0\le h_i\le k_i$, by the same pure-factor argument. This is a multiplication result for kernels. Passing to nonlinear supply with side information requires a model of the side information.

## 4. Joint convexity on linear analytic tests

For fixed finitely many $A$-linear tests into $B_i=A/(X^{j_i})$, put $M$ equal to their simultaneous image in $\bigoplus_i B_i$. Thus $M$ is an $\mathcal O$-lattice in $V=M[1/p]$, stable under $P$ and with $P$ invertible on $V$. Put
$$
    L(n)=P^{n_0} M\ \cap\ \bigoplus_i P^{n_i}B_i,\qquad
    F(n)=\operatorname{ord}_p\det(L(n):M)
$$
for arbitrary integral exponents. The determinant means the valuation of the change of a basis of $M$ to one of $L(n)$, allowing negative values. With $n_0=0$ and the other exponents nonnegative it is the length of the joint reading. Then
$$
  F(n)+F(n')\ge F(n\vee n')+F(n\wedge n'),\qquad
  F(n+\mathbf 1)=F(n)+\operatorname{ord}_p\det(P|_V).
$$
Indeed intersection gives the maximum, sum lies in the minimum, and lattice covolumes add for intersection and sum. The second equality is simultaneous scaling.

Free extension to $A_e$ with cuts $u^{m_i}$ splits into the $e$ summands $u^l$, $0\le l<e$. Each cut there is $P^{\lceil(m_i-l)/e\rceil}$. For $m_i=\lceil e x_i\rceil$ the length divided by $e$ is the common-rounding interpolation
$$
             \widetilde F(x)=\int_0^1 F(\lceil x-\theta\mathbf1\rceil)\,d\theta,
                            \qquad x_0=0,
$$
up to $O(1/e)$ on compact sets by the grid sum. This function on all real exponents is convex. Within a unit cube the pieces are affine in the sorted fractional parts. Across an adjacent swap the slope increases in the crossing direction precisely by the submodular square inequality above. Translating all coordinates by a real constant adds that constant times the determinant slope, directly by splitting the integral. Thus at a wall on a cube boundary translate locally into a cube. Continuity handles multiple walls by perturbing the test segment. Linear dependence on the top excesses at fixed radii and integration preserve convexity. This argument allows arbitrary dependencies among the linear tests.

**Boundary of the construction.** The coefficient disc and its covers genuinely provide the displayed lengths, costs and linear joint increments. A single copy of $Z=\mathcal O/p^L$ embedded as constant functions has length at most $L$, so after division by $e$ its length tends to zero. Agreement of the small-slab equivalence relations cannot supply the missing normalized capacity. One still needs a simultaneous realization on the finite labels in all contexts, with floor joins, equilibrium assembly, nonlinear supply and a proof that the extra analytic trajectories contribute exactly the prescribed capacity. The construction proves no such descent. This is why it is not yet a full N1 family in the sense of that source.

## 5. One centered matrix sequence for a fixed Galois field

Here the analytic input is classical Artin formalism, meromorphic continuation by induction, the Hecke functional equations and the [class explicit formula with its error in the OpenAI ERH manuscript](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L1789-L1874). **No ERH or Artin holomorphy is assumed for the dichotomy.** We retain all prime powers, and subtract the pole term on constants. This adds the location test for the rational zeta factor. Restriction throughout to the orthogonal complement of constants gives the corresponding test on nontrivial representations alone.

Let $F/\mathbb Q$ be finite Galois with group $G$. On the regular representation write $R$ for left translation and $\Pi$ for the orthogonal projection onto constants. Fix the following explicit smooth weight. For $b_m=m^{-2}$ let $g_m$ be the probability density proportional to $e^{-x/b_m}$ on $[0,b_m]$. Take $g=*_{m\ge1}g_m$, $\phi=g*\check g$ with $\check g(x)=g(-x)$ and $\Phi(z)=\int\phi(x)e^{zx}dx$. Three useful properties are
$$
 \phi\in C_c^\infty,\qquad
 \|\phi^{(l)}\|_\infty\le C^{l+1}((l+1)!)^2,\qquad
 \Phi(z)\ne0\quad (|\Re z|\le1/2),\quad\Phi(iu)>0 .
$$
Indeed the independent sum has bounded support since $\sum b_m<\infty$. Differentiate the first $l$ densities once each as measures of total variation at most $C/b_m$ and bound the next density by $C/b_{l+1}$. A further density gives continuity by convolution. Each transform factor of $g$ equals
$$
    \frac{1-\exp(b_m z-1)}{(1-e^{-1})(1-b_m z)}
$$
with a removable value. It is nonzero on the strip. Its deviation from one is $O_K(b_m)$ on each compact $K$, so the product and its reflection are nonvanishing there. The last assertion then follows by conjugation.

Use the class average over the arithmetic Frobenius class $C_p$ and define, for $t\ge0$,
$$
  K(t)=\sum_{p\ \mathrm{unramified},\,l\ge1}
    (\log p)p^{-l/2}\phi(l\log p-t)\,
    \frac1{|C_p|}\sum_{c\in C_p}R(c^l)
       -e^{t/2}\Phi(1/2)\Pi .                                      \tag{2}
$$
This is a finite sum at each $t$. For integer $N\ge2$ set $h=N^{-3}$, $M=N^4$, and form a Hermitian $M$ by $M$ block matrix $H_N$ with zero diagonal, lower blocks $hK((i-j)h)$ for $i>j$, and upper blocks their adjoints. Put $B_N=\max(0,\lambda_{\max}(H_N))$. The input has no chosen frequency, irreducible character, zero or unknown spectral parameter.

Let $\sigma$ be the supremum of $(\Re\rho-1/2)_+$ over distinct nontrivial strip zeros of $\zeta_F$, adjoining zero to the set of numbers being maximized. Then
$$
          \limsup_{N\to\infty} N^{-1}\log(1+B_N)=\sigma .            \tag{3}
$$
If $\sigma=0$, let $n_\chi(\gamma)$ be the signed order of the Artin function at $1/2+i\gamma$ and $r_\chi=\chi(1)$. Then
$$
   \lim_{N\to\infty} B_N/N
       =\sup_{\chi,\gamma}
         \frac{(-n_\chi(\gamma))_+}{r_\chi}\Phi(i\gamma).           \tag{4}
$$
If the right side is zero, in fact $B_N=O_F(1)$. Thus **$B_N=o(N)$ is equivalent to ERH for the top field together with holomorphy of every nontrivial irreducible Artin function**, and implies a uniform upper bound. With ERH supplied, it suffices to have $\liminf B_N/N=0$. On the complement of constants in (2) omit $\Pi$, and replace the zero set in (3) by the union of the nontrivial irreducible order supports in the strip. Functional equations pair these supports across the critical line. For the trivial group the complementary test is vacuous.

### Proof of (3)

On a $\chi$-block, $K(t)$ is scalar. In the cited formula use $W(x)=e^{x/2}\phi(x)$, multiply by $e^{t/2}$ and combine the class indicators with coefficients $\chi(c)/r_\chi$. The pole at one gives exactly the subtracted term. At each strip point the combined residue is the negative of the signed order divided by $r_\chi$, by the logarithmic derivative identity off the finitely many ramified primes. Their omitted coefficients contribute $O_F(e^{-t/2})$, because only a bounded number of powers per such prime lie in the translated support. Thus
$$
 K_\chi(t)=
       -\sum_\rho\frac{\operatorname{ord}_\rho L(s,\chi)}{r_\chi}
         \Phi(\rho-1/2)e^{(\rho-1/2)t}
       + O_F(e^{-t/2}).                                           \tag{5}
$$
The sum takes each distinct strip point once. The class residue bound and polynomial zero count ensure absolute summability of the coefficients, using integration by parts on the bounded real strip. Every nonzero order is at a zero of $\zeta_F$ by the class formula, and conversely every such zero has some nonzero order by regular representation factorization. The classical Hecke inputs and induction also exclude other poles of nontrivial irreducibles outside the open strip, using the Artin functional equation and nonvanishing at one for the boundary.

The upper bound in (3) follows from the row sums in (5), which are $O_F(N e^{\sigma N})$. For the reverse bound put $\tau=\limsup N^{-1}\log(1+B_N)$. Compression to two sites gives
$$
          \|K(lh)\|\le h^{-1} B_N\qquad (1\le l<M),
$$
since the zero-diagonal two-site matrix has singular values of the off-diagonal block as its positive eigenvalues, counting nonzero ones. This is the reason for the diagonal convention.

We need to bound the continuous values between samples without losing an exponential factor. From (2), for $0\le t\le N$,
$$
      \|K^{(m)}(t)\|
          \le C_F^{m+1}((m+1)!)^2(1+N)^2 e^{N/2}.
$$
For example, there are $O(e^N)$ integers in range, each prime power has a unique prime base, and in a translated support at $t$ one can use $O(e^t)$ terms of size $O((1+t)e^{-t/2})$ before differentiating the bump. Interpolate each scalar entry at $m=\lceil N/\sqrt{\log N}\rceil$ consecutive available nodes surrounding $t$ or at the nearest end. For large $N$ their distances are at most $(m+1)h$. The sum of the absolute Lagrange coefficients is at most
$$
              (m+1)^{m-1}2^{m-1}/(m-1)!=e^{O(m)} .
$$
The real and imaginary interpolation errors are bounded by the derivative estimate times $((m+1)h)^m/m!$. Its logarithm is at most
$$
          N/2 + m(2\log m-3\log N)+O_F(m+\log N),
$$
which tends to $-\infty$ faster than $-N$. Consequently $\|K(t)\|\le e^{(\tau+o(1))t}$ as $t\to\infty$ by taking $N=\lceil t\rceil$, with the bound understood with arbitrary positive slack.

For $\Re z>\tau$ the one-sided Laplace transform of $K_\chi$ is holomorphic. For $\Re z>\sigma$, formula (5) gives its meromorphic continuation into $\Re z>-1/2$ by the fractions with denominators $z-(\rho-1/2)$ and a holomorphic remainder. The fractions converge normally away from the discrete poles by absolute summability. Every indicated nonzero order gives a genuine pole because $\Phi$ does not vanish there. Thus $\tau\ge\sigma$ even when no rightmost zero exists.

### Proof of (4)

Under $\sigma=0$ all exponents in (5) are imaginary by the functional equation. The coefficients $a_{\chi,\gamma}=-n_\chi(\gamma)\Phi(i\gamma)/r_\chi$ are real. Hermitian reflection gives the very same exponential expansion above the diagonal. The error has uniformly bounded operator norm by summing $h e^{-l h/2}$, and the diagonal omission changes the bound by $O_F(h)$. Up to this bounded term, the block divided by $N$ is
$$
  \sum_\gamma a_{\chi,\gamma}v_\gamma v_\gamma^*,
       \qquad (v_\gamma)_j=M^{-1/2}e^{i\gamma jh}.
$$
For a fixed finite set of distinct frequencies the Gram matrix tends to the identity by the geometric series formula, since $h\to0$ and $Mh=N\to\infty$. The remaining operator norm is at most the absolute coefficient tail, uniformly in $N$. Taking finite truncations first proves (4). If there are no positive coefficients the entire main sum before division is negative semidefinite, giving the stronger bounded conclusion.

**What remains.** This reduces both signs and locations to one family of upper bounds. It gives no proof of the required bound from heights. The matrix has polynomial dimension in $N$ for fixed field, but its entries use primes as large as $\exp(N+O(1))$. This is a mathematical test, not a practical certification algorithm.

## 6. A smaller conditional test with no dense mesh

If ERH for the top field is already available, replace $jh$ by $t_j=j+\{\sqrt2\,j^2\}$, take $1\le j\le N$, and omit the factor $h$ in the blocks. Equation (4) and the bounded conclusion still hold. The row estimate follows from $|t_i-t_j|\ge |i-j|-1$. For every fixed $u\ne0$ the means of $\exp(iut_j)$ tend to zero. Indeed $\{\sqrt2\,j^2\}$ is equidistributed. For any nonzero integer $k$ the exponential with phase $2\pi k\sqrt2\,j^2+uj$ has vanishing mean, since for each fixed nonzero shift its difference phase has irrational linear frequency in turns. To see the implication, replace the original mean by the mean of its first $H$ shifts, with $O(H/N)$ endpoint error, then use Cauchy–Schwarz and expand the square. For fixed $H$ the limiting upper bound for the squared mean is $1/H$. The case $u=0$ for those modes gives equidistribution by trigonometric approximation. Approximate the periodic extension of $e^{iux}$ on $[0,1)$ in mean by trigonometric polynomials, with the empirical error controlled by equidistribution and Riemann integrability. Every nonconstant mode vanishes after multiplication by $e^{iuj}$. The constant mode vanishes by a geometric sum unless $u\in 2\pi\mathbb Z$, in which case $e^{iux}$ itself has zero mean for $u\ne0$. This proves the Gram limit without aliases.

## 7. Moving affine sheets coupled through a parameter

Use the orbit and transverse-order requirements in [CP104-A, Section 5](artin-and-periods.md). Over $\mathbb Z_2$ let $s$ distinct integral parameters $u_i$ carry full affine sheets $a_i+H_i$ in $r\ge1$ coordinates, with each $H_i$ a finite-index submodule of $\mathbb Z_2^r$. Use the simultaneous test polynomials of degree $<s$ in the parameter and total degree $\le d$ in the other variables. Put
$$
       R=\binom{d+r}r,\qquad D=\binom{d+r}{r+1},\qquad
       C=\sum_{|\alpha|\le d}\sum_{j=1}^r v_2(\alpha_j!).
$$
The row lattice of evaluations in the dual of the monomial coefficient lattice has exact log index in base two
$$
        R\sum_{i<j}v_2(u_i-u_j)
              +s C+D\sum_i \log_2[\mathbb Z_2^r:H_i].               \tag{6}
$$
If the actual sheets only contain the displayed translates, (6) is an upper bound.

Indeed on each sheet use Smith form to change integral affine coordinates, a unimodular operator on the polynomial module. With side lengths $2^{m_{ij}}$ the simplex proof of CP104-A gives the row generators indexed by $|\beta|\le d$, with determinant valuation $C+\sum_{|\alpha|\le d}\sum_j m_{ij}\alpha_j$. The sum of each exponent is $D$ by the stars-and-bars generating series. The simplex spans the entire evaluation lattice by the binomial polynomial argument on the grid, also after freezing the parameter. For the coupled evaluations the map first evaluates each coefficient polynomial at the $s$ parameters, with determinant a Vandermonde to the $R$th power up to sign. It then applies the block diagonal list of simplex matrices, including their separate affine changes of coordinates. Determinants multiply. This proves (6) without any common Smith basis assumption.

There is an unavoidable baseline for clustering. The least possible pair sum is $\sum_{j=0}^{s-1}v_2(j!)$, attained at consecutive integers. For each modulus $2^l$ count pairs in the same class. The sum of the pair counts is minimized by filling classes as evenly as possible, which consecutive integers do simultaneously. Summing over $l\ge1$ proves the assertion. Thus in a parameter basis of integer-valued polynomials $\binom{U}{j}$ the **excess** pair sum over this baseline replaces the first sum in (6). Dividing by $sR$ separates the average excess parameter loss, the universal $C/R$ and the mean orbit cost times $d/(r+1)$. In particular small mean sheet index alone cannot control the coupled system.

This proves an exact index assertion for a moving family of full affine sheets. The geometric inputs for actual period packets, including rational spans, a supply of controlled lattice translates or a substitute and the mean transverse order inequality, are still outstanding.
