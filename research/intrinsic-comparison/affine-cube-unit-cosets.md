# CP123-S. Affine-cube products with prescribed valuation vectors

Main/D · D-019 · P2/A2 · [artuskg's row-entropy contribution](serious-row-entropy.md)

This note sharpens the count of side labels used in artuskg's [affine-cube entropy argument](https://github.com/artuskg/serious-integers-public/blob/e0f784767c6e51ad5a09518d9b71bd225f0f069a/attacks/wave-24/affine_cube_entropy.txt), especially its norm-separation and side-label ideas. The dissociated-set bound and product consequence below are the maintainer's extensions. No six-coordinate cutoff or large-cube threshold is required here; instead the result depends on variation of the multiplier's valuations.

Let $K$ be a number field of degree $d$, and let $A$ be the image of an injective affine Boolean cube $x(e)=z+\sum_{i=1}^r u_i e_i$ in $K^\times$. Put $B_r=\lceil 2(r+1)\log_2(4(r+1))\rceil$. For a finite set $S$ of finite places, finite nonempty $C\subset K^\times$, and independent uniform $x\in A,c\in C$, let $Y=xc$ and $V=(v(c))_{v\notin S}$. Then
$$
 H(x\mid Y)\le H(V\mid Y)+|S|\log_2 B_r+d\log_2(128B_r).
$$
More precisely, for each fixed $Y=y,V=v_0$ there are at most $B_r^{|S|}(128B_r)^d$ possible $x$. In particular, if $C$ lies in one $S$-unit coset,
$$
 |AC|\ge\frac{|A||C|}{B_r^{|S|}(128B_r)^d}.
$$
Together with $|A+A|\le 3^r$, this implies the strict product alternative at exponent $1/3$ for $A=B$ whenever $B_r^{|S|}(128B_r)^d<2^{r/3}$. It does not settle general Row 19.

**Proof.** Write $R=r+1$. If $k$ distinct cube rows have images in $K$ with no nonzero signed $\{-1,0,1\}$ relation, their $(1,e)\in\{0,1\}^{R}$ vectors are dissociated over $\mathbf Z$, since such a vector relation maps to a relation among the chosen images. Their $2^k$ subset sums fit into $\{0,\ldots,k\}^{R}$, so $2^k\le(k+1)^R$. This forces $k\le B_r$: at $t=2R\log_2(4R)$ one has $t+1<(4R)^2$, hence $t/R>\log_2(t+1)$, and $t/R-\log_2(t+1)$ is strictly increasing for $t\ge 2R\log_2(4R)$. The inequality $t+1<(4R)^2$ follows, for example, from $\log_2(4R)\le 2R$ for $R\ge1$.

At any finite place, representatives for distinct valuations are dissociated, by the unique least term in every nonzero signed sum. There are thus at most $B_r$ valuations for $A$. At an embedding, group the occupied dyadic exponents $\lfloor\log_2|\sigma x|\rfloor$ by parity. A representative from each exponent in one parity has absolute value more than doubled from one representative to the next. The largest term exceeds the sum of all smaller terms in any signed sum. Each parity therefore has at most $B_r$ exponents. At each exponent record the half-open side-$1/2$ square containing the normalized value $2^{-\lfloor\log_2|\sigma x|\rfloor}\sigma x$ in $[-2,2)^2$. This gives at most $128B_r$ choices per embedding.

For fixed $y$ and $v_0$, the valuations of $x$ outside $S$ are already fixed. Suppose $x,x'$ agree in their remaining valuations and in all square-and-exponent labels. If they differ, $(x-x')/x$ has nonnegative valuation at every finite place, hence is a nonzero algebraic integer. Every embedding has absolute value less than one, since a square has diameter $\sqrt{2}/2$ after normalization and the normalized denominator has absolute value at least one. Its norm would be a nonzero integer of absolute value less than one, a contradiction. Thus the labels inject each class, proving the fibre bound. The entropy claim follows by the chain rule, since $Y$ and $x$ determine $c$, hence also $V$. If $V$ is constant, divide the number of ordered pairs by the fibre bound.
