# The measured order-three Beal fibre on the long flag

This note treats the actual measured-$C$ branch of the dihedral cover at $p=3$, $v_3(C)=3$, $j=1$. The [pinned source case](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2567-L2593) takes weight zero and uses a long flag. We compute the exact selected paired read, its common integral coefficient receiver and its label loss. This is complementary to the [measured-$B$ calculation](beal-triadic-weight-zero-boundary.md), not a new global gain estimate or a proof of Beal.

## The actual long slope

Use $A=B+C$, $r^2=-B/C$, $U^3=(1+r)/(1-r)$ and $\rho=\zeta-\zeta^2$ with $\rho^2=-3$. Put $z=1/r=\rho^3a$ so that $a^2=C/(27B)$ is a unit. Set $V=-U$ and $x=(V-1)/\rho$. The [source cubic](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2494-L2524) is
$$
 x^3-\rho x^2-x=2a/(1-\rho^3a).
$$
All three simple residue labels satisfy $\bar x^3-\bar x=2\bar a\ne0$. All have depth $1/2$ from each of the three long flags since $\bar x\notin\mathbb F_3$; by the [source contact formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L887-L923) their contact is one. In particular there is no unique closest flag. Choose the same legitimate long frame $\alpha=(2,-1),\ \beta=(1,0)$ for all three labels. Its source row decomposes as
$$
 L(-V)=(-\zeta-\zeta^2V)\alpha+\rho(1-V)\beta.
$$
The first coefficient is a unit. With $h=(\zeta-\zeta^2V)/(1-V)$ as in the measured-$B$ calculation, the actual long slope is $s=-3/(h+2)=3K$. The denominator is a unit because $\bar h=1-1/\bar x$. Substitution gives
$$
 K(2K+1)(K+1)+a(3K+1)(3K+2)=0,\qquad \bar K=\bar x .
$$
The simple-root equation shows that $K$ really is unramified. The raw cubic root retains a ramified mark $U=-1-\epsilon\bar x$ modulo three where $\epsilon=\rho\bmod3$; that mark is not the formal conormal parameter below.

For $\bar a^2=1$ (square in $\mathbb F_3$), the three labels require $\mathbb F_{27}$; over the native $\mathbb F_{81}$ the extension degree is exactly three. For $\bar a^2=-1$ (nonsquare in $\mathbb F_3$), the labels are $j-\bar a$ for $j\in\mathbb F_3$, already in $\mathbb F_9$. The same trace and Hensel argument as for measured $B$ applies. Primitive triples $(-4,-31,27)$ and $(23,-31,54)$ show that the unchanged integer entries modulo 27 do not determine the type: they agree modulo 27 and have opposite square classes. Modulo 81 determines the type, not a chosen root.

## Exact paired read and integral clearing cost

In the [source pair of orders $(2,1)$](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1600-L1724), weight zero makes both displayed input coordinates integral. Let $R=W(k)$ be an unramified coefficient ring containing $K$ and $\sigma$ its Frobenius, and let $S=3K$ denote the coefficient lift on the lower slot. The two lower pivots are zero, attained on $(1,0)$ and then $(\xi,0)$. The exact common lower kernel is $Y_1=-SY_2+\xi^2Z$ for freely integral $Y_2,Z$. As $\theta_1\xi=-24$, the upper read is
$$
 3\delta\,\theta_1Y_2+576\theta_1Z,\qquad \delta=K-\sigma K.
$$
The unit $\delta$ gives upper pivot exactly one. Thus the source pivots on the paired interval are $(0,0,1)$ with weighted sum $1/3$ and primitive correction $e=0$.

In the actual [CP216 monic receiver](beal-native-monic-witt-core.md) use the rank-three suborder $R[\xi]/(\xi^2(\xi+24))$. The lower value and conormal of $u+v\xi+w\xi^2$ are $(u,v)$; its upper value is $\sigma(u-24v+576w)$. Keeping just the lower value permits an unscaled common slope by taking $u=S$, $\sigma(v)=-\delta/8$ and $w=0$, but the newly introduced conormal is a unit. Preserving both lower coordinates and the upper slope requires the scalar **3**, sharply: $3\delta$ does not lie in $576R=9R$, while the scaled target is reached by $3S+\xi^2w$, $\sigma(w)=\delta/64$. Necessity also follows in the original integral ring by divisibility by $\xi^2$ and evaluation. The failure first appears modulo nine. This comparison uses the unramified coefficient suborder; it does not identify that suborder with the full source ring.

## What the upper slot forgets

The true deck map in the long chart is $D(K)=-(1+2K)/(1+3K)$ and inversion gives $I(K)=-K/(1+3K)$, changing the sign of $a$. We have
$$
 \delta(DK)-\delta(K)=
 \frac{-3(K-\sigma K)(K+\sigma K+3K\sigma K)}
 {(1+3K)(1+3\sigma K)}.
$$
All three upper coefficients $3\delta$ agree modulo nine on each fixed sign, since $\bar\delta=-2\bar a$. In the square case every $\bar K+\overline{\sigma K}$ is nonzero, so all three are distinct modulo 27. Frobenius cycles these three distinct normalized coefficients modulo nine, which cannot occur for a coefficient of the old $W(\mathbb F_{81})$ at that precision. Thus the actual raw upper first forces the cubic unramified extension at modulo 27, even though its reduction modulo nine fits the old coefficient field. Its true lower slope already forces the extension modulo nine.

In the nonsquare case $I\sigma$ has exactly one fixed label per sign, the unique simple lift with $\bar K=-\bar a$. It makes $K+\sigma K+3K\sigma K=0$ exactly. The corresponding adjacent deck pair has equal upper coefficients at every depth; the third differs modulo 27. The equality compares the selected upper forms with matched free coordinates $(Y_2,Z)$ on their respective lower kernels, not unlabelled original columns. The lower slope digit modulo nine distinguishes all three. For example $2=-25+27$ admits $a=-i/5$, $i^2=-1$; the three successive $K$ are $(-3+i)/5,(-2+i)/5,(-1+i)/2$ and the three corresponding $\delta$ are $2i/5,2i/5,i$.

[Exact controls](../../computations/check_beal_measured_c_order_three.py).

**Dependence on the complement.** The exact alias uses the fixed $\beta$. An integral shear $\beta_k=\beta+k\alpha$ preserves the zero-weight input lattice and pivots, and sends $K$ to $K/(1-3kK)$. For the previously aliased pair $K,L$ with common $\delta$, the difference of the two new denominators is
$$
 -3k(K-L)[2-3k(K+L-\delta)] .
$$
Here $K-L$ and the bracket are units. Thus the raw upper coefficients separate the old pair first at precision $3^{3+v_3(k)}$ for $k\ne0$. Taking $k=3$ also preserves which profiles are equal modulo 27, so the three distinguish first modulo 81. The all-depth alias is not invariant under changing the frame complement.
