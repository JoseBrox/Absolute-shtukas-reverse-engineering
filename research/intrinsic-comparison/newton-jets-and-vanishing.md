# CP104-N/J/V. Formal parameters, small-slab jets and arithmetic vanishing

[Arbitrary star comparison](arbitrary-star-laws.md) · [Earlier tight Newton estimate and data conventions](tight-newton-cuts.md) · [CP-104](../../checkpoints/CP-104-artin-periods-and-arbitrary-stars.md)

## 1. Gauss coefficients for arbitrary star tensors

Use CP104-S with any real Gauss valuation on the rational function field in $l$ variables. For degree $\le d$, write $r_n=\binom{nd+l}{l}$. With the notation of CP103-N and width $W$ of the sites, every polynomial tensor on a fixed star satisfies
$$
                 |\Pi_t(T)-f_n|\le \frac{W}{n}\log r_n,
 \quad f_n=\frac1n\max_\alpha\left\{
                  \Pi([X^\alpha]T^{\otimes n})-t\cdot\alpha\right\}.
$$
Indeed the ordinary sum of $r$ tensors is a restriction of their block sum and costs at most the maximum plus $W\log r$. Expanding the power gives one bound. For the other, pass to a constant valued extension with infinite residue field, allowed by (3) of CP104-S. Select $r_n$ tuples of units at which the evaluation matrix for the monomials of degree $\le nd$ is invertible modulo the maximal ideal. Such tuples exist since distinct monomials are linearly independent on the torus over an infinite field. The inverse has integral entries. Apply it to the evaluations $T(uX)^{\otimes n}$ to recover any coefficient times its monomial. Each evaluation has identical value by the invariant Gauss valuation and (3). Apply the same sum bound. The proof does not need tight support at any stage.

## 2. Arbitrary nested Newton states on a star

Use the deformation data of [CP103-N Section 2](tight-newton-cuts.md) taken from [OpenAI A5](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1321-L1418). Keep the same star for all tensors and remove **every** tightness hypothesis. Take $C=H_t(T)$, $C_i=H_{t+w_i}(S_i)$ and $G_v=\lambda M_v+\sum_i m_i(C_i-C)$. In the notation of CP104-S, we obtain
$$
  \sum_{v\notin\mathcal B} n_v(C-P_{v,t}(T))
      \le \sum_{v\in\mathcal B}n_v G_v.            \tag{1}
$$
The earlier entropy saving on tight stars need not be sacrificed there.

**Proof.** Choose contractions $L$ in $N$ slots with shapes $q$ and nonzero coefficients $a=[X^\alpha]L(T^{\otimes N})$ attaining the Gauss minimum, so
$$
              C_N=E_c(q)-t\cdot\alpha/N\longrightarrow C .
$$
Before applying the product formula choose the shape maximizing $E_c$ **at this same $\alpha$** on $X_0=[X^\alpha]T^{\otimes N}$, breaking ties by total unweighted entropy. This only improves $C_N$ and keeps it at most $C$. Use (6) of CP104-S on $X_0$ with all archimedean coefficient tensors $[X^\alpha U^\beta]S^{\otimes N}$ as tests. There are polynomially many, and this supplies a single contraction with $a\ne0$. At the new shape the selected monomial need not attain the Gauss minimum, but its value alone is a lower bound for (3).

For each finite place outside the deformation set, (3) gives $P_{v,t}(T)\ge C_N-\lambda v(a)/N$. Also $P_{v,t}\le C$ by integrality and the same formula. Sum on any fixed finite sublist. Since $a$ is integral, the product formula bounds the valuation sum by $\sum_{v\in\mathcal B} n_v\log|a|_v$.

At each deformation place expand $a=\sum_\beta b_\beta d^\beta$ using $b_\beta=[X^\alpha U^\beta]L(S^{\otimes N})$. Delete maximal zero prefix sums as in CP103-N, choose a remaining nonzero term of largest modulus, and set $e=(\alpha,\beta)$. There are polynomially many exponents. Each state has a nonzero coefficient at its retained prefix in $L(S_i^{\otimes N})$, so (3) on the **same contraction** gives
$$
                      C_i\ge C_N-w_i\cdot e/N .
$$
At finite places $|b_\beta|_v\le\exp(NM_v-\rho\cdot e)$ by the ultrametric inequality and integral entries of the contraction. At infinity Cauchy's estimate on the **vector** polynomial in the Frobenius norm gives this same bound on the coefficient tensor, then (6) adds only $O(\log(N+1))$ to the exponent. The radii condition therefore gives
$$
 \frac{\lambda}{N}\log|a|_v
   \le \lambda M_v+\sum_i m_i(C_i-C_N)
           +O(\log(N+1)/N).
$$
Take the limit for the fixed finite sublist, then the supremum. If the maximizing sequence uses bounded degrees, repeat each witness on disjoint slots to make $N$ tend to infinity. This proves (1). The argument allows arbitrary cancellation along nested prefixes. For crossing subsets the same proof requires nonvanishing of the selected partial groups **after the signed determinant contractions**. Positivity of the original entries alone does not ensure this here.

## 3. What an analytic window jet reads in the residue tower

Use the precise hypotheses of OpenAI's [Section N1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10515-L10641). Write $q=p^f$, $v=\kappa\log p$, $L>k+E/v$, $Z=\mathcal O_q/p^L$, and $j\le k$ positive. Keep the floor tap and the specified common context. An admissible interval $D$ has $D_+/D_-\le q$, $D_+(t-a)\le E$ and $t\ge a$. For a full $q$-period satisfying $D_+(t-a)\le v$, their small-slab theorem identifies the reading with a tap on $x\bmod p^j$. This analytic statement is an **external input**. We identify the finite label explicitly.

Write $x$ on a fixed unramified integral basis, let $H_x$ be its CP103-U residue curve and put
$$
                \mathcal D_j(x)=[z^{p^{j-1}}]H_x(z).
$$
This is well defined on $Z$. Two such labels are equal if and only if $x-y\in p^j Z$. In fact if the $i$-th coordinate difference has order $b<j$, the coefficient of $h_{i,p^{j-1-b}}^{p^b}$ in **the difference of the two labels** is nonzero. Its two separate values are $\binom{x_i}{p^b}$ and $\binom{y_i}{p^b}$ modulo $p$, the respective $b$-th digits by expanding the series power in base $p$. Conversely all monomials in the label depend only on the tuple modulo $p^j$. Thus the finite label sets are bijective, with addition and multiplication induced by the marked coefficient laws. The same applies on a subring with its own full period. In particular $\mathcal D_j(p^{j-1}x)=\mathcal D_1(x)^{p^{j-1}}$ by the series identity.

The complete alphabet has size $q^j$. With the source sector weight $\omega(I)$ its log size times $\omega(I)(t-a)$ gives exactly $j\omega(I)\log q\,(t-a)$, the full-period capacity. This identifies the quotient and the numerical normalization under the source theorem. It does not construct its probe or derive convexity, arbitrary short intervals or multiplication budgets. A Hasse order is a valuation of a polynomial at a center. The residue label records a class of **arguments**. Equating those two objects would be a type error.


## 4. CP104-V. An all-depth vanishing theorem on rational charts

Use exactly [project-11 M56484, lines 80–end](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M56484.lean#L80-L122), with the ordinary factor lift of [M58801](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M58801.lean#L18-L37). This extends [CP100-P](finite-arithmetic-rule-and-vanishing.md) to controlled rational parametrizations and number-field norm factors. We use its polynomial idea, not the general vanishing result of the release.

Take either the integer problem `v285448` or the number-field problem `w763284`, with $k,n\ge1$. Let $d$ be the field degree, one over the integers. Write $a$ for the number of input coordinates and $t$ for the number of factors at a stage (one in the norm problem, and take at least one in bounds). Keep the size, coprimality, vanishing of the given relations and positive gap hypotheses of the relevant problem. Thus at each used stage the positive factor magnitudes $m_f$ including their powers satisfy
$$
          \prod_f m_f\ge\exp((\gamma+1/k)J).
$$
A zero power contributes one. The field case uses the absolute norm raised to the indicated power.

**Additional hypotheses.** There are $m$ integer parameters $b$, nonnegative weights $\sigma$, and a common chart $P_i/R$ giving $z_i=P_i(b)/R(b)$, where $R\in\mathbb Z[Y]$, $R(b)\ne0$, $P_i$ have coefficients in $\mathbb Z$ or $\mathcal O_F$, and all ordinary degrees are at most $h\ge1$. Every relation vanishes identically after rational substitution. Require $\log^+|b_l|\le\sigma_l J$, $\deg_\sigma P_i\le\tau_i$, $\deg_\sigma R\le\delta$, and log coefficient houses at most $J/Q$ on the chart. The weight $\deg_\sigma$ of a polynomial is the maximum of the weighted monomial degrees.

The following generous constants make the statement uniform in the number of stages, with the displayed dependence on depth $n$. Put
$$
 \begin{aligned}
 B&=\binom{m+h}{h},\qquad A=\binom{a+k}{k},\quad l=k^2+dk,\quad H=t l h,\\
 C&=1+\log B,\qquad C'=k(1+\log A+kC)+dkC,\\
 F_0&=(H+1)^m\log2+t C',\qquad Z_0=\log\binom{m+H}{H}.
 \end{aligned}
$$
It suffices that $J\ge Q\ge1$ and
$$
              (nk+H)\delta+(F_0+Z_0+HC+tC')/Q<1/k.                \tag{2}
$$
Under these assumptions the stated final null-space vanishing holds for **every sufficiently large prime**, with finite exclusions independent of the positive Witt depth among those satisfying (2) for the fixed ordinary data. In the field case use compatible embeddings as specified below. In fact all the stage spaces pull back to zero in the localized polynomial ring of the parameter digits.

**Arithmetic separation.** At a fixed stage write the substituted powered factors as $A_f/R^{l_f}$ where $l_f=kg_f$ in the integer problem (homogenize to degree $k$ first), or $l_f=dg$ in the field problem and $A_f=(\prod_\nu P_{u,\nu})^g$ where $\nu$ runs through all embeddings. The norm polynomial is integral over $\mathbb Z$ coefficientwise and rational by conjugation symmetry. The $A_f$ are nonzero integer polynomials of degree at most $lh$. Their coefficient one-norms have log at most $C'J/Q$, by submultiplicativity, the numbers of terms on the chart and the given small integer coefficient bound. In the norm case use the product of the coefficient one-norms at the embeddings.

For each $A_f$ remove its positive content and every primitive irreducible factor dividing $R$. Take the primitive integral lcm $L_0$ of the remainders. Each removed primitive part divides $R^H$ up to sign by Gauss's lemma and the ordinary degree bound. Hence each $m_f$ divides the nonzero integer
$$
             L_0(b) R(b)^H\prod_f \mathrm{content}(A_f).
$$
Indeed $|A_f(b)|=m_f |R(b)|^{l_f}$ and the displayed common integer is a multiple of each $A_f(b)$. Coprimality or the single norm factor gives the same divisibility for their product.

The polynomial $L_0$ has degree at most $H$ and divides $\prod A_f$ over $\mathbb Z$. Its log coefficient height is at most $F_0 J/Q$. To verify the bound substitute $Y_j=Z^{(H+1)^{j-1}}$, which separates all monomials of degree at most $H$ in both polynomials. The resulting integral divisor has degree at most $(H+1)^m$ and Mahler measure at most the coefficient one-norm of the product. This last assertion follows by multiplicativity, measure at least one for a nonzero integer polynomial, and Jensen's circle formula. Expansion over the roots bounds each coefficient by $2^{(H+1)^m}$ times this measure. If there are no parameters use the constant case directly.

Consequently
$$
   (\gamma+1/k)J
   \le(\deg_\sigma L_0+H\delta)J+
         (F_0+Z_0+HC+tC')J/Q .
$$
By (2) we have the strict separation $\deg_\sigma L_0>\gamma+nk\delta$. This uses the **actual arithmetic point**, so a low-weight class surviving a relation ideal without a nonzero value is irrelevant.

**Reduction and digit substitution.** Outside a finite set of primes the stripped lcm reduces to the lcm of the reduced numerators away from $R$, up to a unit in the localization. One verification is to keep the finite list of distinct primitive irreducible factors and preserve every pairwise gcd-one condition upon reduction. For two factors of degrees $d_1,d_2$, a common positive-degree divisor is equivalent to a nonzero syzygy $Uf+Vg=0$ with $\deg U<d_2$ and $\deg V<d_1$, by unique factorization. The injective characteristic-zero matrix stays injective outside finitely many primes, also over algebraic closures. Keep all relevant coefficients nonzero and exclude primes dividing $R(b)$ or the prescribed nonzero integer $M$. The separation of weighted degrees then persists.

For the field case choose a prime of the normal closure above an unramified $p$ and embed its local integers in $W(\overline{\mathbb F}_p)$ by unramified extension. Compose with all $d$ embeddings of $F$. This gives the required product identity on all algebraic integers. Substitute the corresponding conjugate charts on a **common** parameter tuple. Put $D=p^{n-1}$. On parameter digit polynomials use raw weights $\sigma_l p^j$ and divide by $D$. Write $R_0$ here for the ordinary reduction of $R$ on bottom digits. It is inverted. Here is a common clearing bound that allows $n$ to enter (2) explicitly. Write $W=R(Y)$ for the value on the universal Witt parameter tuple. Its digits $W_j$ have raw weights at most $\delta p^j$, and the analogous numerator bound is $\tau_i p^j$. Indeed digit $j$ of a sum is weighted homogeneous of weight $p^j$, and of a product is separately of that weight in each argument, by the triangular ghost equations over the integers. Constants have parameter weight zero. Now
$$
      W=[R_0]\,(1+V(z)),\qquad z_{l-1}=W_l/R_0^{p^l}\quad(l\ge1)
$$
with Teichmüller brackets and Verschiebung $V$. In length $n$, $V(z)^n=0$, since the kernel of projection to the bottom digit has $n$-th power zero over a characteristic-$p$ ring (use $V(x)V(y)=pV(xy)$). Invert the second factor by the finite geometric series. Digit $j$ of a power of exponent $a$ admits common denominator $R_0^{a p^j}$ and numerator weight at most $a\delta p^j$ by separate homogeneity. The addition law combines the powers with a common bound $(n-1)p^j$ on the denominator exponent and $(n-1)\delta p^j$ on numerator weight. Multiplication by $[R_0^{-1}]$ adds $p^j$ to the exponent. Thus digit $j$ of $P_i(Y)/R(Y)$ clears with $R_0^{np^j}$ and has cleared weight at most $(\tau_i+n\delta)p^j$. There is no assumption of uniform inverse complexity in the depth.

**Vanishing.** Induct on the null stage. The initial space is zero. Every element of the relation space pulls back to zero since it is an evaluation on zero relation vectors of a polynomial having zero constant term. At the successor, handle just the added intersection. By the two degree cuts each monomial in $G$ has raw degree $\sum e_{ij}p^j\le kD$ and raw weighted degree at most $\gamma D$. Thus
$$
               R_0^{nkD}\,G(P/R)
$$
in digit coordinates is a polynomial of raw weight at most $(\gamma+nk\delta)D$. For each factor the membership in the product of spaces in `null` implies divisibility in the localization by $(\overline{A_f}/R_0^{l_f})^D$. Indeed the previous space and the relation term die. The ordinary lift sends the variable to its bottom digit raised to $D$, and the integer polynomial coefficients reduce into the prime field. In the norm version take the product of the bottom conjugates first, then its power, giving exactly the reduced norm polynomial to the specified exponent. Hence the cleared polynomial is divisible by $\overline{L_0}^{\,D}$ in the polynomial ring, since the divisor is coprime to $R_0$. Its weight would be strictly too small if nonzero, by additivity of weighted degree on products. This proves zero and closes the induction. Specialize at the integer Witt tuple $b$, where the denominator is a unit. This proves the claimed vanishing. ∎

**Example.** For any fixed depth take $k=32$, $b=(S,T)=(2^{Mm},2^m)$ with large integer $M$ and positive integer $m$ (here $m$ is an exponent, the number of parameters is two). Set $J=16Mm\log 2$, $\sigma=(1/16,\delta)$, $\delta=1/(16M)$, $R=T$, $P=(S,T^2,ST)$ and $\tau=(1/16,2\delta,1/16+\delta)$. The relation $X_1X_2-X_3=0$ holds identically and the chart is integral at $b$. Use the first coordinate as a single factor with exponent two over the integers, or with exponent one over a fixed quadratic field. In both cases the powered log size divided by $J$ is $1/8-2\delta$, so $\gamma=1/20$ works. Take $M$ sufficiently large for the first term of (2), then $Q$ and finally $m$ sufficiently large for the remaining size and discriminant conditions. The excluded integer may be one. This includes a genuinely non-polynomial chart in these parameters and every fixed positive depth.

**Boundary.** Chart identity is stronger than pointwise vanishing, and (2) can fail badly even for a graph. No such chart is known here for the free residual divisors needed in M41697. No unrestricted project-11 or Diophantine theorem is inferred. The argument uses the Witt coefficient realization, divisibility and a height comparison. It does not need the star theorem or the completed degree. This distinction matters when testing the necessity of the proposed foundations.
