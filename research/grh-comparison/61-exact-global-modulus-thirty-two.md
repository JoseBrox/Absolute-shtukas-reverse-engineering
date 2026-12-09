# CB81. Exact global lifting modulo thirty-two

On the CB72 fiber let $\lambda=96/215,\ \mu=1-\lambda$, $T=\operatorname{Sym}^4T_2E(1)$ and $L=(\operatorname{Sym}^4T_2E)^*$. Write $v_j=A^{4-j}B^j$ with the common Tate factor understood. Keep the actual groups $F_n=H^1(G_{\mathbb Q,S},L/2^n)$, their residual images $I_n$, the everywhere locally liftable residual spaces $W_n$, and the primal strict groups $S_n=\ker(H^1(G_{\mathbb Q,S},T/2^n)\to\bigoplus_{v\in S}H^1(\mathbb Q_v,T/2^n))$. Put $B_L=H^2(G_{\mathbb Q,S},L)$.

**Theorem.** $I_5=I_4$, of dimension nine. In particular every residual direction constructed in A175 lifts globally to modulus 32. The complete finite groups are
$$
 F_5\simeq(\mathbb Z/32)^4\oplus(\mathbb Z/8)^2\oplus
                 (\mathbb Z/4)^4\oplus(\mathbb Z/2)^{25},
 \qquad
 S_5\simeq\mathbb Z/16\oplus(\mathbb Z/2)^3 .
$$
There is no cyclic summand of exact order sixteen in $(B_L)_{\rm tors}$. This determines the domain of the canonical digit map of [CB76](55-actual-marked-evaluation-at-two.md) on the entire nine-dimensional residual space. Its quotient by integral torsion has dimension four. Combined with [CB77](56-division-field-and-primal-lifting.md), at most one cyclic summand has order 32 or 64. The final section narrows the integral rank to two or three and proves that a global residual direction must fail by modulus 256. The constrained scalar remains open.

**Concurrent comparison.** [A183](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f08b30298092e647071b2cf4087503cdad22fc58/checkpoints/F0-5c-A34-fine-divisibility.md) independently determines the discrete fine group through order eight and reduces the strict modulus-32 question to a dichotomy. The final section below reproduces its fine layers using a different simultaneous system. [A185](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/834bbee7bfd229621b7685041ebe9492177569e6/checkpoints/F0-5c-A34-simultaneous-fine-lifts.md) gives explicit mod-eight fine representatives with unrestricted mod-sixteen lifts. The strict generator below settles the remaining choice at modulus 32. In particular the rank-two ambient marked digit of [A184](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9ee192e6fb1169a9040ba9bb239ef78d5b253ec/checkpoints/F0-5c-A34-canonical-digits.md) is attained in full at modulus 32, as in CB80.

## A globally specified strict generator

For the elliptic action $g=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$ in the CB72 marked basis, set $X=c/2\bmod2=\chi_\lambda$, $Y=b/2\bmod2=\chi_\mu$ and $h=(d-1)/4\bmod2$. The last is defined since $d=1\bmod4$. Matrix multiplication gives $dh=X\cup Y$, and the coboundary of the pointwise product $XY$ is $X\cup Y+Y\cup X$. Choose coherent sixteenth-root Kummer cocycles for the rational $\lambda,\mu$ by taking their square roots to satisfy
$$
 \sqrt\lambda=x(A_4),\qquad \sqrt\mu=x(B_4)-1 .
$$
Here $A_4,B_4$ are the marked basis points reduced modulo four. Their squares have the claimed values by the usual elliptic halving formulas, or by tangent doubling. Given these square roots, any of the eight compatible sixteenth roots suffices.

Write
$$
\begin{aligned}
 c_0={}&v_0\kappa_{16}(\mu)+v_4\kappa_{16}(\lambda)\\
       &+8(v_1+v_2)h+8(v_2+v_3)(h+XY).
\end{aligned}
$$
This is a global $T/16$ cocycle. The equivariance defect of the first monomial from a cyclotomic line is $8X(v_1+v_2)$, from the coefficients $4a^3c,6a^2c^2$ in $(gA)^4$ modulo 16. The last monomial similarly has defect $8Y(v_2+v_3)$. The two displayed cup identities cancel the entire resulting Kummer cochain boundary. All data are unramified outside $S$.

Use the following corrected global class:
$$
\begin{aligned}
 c={}&c_0-2v_0\kappa_8(5^3\,7\,17^3\,43^7)
          -2v_4\kappa_8(2^6\,3^4)\\
     &+8\big(v_1\chi_2+v_2\chi_{3\cdot7\cdot43}
                       +v_3\chi_{5\cdot7\cdot17\cdot43}\big).
\end{aligned}
$$
These correction maps are equivariant at their indicated precisions by CB77. At modulus two, $c$ represents $v_0\chi_\mu+v_4\chi_\lambda$. Adding the invariant boundary of $v_1+v_3$ converts it to $v_2\chi_{714}$. The latter is nonzero modulo the five global invariant boundaries by A173. Thus its inclusion in $H^1(T/32)$ by multiplication by sixteen is nonzero. Indeed all global discrete invariants have exponent two already locally at two, so the kernel of this inclusion is precisely those five boundary classes, as in A173. Once strictness of $2c$ modulo 32 is verified, $8(2c)\ne0$ exhibits its exact order sixteen.

## Independence of the choice of elliptic lifts

The relative phases of the selected roots and of the elliptic basis matter at this precision. Here is why the construction can be evaluated in local Tate bases. Change the lifts of the two elliptic basis vectors by right multiplication by $J=1+2K$, using the corresponding halves and their prescribed square roots. The cohomology class of $c$ stays the same when transported to the original coefficient lattice.

In the old basis $v'_0-v_0=8K_{21}(v_1+v_2)$ and $v'_4-v_4=8K_{12}(v_2+v_3)$ modulo 16. The change in $h$ under conjugation by $J$ is $K_{12}X+K_{21}Y$, by the lower right entry of the commutator modulo eight. Together these changes give $8K_{12}X(v_1+v_2)+8K_{21}Y(v_2+v_3)$. Adding $P_1=(1,0)$ to a half of $P_0=(0,0)$ changes its $x$ coordinate from $r$ to $1+(1-\lambda)/(r-1)=-r$, and adding $P_0$ to a half of $P_1$ changes $1+s$ to $\lambda/(1+s)=1-s$. Negating a half preserves its $x$ coordinate. The new compatible sixteenth roots therefore differ by powers of $\zeta_{16}$ of parities $K_{21}$ for $\lambda$ and $K_{12}$ for $\mu$. Such a change adds $(\chi_{\rm cyc}-1)m$ to a scalar Kummer cocycle. Since
$$
 (g-1)v_0=(\chi_{\rm cyc}-1)v_0+8X(v_1+v_2),\qquad
 (g-1)v_4=(\chi_{\rm cyc}-1)v_4+8Y(v_2+v_3)
 \pmod {16},
$$
the phase changes convert the total difference into an ordinary coboundary, including any even changes of root exponents. The correction monomials at their lower precisions depend only on the two elliptic vectors modulo two. This proves covariance under every lift of a fixed mod-two basis.

## The local phases and the strictness certificate

At each finite bad place use a Tate curve with period $q=t^2$, $v_p(t)=1$. Its potential quadratic twist acts trivially on the fourth symmetric power. Use the toric fourth root $i=\zeta_4$ and the fourth-division Tate vector $\sqrt t$. Normalize the standard Tate $x$ coordinate by an affine transformation $\mathcal X(t)=0$, $\mathcal X(-1)=1$, and put $z=\mathcal X(-t)$. The standard Legendre nome and Jacobi products give
$$
 z=16t f^8,\quad 1-z=H^8,\qquad
 f=\prod_{n\ge1}\frac{1+t^{2n}}{1+t^{2n-1}},\quad
 H=\prod_{n\ge1}\frac{1-t^{2n-1}}{1+t^{2n-1}}.
$$
Indeed the standard normalized half-periods $t,-1,-t$ correspond to $e_3,e_1,e_2$, so $z=\theta_2^4/\theta_3^4$, $1-z=\theta_4^4/\theta_3^4$. These identities of convergent formal power series apply at every place in question. Set $R=4\sqrt t\,f^4$, $P=H^4$. The Tate $x$-series gives $\mathcal X(\sqrt t)=-R$ and $\mathcal X(i)=1+P$. The square-root identities follow from doubling, and the signs from the formal leading terms $-4\sqrt t$ and $2$. Likewise $\mathcal X(i/\sqrt t)=\mathcal X(-i\sqrt t)$ has leading term $4i\sqrt t$. These formal leading terms select identities over the Laurent-series field before specialization, including at the coefficient prime. [Jacobi products, DLMF §20.5](https://dlmf.nist.gov/20.5) · [Half-period identities, DLMF §23.6](https://dlmf.nist.gov/23.6) · [Tate $x$-series, Kedlaya, Theorem 1](https://kskedlaya.org/18.727/tate-curve.pdf)

The marked bottom and top are those of CB73. The following choices of marked fourth-division vectors in the toric and upper Tate basis preserve their specified reductions, and the preceding covariance permits computing with them.

- At $2,3$ use $z=\lambda$, $x=\mathcal X$ and $(A_4,B_4)=(\sqrt t,i)$ in multiplicative Tate coordinates. Hence the selected roots $(\sqrt\lambda,\sqrt\mu)$ are $(-R,P)$.
- At $7,17$ use $z=1-\lambda$, $x=1-\mathcal X$ and $(A_4,B_4)=(i,\sqrt t)$. The roots are $(-P,R)$.
- At $5,43$ use $z=1/\lambda$, $x=\mathcal X/z$ and $(A_4,B_4)=(\sqrt t,i/\sqrt t)$. The roots are $(-1/R,iP/R)$, the latter sign given by the leading term just computed and $(iP/R)^2=1-1/z$.

At odd $p$ use normalized Frobenius $F$ fixing compatible roots of $t$, and $\tau$ with $\kappa_{16}(t)(\tau)=1$. The elliptic Tate matrices are $\operatorname{diag}(p,1)$ and $\left(\begin{smallmatrix}1&2\\0&1\end{smallmatrix}\right)$. To compute $h$, conjugate back to the marked basis and choose the unique scalar splitting sign for which $d=1\bmod4$. Thus $h$ uses the actual elliptic matrix. On a rational unit input $d$ the general Kummer evaluations on inertia and Frobenius are its valuation and the residue logarithm of $d/t^{v_p(d)}$, respectively, up to scalar coboundary. This conventional freedom applies directly to the lower-precision equivariant correction terms. For the primary terms use the actual selected roots. Write $K_R=4\kappa_{16}(2)+\kappa_{16}(t)$ for the representative of $\kappa_{16}(R^2)$ with square root $R$. Here $f,H$ are principal units, so their sixteenth roots exist with the prescribed principal square-root phases. The three pairs of primary cochains $(k_\lambda,k_\mu)$ on an element of cyclotomic value $g$ can therefore be taken as
$$
 (K_R+g-1,0),\qquad(g-1,K_R),\qquad
 (-K_R+g-1,-K_R+(g-1)/2),
$$
in the order of the three cusp conventions. The last half uses $\zeta_{32}$ as a sixteenth root of $-1$ with square root $i$. For the term $4\kappa_{16}(2)$ alternative root choices change the reference exponent by a multiple of four and hence only by an ordinary coboundary in $c$.

The [standard-library certificate](check_strict_thirty_two.py) evaluates $c$ and checks $(T(g)-1)w=2c(g)\bmod32$ on both tame generators. For the displayed residue-log convention literal witnesses $w$ in the Tate basis are, in increasing prime order,
$$
 (10,9,0,8,4),\quad (6,7,4,2,1),\quad(12,15,8,0,2),
 \quad(0,11,0,8,2),\quad(10,7,4,10,1).
$$
All eight odd multipliers on the Frobenius residue logarithm modulo sixteen are checked separately at each prime, with inertia normalized as above. Discrete log ambiguities by multiples of $p-1$ act by scalar coboundaries in the equivariant corrections. The tame generators suffice as in CB73. At the real place choose an integral real eigenbasis, which exists since complex conjugation is the identity modulo two. In the marked order its matrix is $\operatorname{diag}(-1,1)$, so $h=X=Y=0$. All correcting radicands are positive and can use positive roots since their coefficient maps are equivariant. For the primary terms both compatible Kummer values are even since $\lambda,\mu>0$, with either sign of each halving-coordinate square root allowed. The cochain takes values in $v_0,v_4$, both negative eigendirections of $T$, so $2c$ is a coboundary there. The checker verifies every such pair.

At two, $t\equiv\lambda/16\equiv2\bmod8$. The products give $f\equiv7$, $H\equiv5\bmod8$. Therefore $-f$ is a square and $t/(\lambda/16)=f^{-8}$ is a sixteenth power. Choose compatible roots of $t$ accordingly. Set $g=\chi_{\rm cyc}\bmod32,\ a=\kappa_{16}(2),\ b=\kappa_{16}(5)$. For an input $d=(-1)^s2^v5^e$ modulo sixteenth powers the cochain $k(d)=s(g-1)/2+va+eb$ represents its Kummer class, since odd units are determined modulo 64 up to sixteenth powers. Write $k_t=k(\lambda/16)$. The standard primary representatives with the selected square roots are now
$$
 k_\lambda=4a+k_t+8k(-1)+(g-1),\qquad
 k_\mu=8k(5).
$$
Indeed the eighth powers $f^8,H^8$ in the products contribute eight times their quadratic characters, and the first square root has the prescribed minus sign. The same chosen root of $t$ gives the untwisted Tate shear $2k_t$. For the literal vector $w=(2,9,8,0,0)$ the certificate checks the full identity $(T(\sigma)-1)w=2c(\sigma)\bmod32$ for every $(g,a,b)$ with $a\bmod2$ given by the action of $g$ on $\sqrt2$, all 2,048 tuples. This proves $2c\in S_5$.

## Duality and size

By [A175](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a49737b63b82ea017ed05bde3b3e1cd353da81af/checkpoints/F0-5c-A33-exact-global-modulus-sixteen.md), $S_4\simeq\mathbb Z/8\oplus(\mathbb Z/2)^2$ and $\dim W_5=11$. [A173](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a49737b63b82ea017ed05bde3b3e1cd353da81af/checkpoints/F0-5c-A33-strict-Selmer-and-modulus-sixteen.md) gives $(W_5/I_5)^\vee=S_4/\mathrm{red}(S_5)$ by finite Poitou–Tate duality. Doubling a strict class factors through reduction followed by coefficient inclusion. The inclusion is injective on the coefficient modules, not necessarily on cohomology. Only the inequality that the order of the doubled class is at most that of its reduction is used below. Our order-sixteen class has reduction of order eight, so $\dim I_5\ge 11-\log_2(32/8)=9$. The inclusion $I_5\subset I_4$ gives equality, and also $|\mathrm{red}(S_5)|=8$. A173's stable strict two-torsion has dimension four, so $|S_5|=2^4\cdot8$ and its abstract group follows. The dimension-drop formula of CB73 now gives zero exact-order-sixteen factors in $(B_L)_{\rm tors}$. Its known exact-order counts at $2,4,8$ are $20,4,2$ and the integral $H^1(L)$ torsion is $(\mathbb Z/2)^5$. The noncanonical coefficient splitting of CB73 gives the asserted $F_5$, of order $2^{59}$.

## The first divisions in the discrete fine group

Let $W=T[1/2]/T$, and let $K_1$ be the kernel of global-to-local $H^1(W)$ as in [C26/AP124](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b7cba9a155a42a00b8c985e0654f043d2689d92/research/additive-period-geometry/68-primal-lifting-and-the-fine-boundary.md). Then
$$
 K_1[4]\simeq(\mathbb Z/4)^2\oplus(\mathbb Z/2)^2,\qquad
 K_1[8]\simeq(\mathbb Z/8)^2\oplus(\mathbb Z/2)^2.
$$
The two-dimensional subspace of $K_1[2]$ divisible by two in $K_1$ is generated by the images of $v_0\chi_{119}$ and $v_2\chi_{714}$. The first already has an order-eight division in the sense that it is four times an order-eight class, and the second is eight times the order-sixteen class just constructed. The next section determines the remaining ambiguity at sixteen. C26's independent order-eight-layer **boundaries**, coming from $v_0\chi_7$ and $(v_2+v_4)\chi_{15}$, are represented by two elements of order two which split off a direct summand $(\mathbb Z/2)^2$ of the discrete fine group itself.

For the upper bound represent a fine element killed by two in $H^1(T/2)$. C26's nine-dimensional primary preimage modulo the five global invariant boundaries gives $K_1[2]$. In the three even positions, with squareclass $1$ denoting zero, take the following ordered basis of the preimage:
$$
\begin{gathered}
(-1,1,1),\ (7,1,1),\ (17,1,1),\ (1,-1,1),\ (1,714,1),\\
(215,1290,1),\ (1,1,-1),\ (1,15,15),\ (215,15,86).
\end{gathered}
$$
The [fine checker](check_discrete_fine.py) independently verifies the dimension, membership and independence by the local Tate conditions of CB72–74/AP124. For division in $K_1$, a class in $H^1(T/4)$ must map into the local kernels of $H^1(T/4)\to H^1(W)$ at each place. The coefficient exact sequence for $W$ shows this test is necessary: choose a preimage of a fine division in $H^1(T/4)$, then adjust the residual representative by a global invariant boundary if necessary. Those five boundaries themselves have lifts to integral torsion, which are locally rational principal coboundaries. At places with zero primal rational invariants, the local kernel is represented by rational principal coboundaries whose differences are integral, reduced modulo four. This follows by lifting a local invariant in $W$ to a rational vector. The local rational invariants vanish at the four finite places used next.

Take the specified global lifts of the nine basis elements by even-coordinate quartic Kummer maps. Every other lift of the same residual differs by the image of twice an arbitrary global mod-two class. Thus there are 35 binary correction variables, the *same* at all places. At $5,7,43$ use the same normalized Tate matrices $M=((T(F)-1),(T(\tau)-1))^{\rm t}$, with the two blocks stacked. At 7 and 43 the discrete primal invariant denominators divide two, and at five they divide four. For example Smith pivot valuations for the two stacked blocks at these places are $(1,1,1,1,1)$ at 7 and 43 and $(1,1,2,2,2)$ at 5, as also seen from A173's invariant calculation. Hence every row of an invertible elimination matrix $U$ for which $UM=0\bmod16$ imposes a necessary mod-four equation on the cochain's values at $F,\tau$. At two the discrete invariant exponent is two by CB72, so test the corresponding rows on $(T(g)-1)/2$ modulo four.

For necessity at two one needs actual local Galois elements. The four triples $(g,a,b)=(7,0,0),(5,1,0),(1,2,0),(1,0,1)$ at precision $(8,4,4)$ used in the checker all occur. Over $k=\mathbb Q_2(\zeta_8)$ the classes of $\sqrt2$ and $5$ in $k^\times/k^{\times2}$ are independent. Indeed $\sqrt5$ generates the unramified quadratic extension, whereas $k$ is totally ramified. Neither $\sqrt2$ nor $5\sqrt2$ is a square in $k=\mathbb Q_2(\sqrt2)(i)$: if $(u+iv)^2$ is real then $uv=0$, and either possible sign has odd valuation in $\mathbb Q_2(\sqrt2)$. It follows that $2,5$ generate $\mathbb Z/2\oplus\mathbb Z/4$ modulo fourth powers in $k$. Their order-two subgroups are independent by the preceding squareclass test, since $-1$ is a square in $k$. Kummer theory now gives all pairs $(a,b)$ above each $g$ consistent with the action on $\sqrt2$. Use $t=\lambda/16$ modulo fourth powers as established above.

In the nine input bits and 35 shared corrections, each primary representative already passes the local mod-two tests. Thus the local projected obstruction, after division by two, is binary linear, using the sum of the nine *specified* quartic lifts. Eliminating the 35 corrections at these four places leaves precisely the two independent row masks $0{\rm x}006$ and $0{\rm x}180$ on the ordered nine inputs (least significant bit first). Both choices of the relative Kummer orientation at the odd primes and both allowable signs at five give the same projection. These necessary conditions leave dimension seven before quotienting by the five global invariant boundaries. The two independent survivors specified in the theorem actually have the claimed divisions by CB77 and by the strict class $2c$ above. The images of global invariant boundaries in $H^1(W)$ vanish; the two surviving residuals stay independent modulo them. This proves the matching upper and lower bounds.

Finally the two boundary representatives of C26 have independent failures of the two row conditions, while the five invariant boundaries pass. They therefore have independent images in $K_1/2K_1$. A binary projection onto their images splits their inclusion as a direct summand. This identifies the first two elementary factors in the fine group itself; further divisibility of the two surviving directions and the full CB64 quotient remain open.

## The 119 class stops at order eight

[A189](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/248f41c41dc9842a6e0995449e832a38e6b70dd3/checkpoints/F0-5c-A34-fine-rank-bound.md) independently proves the nondivisibility of the 119 class and the rational rank interval below using the same norm identity, a quadratic-field corestriction, and separate local computations. Here the global representative uses a sign cochain over $\mathbb Q(\sqrt{-119})$, and three literal left vectors certify its complete obstruction. Combining this common negative result with the strict order-sixteen 714 generator gives the full $K_1[16]$ and the forced failure by modulus 256.

**Theorem.** In the discrete primal fine group,
$$
 8K_1[16]=\langle v_2\chi_{714}\rangle,\qquad
 K_1[16]\simeq\mathbb Z/16\oplus\mathbb Z/8\oplus(\mathbb Z/2)^2.
$$
In particular there is exactly one cyclic factor of exact order eight and only one remaining factor that can continue to higher order or be divisible. The rational primal fine dimension $u$ is zero or one. Equivalently, on the actual test fiber,
$$
                2\ \le\ \operatorname{rk}H^1(G_{\mathbb Q,S},L)=2+u\ \le\ 3 .
$$
The rank equality is CB63. This improves the upper bound four from A175 and AP124.

Let $\omega$ be the image of $v_0\chi_{119}$ in $K_1[2]$. It has the same image as $v_0\chi_d$ for $d=-119$, because $v_0\chi_{-1}$ is the global degree-zero invariant boundary of $v_0$. To test whether $\omega\in8K_1[16]$, one can use *all* global $T/16$ lifts of this one residual $v_0\chi_d$ and test for local triviality after mapping to $W$. Indeed every class in $H^1(W)[16]$ lifts to $H^1(T/16)$ by the coefficient sequence. An ambiguity in the chosen residual representative is a global invariant boundary. Its genuine integral torsion class adjusts the representative and maps to zero in $H^1(W)$.

Put $l=1290$, take $\sqrt l=24/x(A_4)$, and choose a sixteenth root of $d$ with square root $r$. The integer-norm identity $71^2-4l=d$ gives
$$
 u_r=(71+r)/2,\qquad N_{\mathbb Q(r)/\mathbb Q}u_r=l .
$$
For $\epsilon=\chi_d$, define $h_d$ by
$$
 g\sqrt{u_r}=(-1)^{h_d(g)}
       (\sqrt{u_r})^{(-1)^{\epsilon(g)}}(\sqrt l)^{\epsilon(g)}.
$$
Then $dh_d=X\cup\epsilon$, and a specified global lift is
$$
                  c_*=v_0\kappa_{16}(d)+8(v_1+v_2)h_d.
$$
The sign identity proves the cup formula by composition. The norm is an $S$-unit, so all radical fields in this construction are unramified outside $S$. On changing the lift of $A$ by $2K_{21}B$ as above, $v_0$ changes by $8K_{21}(v_1+v_2)$ and $\sqrt l$ changes sign by $K_{21}$. The resulting terms cancel. Changing $r$ to $-r$ interchanges $u_r$ with $l/u_r$. Taking $\sqrt l/\sqrt{u_r}$ as the new root changes $h_d$ by $X$. The simultaneous odd change of the Kummer phase cancels this up to an ordinary coboundary by the $v_0$ defect above. This permits compatible local root choices in the following necessary tests.

The ambiguity in lifting the residual is exactly the image of twice $P_3=H^1(T/8)$. By AP123, its residuals are spanned by the two unrestricted extreme monomials, the genuine integral invariant boundaries, and a single additional middle representative with residual $v_2\chi_{15}$. The invariant boundaries disappear after coefficient inclusion by two since twice an integral half-boundary is an ordinary coboundary. The kernel at each lower precision is likewise the image of the preceding coefficient group. Therefore every lift of $v_0\chi_d$ is $c_*$ modified by integral combinations of the following seventy columns on the seven CB72 units:
$$
 2v_j\kappa_8(a)\ (j=0,4),\qquad
 4v_j\kappa_4(a)\ (j=0,2,4),\qquad
 8v_j\chi_a\ (0\le j\le4).
$$
There is a second coset obtained by additionally adding twice the AP123 middle lift. That lift is $v_2\kappa_8(15)$ plus terms in $4(v_0+v_1)$ and $4(v_3+v_4)$ times explicit binary cochains. In the negative test allow *arbitrary* binary values of those terms separately at each tested local generator. This also covers a change in the Kummer representative of 15, after removing an ordinary coboundary via the equivariance defect of $v_2$ modulo eight. All lower-precision equivariant columns can use convenient local scalar representatives. Their global coefficients must be shared by all places.

Only the places $2,3,5$ are needed. At each of them $d=-119$ is a square. Choose a local root $r$; then the primary terms in $c_*$ have local representatives $2\kappa_8(r)$ and $h_d=\chi_{(71+r)/2}$. At $3,5$ choose the root $r=71$ in the residue field, possible since its square equals $d$ there and it is a nonzero unit. The unit $(71+r)/2$ has the same residue. At two the root congruent to $3\bmod4$ is $67\bmod256$: $67^2=d\bmod512$ and squaring distinguishes the two $2$-adic square roots modulo 256 under this sign. In particular the two local units can use the representatives $67,69$ at the required precisions.

If a global lift maps to zero locally in $H^1(W)$, it must be a rational principal coboundary with integral values, reduced modulo sixteen. At two all such denominators divide two, hence $2c$ must be a coboundary modulo 32. At $3,5$ all denominators divide four, hence in particular $16c$ must be a coboundary modulo 256. To combine equations in $\mathbb Z/256$, multiply the dyadic relation by eight. Use the same tame and dyadic matrices as in the positive calculation, and take only four dyadic tuples
$$
 (g,a,b)=(31,0,0),\quad(5,1,0),\quad(1,2,0),\quad(1,0,1).
$$
Since this is an obstruction, verify their occurrence. In $k=\mathbb Q_2(\zeta_{32})$, $\sqrt2$ and $5$ have independent squareclasses. The quadratic extension by $\sqrt5$ is unramified. For $s=1,5$ the polynomial $x^4-2s^2$ is Eisenstein at two. If a root were in the abelian field $k$, its quartic subfield would be normal and contain $i$ (conjugates include the root multiplied by $i$), hence coincide with $\mathbb Q_2(\sqrt2,i)$. The preceding odd-valuation argument there excludes a square root of $s\sqrt2$. It follows that $2,5$ have respective orders eight and sixteen in $k^\times/k^{\times16}$ and their order-two subgroups are independent, using $\mu_{16}\subset k$. Kummer theory therefore gives the full product above every $g$ consistent with the parity of $a$. All four tuples are actual local elements.

The [negative certificate](check_fine_sixteen.py) supplies three literal left vectors and verifies their entries by direct multiplication. Write the cochain constraints in the Tate primal basis, using the four dyadic tuples first, then $(F,\tau)$ at 3 and 5. For the coset containing the middle lift, a twenty-entry left vector at two alone has product zero modulo 256 against every global correction column, every local coboundary column and every additional arbitrary dihedral sign column. Its product with the target is **128 modulo 256**. Without the middle term, one of two forty-entry left vectors gives the same contradiction on the three places; the choice depends only on the Frobenius residue-log multiplier modulo four at 5. The program checks all 64 choices of the log orientations at 3 and 5. Its verification uses no solving or enumeration of global lifts. Thus neither possible global coset gives a fine sixteenth-order root, proving $\omega\notin 8K_1[16]$.

By the preceding fine calculation, any eight-divisible element in $K_1[2]$ lies in the span of $\omega$ and $v_2\chi_{714}$. The latter *is* eight-divisible by the strict order-sixteen class above. Consequently their sum is excluded as well. This gives the claimed structure and corank bound.

**A forced finite obstruction.** [A192](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c2274634d32c1fa8d274152f1dd4896ff4da1512/checkpoints/F0-5c-A34-residual-bound-256.md) independently obtains the drop by modulus 256 using strict-group growth. At least one cyclic summand of $(B_L)_{\rm tors}$ has exact order $32$, $64$ or $128$. In particular $\dim I_8\le8$ at modulus 256: some A175 residual that survives modulus 32 fails by this level. To see the bound uniformly, AP124's Poitou–Tate quotient $B_L/K_1^\vee$ has exponent sixteen, so $16B_L\subset K_1^\vee$. The compact group $K_1^\vee$ has exactly one factor of length above three (free permitted), one factor of length three and two of length one. By the CB73 dimension-drop formula and $\dim I_5=9$, $B_L$ has exactly two factors of length at least five when free summands are counted: explicitly $\operatorname{rk}B_L=u$ and the number of such finite factors is $2-u$. The smaller of the two is finite since $u\le1$. If both had length at least eight, $16B_L$ would have two factors of length at least four, impossible inside $K_1^\vee$. For a direct check, multiply the inclusion by eight: $128B_L\subset 8K_1^\vee$ and the latter is procyclic. Thus the smaller finite length is between five and seven inclusive. Neither its precise order nor the choice between rational ranks two and three is decided here.

The size $2^{37}$ of AP124's explicit quotient gives a more precise comparison for the remaining long factors. Write $b\in\{5,6,7\}$ for the smaller length just identified. If $u=0$, let $a$ be the length of the last finite factor of $K_1^\vee$ and $c$ the larger length of $B_L$. Then
$$
                      c-a=8-b\in\{1,2,3\}.
$$
Indeed $B_L$ has low-factor length $20+2\cdot4+3\cdot2=34$, and $K_1^\vee$ has low-factor length $2+3=5$. Subtracting lengths in the exact quotient gives $37=34+b+c-(5+a)$. If $u=1$, the remaining long factor in each group is free. The image of $K_1^\vee$ on the free quotient of $B_L$ then has index $2^{8-b}$, by the same calculation with the two finite torsion subgroups. These identities retain the one undetermined smaller order and the actual rational-rank alternative.

[CP-064 audit](../../checkpoints/CP-064-proofs-and-comparative-audit.md): the reduction-order argument does not require injectivity on cohomology. Integral rank and the first actual residual loss remain unresolved.
