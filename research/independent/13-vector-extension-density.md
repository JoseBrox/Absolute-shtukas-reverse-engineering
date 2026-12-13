# IR12 — Prime density obstruction for a vector-extension leaf

BN-08, F0.5c-B. The [BT-B audit](../../checkpoints/CP-080-breakthrough-interface-audit.md) and [B-014](../../mailbox/capacitary-leaves.md#b-014--conditional-vector-extension-pilot) identify the characteristic-zero nonalgebraicity and the restricted Lie test for the nonsplit universal vector extension. Here the test gives an explicit Cartier coefficient and a lower bound for the weighted set of primes where the test fails. The calibration uses the original rational Legendre fiber from [IR1](01-marked-normalization.md).

**Theorem.** Let $E/\mathbf Q$ be an elliptic curve with an affine rational point in a Weierstrass model and let $E^\natural$ be its universal vector extension. Fix a rational line in $\operatorname{Lie}(E^\natural)$ with nonzero projection to $\operatorname{Lie}(E)$. For all primes outside a fixed finite set spread out the curve, extension, and line, and let $\mathcal B$ be the primes at which the reduced line is not closed under the restricted Lie $p$-map. Then

$$
\liminf_{X\to\infty}\frac{1}{\log X}\sum_{\substack{p\le X\\p\in\mathcal B}}\frac{\log p}{p-1}\ge\frac14.
\tag{IR12.1}
$$

The formal leaf in this direction is not A-analytic. The finite set can be enlarged freely and the result is independent of the rational affine point used to write the leaf.

## Integral frame and Cartier test

Write $E:y^2=F(x)$ for a smooth monic cubic $F=x^3+a_2x^2+a_4x+a_6$. Put $\omega=dx/(2y)$, $\eta=x\omega$, and let $D_E$ be dual to $\omega$, so $D_Ex=2y$ and $D_Ey=F'(x)$. At infinity $O$, with local parameter $t_O=-x/y$, the polar part of $\eta$ is $t_O^{-2}dt_O$. The primitive of this polar part is $g=-1/t_O$. Glue the additive coordinate $z$ over $E\setminus\{O\}$ to $z'=z-g$ on a neighborhood of $O$ where $\eta-dg$ is regular. This is the additive torsor with Čech class represented by $g$ up to sign. It is nontrivial, since a coboundary would give a rational function on $E$ with a single simple pole. For the identification $\operatorname{Ext}^1(E,\mathbf G_a)=H^1(E,\mathcal O_E)$, the sum map pulls a torsor class back to the sum of its two projection pullbacks by Künneth and restriction to the two axes. The resulting torsor isomorphism, normalized at the pair of identity points, gives a group law. Its associativity and commutativity follow because the two isomorphisms being compared differ by a regular function on a proper power of $E$, and agree at the identities. Since $H^1(E,\mathcal O_E)$ has dimension one, the nonzero class gives the universal extension after choosing the additive coordinate. [Mazur–Messing, *Universal extensions and one dimensional crystalline cohomology*](https://doi.org/10.1007/BFb0061628)

The forms $dz-\eta$ and $dz'-(\eta-dg)$ give a single global one-form $\theta$. It is invariant under the additive kernel and has value one on the vertical generator. For a translation by a point of the extension, the difference between the translated form and $\theta$ is vertical-invariant and vanishes on the vertical generator, so it descends to a regular one-form on $E$. Its coefficient on $\omega$ varies regularly with the translating point and is constant on fibers of $E^\natural\to E$. Properness of $E$ makes the coefficient constant, and the identity translation gives zero. Thus $\omega,\theta$ form an invariant coframe. Every rational nonvertical direction has a unique generator $D$ with $\omega(D)=1$ and $\theta(D)=-m$ for some $m\in\mathbf Q$. On the affine chart this is

$$
Dx=2y,\qquad Dy=F'(x),\qquad Dz=x-m.
\tag{IR12.2}
$$

Choose a rational affine point $P$ of $E$ and $z(P)=0$ for the leaf. The calculations spread out after inverting a fixed set of primes containing $2$, the bad primes of the model, and the denominators of the model, point, and $m$. In characteristic $p$, both $D^p$ and $D_E^p$ are invariant derivations. In their invariant frames $D^p=A_pD+B_p\partial_z$ and $D_E^p=A_pD_E$ with constant coefficients. Set

$$
A_p=[X^{p-1}]F(X)^{(p-1)/2},\qquad C_p=[X^{p-2}]F(X)^{(p-1)/2}\qquad\text{in }\mathbf F_p.
$$

Indeed, the Cartier formula gives $C(\omega)=A_p\omega$ and $C(x\omega)=C_p\omega$, by writing $\omega=F(x)^{(p-1)/2}dx/(2y^p)$ and keeping exponents congruent to $p-1$ modulo $p$. For a closed one-form $\alpha$, the Cartier identity on $D_E$ is

$$
C(\alpha)(D_E)^p=\alpha(D_E^p)-D_E^{p-1}\bigl(\alpha(D_E)\bigr).
$$

With $\alpha=\omega$ it gives the coefficient $A_p$. With $\alpha=(x-m)\omega$ the right side is $-B_p$. In particular,

$$
B_p=mA_p-C_p,\qquad \mathcal B=\{p:C_p-mA_p\ne0\}.
\tag{IR12.3}
$$

This works at supersingular primes as well. In the Cartier identity, both sides vanish on exact forms and multiplication of $\alpha$ by a $p$th power scales both sides by that power. On $ds/s$ it follows by taking the $p$th power of $s^{-1}D_Es=D_E+(D_Es)/s$ as operators and using the characteristic-$p$ identity $(D_E+f)^p=D_E^p+D_E^{p-1}(f)+f^p$ for multiplication by $f$. Exact forms and $p$th-power multiples of $ds/s$ span the rational one-forms. See the corresponding formal-primitive test and the restricted derivation formalism in [CA1](../../manuscript/38-cartier-primitive-obstruction.md) and [Katz, §§5 and 7](https://www.numdam.org/item/PMIHES_1970__39__175_0/).

For the Legendre fiber $F(X)=X(X-1)(X-96/215)$ and the lift at $(0,0)$ with $m=0$, the same formula reads $B_p=-C_p$. For example, $B_{11}=4$, $B_{13}=3$, $B_{23}=22$, and $B_{29}=0$ in their respective residue fields. Here $A_{23}=0$ and $A_{29}=6$. This is a fixed rational direction on the original curve. An identification with a lifted Hodge or higher supported direction would require an additional comparison.

## A uniform contact bound

Over $\mathbf C$ let $t$ be the local parameter on the leaf with $dt=\omega$ and $t(P)=0$. Then $z(t)$ is the primitive of $(x(t)-m)dt$ with zero constant. This primitive is transcendental over $\mathbf C(x)$. If it were algebraic, trace from a finite extension containing it to $\mathbf C(E)$, divided by the extension degree, would give a rational primitive of $(x-m)\omega$ on $E$. Such a primitive would have one simple pole, at $O$. In particular, substitution into $\mathbf C[x,z]$ along the leaf is injective.

There is a constant $K$, independent of $d$, such that for every nonzero $G\in\mathbf C[x,z]$ of degree at most $d$,

$$
\operatorname{ord}_{t=0}G(x(t),z(t))\le Kd^2.
\tag{IR12.4}
$$

For an irreducible factor $Q$ of degree $e$ involving $z$, form

$$
J=4F(x)Q_x^2-(x-m)^2Q_z^2.
$$

If $Q_x=0$, then $Q$ is linear in $z$ and does not divide $J$. Otherwise $Q\mid J$ would give, in the function field $\operatorname{Frac}(\mathbf C[x,z]/(Q))$, the element $y=-(x-m)Q_z/(2Q_x)$ satisfying $y^2=F(x)$ and $dz=(x-m)dx/(2y)$. The same trace argument rules this out. The polynomial $R(x)=\operatorname{Res}_z(Q,J)$ is therefore nonzero and has degree $O(e^2)$, by the resultant determinant. If $Q$ vanishes to order $r_Q\ge1$ on the trajectory, $J$ vanishes to order at least $r_Q-1$, since its first factor there is $DQ=2yQ_x+(x-m)Q_z$. A polynomial Bézout identity for the resultant gives $\operatorname{ord}_t R(x(t))\ge r_Q-1$. The order of $x(t)-x(P)$ is at most two because $P$ is affine on the smooth cubic. It follows that $r_Q\le 1+2\deg R$. Factors depending only on $x$ have order at most twice their degree. Adding with multiplicities proves (IR12.4).

## Integral auxiliary polynomial and local gains

Fix a sufficiently small $\epsilon>0$ and let $n=\lfloor\epsilon d^2\rfloor$. Impose $D^jG(P,0)=0$ for $0\le j<n$ on polynomials of degree at most $d$, with $N=\binom{d+2}{2}$ coefficients. Reduce differentiated polynomials to the basis $1,y$ over $\mathbf Q[x,z]$ using $y^2=F(x)$. Each application of $D$ increases the degree (counting $y$ with degree one in the reduced expression) by at most two and multiplies the coefficient $\ell^1$ norm by $O_E(d+2j+1)$, with the fixed $m$ included in the constant. The denominators from the coefficients of $D$ and evaluation at $P$ are cleared by a fixed integer to power $O(d+n)$. The resulting $n$ integer rows have entries at most $\exp(O((d+n)\log(d+n)))$. All constants here depend on the fixed model, direction, and point.

To see the height bound explicitly, a matrix with $n<N$ rows and entries of size at most $M$ has a nonzero integer kernel vector of maximum absolute coordinate at most $1+(3NM)^{n/(N-n)}$. This follows by pigeonholing the images of integer vectors in a box of side length one plus this bound. For fixed small $\epsilon$ and large $d$ it gives a nonzero $G\in\mathbf Z[x,z]$ with

$$
\log H(G)\le C\epsilon n\log d,
$$

where $H(G)$ is the maximum absolute coefficient and $C$ can be taken independently of $\epsilon$. Let $r$ be the exact order of $G$ on the leaf. By (IR12.4), $n\le r\le Kd^2$. The leading Taylor coefficient is the nonzero rational number $b=D^rG(P,0)/r!$.

At a prime of good reduction outside the fixed exceptional set, $D$ preserves the integral affine chart. If $B_p=0$, choose an integral lift $\widetilde A_p$ of $A_p$ and write $r=up+v$ with $0\le v<p$. The operator $D^p-\widetilde A_pD$ maps this chart ring into $p$ times itself. In $D^v(D^p-\widetilde A_pD)^uG(P,0)$ all the terms of order below $r$ vanish. The expression equals $D^rG(P,0)$ and is divisible by $p^u$. Thus the factorial costs at such primes sum to at most

$$
\sum_p\bigl(v_p(r!)-\lfloor r/p\rfloor\bigr)\log p
\le r\sum_p\frac{\log p}{p(p-1)}=O(r).
$$

At primes in $\mathcal B$, integrality gives loss at most $r\log p/(p-1)$ for $p\le r$, and no loss beyond $r$. At the finitely many excluded primes the fixed denominators, including those from $P$, and the factorial cost contribute at most $O(d+r)$. In total,

$$
\sum_p\log|b|_p\le r\sum_{\substack{p\le r\\p\in\mathcal B}}\frac{\log p}{p-1}+O(d+r).
\tag{IR12.5}
$$

## Archimedean saving and the lower limit

For the lattice uniformizing $(E,\omega)$ choose a lift $t_0$ of $P$. There are constants with $x(t)=\wp(t+t_0)+c_0$ and $z(t)=-\zeta(t+t_0)+c_1t+c_2$. With the Weierstrass sigma function $\sigma$, the entire function

$$
\left(\frac{\sigma(t+t_0)}{\sigma(t_0)}\right)^{2d}G(x(t),z(t))
$$

has leading coefficient $b$ at order $r$. Here $\sigma(t_0)\ne0$ because $P\ne O$. The maximum modulus on $|t|\le R$ has logarithm at most $\log H(G)+Cd(1+R^2)+O(\log(d+1))$. To see this, reduce $t+t_0$ to a fixed fundamental parallelogram. The functions $\sigma^2$, $\sigma^2\wp$, and $\sigma^2\zeta$ are bounded there, including at the removable poles. The sigma multiplier under translation by a lattice element has modulus at most $\exp(C(1+R^2))$ and the additive change of $\zeta$ is $O(1+R)$. The same bound then holds for each of $\sigma^2$, $\sigma^2 x$, $\sigma^2 z$ over the disk. Apply it to each monomial with enough factors of $\sigma^2$ to bring their total to $d$. [DLMF §23.2](https://dlmf.nist.gov/23.2)

Cauchy's estimate at $R=\sqrt{r/d}$ gives

$$
\log |b|\le -\frac r2\log(r/d)+O(r+d)+C\epsilon n\log d.
$$

Combine with the rational product formula and (IR12.5). For fixed $\epsilon$, $n\le r\le Kd^2$ gives $\log(r/d)=\tfrac12\log r+O_\epsilon(1)$ and $n/r\le1$. Consequently

$$
\sum_{\substack{p\le r\\p\in\mathcal B}}\frac{\log p}{p-1}
\ge (\tfrac14-C'\epsilon)\log r-O_\epsilon(1).
$$

For every sufficiently large real $X$ take $d=\lfloor\sqrt{X/K}\rfloor$, enlarging $K$ if necessary. Then $r\le X$ and $r\gg_\epsilon X$. Monotonicity transfers the inequality to the sum up to $X$, with $\log r=\log X+O_\epsilon(1)$. Send $X$ to infinity and then $\epsilon$ to zero to prove (IR12.1).

## A-analyticity and related results

For all sufficiently large $p$ take a smooth integral local parameter $s$ at $P$, for example $y-y(P)$ at a two-torsion point, and view the local leaf as the graph of $z(s)$. The coefficient of $s^p$ in $z(s)$ is $1/p$ times the coefficient of $s^{p-1}ds$ in $(x-m)\omega$. At a prime in $\mathcal B$ the latter is a unit, since the Cartier form in (IR12.3) is a nonzero constant times the nowhere vanishing form $\omega$. Adding an integral linear form to $z$ if necessary makes the linear graph coefficient a unit and leaves the coefficient of $s^p$ intact. The graph-size formula then bounds the local size by $p^{-1/(p-1)}$. The sum of the negative logarithms of these sizes diverges by (IR12.1). This violates the defining summability condition for A-analyticity. [Bost–Chambert-Loir, Proposition 3.5(2) and Definition 3.7](https://arxiv.org/pdf/math/0702593v3)

Bost's algebraization theory already gives a qualitative obstruction here: a nonalgebraic formal leaf with an entire complex uniformization cannot also satisfy his local size summability condition. Gasbarri's and Herblot's arithmetic-jet criteria are quantitative precedents. In particular Herblot Definition 3.5 uses the lower weighted density of **vanishing** $p$-curvature, Proposition 3.6 converts that density into the arithmetic-jet exponent, and Theorem 6.1 for one rational germ of Zariski closure dimension two and uniformization order two yields the same $1/4$ threshold for the **upper** weighted density of failure. To apply its order convention, use the projective closure of the affine chart $(x,y,z)$ and the entire homogeneous coordinates $[\sigma^3:\sigma^3x:\sigma^3y:\sigma^3z]$, evaluated along the trajectory. The factors have growth $\exp(O(1+R^2))$ by the same quasi-period estimates. They have no common zero because $y$ has a pole of order three at each lattice translate of infinity. The contact bound (IR12.4) together with the auxiliary-polynomial order $r\ge\lfloor\epsilon d^2\rfloor$ gives the lower-limit bound in (IR12.1). [Bost, Theorem 3.4 and §3.4](https://www.numdam.org/item/PMIHES_2001__93__161_0/) · [Gasbarri, Theorem 4.16 and Corollary 4.17](https://arxiv.org/abs/0811.3195) · [Herblot, §§3.1 and 6](https://arxiv.org/pdf/1204.6336v1). For a different use of local $p$-curvature bounds and size estimates, see [Tang, §§3–4](https://arxiv.org/abs/1412.7875v2) on rationality of solutions over the thrice-punctured projective line.

This rules out the rational nonvertical leaves of the universal vector extension as A-analytic inputs to the B-014 pilot. It leaves open the higher correlated constructions in BN-08 and the independent comparison problems in BN-03/07.
