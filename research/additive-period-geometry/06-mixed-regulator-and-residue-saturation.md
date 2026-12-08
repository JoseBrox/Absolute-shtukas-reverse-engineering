# AP11–AP13 — A mixed elliptic–Tate regulator on the rational base and sublinear residue saturation

**Status:** AP11 uses a published motivic regulator, identifies its two published presentations, and proves explicit bounds in the stated real and ordinary local metrics. AP12–13 give elementary residue and global lattice estimates independent of abc. There is no new number-field discriminant, and there is a genuine sublinear estimate for one globalization operation. This is not yet a controlled all-place comparison to the AP4 Hodge line. Independent review and literature priority checks of the elementary refinements pending.

Throughout let $a+b=c$ be a primitive positive triple, $x=a/c$, $s=1-x=b/c$, $h=\log c$, $R=\operatorname{rad}(abc)$, and $S$ the set of primes dividing $R$ (including 2). The elliptic curve in AP4 is isomorphic over $\mathbb Q$ to
$$
C_x:\quad v^2=u(1-u)(1-xu)
$$
by $u=1/z,\ v=y/z^2$ from $y^2=z(z-1)(z-x)$. This changes neither the base field nor the stable Hodge line.

## AP11a. A genuine regulator, not the cup-square of a point class

Use Masanori Asakura's symbol
$$
f=\frac{v+1-u}{v-1+u},\qquad
g=\frac{(1-u)^2}{u^2(x-1)},\qquad
\xi_x=\{f,g\},\qquad \beta_x=2\xi_x .
$$
The symbol is (5.1) of Asakura, [Regulators of K2 of hypergeometric fibrations](https://doi.org/10.1007/s40993-018-0116-z), Research in Number Theory 4 (2018), article 22. It is not a new motivic class. We work in the rational Adams weight-two part of $K_2$ (equivalently the unramified rational Milnor-symbol description for the smooth curve); the factor 2 clears the elementary sign residues.

Here is an explicit integral-support check. At the zeros or poles of $f$ away from $u=1$, the equation $v=\pm(1-u)$ gives $xu^2-2u+1=0$, so $g=-1$. At $u=1$ the quotient $f$ extends with value 1 (use $v$ as parameter) and $g$ vanishes. At $u=0$, $f$ has value $-1$ and $g$ has a pole. At infinity $f$ has value 1 and $g$ is a unit. Thus every horizontal tame symbol is a sign, and the doubled symbol has trivial horizontal residues. Over $\mathbb Z[1/R]$ the smooth projective cubic model has good reduction: $2,x,1-x$ are units. The two roots of $xu^2-2u+1$ form a finite étale divisor (discriminant $4(1-x)$ is a unit) avoiding $u=0,1,\infty$; the two choices of $v=\pm(1-u)$ are disjoint there. Consequently the supports just listed are disjoint regular horizontal divisors and the two functions have no generic vertical valuation. This also supplies the integral-support calculation over this base. More explicitly, on the complement of the horizontal divisors the two functions are units; the $K$-theory localization boundary for the product of units along each regular divisor is the tame-symbol unit in $K_1$ of that divisor. The above identities hold over the indicated base, so the doubled product has zero boundary and admits a $K_2$ lift on the model by localization and dévissage. We use its rational weight-two generic fiber; no assertion about an integral Adams projector or the canonical choice of the lift is needed.

This is a mixed elliptic–Tate extension through motivic degree two rather than the weight-one point extensions of AP7–9. The real regulator realizes the class in Deligne cohomology, with the mixed Hodge extension of the trivial object by $H^1(C_x)(2)$ (weight $-3$), not by an even-weight Tate object. Asakura's 2023 construction below supplies the corresponding filtered Frobenius/connection extension in the syntomic realization. Over the family the symbol has nonzero logarithmic differential:
$$
d\log f\wedge d\log g=-\frac{du}{v}\wedge\frac{dx}{x-1}.
$$
The sign here uses the displayed order of the functions and the usual exterior product; reversing a convention changes nothing in the nonvanishing argument. To check it, write $A=1-u$, $P=u(1-u)(1-xu)=v^2$. The coefficients of $v\,d\log f$ in the $u,x$ directions are $(-AP_u-2P)/(P-A^2)$ and $-AP_x/(P-A^2)$; those of $d\log g$ are $-2/(1-u)-2/u$ and $-1/(x-1)$. Their determinant is $-1/(x-1)$. Restricting to a fixed rational fiber does not retain the nonzero base differential. In particular this is not an arithmetic Kodaira–Spencer map over $\mathbb Q$.

## AP11b. Uniform nonvanishing and Archimedean norm in a specified real regulator realization

In the cycle normalization of Asakura 2018, §5.1, Theorem 5.2, his real regulator for $0<x<1$ is
$$
r_\xi(x)=-\log16+\log s+\sum_{n\ge1}\frac{A_n}{n}s^n,\qquad
A_n=\frac{\binom{2n}{n}^2}{16^n}.
$$
This is the coefficient expansion of his hypergeometric expression. We use exactly that cycle normalization, not an asserted identification with the Faltings metric. The quotient $A_{n+1}/A_n=((2n+1)/(2n+2))^2$ proves by induction that $0<A_n\le1/(n+1)$: the comparison ratio is $(n+1)/(n+2)$ and the former ratio is at most the latter. Hence $0<\sum A_n s^n/n<1$. Since $-\log s=\log(c/b)\le h$, we obtain
$$
|\log s|+\log16-1\le |r_\xi(x)|\le|\log s|+\log16\le h+\log16 .
$$
In particular $\beta_x$ is a nonzero rational class on **every** fiber in the positive rational locus, and its real regulator has log-positive norm $O(\log(2+h))$ when the target real coordinate has the ordinary absolute value. No conjecture about $L(E,2)$ is used. Differentiating the absolutely locally convergent series gives the coupled hypergeometric derivative $dr_\xi/dx=-F(s)/s$, where $F(T)=\sum_{n\ge0}A_nT^n$.

## AP11c. Identifying the published syntomic symbol and bounding its ordinary quotient

For the precise common-class comparison use Asakura, [New p-adic hypergeometric functions and syntomic regulators](https://doi.org/10.5802/jtnb.1250), JTNB 35 (2023), pp. 393–451: Definition 3.1, Theorem 3.3 and Corollary 3.4 (pp. 409–410), §4.4 (4.24), §4.6 (4.44), (4.47), (4.48), Theorem 4.18 and Corollary 4.19 (pp. 443–444). We checked these statements and the symbols directly. The $N=2$, $A=B=1$ Gauss-type quotient is the degree-two morphism from the smooth compactification of
$$
(1-X^2)(1-Y^2)=s,\qquad
\rho^*u=X^{-2},\quad \rho^*v=X^{-1}(1-X^{-2})Y.
$$
It is defined over the original base and the involution is $(X,Y)\mapsto(-X,-Y)$. It is étale over the smooth base after inverting 2 (the quotient construction in the cited §4.6). This is a covering of the **curve**, not a ground-field extension to obtain a point. It gives no extra number-field discriminant.

The pullbacks are
$$
\rho^* f=(Y+X)/(Y-X),\qquad \rho^*g=-(1-X^2)/(1-Y^2).
$$
In rational Milnor $K_2$ one has the exact identity
$$
\rho^*\{f,g\}
=\{(X-1)/(X+1),(Y-1)/(Y+1)\}.
$$
To see this, set $A=X-1$, $B=X+1$, $C=Y-1$, $D=Y+1$. Discard signs, which yield 2-torsion. The Steinberg relation gives $\{U-V,U/V\}=\{V,U\}$ modulo this torsion. Applying it to the differences $X+Y=A-(-D)=B-(-C)$ and $X-Y=A-C=B-D$, the left side expands to
$\{D,A\}+\{C,B\}-\{C,A\}-\{D,B\}=\{A/B,C/D\}$.
Both are unramified rational classes on the curve; the rational weight-two description injects into the function field by localization (the relevant weight-one part of $K_2$ of the closed residue fields vanishes). The proper pushforward of the right side is therefore $2\xi_x=\beta_x$, by the degree-two pullback/pushforward identity. Thus the syntomic formula for Asakura's pushed Gauss class is a formula for the same nonzero class used in AP11b, not an unrelated hypergeometric series. In his notation $\nu_1=\nu_2=-1$ and $\omega_1=\rho_*\omega_{1,1}=2\,du/v$, since $\rho^*(du/v)=2\,dX/((1-X^2)Y)=\omega_{1,1}$.

Let $p\notin S$ be a good ordinary prime, $H_p(T)=\sum_{0\le n<p}A_n T^n$. The ordinary condition is $H_p(s)\not\equiv0\bmod p$. Indeed the mod-$p$ Hasse polynomial of the Legendre curve with parameter $s$ is, up to a sign, $\sum_{n=0}^{(p-1)/2}\binom{(p-1)/2}{n}^2s^n$, obtained by extracting the coefficient of degree $p-1$ in the cubic raised to $(p-1)/2$. This equals $H_p(s)$ modulo $p$; the terms beyond $(p-1)/2$ vanish. The curves with parameters $s$ and $1-s$ are quadratic twists under $z\mapsto1-z$, which preserves ordinary reduction.

Take the base Frobenius lift $\sigma(T)=s^{1-p}T^p$, fixing the point $s$. Its coefficient $k=s^{1-p}$ lies in $1+p\mathbb Z_p=1+2p\mathbb Z_p$ since $p$ is odd. The Dwork prime of $1/2$ is again $1/2$. In Asakura's definition, the logarithmic-type function in this case is $\mathcal F^\sigma=G^\sigma/F$, with
$$
G^\sigma(T)=2(\psi_p(1/2)+\gamma_p)-p^{-1}\log k+
\sum_{n\ge1}\frac{A_n-\mathbf1_{p\mid n}\,k^{n/p}A_{n/p}}{n}T^n.
$$
The absent term when $p\nmid n$ is zero. Lemma 3.2 and Theorem 3.3/Corollary 3.4 give an actual integral continuation in the $p$-adically completed ring with $H_p$ inverted. The hypotheses here are satisfied. In particular $\mathcal F^\sigma(s)\in\mathbb Z_p$ (the cited Witt-coefficient result descends here since the coefficients and point are rational over $\mathbb Q_p$). Corollary 4.19, with $p>2=N$, yields for the cup pairing $Q$ and any nonzero unit-root vector $e_{\rm unit}$
$$
\frac{Q(\operatorname{reg}_{\rm syn}(\beta_x),e_{\rm unit})}
     {Q(du/v,e_{\rm unit})}=2\mathcal F^\sigma(s).
$$
Only this projected regulator is bounded by the formula. Its denominator is nonzero and the quotient admits an intrinsic integral interpretation: let $\Lambda=H^1_{\rm dR}(C_{x,\mathbb Z_p}/\mathbb Z_p)$ with its smooth proper integral lattice and let $V_0$ be the crystalline unit-root line after comparison. The mod-$p$ Frobenius factors through $H^1(\mathcal O)$, has rank one, and is nonzero on that quotient by ordinarity. Thus the saturated unit-root lattice reduces to a line distinct from the Hodge line: take a primitive integral eigenvector with unit eigenvalue, so its reduction is a nonzero Frobenius eigenvector, not in the Frobenius kernel. The two lines give a direct sum over $\mathbb Z_p$. The quotient of $\Lambda$ by its saturated unit-root lattice is generated by the image of $du/v$ (2 is a unit). Hence with the quotient lattice norm the projected syntomic regulator of $\beta_x$ has norm at most one. This argument uses the actual good integral de Rham lattice and no height-dependent rescaling.

Section 4.6 also supplies the filtered Frobenius connection extension by $H^1(2)$ on the smooth p-adic base, before the unit-root projection. It is genuinely outside AP9's ordinary cup-square of one elliptic point class. **Limit:** neither the full unit-root component nor the supersingular quotient, bad-place comparisons or the change to a common Archimedean Hodge norm has been controlled here. No nonvanishing of every p-adic projected regulator is asserted, and we have not identified the regulator with AP10's formal q-jet system.

## AP12. Exact arithmetic residue depth at the cusp x=1

At an odd prime $p\mid b$, put $e_p=v_p(b)>0$. Since $a,c$ are units, $v_p(1-x)=e_p$. The original cubic model has special fiber $v^2=u(1-u)^2$, a generically smooth irreducible nodal cubic. At the generic point the model is regular with uniformizer $p$; its residue field is $\mathbb F_p(r)$, $r=v/(1-u)$, with $u=r^2$. Thus the normalization of this component is the projective $r$-line. For this component $v_p(f)=0$, $v_p(g)=-e_p$, $\bar f=(r+1)/(r-1)$.

Use the tame-symbol convention $\partial\{f,g\}=(-1)^{v(f)v(g)}f^{v(g)}/g^{v(f)}$ in the residue field. It follows that
$$
\partial\beta_x=\left(\frac{r+1}{r-1}\right)^{-2e_p},\qquad
\operatorname{div}(\partial\beta_x)=2e_pD_p,\quad
D_p=[1]-[-1].
$$
The divisor $D_p$ is primitive, because the two points are distinct at odd $p$. This is an exact depth calculation, independent of any norm or conjecture. The rational class $\beta_x/e_p$ has residue divisor $2D_p$; this removes the depth, without passing to a field where an elliptic point exists. This assertion concerns the indicated component (also its strict transform under regularization), not all components of a resolved bad fiber or a canonical logarithmic syntomic comparison. A single rational scalar cannot normalize unequal nonzero depths to the same constant simultaneously.

## AP13a. Sharp sublinear common denominators for depth normalization

For an arbitrary primitive positive triple set
$$
M=\operatorname{lcm}_{p\mid abc}v_p(abc),\qquad
M_b=\operatorname{lcm}_{p\mid b,\ p\text{ odd}}v_p(b)
$$
with empty lcm 1. Then
$$
\boxed{\log M_b\le\log M\ll\sqrt{1+h}.}
$$
This is an independently proved upper bound for the common saturation of all rational depth divisions. It is uniform over all primitive positive triples (including $a=1$, arbitrarily high prime powers and the exceptional abc families). No abc inequality is used.

**Proof.** Write $H=\log(abc)\le3h$ and $e_p=v_p(abc)$. We have $\sum e_p\log p=H$ and $E=\max e_p\le H/\log2$. Set $K=\max(3,\lceil\sqrt{H+1}\rceil)$. The contribution to the lcm from all $e_p\le K$ is bounded by $\log\operatorname{lcm}(1,\ldots,K)=O(K)$ by Chebyshev's bound. For $e_p>K$ with $p\le K$, the lcm is bounded by their product, so its log is at most $\pi(K)\log E=O(K)$ using $\pi(K)=O(K/\log K)$ and $\log E=O(\log K)$. For $e_p>K$ and $p>K$, each uses more than $K\log K$ of the sum $H$, so the number is at most $H/(K\log K)$; their product contributes at most this times $\log E=O(H/K)$. Adding proves the claimed absolute bound. QED.

The square-root exponent cannot be uniformly improved for this normalization: take $a=1$, $b=\prod_{3\le p\le K}p^p$, $c=b+1$. Then $\log M_b=\sum_{3\le p\le K}\log p\asymp K$ by Chebyshev, whereas $h\le K\sum_{3\le p\le K}\log p+\log2\ll K^2$. Consequently $\log M_b\gg\sqrt h$ along this infinite family. This statement is sharp for this common denominator, not for the actual AP4 globalization loss, which is not yet identified.

## AP13b. A global rational residue comparison with nonnegative source slope

The real nonvanishing in AP11b makes $U=\mathbb Q\beta_x$ a genuine rational line in the rational motivic group. Take the original lattice $U_0=\mathbb Z\beta_x$ and the real norm $\|\beta_x\|=1$. These are specified directly from the symbol and are independent of any target Hodge metric or height deficit; they are not a claim about a canonical integral motivic lattice. The smallest common enlargement containing all depth divisions $\beta_x/e_p$ for the odd primes dividing $b$ is
$$
U_{M_b}=M_b^{-1}\mathbb Z\beta_x.
$$
Indeed common denominators must be multiples of every $e_p$, and the rational subgroup generated by $1/e_p$ is exactly $M_b^{-1}\mathbb Z$ if the set is nonempty (include 1 in every case). The index is $M_b$. With finite model metrics the Arakelov degree, hence the minimum quotient slope of the line, is $\log M_b\ge0$. On a map previously integral at a finite place $v$, replacing $U_0$ by this larger lattice costs at most $v_p(M_b)\log p$ in log-positive operator norm. Summing the additional cost over **all** primes gives precisely the universal budget $\log M_b$, not $\sum_{p\mid b}\log e_p$ and not $\log b$. One can use $M$ instead if all contact depths are to be included formally.

There is an actual nonzero global comparison of rational vector spaces whenever $b$ has an odd prime divisor:
$$
U\longrightarrow V=\bigoplus_{p\mid b,\ p\ {\rm odd}}\mathbb Q D_p,\qquad
\beta_x\longmapsto (2e_pD_p)_p .
$$
It collects the divisors of the actual residue symbols of AP12. Endow $V$ with the primitive divisor basis as finite lattice and its orthonormal Euclidean metric at infinity. On $U_0$ the map is integral at every finite place. Its infinite norm is $2(\sum e_p^2)^{1/2}\le2h/\log2$. With source $U_{M_b}$ its total positive log norm is therefore at most
$$
\boxed{\log M_b+\log^+(2h/\log2)=O(\sqrt{1+h}+\log(2+h)).}
$$
If the index set is empty the residue map is zero, and this nonvanishing statement is not applied. The motivic class itself remains nonzero by AP11b. This is a global comparison to a divisor vector space of degree zero, not to the negatively metrized AP4 Hodge target.

Moreover the **same saturated source** works for all the ordinary quotient regulator maps of AP11c: on it their finite log-positive norms sum to at most $\log M_b$, since the original maps on $U_0$ are integral. The real regulator norm is unchanged at infinity and has log-positive norm at most $\log(2h+2\log16)$. This yields a simultaneous sublinear budget for these specific realizations. It does not turn them into one rational map to a common adelic Hodge line; the targets and comparison isomorphisms are different. It also does not bound the missing bad-fiber or supersingular realization norms. In particular the nonnegative slope of this explicitly chosen source cannot be combined with AP4 unless a nonzero morphism to its actual target, with independently proved metric bounds, is constructed.

## Significance and next lemma

There is now a concrete arithmetic motivic test object on the original rational base with no extra discriminant, a published mixed elliptic–Tate Frobenius/connection realization, uniform real nonvanishing, independent ordinary-quotient integrality, and a sharp sublinear cost for globalizing its depth-divided residue directions. This is an actual partial globalization milestone; it is not merely another obstruction. The underlying regulator is established work of Asakura, and the elementary common-saturation estimate does not identify a new absolute category or prove an abc-type inequality.

The missing lemma is to transport this saturated source through an actual common logarithmic/absolute comparison to a nonzero AP4 Hodge map, controlling the remaining finite and infinite losses. In particular (i) extend the residue calculation to all required charts and the complete log-crystalline/syntomic modification at the bad places, (ii) control the supersingular and unit-root components without dividing by the Hasse invariant there, (iii) identify a weight-changing operation (the regulator is an extension, not a pure Hodge morphism) with an independent comparison to the stable metric, and (iv) establish the true all-place combined slope/norm budget. A proof of AP13 cannot simply be substituted for that budget.
