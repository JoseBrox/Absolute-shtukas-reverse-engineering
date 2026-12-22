# Coefficient content at the two Witt endpoints

**External comparison on a supplied CP103-W input.** Antoine-Auguste Le Blanc, [*Arakelov geometry and global shtukas over Spec Z*, second edition, Theorem 11.4](https://hexagonmath.org/pdf/2612.03516v2#page=35), computes the ordinary coefficient content of a Frobenius displacement. The following specialization gives a direct check on two already defined forward maps of [Chapter 65](../../manuscript/65-witt-frobenius.md#cp103-w-one-integral-object-and-two-modifications). It is not a new construction of their coefficient lattice.

## The one-letter unit

Take $H(t)=(1-t)^{-1}$ and $s\ge2$. The values $q=1$ and $q=\zeta_s$, with $\zeta_s$ primitive of order $s$, both have source endpoint $q^s=1$. Evaluate the polynomial coefficient matrices at these parameters. Since
$$
       (B_s(1)H)(t)=(1-t)^{-s},\qquad
       (B_s(\zeta_s)H)(t)=(1-t^s)^{-1},
$$
their ordinary series quotient, with its constant term removed, is
$$
                       \Delta_s(t)=\frac{1-t^s}{(1-t)^s}-1.
$$
This is Le Blanc's displacement with $F=1-t$. For $N\ge1$ let $g_{N,s}$ be the positive gcd of the ordinary coefficients of $\Delta_s$ in degrees $1,\ldots,N$. Then
$$
 \log g_{N,s}
     =\log s-\sum_{\substack{d\mid s,\quad 1<d<s\\d\le N}}\Lambda(d),
 \qquad
 \Lambda(d)=
 \begin{cases}
  \log p,&d=p^j,\ j\ge1,\\
  0,&\text{otherwise}.
 \end{cases}                                                         \tag{1}
$$
In particular, reaching a proper prime-power divisor $p^j$ drops the content by one factor of $p$.

The following direct verification also checks conventions. The linear coefficient is $s$, so consider only $p\mid s$. Put $a=v_p(s)$ and let $j$ be the largest integer $0\le j\le a$ for which $p^j\le N$ and $p^j<s$. For $1\le r\le p^a$,
$$
        [t^r](1-t)^{-s}
            =\frac{s}{r}\prod_{i=1}^{r-1}\frac{s+i}{i},
       \qquad v_p\bigl([t^r](1-t)^{-s}\bigr)=a-v_p(r).
$$
Indeed $v_p(s+i)=v_p(i)$ for $0<i<p^a$. At $r=p^j<s$ the numerator $1-t^s$ has not affected the coefficient, so the content has exponent at most $a-j$. If $N<p^a$, all coefficients under consideration have at least this exponent. If $N\ge p^a$ and $s>p^a$, the lower bound is zero. In the remaining case $s=p^a$ and $N\ge s$, the whole series is zero modulo $p$ by $(1-t)^s\equiv1-t^s\bmod p$. The coefficient at $p^{a-1}$ gives the matching upper bound one. This proves (1).

For example, the thresholds $N$ at which the content changes, and its values there, are:
$$
 \begin{array}{c|l}
 s & N\mapsto g_{N,s}\\ \hline
 8& 1\mapsto8,\quad 2\mapsto4,\quad 4\mapsto2\\
 12&1\mapsto12,\quad 2\mapsto6,\quad 3\mapsto2,\quad 4\mapsto1\\
 18&1\mapsto18,\quad 2\mapsto9,\quad 3\mapsto3,\quad 9\mapsto1
 \end{array}
$$
The value stays constant between these thresholds and after the last one.

For a general Witt series put $F=H^{-1}$ and $F_s=A_sF$, where the Adams operation raises each alphabet letter to the $s$-th power. The actual endpoint quotient minus one is $F_s(t^s)F(t)^{-s}-1$, not necessarily $F(t^s)F(t)^{-s}-1$. For example, $F=(1-2t)(1+t)$ gives $F_2=(1-4t)(1-t)$; the quadratic coefficients in the two displacement formulas are $2$ and $6$, respectively. The one-letter unit is Adams-fixed. The example does not assert that the two contents already differ at that degree. Formula (1) is an ordinary coefficient gcd, not an inverse denominator, a matrix Smith profile, or the characterization of an overlap lattice.

## A separate test at the dyadic overlap

Le Blanc's [*Arithmetic differentials and global shtukas over Spec Z*, second edition, §44](https://hexagonmath.org/pdf/2612.03639v2#page=145) compares coefficient content with a projected ghost-order conductor. On the supplied dyadic coordinates $1,2,4$, the two successive moduli are $2,4$ at integer specialization. This gives a quotient of type $\mathbf Z/2\oplus\mathbf Z/4$, not the $\mathbf Z/8$ from the original second modification in weight two.

Indeed, in the order $(h_1^2,h_2)$ the original matrices are
$$
        D_2(q)=(1+q)^2I,\qquad
        B_2(q)=\begin{pmatrix}(1+q)^2&q\\0&1+q^2\end{pmatrix}.
$$
At $q=1$ their Smith lists are $(4,4)$ and $(1,8)$. If one retains the entire lower union $q^2=1$ against the fourth-root divisor $q^2+1=0$, the overlap in the literal $q$-chart is
$$
       \mathbf Z_2[q]/(q^2-1,q^2+1)=\mathbf F_2[\epsilon]/(\epsilon^2),
       \qquad q=1+\epsilon .
$$
Here $D_2$ vanishes in weight two, while $B_2$ sends $h_2$ to $(1+\epsilon)h_1^2$ and kills $h_1^2$. Both weight-one modifications multiply by $\epsilon$. Keeping just the second-root and fourth-root target overlap instead gives the reduced $\mathbf F_2$, losing these terms. This is a fixed test for a comparison with the finite-jet picture in [Le Blanc, SHTUKA II, Proposition 44.3](https://hexagonmath.org/pdf/2612.03639v2#page=149) or the supplied Cartier legs of [SHTUKA V, second edition, §§2–4](https://hexagonmath.org/pdf/2612.04656v2#page=8). Neither the conductor computation nor the existence of the individual legs identifies the original parameter, basis or transported pair of maps. In particular no new descent assertion is used in this test.
