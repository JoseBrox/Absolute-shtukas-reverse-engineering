# Incompatibility of transported quarter observations

The original sixteen letters are the four literal bits with score variables $a,b,c$ and an independent fourth score. The sign of each literal score is an actual coordinate cut. Denote the two halves for $a$ by $A_-,A_+$ and for $b$ by $B_-,B_+$. They have normalized rank $1/2$, and each of their four common cells has rank $1/4$. The literal scores converge to independent standard Gaussians.

Use the [original physical changes of description](alphabet-descent.md). The first swaps $b,c$ when $a$ is positive and is the identity on the negative $a$ half; the second swaps $a,c$ when $b$ is positive and is the identity on the negative $b$ half. Require the integral maps to transport the named quarter threshold and preserve the indicated literal subspaces on the negative anchor. When using both orders below, let $F,G$ be the quarter upper cuts at threshold $-1$ in the two orders on the same integral object. Equality of the physical quarter labels alone does not assert $F=G$.

Write $r$ for normalized rank, $s=H_{\rm bin}(1/4)/\log 2$, $p=s/2$; then $2/5<p<5/12$. The native Gaussian quarter variable $U$ has variance $s$ and covariance $p$ with the literal bit score $a$. By “native pair” below we mean its full upper-cut intersection law, not merely its covariance.

## A single transport already contradicts three native pair laws

Take the first physical recoding alone. Let $F=\{U_{ab}>-3/2\}$ and $G=\{U_{ac}>-3/2\}$ be actual marked subspaces carried to one another by that recoding, and set $R=A_-\cap C_+$. The recoding preserves $R$ since it is the identity on the negative $a$ half. Write $d_F(V)=r(V)-r(F\cap V)$ for the normalized image rank of $V$ in the quotient by $F$. It is monotone and subadditive under sums. Since $C_+=R\oplus(A_+\cap C_+)$,
\[
 d_F(C_+)\le d_F(R)+d_F(A_+)
          =d_G(R)+d_F(A_+)
          \le d_G(C_+)+d_F(A_+).
\]
No condition on a second recoding, fine bands, or a product of more than two flags is used.

Suppose the original disjoint pair law for $(U_{ab},c)$ is kept, as well as the original own-bit pair laws for $(U_{ab},a)$ and $(U_{ac},c)$. In the Gaussian limits let $\delta=\Pr(U\le-3/2)$ for the common quarter marginal. The disjoint pair forces $d_F(C_+)=\delta/2$ in the limit. In each own-bit pair, the bit conditional on $U=z$ has mean $z/2$ and standard deviation less than $9/10$. For $z\le-3/2$ its upper tail at zero is less than $\overline\Phi(5/6)<7/32$; integrate $1-x^2/2$ over $[0,5/6]$ and use $\sqrt{2\pi}<13/5$. Thus each term on the right is less than $(7/32)\delta$. The lower Mills bound gives $\delta>\overline\Phi(7/4)>1/39$, using $s>4/5$, $e^{49/32}<6$ and $\sqrt{2\pi}<13/5$. The asserted rank laws violate the quotient-rank inequality by more than $\delta/16>1/624$. In particular, changing only a discrete score or replacing a joint spectator product by full disjoint pair independence does not fix those three rank laws under this literal transport.

The next two tests apply when retaining different subsets of the original laws. They are not deductions that the whole sixteen-letter comparison is impossible.

## Two Boolean product identities already conflict with the native pair

The first rooted joint product is the full local tuple (transported $F$ and $A_-$) against the carried $B_-$ spectator. The second is the tuple (transported $G$ and $B_-$) against $A_-$. The carried maps restrict to the identity on the named coordinate cells, or identify those same subspaces in the two descriptions. Thus the product identities say
\[
 e_a=x_F-\tfrac12 r(F\cap A_-)=0,\qquad
 e_b=x_G-\tfrac12 r(G\cap B_-)=0,\qquad
 x_H=r(H\cap A_-\cap B_-).
\]
Separate pairwise independence does not give these identities.

Let $y_H=r(H\cap A_+\cap B_-)$ and $\eta=r(F)+r(G)-2r(F\cap G)$. Directness of the two literal halves gives $y_G\le r(G\cap B_-)-x_G=x_G-2e_b$. Intersecting with a fixed subspace changes rank by at most the one-sided rank lost when replacing one marked subspace by another. Hence $y_F\le x_F+\eta-2e_b$. With $f=r(F)$ and $u=r(F\cap A_+)$, the four literal cell ranks give $u\le y_F+1/4$, while $r(F\cap A_-)\le f-u$. Combining,
\[
 \tfrac32 u\le\tfrac14+\tfrac12 f+\eta+e_a-2e_b .
\]
This requires neither fine preservation within the half nor any discrete sum score.

In the native Gaussian pair, put $\delta=\Pr(U\le-1)$ and $v=\Pr(a>0\mid U\le-1)$. Then $f=1-\delta$, $u=1/2-\delta v$. Conditionally on $U=z\le-1$, the bit score has mean $z/2$ and variance $1-p/2<1$, so $v<\overline\Phi(1/2)<197/624$. The last bound follows by integrating $1-x^2/2$ on $[0,1/2]$ and using $\sqrt{2\pi}<13/5$. Since $s>4/5$, the lower Mills bound gives $\delta>\overline\Phi(9/8)>36/377$, using $e^{81/128}<2$ and the same bound on $\sqrt{2\pi}$. It follows that
\[
 \tfrac32 u-\tfrac14-\tfrac12 f
  =\tfrac32\delta(1/3-v)
  >\tfrac32(36/377)(11/624)>1/400.
\]
Thus preserving the native pair forces a strictly positive limiting slack in the displayed finite rank inequality. In particular, two exact product identities cannot coexist with one shared quarter cut, or with two cuts whose symmetric rank distance tends to zero. This uses only the two negative-negative Boolean products. It does not require any product with a positive spectator.

## What fails even if the native bit pair is dropped

Now retain both rooted products on **fine negative intervals** $I,J$ for the original scores. This is a separate, stronger transport assumption; it requires identification of the actual coordinate band subspaces, not just of their signs. First take $F=G$. The two transported product identities give
\[
 r(F\cap A_I\cap B_J)
 =r(F\cap A_I)\mu(J)=r(F\cap B_J)\mu(I)
 =q\,\mu(I)\mu(J),
\]
where $\mu$ denotes the one-site empirical distribution and $q=2r(F\cap B_-)$. This follows by taking $J=B_-$ first. It holds in limits with vanishing errors on any fixed finite list of intervals. The marginal of $F$ implies $\liminf q\ge 2\Phi(1/\sqrt s)-1>25/39$, since $s<1$ and $\Phi(1)>32/39$ by integrating $1-x^2/2$. No decomposition of $F$ along coordinate cells is needed.

Let $D_{\mathrm{lit}}=a+b$, $R=\{a<0,b<0,a+b\le-3\}$ as a literal coordinate subspace, and $T$ be the upper cut at $-3$ of an auxiliary score $D'$. Require only the native Gaussian pair $(U,D')$ here, with variances $(s,2)$ and covariance $s$. Put $w=\Phi(-3/\sqrt2)$. Given $D_{\mathrm{lit}}=z\le-3$, each literal bit score has mean $z/2$ and variance $1/2$. Symmetry and Chebyshev bound each wrong-sign probability by $1/9$, so $\Pr(R)\ge(7/9)w$. Finite disjoint rectangles inside $R$ give linearly independent subspaces of $F\cap R$. Approximate the interior by finite disjoint rectangles, then exhaust it, to obtain $\liminf r(F\cap R)>(175/351)w$.

Conditionally on $D'=z\le-3$, the Gaussian $U$ has mean $pz$ and variance $2p(1-p)\le1/2$. The standardized threshold for $U>-1$ exceeds $1/4$, so the conditional upper tail is below $5/12$ (again integrate $1-x^2/2$ and use $\sqrt{2\pi}<13/5$). Thus the limit of $r(F)-r(F\cap T)$ is below $(5/12)w$. The dimension inequality inside $F$ now gives
\[
 \liminf r(F\cap R\cap T)
 > (175/351-5/12)w > (2/25)w > 1/1000 .
\]
Here the lower Mills bound gives $w>3/208$, using $e^{9/4}<10$. This uses the upper-cut pair law only; there is no assumption that $F$ splits over lower and upper cuts of $D'$. Since the literal upper cut at $-3$ is disjoint from $R$, the auxiliary upper intersection with $F$ exceeds the literal one by more than $1/1000$ in limiting normalized rank. A comparison agreeing with the literal cut on the negative anchor cannot have this property. Two auxiliary comparisons subject to these same hypotheses also cannot bound the literal upper intersection from opposite sides.

For distinct $F,G$, replacement of $G$ by $F$ in one negative rectangle loses at most $\eta$ in the resulting lower bound: the first rooted identity on $F$ and the second on $G$ give
\[
 r(F\cap A_I\cap B_J)\ge 2r(G\cap B_-)\mu(I)\mu(J)-2\mu(J)\eta.
\]
One fixed certificate uses the 800 width-$1/100$ intervals $I=[u,u+1/100)$ in $[-8,0)$ and $J=(-\infty,\min(0,-3-u-1/100))$. These rectangles lie inside $R$. They miss Gaussian mass at most $2^{-32}+1/2100$ by the Gaussian tail past $-8$ and density of $D_{\mathrm{lit}}$ below $-3$. Therefore the limiting lower bound on the same rank defect is strictly greater than $1/1600-800\limsup\eta$. In particular, using distinct cuts at vanishing rank distance does not solve this finer version either.

## Integral readings and a finite check

For a rational intersection $W$ above, the mark $\Lambda\cap W$ in the free lattice $\Lambda$ is primitive. Its inclusion has image length $h\dim_{\mathbf Q}W$ modulo $\ell^h$ for every prime $\ell$. Thus the exhibited rank discrepancies also give discrepancies for these marked identity columns at each prime and depth. This says nothing about primitivity of arbitrary sums or about all mixed arithmetic maps.

The [exact replay](../../computations/check_sixteen_letter_reversed_quarter.js) uses four score levels and eight private coordinates per literal row. Its quarter cut contains the noncoordinate primitive vector $e_0+e_6$. The two physical swaps pass all 512 row checks and 1,350 tests of the local tuple against two simultaneous spectators. The literal and auxiliary score cuts both have rank 1,664 in ambient rank 2,048; their intersections with the quarter have ranks 1,312 and 1,328 respectively. The double-negative intersection counted above has rank 16. Independent elimination reproduced the intersection ranks over $\mathbf Q$ and modulo $2,3,5,7$. The finite check illustrates the marked identities and the rank mechanism, not the native Gaussian laws.

The [earlier one-sided construction](sixteen-letter-directed-score-recovery.md) is not contradicted. It changes certain laws and uses only one anchor. The [different single-anchor tail obstruction](../astra63/G-011-boolean-gaussian-tail.md) uses a three-bin observation. The present obstruction concerns two orders of the same original quarter; a viable source comparison must change some transported product law, change the quarter identification with a quantified loss, or establish recovery by a comparison that does not require this package of local laws.
