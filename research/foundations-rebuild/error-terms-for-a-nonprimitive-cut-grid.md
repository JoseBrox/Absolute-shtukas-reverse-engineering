# Error terms for a nonprimitive cut grid

**AP-007, common row witnesses · Euler's team.** If the conditions of the [primitive-grid formula](raw-images-on-a-primitive-cut-grid.md) fail, a raw grade can be either smaller or larger than the scalar prediction. Exact finite-depth terms distinguish the missing join, the fresh intersection, and the nonpure sum. These terms are sharp on a derived marked two-line chart.

## Exact lower and upper envelopes

Work at depth $n$ over $\mathbf Z/p^n$. Use monotone upper-set marks in a finite row module $M$; no common primitive splitting is assumed. Write $P\subset T$ for consecutive stages, $J\subset T$ for the principal upper set of the added cell, and $P\subset W$ for the complement of its lower set. Suppose every jointly active column at this cell contains $J$, and each inactive column input is contained in $W$. Write $I$ for the actual raw output of all columns, and
$$
          G=\bigl((I\cap T^m)+P^m\bigr)/P^m,\qquad E=T/P.
$$
After one integer Smith change for the coefficient matrix of the jointly active columns, let $e$ run over its clipped exponents, using $e=n$ in missing rows. Then
$$
    \bigoplus_e p^e((P+J)/P)\ \subseteq\ G\
       \subseteq\ \bigoplus_e\bigl(T\cap(p^eM+W)\bigr)/P .             \tag{1}
$$
The lower bound uses the active copies of $J$ inside the actual input; the upper bound uses $I\subset L(M)+W^m$, with $L$ the integer active-column image. No saturation of $I$ or separate choice of endpoint column sets is used.

The corresponding ideal is $\bigoplus_e p^e E$. Its length may overestimate that of $G$ by at most
$$
                  \sum_e\ell\bigl((P+p^e T)/(P+p^e J)\bigr).          \tag{2}
$$
If the marks are reductions of primitive lattices and the image of $P+J$ in $T/P$ has integral exponents $s_\nu$, a summand in (2) is exactly $\sum_\nu\min(n-e,s_\nu)$, with the convention that a missing direction has exponent infinity. This follows by reducing the ordinary Smith basis of the quotient at depth $n-e$. In particular replacing (2) by the length of $p^e(E/((P+J)/P))$ can give a wrong answer.

For the other direction, the exact excess of the upper envelope over the ideal at exponent $e$ is, with $K=T\cap W$ and $C=T+W$,
$$
  \ell\bigl(K/(P+(K\cap p^e T))\bigr)
   + \ell\bigl((C\cap p^e M)/(p^e C+(W\cap p^e M))\bigr).             \tag{3}
$$
To see this, reduce the upper envelope modulo $W$ in $C/W$. The kernel, modulo the ideal contribution $P+p^eT$, is the first quotient. The image is represented by $C\cap p^eM$; dividing out the images of $W$ and $p^eT$ gives the second quotient, since $p^eC=p^eT+p^eW$. Length is additive in this exact sequence. The first term can remain when the ambient sum is pure at the depth being tested, and the second can remain when the extra intersection vanishes.

## Both bounds occur on one marked chart

Use the primitive lines $U=\langle e_1\rangle$ and $V=\langle e_1+p^h e_2\rangle$ in the two-coordinate chart of [AP-007.20d](rational-projective-heights-inside-one-row.md). These are specified derived lines, not elementary Gaussian bit readings.

If $U$ is added first, take $T=J=U$, $P=0$, $W=V$, and raw image $I=p^eM+V$ for $0\le e\le n$. Its grade is $p^{(e-h)_+}U$, whereas the ideal is $p^eU$. The upper error is exactly $\min(e,h)$ in ordinary coordinate lengths. At $e=n$ the excess is entirely the fresh intersection. At depth $n\ge e+h$ and $e<n$ it is the nonpure sum term.

If $V$ is added after $U$, take $P=W=U$, $J=V$, $T=M$, and $I=p^a U+p^eV$, with $a$ arbitrary. In $E=M/U$ the grade is $p^{e+h}E$ and the ideal is $p^eE$. The lower error is exactly $\min(n-e,h)$. In the chart's half-rank normalization both examples have an additional factor $1/2$.

## A sufficient one-cut gate

If the actual [rectangular windows](rectangular-cuts-at-one-supporting-direction.md#1-statement) admit a rational scalar grid recovering the actual generic rank as the sum of the cell ranks with the same normalized weights, the ideal scalar charges at each cell are bounded by selecting one independent set of joint active columns there. The index of that set in its primitive span is at most its exterior covolume: the covolume of a primitive integral lattice in the ordinary coordinate metric is at least one. Thus, for retained coefficient matrix $C'$, a cell of rank $r_b$ costs at most $r_b\log\|C'\|_{\mathrm{op}}$, where the norm is the largest singular value. This does not require full row rank. Summing with the scalar cell weights bounds the ideal sum by $M_{\mathrm{out}}\log\|C'\|_{\mathrm{op}}$, with $M_{\mathrm{out}}$ the number of retained output rows. The possible additional prime loss is bounded by the prime-weighted sum of (2) over the cells. A bound $o(NM_{\mathrm{out}})$ for that literal clipped correction would vanish in the stated $N$-slot normalization. This suffices for the one-cut comparison when the retained operator norm is at the intended real scale; it is not an unrestricted estimate for heavily compressed coefficient lists. The rational grid and this error bound are not known for arbitrary recodings.
