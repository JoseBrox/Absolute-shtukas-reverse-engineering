# GT38. All even translated weights on one arithmetic mark

Fix an integer $M\ge2$ and a smoothing integer $s>1$ prime to six. Use the three labelled nonzero two-torsion points $T_i$ of the Legendre curve on each primitive positive input $a+b=c$ (take $a\le b$) and the signed arithmetic mark of E14. Write $h=\log c$. On the curve put
$$
 f_{i,n}(P)=\theta_s(T_i+nP)/\theta_s(T_i),\qquad 1\le n\le M .
$$
Here $\operatorname{div}(\theta_s)=s^2[0]-[E[s]]$. The ratios are independent of scalar normalizations. They are even in $P$: inversion preserves this divisor and its multiplicative constant is one by evaluation at $T_i$. Consequently their values at signed marks with rational abscissa are rational. Work modulo sign in $\mathbb Q^\times$. No coprimality between $s$ and $M!$ is needed.

**Theorem.** On every input there is one arithmetic mark $P$ for which the $3M$ rational units $f_{i,n}(P)$ generate a saturated free direct summand. There is an explicit integral retraction using good-place valuations, with real operator norm $O(M^{5/2})$ from the Dirichlet logarithmic Euclidean metric to the standard label metric, and integral norm at most one at every finite coefficient prime. The fixed-$M,s$ height bound for this mark and these units is $O_{M,s}(1+h)$.

For $2\le m\le M$, set $k=2m-2$. Apply the order-$k+1$ signed finite difference on the translated moment samples with indices $1-m,\ldots,m$. The three scalar Kummer outputs, one for each label, have exact identical Smith factors
$$
                  g_k=4^k m\gcd(2,m).
$$
After dividing the exponent vector at each weight by its own $g_k$, the combined $M-1$ weights for **each** label have rank $M-1$ and exact index in their saturation
$$
                  J_M=\prod_{m=2}^M \frac{m^{2m-3}}{\gcd(2,m)} .
$$
For all three labels the index is $J_M^3$. For example, the weight-two and weight-four normalized vectors together have index 27 per label, although each vector separately is primitive. These conclusions concern the actual translated scalar projection. The inverse estimate is on the independent unit marking. The full synchronized secondary coefficients and both original cup classes still require a comparison.

## A triangular valuation matrix

For each label $i$ and $1\le m\le M$ take a geometric torsion point $P_{i,m}$ of exact order $2sm$ with $[sm]P_{i,m}=T_i$. Such points exist by the characteristic-zero structure of elliptic torsion. The cyclic group they generate has exactly one nonzero two-torsion point. At this point the divisor order of $f_{j,n}$ is zero for $j\ne i$. Indeed if $T_j+nP_{i,m}$ lies in $E[s]$, then $T_j=\pm snP_{i,m}$ since $s$ is odd. For $j=i$ the signed order is
$$
 A_{mn}=s^2\mathbf1_{n/(sm)\text{ is an odd integer}}
                -\mathbf1_{n/m\text{ is an odd integer}}.
$$
This follows directly by pulling back the two divisors in $\operatorname{div}(\theta_s)$ through $[n]$ and a translation. The multiplication maps are étale in characteristic zero. In particular $A$ is upper triangular with diagonal $-1$.

These rows are simultaneous on a single arithmetic mark. Use [RA105](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/26878e6943fb6a2b423a05aaa6d536a93981f75e/research/relative-addition-geometry/23-height-and-simultaneous-rank.md) with the normal field of the finitely many indicated torsion points and square roots of their abscissae, including the fields used for any retained weight-four tests. Their degrees are bounded in terms of $M,s$. Their defining heights satisfy $O_{M,s}(1+h)$ by the fixed division polynomials and the primitive-element construction of RA105. Choose distinct split primes $r_{i,m}$ away from $2sM!abc$, discriminants, and any previous witnesses, by the repeated polynomial-value argument in RA105. Good reduction preserves exact orders on this torsion. Every selected point has order greater than two and nonzero abscissa, so the abscissa is étale there and taking the local square root of the abscissa is étale as well. Choose $B$ congruent to that square root to exactly first order at $r_{i,m}$ and put $x(P)=B^2$. The Chinese remainder and real-interval construction of RA105 preserves the original formal conditions, gives a nontorsion mark and the stated fixed-parameter height estimates. One can retain the finitely many RA106 real rank tests at weight four by its fixed-size list construction. At the selected primes the ratio has good integral numerator and denominator after canceling the common vertical factor, by the division polynomial and $s$-torsion étaleness. Transversality now gives the specified order, including $s^2-1$ on a zero section. The two possible local signs of the ordinate have the same order. This reproduces the three diagonal blocks $A$ on the arithmetic values. [Division polynomial and pullback](https://math.mit.edu/classes/18.783/2021/LectureNotes5.pdf) · [Earlier fixed-weight witnesses](59-translated-arithmetic-marking.md).

Let $Z_{mn}=\mathbf1_{n/m\text{ odd integer}}$, $S_{mn}=\mathbf1_{n=sm}$. Then $A=(s^2S-I)Z$. The inverse is integral: $Z^{-1}$ is Möbius inversion on odd multiples, and the geometric series for $I-s^2S$ terminates in this finite matrix. On odd integer $n/m$ the inverse entry is
$$
 -(\sum_{j:\,s^j\mid n/m} s^{2j}\mu(n/(ms^j))),
$$
and it is zero otherwise. Its absolute value is at most $(s^2/(s^2-1))(n/m)^2$. Given the vector of the selected valuations, multiply each block by $A^{-1}$ to recover the exponents on the original $3M$ labels. This is the promised integral retraction and proves saturation. In the logarithmic real metric a valuation at $r$ is its signed logarithmic coordinate divided by $\log r$. The squared Frobenius norm of one block is bounded by an absolute multiple of $(\sum_{m\ge1}m^{-4})(\sum_{n\le M}n^4)/(\log2)^2$. Disjoint support gives the same operator-norm bound on all three blocks. The forward norm on each fixed $M,s$ family is $O_{M,s}(1+h)$ by the height of the actual rational values. The growing-$M$ bound asserted here is for the inverse operator only. All exterior powers have the corresponding ordinary operator-norm bounds.

## Folding the actual signed stencil

The degree-$k$ scalar projection of the translated coefficient map $K(T_i+jP)\to K(P)$ is $(4j)^k$, from the honest top map $4j$ and elliptic map $[4]$ of RA104. The order-$k$ symmetric-power and smoothed polylogarithm construction exists for all these even weights on the stated realization inputs. The finite scalar Kummer interpretation uses coefficients prime to the smoothing; the rational functions and their valuation lattices themselves are defined independently of that restriction. [RA104](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/26878e6943fb6a2b423a05aaa6d536a93981f75e/research/relative-addition-geometry/22-global-translated-point-moments.md) · [Huber–Kings, Theorem 5.2.3](https://arxiv.org/pdf/1505.04574#page=18).

Take the signs $(-1)^{m-j}\binom{2m-1}{m-1+j}$ for $1-m\le j\le m$. Their weighted sum against $j^k$ vanishes by the degree of the polynomial. Hence the common denominator $\theta_s(T_i)$ cancels. Folding opposite arguments, using $T_i=-T_i$ and even $k$, gives the exponent on $f_{i,n}$,
$$
 4^k C_{mn},\qquad C_{mn}=(-1)^{m-n}n^{2m-2}\binom{2m}{m+n}
 \quad (1\le n\le m).
$$
Pascal's identity combines the two binomial coefficients and $j=0$ contributes zero. The entries of row $m$ sum to zero. At $m=3$ this recovers the signs and exponents $768(5,-32,27)$.

Write $t_m=m\gcd(2,m)$. The last two absolute coefficients are $m^k$ and $2m(m-1)^k$, of gcd $t_m$. Conversely for $p\mid m$, if $p\nmid n$ then $v_p\binom{2m}{m+n}\ge v_p(2m)$ using $(m+n)\binom{2m}{m+n}=2m\binom{2m-1}{m+n-1}$. If $p\mid n$, the factor $n^k$ supplies the required valuation since $k=2m-2\ge v_p(2m)$ for $m\ge2$. These are all primes of $t_m$, so the content is exactly $t_m$. The valuation retraction transports this calculation without an additional arithmetic index.

Finally in $\mathbb Z^M$ all normalized rows $C_{mn}/t_m$ lie in the primitive hyperplane $\sum_n e_n=0$. Deleting the first coordinate is an integral lattice isomorphism of this hyperplane with $\mathbb Z^{M-1}$. In columns two through $M$ the row matrix is triangular with diagonal $m^{2m-2}/t_m$. Its determinant is $J_M$. The primitive embedding of the whole coefficient lattice into the rational multiplicative group makes this the exact saturation index on the chosen arithmetic mark. In particular $\log J_M=M^2\log M-M^2/2+O(M\log(2M))$ by summing $j\log j$. A global metric argument using these jointly normalized weights must account for this finite index and the actual source comparison.

Run `python3 research/grh-comparison/check_joint_translated_units.py`. The checker reconstructs the signed stencils, uses cyclic groups to verify the divisor-incidence formula, checks Möbius inversion for prime and composite smoothing, and independently computes all maximal minors through $M=13$. It does not construct numerical arithmetic marks for growing $M$.
