# IR14 — Interval bounds for vector-extension defect primes

BN-08, F0.5c-B. The restricted Lie defect from [IR12](13-vector-extension-density.md) controls the factorial denominators of Taylor jets. For polynomials of small degree in the additive coordinate, high powers of the defect vanish as operators. This permits an estimate on a prime interval even when the primes below the interval are left unrestricted.

**Theorem.** Let $E/\mathbf Q$ be an elliptic curve, let $E^\natural$ be its universal vector extension, and fix a rational line in $\operatorname{Lie}(E^\natural)$ with nonzero projection to $\operatorname{Lie}(E)$. Spread out these data outside a fixed finite set. Let $\mathcal B$ be the primes at which the reduced line is not closed under the restricted Lie $p$-map and put

$$
S(U,X)=\sum_{\substack{U<p\le X\\p\in\mathcal B}}\frac{\log p}{p-1}.
$$

Uniformly for all sufficiently large $X$ and $\sqrt X\le U\le X$,

$$
S(U,X)\ge \frac12\log(X/U)-O(1).
\tag{IR14.1}
$$

The constant can depend on the curve, direction, and excluded primes. Consequently $S(1,X)\ge\tfrac12\log X-O(\log\log X)$ and the formal leaf is not A-analytic. The coefficient $1/2$ is sharp, even for the interval statement.

## Fixed model and bidegree contact

Choose an integral Weierstrass equation $y^2=F(x)$ with $F$ a smooth monic cubic, by scaling if necessary. Let $\omega=dx/(2y)$, and use the IR12 additive coordinate $z$ on the affine chart of $E^\natural$. A generator of the chosen line normalized by $\omega(D)=1$ has

$$
Dx=2y,\qquad Dy=F'(x),\qquad Dz=x-m
$$

for some fixed $m\in\mathbf Q$. Outside finitely many primes, IR12 gives $D^p=A_pD+B_p\partial_z$ on the reduction, with $A_p,B_p\in\mathbf F_p$ and $p\in\mathcal B$ exactly when $B_p\ne0$. All these data, including $\mathcal B$, are rational. To work on the affine chart, choose an integer $x_0$ with $F(x_0)>0$, and use $P=(x_0,\sqrt{F(x_0)})$ and $z=0$ over the fixed totally real field $K=\mathbf Q(\sqrt{F(x_0)})$ of degree $h\le2$. The coordinates of $P$ are integral and $P$ lies away from infinity. The auxiliary extension provides an affine base point without a rational affine point hypothesis on $E$.

Write $t$ for the leaf parameter with $dt=\omega$ and $t=0$ at the chosen lift of $P$. The restriction of a nonzero polynomial in $K[x,z]$ to the leaf is nonzero. As in IR12, an algebraic primitive of $(x-m)\omega$ over $\mathbf C(E)$ would give a rational primitive by trace divided by the extension degree. It would have a single simple pole, at the origin of $E$, which is impossible on an elliptic curve.

For polynomials $G$ of bidegree at most $(d,e)$ in $(x,z)$ with $d,e\ge1$, the contact bound can be taken to be

$$
\operatorname{ord}_{t=0}G(x(t),z(t))\le K_0de
\tag{IR14.2}
$$

for a fixed integer $K_0\ge1$. For an irreducible factor $Q$ of bidegree $(a,b)$ with $b>0$, set $J=4FQ_x^2-(x-m)^2Q_z^2$. If $Q$ divided $J$ and $Q_x\ne0$, its function field would contain $y=-(x-m)Q_z/(2Q_x)$ with $y^2=F(x)$ and $dz=(x-m)dx/(2y)$. The trace argument again rules this out. If $Q_x=0$, then $Q$ is linear in $z$ and $Q$ does not divide $J$. Thus $\operatorname{Res}_z(Q,J)$ is nonzero. Its degree in $x$ is at most $(4a+2)b$, since the bidegree of $J$ is at most $(2a+2,2b)$. Along the leaf $J$ is a product with factor $DQ$. If $Q$ has positive order $r_Q$ there, the resultant identity gives $r_Q-1\le\operatorname{ord}_t\operatorname{Res}_z(Q,J)(x(t))\le 2(4a+2)b$, using $\operatorname{ord}_t(x(t)-x_0)\le2$. A factor involving only $x$ contributes at most twice its degree. Summing with multiplicities gives (IR14.2), because the sums of the two factor degrees are at most $d$ and $e$, and $\sum a b$ with multiplicities is at most $de$.

## The local estimate for consecutive jets

Let $G\in\mathcal O_K[x,z]$ have bidegree at most $(d,e)$. Its $j$th Taylor coefficient in $t$ is $b_j=D^jG(P,0)/j!$. Suppose all coefficients through order $j-1$ vanish. At a prime of good reduction outside the fixed exceptions choose integer lifts $\widetilde A_p,\widetilde B_p$ and put $T=D^p-\widetilde A_pD$. On the affine chart ring over $\mathcal O_K\otimes\mathbf Z_p$,

$$
T=\widetilde B_p\partial_z+pS_p.
$$

The operator $S_p$ is integral, commutes with $\partial_z$, and preserves the submodule of polynomials of $z$-degree at most $e$. These properties follow from $[D,\partial_z]=0$ and the fact that $D$ preserves $z$-degree. For $p\in\mathcal B$, in $T^u$ every term with more than $e$ factors of $\partial_z$ kills $G$, so $T^uG$ is divisible by $p^{\max(0,u-e)}$. For $p\notin\mathcal B$ choose $\widetilde B_p=0$ and the gain is $p^u$. If $j=up+v$ with $0\le v<p$, then $D^vT^uG(P,0)=D^jG(P,0)$ by expansion and the vanishing of the earlier derivatives. Also

$$
v_p(j!)\le \left\lfloor\frac{j}{p}\right\rfloor+\frac{j}{p(p-1)}.
$$

With $v_p(p)=1$ at every place of $K$ over $p$, the possible denominator of $b_j$ therefore contributes at most $\min(e,\lfloor j/p\rfloor)\log p$ at $p\in\mathcal B$, plus $j\log p/(p(p-1))$ at these and all other nonexcluded primes. There is no contribution for $p>j$ at such primes. The finitely many excluded primes contribute $O(d+j)$, since $P$ is integral, the chart denominators of $D$ are fixed, and the factorial has valuation $O(j)$ there.

Put $R=de$ and assume $U\le 2d$, $j\le K_0R\le X$. Chebyshev's bound $\sum_{p\le U}\log p=O(U)$ gives total loss $O(eU)=O(R)$ from the term $\min(e,\lfloor j/p\rfloor)$ below $U$. Above $U$ its contribution is at most $j S(U,X)$. The $j/(p(p-1))$ terms sum to $O(j)$. Thus for $b_j\ne0$ the product formula applied to its field norm gives

$$
\max_{\sigma:K\hookrightarrow\mathbf R}|\sigma(b_j)|\ge
\exp\bigl(-j S(U,X)-C_1R\bigr).
\tag{IR14.3}
$$

Indeed, the bounds hold at each place above each rational prime with the same normalization. The $p$-adic logarithm of the norm is bounded by $h$ times the bound at $p$. Divide its archimedean logarithm by $h$ and bound the geometric mean by the maximum. All constants are for the fixed model and direction.

## Archimedean estimates and packing

Suppose $d\ge e\ge1$ and the absolute values of the coefficients of $G$ at every embedding of $K$ are at most $2H$. With the same vanishing of the earlier jets, the IR12 sigma argument gives, for every embedding $\iota$,

$$
|\iota(b_j)|\le 2H\exp\bigl(C_2R-\tfrac j2\log e\bigr).
\tag{IR14.4}
$$

At that embedding, write $x(t)=\wp(t+t_0)+c_0$ and $z(t)=-\zeta(t+t_0)+c_1t+c_2$ with $\Sigma(t_0)\ne0$, where $\Sigma$ is the Weierstrass sigma function. Multiply the restriction of $G$ by $[\Sigma(t+t_0)/\Sigma(t_0)]^{2(d+e)}$. It is entire and its coefficient of $t^j$ is the original $b_j$, because its other factor has constant term one and all earlier coefficients of $G$ vanish. On the disk of radius $\sqrt e$, quasi-periodicity gives a logarithmic maximum at most $\log(2H)+O((d+e)(1+e))+O(\log((d+1)(e+1)))=\log(2H)+O(R)$, as in IR12. Cauchy's estimate gives (IR14.4). There are at most two embeddings, so the constants can be chosen uniformly. [DLMF §23.2](https://dlmf.nist.gov/23.2)

For $\sqrt X\le U\le X$, set $d=\lfloor U\rfloor$ and $e=\lfloor X/(2K_0U)\rfloor$. If $e=0$ the logarithm in (IR14.1) is bounded and there is nothing to prove. Otherwise $d\ge e$, $U\le 2d$, and $R=de$ is comparable to $X$ with constants depending on $K_0$. Also $K_0R\le X/2$. Suppose $S(U,X)\le\tfrac12\log e$, as otherwise (IR14.1) follows immediately from $\log e=\log(X/U)+O(1)$.

Take all polynomials of the indicated bidegree with coefficients in $\mathcal O_K$ and coefficient size at most $H$ at each embedding. There are at least $(cH)^{hN}$ of them for $H$ sufficiently large, by lattice point counting in the fixed real embedding lattice, where $N=(d+1)(e+1)$ and $c>0$ is fixed. For any fixed prefix of Taylor coefficients through order $j-1$, differences of two input polynomials in that fiber satisfy the vanishing condition and coefficient size at most $2H$. Equations (IR14.3) and (IR14.4) show that the distinct possible $j$th coefficients have separation at least $\exp(-jS(U,X)-C_1R)$ in the embedding supremum norm, and diameter at most $2H\exp(C_2R-\tfrac j2\log e)$. Packing cubes in $\mathbf R^h$ bounds the number of possibilities for the next coefficient by

$$
\bigl(1+4H\exp((C_1+C_2)R+j(S(U,X)-\tfrac12\log e))\bigr)^h
\le (H\exp(C_3R))^h.
$$

This also applies at $j=0$ with an empty prefix. With $n=\lfloor R/4\rfloor$, the number of possible length-$n$ prefixes is at most $(H\exp(C_3R))^{hn}$. Choose $H=\exp(C_4R)$ with $C_4$ a sufficiently large fixed constant. Since $N\ge R$ and $n\le R/4$, for large $R$ this number is strictly less than $(cH)^{hN}$. Two inputs have the same prefix and their difference is a nonzero polynomial $G$ with first nonzero coefficient at order $n\le r\le K_0R$ by (IR14.2). Comparing (IR14.3) and (IR14.4) for that coefficient gives

$$
r\bigl(\tfrac12\log e-S(U,X)\bigr)\le \log(2H)+(C_1+C_2)R=O(R).
$$

Since $r\ge\lfloor R/4\rfloor$, this proves $S(U,X)\ge\tfrac12\log e-O(1)$ and hence (IR14.1).

## Consequences and sharpness

Iterate (IR14.1) with $U=\sqrt X$ through the cutoffs $X,X^{1/2},X^{1/4},\ldots$, stopping when the cutoff is below a fixed large constant. The main terms telescope and there are $O(\log\log X)$ errors. This proves $S(1,X)\ge\tfrac12\log X-O(\log\log X)$ and the stated lower limit. The interval theorem also applies directly to $U=X^\alpha$ uniformly for $1/2\le\alpha\le1$.

At the identity of $E^\natural$, work in the IR12 chart $z'=z-g$ over the origin of $E$. The slope form $(x-m)\omega-dg$ is regular there. Subtracting $dg$ leaves its Cartier image unchanged. At each sufficiently large $p\in\mathcal B$, the Cartier image is a nonzero constant times the nowhere vanishing form $\omega$, so the coefficient of order $p$ in the local graph has valuation $-1$. The graph-size bound $p^{-1/(p-1)}$ from IR12 applies. The interval result makes the sum of the negative logarithms of these sizes diverge. Translation by a rational point extends over the integral model at almost all primes and gives the same conclusion for the corresponding translated leaf. [IR12](13-vector-extension-density.md) · [Bost–Chambert-Loir, Proposition 3.5(2) and Definition 3.7](https://arxiv.org/pdf/math/0702593v3)

For sharpness take $E:y^2=x^3-x$ and $m=0$. If $k=(p-1)/2$, then $F(X)^k=X^k(X^2-1)^k$ and $[X^{p-2}]F(X)^k$ vanishes for even $k$ and is a nonzero signed binomial coefficient $\binom{k}{(k-1)/2}$ for odd $k$. Thus $\mathcal B$ consists, up to the fixed exceptions, of primes $p\equiv3\pmod4$. The prime number theorem for this fixed progression and partial summation give $S(1,X)=\tfrac12\log X+O(1)$, since the usual fixed-modulus error $O(X\exp(-c\sqrt{\log X}))$ in the prime logarithm sum is integrable after division by $X^2$. Subtract at the two endpoints to obtain $S(U,X)=\tfrac12\log(X/U)+O(1)$. [Davenport, *Multiplicative Number Theory*, 3rd ed., Chapter 20](https://doi.org/10.1007/978-1-4757-5927-3_20)

The general arithmetic-algebraization precedents are recorded in IR12. Tang also proves an upper weighted-density inequality $1\le N\rho\alpha/(N-d)$ for a Zariski-dense formal leaf of dimension $d$ in dimension $N$ and uniformization order $\rho$, where $\alpha$ is the upper weighted density of defect primes. Here $N=2$, $d=1$, and $\rho\le2$, so this gives the $1/4$ upper-density threshold, as in Herblot. Tang relates the restricted power map of the universal extension to crystalline Frobenius while studying absolute Tate tensors. [Tang, Theorem 5.1.5 and Lemma 5.2.6](https://arxiv.org/pdf/1510.01357v3)

For the rational directions in this theorem, the interval estimate uses the explicit vertical derivation in the restricted defect and the conditional separation of Taylor coefficients with a common prefix. It gives a quantitative obstruction for the fixed rational vector-extension leaves. Establishing analogous bounds for other correlated leaves requires their own integral derivation and archimedean control.
