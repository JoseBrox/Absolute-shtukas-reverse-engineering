# 05 — Full-support intrinsic real metric and the matched residue determinant

**Track:** F0.5c-C/D, issue #10. **Status:** new elementary estimates using AP19 and the explicit real realization in AP24, and applying CB2 and CB5–8 to the same selected class space. No full-height Hodge comparison or AP4 inequality. Independent expert review and priority verification pending.

Pinned inputs: [CP-C06](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c35e4858de0db4fa2349d3f22441c8ae95fef54/checkpoints/F0-5c-C06-real-metric-filtered-comparison.md), [AP24](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c35e4858de0db4fa2349d3f22441c8ae95fef54/research/additive-period-geometry/11-real-eisenstein-metric.md), [CB2](03-C05-audit-and-lattice-bridge.md), [CB5–8](04-reduced-residue-carrying.md). We checked the decisive published formula in Bannai–Kobayashi–Tsuji, [published PDF](https://smf.emath.fr/system/files/2017-08/ens_ann-sc_43_185-234.pdf), Definition 2.8 (p.200), (A.27), Lemma A.28 and Theorem A.29 (p.232). In A.29 the denominator is $A^{-m}$, hence the factor is $A^m$. We use AP24's contraction and weight normalization in Kings's convention and its proved estimate for the colliding difference; this is not a full independent audit of every motivic comparison or AP25. We make no use of the CM p-adic theorem on a non-CM elliptic curve.

Take a positive primitive triple $a+b=c>32$, $h=\log c$, $s=\min(a,b)/c$, $h_\infty=-\log s$, $Y=K(1-s)/K(s)\ge1$, so $\pi Y=h_\infty+O(1)$ by AP24. Here $K(t)$ is the complete elliptic integral; use $K_*$ for the weight cutoff. In the normalized rectangular period lattice $\mathbb Z+iY\mathbb Z$ the two colliding half-periods correspond to channels $i_*=\max(a,b)$ (meaning its channel label) and $c$; the isolated half-period corresponds to the smaller member. Write $\gamma_{k,i}$ for AP19's normalized classes and $e_{k,i}$ for their common rational coordinates. The two colliding channels are active because their members exceed 16. For even $2\le k\le K_*$ put
$$
\xi_k=e_{k,i_*}-e_{k,c}.
$$
If the isolated channel is active as well, put
$$
\eta_k=e_{k,a}+e_{k,b}+e_{k,c}.
$$
Select the rational span of $\xi_k,\eta_k$ in that weight if there are three active channels, and just $\xi_k$ if there are two. Let $W$ be the direct sum of these spaces through the cutoff, $w=\lfloor K_*/2\rfloor$; its rank is respectively $2w$ or $w$. Every active channel is covered in every weight.

## CB9. A nondegenerate real regulator on a full-support rational class space

**Theorem.** Give $W$ the polarized real regulator norm of AP24, with different coefficient weights orthogonal. This is positive definite, including in weight two. Uniformly for the two-dimensional blocks,
$$
e^{-E_k}\sqrt{\alpha^2+e^{-2h_\infty}\beta^2}
\le \|\mathcal R_k(\alpha\eta_k+\beta\xi_k)\|
\le e^{E_k}\sqrt{\alpha^2+e^{-2h_\infty}\beta^2},
\qquad E_k=Ck\log(2+k+Y),
$$
with an absolute constant $C$. For a one-dimensional block use $\alpha=0$. In particular the real Gram volume in the indicated rational coordinate basis is
$$
\log\operatorname{vol}_{\infty,k}=-h_\infty+O(k\log(2+k+Y))
$$
in both cases. This does not claim nondegeneracy on the whole three-dimensional AP19 block.

**Proof.** The one-dimensional assertion is AP24b. For the other assertion write $k=2j$ and $r=j+1\ge2$. The orthogonal symmetric-power Hodge coordinates in AP24 are obtained from the convergent Eisenstein–Kronecker series; their moduli have a common factor $A^r$ times the weight normalization and the inverse square roots of binomial coefficients. In the central coefficient $i=j$ the series is the sum of character values times $(m^2+n^2Y^2)^{-r}$. In the adjacent coefficient (take $i=j+1$) the real series is the sum of the same character values times
$$
\frac{m^2-n^2Y^2}{(m^2+n^2Y^2)^{r+1}}.
$$
The imaginary parts vanish by reflection of the lattice. Remove the known fixed signs of the two Hodge coordinates; their adjacent-to-central scale ratio from the symmetric tensor metric is $\sqrt{(j+1)/j}\ge1$.

For $\eta_k$, the normalization matrix $A_k$ of AP19 has the all-ones eigenvector with eigenvalue $b_k(1+2r_k)$. The three nontrivial half-period characters sum to $4{\bf 1}_{2\mid m,\ 2\mid n}-1$. Scaling the even sublattice shows that the sum of the three series is exactly $2^{-k}-1$ times the untwisted series in each of these coordinates (indeed in every coordinate). Thus, up to the same nonzero weight scalar, the two coordinates of $\eta_k$ are
$$
S_r(Y)=\sum_{(m,n)\ne(0,0)}(m^2+n^2Y^2)^{-r},\qquad
A_r(Y)=\sum_{(m,n)\ne(0,0)}
\frac{m^2-n^2Y^2}{(m^2+n^2Y^2)^{r+1}}.
$$
Here $S_r(Y)\ge2$ and $A_r(Y)\ge0$ for $Y\ge1$. We give the sign proof since it is essential for uniform nondegeneracy.

Let $\vartheta(t)=\sum_{m\in\mathbb Z}e^{-\pi t m^2}$. The function $\log\vartheta(e^u)$ is strictly convex. For $t=e^u\ge1$, use the probability weights proportional to $e^{-\pi t m^2}$ and let $M=\mathbb E(m^2)$. Differentiation gives
$$
\frac{d^2}{du^2}\log\vartheta(e^u)
=(\pi t)^2\operatorname{Var}(m^2)-\pi t M
\ge \pi t M\,[\pi t(1-M)-1]>0.
$$
The first inequality uses $m^4\ge m^2$. The last follows from $M\le2\sum_{m\ge1}m^2 e^{-3m}<1/2$ (sum the geometric derivative series, using $e^{-3}<1/20$). The theta transformation $\vartheta(t)=t^{-1/2}\vartheta(1/t)$ gives convexity also at $t\le1$. Therefore $\vartheta(t/Y)\vartheta(tY)$ is nondecreasing in $Y\ge1$, for every $t>0$. The positive Mellin integral of this product minus 1 is a fixed positive scalar times $Y^r S_r(Y)$, convergent since $r>1$. Consequently this last function is nondecreasing. Its derivative, justified by local uniform absolute convergence of the differentiated lattice sum, is $rY^{r-1}A_r(Y)$, proving the sign.

For $\xi_k$ the character difference is, up to a common sign, $(-1)^m(1-(-1)^n)$. Its central series is a sum of the positive Fourier transforms of $(t^2+B^2)^{-r}$ at half-integer frequencies, with $B=|n|Y$ for nonzero odd $n$. In the adjacent series the same Fourier transforms occur with the correction $-2B^2(t^2+B^2)^{-(r+1)}$. Put
$$
I_r(B,\nu)=\int_0^\infty z^{r-3/2}e^{-B^2z-\pi^2\nu^2/z}\,dz .
$$
For each half-integer $\nu$ these integrals are positive. The transforms for exponent $r$ and $r+1$ are respectively $\sqrt\pi I_r/\Gamma(r)$ and $\sqrt\pi I_{r+1}/(r\Gamma(r))$. Integrating the derivative of $z^{r-1/2}e^{-B^2z-\pi^2\nu^2/z}$ gives
$$
B^2 I_{r+1}=(r-\tfrac12)I_r+\pi^2\nu^2 I_{r-1}.
$$
It follows that the adjacent transform divided by the central transform is at most $-1+1/r\le-1/2$. Poisson summation and absolute convergence as in AP24b allow summation, preserving this inequality. This is a genuine sign separation of the two regulator directions, not an independence inference from their finite residues.

In the two sign-adjusted, orthonormally scaled Hodge coordinates, orient each column so its central coordinate is positive. (Any fixed common phase can be removed.) The central coordinate of $\eta_k$ is at least $\exp(-O(k\log(2+k)))$, using $A=Y/\pi$, the nonzero rational eigenvalue and AP24's weight normalization. The central coordinate of $\xi_k$ is at least $\exp(-h_\infty-O(k\log(2+k)))$ by the explicit positive transform lower bound in AP24b. The adjacent-to-central ratios of the columns are nonnegative and at most $-1/2$, respectively, so their two-coordinate minor has absolute determinant at least half the product of those central coordinates. For the rescaled columns $\eta_k,e^{h_\infty}\xi_k$ both full norms are bounded above by $\exp(O(k\log(2+k+Y)))$ from AP24a–b. The two-coordinate determinant lower bound and this upper bound bound the least singular value from below by $\exp(-O(k\log(2+k+Y)))$. Equivalently, for a real linear combination use the explicit two-by-two inverse and the norm of the coordinate projection, which is at most one. This proves both inequalities. The Gram-volume estimate follows by multiplying the two singular values, or using the one-dimensional estimate. QED.

## CB10. Actual short columns and the full radical in the SAME selected Hodge metric

Write $P_i=\prod_{p\in S_i}p$, $R_*=\prod_i P_i$, $g_i$ as in CB2; $R/R_*\in\{1,2\}$. In the three-channel case put $A_0=P_{\rm isolated}$ and $B_0=P_{i_*}P_c$; in the two-channel case put $A_0=1$, $B_0=R_*$. These are integers determined by reduced support, not by contact depths. Let $\Lambda^W$ be the actual AP20 lattice intersected with $W$ and $N^W$ its CB5 residue-image modification. Use the real metric of CB9 on both. Define $G_*=\operatorname{lcm}_{i\ {\rm active}}(2g_i)$ and retain the actual AP20 denominator $D_k$ for each weight.

In the coordinate basis $(\eta_k,\xi_k)$ of a three-channel block let $C_k$ be the integer CRT lattice
$$
\alpha\in A_0\mathbb Z,\qquad
\alpha+\beta\in P_{i_*}\mathbb Z,\qquad
\alpha-\beta\in P_c\mathbb Z.
$$
In a two-channel block let $C_k=B_0\mathbb Z$ in the $\xi_k$ coordinate. The notation $C_k$ here denotes this CRT lattice, not AP22's monodromy factors.

**Theorem.** On each block,
$$
D_k\mathbb Z^{\dim W_k}\subset\Lambda^W_k\subset G_*^{-1}\mathbb Z^{\dim W_k},\qquad
D_k C_k\subset N^W_k\subset G_*^{-1}C_k .
$$
The actual relative determinant has degree $w\log R_*$ and the two *absolute* covolumes in the same intrinsic regulator metric satisfy
$$
\begin{aligned}
w^{-1}\log\operatorname{covol}(\Lambda^W)&=-h_\infty+O(E),\\
w^{-1}\log\operatorname{covol}(N^W)&=\log R_*-h_\infty+O(E),\\
E&=K_*\log(2+K_*+h)+\log(2+h).
\end{aligned}
$$
In particular this is a full-support simultaneous determinant calculation with error $o(h)$ at the cutoff of AP20, without using the larger common denominator for every weight.

**Proof.** The coordinate projections in three channels are $\alpha,\alpha+\beta,\alpha-\beta$; thus their inverse on the selected plane uses just integer linear combinations, and on the two-channel line one coordinate suffices. Apply the two-sided CB2 inclusions and intersect. The CB5 modification adds one power of $p$ in each active coordinate image, exactly as in CB7. For the lower inclusion, $D_k$ times the CRT conditions lies in the actual lattice and its relevant image is in $pD_k\mathbb Z_p$, hence in $pI_p^W$. For the upper inclusion multiply by $G_*$ and apply the CB2 bounds and their one-layer increments on the affected coordinate. This gives the indicated CRT conditions globally. CB5 applies since every channel has projected rank $w$; in particular this is not the scalar minimal-dimensional selection of CB8 when all three channels are active. The determinant of $C_k$ in the indicated coefficient basis is $A_0B_0=R_*$: choose $\alpha=A_0$ and solve for $\beta=b_0$ modulo $B_0$ by CRT, and take $(0,B_0)$ as the second column. In the two-channel case the determinant is $B_0$. Multiplying these lattice indices by the independently proved CB9 real Gram volumes gives the asserted covolumes. Use $\log D_k=O(k\log(2+k))$, $\log G_*=O(\log(2+h))$ and $Y=O(1+h)$. QED.

There are explicit independent integral arithmetic columns on the modified lattice, namely
$$
D_k B_0\xi_k,\qquad D_k(A_0\eta_k+b_0\xi_k)
$$
in three channels (omit the second in two channels), where choose $|b_0|\le B_0/2$. Their norms are bounded respectively by
$$
e^{O(E_k+\log D_k)}B_0 e^{-h_\infty},
\qquad e^{O(E_k+\log D_k)}(A_0+B_0 e^{-h_\infty}).
$$
They lie in the same modified lattice whose absolute covolume was bounded independently; their determinant volume is its covolume up to a log error $O(wE)$. For the unmodified lattice the columns $D_k\eta_k,D_k\xi_k$ (or only $D_k\xi_k$) give the corresponding bounds with $A_0,B_0$ replaced by one and $b_0=0$. Thus the reduced-support carrying cost has not been silently omitted from shortness. A positive absolute degree of the unmodified lattice is not the desired lower slope of the AP4 target. The displayed modified covolume is still missing $h-h_\infty$ in its height term.

## CB11. Balanced prime-family obstruction in the actual Hodge metric

Let $c=p$ range over odd primes greater than 33, $a=(p-1)/2,b=(p+1)/2$. All three channels are active and $h_\infty=O(1)$, $P_c=p,g_c=1$. At the growing cutoff of AP20, for any fixed $0<\delta<1$ and all sufficiently large $p$, the vectors of $N^W$ of real regulator norm at most $\exp(\delta h)$ span a space of dimension at most $w$, half the actual rank.

Indeed CB7 (or its coordinate-image proof restricted to $W$) gives $\alpha_k-\beta_k\in(p/2)\mathbb Z$ globally in each weight. CB9 and orthogonality across weights bound $|\alpha_k-\beta_k|$ by $e^{o(h)}\|v\|$ uniformly for these weights, since $Y$ stays bounded and $K_*\log(2+K_*)=o(h)$. Under the proposed length threshold it is strictly below $p/2$, so every such coordinate vanishes. The simultaneous kernel has dimension $w$. This holds for arbitrary integral mixtures of columns. Also $R_*\ge p$, so $w^{-1}\log\operatorname{covol}(N^W)\ge h-o(h)$ here. This is an obstruction in a genuine polarized regulator metric, not just the fixed coefficient norm of CB7.

The full-height gap is now quantitative: the negative term is $-h_\infty=-h+\log\min(a,b)$, and the balanced family needs a new, linear-size finite-height contribution or a different Hodge-biased subquotient. Adding more weights to these blocks, mixing their columns, or assigning the missing term by rescaling the metric does not establish that contribution. AP3c's exceptional-family obstruction to a universal logarithmic total error remains in force.

## CB12. Compatibility with the actual finite Steinberg tower, but no new height term

Apply [A13/A68](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4b1fcab8b7de40578627ff8c08faa16463260fd2/checkpoints/F0-5c-A13-chart-curvature-cohomology.md) to the rational selected class space $W$ above. For a finite tower field $L/\mathbb Q$ of actual degree $d\le\varphi(n)n^3$, restriction is injective on the rational indexed class space and
$$
\Lambda^W\subset\Lambda^{W,L}\subset d^{-1}\Lambda^W .
$$
Here $\Lambda^{W,L}$ is the inverse image of actual integral cohomology after restriction. This follows by restriction and corestriction, as in A68; intersections with $W$ preserve the inclusions. The Hodge realizations of these base classes pull back at every complex embedding, all restricting to the original real embedding of $\mathbb Q$. Their polarized real norms and Gram pairings are unchanged on this base span (the normalized RMS metric gives exactly the same metric). This uses functoriality of the actual regulator, not an identification of the Steinberg coefficient metric with the Hodge metric.

For the residue carrying operation still count the original base primes, and use the restricted Kummer valuations normalized by $v_p(p)=1$; the values on the base class coordinates are unchanged. Define $N^{W,L}$ using reduction by the rational prime $p$ in the actual pulled-back image lattice, not reduction by a uniformizer of a ramified extension. The two inclusions for $\Lambda$ imply
$$
N^W\subset N^{W,L}\subset d^{-1}N^W .
$$
Indeed the image lattices satisfy the same inclusions and the carrying conditions are their inverse images after multiplying by $p$. Their relative determinant degree is still exactly $w\log R_*$. The log absolute covolume changes by a number in $[-\dim(W)\log d,0]$, with unchanged Gram matrix. At a central step alone the same result holds with relative degree $n$ (using the base span at that step).

Thus the actual growing-rank real space and its reduced-support carrying operation can be transported to the tower with independently controlled finite cost $O(\log n)$ per rank. Neither rank nor the cusp-height leading term improves merely by restriction. In particular on the balanced family the half-rank shortness obstruction persists whenever $\log d=o(h)$: the $c$ coordinate now lies in $(p/(2d))\mathbb Z$. The base pullbacks are invariant under the deck group; no nonzero central-character map into them follows. The noncollapsed relative operation and the missing finite Hodge-height main term must still be constructed.

See [06 — local derived comparison](06-local-derived-comparison.md) for complementary tame-inertia and central-cone results and [CP-044](../../checkpoints/CP-044-full-support-comparison.md) for actual verification and the ordered handoff.
