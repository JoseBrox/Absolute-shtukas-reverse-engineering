# An exact trace metric for the prime-radical Kummer orbit

**Status.** An integral and Euclidean supplement to the project’s dyadic orbit calculation. The arithmetic input is the full Kummer translation group for distinct odd rational primes. The statement does not apply to arbitrary algebraic endpoints, auxiliary fields, or the uniform measurements of Glazer’s Proposition U.

**Provenance.** Compare the arithmetic orbit and shared-loop marking in [*Primitive Recursive Schanuel*, v1.0.0, §7, lines 1985–2117](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L1985-L2117). The result below uses the same concrete cyclotomic/radical group as the project’s Newton-grid calculation but adds a trace-metric computation and an odd-prime local assertion. Its Euclidean computation is exact, not the regularized companion asymptotic used elsewhere.

## 1. Integral basis of the order and orthogonality of its embeddings

Let $n\ge1$, $m=2^n$, and let $\ell_1,\ldots,\ell_s$ be distinct odd rational primes. Choose $r_i=\ell_i^{1/m}>0$ and a primitive $m$th root of unity $\zeta$. Put
$$
 F=\mathbf Q(\zeta),\qquad L=F(r_1,\ldots,r_s),\qquad
 \mathcal O=\mathbf Z[\zeta,r_1,\ldots,r_s]\subset L,\qquad
 P=\prod_i\ell_i.
$$
The order here need not be the maximal order at the dyadic place.

The translation Galois group over $F$ is all of $(\mathbf Z/m)^s$. Indeed, a character exponent vector $a$ annihilates the translations precisely when the corresponding product of the chosen roots is fixed over $F$. Because $\mu_m\subseteq F$, this is equivalent to $\prod_i\ell_i^{a_i}$ being an $m$th power in $F$. The cyclotomic field $F$ is unramified above every odd $\ell_i$. At a place over $\ell_i$ the normalized integer valuation of this product is $a_i$, so $m\mid a_i$. The annihilator is zero and finite character duality gives the claim.

The field $L/\mathbf Q$ is normal, and the cyclotomic restriction onto $(\mathbf Z/m)^\times$ is onto. Every cyclotomic element therefore has all $m^s$ choices of radical exponents in its fibre. Thus the embeddings are parametrized by pairs $(u,v)$ with $u$ odd modulo $m$ and $v\in(\mathbf Z/m)^s$, via
$$
 \sigma_{u,v}(\zeta)=\zeta^u,\qquad \sigma_{u,v}(r_i)=\zeta^{v_i}r_i .
$$
In particular $d_L=[L:\mathbf Q]=(m/2)m^s$. The monomials
$$
   b_{j,\alpha}=\zeta^j\prod_i r_i^{\alpha_i},
       \quad 0\le j<m/2,\quad 0\le\alpha_i<m
$$
form an integral basis of the **order** $\mathcal O$: the defining power equations show they span, and the field degree shows independence.

Use the normalized complex embedding metric
$$
 \langle x,y\rangle_{\rm emb}=
 \frac1{d_L}\sum_{\sigma:L\hookrightarrow\mathbf C}
                    \sigma(x)\overline{\sigma(y)} .
$$
The embedding vectors extend to the complexification, with the same Hermitian form. Directly,
$$
 \langle b_{j,\alpha},b_{j',\beta}\rangle_{\rm emb}
 =\left(\prod_i r_i^{\alpha_i+\beta_i}\right)
   \left(\frac1{m^s}\sum_v\zeta^{v\cdot(\alpha-\beta)}\right)
   \left(\frac2m\sum_{u\ {\rm odd}}\zeta^{u(j-j')}\right).
$$
The first character sum vanishes unless $\alpha=\beta$. The second vanishes unless $j=j'$ in the indicated range, because the odd exponents are $1+2a$ and the resulting sum is geometric of period $m/2$. Therefore this integral basis is orthogonal and its norms are exactly $\prod_i \ell_i^{\alpha_i/m}\in[1,P]$, independently of the dyadic level. Moreover Galois automorphisms are signed permutations even in the ordinary power basis: they only change the exponent of $\zeta$, and $\zeta^{m/2}=-1$.

## 2. Actual integer matrices and complex row volumes

If $A\in M_{t,u}(\mathcal O)$, write $A_{\rm int}$ for its actual integral restriction in this power basis. In the normalized embedding metric, its complexification is unitarily equivalent to the block direct sum $\bigoplus_\sigma \sigma A$; apply the normalized embedding map to each coordinate. If $D$ is the diagonal matrix of the displayed basis norms, then the same Euclidean matrix is, up to unitary maps, $(1_t\otimes D)A_{\rm int}(1_u\otimes D^{-1})$. Hence each singular value of $A_{\rm int}$ and the corresponding singular value of this exact embedding sum differ by factors at most $P$ in either direction. This follows from the singular-value min–max inequalities, since every eigenvalue of $D$ is in $[1,P]$. In the explicit diagonal gauge the singular values, and therefore regularized or unregularized nonzero row volumes, agree **exactly** with the embedding sum. For example an ordinary power-basis log product of $r$ nonzero singular values differs from the embedding-gauge product by at most $r\log P$.

Thus for a fixed radical catalogue, or under $P\le k^{O_I(1)}$, passing to the actual integral order costs at most a polynomially bounded change of gauge, uniformly in $n$. No root separation, discriminant-dependent estimate, diagonalization of a companion with an uncontrolled eigenbasis, or unaccounted change of normalization is being hidden in that statement. It does not say that **variance across selected embedding packets** is controlled by a global embedding average.

## 3. Odd primes: maximality and the precision that is preserved

The power-basis presentation of $\mathcal O$ is the integral tensor of the monic polynomials $X^{m/2}+1$ and $X^m-\ell_i$. At an odd prime $p$ not among the $\ell_i$, all relevant roots are units and the derivatives are units; this tensor algebra is finite étale over $\mathbf Z_p$. It is therefore a product of unramified integer rings.

At $p=\ell_i$ first adjoin the cyclotomic and other radical coordinates. Their polynomials are still étale, so this again gives a product of unramified complete discrete valuation rings. Over each of them the remaining polynomial $X^m-p$ is Eisenstein and its root has valuation $1$ in the extension normalized by a uniformizer. An element expressed in the basis $1,r_i,\ldots,r_i^{m-1}$ has terms of valuations $m\,\operatorname{ord}(a_j)+j$, distinct modulo $m$. There is no cancellation at the least valuation, so the expansion is integral exactly when all coefficients are integral. Thus at **every odd prime** this explicit order agrees with the product of maximal local integer rings.

For the array $A$ above and a place $v$ over odd $p$, let $e_v,f_v$ be its ramification and residue degrees. A nonzero local Smith pivot $\pi_v^{j}$ contributes
$$
       f_v(e_v h-j)_+
$$
to the $\mathbf Z_p$-image length of the corresponding restriction modulo $p^h$ for each integer $h\ge0$: reduction by $p^h$ is reduction at uniformizer order $e_v h$, and each residue digit has size $p^{f_v}$. Summing the nonzero pivots and dividing by $d_L$ therefore gives exactly the degree-weighted local profiles
$$
   \sum_{v\mid p} \frac{e_v f_v}{d_L}
       \sum_{i=1}^{r_v}(h-j_{v,i}/e_v)_+
$$
at those integer depths; the $j_{v,1},\ldots,j_{v,r_v}$ are the orders of all nonzero pivots, including the pivots with order zero. At unramified odd primes the same comparison holds at all real anchored depths, since restriction repeats each pivot order exactly $f_v$ times. At the ramified primes $\ell_i$, an integer $\mathbf Z_p$ pivot profile need not agree with the fractional local profile at noninteger depths. The dyadic place is not covered by the maximality or field-profile identification, although the explicit order and its integer matrices always make sense there.

### Two exact control examples

For $m=4$, $\ell_1=3$, multiplication by $r=3^{1/4}$ has two ordinary integer companion blocks for $X^4-3$. Its eight Smith entries are six units and two copies of $3$. At $p=3$ its normalized integer profile at $h=1$ is $3/4$, which matches the local maximal-order calculation. At the real depth $h=1/2$, the integral profile is instead $3/8$, whereas the local profile is $1/4$: each place above $3$ is totally ramified of degree $4$ over the corresponding unramified base and $r$ has local order $1$, giving fractional order $1/4$. This verifies that the real-depth qualification is genuine.

At the dyadic place take $m=2$, $\ell_1=5$. In the natural order $\mathbf Z[\sqrt5]$, multiplication by $1+\sqrt5$ is the matrix $\left(\begin{smallmatrix}1&5\\1&1\end{smallmatrix}\right)$ and has Smith entries $1,4$. In the maximal local order the generator $\varphi=(1+\sqrt5)/2$ is a unit; it satisfies $\varphi^2-\varphi-1=0$, and its order is étale and maximal at $2$. Multiplication by $2\varphi$ in the basis $1,\varphi$ has matrix $\left(\begin{smallmatrix}0&2\\2&2\end{smallmatrix}\right)$ and Smith entries $2,2$. Thus the natural and maximal lattice readings already differ at depth one. The three integer Smith lists were independently checked by gcds of minors, and the [reproducible control](../../computations/check_prime_radical_trace.py) recomputes them in Python 3.12.16 with SymPy 1.14.0.

**Scope.** This constructs one object with an exact archimedean embedding split and genuine integral arithmetic, and identifies its maximal-order arithmetic at odd primes. It does not identify logarithmic comparison matrices, wild dyadic lattices, simultaneous Hodge frames on arbitrary subspaces, or the cross-packet measures required by Proposition U. It also does not claim an archimedean approximation for arbitrary polynomial-generic flags.
