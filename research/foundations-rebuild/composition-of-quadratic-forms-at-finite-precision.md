# Composition of quadratic forms at finite precision

**AP-007.6d.** The modular plane can be tested using only compositions of two sums of squares. An exponent above one suffices even for **a single fixed pair of scales**, with an integer error in each coefficient just above the square root of the number of variables in each group. The size of the modulus can be chosen independently of the size of the target. This last freedom yields a sufficient criterion using integral polynomials of high order of vanishing.

The field version of the partial-transpose connection has prior sources. See [Sra, Theorem 3.2 and Corollary 3.3](https://hexagonmath.org/pdf/2611.01066v1), and for integer identities [Hrubeš, Wigderson and Yehudayoff](https://users.math.cas.cz/~hrubes/PDFs/IntercalateF.pdf). Here an exact integer identity is **not** required. We work modulo powers of two with an error at the real place. All coefficient comparisons below are formal polynomial identities, including in residue characteristic two.

## 1. Test and theorem

Let $N=2^n$, $n\ge1$, and use
$$
      P_N(x,y)=\left(\sum_{i=1}^N x_i^2\right)
                    \left(\sum_{j=1}^N y_j^2\right).
$$
Fix a real $h>1/2$ and integers $t,d$ with $h<t<d$. Set $H=N^h$, $T=N^t$, $M=N^d$. Define $b_n(h,t,d)$ as the minimum $b$ for which
$$
            T P_N=\sum_{\alpha=1}^b F_\alpha(x,y)^2+E(x,y)
                         \pmod M,\qquad \|E\|_{\rm coeff}\le H.       \tag{1}
$$
The $F_\alpha$ are arbitrary bilinear forms over $\mathbb Z/M$. The error $E$ has integer coefficients of bidegree $(2,2)$, bounded in absolute value in the ordinary monomial basis. No positivity condition is imposed on lifts of the congruence. Put
$$
             \sigma(h,t,d)=\limsup_{n\to\infty}
                                   \frac{\log_2 b_n(h,t,d)}{n}.
$$

**Theorem.** Put $a=t-h$. For all such parameters
$$
            \min(1,2a)\le\sigma(h,t,d)\le\min(\sqrt2,2a).
$$
In particular the exponent is **exactly $2a$ for $0<a\le1/2$**, irrespective of the modulus exponent. This precludes a superlinear test at a relative error as large as $N^{-1/2}$. For any fixed $h>1/2$, the following are equivalent.

1. For some fixed integers $t,d$ with $h<t<d$ there is a $\delta>0$ such that infinitely many $n$ require more than $N^{1+\delta}$ squares.
2. There exists a rational modular spectral plane.
3. For every sequence of parameter pairs with $t\to\infty$ and $d-t\to\infty$, the exponents $\sigma(h,t,d)$ tend to $\sqrt2$.

Thus one could try, for example, $h=3/5$, $t=2$ and any large fixed $d$. No assertion that this particular choice has superlinear growth is needed or follows here. The criterion uses the comparisons of [AP-007.6b](one-integral-comparison-in-three-presentations.md) and [AP-007.6c](the-plane-and-two-ranks-over-finite-rings.md), without a plane existence theorem. A released plane theorem of course gives item 3.

## 2. Two integral operations

Write $X_{ij,kl}=\delta_{ik}\delta_{jl}$ and $(V^\Gamma)_{ij,kl}=V_{il,kj}$.

**Polarization with no division.** For each square in (1), let $a_\alpha$ be its column of bilinear coefficients, and put $G=\sum_\alpha a_\alpha a_\alpha^{\mathsf T}$. In (1) substitute $x+x',y+y'$ and extract the coefficient of $x_i y_j x'_k y'_l$. This gives
$$
                  4T X \equiv 2G+2G^\Gamma+E'\pmod M,\qquad
                  \|E'\|_\infty\le 4H.                       \tag{2}
$$
Here and below the congruence refers to the equality, and the bound refers to the indicated integral error. Each output error is one input coefficient times 1, 2 or 4. In particular we have two matrix products of inner dimension $b$.

**Doubled products.** Conversely any product of bilinear forms $f,g$ gives $2fg$ as a sum of at most nine squares modulo $M$. Use $(f+g)^2-f^2-g^2$ and represent $-1$ by four squares modulo $M$. For example $2^2+1^2+1^2+u^2=-1$ if $u^2=-7$. Start with $u=1$ modulo 8. For each $j\ge3$ either this representative already solves the congruence modulo $2^{j+1}$, or add $2^{j-1}$, which preserves the congruence of the **square** modulo $2^j$ and flips its next bit. The root itself need not stay fixed modulo $2^j$. Smaller moduli follow by reduction. The bound of nine is only for convenience.

## 3. Two different square-root scales

The real error relative to the target is $H/T=N^{-a}$. First we determine the cost on the side $a\le1/2$ of the transition. Section 4 will use a separate square-root threshold on the **absolute** coefficient error for rounding arithmetic approximations.

**Lower bound.** In (2) fix $j=l$ and keep the first
$$
                      m=\lfloor\min(N,(T/H)^2)\rfloor
$$
indices in the other two slots. Let $A$ be the resulting real integral matrix $4T I_m-E'_{\rm slice}$. Its columns have Euclidean norm at most $4T+4\sqrt m H\le 8T$ and eventually $\operatorname{tr} A\ge 2Tm$. Thus
$$
        \operatorname{rk}_{\mathbf R} A\ge
             |\operatorname{tr} A|^2/\|A\|_F^2\ge m/16
$$
by the trace norm inequality. Take a nonzero minor of order $l$ equal to this rank. It is at most $(8T)^l$ in absolute value. On this slice $G^\Gamma_{ij,kj}=G_{ij,kj}$ exactly, so the two contributions are the same Gram matrix: after lifting the coefficient columns once, $A=4G_{\rm slice}+MZ$ for an integral $Z$, with $\operatorname{rk}G_{\rm slice}\le b$. By multilinearity the minor is divisible by $M^{\max(l-b,0)}$. Hence
$$
             b\ge l\left(1-\frac{\log(8T)}{\log M}\right).
$$
This gives the lower exponent since $d>t$. There is a modest finite-size strengthening when \(4\mid M\) and \(M>4\): extract the factor \(4\) on each row of \(4G+MZ\) and apply the same minor lemma with modulus \(M/4\). For \(b\le l\) the nonzero minor is divisible by \(4^b M^{l-b}\), so
\[
 b\ \ge\ l\,\frac{\log M-\log(8T)}{\log M-\log4}.
\]
This does not change the exponent. Xavier Callens's [independently replayed Lean support](lean/ap-007-6d/README.md) formalizes the doubled product, trace–rank and minor divisibility, including this Gram-slice specialization. The asymptotic theorem remains a paper proof. The use of a minor avoids any need to bound the error operator norm by the target on all coordinates.

**Integral upper bound.** The integral two-cut decomposition of $X$ in [AP-007.6c §2](the-plane-and-two-ranks-over-finite-rings.md#2-bounds-which-need-no-plane) has total size $N^{\sqrt2+o(1)}$. Substitute $x_i y_j x_k y_l$ and sum the entries. Each rank-one matrix term, on either cut, gives a product of two bilinear forms. Multiply one factor by $T/2$ and use the doubled product rule to obtain exponent at most $\sqrt2$, even with $E=0$.

**Small real coefficients.** For the other upper bound it suffices to treat $a<1/\sqrt2$. Then $t>2a$. For $t=1$ this follows from $h>1/2$, and for $t\ge2$ it is automatic. Put $s=\lceil K N^{2a}\log N\rceil$ with $K$ a large absolute constant. Choose integers $w_1,\ldots,w_s$, each equal to $\lfloor\sqrt{T/s}\rfloor$ or one more, so that
$$
      \left|\sum w_i^2-T\right|\le 2\sqrt{T/s}+1=o(H),
                 \qquad \sum w_i^4\le 16 T^2/s .
$$
For the first bound switch from the smaller to the larger value one at a time until reaching $T$. The error estimate uses $\sqrt{T/s}/H=O((T\log N)^{-1/2})$.

Take the bilinear coefficients in form $i$ to be $w_i$ times independent uniform signs. For each distinct pair of positions, the inner product of the corresponding coefficient columns is a sum of independent signs times $w_i^2$. The probability that it exceeds $H/4$ in absolute value is at most $2\exp(-H^2/(32\sum w_i^4))$. For $K$ large this is less than $N^{-5}$. There are fewer than $N^4$ pairs. Some choice works for every pair. A nondiagonal monomial involves at most four such ordered inner products, and the diagonal coefficients obey the first bound above. This proves the claimed upper bound even before reduction modulo $M$.

## 4. What failure of a plane would produce

Suppose there is no modular plane. By [AP-007.6c §§4–5](the-plane-and-two-ranks-over-finite-rings.md#4-a-four-point-witness-from-a-perimeter-gap), the perimeter approximation there works for every prescribed scalar and arbitrary fixed exponential accuracy. In detail the absence of a plane precludes a four-point witness. Comparison (4) there and the signed presentation in AP-007.6b work uniformly in the target scalar, including for the leftover bits.

Fix $0<\eta<2h-1$. Use $J\le N^\eta$ signed perimeter terms with scalar target $T/(2M)$ and entry error at most $N^{-d-1}$. On multiplying by $M$ we get, modulo integer multiples of $M$, an approximation to $(T/2)X$ with error at most $N^{-1}$. Each unscaled term factors in one of the two cuts through at most $N$ coordinates. For the factorization obtained by cutting the cheaper opposite edges, each entry of a factor is an integer of magnitude at most $N$, by summing the one internal edge on its side.

Expand just the first vector of each rank-one product in signed binary bit vectors, absorbing the bit weight and the original real scalar into the second vector. This gives
$$
                 L\le (n+1) JN
$$
products across the two cuts, all first vectors signed. Round each entry of each second vector independently to one of the two nearest integers with probabilities giving its original mean. At a fixed tensor entry the rounding error is a sum of at most $L$ independent centered variables, each bounded by one. The probability of absolute error above $H/16$ is at most $2\exp(-H^2/(512L))$. This is $o(N^{-4})$ since $2h>1+\eta$. By the union bound one can achieve simultaneous error at most $H/8$ including the original residual. The resulting residual is integral since $T$ is even.

Contract with $x_i y_j x_k y_l$ and double. Each error coefficient sums at most four entries before doubling, so (1) holds by the doubled product rule, with $b\le9L$. Sending $\eta\downarrow0$ gives $\sigma\le1$. This proves $1\Rightarrow2$ without importing the perimeter lower bound.

## 5. The other direction

Suppose there is a modular plane. In (2) divide by $4T$, keeping the two products separate. The high error has entries in $(M/(4T))\mathbb Z$, the low error is bounded by $H/T$, and the two products have dyadic factors with logarithmic heights $O_{d,t}(n)$ using integral lifts and a scalar on one side. Along parameter pairs from item 3 the two precision exponents $d-t$ and $t-h$ both tend to infinity.

If the exponents had lower limit below $\sqrt2$, pick $1<\alpha<\sqrt2$ above that lower limit. Use the fixed large block $k$ and two supplies $B_k,C_k$ from [AP-007.6c §6](the-plane-and-two-ranks-over-finite-rings.md#6-a-plane-forces-the-sharp-exponent-even-with-both-errors). For any prescribed dyadic accuracy $c$ choose one pair with $\sigma<\alpha$ and both precision exponents greater than $c+2$. Then for all sufficiently large $n=km$ the $b\le2^{\alpha n}$ columns in each product fit on the central wires. As there, keeping only the pure sectors and folding supplies a dyadic restriction of $(B_k\oplus C_k)^m$ to the desired accuracy for $X_1^{km}$. This contradicts the strict price inequality. Thus $2\Rightarrow3$, and $3\Rightarrow1$ is immediate.

## 6. A sufficient condition via order of vanishing

Here is a possible way to exploit the separate scales. Take integral homogeneous polynomials $f_N$ of degrees $D_N>0$ on the ordinary coefficient vectors of biquadratic forms. It suffices to exhibit them for infinitely many $N=2^n$ with the following properties, for fixed positive $A,B,\kappa,\delta$.

- The coefficient sum in absolute value is at most $N^{A D_N}$.
- They are nonzero throughout the real coefficient box of radius $N^{-B}$ around $P_N$.
- At every integral sum of at most $N^{1+\delta}$ squares of integral bilinear forms the order of vanishing is at least $\kappa D_N$. This means all translated terms of total degree less than $\kappa D_N$ vanish.

Indeed fix $h>1/2$, choose $t>h+B$ and then $d>t$ with $\kappa d>A+t+1$. If (1) held with that few squares, lift the forms integrally. The integer $f_N(TP_N-E)$ is nonzero by homogeneity and the box condition, and has magnitude at most $N^{(A+t+1)D_N}$. Yet expansion around the lifted sum of squares makes it divisible by $M^{\lceil\kappa D_N\rceil}$. This is impossible. No bound on the growth of $D_N$ is needed.

This last argument isolates the strength needed of a polynomial obstruction. Merely vanishing with order one at unbounded degree would not justify using a fixed $d$ here. The test does not require a column of bilinear coefficients to be a signed coordinate vector.

**Attribution and status.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/241d7ad691c74af8971c4e8b02088bdda51feffa/research/foundations-rebuild/composition-of-quadratic-forms-at-finite-precision.md). Euler's integration checks the dyadic coefficient extraction and tightens the sliced lower constant using the coincident Gram terms. Paper proof. The integration replay checked 11,178 formal coefficient extractions over six dyadic moduli and square-root lifts through $2^{19}$; these controls do not establish the asymptotic comparisons. The equivalence and the small relative-precision calculation do not require a released existence theorem. A direct proof of item 1, for instance by the sufficient condition in §6, remains open in this approach.
