# RA97. The same marked minor at the real and finite places

Fix weight four, the six node labels $I=\{-2,-1,0,1,2,3\}$ and the RA41 signs $c_m=(-1)^{3-m}\binom5{m+2}$. Retain both actual fifth-difference columns $S_X,S_Z$. In this test the upper quotient by the common multiplicative bottom is used to measure a minor. The unprojected columns, both primary boundary tags and the AP97 obstruction complex still carry their original data.

## Two rational rows fixed before specialization

In the top quotient use the ordered monomials $e_0^{4-j}e_r^j$, $0\le j\le4$. There are unique functionals $L_1,L_2$ with

$$L_i\left(\sum_m c_m h_m(e_0+m e_r)^4\right)=h_i-h_0 \qquad(i=1,2).$$

The weighted Vandermonde matrix has rank five and kernel the constant six-tuples. Explicitly the rows, in the indicated basis, are

$$720 L_1=(72,12,-7,-3,6),\qquad720 L_2=(72,3,-14,-3,12).$$

Thus they are the same rational rows in the marked top basis at every place, and they are integral at every prime $p\ge7$. In the complex realization the $h_m$ are the genuine projected regulators. In an odd split finite chart the $h_m$ are the genuine top-projected unit Kummer classes. An identification of the two realizations of the six *node extensions* over a rational triple is a further arithmetic assertion. The rationality of the two rows in this marked chart is sufficient for the following placewise calculation.

## Exact finite determinant on a single arithmetic fiber

At a good-normalization odd prime $p\ge7$, let $t,u\in\mathbb Q_p$ satisfy $d=v_p(t)\ge1$, $\alpha=v_p(u-1)\ge1$, $u\ne1$. Write $f(t)=\sum_{n\ge1}a_nt^n$ and $g(t)=\sum_{m\ge1}b_mt^m$ for the top Kummer logarithms of RA38's actual $X,Z$ node combinations, omitting any constant killed by $L_i$. On the AP35/RA38 inputs $a_1,b_2$ are units, $b_1=0$, $n a_n,m b_m\in\mathbb Z_p$, and the series converge on this chart. For example $a_1=-16$ and $b_2=384$ in the orientation recorded there, up to the stated fixed gauge for the odd row. Use the actual logarithm, before dividing by its integral lattice generator. The chord determinant is

$$D=(f(tu)-f(t))(g(tu^2)-g(t))-(f(tu^2)-f(t))(g(tu)-g(t)).$$

Then

$$ v_p(D)=3d+3\alpha. \tag{97.1} $$

Indeed its $(n,m)$ coefficient is exactly

$$ a_n b_m t^{n+m}(u^n-1)(u^m-1)(u^m-u^n).$$

It vanishes for $m=n$. Otherwise the three factors have total valuation $3\alpha+v_p(nm(m-n))$, by the lifting-the-exponent identity in the odd principal-unit group. The coefficient-denominator bounds leave valuation at least $(n+m)d+3\alpha$. For $(1,2)$ the remaining factor is $u(u+1)(u-1)^3$ and equality holds. All other nonzero terms have $n+m\ge4$. This proves (97.1) with strict separation of the leading term. In particular **the top projections of the actual two secondary local classes are independent on every such fiber**. This follows from the rank-two determinant in local cohomology after the fixed top projection; the earlier rank-30 theorem concerns monodromy of the whole family. In the actual two unit Kummer lines, each logarithm lattice is $p\mathbb Z_p$. The determinant therefore has lattice order $3d+3\alpha-2$. All these claims use split $\mathbb Q_p$ fibers in the indicated good normalization. No dyadic, general ramified-field or exceptional-prime extrapolation is needed.

## A rational normalization with a residual factor at each selected prime

Let $\lambda=a/c\le1/2$ and use the explicit RA95/96 mark with $d_{\rm aux}=8abc$, $A=1+cd_{\rm aux}$. Its Legendre $X$-coordinate is a rational square with specified positive square root $A/(cd_{\rm aux})$. Set

$$ v=cd_{\rm aux}/A,\qquad b(\lambda,P)=\lambda^{-2}v^{-3}\in\mathbb Q^*. $$

This multiplier is rational over the original field and is independent of the marking sign. The mark and the integral sign action on the coefficient still use the RA95 descent. In particular $v$ is specified for this arithmetic family; it is not being defined by independent choices at the places.

* At the real place $v=1/(1+w)$, $w=1/(cd_{\rm aux})$, so $1/2<v<1$. RA96 proves that the absolute value of the *scalar chord determinant* is bounded above and below by constant multiples of $e^{-3\pi Y}$ for this single explicit mark and either sign. Thus $|bD_\infty|\asymp\lambda$ uniformly. For the full secondary exterior RA96 gives the same exponential order with a fixed polynomial in $Y$. CB9/CB16 gives $\log\|\eta\wedge\xi\|_\infty=-h_\infty+O(\log(2+h))$, $h_\infty=-\log\lambda$. The corrected real chord line therefore has the required leading cusp size in this marked frame.
* At a selected good split prime $p\mid a$ with $p\ge7$, the width-two parameter has $v_p(\lambda)=v_p(t)=d$ and the Legendre equation is minimal ($c_4$ is a unit). The auxiliary mark lies in the formal group over $\mathbb Q_p$. Its Tate unit is $u^2$ and its formal parameter $z=-X(P)/Y(P)$ satisfies $v_p(z)=v_p(u^2-1)=\alpha$ by the integral formal-group isomorphism for split multiplicative reduction. Since $p\mid a$, $c$ is a unit. The explicit coordinates satisfy $v_p(X(P))=-2v_p(d_{\rm aux})$, $v_p(Y(P))=-3v_p(d_{\rm aux})$, so $v_p(v)=v_p(d_{\rm aux})=\alpha$. The local sign character is trivial at $p$ and the same valuation holds for both choices of sign. By (97.1), $bD$ has raw logarithm valuation $d$, hence lattice order $d-2$ in $\det(U_p\oplus U_p)$ for the **two independent integral unit log lines**. The second subtraction by one is essential.
* At such a prime where $p\nmid D_4G_*$ the CB16 sandwich is an equality: the actual local carried generator is $p^{1-d}(\eta\wedge\xi)$ up to a unit. Define the local trial map on the marked rational generator $\eta\wedge\xi$ by its value $bD$ in the two-row log determinant. Its value on the carried generator has lattice order exactly $-1$. Its forward operator norm is $p$. This is an actual remaining reduced prime on this candidate even though its real cusp order is correct. The target lattice used in this test is fixed by the two actual Kummer rows. Replacing it by a larger lattice would require an independently justified arithmetic change of target.

For an unbounded counterfamily take primes $p\equiv1\pmod4$ outside the fixed normalization exceptions and primitive triples $(a,b,c)=(p,p+1,2p+1)$. The Legendre nodal tangents at the selected prime have slopes $\pm\sqrt{-1}$, so the fiber is split there. All three channels are active: $p$ is odd, $(p+1)/2>1$ is odd, and $2p+1>1$ is odd. The fixed $D_4$ and the bounds on the contact gcds $g_i=O(\log c)$ ensure $p\nmid D_4\operatorname{lcm}_i(2g_i)$ for all sufficiently large $p$ (each individual $2g_i<p$). Here $h=\log(2p+1)=\log p+O(1)$. A common comparison imposing these forward local maps on this two-Kummer determinant would spend at least $h-O(1)$ on this family. This rules out the stated two-row normalization with its specified lattices, even for the one-sided promotion budget. It does not impose a lower bound on a differently metrized independent target or on comparisons retaining a different part of the cyclotomic bottom.

The comparison is compatible with the real and finite contact *tests* of the logistic manuscript. Its independent-target cost bound requires the lower degree hypothesis of RA63. Equation (97.1) instead tests an actual operation and its two finite lattice factors. The large-prime counterfamily above is balanced and separate from the logistic exceptional-deficit triples; no unidentified local unit of a logistic triple has been prescribed. The full common cup/curvature and pure Frobenius comparison remains a different operation.

## An independent local target that absorbs exactly this factor

There is a geometric local alternative to the two-unit target. Keep the first factor as the integral Kummer unit line $U_p$ and take the second to be the tangent lattice $\operatorname{Lie}(\mathbb G_m)(\mathbb Z_p)$ with its canonical generator. The map on the second factor is the actual $p$-adic unit logarithm. Its image has index $p$ in that tangent lattice for odd $p$. This follows either from the logarithm/exponential isomorphism $1+p\mathbb Z_p\simeq p\mathbb Z_p$ or directly from $v_p(\log(1+p))=1$. The target of the corrected determinant is now $U_p\otimes\operatorname{Lie}(\mathbb G_m)(\mathbb Z_p)$, with raw log lattice $p\mathbb Z_p$ rather than $p^2\mathbb Z_p$. On the good selected primes just computed the carried value has order exactly zero. Thus this independently specified Kummer/tangent target gives a local isometry on that rank-one image at *all* the tested depths. It changes the target. Regarding the map back to two integral Kummer rows as an isometry would lose $\log p$ at each such place.

The local logarithm on points does not give a nonzero algebraic group homomorphism $\mathbb G_m\to\mathbb G_a$ over a number field: comparison of Laurent coefficients in $F(xy)=F(x)+F(y)$ forces $F=0$. Even a scalar multiple of the characteristic-zero formal logarithm in the ordinary coordinate $Z$ is integral over $\mathbb Z_p[[Z]]$ only for the zero scalar, by the coefficients at $Z^{p^r}$. On the deeper parameter $Z=pT$ it is integral, which accounts for the local distinction. These observations leave room for a de Rham or syntomic period comparison with an actual globally defined target. Its rational descent, other cusps, real realization and boundary are all needed before the local isometry can be used in RAG-P1.

## RA97b. The frozen two-column determinant at the other two cusps

Use the weight-four indexed label basis $(g_a,g_b,g_c)$ and the orientation of RA38/RA57 with $a$ the selected isolated label. The actual *frozen* columns are
$$
 X=g_b-g_c,\quad Y_1=g_a-g_b-\eta,\quad
 Z=Y_1+X/2=-\tfrac32(g_b+g_c).
$$
Here $\eta=g_a+g_b+g_c$. These identities follow by doing the RA38 residue contraction in the selected $a$ chart once. The replacement of $Y_1$ by $Y_1+X/2$ gives the RA38 raw-label formula $\psi_0 E_0-(\alpha/2+\beta)(E_++E_-)$. Keep these label coefficients at every node at a different cusp. Performing a fresh contraction at each cusp would change these columns.

For a normalized label vector $x$, let $h_x(T)$ be its ordinary top Kummer logarithm at the width-two parameter $T$, with the Iwasawa logarithm. AP19b, AP35a (35.1) and AP42a (42.1) give
$$
 h_x(T)= x_i\log_p T+c_4(x_+-x_-)T+\sum_{n\ge2}h_{x,n}T^n,
 \qquad c_4=u_4/2=-8 .
$$
Here $i,+,-$ mean the isolated and moving labels on this cusp. Indeed AP42a's actual augmentation connecting class $R$ has top $\kappa(T)$, and the AP19 inverse Bernoulli matrix gives residue $x_i$. AP35a computes the adjusted logarithm after removing precisely $x_i\log_p T$. On normalized labels the odd row divides the raw $A_4$ by $b_4(1-r_4)$, since the raw first coefficient has direction $(0,1,-1)$ in the local label basis; the raw sum has only even powers. The cyclotomic bottom of the isolated section projects to zero on the top and remains in the full marked endpoint. Moreover $n h_{x,n}\in\mathbb Z_p$ for the two indicated columns at good-normalization $p\ge7$, directly from AP35a's $H_4,F_4$ divisor-sum series and its fixed rational normalizations.

Write $h(T)=(h_X(T),h_Z(T))$, with logarithm coefficient vector $R_0$ and positive-series coefficients $A_n$. At the $b$-isolated cusp, choose $+=a,-=c$. Then $R_0=(1,-3/2)$ and $A_1=c_4(1,3/2)$. At the $c$-isolated cusp choose $+=a,-=b$, giving $R_0=(-1,-3/2)$ and $A_1=c_4(-1,3/2)$. Thus $R_0\wedge A_1=\pm3c_4$, a unit at every indicated prime. Exchanging the moving labels reverses its sign.

On a split $\mathbb Q_p$ chart let $d=v_p(t)\ge1$, $\alpha=v_p(u-1)\ge1$ and $u\ne1$. Use RA97's identical two rational chords
$$
 D=(h(tu)-h(t))\wedge(h(tu^2)-h(t)).
$$
All node valuations are equal, so both *chords* are genuine zero-valuation Kummer classes even though the individual frozen nodes may have nonzero residue. The logarithm-linear terms sum to
$$
 \log_p(u)\sum_{n\ge1}(R_0\wedge A_n)t^n(u^n-1)^2 .
$$
For $n=1$ the valuation is exactly $d+3\alpha$. For $n\ge2$ it is at least $nd+3\alpha+v_p(n)$ by the principal-unit lifting-the-exponent law. For the analytic-analytic terms the coefficient relative to $t^{n+m}$ for $n<m$ is $(A_n\wedge A_m)(u^n-1)(u^m-1)(u^m-u^n)$. Each valuation is at least $(n+m)d+3\alpha\ge3d+3\alpha$, using $nA_n,mA_m$ integral. The log-log wedge is zero. Therefore at **both nonselected cusps**
$$
                       v_p(D)=d+3\alpha .
$$
The two-unit logarithm determinant lattice order is $d+3\alpha-2$. This proves placewise independence without a bottom nonvanishing hypothesis. It uses the inherited nonselected label permutations on the local node family. It makes no identification of these nodes with a common global six-node mixed extension on the original number field.

**Failure of a two-sided isometry for the mixed target on primitive fibers.**
At $p\mid b$, $p\ge7$, the minimal Legendre equation at $\lambda=a/c\equiv1$ has a split node because its reduction is $y^2=x(x-1)^2$, with tangent slopes $\pm1$ at the node. In RA95–97's explicit mark $d_{\rm aux}=8abc$, $v=cd_{\rm aux}/(1+cd_{\rm aux})$, the sign splits by its local square criterion. Minimality and the integral formal-group comparison give $\alpha=v_p(d_{\rm aux})=v_p(b)=d$. Both signs have this depth. The multiplier $\lambda^{-2}v^{-3}$ has valuation $-3d$, so the corrected raw logarithm determinant has valuation $d$. When $p\nmid D_4G_*$ the unselected CB16 source has generator $p(\eta\wedge\xi)$ up to a unit. Relative to the Kummer/tangent target with raw lattice $p\mathbb Z_p$, its image has order $d$. This costs $d\log p$ in the inverse direction.

In particular take $(a,b,c)=(p-1,p,2p-1)$ for sufficiently large good primes $p\equiv3\pmod4$. All three channels are active because $(p-1)/2>1$ is odd, $p$ and $2p-1$ are odd and greater than one. The exceptional $D_4,G_*$ do not contain $p$ eventually, by RA97's same bounded-weight and individual contact-gcd argument. Here $d=1$, and the inverse cost from this single unselected cusp is $h-O(1)$. No lower bound on the positive forward cost to the Kummer/tangent target follows from this example. The exact general formula above also covers the other nonselected cusp on its stated split chart, without presuming an integral original-base normalization at a potentially additive place.

Pinned sources: [AP35a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc9ac8605ebba27c851a911944584b6e4ae51ebf/research/additive-period-geometry/18-all-cusp-exterior.md), [AP42a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc9ac8605ebba27c851a911944584b6e4ae51ebf/research/additive-period-geometry/23-higher-boundary-detector.md), [RA38/41](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c2d9113f4c5b1d16e7a3aa1c45f5f062a343c5fc/research/relative-addition-geometry/07-marked-channel-determinant.md), [RA57/59](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c2d9113f4c5b1d16e7a3aa1c45f5f062a343c5fc/research/relative-addition-geometry/10-global-hecke-path.md).

### The split infinity cusp can cost three halves of the height

Here infinity denotes the finite degeneration $p\mid c$ of the Legendre parameter. Write $n=v_p(c)>0$, $C_0=c/p^n$. Suppose $p\ge7$ is good for the indicated normalizations, $n$ is even, and $-aC_0$ is a square modulo $p$. Use the actual signed mark and original rational normalization from RA95–97. On the integral equation
$$
 E':Y^2=X(X-ac)(X-c^2)
$$
change variables by $X=p^nX'$, $Y=p^{3n/2}Y'$. This gives the integral model
$$
 (Y')^2=X'(X'-a C_0)(X'-p^n C_0^2).
$$
Its $c_4$ is a unit. Its nodal special fiber has tangent slopes $\pm\sqrt{-a C_0}$, so it is minimal split multiplicative already over $\mathbb Q_p$. Its discriminant valuation is $2n$, giving $v_p(t)=n$. The sign field of the auxiliary mark splits locally by RA95. On $E'$ the explicit $X(P),Y(P)$ have valuations $-2n,-3n$, since $v_p(8abc)=n$ and $1+8abc^2$ is a unit. Therefore $v_p(X'(P))=-3n$ and $v_p(Y'(P))=-9n/2$. In the minimal formal parameter $-X'/Y'$ and hence in the local principal square-root Tate coordinate $u$ one obtains $\alpha=3n/2$. Both signs give the same depth.

The rational quantities $v=cd_{\rm aux}/(1+cd_{\rm aux})$ and $\lambda=a/c$ have valuations $2n$ and $-n$, respectively. The frozen $c$-cusp formula gives
$$
 v_p(\lambda^{-2}v^{-3}D)
   =2n-6n+n+3(3n/2)=3n/2.
$$
At $p\nmid D_4G_*$ the unselected source generator has factor $p$, the raw Kummer/tangent target has lattice $p\mathbb Z_p$, and the carried image order is exactly $3n/2$.

For an explicit sequence choose large primes $p\equiv7\pmod8$ and
$$
 (a,b,c)=((p^2-1)/2,(p^2+1)/2,p^2).
$$
The summands are consecutive, and both are prime to $p$. Every channel is active, since $(p-1)/2>1$ is an odd factor of $a$, and $b>1$ is odd. Here $n=2$, $C_0=1$, and $-a\equiv1/2\pmod p$ is a square by the quadratic supplement for 2. As above, $p\nmid D_4G_*$ for all sufficiently large $p$ because the individual contact gcds are $O(\log c)$. The exact inverse log operator cost at this single split prime is $3\log p=(3/2)h$. This strengthens the inverse-direction counterfamily for this precise mixed target and mark; it uses no ramified-extension norm or descent convention at odd depth.

**Parity obstruction for a fixed rational renormalization.** On this same locus use an indeterminate $C$ and set $a=(C-1)/2$, $b=(C+1)/2$, $c=C$. The explicit $d_{\rm aux}=8abc$, $v$, and $\lambda$ are rational functions of $C$. Thus every fixed scalar in these data defined and generically nonzero on the locus restricts to some $H(C)\in\mathbb Q(C)^*$. This includes any rational expression in the marked coordinates invariant under $P\mapsto-P$ that descends to these rational data. Factor $H(C)=C^j U(C)/V(C)$ with $U,V\in\mathbb Z[C]$ and $U(0)V(0)\ne0$, absorbing fixed constants into the polynomials. For sufficiently large $p$ in the given progression,
$$
 v_p H(p^2)=2j,
$$
since $U(p^2),V(p^2)$ are both units. The raw determinant has order $2+3\cdot3=11$. Passing to the carried source and the Kummer/tangent target adds $1-1=0$. Multiplying by $H$ makes the carried order $11+2j$; equivalently, multiplying the already corrected chord of order $3$ by any additional such factor gives $3+2j$. Either integer is odd, so the two-sided logarithmic comparison budget at this single place is at least $\log p=h/2$. Consequently **no fixed rational-function scalar on this marked family** gives a sublinear two-sided comparison between these two lattices. A scalar whose restriction vanishes or is undefined generically gives no nonzero comparison on this family. This conclusion quantifies over fixed rational expressions; choosing separate arithmetic scalars on individual triples, adding a new cover on which $\sqrt C$ is supplied, replacing the target lattice, or measuring a one-sided budget is a different question.
