# RA90–92. Specialization of the arithmetic disc and descent of the elliptic mark

These results use the actual E13 chart with $q_0=t^2$, $q_1=t^2u^2$, and the root elliptic curve $E_0$. The elliptic marking relevant to the mixed coefficient is $P=[u^2]=[q_1/q_0]$ in $E_0=\mathbb C^*/q_0^{\mathbb Z}$. The identities in this note apply to the stated families. They do not identify a rational-triple specialization of the two-leg mark.

## RA90. Exact algebraic fibers of the one-variable arithmetic disc

Write $A=\mathbb Z[[t]]\cap\mathcal O(\mathbb D)$, with $\mathbb D$ the complex open unit disc. Let $f\in\mathbb Z[t]$ be primitive and irreducible of positive degree and have $a=f(0)\ne0$. Let $K=\mathbb Q(\alpha)$ with $f(\alpha)=0$. With each complex place counted once, there is a canonical evaluation isomorphism

$$
 (A[1/t]\otimes\mathbb Q)/(f)\ \simeq\ \prod_{v:\,|\alpha|_v<1}K_v. \tag{90.1}
$$

The empty product is the zero ring. This statement concerns the one-variable subring. In the full two-variable ring it determines which field an algebraic $t$-fiber must contain, without asserting a product description for every remaining variable.

**Proof.** Put $B=\mathbb Z[[t]]$, $C=\mathcal O(\mathbb D)_{\mathbb R}$ (real Taylor coefficients) and $D=\mathbb R[[t]]$. There is an exact sequence of additive $A$-modules

$$0\longrightarrow A\longrightarrow B\oplus C\xrightarrow{(b,c)\mapsto b-c}D\longrightarrow0.$$

Round each real coefficient of a formal series to the nearest integer. The coefficient errors are bounded by $1/2$, so their series converges throughout the open disc. Multiplication by $f$ is bijective on $D$. The kernel-cokernel sequence therefore identifies $A/(f)$ with $B/(f)\times C/(f)$, by the natural ring map. On $C$ the answer is the product of the real or complex values at the roots in the open disc. This follows by real polynomial interpolation on the conjugation-stable finite set, and analytic division when all such values vanish. Roots on the unit circle impose no condition.

For $B$, the truncation $\mathbb Z[t]/(t^n,f)$ is the cokernel of an integral triangular $n$ by $n$ matrix of determinant $a^n$. Its finite abelian group has order $|a|^n$ and splits naturally into its primary parts. Their inverse limits give

$$ B/(f)=\prod_{p\mid a}\mathbb Z_p[[t]]/(f). $$

Indeed $B$ and $\mathbb Z_p[[t]]$ are noetherian and $t$-adically complete, so their finite quotients by the principal ideal $(f)$ are $t$-adically complete and separated; here “finite” means finitely generated modules over the respective rings. At each finite stage tensoring the cokernel matrix with $\mathbb Z_p$ gives precisely its $p$-primary part. Since $f$ is primitive, its first $p$-adic unit coefficient has some index $d_p$. Weierstrass preparation and division identify the $p$-adic factor with $\mathbb Z_p[t]/(W_p)$ for a distinguished monic polynomial of degree $d_p$. Its roots are exactly those roots of $f$ of $p$-adic absolute value less than one, with their multiplicities. Indeed the remaining power-series factor is a unit with unit constant term on that disc, and the distinguished polynomial divides the original polynomial by monic division. Separability and factorization over $\mathbb Q_p$ give the claimed $K_v$ after rationalization. At every place in the product $\alpha$ is nonzero, so inverting $t$ preserves all of them. This proves (90.1).

**Consequence for E13.** The node set includes $m=0$, so $|t|<1$ throughout its complex domain and $A[1/t]\otimes\mathbb Q$ embeds in $R_{\rm conv}$. In any homomorphism to a field of characteristic zero where $t$ becomes algebraic, this subring specializes through the finite product (90.1). A unital map from a finite product to a field selects one factor and embeds it. Each nonzero completion in (90.1) is uncountable. There is therefore no abstract map from $R_{\rm conv}$ to a number field or to $\overline{\mathbb Q}$. This resolves the noncontinuous case left open in RA85. It rules out descent by a point of the entire series ring. For individual coefficients a smaller finite-type model remains possible. For orientation, $t=2$ leaves $\mathbb Q_2$, $t=1/2$ leaves $\mathbb R$, $t=2/3$ leaves both, and roots of unity leave the zero ring.

**Every residue field is large, even at transcendental parameters.** Any characteristic-zero field receiving a unital map from $A[1/t]\otimes\mathbb Q$ has cardinality at least continuum. If its restriction to $A$ is injective, use the continuum many binary coefficient series. Otherwise remove the initial power of $t$ from a nonzero kernel element to obtain $g\in A$ with $g(0)\ne0$ in the kernel. The additive argument gives $A/(g)=B/(g)\times C/(g)$ for this arbitrary series too. For the formal factor the same truncation determinant $g(0)^n$ gives a finite product over $p\mid g(0)$ of $\mathbb Z_p[[t]]/(g)$. These statements require no polynomial preparation for $g$. Any surviving archimedean factor contains the real constants, and a surviving $p$-adic factor after rationalization contains $\mathbb Q_p$ via its unital scalar map. The target field selects one factor of the finite product. This proves the cardinal bound, and consequently no nonempty finite-type scheme over $\mathbb Q$ maps to $\operatorname{Spec}R_{\rm conv}$: the residue field of each point of such a scheme is countable. The same holds for $R_{\rm form}$ by restriction. These obstructions are in the direction of specializing the entire base. A particular diagram can have a smaller field of definition.

The arithmetic-disc ring is standard in work of Harbater and Fehm–Paran. Formula (90.1) is used here with the elementary gluing proof above, with no priority claim. For the finite-place preparation theorem see Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Theorem 7.3.

## RA91. Two obstructions over a pair of Legendre parameters

Let $U=\mathbb P^1_{\mathbb C}\setminus\{0,1,\infty\}$, let $E_x$ be its Legendre family, and use the analytic cusp branch $q(y)=(y/16)^2(1+O(y))$ at $y=0$. Fix $x=x_0$ close to its cusp with $0<|q(x_0)|<1$. Then

$$y\longmapsto P(y)=[q(y)/q(x_0)]=[q(y)]\in E_{x_0}$$

has the entire elliptic curve as its cluster set at $0$. For any $z\in\mathbb C^*$, choose $y_n\to0$ solving $q(y_n)=q(x_0)^n z$. Such solutions exist by the local square-root coordinate, which has nonzero derivative. Every $P(y_n)$ equals $[z]$. The same conclusion holds after multiplication by any nonzero integer, after an isogeny, or after a nonconstant algebraic map from the elliptic curve to a projective curve.

In particular the graph is Zariski dense in $U_y\times E_{x_0}$. Otherwise its closure in $\mathbb P^1\times E_{x_0}$ would be a curve with a horizontal irreducible component containing the analytic graph. Such a component has a finite fiber over zero, contradicting the cluster set. An identity on any smaller open subannulus propagates there by analytic continuation of this specific marking. Varying $x_0$ on a cusp open shows the marked graph is Zariski dense in the three-dimensional pullback of the universal elliptic curve to $U_x\times U_y$. There is no generically finite algebraic multisection of the pair realizing this marking, even with interior branching. For each fixed root this argument is independent of the many-node Ax–Schanuel obstruction RA77.

**Horizontal coefficient obstruction.** Write $V=R_1 E_{x,*}\mathbb Q$ for the homology local system of the first factor, pulled back to $U_x\times U_y$. On any connected finite étale cover of that product, every rational extension of the constant local system by $V$ comes from the first factor after a further finite étale product cover. To see this, any finite-index subgroup of a direct product contains a product $G_x'\times G_y'$ of finite-index subgroups (intersect its normal core with the two factors). The monodromy of $G_x'$ has no fixed vector in $V$: powers of the two Legendre cusp unipotents have distinct invariant lines. For a crossed homomorphism $c$ on the product, compare $c(gh)$ and $c(hg)$ for $g$ in the first factor and $h$ in the second. Since $h$ acts trivially on $V$, $c(h)$ is fixed by all $g$, hence zero. Coboundaries also vanish on this factor. This proves the assertion. A finite-order top character can first be trivialized by a finite étale cover.

On the actual two-leg cusp, a loop of $y$ about zero with $x$ fixed changes the logarithm of $q(y)$ by two lattice units. The Kummer extension $[\mathbb Z\to E_{x_0}]$ for $P(y)$ has monodromy $e_r\mapsto e_r+2a$ in the normalized period basis, with $a$ the real period generator. It stays nonzero on every finite power of the loop. Thus even the rank-three coefficient with its marked extension cannot descend horizontally over a finite étale cover of the independent parameter pair in this sense. This statement requires the annular loop. A simply connected germ of a bare local system cannot detect it. The graph obstruction applies to the actual analytic mark even on germs. Neither result rules out descent over a moduli space with a free independently supplied elliptic point, or a correspondence in a different cohomological degree.

## RA92. Ramification, an attaining quadratic mark, and its exact height

Let $B\to\mathbb P^1_\lambda$ be any finite map of smooth connected projective complex curves of degree $d$. For the Legendre curve $E_\lambda:Y^2=X(X-1)(X-\lambda)$ set

$$b=\sum_{P:\lambda(P)\notin\{0,1,\infty\}}(e_P-1).$$

For its relatively minimal elliptic surface $S/B$ one has the exact defect formula

$$\operatorname{rank}E_\lambda(\mathbb C(B))=b-(h^{1,1}(S)-\rho(S)). \tag{92.1}$$

In particular each independent generic elliptic marking needs one unit of interior ramification in this one-parameter construction. The zero-rank case for covers unramified off the cusps is Shioda's theorem for elliptic modular surfaces. We give the ramification calculation to apply that result and its bound to the relative marking.

**Proof.** Write $N$ for the number of points above the three cusps and $s$ for the number above infinity of odd ramification index. The starting fibers are $I_2,I_2,I_2^*$. Above a cusp of index $e$ the fiber is $I_{2e}$ except for the $s$ fibers $I_{2e}^*$ at infinity. This is the characteristic-zero multiplicative and potentially multiplicative base-change table. The Euler numbers are $2e$ and $2e+6$, and the component-root ranks are $2e-1$ and $2e+4$, respectively. Hence $12\chi(\mathcal O_S)=6d+6s$ and the trivial lattice has rank $2+6d-N+5s$. Since $j$ is nonconstant, $q(S)=g(B)$ and $h^{1,1}(S)=10\chi(\mathcal O_S)+2g(B)$. Subtract the trivial rank and apply Riemann–Hurwitz, $2g(B)-2=d-N+b$. Shioda–Tate proves (92.1).

**Sharpness at the minimum.** Fix rational $c_0\notin\{0,1\}$, put $C=c_0(c_0-1)$, and use the double cover $s^2=C(c_0-\lambda)$. It branches at the smooth parameter $c_0$ and at infinity, so $b=1$. The section $P=(c_0,s)$ specializes at $s=0$ to nonzero 2-torsion in a good fiber. If $P$ were torsion, finite étaleness of torsion over a characteristic-zero good neighborhood would force its generic order to be two. Its generic $Y$-coordinate disproves that. Thus the geometric Mordell–Weil rank is exactly one, also attained over $\mathbb Q(s)$. The deck involution sends $P$ to $-P$. As a rational 1-motive the construction descends with the sign lattice in its source over the unramified locus. Replacing it by a constant generator through a field trace gives zero.

**Arithmetic size.** Normalize the Néron–Tate height for the divisor of the origin, so the naive height is $\tfrac12 h(X)$. At every smooth arithmetic fiber, with an absolute logarithmic Weil height and either choice of $s$,

$$\widehat h_{E_\lambda}(P_\lambda)=\tfrac14 h(\lambda)+O_{c_0}(1). \tag{92.2}$$

Here are the factors of two. Over $\mathbb C(s)$ the singular fibers are four $I_2$'s and one $I_4$, hence $\chi=1$. Set $Q=2P$. The duplication law gives

$$X(Q)=\frac{(c_0^2-\lambda)^2}{4C(c_0-\lambda)}=\frac{(s^2+C^2)^2}{4C^2s^2}.$$

At each finite bad fiber $P$ meets the smooth identity component because $c_0$ is neither colliding coordinate. The same holds for $Q$. At infinity take the minimal coordinates $X'=X/s^2$, $Y'=Y/s^3$. Their cubic reduces to $Y'^2=X'^2(X'+1/C)$, and $X'(Q)\to1/(4C^2)\ne0$. Thus $Q$ is in the identity component there also. Its only intersection with the zero section occurs at the good fiber $s=0$, with multiplicity one from the double pole of $X(Q)$. Shioda's self-pairing is $2\chi+2(Q\cdot O)=4$; equivalently the canonical height for $(O)$ is $\widehat h(Q)=2$ and $\widehat h(P)=1/2$ on the $s$-line. One can verify the normalization without a convention on pairings: $nQ$ meets the identity components everywhere, so its function-field naive height $\tfrac12\deg X(nQ)$ differs from $(nQ\cdot O)$ by a bounded contribution from the fixed nonminimal affine coordinates at infinity. Shioda's self-pairing for $nQ$ equals $4n^2=2+2(nQ\cdot O)$. Dividing by $n^2$ gives the same canonical height. Tate's variation theorem on $\mathbb P^1_s$ gives $\widehat h(P_s)=\tfrac12 h(s)+O(1)$. The degree-two map to $\lambda$ gives $h(\lambda)=2h(s)+O(1)$, proving (92.2).

For a primitive positive triple $\lambda=a/c$, $h(\lambda)=\log c$ exactly. The quadratic mark is therefore nontorsion on all such fibers of sufficiently large height, including the exceptional logistic families. Its canonical height grows linearly even on those families. It is an independently defined arithmetic coefficient test, and it has a different mark from RA91. A construction that charges this entire height as a positive loss fails an $\varepsilon h$ budget for $\varepsilon<1/4$. There is no implication that every operator norm charges this height. For $c_0=2$ the marking field is $\mathbb Q(\sqrt{2c(2c-a)})$. If $c$ is an odd prime then its discriminant is divisible by $c$, since the displayed radicand has valuation one there. This is an example of a possible ramification cost, not a mandatory fee on every comparison.

### The primitive section and its integral deck transformation

The section $P=(c_0,s)$ is twice a primitive geometric section. All heights below use the divisor $(O)$ as in (92.2). Write $C=c_0(c_0-1)$ and choose

\[
 r_1=\sqrt{c_0},\qquad r_2=\sqrt{c_0-1},\qquad r_3=-s/(r_1r_2),\qquad b_2=r_1r_2+r_1r_3+r_2r_3.
\]

Their squares are the three differences $c_0-0,c_0-1,c_0-\lambda$, and their product is $-s$. The halving criterion and formula for a cubic with three rational roots give

\[
 G=(c_0+b_2,-s-(r_1+r_2+r_3)b_2),\qquad [2]G=P.
\]

Thus $G$ is defined after the fixed extension of constants $\mathbb Q(\sqrt{c_0},\sqrt{c_0-1})$. For $c_0=25/9$, use $r_1=5/3,r_2=4/3$ to obtain $x(G)=5-27s/20$ already over $\mathbb Q(s)$. The quadratic law for the canonical height and (92.2) give $\widehat h(G_s)=h(\lambda)/16+O_{c_0}(1)$ at smooth arithmetic fibers. The square-root criterion and its coordinate formula are given in [Bekker–Zarhin, *The divisibility by 2 of rational points on elliptic curves*, §2](https://arxiv.org/pdf/1702.02255).

The relatively minimal surface on the $s$-line is rational: the base has genus zero, there is a section, and $\chi(\mathcal O_S)=1$. Its Néron–Severi lattice is unimodular. The trivial lattice has absolute determinant $2^4\cdot4=64$ from the four $A_1$ fibers and one $A_3$ fiber; the sublattice generated by the section and fiber has determinant $-1$. The preceding calculation gives Shioda self-pairing $1$ for $P$ and hence $1/4$ for $G$. In rank one the discriminant formula gives the primitive generator self-pairing as $|E(\mathbb C(s))_{\mathrm{tors}}|^2/64$. All four Legendre 2-torsion sections occur, so this is at least $1/4$. The pairing of $G$ is an integer square times the primitive pairing. Equality follows, and therefore

\[
 E(\mathbb C(s))=\mathbb ZG\oplus E[2],\qquad E[2]\simeq(\mathbb Z/2)^2.
\]

This also describes $E(\overline{\mathbb Q}(s))$ since these generators are defined over algebraic constants. The lattice inputs are [Schütt–Shioda, *Elliptic surfaces*, §§8.8 and 11.10, equation (22)](https://arxiv.org/pdf/0907.0298). In particular $1/16$ is the least positive coefficient of $h(\lambda)$ among sections over this fixed geometric cover. For a section $mG+T$ the coefficient is $m^2/16$ by quadraticity.

Over $\mathbb Q(s)$ the exact group is $\mathbb ZG\oplus E[2]$ if both $c_0,c_0-1$ are rational squares, and $\mathbb ZP\oplus E[2]$ otherwise. Indeed a half of $P$ is rational precisely when all three differences are squares in $\mathbb Q(s)$. The first two constants must already be rational squares, and when they are, the third is $(s/(r_1r_2))^2$. If an odd multiple of $G$ plus torsion is rational, subtract an integer multiple of $P=2G$ and the rational torsion section to obtain a rational half. Thus, for example, the least positive slope over $\mathbb Q(s)$ at $c_0=2$ is $1/4$.

For the deck involution $\tau(s)=-s$ fixing the constants of definition of $G$, the precise defect is

\[
 G+\tau G=(\lambda,0).
\]

In fact twice the left hand side is $P+\tau P=0$. The good ramification point $s=0$ is fixed, so at that fiber the value is $2G(0)=P(0)=(c_0,0)$. Of the four distinct 2-torsion sections there, exactly $(\lambda,0)$ takes this value. This identifies the global torsion section. Replacing $G$ by another half adds a deck-invariant 2-torsion section and has no effect on the formula. Thus the image of the section trace $1+\tau$ over this geometric cover is exactly $\langle(\lambda,0)\rangle$, and its kernel is $\mathbb ZP\oplus E[2]$. Even over algebraic constants the least positive slope for a section satisfying the integral sign relation $\tau H=-H$ is $1/4$. The primitive slope $1/16$ comes with the displayed nonzero 2-torsion defect. These bounds concern the quadratic auxiliary cover and its section heights.


Sources for (92.1)–(92.2): [Schütt–Shioda, *Elliptic surfaces*, §§5, 6, 11](https://arxiv.org/abs/0907.0298); [Corvaja–Zannier, *Unramified sections of the Legendre scheme and modular forms*, §6](https://doi.org/10.1016/j.geomphys.2021.104266) for the modular rank-zero precedent; [Silverman, *Canonical Heights on Abelian Varieties*, §9, variation theorem](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf). The only claimed application here is to the indicated marked relative coefficient and its arithmetic size.
