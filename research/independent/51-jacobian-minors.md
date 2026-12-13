# IR49 — A Jacobian estimate sufficient for logarithmic Vojta

This note reduces a global upper bound for logarithmic cotangent determinants to an estimate involving only homogeneous polynomials and their first derivatives. The direction needed for a proof is **from the polynomial estimate to Vojta**. The polynomial estimate is open. We prove the reduction, a quantitative projection lemma used in it, and some unconditional cases.

The main arithmetic input to the reduction is [IR48](50-one-coordinate.md). It allows the compact geometric problem to be posed on a rational variety of just one greater dimension, with rational points still rational. We use [IR47](49-logarithmic-lines.md) for the meaning of the determinant and the field term.

## 1. The estimate

Use absolute logarithmic projective height $h$ with maximum norms. Fix $r=n+1\ge2$ and a column of $r+1$ integral homogeneous forms

$$
G=(G_0,\ldots,G_r)^{\mathsf T}\quad
              \text{in }X_1,\ldots,X_r,\qquad \deg G_i=l>0 .
$$

Zero components of a homogeneous presentation are allowed. Assume the $(r+1)\times r$ matrix $J_G=(\partial G_i/\partial X_j)$ has rank $r$ over the function field. Write $W_G(x)$ for its vector of signed maximal minors. Where these are nonzero as a vector, they give the normal to the tangent hyperplane of the parametrized cone. Euler's identity gives $J_G(x)x=lG(x)$.

**Open estimate $\mathrm J_{\mathbf Q}(n)$.** For every such list and every $\varepsilon>0$, there is a proper closed subset of $\mathbf P^n$ outside which

$$
h(W_G(x))\le r h(G(x))+\varepsilon h(x)+O(1)
                                 \qquad (x\in\mathbf P^n(\mathbf Q)).       \tag{1}
$$

The locus and constant may depend on $G,\varepsilon$. Indeterminacies and the rank-drop locus can be included. There is also an all-degree version $\mathrm J_{\rm alg}(n)$, using the **same integral forms**, in which $x\in\mathbf P^n(F)$ ranges over every number field and the final term is

$$
O\left((1+\delta_F)\log^b(2[F:\mathbf Q])\right),           \tag{2}
$$

with some $b\ge0$ independent of $F,x$. Here $\delta_F=\log|\operatorname{disc}F|/[F:\mathbf Q]$. A finite number of applications of (2) may use the largest exponent, after adjustment of constants.

For orientation, if $x$ is a primitive integer vector and $A,B$ are the positive greatest common divisors of the entries of $G(x),W_G(x)$, respectively, then (1) is exactly

$$
\log\frac{A^r}{B}
       +\log\frac{\|W_G(x)\|_\infty}{\|G(x)\|_\infty^r}
                  \le\varepsilon\log\|x\|_\infty+O(1).                   \tag{3}
$$

Both terms matter. The second can be positive near an archimedean base point. The primitive integer convention suffices in (3) since both sides are invariant under sign.

**Theorem IR49.1.** The following implications hold with the qualitative exceptional sets of the statement release.

1. $\mathrm J_{\mathbf Q}(n+1)$ implies the logarithmic Vojta inequality on **rational points** of every smooth proper $n$-fold over $\mathbf Q$.
2. $\mathrm J_{\rm alg}(n+1)$ implies the **all-degree** logarithmic inequality on every smooth proper $n$-fold over any number field. The error has the form (2) and the coefficient of the truncated count is one.
3. Conversely the respective empty-boundary inequalities in dimension $n$ imply (1) or its all-degree version in dimension $n$. One only needs smooth projective varieties birational to projective space.

The first assertion is an input to a separate passage from rational points to points of bounded degree with a single discriminant. The present theorem alone does not give that passage. None of the implications here controls the tower of exceptional equations in the explicit part of the release.

## 2. Passing from many coordinates to one more row than columns

We prove a uniform projection lemma. It is important to control the **sum over places**. Choosing projections in general position at a single place does not control how often they lose rank at distinct primes.

Let $N\ge r+1$, let $w$ be the Plücker point of an $r$-plane in $\overline{\mathbf Q}^N$, and fix one such point $w_0$. There is an integral polynomial matrix $A(t)$ of size $(r+1)\times N$, a nonzero homogeneous polynomial $\mathcal R(w)$ with $\mathcal R(w_0)\ne0$, and a constant $C_0$ such that, for every fixed finite set $I$ of distinct integers,

$$
\sum_{j\in I}\left(h(w)-h\big((\textstyle\bigwedge^r A(j))w\big)\right)
                 \le C_0 h(w)+O_I(1)                               \tag{4}
$$

on $\mathcal R(w)\ne0$. Here $C_0$ is independent of $I$. In particular one of the projections loses at most $C_0 h(w)/|I|+O_I(1)$. The assertion is independent of the field of definition of $w$.

**Construction.** Work with homogeneous entries of degree $e$ in two parameters $s,t$, taking $e+1\ge\binom Nr$, and set $b=re$. Write

$$
P_w(s,t)=(\textstyle\bigwedge^r A(s,t))w .
$$

Choose the coefficient map $w\mapsto P_w$ injective on the whole exterior space. This is a nonempty open condition. At $\binom Nr$ distinct parameters one can prescribe matrices that respectively select the $r$ coordinate rows of each minor in the first $r$ output positions. Interpolation gives all these prescriptions simultaneously.

Independently, require that the resultant of the first and last maximal minors at $w_0$, viewed as binary forms of degree $b$, be nonzero. This is another nonempty open condition. On the given plane use a bidiagonal matrix with $s^e$ on the diagonal and $t^e$ just below it. The extreme minors are $s^b,t^b$ up to sign. Both open conditions hold simultaneously for some rational coefficient matrix by density in affine space, even for algebraic $w_0$. Clear denominators. Use these two components to define their resultant $\mathcal R(w)$, homogeneous of degree $2b$ in $w$. Use $A(j)=A(1,j)$.

**Height proof.** Use maximum norms over a common number field, and normalize local weights for the product formula. At a place $v$ put

$$
D_v=2b\log\|w\|_v-\log|\mathcal R(w)|_v .
$$

All local constants below are bounded by logarithms of fixed adelic factors, zero at almost all underlying rational primes, with normalized sum bounded uniformly over field extensions. The resultant identity (equivalently the adjugate of the Sylvester matrix applied to $s^{2b-1}$) gives

$$
\log\|w\|_v-\log\|P_w(1,j)\|_v\le D_v+O_{I,v}(1).
$$

Indeed the coefficients multiplying the two minors have degree $2b-1$ in $w$. Also $D_v\ge-O_v(1)$. For **any** $b+1$ distinct $j$'s in $I$, interpolation of every component of $P_w$, followed by a fixed left inverse to the coefficient map, gives

$$
\|w\|_v\le C_{I,v}\max_j\|P_w(1,j)\|_v .
$$

Take the maximum constant over the finitely many subsets. At most $b$ of the losses can exceed $\log C_{I,v}$. Hence their total is at most $b D_v+O_{I,v}(1)$, also for a shorter list by the resultant bound. Summing and using the product formula proves (4) with $C_0=2b^2$.

The fixed resultant is doing two jobs. It confines the possible large losses to one divisor independent of the size of the list and measures their full depth there. Without it the number of bad residue characteristics could grow with the number of projections.

## 3. The cotangent determinant as a height of derivatives

For a smooth $n$-fold $Y$ with very ample line $L$ and an embedding by sections of $L$, the embedded tangent $r$-plane on the affine cone has Plücker point $w(y)$. Its height is

$$
h(w(y))=h_{K_Y}(y)+r h_L(y)+O(1).                       \tag{5}
$$

Indeed the bundle of first principal parts fits in

$$
0\longrightarrow\Omega^1_Y\otimes L
       \longrightarrow \mathcal P^1(L)\longrightarrow L\longrightarrow0 .
$$

The sections of the embedding generate every fiber of $\mathcal P^1(L)$ by separation of points and tangent directions. Their maximal exterior products give the Plücker morphism, with line $\det\mathcal P^1(L)=K_Y\otimes L^r$. Locally the columns of the evaluation and first-derivative matrix are the point vector and its derivatives in any frame. Differentiating a change of frame adds multiples of the point vector to the derivative columns. This explains both the line and independence of the frame.

For a generically immersive morphism given by a base point free list of sections of $L$, the right side is still an upper bound up to $O(1)$ on the locus of full rank. The exterior products are global sections of the same line. At each place the local operator bound from those sections is bounded on the proper variety and integral almost everywhere. Their common zeros can only decrease the projective height in this comparison.

On a projective parametrization by homogeneous polynomials $G$, the plane is spanned by the columns of $J_G(x)$ wherever the parametrization gives local parameters. This follows by the chain rule and Euler's identity in characteristic zero. It applies as well after restricting the domain to any open set on which a birational modification is an isomorphism.

Suppose (1) holds in dimension $n$, and $Y/\mathbf Q$ is smooth projective and birational to $\mathbf P^n$. Fix the embedding above and a parametrization $G$ in $N\ge r+1$ coordinates, adding zero coordinates if necessary. Write $x$ for the corresponding point on the birational open of $\mathbf P^n$. Apply (4) to the Plücker point of the tangent plane, taking $w_0$ from this open. The resultant excludes only a proper closed subset. For every $j$ in a fixed list, $A(j)G$ has generic Jacobian rank $r$. Applying (1) to these lists with tolerance $\eta$ and discarding the finite union of exceptional sets gives

$$
\begin{split}
 (1-C_0/|I|)\,h(w(y))
  &\le \max_{j\in I}h\big((\textstyle\bigwedge^r A(j))w(y)\big)+O_I(1)\\
  &\le r h_L(y)+\eta h(x)+O_I(1).
 \end{split}                                                       \tag{6}
$$

We used $h(A(j)G(x))\le h(G(x))+O_j(1)$, valid also at places of near cancellation by the projective height bound for fixed linear forms. The inverse rational map gives $h(x)\le C h_L(y)+O(1)$ on a possibly smaller open. Choose $|I|$ large, then $\eta$ small. By (5), $h_{K_Y}(y)\le\varepsilon h_L(y)+O(1)$ for any prescribed $\varepsilon>0$. The same proof with (2) gives the all-degree version, with the largest of the finitely many exponents. The field $F$ of the point is unchanged. By the ample comparison with a big height off a proper subset, the auxiliary line may be any big line.

Conversely, resolve the rational map defined by $G$ to a morphism $Y\to\mathbf P^r$ on a smooth projective modification of $\mathbf P^n$. Use $L$ pulled back from $\mathcal O(1)$ on the target. It is generated by the indicated sections. On the full-rank open the upper bound from (5) gives

$$
h(W_G(x))\le h_{K_Y}(y)+r h(G(x))+O(1).
$$

Apply the compact estimate with big auxiliary height pulled back from the original $\mathbf P^n$, equal to $h(x)+O(1)$. A proper closed exceptional set on $Y$ has proper closed image under the projective birational map to $\mathbf P^n$. This proves assertion 3.

There is a useful identity of arithmetic lattices underlying (5). For a nonzero vector $y=G(x)$ put $L_y=F y$ and $V_x=\operatorname{im}J_G(x)$. Give $L_y\subset V_x\subset F^N$ the induced lattices and Euclidean metrics. With the quotient metric on $V_x/L_y$,

$$
\widehat{\deg}\det\big(\operatorname{Hom}(L_y,V_x/L_y)^\vee\big)
              =h_2(\textstyle\bigwedge^r V_x)-r h_2(y).            \tag{7}
$$

Here $h_2$ uses the Euclidean exterior norm at infinity. Indeed $\widehat{\deg}V_x=-h_2(\bigwedge^r V_x)$, $\widehat{\deg}L_y=-h_2(y)$, and $y\in V_x$. The formula follows by additivity for induced metrics. For a closed immersion of smooth models these are exactly the relative tangent lattices after removing the radial direction at good places. The comparison with a fixed smooth metric has bounded cost on the compact complex variety. This is the compact cotangent source in [IR47](49-logarithmic-lines.md). The arithmetic different is a separate modification there. Formula (7) alone does not bound the degree.

## 4. General pairs and the sign of the extra boundary

Let $X/k$ be smooth proper integral of dimension $n$, $D$ a reduced normal crossings divisor, $A$ big. In the rational assertion take $k=\mathbf Q$. In the all-degree assertion regard $X$ as a $\mathbf Q$-variety by composition with $\operatorname{Spec} k\to\operatorname{Spec}\mathbf Q$. The map of constant fields is étale, so the canonical line is unchanged. The dimension is unchanged. Our input may be integral without being geometrically integral as a $\mathbf Q$-scheme.

Take a generically finite dominant rational map from $X$ to $\mathbf P^n_{\mathbf Q}$ and resolve its graph, using Chow's lemma first if needed. Apply Abramovich–Denef–Karu, [*Weak toroidalization over non-closed fields*, Theorem 1.1](https://arxiv.org/html/1010.6171v3), to the resulting morphism, prescribing the inverse image of $D$ as part of the closed subset. The convention for variety in their §2 allows integral separated schemes of finite type without geometric integrality. We get

$$
X\xleftarrow{\rho}(Y,E)\xrightarrow{f}(T,B)\longrightarrow\mathbf P^n ,
$$

where the outside arrows are proper birational, $Y,T$ smooth projective, $E,B$ strict normal crossings, $f$ dominant toroidal and $D'=(\rho^{-1}D)_{\rm red}\subset E$. In the formal coordinates of that theorem, including parameters with nonzero residue, the logarithmic differential matrix is a square integer matrix of full rank. Indeed the monomial expressions give the matrix, with ordinary differentials of unit coordinates divided by those units. Dominance and generic separability give nonzero determinant. It is a nonzero constant in characteristic zero. Consequently

$$
K_Y+E=f^*(K_T+B),\qquad E=(f^{-1} B)_{\rm red}.       \tag{8}
$$

For the support equality, one inclusion follows from toroidality. At a putative component of $E$ missed by $f^{-1}B$ the pulled-back differentials would all have zero residue, contrary to the determinant calculation. On the other side the pullback of logarithmic differentials gives an effective gap $K_Y+D'-\rho^*(K_X+D)$ by taking its nonzero determinant.

By §3, the relevant polynomial estimate in dimension $n+1$ supplies the compact estimate for all models required by [IR48, Corollary IR48.3](50-one-coordinate.md) on the rational pair $(T,B)$. Apply the resulting logarithmic bound to $t=f(y)$ for the birational lift $y$ of $P$. Writing $\mathcal E(F)$ for the bounded or the all-degree error, we get

$$
\begin{aligned}
 h_{K_X+D}(P)
 &\le h_{K_T+B}(t)-h_{E-D'}(y)+O(1)\\
 &\le N_B^{(1)}(t;F)-N_{E-D'}^{(1)}(y;F)
                    +\eta h_{H_T}(t)+\mathcal E(F)\\
 &\le N_D^{(1)}(P;F)+\eta h_{H_T}(t)+\mathcal E(F).
\end{aligned}                                                      \tag{9}
$$

Here $H_T$ is ample. In the second line the omitted effective divisor pays at least its reduced count up to a bounded error. The last line uses the union bound on the supports in (8), valid on proper models outside finitely many primes. In particular intersections of components are charged just once in the count of $B$. For any fixed finite omitted set the changes are bounded. The rational map $X\dashrightarrow T$ bounds $h_{H_T}(t)$ by $C h_A(P)+O(1)$ off a proper subset, using bigness, or an ample height on a projective modification where the pullback of $A$ is big. All discarded loci pull back to proper loci by dominance on the open in use. Taking $\eta$ sufficiently small proves assertions 1 and 2. In dimension zero the height inequality is immediate by finiteness of the geometric points.

## 5. A first unconditional range

At any place, contract the top exterior product of the columns with the vector $x$ in the source. More explicitly, replace the column at an index with $|x_i|_v=\|x\|_v$ by $J_G(x)x=lG(x)$. The determinant is multiplied by $x_i$. Bounding the remaining columns by fixed polynomial norms gives

$$
h(W_G(x))\le h(G(x))+((r-1)l-r)h(x)+O_G(1).              \tag{10}
$$

This holds over all number fields. In particular (1) holds with bounded error throughout

$$
l h(x)-h(G(x))\le
                        \frac{r+\varepsilon}{r-1}\,h(x)+O(1).
$$

For binary homogeneous forms, after removing their common factor the map of the projective line is everywhere defined. The column span is unchanged generically by removing the common factor, by Euler's identity. Thus $h(G(x))=l' h(x)+O(1)$ for the reduced degree $l'$, and (10) gives (1) outright with that degree. The open problem in larger dimension includes the case where the loss $l h(x)-h(G(x))$ is large and concentrated at variable primes. Controlling this range is exactly where the reduction needs a new arithmetic argument.

[Checkpoint and projection test](../../checkpoints/CP-IR49-jacobian-minors.md)
