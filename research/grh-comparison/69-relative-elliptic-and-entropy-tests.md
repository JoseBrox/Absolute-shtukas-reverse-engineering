# Actual Legendre crystalline and Tate tests, and an entropy metric (FL3–FL6)

The following supplements [FL1–FL2](68-relative-lambda-descent.md). It uses the actual Legendre elliptic coefficient, not an identification of a scalar Witt carry with the higher Eisenstein extensions. In particular neither ordinary crystalline comparison nor the rational Tate tests below supply the original thick-support prismatic arrow.

## FL3. An actual integral two-lift comparison on the good Legendre chart

Let p be odd, R the p-adic completion of Z_p[x,1/x,1/(1-x)], and E the smooth proper Legendre curve y^2=z(z-1)(z-x) over R. In M=H^1_dR(E/R) use omega=dz/(2y) and eta=z dz/(2y) (second kind class). This is an integral basis: omega generates the Hodge line, and the polar principal part at infinity of eta, in parameter -z/y, is dt/t^2. The de Rham pairing via its local primitive -1/t and omega=dt+... is a unit. This is the usual smooth proper elliptic de Rham description, including odd residue characteristic. In these coordinates the Gauss–Manin connection satisfies
$$
 \nabla_{\partial_x}\omega=(\eta-x\omega)/(2x(x-1)),\quad
 \nabla_{\partial_x}\eta=(\eta-\omega)/(2(x-1)).
$$
For example, differentiate the rational forms and reduce the exact differential of z(z-1)/y. The coefficients are integral on R.

Both phi_0(x)=x^p and phi_1(x)=1-(1-x)^p extend to endomorphisms of R, since modulo p they preserve the units inverted in R. They agree modulo p. Write Delta=phi_1(x)-phi_0(x)=F_p(x)=pC_p(x). The crystalline stratification on the smooth proper relative H^1 gives an isomorphism
$$
 T:\phi_1^*M\longrightarrow\phi_0^*M,\quad
 T(e_1)=\sum_{n\ge0}\frac{\Delta^n}{n!}\phi_0^*(\nabla_{\partial_x}^n e)
$$
where e_1=phi_1^*e. This formula on the basis defines the R-linear map, with the usual crystalline cocycle and inverse by reversed endpoints. We use the standard smooth proper crystalline–de Rham comparison and Taylor stratification of a crystal (see Stacks Project [60.17](https://stacks.math.columbia.edu/tag/07J7) and [60.26](https://stacks.math.columbia.edu/tag/07N0)). There is no convergence loss: every derivative in the formula has integral coefficients, and v_p(n!)<= (n-1)/(p-1) for n>=1. Thus T is integral, congruent to identity modulo p, and invertible over R. It preserves the cup pairing.

More precisely its Hodge leakage b, the eta_0-coordinate of T(omega_1), has the exact form b=Delta H, where H is a unit in R with
$$
 H\bmod p=\frac1{2x^p(x^p-1)}.
$$
After division by Delta, all terms of order n>=2 are divisible by p, using the same factorial estimate (p odd); the first derivative is the displayed connection matrix. Consequently, on a good Z_p point the leakage valuation is exactly s=v_p(Delta) (infinity for Delta=0). Even if the point is an entropy zero modulo p, the second derivative of the *family* leakage detects it:
$$
 D^2(b/p)\equiv (H\bmod p)a(x)\pmod p.
$$
Indeed D(H mod p)=0 since H mod p is rational in x^p, and apply FL2. This expression is a unit on the good chart; it is a derivative before specialization, not a claim that the leakage at the point itself is always nonzero modulo p^2.

Let F_i:phi_i^*M -> M be the actual relative crystalline Frobenius linearizations. Crystalline naturality gives F_0 T=F_1. Each F_i sends omega_i into pM (relative Frobenius modulo p has zero differential on forms), and its determinant is p times a unit by the cup pairing and the degree p on H^2 (class of the origin). Therefore F_i maps the lattice spanned by omega_i/p,eta_i isomorphically to M. For the ordinary symmetric power of degree k and e_(j,i)=omega_i^j eta_i^(k-j), its exact Frobenius-divisibility lattice is
$$
 \{v:\operatorname{Sym}^k F_i(v)\in p^m\operatorname{Sym}^k M\}
 =\bigoplus_{j=0}^k p^{\max(m-j,0)} R e_{(j,i)},\qquad m\ge0
$$
where v is restricted to the integral pullback symmetric power. This follows by using the basis F_i(omega_i)/p,F_i(eta_i) of the target and its ordinary monomial basis. T on symmetric powers thus preserves every such divisibility stage and intertwines the divided Frobenius maps on those stages. This is an actual pure crystalline coefficient comparison, not a constructed arbitrary prismatic Nygaard comparison.

In contrast, for 1<=j<=k, at a good Z_p point with finite leakage s, the exact first leakage exponent of the ordinary symmetric Hodge filtration step F^j is s+v_p(j). To see this, factor the 2-by-2 matrix T into upper triangular matrices preserving the Hodge line and a lower shear omega -> omega+t eta with v_p(t)=s (the upper-left entry is a unit). For a monomial of omega-exponent r>=j, a crossing of the j-th step uses i>=r-j+1 copies of t; its coefficient is binom(r,i)t^i. The numerator product for the binomial contains j, so its order is at least v_p(j)-v_p(i!)+is >= v_p(j)+s. Equality occurs at r=j,i=1. The two Hodge filtrations coincide modulo p^N exactly for N<=s+v_p(j). When Delta=0 there is no leakage. This uses the ordinary symmetric powers, not the divided tensor convention.

The scope is the pure coefficient on a smooth good odd-prime chart. The theta moment, torsor marking, integral middle bundle with both cup defects, non-strict supported absolute counit, and pre-good-field descent are not constructed by this argument. Ordinary Hodge flags cannot simply be identified with the Frobenius-divisibility stages. The good-prime comparison is a specific required test of such an extension of the diagram.

## FL4. Exact cusp mismatch for the two power lifts

Here the two lift values in a *selected small cusp coordinate* give two different generic Legendre fibers. We test ordinary equivariance of their actual elliptic coefficients, not merely two formal scalar entropy values. For odd p let x=p^d u, d>=1, u a unit. Put x_0=x^p and x_1=1-(1-x)^p. The Tate half-nome t on this cusp satisfies
$$
 x=16t f(t)^8,\qquad
 f(t)=\prod_{j\ge1}\frac{1+t^{2j}}{1+t^{2j-1}}\in1+t\mathbb Z[[t]],\quad q=t^2.
$$
Use the Jacobi products and the modular lambda identity ([DLMF 20.4](https://dlmf.nist.gov/20.4), [23.15.6](https://dlmf.nist.gov/23.15.E6)), and the Tate uniformization with the given j-invariant ([Kedlaya, Tate curves, Theorem 1](https://kskedlaya.org/18.727/tate-curve.pdf)). The formal inverse of t f(t)^8 has integral coefficients and leading coefficient one. This describes the actual Tate parameter after the possible quadratic splitting twist; even symmetric powers are unaffected by that twist. Denote the half-nomes at x_i by t_i, and d_i=v_p(t_i). At odd p, x_1=px A_d(u), where
$$
 A_d(u)=1+\sum_{j=2}^p(-1)^{j+1}\binom pj p^{-1}(p^d u)^{j-1}\in1+p^d\mathbb Z_p[u].
$$
The last coefficient has the required p-divisibility as well. Hence d_0=pd,d_1=d+1.

Use log_p(p)=0, write z=log_p u, L=log_p16. The determinant of the valuation and log coordinates of the two Kummer classes of t_i is
$$
 D_{\rm Kum}=d_0\log_p t_1-d_1\log_p t_0
 =-pz-((p-1)d-1)L+E(u),
$$
where E=pd log A_d -8pd log f(t_1)+8(d+1) log f(t_0). The nome identity gives this expansion directly. Its remainder has valuation at least d+1, and
$$
 v_p(E(u)-E(u'))\ge d+1+v_p(u-u')
$$
on the same unit residue class. Indeed A_d-1 has coefficients in p^d, t_1 and t_0 are integral convergent series in the scaled arguments x_i/16 of orders d+1,pd respectively, and their differences gain those orders times u-u'. The log is isometric on principal units. Since pd>=d+1 these estimates apply to all terms, including the multiplier pd in the first term.

This gives an exact matching classification. If v_p(((p-1)d-1)L)=1 then D_Kum has order exactly one for every unit. Otherwise the constant is divisible by p^2 (including zero). On each Teichmuller residue class write u=zeta exp(z), z in pZ_p. The fixed point equation
$$
 z=-((p-1)d-1)L/p+E(zeta\exp z)/p
$$
is a contraction of pZ_p into itself of gain at least d. There is a unique matching z_* in each residue class, and off this match v_p(D_Kum)=1+v_p(z-z_*). This includes Wieferich primes: when v_p(log_p16)=1, matching requires d=-1 modulo p; when its order is at least two, every depth has a match in each residue class. This is an equality test, not a bound for irregularity of higher Coleman values.

At 2 take ordinary cusp depth D>=5, x=2^D u. The half-nome depths of x_0 and x_1 are 2D-4 and D-3, respectively (division by 16 matters). In the same notation the determinant is
$$
 D_{\rm Kum}=2z+E(u),
$$
with E=(2D-4) log(1-2^(D-1)u)-8(2D-4) log f(t_1)+8(D-3) log f(t_0).
The two scaled arguments have orders 2D-4 and D-3>=2; hence principal logs converge and are isometric. The first coefficient contributes at least one further factor 2 and the last two contain 8, giving v_2(E)>=D and difference gain D+v_2(u-u'). On each sign class +/- (1+4Z_2), z=-E/2 is a contraction of 4Z_2 into itself. Again there is exactly one match, and off it v_2(D_Kum)=1+v_2(z-z_*). No assertion is made for D<5 or arbitrary potentially good dyadic fibers.

There is also a simple log chart distinction: on Z_p[[x]] with standard vertical and cusp log generators p,x, phi_1(x)/x has constant p and reduction modulo p equal to x^(p-1) up to a unit. It is not a monomial in p,x times a unit. Consequently this is not an ordinary log Frobenius endomorphism of that chart. One must not use a naive common log stratification of the two lifts across the cusp; a relative comparison needs its actual modification or altered chart.

### The actual marked test fiber

For (a,b,c)=(96,119,215), take small coordinates x=96/215 at 2,3; x=215/96 at 5,43; x=119/215 at 7,17. All five odd depths are one; the constant above has valuation one at each (log_p16 has order one and (p-1)d-1=p-2). At 2 ordinary depth is five and u=3/215=5 modulo 8, so z has order two. Thus
$$
 v_p(D_{\rm Kum})=
 \begin{cases}3&p=2,\\1&p=3,5,7,17,43.\end{cases}
$$
In particular all six determinants are nonzero. The companion script computes them independently from the convergent Tate product at finite precision. These are tests of the two *lifted fibers* in the chosen cusp coordinates, not two alternative global presentations of one fiber.

Here is the exact representation consequence, valid for any such nonmatching pair. The two Kummer classes q_i=t_i^2 are linearly independent in H^1(Q_p,Q_p(1)) by the valuation and principal log coordinates. Independence persists after a common finite splitting extension by restriction/corestriction. On the kernel of the cyclotomic character the two restricted homomorphisms are still independent: the kernel of restriction on H^1 is H^1 of the cyclotomic image on Q_p(1), which is zero by the central nonidentity scalar (Sah's identity). Therefore the two unipotent parameters span Q_p^2. An equivariant map from Sym^r of the first Tate representation, twist a, to Sym^s of the second, twist b, with r,s>0, must intertwine the unipotents. Taking their nilpotent logarithms and using independence forces FN_0=N_1F=0. It factors through the source top quotient Q_p(a) and into the target toric bottom Q_p(s+b), so is zero unless a=s+b, and has rank at most one even then. In particular for equal positive weights and equal twists **there is no nonzero ordinary equivariant map**. Conversely if D_Kum=0 the two nonzero Kummer classes are proportional, and after the splitting twist is removed the rank-two extensions are isomorphic after a nonzero rescaling. This is an ordinary generic obstruction on the six specified lifted pairs, not an obstruction to genuinely relative, semilinear or supported comparisons. Together FL3 and FL4 show why good-disc Taylor transport is not a global generic Galois descent procedure.

## FL5. Nonabelian coefficient test even allowing Frobenius representatives

Suppose a finite group G has commuting choices of representatives of every conjugacy class. The subgroup H generated by them is abelian and meets every conjugacy class. If H is proper, the transitive G-set G/H has average fixed-point number one, while the identity fixes more than one; some element fixes none, contradicting the conjugacy-class condition. Thus G=H is abelian. Chebotarev gives the analogous obstruction to identifying a commuting family with arithmetic Frobenius representatives of a nonabelian finite Galois image, even up to inner conjugacy. The same applies to a profinite image through finite quotients. The statement concerns representatives in the image, not independent conjugations in a larger linear group.

On the actual CB72 fiber the mod-four elliptic action has coordinates
$$
 1+2\begin{pmatrix}\chi_{-1}&\chi_\mu\\\chi_\lambda&0\end{pmatrix},
 \qquad \mu=25585,\quad\lambda=1290.
$$
The good primes 19,61 have signatures (1,0,0) and (0,1,0) in that order. Their representatives modulo 4 are diag(3,1) and I+2E_12. Any lifts modulo 8 have commutator I+4E_12, since the commutator at this precision is determined by the two first-order matrices. It acts nontrivially on every positive ordinary symmetric power: the monomial with second-variable exponent one changes by 4 times the all-first-variable monomial. The same conclusion holds for the dual. Thus even the actual quartic pure coefficient fails this commuting-representative test modulo 8. This does not contradict commuting base Lambda operations, which are different data.

## FL6. An independent finite–real entropy Hessian line, with exact cost

Use primitive positive a+b=c and h=log c, and CB38/CB41's actual indexed rational line Q=B/K. In that construction f(e_a)=a,f(e_b)=b,f(e_c)=-c and K=Q(b e_a-a e_b). The independent scalar entropy expression at a place v is G(A,B)=A log_v A+B log_v B-(A+B)log_v(A+B), with local logarithm branches near nonzero arguments (real positive locus at infinity). Its Hessian is the same rational quadratic form at every place:
$$
 d^2G(u,v)=u^2/a+v^2/b-(u+v)^2/c=(bu-av)^2/(abc).
$$
This follows by differentiation, independently of the chosen logarithm constants. On U e_a+V e_b rotate the two tangent coordinates by (u,v)=(V,-U), so the kernel is precisely K and the numerator is f^2. This defines on the same rational quotient line a real norm |f|/sqrt(abc), and a finite norm |f^2/(abc)|_p^(1/2), with no choice depending on a desired inequality. Its integral unit ball at p has f in p^ceil(d_p/2) Z_p, d_p=v_p(abc). Use the actual gauge of this lattice for integral operator comparisons. (Using the unrounded fractional norm instead gives total degree zero by the product formula.)

With R_odd the product of primes whose d_p is odd, the global unit-ball generator in the f-coordinate has square abc R_odd. Hence the log covolume of this independent Hessian line is exactly (1/2)log R_odd>=0. This is an elementary scalar lower bound, not an arithmetic Hodge-index theorem. It is useful because the denominator and the rounding are fixed independently.

Compare by the identity of rational f-coordinates from the weight-four reduced CB41 line M. Its finite exponents are 1_(active) up to errors whose absolute logarithmic sum is O(log(2+h)), and its real norm at f=1 is c^(-1) exp(O(log(2+h))) by CB41. The finite forward cost of the Hessian unit-ball target is therefore
$$
 \sum_p(\lceil d_p/2\rceil-1_{\rm active})_+\log p+O(\log(2+h))
 =\tfrac12\log(abc)+\tfrac12\log R_{\rm odd}-\log R_*+O(\log(2+h)).
$$
Here each main summand is nonnegative, since active implies d_p>=1. The real forward cost is O(log(2+h)), since c/sqrt(abc)<=sqrt(c/(c-1)). On true primitive triples (3*2^N,5,3*2^N+5), N>=5, the dyadic term alone grows like (N/2)log 2; reorder a,b if desired. Thus the natural identity is not uniformly sublinear-cost. Allowing arbitrary rational scalar rescaling of the map, the least possible total forward cost is the positive part of the signed log-covolume difference: choose the rational scalar which makes all finite lattice gauges units, and apply the product formula. That difference is h-log R_*+(1/2)log R_odd+O(log(2+h)). This supplies no cheap map at large positive deficit. It also does not retain the omitted full Galois coefficient kernels or cup obstructions; it is a metric on the rational indexed quotient, not a common derived coefficient object. Positivity of this scalar Hessian cannot be inserted as positivity of the original line without paying the computed cost and proving the required comparison. Compare also E16/RA139's negative result on natural polynomial targets.

## Verification and limits

The companion check_relative_lambda.py uses exact polynomial gcds, integral modular Tate-nome products and log series, finite Gauss–Manin Taylor recursions, binomial inequalities, character signatures and rational quadratic forms. It is a finite calibration, not a computation of a crystalline/prismatic stack. Proof status is restricted to the statements above. The full integral non-strict comparison, both cup constraints, the primitive residual, independent same-object lower bound and abundance remain open.
