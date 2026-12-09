# RA117–118. A uniform real cusp estimate for the translated global classes

Fix the smoothing integer $s>1$ prime to 6, weight four, and the RA104 translated-point operation on the original Legendre curve. Let $\lambda=a/c\le1/2$, $c>32$, $h=\log c$, and $Y=K(1-\lambda)/K(\lambda)$. Write $X$ for the frozen moving difference, $Z$ for the frozen second column and $H$ for the translated sum $\eta$ in the AP19 normalization. Both $H$ and $Z$ have fixed, nonzero raw coefficient at the isolated half-period. The estimates below apply to the exterior of $X$ with either of them. In particular they apply to the actual selected source labels $\eta,\xi$ mapped to the translated global arithmetic classes with their own real Carlson metric.

**Theorem.** A list of three signed arithmetic marks with the three RA104 prime valuation witnesses can be chosen with logarithmic discriminant, coordinate and scalar-output heights $O_s(1+h)$, and with the original prescribed finite formal depths and RA96 real interval. At least one mark on that list satisfies *simultaneously*
$$
 \log\|X\wedge H\|_\infty=\log\lambda+O_s(\log(2+h)),\qquad
 \log\|X\wedge Z\|_\infty=\log\lambda+O_s(\log(2+h)).
$$
The individual constants and the choice of a successful mark need not be computed to prove existence. For one of these two requested exteriors, two marks suffice. This controls the full translated mixed coefficient with its geometric rank-three elliptic 1-motive metric from RA93. The synchronized six-curve real exterior on the same mark continues to have its different order from RA96.

## A two-variable expansion with uniform remainder

Work on the positive real branch near the two-torsion section $T_I=(1,0)$. Take $w=y$ in the original Legendre equation $y^2=x(x-1)(x-\lambda)$. At $(\lambda,x,y)=(0,1,0)$ the derivative in $x$ of the right side is 1, giving a fixed complex coordinate bidisc $(\lambda,w)$ at the corner. The smooth locus of the nodal Weierstrass family is a group near this section and its translates. Each additional excluded section condition $T_i+mP\in E[s]$, $m\ne0$, implies $[2ms]P=0$. After translating by $T_I$, even multiplication by $2ms$ is étale at the identity of this smooth characteristic-zero group, including on the special fiber. Hence there are no other local excluded divisors through this corner; one may shrink a fixed bidisc so that the open part contains $\lambda w\ne0$ throughout. This gives a simple-normal-crossing local model for the *actual* translated geometric variation. The coefficient extends smoothly through $w=0$ at every $\lambda\ne0$.

Use the admissible graded-polarizable Hodge extensions of RA104–106. The loop about $\lambda=0$ is unipotent on the elliptic $H_1$ by multiplicative degeneration, hence on the 1-motive, its fourth symmetric power and its unipotent-by-coefficient extensions. The $w$-loop is the identity on the coefficient and unipotent on the extensions. Let the monodromy logarithms in a flat frame be $N_\lambda,N_w$, with the convention that canonical horizontal-frame untwisting uses $\log z/(2\pi i)$. They commute. At $w=0$, $N_w$ vanishes for $X$, and it sends a lift of 1 in the $H$ or $Z$ extension to a nonzero fixed multiple of the torsion-split $e^4$ line by RA104's residue computation. It kills the coefficient. In particular $N_\lambda N_w(1)=N_wN_\lambda(1)=0$.

The canonical logarithmic extension of each variation at the whole bidisc has $\operatorname{Gr}^p_F\operatorname{Gr}^W_k$ locally free by the SNC form of admissibility: [M. Saito, *A young person's guide to mixed Hodge modules*, §3.1, Remark (3.1.5)–(3.1.6), printed p.13](https://bogdanzavyalov.com/refs/Hodge_Seminar/Saito-0.pdf#page=13), referring to Kashiwara's Theorem 4.5.2. Since $F^0T=0$ and the weight-zero quotient is the constant line, $F^0$ of the extended Hodge filtration projects isomorphically to the quotient. In particular the normalized lift of 1 is holomorphic in the untwisted frame also at $(0,0)$: the induced $F^0$ on $\operatorname{Gr}^W_0$ is the whole line since its complementary graded pieces have rank zero and are locally free. In a flat frame this Hodge lift is
$$
 \exp\big[(\log\lambda)N_\lambda/(2\pi i)\big]
 \exp\big[(\log w)N_w/(2\pi i)\big] A(\lambda,w),
$$
up to a simultaneous monodromy sign convention, for a holomorphic vector $A$ projecting to 1. Its partial derivative in $w$ is bounded on a smaller closed bidisc. The first exponential is a fixed finite polynomial in $\log\lambda$. The second contributes precisely the constant residue vector times $\log w/(2\pi i)$ because $N_w$ kills the coefficient. Taking the imaginary part relative to a real flat lift gives the real Carlson vector (up to the fixed Tate convention). Therefore in a common Euclidean flat norm, for positive real $w$,
$$
 X(\lambda,w)=X_0(\lambda)+O(w(1+Y)^b),\qquad
 V(\lambda,w)=A_V(\lambda)+R_V\log w+O(w(1+Y)^b),\quad V=H,Z,   \tag{1}
$$
where $\|A_V\|\le C(1+Y)^b$, and $R_V$ is a fixed nonzero real multiple of $e^4$. Here $X_0=X(\lambda,0)$ is the actual regular torsion specialization. We used $|\log\lambda|=\pi Y+O(1)$. For $\lambda$ bounded away from zero the same estimates follow on finitely many $w$-charts covering the compact interval up to $1/2$, with compatible flat frames on each simply connected real patch. The constants can be taken uniform over the displayed real branch. On changing between either common Euclidean flat norm and the geometric norm of the coefficient or its exterior, both comparison factors are bounded by $C(1+Y)^b$ after raising $b$. Indeed the degree-one RA93 period basis has elliptic lengths $1/\sqrt Y,\sqrt Y$, and the unit marked lift differs from the real-split top by $\sigma$ times the first elliptic period with $|\sigma|\le1$ here. The symmetric and exterior powers are fixed.

## The full regular specialization has exponential cusp order

At $P=T_I$ the common 1-motive admits its canonical rational torsion splitting $H_1(E)\oplus\mathbb Q e$. Its $j$th elliptic component in degree four is $e^{4-j}\operatorname{Sym}^jH_1(E)$. In the terms defining $X_0$, the torsion sections are the two moving half-periods, interchanged exactly when $m$ is odd. Functoriality of the pointed logarithm's torsion splitting and lower-moment transitions gives in this component a fixed multiple of the difference of the two smoothed torsion moments of degree $j$: the coefficient on each summand is a fixed binomial/ordinary-symmetric factor times $(4m)^{4-j}4^j$ with the common difference sign $(-1)^m$. Equivalently expand $(4m e+4Q)^4$ in the split divided-level construction; rational transition to the degree-$j$ moment selects $Q^j$. Odd $j$ components vanish by inversion at the two-torsion points. For $j=2,4$ the smoothing scalar on the two-torsion moment is fixed and the AP24b full Hodge estimate bounds this component by $C(1+Y)^b e^{-\pi Y}$. At $j=4$ the signed multiplier includes $\sum_m c_m(-1)^m=-32$ and the nonzero smoothing scalar. The AP24b central-coordinate lower bound gives $\|X_{0,j=4}\|\ge c_s e^{-\pi Y}$ in the polarized metric. [AP24a–b, real Eisenstein metric](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c35e4858de0db4fa2349d3f22441c8ae95fef54/research/additive-period-geometry/11-real-eisenstein-metric.md).

For $j=0$ one has the actual Kummer-unit log-ratio of the two moving half-periods up to a fixed scalar. The fiber normalization of the smoothing unit cancels. In a Weierstrass equation $y^2=g(x)$ with monic cubic and root $e_i$, the odd division polynomial satisfies
$$
 \psi_s(e_i)=\varepsilon_s\,g'(e_i)^{(s^2-1)/4},\qquad \varepsilon_s\in\{1,-1\}
$$
with a sign independent of $i$. Translation of $e_i$ to 0 and the explicit cubic division polynomial prove this for $s=1,3$ (the latter value is $-g'(e_i)^2$). For higher odd indices use $\psi_{2l+1}=\psi_{l+2}\psi_l^3-\psi_{l-1}\psi_{l+1}^3$. Even division polynomials vanish there, so exactly one term remains, and its total exponent is $l(l+1)$. This proves the assertion inductively. Applying it at $0,\lambda$ gives $|\theta(0)/\theta(\lambda)|=(1-\lambda)^{(s^2-1)/4}$ for the abscissae of the moving sections ($0$ in this display denotes the point with abscissa zero, not the group identity). The log-ratio is $O_s(\lambda)$. Altogether, in fixed Euclidean flat frames, for $V=H,Z$ and possibly larger $b$,
$$
 \|X_0\|\le C\lambda(1+Y)^b,\qquad
 \|X_0\wedge R_V\|\ge c\lambda(1+Y)^{-b}.                 \tag{2}
$$
The second bound uses the $j=4$ projection and the independence of the $e^4$ line in the orthogonal torsion splitting. The error estimates use no bound on a possibly cancelling component of $A_V$ relative to $X_0$.

## Two separated depths remove the unknown regular part

Choose a fixed large integer exponent $A$ and constant integer $K\ge1$, and put $L=1+2abc\,K c^A$, $d_i=8abc L^i$, $M_i=cd_i$, for $i=1,2,3$. Thus $L$ is coprime to every original prime dividing $2abc$, and $\log L$ is comparable to $1+h$ with fixed constants. Use RA105's three witness primes for this elliptic root. They can be taken coprime to $L$ by adding $L$ to the initial excluded modulus, preserving their polynomial heights. Independently at each of the three scales use its CRT construction to obtain
$$
 1/M_i\le B_i-1<1.01/M_i,\qquad
 w_i=B_i\sqrt{(B_i^2-1)(B_i^2-\lambda)}>0.
$$
Thus $w_i\asymp M_i^{-1/2}$ uniformly, $|\log(w_j/w_i)|\ge\tfrac12\log L-O(1)$ for distinct scales, and both conjugate signs give isomorphic regulator norms by inversion. All original finite depths are preserved, all three marks have the genuine auxiliary diagonal, and all RA105 logarithmic height bounds hold. The number of scales and the exponent $A$ are fixed. In particular $w_i\le C c^{-A/2}$ while $|\log w_i|=O_{s,A,K}(1+h)$.

Measure all three real Carlson vectors in the same **flat** frame at the fixed $\lambda$ prior to returning to the fiber metrics. By (1),
$$
 X_i\wedge V_i=X_0\wedge A_V+(\log w_i)(X_0\wedge R_V)+E_{i,V},
 \qquad \|E_{i,V}\|\le C w_i(1+Y+|\log w_i|)^{b'}
$$
for fixed constants of the local variation. Since $\lambda\ge c^{-1}$ and $Y=O(1+h)$, any fixed $A>2$ makes the errors little-oh of $\lambda(1+Y)^{-b}\log L$ as $c\to\infty$. A larger fixed $K$ handles the finitely many remaining heights and keeps all points inside the fixed coordinate neighborhoods. Indeed for any such finite set the errors decay like a negative power of $K$ times a fixed polynomial in $\log K$, whereas the requisite separation grows like $\log K$. Alternatively choose a finite enlarged constant for the small-height cases after proving the uniform asymptotic statement.

Subtract the formulas for two distinct scales. The full unknown regular term cancels, and (2) forces the norm of the difference to be at least $c_s\lambda(1+Y)^{-b}\log L$. At most one scale for each of $V=H,Z$ has Euclidean norm below one-third of this bound (decrease the fixed constant uniformly if needed). One of the three scales works for both columns. At all three scales the upper bound follows from (1), (2): $\|X_i\wedge V_i\|\le C_s\lambda (1+h)^{b''}$. Returning to the geometric exterior norm costs only powers of $1+Y$. This proves the theorem, with no numerical evaluation of a real Hodge period.

**Consequence for the independent target.** RA104's finite target lattices on the selected plane are uniformly commensurable with the standard labelled plane on these marks. Its intrinsic adelic covolume therefore satisfies $\log\operatorname{covol} M=\log(a/c)+O_s(\log(2+h))$. Together with the CB16 source covolume it yields signed difference $\log(a/R_*)+O_s(\log(2+h))$. This comparison keeps all auxiliary prime, field and pure-ideal accounting separate. It does not show that the positive part of that signed difference is sublinear, nor that all auxiliary costs are sublinear, nor the claimed common supported trace.

## Exact scalar orders at every original finite prime

These are orders of the *rational scalar outputs*; their formal depths do not give orders of the whole motivic class. Use the integral equation $Y^2=g(X)=X(X-ac)(X-c^2)$ even if it is nonminimal. Let $e$ be one of its three roots, $T_e=(e,0)$, $D_e=g'(e)$, $z_{\rm raw}=-X(P)/Y(P)$ and $\beta=v_p(z_{\rm raw})$. For every original $p\mid 2abc$, the mark has a local ordinate and $\beta\ge1$ ($\beta\ge3$ at 2). In these original coordinates, with the Iwasawa logarithm,
$$
 v_p U_e(P)=0,\qquad
 v_p(\log_p U_e(P))=4\beta+v_p(D_e)+v_p(4^4\cdot420\,s^2(s^2-1)).       \tag{3}
$$
This includes primes dividing the smoothing integer for the rational top scalar. It asserts no integral identification of the entire smoothed higher class at a smoothing prime.

First, the division-polynomial identity for any nonzero half-period and odd $s$ is
$$
 \left(\frac{\psi_s(T_e+Q)}{\psi_s(T_e)}\right)^2
 =\frac{\phi_s(X(Q))-e\psi_s(X(Q))^2}{(X(Q)-e)^{s^2}} .
$$
Indeed $X([s]Q)=\phi_s/\psi_s^2$, $[s]T_e=T_e$, and the numerator/denominator divisor on the right, seen as $(X([s]Q)-e)\psi_s^2/(X(Q)-e)^{s^2}$, is twice the divisor of the translated division polynomial. At $Q=O$ the limit on the right is 1 since both polynomials in $X$ are monic of degree $s^2$ (the term $e\psi_s^2$ has lower degree). The equality follows. At a nonzero point in the original Weierstrass formal group $v_p(X(Q))<0$. These monic polynomials have integral coefficients, so their ratio has valuation zero. All $Q=mP$, $m=1,2,3$, are such points. The constant $\psi_s(T_e)$ cancels by the zero total exponent. This proves the first assertion even at 2.

For the finer assertion, use the invariant additive parameter $z$ with $dz=dX/(2Y)$, normalized to be zero at the identity. Its sign can be chosen consistently with the formal parameter there, and $z=z_{\rm raw}+\cdots$ has $v_p(z(P))=\beta$ on the stated deep disc: the integral elliptic formal logarithm and exponential are inverse isometries at normalized depth $>1/(p-1)$. Put $h_e(z)=1/(X(Q(z))-e)$, whose series starts with $z^2$ and is even. Each $h_e^{(j)}(0)$ is integral locally. In fact $1/(X-e)$ belongs to the integral formal Weierstrass ring at the identity, and differentiation with respect to the invariant differential is an integral vector field in the ordinary formal parameter (the differential is a unit multiple of its differential). This applies on the original nodal or nonminimal integral model as well.

The logarithmic second derivative of the inverse division polynomial at $T_e+Q(z)$ is
$$
 \frac{d^2}{dz^2}\log\theta(T_e+Q(z))
 =s^2\{X(T_e+[s]Q)-X(T_e+Q)}
 =s^2D_e\{h_e(sz)-h_e(z)\}.
$$
The first equality follows from the complex identity $\psi_s(z)=\sigma(sz)/\sigma(z)^{s^2}$ up to a constant and $(\log\sigma)''=-\wp$, with $X$ differing from $\wp$ only by a translation in this invariant-differential convention. These are identities of rational functions after differentiating, hence hold also over the original characteristic-zero field and its formal completion. The second equality is the elementary two-torsion addition formula $X(T_e+Q)=e+D_e/(X(Q)-e)$. See [J. H. Silverman, *p-adic properties of division polynomials and elliptic divisibility sequences*, §9, Theorem 16, analytic division-polynomial formula](https://arxiv.org/abs/math/0404412). The individual theta normalization disappears from this derivative. In the formal logarithm of the normalized ratio the constant term is zero and the linear term vanishes by inversion. Two integrations and arithmetic pullback by $m$ therefore yield
$$
 \log U_e=
 4^4 s^2D_e\sum_{\substack{j\ge4\\ j\ {\rm even}}}
 \frac{(s^{j-2}-1)h_e^{(j-2)}(0)}{j!}
   \left(\sum_m c_m m^{j+4}\right)z(P)^j.                    \tag{4}
$$
For rigor in evaluating the series, the rational identity for the square above gives an integral power series in the raw parameter with constant 1 and positive terms of degree at least two (use $1/X$ as formal variable). This square has a convergent ordinary $p$-adic logarithm throughout the indicated disc. Taking half its log evaluates the logarithm of the unsquared ratio regardless of root-of-unity factors. The additive formal coordinate is analytic there, and the factorial bounds on (4) give convergence. These identities can equivalently be obtained by composing the formal logarithms as convergent series near the indicated point. Only unit ratios occur after canceling the zero exponent sum.

Since $h_e''(0)=2$ and $\sum_m c_m m^8=5040$, the first term is $4^4\cdot420\,s^2(s^2-1)D_e z(P)^4$. For each later even $j$ the additional factor $(s^{j-2}-1)/(s^2-1)$ is integral. After removing $4^4 s^2(s^2-1)D_e z^4$, the valuation of that later term is at least
$$
 (j-4)\beta-v_p(j!)+v_p\Big(\sum_m c_m m^{j+4}\Big).
$$
For $j=6$ the last integer is $52920=2^3\cdot3^3\cdot5\cdot7^2$, giving a strict gain over $v_p(420)$ for every prime in the stated depths. For all even $j\ge8$ and $p\ge5$, Legendre's factorial bound $v_p(j!)\le(j-1)/(p-1)$ gives a strict gain; for $p=3$, check $j=8$ directly and use $(j-1)/2$ thereafter. At $p=2$, $\beta\ge3$ and $v_2(j!)\le j-1$ suffice. This proves exact equality (3) with the actual smoothing factor included.

Here $D_0=ac^3$, $D_{c^2}=bc^3$ and $D_{ac}=-abc^2$, so (3) is explicit on every channel, including nonsplit or ramified-cusp fibers without changing the model. For the unraised original depths and odd $p\mid a$ or $b$, the nonconstant part beyond the fixed scalar valuation is $4d$ at its isolated label and $5d$ at the moving labels, $d=v_p(abc)$. For odd $p\mid c$ the corresponding orders are $6d$ and $7d$. The same formulas hold at those odd primes for the polynomial-height list above, since $d_i$ has the same original prime valuations as $8abc$.

## The three real rational outputs

With the same positive real marks use the additive invariant coordinate $v$ of $P-T_I$ near the identity. Here $|v|\asymp w$ uniformly for $0\le\lambda\le1/2$, because at $T_I$ the coordinate $w=y$ is regular and $dx/(2y)=dy/g'(x)$ with $g'(1)=1-\lambda\in[1/2,1]$. For a moving half-period $T_e$, the analytic normalized ratio $\log|\theta(T_e+Q(v))/\theta(T_e)|$ is $O_s(|D_e|v^4)$ uniformly: on the near-identity disc $h_e(v)$ is holomorphic uniformly in $\lambda$ and starts at $v^2$, including at $\lambda=0$ on the smooth identity group. The preceding second derivative and two integrations give this estimate without requiring the moving half-period itself to extend as a smooth point at the singular fiber. Here $|D_e|\le\lambda$ on the Legendre model. Odd $m$ sample the opposite moving half-period, even $m$ sample the same one; the weights at odd $m$ sum to $96\cdot4^4$. Thus the individual top regulator logs at the moving labels have opposite leading terms
$$
 \log|U_0|=-96\cdot4^4\frac{s^2-1}{4}\log(1-\lambda)+O_s(\lambda w^4),
 \qquad \log|U_\lambda|=+96\cdot4^4\frac{s^2-1}{4}\log(1-\lambda)+O_s(\lambda w^4).
$$
At the isolated label the even-$m$ symbols stay by $T_I$, with smoothing value bounded above and below by constants on this real range using $g'(1)=1-\lambda$. Odd $m$ approach the identity, where $1/\psi_s$ equals a fixed nonzero constant times $(mv)^{s^2-1}(1+O_s(v^2))$ uniformly by the monic fixed-degree division formulas on the compact family. Hence
$$
 \log|U_1|=96\cdot4^4(s^2-1)\log w+O_s(1).
$$
As in (1), this strong scalar divergence alone gives only one real direction. The full wedge proof used the nonzero pure fourth elliptic component.

Executed check_e15_cusp.py using the earlier exact example_point.py arithmetic. Seven difference identities and 270 unit, leading-congruence and nonvanishing assertions passed for three actual marks on $96+119=215$ and all six original primes, using exact rational division-polynomial evaluations. On the explicit earlier CRT mark the $\log_p U_e$ valuation triples in order $0,1,\lambda$ are $(50,45,50)$ at 2, $(7,6,7)$ at 3, $(10,10,9)$ at 5, $(5,6,6)$ at 7, $(4,5,5)$ at 17 and $(7,7,6)$ at 43. The computation tested the normalized integer leading residues independently of the formal expansion. No Hodge-period computation or kernel verification is asserted.

## Automatic arithmetic rank at the simple marks, with logarithmic total saturation cost

The auxiliary primes of RA104–105 can be removed entirely in the large-height range, if the required total finite index cost is logarithmic in height. This uses all three columns of (3) and their rational heights. Take any family of marks with the original formal depths above and $\max_e h(U_e)\le C_s(1+h)$; the explicit $B=1+1/(8abc^2)$ and the three explicit polynomial scales in this note all qualify, with no CRT correction. Label the outputs in the isolated-channel order $U_a=U_{c^2}$, $U_b=U_0$, $U_c=U_{ac}$.

**Divisibility of every relation.** If $n_a,n_b,n_c\in\mathbb Z$ satisfy $\prod_i U_i^{n_i}=\pm1$, then
$$
          a\mid n_a,\qquad b\mid n_b,\qquad c\mid n_c.          \tag{5}
$$
In fact take $p\mid a$ with $d=v_p(a)$. The three logarithms in (3) have a common baseline, above which the $a$-column has order zero and the other two have order $d$. In the relation $\sum n_i\log_p(U_i)=0$ both later summands are divisible to at least that extra depth, so $v_p(n_a)\ge d$ if $n_a\ne0$. At $p\mid b$ the $b$-column alone has the smaller order. For $p\mid c$, the isolated $c$-column's extra order of $D_e$ is $2d$ and the other two orders are $3d$, so again $v_p(n_c)\ge d$. The all-prime log law applies at 2 in the original equation whether or not its elliptic fiber is an active Tate cusp. Pairwise coprimality now gives (5).

**Independence on every sufficiently large input in this family.** Let $V$ be the integer matrix with rows $(v_rU_a,v_rU_b,v_rU_c)$ at all rational primes $r$; it has finite support. Its entries have absolute value $\le K=C_s(1+h)/\log 2$. If the rank is below three, there exists a nonzero annihilating integer column of sup norm at most $\max(1,2K^2,K)$. For rank two take the cross product of two independent rows. For rank one solve one nonzero row by an integer pair of entries or a coordinate vector (and rank zero is immediate). A vector in that kernel gives a multiplicative relation up to sign over $\mathbb Q$. For all sufficiently large $c$, both $c$ and $b\ge c/2$ exceed this polynomial bound in $\log c$. Formula (5) forces $n_b=n_c=0$. The remaining relation forces $n_a=0$, since (3) at any prime dividing $2abc$ has finite order for $\log_p U_a$. This is a contradiction. All three rational units are therefore multiplicatively independent, and their valuation rows have rank three over every $\mathbb Q_\ell$. Consequently the full three translated classes and their independent normalized two-column combinations also have arithmetic rank at these marks. This conclusion includes the single original explicit mark even though the two-scale argument for a uniform full real exterior does not select that particular mark. The threshold may depend on the fixed smoothing and the height-bound constant.

**Actual lattices.** Choose any three rows with nonzero determinant $D$. It is a nonzero integer of absolute value $\le6K^3$. For the full RA104 integral-image lattice $\Lambda_\ell$ on the three raw columns, the actual top projection sends an integral global class to integral valuations in $\mathbb Z_\ell$ in all three rows, including when $r=\ell$. The adjugate matrix then gives $\Lambda_\ell\subset D^{-1}\mathbb Z_\ell^3$ simultaneously at all coefficient primes. RA104's universal lower inclusion $D_0\mathbb Z_\ell^3\subset\Lambda_\ell$ continues to hold with its fixed denominator, including the finitely many smoothing primes. The total log-index uncertainty for the full lattice, its intersection with the fixed marked plane and its exterior is therefore $O_s(\log(2+h))$. The fixed rational change of label coordinates has bounded additional cost. No factorization or a priori choice of a particular valuation minor is required for the theorem. The witnessing prime support is automatically disjoint from $2abc$ by (3), but its choice imposes no extra congruences or boundary on the arithmetic mark.

In particular, for all sufficiently large $c$, choose the three elementary marks $B_i=1+1/M_i$ above directly. The real two-depth comparison and its logarithmic target covolume conclusion hold with the same orders after this $O_s(\log(2+h))$ total finite index cost; all three signed marks have arithmetic rank three. The finitely many smaller inputs can retain the RA105 construction with specified witnesses at bounded cost for the fixed family. This removes the prescribed auxiliary splitting-prime step from the asymptotic construction; the actual signed coefficient and its possible conductor remain.

As a further size check, the rational $U_e$ is positive (all nonzero sample exponents are even). At each original prime every individual normalized theta ratio is equal to a sign times a principal unit, because its squared rational expression above is $1$ modulo $p$ and each ratio is a local unit. Thus $U_e\equiv1\pmod p$, and also $U_e\equiv1\pmod4$ at 2 by its exponents. For the lowest mark $d_0=8abc$, write $U_e=N_e/H_e$ in lowest positive terms. Then $N_e-H_e$ is a nonzero multiple of $d_0^4|D_e|$: at every original $p$ the order equals $v_p(\log_p U_e)$ by principal-unit logarithm isometry, and $d_0D_e$ has no other prime factors. Hence
$$
             h(U_e)\ge4\log(8abc)+\log |D_e|.
$$
This is a linear lower bound on the sizes of these individual arithmetic scalar outputs, compatible with the polynomial upper bound. It is not a lower bound for the full regulator norm or for every comparison operation.
