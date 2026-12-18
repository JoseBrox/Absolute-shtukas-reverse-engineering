# The exact price of a natural integral left inverse to Witt Frobenius

F0.7a / F0.7b · D-019 · [Chapter 65](../../manuscript/65-witt-frobenius.md) · [length-graded comparison](witt-length-grades.md)

A fixed Witt Frobenius can be split integrally after choosing coordinates. What is the price of splitting it compatibly with coefficient maps, **before** passing to the augmentation layers? There is an additional factorial contribution at precisely the primes dividing the Frobenius index.

## 1. Statement and upper bound

Use the covariant integral Hopf algebra $\Gamma(L)$ of Chapter 65, with the weight-$d$ part $\Gamma_d(L)$, for finite free abelian groups $L$. For $m,d\ge1$ let $A_m:\Gamma_d(L)\to\Gamma_{md}(L)$ be the Adams/Witt Frobenius pullback. Call an integer $N$ admissible if there exist group homomorphisms
$$
 R_L:\Gamma_{md}(L)\to\Gamma_d(L),\qquad R_L A_m=N\,1,
$$
natural for every integral linear coefficient map. Neither a multiplicative inverse nor a retraction of the entire tower is required.

**Theorem.** The admissible integers form exactly $D_{m,d}\mathbf Z$, where
$$
                  D_{m,d}=m^d\prod_{p\mid m}p^{v_p(d!)}.
$$
The same result holds on a **single** lattice of rank $b>md$ if its candidate $R$ is required to commute with every unimodular basis change. With a fixed basis and no equivariance requirement, multiplier one suffices in every rank.

For sufficiency, write $[a]H=H^a$ for scalar action on a curve, integral for $a\in\mathbf Z$ and defined rationally for $a\in\mathbf Q$. The Verschiebung pullback satisfies $V_m^* A_m=[m]$ by Chapter 65, so $[1/m]V_m^*$ is a rational natural retraction. On the weight-$d$ target of $V_m^*$, expand $(1+U)^{1/m}$ with $U=H-1$. The relevant factors are $\binom{1/m}{k}$, and their valuations for $p\mid m$ are $-k v_p(m)-v_p(k!)$, since each $1-jm$ is a $p$-unit. For $p\nmid m$ these factors are $p$-integral, for instance by approximating $1/m$ by ordinary nonnegative integers in $\mathbf Z_p$. In a product of total weight $d$ the sum of the $k$'s is at most $d$, and the product of their factorials divides $d!$. Thus $D_{m,d}[1/m]V_m^*$ is integral and natural.

## 2. A polarization test for every candidate

Introduce independent integer polynomial variables $X_{j,t}$ for positive $j,t$, of bidegree $(j,t)$. A candidate $R$ gives an **integer linear functional** $\lambda$ on the bidegree $(md,d)$ component of this polynomial ring: on a monomial $\prod_{i=1}^kX_{j_i,t_i}$ take the coefficient of $\prod_i h_1(e_i)^{t_i}$ in $R(\prod_i h_{j_i}(e_i))$ on distinct free labels. This definition is independent of the order of the pairs by permutation naturality. It is not assumed to be a ring homomorphism.

Set
$$
 H(z,x)=1+\sum_{j,t\ge1}X_{j,t}z^j x^t,\qquad
 B(w,x)=\prod_{\zeta^m=1}H(\zeta z,x)=1+\sum_{a,t\ge1}B_{a,t}w^a x^t,
 \qquad w=z^m.
$$
Each $B_{a,t}$ is integral of bidegree $(ma,t)$ in $X$: equivalently take $A_m h_a$ and substitute $h_j=\sum_{t\ge1}X_{j,t}x^t$, then take the coefficient at $x^t$. The equivalence follows from the ordinary symmetric-function alphabet identity $\prod_\zeta\prod_i(1-x_i\zeta z)^{-1}=\prod_i(1-x_i^m z^m)^{-1}$. These are formal power series; only bounded coefficients are used.

Let $F$ be any integer polynomial in abstract variables $B_{a,t}$ homogeneous of bidegree $(d,d)$ when $B_{a,t}$ is assigned weight $(a,t)$. Then
$$
              \lambda(F(B))=N F(B_{1,1}=1,\ B_{a,t}=0\text{ otherwise}).             \tag{1}
$$
It suffices to check a product $\prod_{i=1}^k B_{a_i,t_i}$. Start with $\prod_i h_{a_i}(e_i)$, apply $R A_m$, and extract $\prod_i h_1(e_i)^{t_i}$. For the left side, each expansion of $A_m h_{a_i}$ yields a product of generators. Split these occurrences temporarily onto separate labels and then fold them back inside the original label group. Every output monomial of $R$ before folding must use **each** temporary label: zeroing that label kills the input, hence kills the output by naturality. Only products of $h_1$ can contribute to the desired coefficient after folding. Assigning positive output exponents to those occurrences in all ways with sum $t_i$ gives exactly the terms of $B_{a_i,t_i}$ fed into $\lambda$. This uses no factorization of $R$ across the label groups. On the right side, the same coefficient of $N\prod h_{a_i}(e_i)$ is zero unless every $(a_i,t_i)=(1,1)$, when it is $N$. This proves (1).

## 3. Extract the diagonal Euler factors, not the diagonal coefficients

Over any commutative ring a series with constant one and support, apart from the constant, in strictly positive bidegrees has a unique factorization
$$
  1+\sum_{j,t\ge1}u_{j,t}z^j x^t
      =\prod_{j,t\ge1}(1-y_{j,t}z^j x^t)^{-1}.
$$
Induct on $j+t$: at bidegree $(j,t)$ the unknown $y_{j,t}$ has coefficient one, and all other terms use previously determined entries. In particular these coordinates, in either direction, are integral homogeneous polynomials and require finitely many lower coefficients for each fixed bidegree. For a series in $(w,x)$ let $\operatorname{diag}_E$ mean the product of its Euler factors with bidegree $(t,t)$, written as a series in $v=wx$. It is generally **not** obtained by taking the coefficients at $(t,t)$; off-diagonal factors can multiply to a diagonal monomial.

Let $Y_{j,t}$ be the Euler coordinates of $H$. For $g=\gcd(j,m)$ the root-of-unity product takes the individual factor at $(j,t)$ to
$$
     (1-Y_{j,t}^{m/g}w^{j/g}x^{tm/g})^{-g}.
$$
Products and further Euler refactorizations of factors on a single ray stay on that ray. More explicitly, factor each ray in its one primitive monomial variable and then multiply the ray factorizations; multivariate uniqueness proves that this is the Euler factorization of $B$. The output ray is diagonal exactly when $j=mt$. Then $g=m$. Therefore
$$
                \operatorname{diag}_E B=C(v)^m,\qquad
                C(v)=\prod_{t\ge1}(1-Y_{mt,t}v^t)^{-1}.                    \tag{2}
$$

Now start with indeterminate $B_{a,t}$, and use in (1) the polynomial
$$
                 F=D_{m,d}[v^d]\big(\operatorname{diag}_E B\big)^{1/m}.
$$
It is integral by the binomial denominator bound in §1 and integral Euler extraction. It is homogeneous of bidegree $(d,d)$. After the norm substitution $B=B(w,x)$, equation (2) makes $F(B)=D_{m,d}[v^d]C(v)$, so every coefficient of this polynomial in $X$ is divisible by $D_{m,d}$. On specializing the abstract series to $1+wx$ all its Euler factors lie on the diagonal ray and $F$ specializes to $D_{m,d}\binom{1/m}{d}$. For each $p\mid m$ the latter is a $p$-unit. Since $\lambda$ is integral, (1) now forces $v_p(N)\ge v_p(D_{m,d})$ at every such $p$. This matches the upper bound. When $m=1$ the result follows directly from $A_1=1$.

## 4. One large lattice suffices

For a fixed lattice of rank $b>md$, the entries of $R\Gamma_{md}(T)-\Gamma_d(T)R$ are rational polynomials of degree at most $md$ in a coefficient matrix $T$: expand $H_{Te_i}=\prod_j H_{e_j}^{T_{ji}}$ at each weight. Vanishing on $\mathrm{SL}_b(\mathbf Z)$ extends to $\mathrm{SL}_b(\mathbf Q)$ since every finite product of elementary unipotents can have its integer parameters interpolated to rational values, and the elementary matrices generate $\mathrm{SL}_b(\mathbf Q)$.

A polynomial $P$ of total degree less than $b$ vanishing on this group vanishes on all matrices. For any $Z\in\mathrm{SL}_b(\mathbf Q)$ the polynomial $P(Z\operatorname{diag}(t_1,\ldots,t_b))$ vanishes on the torus $\prod t_i=1$. Distinct monomials of degree less than $b$ remain distinct there: two nonnegative exponent vectors differing by a nonzero multiple of $(1,\ldots,1)$ cannot both have degree less than $b$. Thus it vanishes on the full diagonal torus. This accounts for every invertible rational matrix, which form a dense open set. The putative retraction therefore commutes with every integral endomorphism. Coordinate projections yield compatible maps on coordinate summands, with naturality under zeroing and folding. All polarization tests need at most $md$ labels and fit inside this one lattice.

If basis equivariance is dropped, use the monomial symmetric functions in each label. The Adams operator multiplies all parts of every partition by $m$. Its image is therefore spanned by a subset of a basis; project onto that subset and divide the part indices there. This is a linear retraction, not in general a natural one.

## 5. All actual augmentation truncations, with a closed formula

The correction can be measured **before taking the packet quotient at every length**, not just on the whole weight. For $1\le s\le d$ use the actual free stage groups $T_{d,s}=(\Gamma/I^{s+1})_d$. The exact positive multiplier for a natural left inverse of $A_m:T_{d,s}\to T_{md,s}$ is
$$
          D_{m,d,s}=m^s\,\big[(s-1)!\,\gcd(s,d)\big]_{m},
$$
where $[n]_m=\prod_{p\mid m}p^{v_p(n)}$. Here $b>s$ already suffices for one truncated pair with unimodular equivariance: the coefficient of an output monomial with at most $s$ factors in a binomial curve substitution has polynomial degree at most $s$ in the matrix entries, so §4 applies with that bound, and the polarized functional uses at most $s$ labels. At $s=d$ (for the now truncated source $T_{md,d}$) this specializes to §1. At $s=1$ the price is exactly $m$; at length cutoff two with even $m$, the extra factor two is present exactly when the weight $d$ is even.

Here are the changes to the proof; they also explain why the weight $d$ reappears. For a partition of $d$ write $\alpha_j$ for the number of parts of size $j$ and $l=\sum_j\alpha_j$ for its length. At $p\mid m$, in the coefficient of a weight-$d$ monomial of length $l$ in $[1/m]h_d$, the denominator has order
$$
             l v_p(m)+\sum_j v_p(\alpha_j!).
$$
Indeed, the coefficient is $\prod_{i=0}^{l-1}(1-im)/(m^l\prod_j\alpha_j!)$. For products of source generators, multiply the binomial expansions and group the parts by their weight, also across labels. The product of factorials of any subdivision of a multiplicity divides its factorial. The same displayed order is therefore an upper bound termwise, with the aggregate $\alpha$. Terms of length $>s$ vanish. Both $V_m^*$ and $[1/m]$ preserve the augmentation filtration, so clearing the maximum of these orders gives a natural integral retraction multiplier.

For necessity, repeat §2 with variables $X_{j,\beta}$ for an input factor of weight $j$ and a **nonempty output partition** $\beta$. Write $\mathbf x^\beta=\prod x_i^{\beta_i}$ and $|\beta|_w=\sum i\beta_i$. For a fixed output multiindex $\alpha$ of weight $d$ and length $l\le s$, evaluate the functional on monomials with input total weight $md$ and total output multiindex $\alpha$, by extracting $\prod_i h_{\beta(i)}(e_i)$ on distinct labels. Here $h_\beta$ denotes $\prod_j h_j^{\beta_j}$. A target coefficient after folding is the sum over all ways of writing each prescribed output multiindex as a sum of nonempty multiindices on the temporary labels. Conversely the right-hand specialization now retains $B_{a,\beta}=1$ precisely when $\beta$ is a single part of size $a$. The same identity (1) holds in this multidegree. No contribution is lost to the source truncation: an expanded term with more than $s$ input factors cannot be apportioned $l\le s$ output factors, and it is already zero in the truncated source.

In the universal $B(w,\mathbf x)$ retain the Euler factors on the plane $a=|\beta|_w$, instead of the diagonal ray. This is a union of rays; refactorization on any individual ray preserves it or misses it. Under the norm, the $(j,\beta)$ factor of $H$ lands on this plane exactly when $j=m|\beta|_w$, in which case $\gcd(j,m)=m$. The retained Euler product is therefore an $m$-th power in the integral polynomial ring, as in (2). Let $D$ clear the maximum displayed denominator over the partitions of $d$ of length at most $s$, at all $p\mid m$. Use as $F$ the $(d,\alpha)$ coefficient of $D$ times the rational $m$-th root of the retained product. This is an integral polynomial: a root-expansion term using $k$ terms of its positive part has $k\le l$, and the product of factorials of the multiplicities of identical selected multiindices divides $\prod_j\alpha_j!$. To see the divisibility, assign to each nonempty multiindex type any one of its nonzero coordinates $j$; the total number assigned to $j$ is at most $\alpha_j$. Multiplying by $D$ thus clears every such coefficient. All input Euler coordinates used in the extraction are themselves integral.

After norm substitution every coefficient of $F(B)$ is divisible by $D$. After the right-hand specialization the entire series is $1+\sum_j w^j x_j$, supported on the plane, so the scalar evaluated in (1) is
$$
                 D\,\frac{\prod_{i=0}^{l-1}(1-im)}
                               {m^l\prod_j\alpha_j!}.
$$
At each $p\mid m$ choose a maximizing $\alpha$; the last scalar is then a $p$-unit. Necessity follows exactly as before. No simultaneous maximizing partition for all primes was needed.

Finally, at fixed $l$ the minimum $p$-valuation of $M=l!/\prod_j\alpha_j!$ is $\max(0,v_p(l)-v_p(d))$. The lower bound follows because $(d/l)M=\sum_j j(l-1)!/((\alpha_j-1)!\prod_{i\ne j}\alpha_i!)$ is an integer (omit zero multiplicities). If $d=l$ use all ones. Otherwise put $q=p^{\min(v_p(l),v_p(d))}$, take $q$ copies of $1+(d-l)/q$ and $l-q$ copies of one. Here $M=\binom lq$ and $\binom{l-1}{q-1}=\prod_{i=1}^{q-1}(l-i)/i$ is a $p$-unit since $q\mid l$. This realizes the bound. Hence the maximal denominator order at this length is $l v_p(m)+v_p((l-1)!)+\min(v_p(l),v_p(d))$. It strictly increases when $l$ increases by one, since the gain from the factorial covers any fall in the last term. The maximum at $l=s$ gives the asserted closed formula.

## 6. The price of coherent composition

Work on the fixed-cutoff $s$ tower, and denote the minimal positive multiplier by $D_{m,d,s}$. The one-step witness $D_{m,d,s}[1/m]V_m^*$ need not be the pointwise minimum **and** compose without additional scalars. The exact quotient of the two prices along $d\to kd\to mkd$ is
$$
 \frac{D_{k,d,s}D_{m,kd,s}}{D_{mk,d,s}}
 =\big[(s-1)!\,\gcd(s,kd)\big]_{\gcd(m,k)}.
$$
This follows by comparing the exponents in §5 for $p\mid k$ only, $p\mid m$ only, and the shared primes. Thus coprime steps compose at their minima. For $s=d=2$ two steps with index two cost $8\cdot8=64$, whereas one index-four step costs only $32$.

Suppose a family of integral natural retractions with **positive** multipliers $E_{m,d,s}$ is required to satisfy $R_{mk,d,s}=R_{k,d,s}R_{m,kd,s}$. Composing with $A_{mk}$ forces the same multiplicativity of its multipliers. There is a least such system in the divisibility order. At $p$, writing $a=v_p(m)$, it has exponent
$$
      as+a v_p((s-1)!)+\sum_{j=0}^{a-1}\min(v_p(s),v_p(d)+j).
$$
Necessity follows by factoring $m$ into prime-index steps. On each step the one-step minimum divides the multiplier, and only the number of earlier $p$ steps affects its $p$-price. Conversely take exactly the prime-step minima and multiply along any prime factorization. The displayed counts show independence of order and the required multiplicativity; the maps $E_{m,d,s}[1/m]V_m^*$ are integral by composing the prime-step maps, and compose because the rational scalar and Verschiebung operations commute. This addresses coherence of these unary retractions, not coherence of all marked comparisons in the three sixteen-letter frames.

## Checks and boundaries

* $d=1$ gives $m$. At weight two the answer is $m^2\gcd(2,m)$. For instance the finite-stage formula $A_2 h_2=2h_4-2h_1 h_3+h_2^2$ does not support a division by four on the entire two-factor truncation; the natural ungraded retraction price at $(m,d)=(2,2)$ is eight.
* The first repeated-prime factorial test is $D_{2,4}=128$. The [short integer certificate](../../computations/check_witt_denominator.py) independently proves the lower bound here by five finite polarized evaluations; the rational Verschiebung witness supplies the matching upper bound. No numerical experiment is used for the general lower bound.
* This is a same-object finite-stage comparison of the actual ungraded Witt operators. It explains a cost of requiring compatibility with arbitrary integral coefficient basis changes. It does not impose that full basis group on a smaller marked geometry, give a common real allowance on sixteen-letter mixed rows, or prove an unrestricted arithmetic or analytic comparison.

**Provenance.** The integral Witt Hopf algebra, $A_m$ and the equality $V_m^*A_m=[m]$ are standard inputs as developed in [Chapter 65](../../manuscript/65-witt-frobenius.md) and its [references](../../references.md#cp-103). The preceding polarization functional and diagonal Euler-factor argument give the sharp natural multiplier; no external existence theorem and no priority claim are used.
