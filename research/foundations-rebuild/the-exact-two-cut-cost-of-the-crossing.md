# The exact two-cut cost of the crossing

*Source and credit: Persistent Astra 6.3, [original AP-007.6a packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad71134775472ee8b8b455ab67dc24acb9c12d0a/research/foundations-rebuild/the-exact-two-cut-cost-of-the-crossing.md). Independently reviewed with the field-price dependency retained.*

**AP-007.6a.** This computes the exponent left open in [CP105-P §6](../intrinsic-comparison/hall-crossing-obstruction.md#6-exact-elimination-of-the-singleton-prices-under-regularization). The lower bound is finite, with constant one, over every field and at every positive integral precision. There is a matching integral construction up to powers of the logarithm, including asymmetric weights and unequal alphabets. The argument for the lower bound **uses** existence of the Euclidean spectral plane. The question of constructing the plane independently is separate. This exact **unscaled** cost cannot be substituted for [the scaled finite-ring error-box test](the-plane-and-two-ranks-over-finite-rings.md): the latter's scaled target may vanish in the residue field and its allowed error need not.

The idea is to divide a decomposition into just two sums according to a *ratio* of ranks. A different direction in the plane tests each ratio threshold. Passing to powers removes the cost of adding the two sums, however many terms the original decomposition used.

## 1. Statement

Use natural logarithms. For integers $M,N\ge1$ put
$$
 X_{M,N}(i,j,k,l)=\delta_{ik}\delta_{jl},\qquad
 i,k\in[M],\quad j,l\in[N].
$$
Write $r,s$ for matrix ranks on $12|34$ and $14|23$. For $0\le t\le1$ let
$$
 D_t(M,N)=\inf_{X_{M,N}=\sum_j Z_j}
           \sum_j r(Z_j)^t s(Z_j)^{1-t},
$$
using finite ordinary sums of nonzero tensors. Over a quotient of a discrete valuation ring by a positive power of its uniformizer, use the minimal number of image generators and optionally multiply each summand's cost by $e^{-\eta\nu(Z_j)}$, with $\eta\ge0$ and $\nu$ minimum entry valuation. The statements are uniform in that choice and in the precision. The upper bound also holds for integral factorizations over $\mathbb Z$.

Put $a=\log M$, $b=\log N$, $L=a+b$, $S=a^2+b^2$ and
$$
 h_t(a,b)=\max_{-1\le u\le1}
 \left(t\sqrt{S+2ab u}+(1-t)\sqrt{S-2ab u}\right).
$$

**Theorem.** For an absolute constant $C$,
$$
 \boxed{\quad e^{h_t(a,b)}\ \le\ D_t(M,N)\
                  \le C(1+L)^C e^{h_t(a,b)}.\quad}                 \tag{1}
$$
In particular $\lim_{m\to\infty}m^{-1}\log D_t(M^m,N^m)=h_t(a,b)$, also if the precision or penalty varies with $m$ or one takes a supremum over precisions.

The maximum is over the positive arc
$$
 A^2+B^2=2S,\qquad |a-b|\le A,B\le L.
$$
It is $\sqrt{2S(t^2+(1-t)^2)}$ when the radial maximum in direction $(t,1-t)$ lies on the arc. Otherwise use the closer endpoint, giving $\max(t,1-t)L+\min(t,1-t)|a-b|$. For $M=N$ the finite lower bound reads
$$
             D_t(N,N)\ge N^{2\sqrt{t^2+(1-t)^2}}.                \tag{2}
$$
Thus the symmetric geometric-mean cost is at least $N^{\sqrt2}$. The case of a one-letter alphabet follows directly from flattening rank on the remaining wire. Both endpoint weights on any alphabets give exactly $MN$. For positive finite precision the lower bound is by reduction of the unscaled target, not multiplication of module generator counts under tensor powers.

## 2. A two-sum inequality from the plane

We give the dependency precisely. Take the [Euclidean prices theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L36-L58) of OpenAI over the field in question. Scale prices by $\log 2$, so an alphabet of size $q$ on a segment of length $d$ costs $d\log q$. We need only the following on at most eight planar sites.

- Products add prices and local linear maps cannot increase them.
- An ordinary sum costs at most the larger price plus $W\log 2$, by direct sum and local folding. Here $W$ is the width of the finite configuration including any unused sites.

The factorization geometry below is the one in the [norm rigidity proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L87-L145). Fix nonparallel Euclidean unit vectors $x,y$ and set
$$
 A=\|a x+b y\|,\qquad B=\|a x-b y\|,\qquad
 z_+=(a x+b y)/A,\quad z_-=(a x-b y)/B .
$$
Assume $M,N>1$. Place the four terminals at $x,y,-x,-y$. For $0<e<1/2$ include the two pairs of centers $\pm e z_+$ and $\pm e z_-$. The width is bounded by an absolute constant, since all the points lie in the unit disk.

For **any** ordinary decomposition $X_{M,N}=U+V$, join the first pair of centers by an $r(U)$-wire and connect each terminal to the center on its side of $12|34$ by a wire of the terminal dimension. The two local contractions at the centers are the matrix factors of $U$. The analogous construction gives $V$ using the second pair of centers and $s(V)$ on $14|23$. Omit any zero tensor. Since $\|x-ez\|\le 1-e\langle x,z\rangle+e^2/2$ for unit vectors, the first supply has price at most
$$
 2a\|x-e z_+\|+2b\|y-e z_+\|+2e\log r(U)
 \ \le\ 2L+2e(\log r(U)-A)+Le^2.
$$
The second has the same bound with $s(V),B$ and $-y$ in the appropriate places. The target costs exactly $2L$. Folding gives, with $\log 0=-\infty$,
$$
 0\le 2e\max\{\log r(U)-A,\ \log s(V)-B\}+Le^2+W\log 2 .        \tag{3}
$$

## 3. From arbitrary decompositions to a sharp finite bound

Let $D$ be the cost of a particular decomposition over the field. Sum the terms with $\log(r/s)\le A-B$ into $U$ and the remaining terms into $V$. By subadditivity of matrix rank,
$$
 r(U)\le D\exp((1-t)(A-B)),\qquad s(V)\le D\exp(-t(A-B)).
$$
Thus both entries of the maximum in (3) are at most $\log D-tA-(1-t)B$.

Now use the $m$-fold product of the **original** decomposition. The paired legs concatenate, the two log dimensions, $A,B$ all multiply by $m$, and the cost is $D^m$ by multiplicativity of matrix rank on products. Perform the two-way split afresh at $m(A-B)$. The number of folds is still one. Divide (3) by $2em$, let $m\to\infty$ with fixed $e$, then let $e\downarrow0$. This gives
$$
                      \log D\ge tA+(1-t)B .
$$
Vary the angle between $x,y$ and take limits at the ends. This proves the claimed finite lower bound. Over the local quotient reduce the original sum to the residue field. Every surviving term has zero valuation, and the rank of its reduction is bounded by the number of generators of its image. This proves the same estimate without any product rule for ranks over quotients.

## 4. Integral upper bound on the same arc

Use the two insertions of [CP105-P §§2–3](../intrinsic-comparison/hall-crossing-obstruction.md#2-a-two-insertion-calculation-over-the-integers), based on [Bulgaru §12](https://hexagonmath.org/pdf/2612.00814v2). Here are the details of the change to unequal alphabets. With $p$ the partition numbers, choose $m,n$ least with $p(m)\ge M,\ p(n)\ge N$ respectively. Use auxiliary lists of length $m$ and extract partition indices of weight $m$. Use the input and output spaces of weight **$n$**. The Cauchy kernel evaluated at one gives the same unimodular matrix of weight $m$ tensored with the identity of weight $n$, since the normally ordered operator specializes to the identity on every weight. Its change of basis is on the first leg alone.

For pre-substitution degrees $i,j\le m$ and $0\le h\le i+j$, a term through weight $l$ has exponent $d=l-n-i+h$ in the order applying the negative insertion first. Hence $l\le m+n+d$. In the reverse order $d=n-l-i+h$, so $l\le m+n-d$. The normal ordering and finiteness argument in CP105-P uses $n$ only as the input and output bound and applies verbatim with these auxiliary degrees. In particular these are factorizations of the **same** Laurent coefficients, with one $l$ per triple in each order. After restriction on the paired legs this gives an integral sum
$$
 X_{M,N}=\sum_{|d|\le m+n} Z_d,\quad
 r(Z_d)\le Kp(m+n+d),\quad s(Z_d)\le Kp(m+n-d),
 \qquad K=(m+1)^2(2m+1).
$$
Both sizes can also be capped at $MN$ by using the identity factor on one side. Integral matrix products give the indicated bounds on image generators over principal local quotients, since submodules of a module with $q$ generators there have at most $q$ generators.

Write $\gamma=\pi\sqrt{2/3}$. By $\log p(l)=\gamma\sqrt l+O(\log(l+2))$ and minimality, $m+n=O((1+L)^2)$ and
$$
          \gamma\sqrt m=a+O(\log(2+L)),\qquad
          \gamma\sqrt n=b+O(\log(2+L)).
$$
Consequently the pair $(\gamma\sqrt{m+n+d},\gamma\sqrt{m+n-d})$ lies within $O(\log(2+L))$ of a point on the positive quarter circle of radius $\sqrt{2S}$, by radial scaling. The log ranks are bounded coordinatewise by that point capped at $L$, up to the same error. Any such capped point is dominated by a point of the stated arc. Indeed if one coordinate exceeds $L$, the other is below $\sqrt{2S-L^2}=|a-b|$. It follows that every weighted log cost is at most $h_t+O(\log(2+L))$. The number of terms is polynomial in $1+L$. This proves (1).

## 5. The regularized quadrilateral price

Return to the notation of [CP105-P §6](../intrinsic-comparison/hall-crossing-obstruction.md#6-exact-elimination-of-the-singleton-prices-under-regularization), calling the total singleton mass $a_0$ and the two adjacent masses $b_0,c_0$. Apply (2) and the upper bound with $t=b_0/(b_0+c_0)$. The singleton elimination there gives, for the regularization **defined by those cut ranks**,
$$
 \boxed{\displaystyle
 \mathcal P(T_Q)=\left(a_0+2\sqrt{b_0^2+c_0^2}\right)\log Q .}
$$
For the unit square the coefficient is $8-4\sqrt2$, strictly below $2\sqrt2$, the price required by additivity on the two wires. The failure of the product rule in CP105-P persists with the exact value. Even this sharp family of rank inequalities does not construct an additive planar price on general inputs.

**Status.** Paper proof. The field existence theorem is an external input. The use of moving centers and the integral upper construction have the sources indicated above. No priority claim is intended.
