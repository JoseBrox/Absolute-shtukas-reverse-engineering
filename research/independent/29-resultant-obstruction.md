# IR27 — A resultant obstruction and the exact degree in a genus-six family

BN-01 and BN-07. We test a proposed independent height inequality. We use the construction in C. Soulé, *On the abc conjecture*, [arXiv:2611.05217v2](https://arxiv.org/abs/2611.05217v2), §§3, 5, 6. The author's version-page notice identifies the false assertion that the root is effective at every exceptional point in Proposition 9. We compute the full correction and show that the required sign fails for every pencil satisfying the hypotheses below. We work geometrically over an algebraically closed field of characteristic zero. Degrees, numbers of points and lengths are geometric. They do not use a conjectural height estimate.

## 1. No positive difference of the required sign from any such pencil

Let $f:X\to Y$ be a smooth projective family of geometrically integral curves over a smooth projective connected curve. Let $L$ be a line bundle of positive fiber degree $d$. Suppose a rank-two bundle $E\hookrightarrow f_*L$ gives a pencil without base points on the geometric generic fiber. Then

$$
L^2\ \ge\ d\deg E .                         \tag{1}
$$

For a saturated inclusion the difference equals the length of the base scheme in $X$.

**Proof.** Saturate the inclusion on $Y$, which can only increase $\deg E$. Both $f_*L$ and the saturation are locally free because they are torsion-free on the smooth curve. The map $(f_*L)\otimes k(y)\to H^0(X_y,L_y)$ is injective for every $y$, by cohomology of multiplication by a uniformizer on the local family. Thus the evaluation section of $f^*(E^\vee)\otimes L$ vanishes on no full fiber. No horizontal divisor of zeros can occur by the generic hypothesis, and by integrality of the fibers no vertical divisor occurs either. Its zero scheme is empty or zero-dimensional on the smooth surface, of length

$$
\deg c_2(f^*E^\vee\otimes L)=L^2-L\cdot f^*c_1(E)=L^2-d\deg E .
$$

Here the top Chern class formula is the regular-section formula, for example Fulton, *Intersection Theory*, §14.1. This proves (1).

Equivalently the base-point resultant gives a nonzero morphism $(\det E)^d\to\langle L,L\rangle$ on $Y$. Locally on the base, use a frame of the saturated pencil. Neither section is identically zero on a fiber. On the finite flat zero divisor of one, the norm of the other is a regular section of the Deligne pairing by the divisor rule (Deligne, *Le déterminant de la cohomologie*). Its vanishing order is the local intersection length, by the determinant of multiplication on the finite flat scheme. On the generic fiber this symbol is unchanged by elementary shears, since adding a multiple of the first section to the second has no effect on that divisor. Scaling either section by a scalar scales the symbol by its $d$th power. These transformations give the determinant character to the power $d$. For the original pencil one composes with the determinant of the inclusion into the saturation.

Take the number field setting of Soulé's (28)–(36), and write $F$ for the point field and $D_F$ for its discriminant. With unnormalized arithmetic degrees, his Minkowski and intersection estimates would give on the indicated good locus

$$
-\widehat\deg\langle L,L\rangle_y
 \le -d\,\widehat\deg (\det E)_y+d\log|D_F|+O([F:\mathbf Q]).
$$

The degree needed to extract an upper height bound is $d\deg E-L^2>0$, impossible by (1). When $d=6$, $L^2=-20k$, even the non-strict proposed bound $\deg E\ge-3k$ contradicts (1). This sign obstruction survives finite base change and twisting by a line bundle from $Y$. In particular changing the pencil or the root in the smooth integral setting cannot repair the proposed height argument.

The resultant also yields an arithmetic inequality without the discriminant term. The nonzero morphism above has bounded local operator norms for continuous adelic metrics on the proper base, with bound one outside finitely many places after spreading it out. At any algebraic point $y$ off its zero set, the product formula gives

$$
d\,\widehat\deg (\det E)_y-\widehat\deg\langle L,L\rangle_y
       \le O([F:\mathbf Q]).
$$

This is already as strong as that particular consequence of Minkowski. The arithmetic comparison needed for a positive height estimate would have to involve additional information.

### 1.1. Arbitrary ranks and two different linear series

In fact let $E\subset f_*L$, $G\subset f_*M$ have arbitrary positive ranks, with fiber degrees $d=\deg L_y>0,\ e=\deg M_y>0$. Suppose over the geometric generic point there exists a pair, one section from each space, with disjoint zeros. Write $\mu_{\min}$ for the least Harder–Narasimhan slope on $Y$. Then

$$
L\cdot M\ \ge\ e\,\mu_{\min}(E)+d\,\mu_{\min}(G).
      \tag{1a}
$$

The same conclusion holds for any pair of filtration subbundles on which the resultant is nonzero. Thus enlarging the spaces of sections cannot give the opposite strict inequality by using their minimal slopes. On proper subspaces one must test nonvanishing again.

**Proof.** First take saturated spaces. On the product over $Y$ of the bundles of **lines** in $E,G$, the two universal sections have additional twists $\mathcal O(1,0)$, $\mathcal O(0,1)$. Their norm construction gives a section of the pullback of $\langle L,M\rangle$ twisted by $\mathcal O(e,d)$. Indeed the first zero scheme is finite flat of relative degree $d$ and the norm of the second section on that scheme commutes with base extension. Pushing down, and restricting the polynomial to the original spaces if necessary, gives a nonzero section of

$$
\langle L,M\rangle\otimes\operatorname{Sym}^e E^\vee
                      \otimes\operatorname{Sym}^d G^\vee .
$$

Filter the two symmetric powers using the Harder–Narasimhan filtrations of the original bundles. Locally these filtrations split, so the resulting graded pieces are sums of tensor products of symmetric powers of duals of semistable factors. Some graded summand has a nonzero section after the same line twist. List its positive exponents as $a_i$, the corresponding original semistable factors as $V_i$, and their ranks and slopes as $r_i,\mu_i$.

Here is a direct intersection proof of the required bound on this summand. On the fiber product of the bundles of lines in $V_i$ write $H_i$ for the respective hyperplane classes and $F$ for a fiber over $Y$. Each $H_i+\mu_i F$ is nef. On a horizontal curve this follows by normalizing the curve and applying the slope bound to its tautological line in the pulled-back $V_i$. For completeness, semistability survives these finite maps in characteristic zero. Otherwise pass to a Galois closure, where the unique maximal destabilizing subbundle is invariant. Its generic subspace descends by Galois descent. The saturation downstairs pulls back to the same subbundle by uniqueness of the saturated extension, contradicting semistability by scaling of degrees.

The graded section gives an effective class
$(L\cdot M)F+\sum_i a_i H_i$. Intersect with
$\prod_i(H_i+\mu_i F)^{r_i-1}$. The projective bundle formula gives $H_i^{r_i}=-r_i\mu_i F H_i^{r_i-1}$ and $F\prod_i H_i^{r_i-1}=1$ in degree. Thus $L\cdot M\ge\sum_i a_i\mu_i$, implying (1a). For a rank-two pencil the determinant argument in (1) retains both slopes even if the pencil is unstable.

## 2. Distribution of the effective exceptional roots

Write $D=Y_0$ of genus two, $C=Y_1$, and let $\chi:C\to D$ be the étale double cover with deck involution $\tau$, corresponding to $0\ne\eta\in J(D)[2]$. Let $Y$ be connected and finite étale of degree $k$ over $C$, with point $P=P(y)\in C$ and $Q=\chi(P)$. Use the two disjoint graphs of $P$ and $\tau P$ in $C\times Y$, with sum $\Gamma$, and a line bundle $\mathcal L$ with $2\mathcal L=\Gamma$ in additive notation. Denote its class on $C\times y$ by $\lambda$, so $2\lambda=\chi^*Q$. This is the data of Soulé §§5–6. Everything below holds on **each connected choice** of this cover and of the root.

There are unique distinct Weierstrass points $A,B\in D$ with $\eta=[A-B]$ up to order. Indeed the 15 unordered pairs give distinct nonzero classes by uniqueness of the hyperelliptic pencil and exhaust the 15 nonzero points of $J(D)[2]$. More generally if $[R-S]=\eta$ then $2R\sim 2S$, so both are Weierstrass. From $\chi_*\mathcal O_C=\mathcal O_D\oplus\eta$,

$$
h^0(C,\chi^*Q)=1+h^0(D,Q+\eta)
     =\begin{cases}2&Q=A,B,\\1&\text{otherwise}.\end{cases}
$$

Thus $C$, of genus three, is hyperelliptic. Write $H$ for its hyperelliptic class. The exceptional points are exactly those with $Q=A,B$, numbering $4k$ on $Y$. An effective $\lambda$ is a point $W$ with $2W\sim P+\tau P$. Since $P\ne\tau P$, this implies $Q=A,B$ and $W$ is Weierstrass on $C$. Among the 64 square roots of $H$, exactly eight are effective.

Here is the count **on each connected component**, without averaging components. Put

$$
T=\chi^*(J(D)[2]),\qquad U=(\chi^*J(D))[2].
$$

The kernel of $\chi^*:J(D)\to J(C)$ is $\{0,\eta\}$, by the same direct image formula for degree-zero classes. Hence $|T|=8, |U|=16$. The cover of $D$ of pairs $(Q,\lambda)$ with $2\lambda=\chi^*Q$ is finite étale and has monodromy group of translations $T$ in each fiber. To check this, choose one root $\lambda_A$ above $A$. Lift a path from $A$ by taking a half $v$ of $[Q-A]$ in $J(D)$, starting at zero, and using $\lambda_A+\chi^*v$. The loops act on halves by the full group $J(D)[2]$ since Abel–Jacobi induces a surjection on integral first homology by construction of the Jacobian. This calculation may be made over $\mathbf C$ after descent to a finitely generated field. The connected image of $Y$ covers one component of degree eight, with multiplicity $2k/8=k/4$ over each point, because both covers of $D$ are étale. Over $A$ we obtain one $T$-coset. Over $B$ we obtain its translate by $\chi^*v$ with $2v=\eta$. This translation belongs to $U\setminus T$, since the kernel of $\chi^*$ is killed by two. Together the two fibers give one $U$-coset, with the same multiplicities.

The function $\lambda\mapsto\tau^*\lambda-\lambda$ on the 64 roots is constant on every $U$-coset. It takes four distinct values on the eight Weierstrass roots, one value on each of the four pairs $\{W,\tau W\}$. Indeed $\tau$ is fixed-point-free and preserves the Weierstrass set, and distinct unordered Weierstrass pairs have distinct nonzero differences by uniqueness of the hyperelliptic pencil. Since there are exactly four cosets, each contains exactly two effective roots. Consequently

$$
\#\{y:h^0(\lambda)>0\}=2(k/4)=k/2 .                         \tag{2}
$$

This is only one eighth of the exceptional points. The other $7k/2$ exceptional points have ineffective root.

## 3. Exact torsion lengths and the corrected degree

Let $p:C\times Y\to Y$, let $\rho:X\to C\times Y$ be the double cover branched along $\Gamma$ defined by $\mathcal L$, and let $f=p\rho$. Put $B_X=\rho^*\Gamma$ and $L=\omega_{X/Y}-B_X=\rho^*(K_C-\mathcal L)$, where classes on $C$ are pulled back to the product. From $\rho_*\mathcal O_X=\mathcal O\oplus\mathcal L^{-1}$,

$$
Rf_*B_X=Rp_*\Gamma\oplus Rp_*\mathcal L .
$$

Thus $h^0(B_{X,y})$ equals 1 at ordinary points, 2 at exceptional points with ineffective root, and 3 at those with effective root. The corresponding values of $h^0(L_y)$ are 2, 3 and 4 by Riemann–Roch in genus six.

We justify that these jumps each contribute exactly their dimensions to the torsion length. Over a smooth one-dimensional base, the jump in dimension of sections counts the number of torsion elementary divisors in $R^1p_*$, and an extra section failing to lift to the first-order thickening has elementary exponent one. Indeed, over the DVR a two-term free model is a direct sum of free terms and maps $t^a:\mathcal O\to\mathcal O$. In a summand with $a>0$, its special-kernel generator lifts modulo $t^2$ precisely when $a>1$.

* For $\Gamma$, the torsion is that of the cokernel of the boundary from the two polar principal parts to $H^1(C,\mathcal O_C)\otimes\mathcal O_Y$. Its dual map is evaluation of $H^0(C,K_C)$ at $P,\tau P$ by the residue form of Serre duality. In a finite hyperelliptic coordinate $x$ at the exceptional images, the two rows are units times $(1,x,x^2)$ at $P$ and $\tau P$. The minors have common vanishing order exactly one. Indeed the induced involution on the hyperelliptic quotient $\mathbf P^1$ is nontrivial, since the hyperelliptic involution is not free. At a fixed point its derivative is $-1$. Neither $P$ nor $\tau P$ is Weierstrass at an exceptional pair, since they are distinct and conjugate. Hence $x(P)-x(\tau P)$ vanishes simply, using also that $Y\to C$ is étale. This gives total torsion length $4k$.
* At a point with $\lambda=W$ effective, a first-order lift of the unique section would induce a deformation of its simple zero, and thus the tangent of $\lambda:Y\to\operatorname{Pic}^1(C)$ would be in the Abel tangent at $W$. Equivalently, the obstruction to lifting the section is cup product of its class with the line-bundle deformation, whose kernel is the image of the connecting map from $\mathcal O_C(W)|_W$ in $H^1(C,\mathcal O_C)$. This line is dual to evaluation of canonical differentials at $W$. The tangent of $\lambda$ is nonzero and $\tau$-invariant, since twice it is the tangent of $\chi^*[Q]$, where $Y\to D$ is étale and $\chi^*$ has finite kernel. The Abel tangent at $W$ pairs nontrivially with the anti-invariant differential. Indeed this differential comes from $H^0(D,K_D+\eta)$, with divisor $A+B$ since $K_D\sim 2B$. Upstairs its zeros are precisely the four points over $A,B$, none of them Weierstrass. Thus the extra section does not lift modulo $t^2$. The torsion has length one at each effective root, totaling $k/2$ by (2).

The direct image $f_*B_X$ is trivial of rank one. The $\mathcal L$ summand has no generic sections, and the canonical section of $\Gamma$ is nonzero on every fiber. For the degree calculation use Grothendieck–Riemann–Roch on the product (Fulton, *Intersection Theory*, §15.2). The two graphs are disjoint, each with square $-4k$ and intersection $4k$ with $K_C$. Thus $\Gamma^2=-8k, K_C\cdot\Gamma=8k$. For $M=\Gamma,\mathcal L$, respectively,

$$
\deg Rp_*M=(M^2-K_C\cdot M)/2=-8k,\ -3k .
$$

Relative Serre duality identifies $f_*L$ with the dual of the torsion-free quotient of $R^1f_*B_X$. Consequently

$$
\boxed{\deg f_*L=-11k+4k+k/2=-13k/2 .}                       \tag{3}
$$

Also $d=6$ and $L^2=2(K_C-\Gamma/2)^2=-20k$, so the gap $L^2-6\deg f_*L$ equals $19k$.

## 4. Generic base-point freeness for the fixed family

For completeness the generic pencil is free of common zeros on each component, without picking a different covering over each base point. Take $P$ Weierstrass on $C$, let $P'=\tau P$, also Weierstrass and distinct, and take any root $2\lambda=P+P'$. This is not exceptional. There are no sections of $\lambda+P$. Otherwise twice the divisor of one would belong to $|H+P+P'|$. This linear system equals $P+P'+|H|$, since it contains the indicated pencil and has dimension one by Riemann–Roch and $P+P'\not\sim H$. It contains no doubled divisor, as that would require $P+P'\in|H|$. The assertion for $\lambda+P'$ follows as well.

The two sections of $L_y$ come from the unique sections of $K_C-\lambda$ and $K_C-P-P'$, the latter multiplied by the tautological ramification section upstairs. Its zeros lie only over $P,P'$, since $K_C-P-P'\sim P+P'$. The former section is nonzero there by Riemann–Roch and the vanishing just proved. Thus this pencil is base-point-free, and the complete direct image specializes to it since the rank is two here. Properness and openness give generic base-point freeness. Formula (1) now identifies $19k$ with the exact base-scheme length on the total space.

## 5. Where the common zeros occur

The calculation also separates the contributions on the double cover. Write $\iota$ for the hyperelliptic involution of $C$, $F$ for a fiber of $p$ and $R$ for the ramification divisor of $\rho$. By the same relative duality and torsion computations the two line bundles

$$
A_1=p_*(K_C-\mathcal L),\qquad A_2=p_*(K_C-\Gamma)
$$

have degrees $-5k/2$ and $-4k$. Their evaluations cut out divisors $U_1,U_2$ on the product, numerically $K_C-\mathcal L+(5k/2)F$ and $K_C-\Gamma+4k F$. Neither contains a whole fiber. Thus $U_2$ is exactly the sum of the graphs of $\iota P,\iota\tau P$, as follows on the generic fiber from $K_C\sim 2H$. The two evaluation divisors on $X$ are $\rho^*U_1$ and $\rho^*U_2+R$. Their intersection splits into contributions

$$
2 U_1\cdot U_2=2k,\qquad U_1\cdot\Gamma=17k.
$$

In fact $U_1$ meets $U_2$ exactly in the two points over each effective exceptional root, simply. Indeed at such a point of $Y$ the specialized generator of $A_1$ lifts to first order. Multiplied by the section of $\lambda=W$, it gives a canonical form annihilating the deformation of $\lambda$, by the cup-product description of the obstruction. The annihilator is exactly the hyperplane of forms vanishing at $P$ and $\tau P$. To see this, twice that tangent is the sum of the Abel tangents of the moving $P,\tau P$. On invariant forms the evaluations along these tangents agree, and on anti-invariant forms both vanish by §3. Since $W$ is distinct from those two points, the generator itself vanishes at both. They form the fiber of $U_2$ there. This already accounts for all $2(k/2)=k$ intersections, so there are no others and all have multiplicity one. The two displayed contributions upstairs can share support.

**Scope.** Formula (3) corrects the degree in this family. Formula (1) excludes the requisite sign in every smooth integral pencil of the stated kind. The generalization (1a) tests the two-space argument with minimal slopes. These results leave open arithmetic comparisons using information beyond the indicated resultant. In particular they supply no independent Hodge lower-size estimate or proof of weak abc.
