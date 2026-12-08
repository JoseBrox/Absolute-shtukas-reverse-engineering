# 08 — Mean-free logarithmic modification of the actual noncollapsed q-system

**Track:** F0.5c-A/D, coordinated with the independent A agent. **Status:** exact local filtered connection modification on the evaluated q-Witt orders (after the stated bounded denominators), three-leg first-grade repair and nonzero local weight-two operator. The original relative cyclic torsor is retained, not identified with a global Hodge regulator. No full descent or AP4. Independent review pending.

Use [A11/A56](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17c7e8e8aeb76b9e414e7bbab152ef3bef92e755/checkpoints/F0-5c-A11-relative-cyclic-regulator.md), [A13/A64–67](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4b1fcab8b7de40578627ff8c08faa16463260fd2/checkpoints/F0-5c-A13-chart-curvature-cohomology.md), and GT10. We work with the same actual finite q-Witt orders and coefficient field tower, not with a freely assigned ghost lattice. The auxiliary order is $n=\ell^r$, $\ell\ge5$; the residue prime is $p$. In the notation of A56 write $\theta^n=1$, $b=\theta-1$, $\sigma(X)=\theta X$, $l=[p]_\theta$, and $U=E_{21}$, $V=E_{32}$, $W_2=E_{31}$, so $VU=W_2$, $UV=0$. The coefficient functions $B,D_1,D_2,C,E$ are those of A56 on an admissible chart. We use $W_2$ for the matrix, distinct from the Eisenstein class space $W$.

## GT11. An actual degree-one mean subtraction compatible with un-divided Frobenius

Define on each admissible chart
$$
\mu=\operatorname{av}_\sigma B(X),\qquad B^\circ=B(X)-\mu,\qquad
a^\circ=b B^\circ.
$$
The average is the actual operator $n^{-1}\sum_{j=0}^{n-1}\sigma^j$ on the finite order with $n$ inverted, so $n\mu$ is integral. At $p\ne\ell$ the average is identically zero by A65. At $p=\ell$ on a ghost with $\theta$ of order $d>1$ and argument $z$, it is $z^d/(1-z^d)$, by the root-of-unity product identity. This is a genuine degree-one change of the connection, not a periodic gauge equivalence to the original wild system. Keep $\mu$ as marked relative residue data.

Replace the first-chart connection by
$$
A^\circ=1+a^\circ U+bV
$$
and leave the A56 functions, including the relative cyclic regulator $C$, and the comparison $G=1-D_1U-D_2W_2$, $F=\operatorname{diag}(1,l,l^2)G$ unchanged. For the raised arguments let $\mu'=\operatorname{av}_\sigma B(X^p)$. Averaging A56's identity $\Delta D_1=b(B(X)-B(X^p))$, with $\Delta=\sigma-1$, gives $b(\mu-\mu')=0$ on the actual order after the bounded denominator. This also follows from the ghost formula when $d>1$, including $d=p$ and the resulting collapsed raised ghost. Therefore
$$
\Delta D_1=b\big(B^\circ-(B(X^p)-\mu')\big),\qquad
\Delta D_2=bD_1.
$$
Direct multiplication as in A56 gives the **un-divided** horizontal Frobenius identity for $A^\circ$:
$$
\sigma(F)A^\circ(\theta,X)=A^\circ(\theta^p,X^p)F.
$$
Here the raised average over the new shift equals the indicated average over the original shift with repetitions. This works even when $l$ vanishes. It is not a division by a collapsed ghost. The modified connection and its inverse cost at most $|n|_p^{-1}$ in the given max lattice norm (the matrix is nilpotent of index three, and its inverse has cross term $b a^\circ W_2$). Outside the auxiliary prime it is the original integral connection. On the collapsed sector $b=0$; A56's classical depleted comparison remains unchanged.

Use the actual $\mathcal H=n^{-1}\sum_j(j-(n-1)/2)\sigma^j$ from A65. Since it annihilates invariant elements, $\mathcal H B^\circ=\mathcal H B$. Its A65 gauge
$$
K=1+(b\mathcal H B)U+(b^2\mathcal H^2B)W_2
$$
is consequently unchanged, with the same finite denominator $n^2$. The new reduced connection is exactly $1+bV$, by A65's proof with mean zero. The reduced normalized Frobenius remains the identity on the noncollapsed ghosts. The same proof applies to reflection and inversion via the graded automorphisms of A64; the constant inversion gauge remains available. Thus the modified chart family is covariant in the same precise labeled-chart sense as A64, with the tagged original residue corrections transformed along with the charts. We do not assume that chart covariance itself is simultaneous all-place descent.

## GT12. Common good-overlap repair and relative local weight-two comparison

On a good overlap $u+v=1$ with $u,v$ units, all three charts are admissible. Use the actual A13 shifts $S,T$ and their central commutator $Z$, and the common gauge $K_{\rm tot}=K_xK_y$ of A66. In the reduced common frame the three new matrices are
$$
\bar A_x^\circ=1+bV,\qquad
\bar A_y^\circ=1-bU,\qquad
\bar A_i^\circ=1+bU-bV-\tfrac12 b^2 W_2.
$$
These are exactly the A64 graded transforms of the first constant matrix. The three first-graded vectors $(0,b),(-b,0),(b,-b)$ sum to zero. This removes the specific wild first-grade mismatch $(-b,-bv/u)$ of A66; a purely central repair could not do that. With the convention that the inversion shift is the lift of $S^{-1}T^{-1}$ (up to a central power), the third matrix differs from the inverse product of the first two matrices by the explicit central BCH factor:
$$
\bar A_i^\circ=(1-\tfrac12 b^2W_2)(\bar A_x^\circ\bar A_y^\circ)^{-1}.
$$
The inverse product order is part of this statement. This is a three-leg relation up to a known central factor, not a flat finite group action; the nontrivial cyclic holonomy remains.

Transport these constant matrices by $K_{\rm tot}$ along the respective coefficient shifts to obtain a common modified three-leg system. For the first two legs this is the same common-frame construction as A66, now with the changed degree-one terms; for the third leg it specifies a common comparison to the independently reduced inversion system. Each is gauge-isomorphic to its *mean-free* one-leg system, not to the original wild system. All comparison matrices have finite cost $O(\log n)$ at $\ell$ and bounded cost at 2 from the displayed $1/2$ (use the doubled-center four-coordinate model of A64 if needed). They are integral away from these primes. For instance $K_{\rm tot}$ and its inverse cost at most $n^2$ in the $\ell$-adic max norm, and conjugation by the two integral constant matrices costs at most another $n^4$. At infinity the balanced-chart and single small-chart estimates of A65 apply; A66's simultaneous unbalanced obstruction is NOT removed.

On the first two legs let $\widehat S=(\bar A_x^\circ)^{-1}S$, $\widehat T=(\bar A_y^\circ)^{-1}T$. Since the coefficients $b$ are shift-invariant and $ST=ZTS$, direct multiplication gives
$$
\widehat S\widehat T(\widehat T\widehat S)^{-1}=(1-b^2 W_2)Z .
$$
Unlike the original mean-retaining system of A66, this extra curvature does **not** cancel at the wild noncollapsed ghosts. Thus the relative commutator
$$
Z^{-1}\widehat S\widehat T(\widehat T\widehat S)^{-1}-1=-b^2W_2
$$
is a nonzero local filtered operator changing the first to the third graded layer on every surviving noncollapsed ghost. It retains the actual coefficient center as the comparison reference rather than replacing it by a scalar trace. On the quotient by $\ker b$ the normalized operator $-W_2$ is defined by the bounded inverse of $b^2$: A57a gives cost at most $n^2$, not a determinant average. The raw operator obeys the grading compatibility with $D_l=\operatorname{diag}(1,l,l^2)$, because the raised $b'$ is $lb$ and $D_l W_2=l^2 W_2D_l$. This equality is valid without inverting $l$; the normalized comparison is restricted to the common surviving graded quotient of A57b. Orientation changes under reflection act by the graded sign on $W_2$, as in A64. These are local filtered operations on the actual coefficient modules, not ordinary global Galois morphisms.

The operation is still a universal nilpotent matrix after division. The change to mean-free connections does not alter the underlying finite relative CGZ torsor of A55, its nonzero Bloch-boundary data, the chart maps A59–60, or the evaluated functions $D_1,D_2,C,E$. But it changes wild logarithmic residues. Retaining the original averages as separate relative data avoids falsely identifying the modified connection with the original regulator. **It remains to realize these corrections in a motivic/relative filtered category compatible with the CGZ transgression itself.** In particular no claimed nonzero map from the universal matrix to the actual elliptic class/Hodge line follows. GT9 and GT10 remain binding for ordinary morphisms and for isolated rational commutator cones.

## GT13. A limited tower comparison and the exact remaining gate

On a tame overlap of levels $N=\ell n$ and $n$, averaging over the subgroup of order $\ell$ gives
$$
\operatorname{av}_{H}\frac{X}{1-X}=\frac{X^\ell}{1-X^\ell},\qquad
\operatorname{av}_{H} B_N(X)=B_n(X^\ell).
$$
The first identity is the logarithmic derivative of the root-of-unity product $\prod_{j=0}^{\ell-1}(1-\zeta_\ell^j X)=1-X^\ell$. The second uses invariance of $X^N/(1-X^N)$. Both statements hold on the actual order by the ghost embedding and the same unit-denominator assumptions, and the tame mean is zero. At a wild full-order ghost the first identity holds; the subgroup can act trivially on smaller-order ghosts. A full integral transition of the modified wild connection, including normalization across these collapsed stages, has not been proved. Neither A59–60's field chart compatibility nor this subgroup trace identity alone provides that transition.

Next construct an actual relative degree-one logarithmic coefficient or gauge extension in which the recorded $\mu$ is the image of the nonzero Bloch boundary, with all tower and bad-chart transitions. Relate its filtered weight-two map to the geometric Hodge collision section of CB13, rather than identifying two different local period objects by matching one matrix entry. Independently estimate the same absolute Hodge covolume and shortness. See the [mailbox](../../mailbox/README.md) and [CP-045](../../checkpoints/CP-045-collision-relative-comparison.md).
