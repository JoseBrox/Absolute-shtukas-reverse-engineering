# RA126. Three independent unit directions in the actual trace-zero packet

At every active coefficient prime $p$, the three localized centered classes $W_i=S_i-\mu\iota g_i$ are independent in the augmentation coefficient $\ker A$. This also detects all three uncentered $S_i$ using rows which vanish on the entire diagonal primary cohomology. The local span of $\iota g_i,W_i$ has dimension exactly three plus the **actual localized primary rank**. We give first an all-prime single-horizontal-fiber test, then an exact transverse refinement away from $P$.

## The third horizontal unit row

Use RA113's cusp-dependent $X,Z$ and $H(u)=\sum_{j\ge1}\sigma_5(j)u^j/j$, and take the actual indexed sum $\eta$. AP35a gives the adjusted top logarithm of $\eta$ at a node of half-parameter $u$ as $(A_4 2^4/b_4)H(u^2)=-252H(u^2)$. Here $A_4=1/3$, $b_4=-4/189$, and its normalized valuation is one. In particular its **unadjusted** logarithm also contains $\log_p u$. This follows either from AP35a's definition of the adjusted row or by applying its displayed sum identity. On the horizontal branches $u=t\zeta^r$ this extra logarithm is independent of $r$, because $\log_p\zeta=0$; the same holds on the transverse branches $u=T\omega^r$. Their common top action is respectively $1$ or $P^{-4}$. It follows that every chord below is computed by the adjusted functions even for $\eta$, before or after replacing $S$ by $W$. Indeed a difference of frame coordinates also kills the diagonal class $\mu\iota g_i$ before taking the top projection. Incidence extraction expresses all needed node differences by such differences of frames: its coefficient sum vanishes in the within-fiber formula of RA113 and the cross-fiber formula of RA122–123.

The actual adjusted row of $Z$ is $384[H(u^2)-H(u^4)/2]$. Thus on the rational basis $X,Z,\eta^\circ=\eta+(21/32)Z$ the three actual functions after discarding common constants are

\[
 f_1(u)=-16\sum_{n\ {\rm odd}}\sigma_5(n)u^n/n,\qquad
 f_2(u)=384\sum_{j\ge1}2^{5v_2(j)}\sigma_5(j_{\rm odd})u^{2j}/j,
 \qquad f_4(u)=-126H(u^4).
\]

See the [original AP35a formulas for all three actual Kummer logarithms](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc9ac8605ebba27c851a911944584b6e4ae51ebf/research/additive-period-geometry/18-all-cusp-exterior.md). Any fixed permutation of cusp labels uses the same $\eta$ and the corresponding two zero-isolated directions. A reverse orientation of $Z$ changes the sign in the basis change accordingly.

In the horizontal lift fiber take the four noncanonical branches $r=1,2,3,4$; $P>5$ makes them all distinct. From the last three subtract the first. For any exponent triple $n_i$ in the three columns, after setting $t'=t\zeta$ its determinant factors, up to orientation, as

\[
 (t')^{\sum n_i}\prod_i(\zeta^{n_i}-1)\prod_{i<j}(\zeta^{n_j}-\zeta^{n_i}).
\]

This is the Vandermonde formula with first differences $x-1,x^2-1,x^3-1$. A term vanishes at residue coincidences or a zero residue modulo $P$. Otherwise all six factors are units at $p\ne P$, and all have valuation $1/(P-1)$ at $p=P$. The leading triple $(1,2,4)$ survives. Every higher exponent in the first, second or third column has coefficient relative to its leading scalar of valuation at least $-v_p(n)$ for odd $n$, $-v_p(j)$ at $2j$, or $-v_p(j)$ at $4j$, respectively. At integer depth $d\ge1$ the strictly larger parameter valuation dominates each possible denominator: $(n-1)d>v_p(n)$ for odd $n>1$, and $(2j-2)d>v_p(j)$, $(4j-4)d>v_p(j)$ for $j>1$. Consequently the exact raw horizontal determinant has order

\[
 7d+v_p(16\cdot384\cdot126)+\mathbf1_{p=P}\,6/(P-1).
\]

This proves rank three in the trace-zero coefficient itself. Since $A\iota=1$, its local intersection with the entire diagonal cohomology is zero. No independence of the three primary classes after local restriction is needed or implied.

## Exact transverse three-chord orders

Use the full RA123 transverse phases $T\omega^s$, $s=0,1,2,3$, $N=P^2$, $T^N=t$, and let $\delta=d/N$. The same Vandermonde holds with $\omega$ of order $N$. Put $L_p(x)=\min_{s\ge0}(p^s x-s)$ as in RA123. After stripping the fixed $16\cdot384\cdot126$ and the displayed common transport/extraction factors, the exact orders are

\[
 \begin{cases}
 L_p(\delta)+L_p(2\delta)+L_p(4\delta),&p\ne2,P,\\
 3\delta+L_2(4\delta),&p=2.
 \end{cases}
\]

For odd $p\ne P$, in each column of initial exponent $k=1,2,4$ the lowest term occurs uniquely at exponent $k p^s$ minimizing $p^s k\delta-s$. At a fixed denominator valuation $s$ the least exponent is attained at that pure power and its numerator is a $p$-unit, because $\sigma_5(p^s)\equiv1\pmod p$. Larger exponents with that denominator valuation have strictly greater order. Successive candidate minima cannot tie, since $k d p^s(p-1)=P^2$ would have different parity on its two sides. The three resulting exponents are distinct ordinary integers, by their distinct 2-adic orders, and are all coprime to $P$. Set $B=N/((p-1)d)$. A minimizing exponent lies strictly between $B$ and $pB$, except that an initial exponent $k$ can exceed the upper bound. If $pB\ge4$ all three exponents lie in the open interval of length $N/d\le N$. If $pB<4$ they are all at most four. Thus they remain distinct modulo $N$, making all six factors in the unique lowest Vandermonde term units.

At $p=2$ the normalized coefficients of the first two columns are integral and the unique minima use exponents $1,2$. The third has the unique minimum $4\cdot2^s$ since its pure-power coefficient has odd numerator and $4d2^s=N$ is impossible. This exponent is either four or strictly less than $2N/d$ by the same minimization rule. If it exceeds $N$, it can equal neither $N+1$ nor $N+2$ since $N\equiv1\pmod8$ and the exponent is divisible by four. Again all six cyclotomic factors are units. This proves the two formulas. At $p=P$ the preceding horizontal test works for every depth. The equal-Hecke-prime transverse test also has a separated leading triple when $d/N>1/(P-1)$, with raw order $7\delta+v_p(16\cdot384\cdot126)+6/(P(P-1))$; other nonzero cyclotomic differences have at least the displayed single-factor order. The proof uses the same $n-1\ge(p-1)v_p(n)$ and positive-width argument as RA121.

## Relative index of the actual augmentation directions

The three full-transverse Fourier rows $1,2,4$ of RA122, or the three transverse chords when $p>C P^2$, give a uniform bound without an ordinary valuation test. The leading Fourier determinant term has total exponent $7$. Every other term has total exponent $7+2jP^2$, $j\ge1$, because its three residues are $1,2,4$ modulo $P^2$ and it is odd. The relative loss in its three coefficients is at most $3\log_p(7+2jP^2)$. If $d>6\log_p(2P)$ then $2jd$ strictly exceeds this loss, so the exact Fourier valuation is $7d/P^2+v_p(16\cdot384\cdot126)$. For $p>C P^2$ one may instead use the transverse three chords and the initial triple $(1,2,4)$, since $d/P^2>1/(p-1)$. At the remaining primes with small $d$ the horizontal test costs $O(\log(2P))$ per place. All log-integrality and common denominator bounds of RA122 apply with three logarithms, including the $p=P$ ramification. The rows annihilate the original diagonal summand. Consequently the sum of the additional local log indices for either labelled triplet, measured from its fixed cleared columns to its locally saturated pure image, is

\[
 O(h/P^2+P^2),
\]

since $\sum d_p\log p\le3h$ and the $O(\log(2P))$ exceptional-place cost occurs only at $p\le CP^2$. There is no $v_p(d_p)$ term. The same bound descends under the quotient by its own two marked connecting classes by RA122's torsion-free constant-top argument. For the centered triplet alone one uses its own two columns if forming such a quotient; the original RA110 extension has the uncentered connecting classes.

More generally, on the sum of the diagonal local primary span and the three centered columns, projection to the three augmentation coordinates of any integral class obeys the identical lattice bound because the tests kill the entire diagonal. On the remaining diagonal subspace the integral-image lattice compared with the original saturated local primary lattice costs at most $F^3$ in the product over active primes, $F=P(P^2-1)$: diagonal restriction is integral and its integral corestriction composite is multiplication by $F$. Thus the bound measures **additional** costs relative to the original local primary lattice, and makes no estimate of the index of the original unsaturated primary columns inside it. In this last product statement each rank at most three contributes only its $p$-part of $F^3$.
