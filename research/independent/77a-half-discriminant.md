# IR75a — A half-discriminant estimate for the prime cost of fixed q-Witt planes

**Unconditional improvement to [IR70a](72a-qwitt-prime-slopes.md).** For the same fixed-rank planes, fields and integral ghost orders as there, one can replace $-\delta_E$ by $-\delta_E/2$ in (2), and $\exp(\delta_E)$ by $\exp(\delta_E/2)$ in (3). The constants are still absolute. The prime-ideal input has an elementary proof from the completed zeta functional equation. In particular no lower bound for the class number or the regulator is needed.

## 1. A weighted prime-ideal inequality

Write $E$ for a number field of degree $g$, $D=|\operatorname{disc}E|$, and $\Lambda_E(n)$ for the coefficients of $-\zeta_E'/\zeta_E$ as in IR70a §4. For every real $T>1$,

$$
 \boxed{\displaystyle
 \sum_{n\le T}\frac{\Lambda_E(n)}n\frac{T-n}{T-1}
      \ \le\ \log T+\frac12\log D+
                     \frac g2\log\frac{T}{2\pi(T-1)} .}           \tag{1}
$$

In particular for $Y\ge2$,

$$
 \boxed{\displaystyle
 \sum_{p\le Y}a_E(p)\frac{\log p}{p}
 \le \sum_{n\le Y}\frac{\Lambda_E(n)}n
 \le \log Y+\frac12\log D-\frac g2\log(2\pi)+\log g+O(1) .}        \tag{2}
$$

Here $a_E(p)$ counts the prime ideals of norm $p$ and the constant is absolute.

**Proof.** Write $d_i$ for the local archimedean degrees, one per real place and two per complex place, so $\sum d_i=g$. The function

$$
     f_i(t)=2\exp(-\pi d_i t^{2/d_i}),\qquad t>0
$$

has Mellin transform $\pi^{-s/2}\Gamma(s/2)$ at a real place and $2(2\pi)^{-s}\Gamma(s)$ at a complex place. Put $f=*_{i} f_i$ with multiplicative convolution for $dt/t$. Its Mellin transform $G(s)$ is the product of the usual archimedean factors. The function is positive and decreasing. More precisely

$$
                     -t f'(t)\ge 2\pi t^{2/g} f(t).              \tag{3}
$$

Indeed in the convolution integral with $\prod t_i=t$ use $t_i=t^{d_i/g}u_i$, $\prod u_i=1$. The density is proportional to $\exp(-\pi t^{2/g}\sum_i d_i u_i^{2/d_i})$, with Haar measure on the first variables independent of $t$. Differentiation gives (3) by the weighted arithmetic-geometric mean inequality. The differentiations are justified by exponential decay at infinity in the logarithmic integration variables on the hyperplane of sum zero. This also applies if there is just one archimedean place, when no integral remains.

For $X>0$ define

$$
     A(X)=\sum_{\mathfrak a\ne0} f(N\mathfrak a/X)
         =\frac1{2\pi i}\int_{(2)}G(s)\zeta_E(s)X^s\,ds ,
$$

summing over nonzero integral ideals. The series and its derivative converge locally uniformly by Mellin inversion, or by the decay in (3) and its differentiated integral. Write $\kappa$ for the residue of $G(s)\zeta_E(s)$ at one. Then

$$
             A(X)=\kappa(X-\sqrt D)
                     +\frac X{\sqrt D} A(D/X).                    \tag{4}
$$

Indeed $D^{s/2}G(s)\zeta_E(s)$ is invariant under $s\mapsto1-s$, with only simple poles at zero and one of opposite residues. Shift to $\Re s=-1$ and apply the functional equation on that line. The standard fixed-field strip bounds and Stirling's formula justify this shift. No uniformity over the fields is needed to obtain the exact identity (4).

Take $X=T\sqrt D$. The crucial point is that the dual sum in (4) has a fixed sign and is increasing in its own argument. Consequently

$$
 \begin{split}
 A(X)&\ge\kappa(X-\sqrt D),\\
 A(X/n)&\ge A(X)/n-\kappa\sqrt D(1-1/n)
                       \ge \frac{A(X)}n\frac{T-n}{T-1}
                       \qquad(1\le n\le T),\\
 XA'(X)&\le A(X)+\kappa\sqrt D\le A(X)\frac{T}{T-1}.
 \end{split}                                                       \tag{5}
$$

For the derivative, differentiate (4) and drop $-\sqrt D A'(D/X)$. The cancellation of the unknown main mass is what permits $X$ on the $\sqrt D$ scale.

Give the ideals probability mass $f(N\mathfrak a/X)/A(X)$. By (3) and (5),

$$
       \mathop{\rm E}\big((N\mathfrak a/X)^{2/g}\big)
                    \le\frac{XA'(X)}{2\pi A(X)}
                    \le \frac{T}{2\pi(T-1)} .
$$

Jensen therefore bounds $\mathop{\rm E}\log N\mathfrak a$ by the right side of (1). On the other hand

$$
 \mathop{\rm E}\log N\mathfrak a
       =\sum_{n\ge1}\Lambda_E(n)\frac{A(X/n)}{A(X)}
       \ge\sum_{n\le T}\frac{\Lambda_E(n)}n\frac{T-n}{T-1}.
$$

The equality sums the prime-ideal divisors of each ideal with all their powers. This proves (1).

For (2) use $T=gY$ and discard the nonnegative summands beyond $Y$. The loss in removing the weight on $n\le Y$ is at most

$$
             \frac1{T-1}\sum_{n\le Y}\Lambda_E(n)
                  \le \frac{g}{gY-1}\sum_{n\le Y}\Lambda(n)=O(1)
$$

by the local degree formula and the ordinary Chebyshev bound. Also $g\log(T/(T-1))=O(1)$. This proves (2).

## 2. Application to the actual index

Use IR70a §§1–3 for a plane $W$ over $F$, with $E$ the Plücker field of $W$, $g=[E:\mathbf Q]$, $\delta_K=[K:\mathbf Q]^{-1}\log|\operatorname{disc}K|$ for each of $K=E,F$, and with $N$ divisible by all primes through $Y\ge2$. The local estimate (11) there gives

$$
 \mathcal E_N(W)\ge
     \sum_{p\le Y}\frac{\log p}p
                    \left(1-\frac{a_E(p)}g-b_p\right),
$$

where $0\le b_p\le1$ and

$$
     \sum_p b_p\log p\le
             B=2\delta_F+(g-1)(2h_\infty(W)+\log2).
$$

For completeness the error term satisfies
$\sum b_p\log p/p\le\log(2+B)+O(1)$ by splitting at $2+B$ and Mertens' estimate. Thus (2) proves

$$
 \boxed{\displaystyle
  \mathcal E_N(W)\ge
    (1-1/g)\log Y-\tfrac12\delta_E-\log(2+B)-O(1).}                \tag{6}
$$

If the local full-top condition holds throughout the indicated range, then $\mathcal E_N$ is zero for the primorial through $Y$, giving

$$
                     Y^{1-1/g}\ll \exp(\delta_E/2)(2+B).
$$

The proof charges every exceptional reduction from the original argument. It does not change the framed lattice or infer a comparison for a different moving plane. No optimality claim about the factor $1/2$ of the field term is made.
