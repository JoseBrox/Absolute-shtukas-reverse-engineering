# IR18 — The precision-boundary torsion and high-precision two-zero image

BN-05, F0.5c-A, on the weight-four AT-1 fiber $E_{96/215}$ at coefficient prime two. Use $S=\{2,3,5,7,17,43,\infty\}$, the primal lattice $T=\operatorname{Sym}^4T_2E(1)$ and its Tate dual $L$. Put $K=H^1(G_{\mathbb Q,S},L)$, $F_n=H^1(G_{\mathbb Q,S},L/2^n)$, and $I_n=\operatorname{im}(F_n\to F_1)$. Write $I_\infty$ for the image of $K$ in $F_1$. Evaluate the actual local marks $\eta,H',Z'$ at two by the Tate pairing, with values in $\mathbf Z_2$ on $K$ and in $\mathbf Z/2^n$ on $F_n$. [AT-1](../benchmarks/marked-comparison-atlas.md) · [CB76](../grh-comparison/55-actual-marked-evaluation-at-two.md) · [CB80](../grh-comparison/64-canonical-digits-and-supported-relations.md) · [CB93](../grh-comparison/79-exact-stable-rank-and-coupled-tail.md) · [CP-IR17](../../checkpoints/CP-IR17-exact-ideal.md)

**Theorem on the pinned arithmetic inputs.** One binary evaluation $\epsilon$ at modulus $128$ controls both the CB91 precision-boundary torsion and the finite two-zero image at all $n\ge9$. The boundary image is $\mathbf Z_2^2\oplus\mathbf Z/2^{1+\epsilon}$ as a module. With both normalized marks $\eta,H'$ zero modulo $2^n$, the $Z'$ values form the subgroup of order $2^{3+\epsilon}$. With the original marks $\eta,H$ zero at that precision, the original $Z$ values form the subgroup of order $2^{2+\epsilon}$. The bit $\epsilon$ remains open.

## The integral relation and the residual direction

Choose the basis $y_1,y_0$ of the integral free quotient of $K$ in CP-IR17. In its notation the rows are

$$
\eta=(4,0),\qquad H'=(4+8a,32u),\qquad Z'=(8c,32v),\qquad
u=b/4\in\mathbf Z_2^\times,\quad v=d/4 .
$$

Set $\tau=v/u\in\mathbf Z_2$ and use the local rows

$$
X=H'-(1+2a)\eta,\qquad R=Z'-\tau X-2c\eta .
\tag{IR18.1}
$$

They give a unit triangular change from $(\eta,H',Z')$ to $(\eta,X,R)$. On $K$, the $\eta$ and $X$ rows have image $4\mathbf Z_2\times32\mathbf Z_2$, with the two factors supplied by $y_1,y_0$ respectively, and $R$ annihilates $K$. Since the first two rows are independent on $K$, $R$ is uniquely determined by that annihilation and its coefficient one on $Z'$. CB76 shows that the normalized local rows span a primitive rank-three submodule of the local free cohomology, so $R$ is primitive there. Use the local tuples with these entries at two and zero at all other places of $S$. [CB76](../grh-comparison/55-actual-marked-evaluation-at-two.md) · [Integral image in CP-IR17](../../checkpoints/CP-IR17-exact-ideal.md#the-integral-image-of-the-normalized-marks)

The evaluations of $F_5$ have the form $(4x,4y,4z)$ modulo $32$ with $x=y\bmod2$, and every such triple occurs by CB80. Consequently $X(F_5)\subset 8(\mathbf Z/32)$ and $R(F_5)=4(\mathbf Z/32)$. For the equality use the triple $(0,0,4)$, on which $R$ is $4$. Here and below $J(F_n)$ denotes the image of a row $J$ at the precision of $F_n$.

Let $c_1,\ldots,c_4$ be the A175 norm coordinates modulo the five integral torsion residuals. CB80 identifies the digit $Z'/4\bmod2$ with $c_1+c_2$ and gives $H'/4=\eta/4\bmod2$ on $F_5$ and higher levels. CB93 gives

$$
I_6=I_7=\{c_1+c_2=0\}\subset I_5,\qquad
I_n=I_\infty=\{c_1=c_2=0\}\subset I_5\quad(n\ge8).
$$

In particular $X(F_j)$ and $R(F_j)$ are multiples of eight for $j=6,7$. Choose $z_7\in F_7$ whose residual has $c_1=c_2=1$ and $c_3=c_4=0$, and define

$$
\epsilon=R(z_7)/8\pmod2 .
\tag{IR18.2}
$$

Any other choice with residual in the same coset of $I_\infty$ differs, after subtracting the reduction of an integral class, by a class in the coefficient inclusion of $F_6$ into $F_7$. This follows from the coefficient exact sequence for the reduction to $F_1$. Such an inclusion multiplies the evaluation by two, and $R(F_6)$ is divisible by eight. The integral reduction pairs to zero with $R$. Hence $\epsilon$ depends only on the unique nonzero coset in $I_7/I_\infty$.

Classes with residual in $I_\infty$ give $R$ values divisible by sixteen on $F_7$ by the same subtraction. The other residual coset gives $8\epsilon$ modulo sixteen. Coefficient inclusion from $F_5$ to $F_7$ contributes the value $4\cdot4=16$ modulo $128$, so the exact image is

$$
R(F_7)=2^{4-\epsilon}(\mathbf Z/128).
\tag{IR18.3}
$$

## The torsion in the precision boundary

Use the scaled local module $W=\mathbf Z_2\{2\eta,4H',4Z'\}$ and the connecting map $\partial:W\to R^1\!\varprojlim K_n^{\mathrm{loc}}$ of CB91, where $K_n^{\mathrm{loc}}$ is the kernel of localization from unrestricted $H^1(G_{\mathbb Q},T/2^n)$ to the local groups at $S$. Write $\alpha=4R\in W$. The integral intersection of the rational annihilator of $K$ with $W$ is $\mathbf Z_2\alpha$. Indeed the first two normalized rows are independent on $K$, so the rational annihilator is a line. By (IR18.1) the coefficient of $4Z'$ in $\alpha$ is one and its other coefficients in the displayed basis of $W$ are integral. Thus $\alpha$ is a primitive generator of the intersection. [CB91](../grh-comparison/76-integral-boundary-and-sieved-prime-tail.md#cb91-integral-kernel-of-the-unbounded-support-precision-obstruction)

The rational kernel of $\partial$ is the rational annihilator of $K$ by CB91. The integral kernel on this line is determined by the vanishing pairing on $F_7$ modulo $128$ by the CB91 stopping criterion with $m=8$, using CB93's residual stabilization. The criterion follows from subtracting integral reductions and then applying coefficient inclusion, with finite Poitou–Tate duality and compactness for the integral localization. By (IR18.3), the image of the row $\alpha$ on $F_7$ is $2^{6-\epsilon}(\mathbf Z/128)$. Thus $t\alpha$ lies in the integral kernel precisely for $t\in2^{1+\epsilon}\mathbf Z_2$. Taking the quotient of $W$ by this kernel gives

$$
\partial(W)\simeq\mathbf Z_2^2\oplus\mathbf Z/2^{1+\epsilon} .
\tag{IR18.4}
$$

In particular the torsion is nonzero and cyclic. The order is two or four, with the choice given by (IR18.2).

## The simultaneous finite image

For $n\ge8$ every class of $F_n$ has the same residual as an integral class. Subtracting its reduction puts the difference in the coefficient inclusion of $F_{n-1}$. Conversely both the integral reductions and this inclusion give classes in $F_n$. Hence the marked evaluation image at precision $2^n$ is exactly the sum of the integral image reduced to that precision and twice the image at precision $2^{n-1}$. The factor of two is independent of the representative of each lower-precision value. Iterating gives the sum of the integral image and $2^{n-7}$ times the image of $F_7$.

In the $(\eta,X,R)$ coordinates, $\eta(F_7)$ is divisible by four by CB76, and $X(F_7)$ is divisible by eight. For $n\ge9$, multiplication by $2^{n-7}$ therefore puts these first two coordinates in $4(\mathbf Z/2^n)$ and $32(\mathbf Z/2^n)$, respectively. Their integral images are independent and both annihilate $R$, so they can be supplied or canceled independently for any $R$ value. By (IR18.3), the exact simultaneous image on $F_n$ is

$$
4(\mathbf Z/2^n)\times32(\mathbf Z/2^n)\times2^{n-3-\epsilon}(\mathbf Z/2^n)\qquad(n\ge9).
\tag{IR18.5}
$$

Setting $\eta=H'=0\bmod2^n$ sets $\eta=X=0$ in (IR18.5), so $Z'=R$ ranges over the third subgroup, of order $2^{3+\epsilon}$. At the original scales $H=\pm(u_4/2)H'$ and $Z=Q_4Z'$, where $v_2(u_4/2)=3$ and $v_2(Q_4)=1$ by CB76. If $\eta=H=0\bmod2^n$, then $X=H'\in2^{n-3}(\mathbf Z/2^n)$. This subgroup is contained in the third subgroup of (IR18.5), so $Z'=R+\tau X$ still has values exactly in the third subgroup, with every value attained by taking $X=0$. Multiplying by $Q_4$ gives the original finite two-zero $Z$ subgroup $2^{n-2-\epsilon}(\mathbf Z/2^n)$ of order $2^{2+\epsilon}$. Its lower valuation tends to infinity with $n$, giving zero in the integral limit as in IR17. [Original scale conventions](../grh-comparison/55-actual-marked-evaluation-at-two.md) · [Exact integral ideal](../../checkpoints/CP-IR17-exact-ideal.md)

## Two tests for the remaining bit

At modulus $128$, apply (IR18.2) to an actual class in the stated residual coset. The marked evaluation modulo sixteen also uses $a,c,\tau\bmod2$ in (IR18.1), with $\tau\bmod2=d/4\bmod2$ since $u$ is a unit. The prescribed mod-eight class lifted by IR15 has its mod-two residual in the integral image. The test here instead uses the other coset in $I_7/I_\infty$.

A second test avoids these coefficients. By (IR18.5), $\epsilon=1$ if and only if $F_9$ realizes the tuple $(\eta,H',Z')=(0,0,32)$ modulo $512$. Equivalently, $F_9$ realizes the original tuple $(\eta,H,Z)=(0,0,64)$ modulo $512$. In each test the value is attained exactly when the corresponding two-zero subgroup contains it.

For all $n\ge9$, the normalized two-zero third values reduce to zero modulo $2^{n-4}$, and the original two-zero third values reduce to zero modulo $2^{n-3}$. The exact smallest drops in precision giving this uniform vanishing of the values are $3+\epsilon$ and $2+\epsilon$, respectively, by the attained generators of the two subgroups. All statements concern the fixed AT-1 lattice.
