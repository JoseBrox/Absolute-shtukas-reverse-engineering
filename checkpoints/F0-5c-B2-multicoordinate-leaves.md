# F0.5c-B2 / S021 — Common hypergeometric germs, prime-specific Frobenius quotients, and capacity barriers

**Track:** F0.5c-B, S021, issue #5, PR #7. Continues [B1–B7](F0-5c-B-capacitary-leaf.md), independent of Kummer route A. **Initial B2 base:** 88e5cf0ba451d5282e28b94e688fa789af3be288. **Status:** explicit common nonalgebraic A-analytic germs with exact multiple rational-coordinate descriptions; genuine prime-specific analytic extensions on closed ordinary affinoids; exact pullback and residue-degree capacity obstructions and a quantitative collar test. A strict depth-sensitive gain on adapted OPEN tubes, GP and abc remain OPEN. No novelty claim for classical hypergeometric transformations or Dwork congruences.

## B8. A common transcendental germ with two rational transformations

Use the Legendre hypergeometric period and its square,
$$F(s)=\sum_{n\ge0}\binom{2n}{n}^2(s/16)^n,\qquad G(s)=F(s)^2.$$
Both have coefficients in $\mathbb Z[1/2]$, constant coefficient 1, and positive convergence radius at every place. For odd p they are analytic units on |s|<1; for p=2 they are analytic units on |s|<1/16, since the nonconstant terms of F have absolute value <1 on those discs. We do not assert that the latter radius is maximal for G.

The integral formula
$$F(s)=\frac{2}{\pi}\int_0^{\pi/2}(1-s\sin^2\theta)^{-1/2}\,d\theta$$
with principal square root gives a single-valued holomorphic nonzero function on $\mathbb C\setminus[1,\infty)$. Indeed the integrands have positive real part, and are locally uniformly bounded on that domain. For 0<s<1, put $\epsilon=1-s$ and use $\sin(\pi/2-\theta)$ near zero to compare the integral near $\theta=\pi/2$ with $\int_0^1(\epsilon+u^2)^{-1/2}du$. It follows that $F(s)\asymp \log(1/\epsilon)$ as s increases to 1. Neither F nor G is algebraic: the blow-up of an algebraic function at a finite point has a positive Puiseux power, not logarithmic growth. The same test applies to a reciprocal logarithmic singularity (tending to zero more slowly than every positive power).

Here are genuine identities of the common formal germ (and of the branches on their domains of agreement):
$$G(s)=(1-s)^{-1}G\left(\frac{s}{s-1}\right),$$
$$G\left(\frac{4s}{(1+s)^2}\right)=(1+s)^2G(s^2).$$
The first follows from the substitution x=tan(theta) in the integral and then x=sqrt(1-s)^{-1}y; squaring removes the algebraic prefactor. The second is the classical ascending Landen formula for the complete elliptic integral (NIST DLMF 19.8.12 or 19.8.16–17 specialized to the complete integral, with elliptic modulus s and hypergeometric parameter s²). The identity at 0 is the convergent branch with value 1; the displayed rational arguments and squared prefactors therefore give exact identities in $\mathbb Q[[s]]$.

The Archimedean slit domain of G has conformal radius 4 at 0: the conformal map of the unit disk is $w\mapsto4w/(1+w)^2$ (inverse $w=(1-\sqrt{1-s})/(1+\sqrt{1-s})$). Thus the above certified adelic tubes give tangent degree $\log4-\log16=-\log4$. More generally G(s^m) extends on the pullback slit domain, whose conformal radius is $4^{1/m}$, via $w\mapsto4^{1/m}w(1+w^m)^{-2/m}$; the 2-adic guaranteed radius is $16^{-1/m}$. Its degree is $-\log4/m$. These are actual improved Archimedean domains over the bare convergence discs, but no positive degree. At odd p the Pfaff disc condition $|s/(s-1)|<1$ is exactly $|s|<1$ by the ultrametric inequality; the Landen description has no extra component meeting the origin across |s|=1. The next two lemmas give stronger reasons that such fixed transformations are insufficient.

## B9. A general finite-map capacity transport formula (proved)

Let $f:X\to Y$ be a nonconstant morphism of smooth projective geometrically connected curves over a number field K, with rational P on X and Q=f(P) on Y. Let $\Omega_v$ be adapted tubes on Y about Q, and use their full inverse images as adapted tubes on X (assume the stated adaptation conditions; they hold for the rational slit and disc examples below). Fix rational local parameters t at P and s at Q with
$$s\circ f=\alpha t^e+O(t^{e+1}),\quad \alpha\ne0,\quad f^*(Q)=eP+D',\quad P\notin|D'|.$$

Write $g^v_{Z,D}$ for the capacity Green function of an effective divisor D on a tube of Z, in the convention $g=-\log\|1_D\|^{\rm cap}$. At complex places the Green function of a pullback divisor is the pullback Green function (by uniqueness of the Green function with zero boundary values, interpreted quasi-everywhere); at finite places this follows from Bost–Chambert-Loir Proposition 5.3(a) and Corollary 5.4, using compatible normal models extending the finite morphism (take a normal graph model over an adapted model of Y). Green functions are additive in the divisor and nonnegative for effective divisors. Thus
$$g^v_{Y,Q}(f(x))=e g^v_{X,P}(x)+g^v_{X,D'}(x).$$
Taking regular parts at P, using $g_{X,P}(x)=-\log|t(x)|-\log\|\partial_t\|^{\rm cap}+o(1)$ and the corresponding formula on Y, proves
$$\boxed{e\log\|\partial_t\|^{\rm cap}_{f^{-1}\Omega,v}=\log|\alpha|_v+\log\|\partial_s\|^{\rm cap}_{\Omega,v}+g^v_{X,D'}(P).}$$
In particular, after normalized summation with the usual product-formula weights,
$$e\widehat{\deg}_{\rm norm}(\bar T_PX)\le \widehat{\deg}_{\rm norm}(\bar T_QY).$$
Equality holds if $D'=0$, or if the other preimages contribute zero Green function at P at every place. Shrinking the source tubes only decreases the tangent degree (capacity monotonicity). This extends B5 beyond single polynomial lemniscates; even extra preimages of the distinguished point cannot generate a gain in full pullback tubes.

For a fixed transcendental A-analytic outer germ, its own adapted domains have nonpositive degree by Bost–Chambert-Loir Theorem 7.9. A finite pullback of those domains, even with differing local rational descriptions of the outer germ, cannot gain a positive degree by the scalar or ramification alone. This is a restriction on full pullbacks, not a no-go theorem for source-specific analytic continuation or for using multiple independent rational arguments. In the unique-preimage case the product formula exactly cancels the tuple-dependent scalar alpha.

## B10. A large-prime residue-degree obstruction for bounded-degree hypergeometric pullbacks (proved)

For odd p, put $m=(p-1)/2$ and let
$$H_p(s)=\sum_{j=0}^{m}\binom m j^2s^j\in\mathbb Z[s].$$
Use a bar for reduction modulo p. Lucas's binomial congruence gives the following identities in $\mathbb F_p[[s]]$:
$$\bar F(s)=\bar H_p(s)\bar F(s^p)=\bar H_p(s)\bar F(s)^p,\qquad
\bar H_p(s)\bar G(s)^m=1.$$

For clarity, if $n=kp+j$, $0\le j<p$, then the coefficient of $s^n$ in F modulo p is the product of those at k and j. When j>m a carry in the low digit of 2n makes the central binomial coefficient zero modulo p, and for j≤m the ordinary Lucas product applies. For j≤m the coefficient is $\binom m j^2$ modulo p by $\binom{-1/2}{j}\equiv\binom m j$. This proves the identities.

The polynomial $\bar H_p$ has degree m, constant and leading coefficients 1, and $\bar H_p(1)=\binom{2m}{m}\ne0$ by Vandermonde's identity. Its coefficient recurrence gives the differential equation
$$s(1-s)H''+(1-2s)H'-\tfrac14 H=0$$
modulo p (at the truncation the next recurrence coefficient vanishes because $m+1/2=0$ mod p). A root of multiplicity k≥2 would be different from 0,1. Since $2\le k\le m<p$, the lowest-order term of the differential equation there would come from the second derivative with nonzero coefficient, a contradiction. Thus $\bar H_p$ is squarefree. Over $\overline{\mathbb F}_p(s)$ the polynomial $Z^m-\bar H_p(s)$ is irreducible by Eisenstein at any simple linear factor. Consequently a root of $Z^m-1/\bar H_p(s)$ has degree exactly m as well.

**Theorem (residue-degree barrier).** Let $f:\mathbb P^1_t\to\mathbb P^1_s$ be any nonconstant rational map of degree d over $\mathbb Q_p$, with f(P)=0 for a rational point P. Suppose $p>2d+1$. The germ $G(f(t))$ cannot extend meromorphically on a connected analytic open domain containing P and leaving the connected component of $f^{-1}(\{|s|<1\})$ that contains P. Multiplication by a nonzero rational prefactor does not affect the assertion.

**Proof.** Extend scalars to the complete algebraic closure $\mathbb C_p$ and consider the component containing P. The Berkovich projective line is a tree; any connected open domain contains the arc between its points. Leaving the indicated component would give a point eta in the extension domain over the Gauss point of the s-line, approached from inside that component. Indeed the boundary of the open unit disc is its Gauss point, and the boundary of a component of its inverse image lies in the inverse image of that boundary. The intersection of the two connected subsets along this side of the tree is connected; the extension agrees with the power-series germ there by the analytic identity theorem.

On $|f|<1$ the formal congruence proved above gives
$$|H_p(f)G(f)^m-1|_p\le |p|_p.$$
This persists at eta by continuity for the purported meromorphic extension. A nonzero meromorphic germ at a nonclassical point of a smooth analytic curve has a value in the completed residue field (nonzero analytic functions have zeros at classical divisor points, not at a type-II point). Since f(eta) is the Gauss point, $|H_p(f)|_\eta=1$, and the inequality shows that the extension has norm 1 at eta. In the residue field of eta its reduction y satisfies $y^m=1/\bar H_p(\bar f)$.

But that residue field has degree at most d over $\overline{\mathbb F}_p(s)$: the norm at eta extends the Gauss norm under the degree-d rational function field extension $\mathbb C_p(t)/\mathbb C_p(s)$, and the residue degree is bounded by the extension degree. Passing to the completed residue fields does not change residues (dense field and approximation to error <1). Irreducibility above forces degree at least m>d, contradiction. Dividing by a rational prefactor is permitted for meromorphic functions. The argument applies to the geometric component containing P, which suffices for its tangent capacity. ∎

In particular, for the six-root function T of B2 (degree 3 with unique zero at P of order 3), no fixed-degree pullback G(T^j) with j fixed can gain any finite-place capacity beyond the original lemniscate at p>6j+1, even if all possible analytic meromorphic descriptions of that germ are allowed. Its connected extension tube must lie inside the component of the original inverse disc; use capacity monotonicity. In the dual cotangent scale q=c^{-2} of B4, the original finite tangent norm at an odd p|c of depth k is $p^{5k/3}$. Taking for instance $(a,b,c)=(1,p^k-1,p^k)$ at a fixed p>6j+1 shows that these germs cannot satisfy the reduced local upper norm p independently of k. This is a concrete obstruction stronger than just the product formula, and motivates a genuinely prime-sensitive germ.

## B11. A common Möbius product with a different exact Dwork description at every selected prime (proved)

Let S be any finite set of odd primes, for our application the odd reduced bad support, and $M=\prod_{p\in S}p$ (M=1 if S empty). Let mu be the ordinary Möbius function. Define one common global germ
$$\boxed{\Phi_S(s)=\prod_{d\mid M}G(s^d)^{\mu(d)}\in\mathbb Z[1/2][[s]].}$$
All formal inverses are valid (constant coefficient 1). At each p in S it has the exact functional identity
$$\Phi_S(s)=\prod_{d\mid M/p}\left(\frac{F(s^d)}{F(s^{pd})}\right)^{2\mu(d)}.$$
This is obtained by pairing divisors d and pd. It is not a different germ at each prime.

**Dwork input (checked).** Beukers–Vlasenko, *Dwork Crystals I*, Example 5.5, equation (16), show that for every odd p
$$U_p(s)=F(s)/F(s^p)\ \in\ \mathscr R_p=\widehat{\mathbb Z_p[s,H_p(s)^{-1}]}$$
(the hat denotes p-adic completion; replacing the Hasse–Witt polynomial by our lift H_p gives the same completion because their reductions agree up to a unit). This is an analytic unit on the ordinary affinoid $\{|s|\le1,\ |H_p(s)|=1\}$: the ring maps to its bounded analytic functions, and the reduction of U_p is $\bar H_p$ by B10, hence invertible there. The more precise truncation congruence used in the computational checks is equation (1) of *Dwork Crystals II* (also Remark 3.3), for the truncations F_{p^j} of degree <p^j:
$$U_p(s)\equiv F_{p^j}(s)/F_{p^{j-1}}(s^p)\pmod {p^j}.$$
These are classical inputs, not new global positivity assertions.

It follows that for each selected p the SAME $\Phi_S$ has an analytic unit extension to the explicitly defined closed affinoid
$$\boxed{\mathcal A_{p,S}=\{ |s|_p\le1,\quad |H_p(s^d)|_p=1\quad\text{for all } d\mid M/p\}.}$$
This contains the open unit disk and the Gauss point, and the reduction at the latter is the rational function $\prod_{d\mid M/p}\bar H_p(s^d)^{2\mu(d)}$. Thus the large-prime residue-degree obstruction of B10 is actually canceled at EVERY selected prime in a single nonalgebraic germ. This is not a local prescription of unrelated Taylor expansions.

**Nonalgebraicity and A-analyticity.** Let zeta be a primitive M-th root of unity (zeta=1 when M=1). Along s=r zeta, r increasing to 1, only the factor with d=M approaches argument 1; all others approach points on the unit circle different from 1, where F is holomorphic and nonzero. The modulus of the product is therefore comparable to $\log(1/(1-r))^{2\mu(M)}$, whether the exponent is positive or negative. Neither behavior can be algebraic by the Puiseux test of B8. At all odd primes the germ is analytic on the open unit disc, at 2 on radius 1/16, and it is analytic at the origin over C. Its formal graph is integral away from 2, hence A-analytic by Bost–Chambert-Loir Proposition 3.8. This does not depend on the existence of the larger affinoid extensions.

At infinity the product extends meromorphically on the pullback slit domain $\{s:s^M\notin[1,\infty)\}$, which has conformal radius $4^{1/M}$ as in B8. Indeed $s^d\in[1,\infty)$ would imply $s^M\in[1,\infty)$. With the certified finite open discs the normalized degree is
$$\widehat{\deg}(\bar T_0\mathbb P^1)=\frac{\log4}{M}-\log16<0.$$
The local Dwork descriptions are a real gain in analytic continuation at the closed Gauss point. They are NOT yet open adapted tubes containing it: their complements are unions of open residue discs (including the outside direction), not the nonempty affinoids required in Definition 5.16. Replacing a closed affinoid by its interior does not obtain this gain at the Gauss point. We have not proved overconvergence into all its missing directions.

## B12. Exact collar capacity test for Dwork descriptions

Fix a selected odd p. Let $\bar\alpha_1,\ldots,\bar\alpha_N$ be all distinct roots of the polynomials $\bar H_p(s^d)$ for d|M/p, in the algebraic closure of the residue field. They are nonzero and finite; each polynomial is squarefree since p does not divide d, though roots may overlap among the different polynomials. Choose their Teichmüller lifts $\alpha_i$ in a finite unramified extension; the set is Galois invariant. Thus the complement directions of $\mathcal A_{p,S}$ are the N residue discs at these units and the direction toward infinity. In particular $N\ge (p-1)/2$.

For a positive rational tau consider the actual adapted open tube
$$\Omega_{p,\tau}=\{|s|_p<p^\tau,\quad |s-\alpha_i|_p>p^{-\tau}\text{ for every }i\}.$$
It is a strict collar enlargement of the affinoid, with complement N+1 disjoint closed discs. Its tangent norm at 0 is exactly
$$\boxed{\|\partial_s\|^{\rm cap}_{\Omega_{p,\tau}}=p^{-\tau/(N+1)}.}$$
For integral tau this follows directly from Bost–Chambert-Loir Example 5.12: the rational function
$$f(s)=p^{-\tau}\frac{\prod_i(s-\alpha_i)}{s^{N+1}}$$
has sole pole of order N+1 at 0, and the complement is exactly $|f|\le1$. For |s|<1 all numerator factors are units; for |s|>1 the norm is $p^\tau/|s|$; at |s|=1 there is at most one close residue root and the other factors are units. These checks cover all directions. For rational tau clear its denominator by a power of the displayed rational function and an integral exponent of p; the same capacity follows, without extending the normalized metric. The finite extension used to split the roots does not affect the normalized result. More generally with positive rational collar lengths tau_i at the N finite directions and tau_infty at infinity the same argument gives capacity radius $p^{1/\sum_i 1/\tau_i}$, summing over N+1 directions: choose positive integer multiplicities m_i with common value m_i tau_i and use the numerator factors to these powers, a denominator with pole degree sum m_i (including m_infty), and the corresponding scalar p-power. This is the exact parallel-resistance formula, not a guessed estimate.

If one could prove meromorphic continuation of $\Phi_S$ on these tubes, holding other domains as in B11, Theorem 7.9 would give
$$\sum_{p\in S}\frac{\tau_p}{N_{p,S}+1}\log p\le\log16-\frac{\log4}{M}.$$
Thus mere Dwork affinoid continuation is insufficient, and even all the available gain on this fixed common outer germ has a bounded aggregate budget. No such strict continuation theorem has been established here.

For the six-root pullback T from B2 (with rational scale $q=c^{-2}$ as in B4), the unique zero at infinity has order 3 and leading coefficient $2abc c^{-6}$ in t=1/z. The cap norm formula B9 is exact. At an odd prime dividing c to depth k, the improved norm on a full pullback collar would be $p^{(5k-\tau/(N+1))/3}$. To make it at most p would require
$$\tau\ge (N+1)(5k-3).$$
A small fixed overconvergence collar is therefore nowhere near sufficient. At infinity the exact slit pullback cap norm is $(|2abc c^{-6}|4^{-1/M})^{1/3}\le c^{-1}$; at all finite places the scalar cancels it by the product formula. Even arbitrary choices of adapted base tubes on this outer germ cannot supply unbounded height-dependent gain by that scalar. This quantitatively identifies the limitation of the simple common-base product. It does NOT preclude a genuinely source-dependent continuation using multiple arguments not factored through T.

## B13. Frobenius Taylor transport for genuinely different rational coordinates (proved)

We now move beyond the common outer argument. The same Dwork input gives a useful analytic transport for arbitrary congruent arguments, not just s and s^p.

Let $\mathscr R_p$ be as in B11. Differentiation in s is an integral continuous operation on this p-adic completion (differentiate H^{-1} by the ordinary rule); substitution s→s^p preserves it, since $H_p(s^p)$ is invertible modulo p. The logarithmic derivative $L(s)=F'(s)/F(s)$ belongs to $\mathscr R_p$. One can derive this directly from U_p without any further period theorem:
$$L=U_p'/U_p+p s^{p-1}L(s^p).$$
The second operator on the right is a p-adic contraction, so iterating yields the unique solution in $\mathscr R_p$; its formal expansion agrees with L, as the same contraction works in $\mathbb Z_p[[s]]$ (H_p(0)=1). Put $B_0=1$, $B_{n+1}=B_n'+LB_n$. Then $B_n=F^{(n)}/F$ formally and each belongs to $\mathscr R_p$ with p-adic norm at most one.

Let A be an affinoid over $\mathbb Q_p$ (or finite extension), and suppose analytic functions s_1,s_2 on it satisfy $|s_1|\le1$, $|H_p(s_1)|=1$, $|s_2-s_1|\le |p|_p$ throughout the affinoid. Then the Taylor expression
$$\mathcal T_p(s_1,s_2)=\sum_{n\ge0}B_n(s_1)\frac{(s_2-s_1)^n}{n!}$$
converges uniformly as a bounded analytic unit: coefficients are bounded by $|p|^{n-v_p(n!)}$, tending to zero since p is odd, and all nonconstant terms have norm at most |p|. Substitution of bounded functions into the p-adic completed localization is valid by the unit condition. Wherever both arguments vanish at a common marked point, its formal germ is exactly $F(s_2)/F(s_1)$ by Taylor's identity. No claim is made that F individually continues on the affinoid.

In particular, for analytic rational coordinates X,Y with |X|≤1, |H_p(X)|=1, and |Y-X^p|≤|p| on a common affinoid, the formula
$$\boxed{\frac{F(X)}{F(Y)}\ =\ U_p(X)\,\mathcal T_p(X^p,Y)^{-1}}$$
gives an analytic unit with precisely that common formal germ if both X,Y vanish at the mark. The Hasse unit condition for X^p follows by reduction from that for X. This is a flexible p-specific Frobenius lift comparison rather than just an analytic identity of Taylor truncations. The hypotheses on the actual affinoid are essential.

## B14. A genuinely multi-argument tuple-dependent cyclotomic germ (proved construction)

For a positive primitive tuple a+b=c, set $\gamma=abc$, $\beta=a^2+ab+b^2$ and use the unscaled six-root rational function in the t coordinate
$$T(t)=\frac{2\gamma t^3}{1-\beta t^2-\gamma t^3},\qquad D(t)=1-\beta t^2-\gamma t^3.$$
With q=1+t put $T_d(t)=T(q^d-1)$ for d|M and define one common germ
$$\boxed{\Psi_{a,b,c,S}(t)=\prod_{d\mid M}G(T_d(t))^{\mu(d)}\in\mathbb Z[1/2][[t]].}$$
Take S nonempty when discussing multiple arguments; if S empty the formula is just G(T). This variant is chosen to test cyclotomic Frobenius with actual different rational arguments; it is not asserted to have the sharp dual-cotangent normalization.

### Different rational coordinates, not all a fixed common pullback

For d>1, T_d is not a rational function of T_1. Indeed $T_1=2\gamma t^3+O(t^5)$ has no fourth-order term, whereas $T_d$ has fourth-order coefficient $6\gamma d^2\binom d2\ne0$. Any rational function of T_1 giving an order-three zero must be regular of order one at T_1=0, hence has no fourth-order term in t. Contradiction. Since the rational map T_1 has prime degree 3, the field $\mathbb Q(T_1,T_d)$ must equal $\mathbb Q(t)$ by the degree tower. In particular the entire family of argument maps has no common rational right factor of degree >1. This is a statement about the arguments, not about all conceivable functional descriptions of the resulting transcendental product.

### Actual prime-specific analytic extensions

For each p in S pair divisors d,pd exactly as in B11:
$$\Psi=\prod_{d\mid M/p}\left(\frac{F(T_d)}{F(T_{pd})}\right)^{2\mu(d)}.$$
On the closed affinoid in the q-line specified by
$$|q|\le1,\quad |D(q^d-1)|=1,\quad |H_p(T_d)|=1\quad(d\mid M),$$
every T_d is integral and $T_{pd}\equiv T_d^p\bmod p$ as bounded analytic functions. Indeed the denominator conditions allow integral rational evaluation and q→q^p reduces to Frobenius. The criterion of B13 therefore supplies actual analytic unit extensions of all paired quotients on the SAME affinoid and hence of the common germ Psi. The affinoid contains the residue disk about q=1, and the q-Gauss point: the denominator polynomials have nonzero reduction (evaluate first at q=1, then substitute a nonconstant q^d), and if p|abc the T_d reduce to zero in the residue function field, whereas otherwise they are nonconstant rational functions there. Thus the Hasse polynomials are nonzero in that field in either case. The general B13 conditions can also be used on source-specific affinoids where the denominators are not units but the resulting coordinates are bounded and the Frobenius congruence still holds. No such depth-sensitive enlargement has been verified here.

In contrast to B11, the T_d need not be powers or fixed universal transformations of the single outer T; the q-dependent Frobenius lift uses the whole tuple. This is a concrete family of common germs with local functional identities, escaping the direct common-factor hypothesis in B9 for its coordinate system. It remains a closed-affinoid continuation result, not yet the open-domain capacity estimate.

### Nonalgebraicity, A-analyticity, and the explicit Archimedean benchmark

Let s_0>0 be the unique positive root of $1-\beta s_0^2-3\gamma s_0^3=0$. Then T maps the real interval [0,s_0) into [0,1), and $T(s_0)=1$ with nonzero derivative. More generally for |s|<s_0 at infinity, the triangle inequality gives |T(s)|<1 (since $\beta |s|^2+3\gamma |s|^3<1$). The distinguished real point $t_0=(1+s_0)^{1/M}-1$ makes the d=M argument approach 1. All smaller d arguments remain strictly below 1. As t increases to t_0, the factor for d=M thus produces the same isolated logarithmic or reciprocal-logarithmic singular behavior as in B11, and all other factors tend to finite nonzero values. This proves nonalgebraicity over $\mathbb Q(t)$.

At odd p the open t-disc |t|<1 suffices for the formal graph, since q^d-1 is small and D is a unit. At 2 the open t-disc of radius 1/4 suffices: $|T_d|\le|t|^3<1/16$. At infinity the disc |t|<t_0 suffices because $|(1+t)^d-1|\le(1+|t|)^d-1<s_0$ for d≤M. In fact t_0 is the exact centered Taylor convergence radius at infinity: there is a nonmeromorphic singularity on its positive boundary. The graph is integral away from 2 and analytic at all places, hence A-analytic. These certified open tubes have degree $\log t_0-\log4$. For positive triples, $\beta=c^2-ab\ge3c^2/4$, $\gamma\le c^3/4$, so $1/(2c)<s_0<2/c$. Consequently $t_0\asymp 1/(Mc)$ with absolute constants (apply the elementary bounds for log(1+x) and exp(x)-1 in this range). This centered Archimedean benchmark is poor, not a claimed sharp height gain. Rational rescaling of the t coordinate cannot change the summed degree.

This identifies the new concrete problem: improve the rational-coordinate orbit so that its local congruences hold on depth-sensitive open domains, while avoiding the full Archimedean cost of the large d power substitutions. The formal identities and affinoid continuations themselves are now established.

## B15. Refined independent S021 programme

1. Use B10 as a necessary residue-degree test for every bounded-degree candidate. B11's simultaneous prime-specific Möbius cancellation escapes it, but a common outer pullback has a bounded capacity budget and large collar requirements (B9/B12).
2. Work with genuinely different tuple-dependent arguments, for example B14, and use the explicit analytic transport B13. Seek an orbit with depth-sensitive congruences on larger source-specific affinoids and prove meromorphic continuation to the surrounding OPEN tubes. Do not equate p-adic completion/ordinary affinoid continuation with overconvergence or open tube continuation.
3. Compute actual finite capacities (B12 is an exact collar test), including the other missing residue directions and the outside direction. Prove an independent Archimedean capacity estimate for the common germ on actual domains with large cap radius in the dual-cotangent normalization; improve on B14's small centered disc by a new argument. Account for all additional singularities introduced by rational coordinates and Frobenius indexing.
4. Only then apply Theorem 7.9 with the quantitative target in B1. None of the constructions above yet supplies the required positive lower estimate for the global capacitary tangent degree. The work remains independent of route A.

## References and actual verification

The Bost–Chambert-Loir paper, arXiv:math/0702593v3 (https://arxiv.org/abs/math/0702593), was checked in the PDF at Proposition 3.8, Proposition 5.3/Corollary 5.4, Example 5.12, Remark 5.14, Definition 5.16 and Theorem 7.9. The Dwork input was checked in the original PDFs: F. Beukers and M. Vlasenko, *Dwork Crystals I*, arXiv:1903.11155v4 (https://arxiv.org/abs/1903.11155), Example 5.5, eq. (16); *Dwork Crystals II*, arXiv:1907.10390v3 (https://arxiv.org/abs/1907.10390), eq. (1) and Remark 3.3. See NIST DLMF https://dlmf.nist.gov/19.8 for the classical Landen formulas. All uses here are in the Legendre rank-one unit-root situation and p odd. We make no claim to have derived the global abc estimate from those theorems.

The standard-library script [check_multicoordinate_leaves.py](../computations/check_multicoordinate_leaves.py) was actually run locally under Python 3.13.5. Exact Pfaff/Landen coefficients through degree 29; 25 squarefree Hasse polynomials for 3≤p≤101 and 15,025 Lucas coefficient tests; 12 Dwork truncation congruences modulo p, p², p³ for p=3,5,7,11 through degree 179; 30 Möbius-product descriptions through degree 54; 30 q-coordinate reductions through degree 39 (including nontrivial reductions at selected good primes): all passed. These checks are finite formal identities, not certifications of overconvergence, adapted open domains or global positivity. No independent review or Lean verification yet.
