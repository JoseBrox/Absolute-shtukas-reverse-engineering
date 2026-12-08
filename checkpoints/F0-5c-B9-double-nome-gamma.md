# F0.5c-B9 — Two-nome elliptic-gamma extension and an arbitrarily small neutral-budget deficit

**Track:** F0.5c-B / S021. Continues [B8](F0-5c-B8-polylog-tate-extension.md), base b1df545c5f83a07f5816a9e1b63ca0aec3ccaa21. **Status:** an explicit genuinely two-nome integral nonalgebraic scalar, commuting multiplicative-extension and power-distribution identities, actual adapted open tubes, and sharp bad-prime capacity suprema with a proved outer natural boundary. The constructed total degree can approach zero from below, but does NOT prove the desired positive lower estimate on a hypothetical exceptional abc family. The original C branch remains independent.

This extends the infinite integral-product mechanism of B8 instead of repeating finite mirror-coordinate exponentiation, arbitrary rational matrix extraction, or higher-order polylogarithm depletion.

## B56. Two independent rational coordinate arguments and a common integral scalar

For complex or complete nonarchimedean values with |q|,|r|<1 and X nonzero, define the classical elliptic gamma product
$$\Gamma(q,r,X)=\prod_{i,j\ge0}\frac{1-q^{i+1}r^{j+1}/X}{1-q^i r^j X}.$$
Remove the single factor 1-X in the denominator:
$$G(q,r,X)=(1-X)\Gamma(q,r,X).$$
The latter has a formal expansion in the ideal (q,r) for any formal unit X, by the remaining denominator factors all having positive (q,r)-order. The numerator and remaining denominator products converge uniformly on compact complex subsets or rigid affinoids with |q|,|r| bounded strictly below one and X,X^(-1) bounded. The quotient is meromorphic; zero and pole divisors are allowed. The tails of both products are nonvanishing locally because their factors tend to one. The two-variable index causes no convergence problem: at a fixed positive degree only finitely many i,j can contribute, and analytically the complex double sum of the factor deviations converges geometrically; the nonarchimedean criterion follows from their uniform decay outside finite sets.

Define the normalized three-argument quotient
$$\mathcal G(q,r,X,Y)=\frac{G(q,r,X)G(q,r,Y)}{G(q,r,XY)}.$$
With P,Theta as in B51, reindexing one of the two infinite products gives
$$\Gamma(q,r,qX)=\Theta(r,X)\Gamma(q,r,X),\qquad
\Gamma(q,r,rX)=\Theta(q,X)\Gamma(q,r,X).$$
The two shifts commute: either order yields −X^(-1)Theta(q,X)Theta(r,X) times Gamma. These meromorphic identities follow directly from the products, so no p-adic modular-transformation theorem is being assumed. They supply actual coupled multiplicative extension factors. For G the first shift factor is (1-qX)P(r,X), and the second is its q,r-interchange. For each integer d>=1, multiplying over the d-th roots of unity gives
$$\prod_{\zeta^d=1}G(q,r,\zeta X)=G(q^d,r^d,X^d),$$
and therefore
$$\prod_{\zeta^d=\xi^d=1}\mathcal G(q,r,\zeta X,\xi Y)=\mathcal G(q^d,r^d,X^d,Y^d)^d.$$
The product identities extend to formal integral series. In particular for d=p the integral coordinate power operation reduces to absolute Frobenius modulo p. This is a genuine multiplicative difference-object identity, not an asserted new differential Gauss–Manin comparison or an identification with a polylogarithm motive.

For a positive primitive triple a+b=c>2 put gamma=abc. For any positive integer m take
$$q(t)=\gamma t^3,\quad r(t)=\gamma^m t^{3m+1}=q(t)^m t,\quad X(t)=1-ct,\quad Y(t)=1-at.$$
Our single common germ is
$$\boxed{K_m(t)=\mathcal G(q(t),r(t),X(t),Y(t))\in\mathbb Z[[t]],\quad K_m(0)=1.}$$
This has integral coefficients by the formal product and its inverses; every factor of the normalized products has constant term one, and only finitely many contribute to a given degree. It is analytic near zero everywhere by the convergence argument. The formal graph over the standard smooth integral model is integral, hence A-analytic by Bost–Chambert-Loir Proposition 3.8. The two rational arguments q,r have no common proper rational right factor: r/q^m=t generates Q(t). This distinguishes the test from a single common rational nome, though r and q of course satisfy an algebraic relation as functions on a one-dimensional base. The functional distribution identities are exact for the common parameter products; no claim that they preserve the specialized additive tuple is made.

## B57. Actual meromorphic open continuation and exact capacity of the tubes

At p|abc let k=v_p(abc)>0 and set
$$\lambda=\frac{mk}{3m+1}.$$
Then the simultaneous small-nome region is exactly |t|_p<p^lambda: there both |q|,|r|<1, with r imposing the stricter bound. Since lambda<k, the roots of X or Y with coefficient divisible by p lie outside. All remaining roots have norm one. At p|a or p|c there is precisely one unit root alpha (1/c or 1/a respectively); at p|b the two unit roots alpha=1/c,beta=1/a have mutual distance p^(-k).

For integer hole depth L>k take
$$\Omega_{p,L}=\{|t|_p<p^\lambda,\ |t-\alpha|_p>p^{-L}
\text{ for every unit root }\alpha\}.$$
These are actual adapted open tubes supporting the same meromorphic K_m, since all the rational arguments used in the convergent products are finite and nonzero there, except that q,r vanish harmlessly at the mark. The complementary closed disks are disjoint, and the domain is connected. The radius exponents in the tangent frame d/dt are exactly
$$\boxed{\log_p \rho_{p,L}=
\begin{cases}
(1/\lambda+1/L)^{-1},&p\mid ac,\\
(1/\lambda+2/(L+k))^{-1},&p\mid b.
\end{cases}}$$
To verify this choose a positive integer C making M_0=C/lambda and M_1=C/L (one hole) or C/(L+k) (two holes) positive integers. If d is the number of holes, the rational function
$$p^{-C}\frac{\prod_\alpha(t-\alpha)^{M_1}}{t^{M_0+dM_1}}$$
has sole pole at zero of order M_0+dM_1; its leading polar coefficient has absolute value p^C. Its strict norm superlevel set >1 is precisely the tube: on |t|>1 compare the powers of |t|, on the unit disk use the unit roots, and at the two-root cluster use L>k. In the latter case the sum of the two root-distance valuations is at least L+k exactly in the two excluded closed disks. Bost–Chambert-Loir Example 5.12 therefore gives the stated capacity. This argument works at p=2 without a distinct-residue assumption.

At every good prime use the full open unit disk: both nomes are small and X,Y are units. At infinity use the complex disk |t|<gamma^(-1/3) with the zeros of X,Y in it deleted. The q bound implies the r bound there since gamma>1 and r=q^m t. The product is meromorphic on that punctured disk; it is conjugation invariant, connected and has nonpolar complement. Removing finitely many points is polar and does not change the disk's Green function or its capacitary radius at zero (Bost–Chambert-Loir §5.A). The exact infinite radius is gamma^(-1/3). Thus these are actual adapted adelic tubes with the standard model disk at almost all primes.

## B58. Genuine accumulating poles and exact bad-prime capacity suprema

This is stronger than just an upper bound for the convergence region of one product description. At each bad prime p choose B=c if p divides a or b, and B=a if p divides c; B is a p-adic unit. Let X_0=1-Bt be the corresponding one of X,Y and Y_0 the other. Choose positive integers n divisible by m (so gcd(n+1,m)=1). Consider the roots of
$$\gamma^{mn}t^{(3m+1)n}(1-Bt)=1.$$
The Newton polygon is a single lower segment from (0,0) to ((3m+1)n+1,mnk), the middle coefficient lying strictly above it. Hence every root has the absolute value p^s, where
$$s=\frac{mnk}{(3m+1)n+1},\quad 0<s<\lambda,\quad s\longrightarrow\lambda.$$
These points lie in the outer annulus of every tube in B57. There r^n X_0=1 and |X_0|=|t|>1; the normalized G(q,r,X_0) has an actual denominator pole. Its numerator has no zeros there because all numerator arguments are strictly small. The other argument Y_0 has norm one when p|ac, and norm |t| when p|b. Its gamma numerator and that of the XY factor likewise have no zeros. We check that the denominator G(q,r,XY) does not cancel the pole.

Write D=(3m+1)n+1. The two nome valuations at these points (with v_p(p)=1) are
$$v_p(q)=k(n+1)/D,\qquad v_p(r)=mk/D.$$
A possible gamma denominator zero at XY must have q^i r^j XY=1 with i,j>=0 not both zero. Equality of absolute values forces
$$i(n+1)+jm=d mn,$$
where d=1 for p|ac and d=2 for p|b. Because gcd(n+1,m)=1, i is a multiple of m. For d=1 the only possibility is i=0,j=n. Its actual argument is r^n X_0Y_0=Y_0≠1. For d=2 the only possibilities are (i,j)=(0,2n) or (m,n-1). The first argument is Y_0/X_0≠1 since a≠c; the second is Y_0/t by r=q^m t. This equals one only at a single fixed t (namely 1/(a+1) when B=c), so is excluded for all but at most one n since the radii vary strictly. The rational normalizing factors 1-X_0,1-Y_0,1-X_0Y_0 cause no additional cancellation: the first two are nonzero and XY has norm >1. Equivalently use the normalized products with the index (0,0) omitted throughout. Thus there are genuine poles of K_m at infinitely many distinct algebraic points in the outer annulus, with radii increasing to p^lambda. Each pole belongs to the domain of meromorphic continuation from zero, not a separately chosen formal branch.

This proves K_m is nonalgebraic over Q(t): an algebraic relation with polynomial coefficients and nonzero leading coefficient in the dependent variable would continue to this connected domain, and every pole would be a zero of that fixed leading coefficient. Infinitely many distinct poles are impossible. The proof uses any one bad prime; it does not depend on unproved complex joint period independence.

The same sequence converges to the boundary Gauss point of radius p^lambda on the geometric Berkovich projective line (evaluate polynomial seminorms, eventually the varying radii avoid the finitely many norms of roots of any fixed polynomial). A nonzero meromorphic germ at a nonclassical point cannot have poles accumulating there. Any connected open continuation from zero leaving the disk crosses this point: the Berkovich line is a tree, and its intersection with the connected tube containing zero is connected, so the analytic identity theorem forces agreement on the incoming annulus. Consequently every such continuation domain is contained in |t|<p^lambda. By monotonicity of capacity, its radius is at most p^lambda, and the B57 domains approach this radius as L tends to infinity. We have proved
$$\boxed{\sup_{\Omega_p}\rho_{p,\Omega_p}=p^{mk/(3m+1)}\qquad(p\mid abc),}$$
for the actual scalar, allowing arbitrary connected adapted meromorphic continuation domains at that prime. No assertion that this supremum is attained by an adapted open tube is needed.

## B59. Global budget and strategic implication

As the hole depths increase, the degrees of the explicit adelic tubes approach
$$-\tfrac13\log\gamma+\frac{m}{3m+1}\log\gamma
=-\frac{\log\gamma}{3(3m+1)}.$$
This is negative, but can be made arbitrarily close to zero by choosing m large. In particular m>=h gives a bounded negative deficit, and m/h→infinity makes it o(1) (since log gamma<=3h). This is an actual scalar continuation result for two rational arguments generating the parameter field, not a statement about independently continued matrix entries. Complexity grows with m; the construction does not bound it uniformly or produce a single m-independent scalar.

There is also a precise restriction on any possible improvement at the remaining places. Put Delta_m=log gamma/[3(3m+1)]. At a good prime the chosen radius is 1, and at infinity it is gamma^(-1/3). At either such place the supremum of possible log radius is at most the chosen log radius plus Delta_m: otherwise replace that one domain and take sufficiently large hole depths at the other places. The total degree would become strictly positive for the same nonalgebraic A-analytic scalar, contradicting Bost–Chambert-Loir Theorem 7.9. At bad primes B58 gives the exact suprema already. We have NOT proved equality of the good-prime or complex suprema. This global comparison is a restriction derived from rationality, not a means to prove the desired arithmetic height bound.

Thus a rank-two nome and commuting shifts can genuinely avoid the previous single-rational-argument assumption, but this particular construction still has a product-formula budget (with the explicit residual negative deficit). Its bad-prime outer cutoff is provably optimal; further shrinking finite holes cannot produce a conductor-sensitive gain. In particular at p|c, after the dual-cotangent rescaling t'=c²t, its radius is at most p^(-2k+mk/(3m+1)), still far smaller than p^(-1) on deep contacts. No sharp GP estimate follows.

## B60. Next steps

1. Investigate different multiple-nome identities in which the choice of a small parameter depends on the local arithmetic but the SAME global germ is proved to continue. Merely adding more monomial nomes with an intersection of small-nome disks, or shifting a fixed gamma product, does not remove this exact boundary obstruction.
2. Consider noncommutative or higher extension operations with integral comparison maps, in parallel with A9's actual non-split central Kummer–Steinberg extension. The gamma automorphy equations give a concrete analytic benchmark; no identification with that cohomological extension has been proved.
3. Prove an independent lower bound of the correct conductor-sensitive size, rather than only approaching the neutral threshold. The required \((1-\epsilon)h-r-O_\epsilon(1)\) estimate and GP remain OPEN.

## Verification and references

The script [check_double_nome.py](../computations/check_double_nome.py) was actually executed in Python 3.13.5 using standard-library exact integers and fractions. Output: 540 truncated finite-field coefficient checks of the simultaneous distribution identity; 3,520 exact valuation/possible-cancellation tests for the outer pole construction; 1,200 exact capacity exponent and approximation tests. All passed. These checks complement the analytic proof; they do not certify every analytic point or the global conjecture. SHA256 387015d8e5668dcbe4117792c43b8985e827d6696c784dec324d6cbac0a80399.

The double product and its shifts/distribution are classical elliptic-gamma identities, here proved by reindexing and multiplying convergent products; no priority claim. Essential analytic input: J.-B. Bost and A. Chambert-Loir, [Analytic curves in algebraic varieties over number fields](https://arxiv.org/pdf/math/0702593), Proposition 3.8, §5.A, Example 5.12 (p.31), Theorem 7.9 (p.48), checked in the source; the latter specifically assumes an adapted adelic tube, actual analytic meromorphic continuation, and A-analyticity, all verified for the domains used here. No quantitative theorem for an independent arithmetic extension is invoked. No independent review or Lean verification.
