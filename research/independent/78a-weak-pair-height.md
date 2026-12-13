# IR76a — Two elementary height estimates for division points

These estimates are unconditional. They are used in [IR76](78-linear-degree.md) to remove a logarithmic loss from a degree lower bound. Much stronger height bounds are classical. We include the details to make clear how little is required here. We use absolute logarithmic heights $h$, normalized by the degree over $\mathbf Q$, and $\delta_L=\log|\operatorname{disc}L|/[L:\mathbf Q]$.

## 1. Discriminants and integral places

For $L=K(t)$ of relative degree $r$ one has

$$
 \delta_L\le\delta_K+\log r+2(r-1)h(t).                            \tag{1}
$$

Indeed let $\mathfrak b$ be the integral denominator ideal of $t$ in $L$. The $\mathcal O_K$-lattice on $1,t,\ldots,t^{r-1}$ lies inside $\mathfrak b^{1-r}$. Comparing discriminants locally, then taking norms, bounds $N_{K/\mathbf Q}\mathfrak d_{L/K}$ by the absolute norm of the power basis discriminant times $(N_{L/\mathbf Q}\mathfrak b)^{2r-2}$. Here $\mathfrak d_{L/K}$ denotes the relative discriminant ideal in $K$. At each embedding of $K$ use Hadamard on the Vandermonde matrix. The squared row length at a conjugate $t_i$ is at most $r\max(1,|t_i|)^{2r-2}$. This proves (1).

In particular, for $F=\mathbf Q(x,y)$ of degree $D$ and $H=h(x)+h(y)$,

$$
 \delta_F\le\log D+2D H.                                          \tag{2}
$$

Say a rational prime $p$ is usable when the places of $F$ above it that are unramified and at which both $x,y$ are integral have total local degree at least $D/2$. Then

$$
 \sum_{p\ \mathrm{not\ usable}}\log p\ \le\ 4\delta_F+2H.         \tag{3}
$$

At a ramified place the different exponent is at least half the ramification index. On the other unramified places nonintegrality costs at least one in a denominator ideal. Sum the normalized costs, using the local degree formula.

## 2. A relative one-variable bound

Let $K=\mathbf Q(\mu_e)$, $m=\varphi(e)$ and $z\ne0$ an algebraic number that is not a root of unity. Write $r=[K(z):K]$. Then with an absolute constant

$$
                        h(z)\gg\frac{1}{mr^2}.                    \tag{4}
$$

The rational-base case is a weak version of Dobrowolski's bound. Here is a relative Vandermonde argument.

If $z$ is not integral, $mrh(z)\ge\log2$. Otherwise choose a rational prime $p$ with $4mr<p<32mr$ and $p\nmid e$. Indeed $e\le2m^2$ by the prime-power formula, and Bertrand's postulate on consecutive dyadic intervals gives a choice. The automorphism $\tau$ of $K$ raising the $e$-th roots of unity to the $p$-th power satisfies $\tau a\equiv a^p\bmod p\mathcal O_K$ for every $a\in\mathcal O_K$ by the cyclotomic integer-ring theorem.

Take the monic minimal polynomial $f$ of $z$ over $K$. Its $r$ roots $z_i$ have distinct $p$-th powers. Indeed $[K(z):K(z^p)]\le r<p$. Taking a norm and using Bézout's identity gives a $p$-th root of $z^p$ in $K(z^p)$. If it differs from $z$, then $\mu_p\subset K(z)$, impossible since $p-1>mr$. Therefore $K(z)=K(z^p)$. The roots of $\tau f$ are disjoint from the $z_i^p$ by their different heights.

Form the Vandermonde matrix on the $z_i^p$ and the roots of $\tau f$. Its squared determinant belongs to $K$. The two within-list discriminants are nonzero algebraic integers. The cross product is, up to sign, $\prod_i(\tau f)(z_i^p)$ and is divisible by $p^r$ since $(\tau f)(z_i^p)\equiv f(z_i)^p\bmod p$ in a splitting ring. Take the absolute norm of the square and then the $2m$-th root. Hadamard gives

$$
 p^r\le (2r)^r\exp\big((2r-1)r(p+1)h(z)\big).
$$

This proves (4), including its uniformity in $e$.

## 3. A pair of independent numbers

**Lemma.** For $x,y\ne0$ multiplicatively independent modulo roots of unity, with $D=[\mathbf Q(x,y):\mathbf Q]$, one has

$$
                 h(x)+h(y)\gg\frac{1+\log(2D)}{D}.               \tag{5}
$$

This is far weaker than the known higher-dimensional bounds of Amoroso and David. We give an elementary proof by extrapolating twice and counting plane curves. We may suppose $D$ is sufficiently large, by Northcott and Kronecker. To obtain a contradiction suppose $H\le(1+\log(2D))/D$. In particular by (2)–(3) only $O(\log D)$ primes are unusable. Write $z=(x,y)$ and $[j]z=(x^j,y^j)$ in the two-dimensional torus.

### 3.1. A polynomial and two extrapolations

Set $L=\lfloor D^{0.51}\rfloor$, $T=10^6$ and $T_1=1000$. There is a nonzero polynomial $P\in\mathbf Z[X,Y]$ of total degree at most $L$ with coefficients of absolute value at most $D$, vanishing to order at least $T$ at $z$.

In fact take coefficients from $0$ to $D$ and count the vectors of all divided derivatives of orders $<T$ at $z$. With $\mathfrak b$ the common denominator ideal of $x,y$, each derivative belongs to $\mathfrak b^{-L}$. At an embedding $\sigma$ it has absolute value at most

$$
              D(L+1)^{T+2}\max(1,|\sigma x|,|\sigma y|)^L.
$$

There are $(N\mathfrak b)^L$ cosets modulo $\mathcal O_F$. Within one coset distinct values have distance at least one in the maximum norm by the product formula. Packing balls of radius $1/2$ in the Minkowski space and multiplying over the fixed derivative list gives at most $\exp(O_T(D(\log D+LH)))$ vectors. This is less than $(D+1)^{(L+1)(L+2)/2}$ for large $D$. Take a difference.

For usable $p$ with $D^{0.01}\le p\le D^{0.44}$ the polynomial $P$ vanishes at $[p]z$ to order at least $T_1$. To prove it, a divided derivative $Q$ of order $j<T_1$ vanishes at $z$ to order at least $T-j$. At any of the good local fields above $p$, its value at the local Frobenius image of $z$ vanishes to that order in the sense that all Taylor coefficients of lower order there are zero. Since $[p]z$ differs from this image by a vector in $p\mathcal O_{F_v}^2$, we have $Q([p]z)\in p^{T-j}\mathcal O_{F_v}$. A nonzero value therefore has height at least $(T-T_1)\log p/2$, whereas the coefficient and degree bounds give at most

$$
          \log D+(T_1+2)\log(L+1)+LpH .
$$

This is a contradiction. The same argument starting at $[p]z$ and using multiplicity $T_1$ shows

$$
 \begin{split}
   P([pq]z)&=0\qquad\text{for all usable primes}\\
   D^{0.14}/2\le p&\le D^{0.14},\qquad
   D^{0.105}/2\le q\le D^{0.105}.
 \end{split}                                                       \tag{6}
$$

Indeed the two height bounds now are $T_1\log q/2$ and $\log D+2\log(L+1)+LpqH$.

### 3.2. Degrees of images

For all but $O(\log D)$ primes the Galois orbit of $[p]z$ has $D$ points. If two conjugate points coalesce, they differ by a nonidentity member of $\mu_p^2$. After taking powers by a product of any other primes, that particular pair is still distinct and still coalesces under $[p]$. At every such successive drop the size of the orbit decreases by a factor at least two by transitivity. For different $p$ the orbits are disjoint, by positive height.

We use rationally irreducible curves $C$ in the torus, meaning irreducible over $\mathbf Q$. Denote by $e$ the degree of the projective closure in $\mathbf P^2$. The geometric components form a transitive set and their degrees sum to $e$. For all but $O(\log(2e))$ primes, with an absolute implied constant,

$$
 \deg [p]C=
 \begin{cases}
  pe &\text{if the geometric components have finite stabilizer},\\
  e  &\text{otherwise}.
 \end{cases}                                                       \tag{7}
$$

Here and below the image is reduced. In the first case these good-prime images are distinct by degree. In the second case they are distinct if $C$ contains a point with independent coordinates.

For the proof, two geometric components acquire the same image precisely when one is a translate of the other by a member of $\mu_p^2$. This follows by taking the inverse image of the image. If two distinct components have this property then they remain distinct under $[a]$ for every $a$ coprime to $p$. Indeed, if they also agree after $[a]$, their translating element belongs, modulo the stabilizer, to both the $p$-torsion and the $a$-torsion. Thus the same orbit-size argument as for points excludes at most $\log_2 e$ primes causing a component merger.

On a geometric component $C_0$ the generic degree of $[p]$ is $|\mu_p^2\cap\operatorname{Stab}(C_0)|$, since any other translate meets the curve in only finitely many points. A finite stabilizer has size at most $(\deg C_0)^2$. Indeed it lies on $b^{-1}C_0$ for every $b\in C_0$, and two such translates are distinct unless the stabilizer is infinite. Apply Bézout. Thus excluding at most $2\log_2 e$ further primes makes the generic degree one in this case. In the remaining case $C_0$ is a translate of a connected one-dimensional subtorus and is defined by a primitive character $X^aY^b=\alpha$. Its stabilizer is that subtorus and the generic degree is $p$. The power map on $\mathbf P^2$ pulls a hyperplane back to degree $p$, giving (7). For the second case the constants $\alpha^p$ have distinct heights for different $p$ since $\alpha$ is nontorsion by independence. This proves distinctness.

If $C$ in the second case contains $[j]z$ with $j>0$, then

$$
                            jH\gg e^{-2}.                         \tag{8}
$$

In fact put $a'=\max(|a|,|b|)\ge1$. The degree of each component is at least $a'$ by clearing the monomial factors in its equation, and there are $[\mathbf Q(\alpha):\mathbf Q]$ conjugate components. Hence $[\mathbf Q(\alpha):\mathbf Q]\le e/a'$, while $h(\alpha)\le a' jH$. Apply (4) with $m=1$.

### 3.3. Excluding curves of small degree

No rationally irreducible curve $C$ of degree $e\le D^{0.46}$ can contain $z$. In the second case of (7) this follows from (8). In the first case put

$$
             U=\min(D^{0.44},D^{0.49}/(4e)).
$$

For all primes $p\in[U/2,U]$ satisfying the preceding conditions, $P$ vanishes on the orbit of $[p]z$ of size $D$. There are $\gg U/\log D$ such primes by the prime number theorem, since $U\gg D^{0.03}$ and the excluded sets have size $O(\log D)$. As $Lpe<D$, Bézout forces the entire rationally irreducible image $[p]C$ to lie on $P=0$. One common geometric component suffices by conjugation. These different images have total degree

$$
 \gg e U^2/\log D
 \gg \min(D^{0.88},D^{0.98}/e)/\log D > L.
$$

This is impossible.

### 3.4. Excluding the remaining curves

Use the primes of (6), discarding the exceptional $p$ for the point orbit. For all but $O(L^2/D)$ of those $p$, every point of the orbit of $[p]z$ belongs to just one geometric component of the reduced torus zero set of $P$. Indeed intersections of distinct components contain at most $L^2$ points in total, the intersection locus is Galois stable, and the orbits are disjoint.

For each fixed $q$ of (6), at most $qL^2/D$ of the remaining $p$ fail the following condition. The unique component through $[p]z$ is mapped by $[q]$ into $P=0$. To see this, remove from the reduced zero set all components common with $P(X^q,Y^q)=0$. Bézout bounds the remaining intersection by $qL^2$ and (6) supplies all $D$ points of each failing orbit.

Since $0.105+0.02<0.14$, averaging over $p$ gives one $p$ satisfying the condition for at least half the $q$ in (6). Let $C$ be the rationally irreducible curve obtained by taking the conjugates of the unique component through $[p]z$. It has degree $e\le L$. All the successful images $[q]C$ lie on $P=0$. We may drop $O(\log D)$ primes as in (7).

The equation of $C$ pulled back by $[p]$ gives a rational curve equation of degree at most $pe$ through $z$. By §3.3 we have $e>D^{0.46}/p\ge D^{0.32}$. Thus in the finite-stabilizer case the distinct images have total degree

$$
                  \gg e D^{0.21}/\log D>L .
$$

In the coset case (8) gives $e\gg (pH)^{-1/2}\gg D^{0.43}/\sqrt{\log D}$. The distinct images now have total degree $\gg eD^{0.105}/\log D>L$. Both are impossible. This proves (5). $\square$

The argument uses elementary number-field estimates, the prime number theorem and Bézout in the plane. No tensor or Diophantine conjecture enters the two height estimates.
