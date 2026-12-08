# F0.5c-B5 / S021 — The mirror-coordinate residue barrier and normalized geometric Frobenius

**Track:** F0.5c-B / S021, issue #5, PR #7. Continues [B4](F0-5c-B4-full-connection-transport.md) (initial base 25d2644128e9179baef38a6d924cbbde7a47dcf0). **Status:** an integral nonalgebraic mirror quotient satisfying A-analyticity; a rigorous obstruction to its continuation across the three boundary directions at p≥5 dividing c; the actual geometrically normalized overconvergent rank-two Frobenius in the Legendre system (by a specialization and basis conversion of Asakura–Hagihara's theorem); and an exact correlated Landen transport identity. A scalar with the required net adelic gain remains OPEN. This does not prove GP or abc.

The two questions are different: does exponentiating the logarithmic extension give a common A-analytic scalar, and does that scalar have the relative matrix's enlarged domains? The first answer is yes for our mirror quotient; the second is no at the indicated primes. We also resolve the normalization ambiguity in B27, rather than identify a formally horizontal matrix with geometric Frobenius by assumption.

## B29. The multiplicative extension coordinate is an admissible nonalgebraic germ

Retain the period functions and notation from B24:
$$F(s)=\sum_{n\ge0}\binom{2n}{n}^2(s/16)^n,\qquad
G=F^2,\quad L(s)=\log s+\lambda(s),\quad
L'(s)=\frac{1}{s(1-s)G(s)},$$
$$Q(s)=sJ(s)=s\exp(\lambda(s)),\qquad J(0)=1.$$
Here Q is the mirror coordinate normalized to leading coefficient one, not the Tate elliptic nome. B24 proves $J\in\mathbb Z[1/2][[s]]$ via the Landen recursion. In particular at odd primes J, F and G are analytic units on |s|<1.

For the bounded-degree pair of B18/B23 let a+b=c>2 be primitive positive rational integers, gamma=abc, beta=a²+ab+b², and
$$f(t)=\frac{2\gamma t^3}{(1+at)(1+bt)(1-ct)},\qquad
g(t)=(1-ct)f(t).$$
The single common multiplicative relative coordinate is
$$\boxed{\mathcal U(t)=Q(g(t))/Q(f(t))
=(1-ct)\,J(g(t))/J(f(t)).}$$
It belongs to $\mathbb Z[1/2][[t]]$, has constant term 1 and derivative -c at zero. It has positive convergence radius at every prime and at infinity. For clarity at p=2, positive radius follows not just from dyadic integrality: F has positive radius by its binomial formula, the unit $(1-s)G$ is invertible on a sufficiently small disk, division by n in the antiderivative lambda loses at most a polynomial factor in coefficients, and its exponential converges on a still smaller disk. Thus its graph is A-analytic by the integral-graph criterion of Bost–Chambert-Loir (Proposition 3.8 and the sufficient condition after Theorem 7.9), with the finitely many bad model primes handled by actual analytic convergence.

**Nonalgebraicity.** As real s tends to 1 from below, $F(s)\asymp\log(1/(1-s))$ by the integral comparison of B8. The derivative formula for L therefore shows that L has a finite real limit L_1 at 1, and
$$L_1-L(s)\asymp 1/\log(1/(1-s)).$$
Indeed integrate the derivative, using the elementary antiderivative of $1/[x(\log(1/x))^2]$. It follows that Q tends to a finite nonzero value and its deviation from that value has the same reciprocal-logarithmic asymptotic scale. This is inconsistent with a nonconstant algebraic Puiseux expansion at 1.

At the first positive point t_0 with f(t_0)=1 (as in B18), the value g(t_0)=1-ct_0 is strictly between 0 and 1 and g is regular there. Since f crosses 1 with nonzero derivative, the quotient U has a finite nonzero limit with nonzero reciprocal-logarithmic-size deviation, the analytic variation of its numerator being of smaller order. This excludes algebraicity of U over Q(t). Thus exponentiating the logarithmic extension does produce a legitimate nonalgebraic A-analytic scalar. The question is its actual continuation radius.

## B30. Two residue-field tests

At odd p put m=(p-1)/2 and
$$H_p(s)=\sum_{i=0}^m\binom mi^2s^i.$$
By B10 (or Lucas's theorem applied to the coefficients of F),
$$\overline{G(s)^{-1}}^{\,m}=\overline{H_p(s)}.$$
The polynomial $\bar H_p$ has degree m, all roots simple over the algebraic closure, and is nonzero at 0 and 1. Recall the proof of simplicity: it satisfies the hypergeometric differential equation in characteristic p, so a multiple root of order between 2 and m at a point other than 0,1 gives a nonzero lowest term of the second derivative, a contradiction. At 1, Vandermonde's identity gives $\binom{2m}{m}\not\equiv0$.

For p≥5, m≥2. The function field extension defined by $X^m=\bar H_p(s)$ has degree exactly m over $\overline{\mathbb F}_p(s)$, by the valuation at any simple root (or Eisenstein). In particular no rational function of s has this m-th power. The same holds after a fractional linear change of s.

### Relative derivative test

If |f|<1, $\delta=g/f-1$ is small and nonzero, and f,g vanish at the mark with their leading terms equal, the integral series J gives
$$\frac{\mathcal U-1}{\delta}
=\frac{1}{(1-f)G(f)}+O_p(\delta).$$
This is a norm estimate for functions, not only a formal expansion: on |f|<1 expand $J(f+f\delta)$ by its integral binomial Taylor coefficients and divide by the analytic unit J(f). The terms of second and higher order in delta have norm at most |delta|² before dividing by delta. The first coefficient is $1+fJ'(f)/J(f)=fQ'(f)/Q(f)$, the displayed derivative formula. It follows that on regions where |delta|≤|p|,
$$\left|(1-f)^m\left(\frac{\mathcal U-1}{\delta}\right)^m-H_p(f)\right|_p\le |p|_p.$$
This uses the integral mod-p identity for G, whose series converges on |f|<1.

### Two distinct residue arguments test

Let z denote a rational local coordinate and eta its unit Gauss point; we may work after extension to the completed algebraic closure C_p, whose residue field at eta is $\overline{\mathbb F}_p(\bar z)$. Suppose f,g are rational functions with unit Gauss norm, both small on an incoming annular branch approaching eta, and their reductions f_0,g_0 are nonconstant rational functions. Assume the formal quotient U is meromorphically continuable from that branch to an open neighborhood of eta. Then its logarithmic derivative with respect to z is meromorphic there and on the incoming branch equals
$$D_z=\frac{\mathcal U'}{\mathcal U}
=\frac{g'}{g(1-g)}G(g)^{-1}
-\frac{f'}{f(1-f)}G(f)^{-1}.$$
Primes on f,g here denote z-derivatives. Suppose the rational factors $a_g=g'/[g(1-g)]$, $a_f=f'/[f(1-f)]$ have Gauss norms at most one with nonzero reductions. There is then a necessary residue condition:
$$\bar D_z=a_{g,0}Y-a_{f,0}X,\qquad
X^m=\bar H_p(f_0),\quad Y^m=\bar H_p(g_0),\qquad
\bar D_z\in\overline{\mathbb F}_p(z).$$

Here is a precise justification even when F(f),F(g) do not themselves extend to eta. Form the monic elimination polynomial
$$P(Z)=\prod_{\substack{X^m=H_p(f)\\Y^m=H_p(g)}}(Z-a_gY+a_fX)$$
in the splitting field, equivalently a polynomial obtained by two resultants. Its coefficients are polynomial expressions with integer coefficients in $H_p(f),H_p(g),a_f,a_g$. The identity obtained by substituting $a_gY-a_fX$ belongs to the ideal generated by $X^m-H_p(f)$ and $Y^m-H_p(g)$ in the corresponding polynomial ring; use the monic division or the resultant construction. On the incoming branch the actual X=G(f)^(-1), Y=G(g)^(-1) have norm 1 and satisfy the two polynomial relations to error at most |p|. The coefficient norms have limiting values at most one at eta. Thus by continuity $|P(D_z)|_\eta\le|p|$. A nonzero meromorphic analytic germ at the Gauss point is valued in its completed residue field; poles and zeros of meromorphic functions on a smooth analytic curve occur at classical divisor points. Monicity and the coefficient bound imply $|D_z|_\eta\le1$. Reducing gives the necessary relation (any root of the reduced polynomial is one of its displayed differences). We have not made an unjustified choice of simultaneous analytic branches for X and Y at eta.

If there is a simple zero of $\bar H_p(g_0)$ at a place of the rational residue function field at which the valuation of $\bar H_p(f_0)$ is a multiple of m, then this necessary condition is impossible: in the completed local field over the algebraically closed residue field every m-th root of the latter function lies in the Laurent series field, since m is prime to p and its valuation is divisible by m. Every root of the former has fractional valuation 1/m. Multiplication by a nonzero rational factor changes its valuation by an integer. It cannot be the difference of two elements in the Laurent series field, even when cancellation of leading terms is possible elsewhere. This proves an obstruction for all branches of the elimination polynomial, not just for a selected numerical approximation.

## B31. The three boundary obstructions for the mirror quotient at p|c

**Theorem B31.** Let p≥5 divide c, with k=v_p(c)>0. The common germ U of B29 cannot be meromorphically continued from zero to any connected analytic open domain crossing a boundary Gauss point of the original small-argument tube
$$\Omega^*_p=
\{|t|_p<p^k,\quad |t+1/a|_p>p^{-k},\quad |t+1/b|_p>p^{-k}\}.$$
This tube is exactly the common small-argument domain of B18 at this boundary. In particular the larger relative-matrix tubes of B23 (k≥2) do not support U. Among connected adapted domains supporting this germ at p its maximal capacitary radius in the t-frame is exactly
$$\boxed{\rho_p^{\rm mirror}=p^{k/3}.}$$
The equality means an upper bound for every such domain, attained by the indicated actual small-argument domain. It is not a claim about p=2,3 or other boundary types.

**Proof, the two inner boundary directions.** Use the coordinate $t=-1/a+p^k z$ and let eta be the Gauss point of z. Write c=p^k c_0. At this eta, the rational f has norm one and reduction $f_0=C/z$ for a nonzero residue constant C: precisely one denominator factor, 1+at, is p^k times a linear polynomial in z, and the other factors are units since b≡−a mod p and p is odd. The numerator has valuation k. Also $\delta=-ct$ has valuation k and $\delta/p^k$ is a unit with nonzero constant reduction. On the branch $1<|z|<p^k$ approaching eta, f and g are small and delta has valuation k. The relative derivative test of B30 applies. If a continuation reached eta, the element $(\mathcal U-1)/\delta$ at eta would have norm one and its reduction would be rational in z. Indeed the inequality of B30 persists at eta, and $1-f$ and $H_p(f)$ both have Gauss norm one there. Reducing the inequality would give
$$(1-f_0)^m\overline{(\mathcal U-1)/\delta}^{\,m}=\bar H_p(f_0).$$
This contradicts the simple-root valuation of $\bar H_p(C/z)$, since m≥2. Repeating the argument with $t=-1/b+p^k z$ excludes the other inner boundary point. Notice that at either point the relative matrix of B22 is analytic for k≥2: |delta|=p^-k and |f/(1-f)|=1. Thus the obstruction genuinely distinguishes the exponentiated coordinate from full relative transport.

**Proof, the outer boundary direction.** Now take $t=p^{-k}z$. At the Gauss point the reductions are the fractional linear functions
$$g_0=2\bar c_0 z=:s,\qquad f_0=\frac{s}{1-s/2}.$$
To verify this, use beta≡a² and gamma/p^k≡−a²c_0, multiply the numerator and denominator of f by p^(2k), and reduce. The incoming annulus $p^{-k}<|z|<1$ has |f|=|g|=|z|<1. The rational multipliers $g'/[g(1-g)]$, $f'/[f(1-f)]$ have unit Gauss norms and nonzero reductions (derivatives with respect to z; the reduced maps are fractional linear of nonzero derivative). The second residue test applies.

The zero sets of $H(s)=\bar H_p(s)$ and $H(s/(1-s/2))$ cannot coincide. If every one of the m distinct roots of H were a zero of the latter, then the polynomial
$$K(s)=(1-s/2)^m H(s/(1-s/2))$$
would have all the same roots, hence equal H since both have constant term 1 and degree at most m. But the linear coefficient of H is $m^2\equiv1/4$, whereas that of K is $m^2-m/2\equiv1/2$ modulo p. This is impossible. The polynomial K does not vanish at s=2 (the top coefficient of H is 1), so a root there is also correctly handled by this test. Pick a root of H where $H(s/(1-s/2))$ has no zero. Its valuation there is zero or -m (if f_0 has a pole), both divisible by m. The criterion in B30 now contradicts rationality of the residue logarithmic derivative. Thus no continuation crosses the outer Gauss point either.

Finally the Berkovich projective line is a tree: a connected open subset contains the arc between its points. The small-argument domain, the complement of the three disjoint closed disks, is connected; the intersection with any connected domain containing zero is connected, and analytic continuation agrees there by the identity theorem. Leaving the small-argument domain would therefore cross one of the three excluded boundary points, with the incoming arcs just used. This proves containment in Omega_p^*. Capacity monotonicity and the exact capacity calculation B18 yield the upper bound. On Omega_p^* both J(f),J(g) are analytic units and the quotient formula of B29 extends meromorphically (in fact holomorphically there), so the bound is attained. ∎

This resolves the concrete proposed multiplicative replacement: exponentiation restores A-analyticity globally, but loses the entire improvement from k/3 to k/2 at these primes. Raising U to a fixed nonzero integer power does not automatically repair the outer test: when p does not divide that exponent, its logarithmic derivative just changes by a residue unit. The theorem does not exclude other nonlinear coordinates, multiple-argument cancellation, or different correlated pairs.

## B32. The actual rank-two overconvergent Frobenius: conventions and geometric normalization

We now determine the formerly missing constant b_p in B27. This uses a known geometric Frobenius theorem, not a new proof of overconvergence from formal coefficient integrality.

Use the determinant-one frame of B24:
$$B_0(s)=\begin{pmatrix}F&0\\V&F^{-1}\end{pmatrix},
\quad V=s(1-s)F',\qquad
Y(s)=B_0(s)\begin{pmatrix}1&L(s)\\0&1\end{pmatrix}.$$
Its connection on solution columns is $Y'=A(s)Y$ with
$$A(s)=\begin{pmatrix}0&1/[s(1-s)]\\1/4&0\end{pmatrix}.$$
Fix an odd prime p and use the Iwasawa logarithm log_p, so $\log_p(16)=\log(16^{p-1})/(p-1)$. Write $\tau(s)=s^p$.

The geometric split-at-zero realization can be taken to be the projective smooth completion of $(1-x^2)(1-y^2)=s$. Over the smooth base $s(s-1)\ne0$ this is a genus-one family: set $Y_1=y(1-x^2)$ to obtain $Y_1^2=(1-x^2)(1-s-x^2)$. The map
$$X=1-x^2,\quad W=xY_1,\qquad W^2=X(1-X)(X-s)$$
is a degree-two map of smooth projective genus-one curves, and induces an isomorphism on rational first cohomology. The split Legendre twist on the right has split nodal reduction at s=0. The hypergeometric vector of Asakura–Hagihara's example with n=2,d_1=d_2=2,i_1=i_2=1 is $\omega=dy/[2x(1-y^2)]=-dx/(2Y_1)$, one fourth the pullback of $dX/W$. Thus the cyclic module with parameters (1/2,1/2;1,1) and the geometric realization have the same Frobenius in the cyclic basis (a constant rational scaling is harmless). The Dwork prime operation fixes 1/2 for all odd p.

Let $e_0=\omega$, $e_1=s(1-s)\nabla_{d/ds}\omega$. For the row of de Rham basis vectors $e=(e_0,e_1)$ the connection is $\nabla e=e A^t ds$. If P_p denotes the matrix of the geometric linearized Frobenius $\Phi(\tau^*e)=eP_p$, horizontality gives
$$P_p'=P_p p s^{p-1} A(s^p)^t-A(s)^t P_p.$$
Consequently the matrix in B27's solution convention is $C_p=pP_p^{-t}$, satisfying $C_p'=A C_p-C_p p s^{p-1}A(s^p)$.

**Theorem B32 (normalized Frobenius).** In the split realization the actual normalized solution comparison is
$$\boxed{C_p(s)=Y(s)
\begin{pmatrix}1&-(p-1)\log_p16\\0&p\end{pmatrix}
Y(s^p)^{-1}.}$$
It has determinant p. The logarithms of s cancel. In particular it has the explicit log-free cusp expression
$$\boxed{C_p(s)=B_0(s)
\begin{pmatrix}1&b_p+p\lambda(s)-\lambda(s^p)\\0&p\end{pmatrix}
B_0(s^p)^{-1},\qquad b_p=-(p-1)\log_p16.}$$
The actual cohomological Frobenius is $P_p=p C_p^{-t}$. The standard Legendre equation $W^2=X(X-1)(X-s)$ is the quadratic twist of the split equation by -1: in its corresponding cyclic basis both P_p and C_p have the additional constant scalar $(-1)^{(p-1)/2}$. These conventions distinguish the solution comparison from the de Rham Frobenius and its scalar twist.

**Proof of normalization and overconvergence.** Use Asakura–Hagihara, *Frobenius structure on hypergeometric equations, p-adic polygamma values and p-adic L-values*, arXiv:2307.08940, Theorem 4.9 (overconvergent intertwiner), Theorem 5.4 formula (5.19) and the explicit hypergeometric family following Theorem 5.5 (geometric scalar normalization). These statements were checked in the original PDF, including the example identifying the cyclic vector. All parameters are in the allowed range; the repeated lower parameters are both 1, and the example above is exactly the n=2 instance of their geometric normalization. In their notation the first logarithmic coefficient for our parameters is
$$\Psi_1=2\widetilde\psi_p^{(0)}(1/2)-2\widetilde\psi_p^{(0)}(1).$$
The second term vanishes by their definitions. Their Theorem 2.4 at N=2 gives $\widetilde\psi_p^{(0)}(1/2)=-2p^{-1}\log(2^{p-1})$, and hence
$$\Psi_1=-\frac{p-1}{p}\log_p16.$$
In (5.19) take n=2 and m=1,2. On the log-crystalline fiber, using their D=s∇_{d/ds}, the first formula gives $\Phi(D\omega)=D\omega$, and the second gives $\Phi(\omega)=p\omega-p\Psi_1 D\omega$. Since $e_1=(1-s)D\omega$ has the same residue as D omega at zero, in our ordered cyclic basis this means
$$P_p(0)=\begin{pmatrix}p&0\\-p\Psi_1&1\end{pmatrix}.$$
The upper off-diagonal coefficient of $pP_p(0)^{-t}$ is therefore $p\Psi_1=b_p$. The factor p in the definition of C and the transpose are essential for this sign and normalization.

By the cited theorem and geometric example the Frobenius is the overconvergent one on the smooth base (and has the indicated log-crystalline extension at the cusp). The horizontal system has a unique log-free power series solution with that initial matrix: for each positive degree n the coefficient operator $n-\operatorname{ad}_{N,p}$ is invertible, where $X\mapsto N X-p X N$, $N=E_{12}$, is nilpotent. Equivalently compare in the fundamental solution frame Y. The displayed expression is log-free because $p\log s-\log(s^p)=0$ and has the required initial value, so it equals the actual comparison, not merely an unspecified horizontal solution. Its determinant follows from det Y=1. A quadratic twist by the unramified square root of -1 at an odd p changes Frobenius by the indicated character, as also seen by conjugation through the isomorphism over the unramified quadratic extension. ∎

This gives the actual comparison in the overconvergent connection ring of the smooth base, by the cited theorem. It does NOT give effective estimates for the largest strict neighborhood or integral operator norms away from the cusp. At the cusp its power series coefficients are p-integral: the middle upper entry belongs to $p\mathbb Z_p[[s]]$, since
$$p\lambda(s)-\lambda(s^p)=\log(J(s)^p/J(s^p))$$
and J has integral coefficients at odd p. The argument uses the ordinary p-adic logarithm on $1+p\mathbb Z_p[[s]]$; b_p is also divisible by p. This verifies consistency with B27, now with the geometric residue term included.

For the lift $\tau(s)=\eta s^p$, $\eta\in1+p\mathbb Z_p$, Theorem 4.15 and (5.19) give the same K_p in the expression $Y(s)K_p Y(\eta s^p)^{-1}$, with cusp upper entry $b_p-\log\eta$. The log-free expansion uses $\log(\eta s^p)=\log\eta+p\log s$. This is an exact change-of-lift formula in this normalization.

## B33. Genuine correlated period transport: the Landen isogeny

We now exploit an actual correlation, rather than pair independent matrices as in the failed cube construction B27. Put
$$f_L(z)=4z/(1+z)^2,\qquad f_R(z)=z^2.$$
The classical Landen identity (DLMF 19.8.12) says $F(f_L)=(1+z)F(f_R)$. Differentiating using the formula for L' and comparing leading logarithms at the cusp gives
$$L(f_L)=\tfrac12 L(f_R)+\log4.$$
Over Q in multiplicative form this is the exact relation $Q(f_L)^2=16Q(f_R)$ already used in B24. In logarithmic p-adic formulas log4 denotes the Iwasawa value (the rational factor 4 itself is retained in the multiplicative identity).

Differentiate the Landen relation to get the full determinant-one solution frame identity
$$\boxed{Y(f_L(z))=H(z)Y(f_R(z))K_L,}$$
where
$$H(z)=\begin{pmatrix}1+z&0\\z(1-z)/(1+z)&2/(1+z)\end{pmatrix},\qquad
K_L=\begin{pmatrix}1&\log_p4\\0&1/2\end{pmatrix}.$$
Indeed $f_L(1-f_L)/f_L'=z(1-z)/(1+z)$ and $f_R(1-f_R)/f_R'=z(1-z^2)/2$. Applying these derivative multipliers to the first and logarithmic companion solutions gives the two columns. The product of determinants is one. H is the rational change of de Rham solution gauge induced by the two-isogeny correlation, with the normalized constant matrix K_L from its effect on the two cusp solutions.

An independent normalization check now appears: with $K_p=\begin{pmatrix}1&b\\0&p\end{pmatrix}$ one has
$$K_L K_p=K_p K_L\quad\Longleftrightarrow\quad
b=-2(p-1)\log_p4=-(p-1)\log_p16.$$
This is exactly B32's geometric b_p. The formerly used uncorrected b=0 matrix does not generally commute with the actual correlated period transformation. Equivalently put $\widetilde L=L-\log_p16$, or replace the multiplicative coordinate Q by Q/16. Then the Landen identity becomes homogeneous, $\widetilde L(f_L)=\tfrac12\widetilde L(f_R)$, and the normalized geometric K_p is diagonal in this shifted cusp frame.

For the base Frobenius lift $z\mapsto z^p$ the left pulled-back comparison is
$$\mathcal C_{p,L}(z)=Y(f_L(z))K_pY(f_L(z^p))^{-1}.$$
It obeys the actual exact correlation
$$\boxed{\mathcal C_{p,L}(z)=H(z)\, C_p(z^2)\, H(z^p)^{-1}.}$$
This follows by the two correlated frame identities and the proved commutation. On the right $f_R(z^p)=f_R(z)^p$, so this is the geometrically normalized overconvergent comparison of B32 pulled back along the square map, up to rational gauges. On the left the lift is $f_L(z^p)$, **not** $f_L(z)^p$; the two are congruent modulo p, but using the wrong lift would omit the Taylor comparison. The displayed identity is the pullback using the actual base lift, and by geometric Frobenius naturality along the degree-two isogeny it is the corresponding geometric transport. One can also check it as a log-free cusp identity of horizontal matrices and then continue on the smooth base with the rational gauges. It is overconvergent on that base (with the finitely many omitted rational singularities of H and the two pullbacks removed) from the right-hand expression and B32. No numerical overconvergence width is asserted.

This gives a concrete genuine functional correlation of Frobenius frames. However the simplest correlated scalar with its log weight canceled is
$$Q(f_L)^2/(16Q(f_R))=1.$$
More generally, on any common cover where finitely many such Landen identities can be iterated, the normalized mirror coordinates are powers or roots of the same coordinate, and every multiplicative monomial whose total cusp weight is zero is constant. To verify the last assertion, write the homogeneous logarithm relations successively on the cusp, or raise all coordinates to a common power of two; then the zero-weight monomial has a constant power, and a germ with nonzero constant term and constant power is constant in characteristic zero. In the full frames the normalized comparison between each two such correlated arguments is a rational gauge once their constant cusp-weight matrices are included, by the displayed H identity. Thus exact isogeny compatibility does provide a coherent matrix correlation, but it does not by itself produce a nonalgebraic scalar with new capacity gain. This is a restriction on iterated Landen monomials and these correlated transports, not a general impossibility theorem for nonlinear modular or arithmetic-dependent period constructions.

## B34. Refined independent S021 programme

1. Retain the proven A-analytic mirror coordinate of B29 and the sharp three-boundary obstruction B31. In the tested nonisogenous pair the mirror quotient cannot inherit the rank-two continuation gain, even though its coefficients are globally integral away from 2. Do not infer enlarged scalar tubes from integrality or from the existence of a full relative matrix.
2. Use the actual geometric Frobenius matrix of B32 and its Landen naturality in B33, including the correct scalar twist, residue constant, and change of lift. The formal uncorrected b=0 matrix is not the geometric one in the original frame. Investigate different modular correspondences or genuinely multiple correlated period arguments beyond a single chain of Landen powers. A zero-weight product that becomes rational/constant is not a candidate nonalgebraic leaf.
3. For any proposed new common scalar, test its first nontrivial residue at bad-prime Gauss points, not just its reduction modulo p. The relative derivative test detects an obstruction after division by the small argument difference; the two-argument test detects distinct Hasse branch divisors even where the original scalar appears to cancel. A new successful construction must avoid these fractional residue valuations while remaining nonalgebraic and A-analytic. Quantify the actual adapted open continuation domains and all Archimedean losses.
4. The desired net lower bound $(1-\epsilon)h-r-O_\epsilon(1)$ remains unproved. No GP or abc claim is made.

## Verification and references

Run [check_mirror_frobenius.py](../computations/check_mirror_frobenius.py). Actual execution in Python 3.13.5: exact Landen period, rational gauge and mirror identities through degrees below 29; 18 congruence checks of the p-adic digamma residue and isogeny-commuting normalization for p=3,5,7,11,13,17 and precision p^1,p^2,p^3; 88 integral determinant-coefficient checks of the full Frobenius cusp matrix for p=3,5,7,11; 23 distinct-Hasse-polynomial checks for primes 5≤p≤97. All passed. These checks complement the written algebraic proofs, not a numerical evaluation of the rigid Frobenius on arbitrary fibers or a proof of a quantitative overconvergence radius.

Essential reference for the geometric Frobenius: M. Asakura and K. Hagihara, *Frobenius structure on hypergeometric equations, p-adic polygamma values and p-adic L-values*, arXiv:2307.08940 (https://arxiv.org/pdf/2307.08940), Theorem 2.4 (printed p.4), Theorem 4.9 (p.21), Theorem 4.15 (p.25), Theorem 5.4 including equation (5.19) (p.32), and the explicit hypergeometric-scheme example (pp.34–35). The PDF statements and basis conventions were checked, including the formula for the geometric differential. The new calculation specializes those known results; no priority claim for the normalized geometric Frobenius or Landen transformation. The capacity and graph-size conventions are those of Bost–Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, arXiv:math/0702593v3, as in B1–B4. No independent review or Lean verification yet.
