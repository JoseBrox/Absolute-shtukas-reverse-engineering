# F0.5c-B3 / S021 — Depth-sensitive open continuation tubes and the remaining capacity deficit

**Track:** F0.5c-B, S021, issue #5, PR #7. Continues [B2](F0-5c-B2-multicoordinate-leaves.md) on base 96c25e31b41b4943c0b8ea271c7ee94c204482e2. **Status:** actual adapted OPEN continuation tubes with exact depth-sensitive capacities for the existing multicoordinate germ; a new bounded-degree pair of rational arguments with stronger capacity gains; and exact barriers for simultaneous individual-argument continuation. The net gain relative to the earlier certified domains is strictly positive. The resulting total adelic tangent degree is still strictly negative, and the sharp GP/abc estimate remains OPEN.

A point about the target: a fixed provably transcendental A-analytic formal germ cannot have an adapted continuation tube of strictly positive total tangent degree, by Bost–Chambert-Loir Theorem 7.9. The purpose of S021 is to prove independent lower estimates for that degree, such as (1−ε)h−r−O(1), so that positive degree on a hypothetical large-quality counterexample would contradict transcendence. Merely exhibiting some positive local improvement, or postulating positive degree, is not that proof. All domains below carry the same global formal germ appropriate to their construction.

## B16. The exact open-domain construction for the existing power-orbit germ

Let a,b,c be a positive primitive rational triple a+b=c, c>2, and put γ=abc, β=a²+ab+b². Use the actual six-root rational function of B14,
$$D(t)=(1+at)(1+bt)(1-ct)=1-\beta t^2-\gamma t^3,\qquad
T(t)=2\gamma t^3/D(t).$$
Let S be the odd prime support of γ, M=prod_{p∈S}p. (The following local construction also works for an arbitrary selected subset S, including empty.) The common nonalgebraic germ of B14 is
$$\Psi(t)=\prod_{d|M}G(T((1+t)^d-1))^{\mu(d)},\quad
G(s)=\left(\sum_{n\ge0}\binom{2n}{n}^2(s/16)^n\right)^2.$$
It is integral away from 2, analytic at every place, and transcendental by B14. In particular its graph is A-analytic. We retain that same germ; no choice of different Taylor series at different primes.

We construct enlarged finite-place domains by using the small-argument branches of ALL its factors. No unproved overconvergence of Dwork quotients is used. At an odd prime G is an analytic unit for |s|_p<1. At 2 it is an analytic unit for |s|_2<1/16. Both assertions follow directly from the binomial series and its unit constant term, with uniform convergence on every smaller closed disk.

Fix a bad rational prime p, write k=v_p(γ)>0, and let n_1,n_2 be the two p-adic units in (a,b,-c), with n_0 the unique nonunit. Set
$$K_p=k\quad(p\ne2),\qquad K_2=k-3.$$
For now assume K_p>0. Define integral polynomials
$$L_{d,p}(t)=\prod_{i=1,2}\left(1+n_i((1+t)^d-1)\right),\qquad
L_p(t)=\prod_{d|M}L_{d,p}(t).$$
All have constant term 1 and p-adic unit leading coefficient. In particular the degree of L_p is N=2 sum_{d|M}d=2σ(M). The polynomial with only the nonunit factor completes the denominator:
$$D((1+t)^d-1)=L_{d,p}(t)(1+n_0((1+t)^d-1)).$$

**Theorem B16 (genuine open tubes).** The following OPEN domain in the t-projective line, with its pole t=0 included, supports an analytic unit extension of the same germ Psi:
$$\boxed{\Omega_p=\left\{t:\left|\frac{p^{-K_p}L_p(t)}{t^{N+M}}\right|_p>1\right\}.}$$
Its complement is a nonempty affinoid, and its capacitary radius at zero in the frame ∂_t is exactly
$$\boxed{\rho_p=p^{K_p/(N+M)}.}$$
In particular the gain over the standard unit disk grows linearly in the depth k in logarithmic units, for every fixed M.

**Proof.** Denote s_d=(1+t)^d-1. For |t|<1, every s_d has norm at most |t|<1; all denominator factors are units. For |t|=1 the factors of L_p have norm at most one, so
$$|L_{d,p}(t)|\ge|L_p(t)|>p^{-K_p}.$$
Also |s_d|≤1 and |1+n_0 s_d|=1. In both cases |T(s_d)| is strictly less than the relevant G radius (1 for odd p, 1/16 for p=2); at |t|=1 use v_p(2γ)=k+v_p(2) and the definition of K_p.

For |t|>1, unit leading coefficient gives |L_p(t)|=|t|^N. The defining inequality is exactly |t|^M<p^{K_p}. Thus |s_d|=|t|^d, $|n_0s_d|<1$, and the two unit denominator factors have norms |t|^d. Consequently
$$|T(s_d)|=p^{-k-v_p(2)}|t|^d,$$
again strictly less than the required G radius. This proves analyticity of each factor and its inverse throughout Omega_p (via the convergent power series on the corresponding open disk). In particular no analytic continuation to a missing supersingular direction is assumed. The proof works over the completed algebraic closure, and descends because all the functions are rational over Q.

The defining rational function has sole pole at t=0 of order N+M and leading polar coefficient p^{-K_p}; it has no pole at infinity since N+M>N. Its sublevel set is a nonempty affinoid (finite inverse image of the closed unit disk, containing infinity). Bost–Chambert-Loir Example 5.12 therefore gives the capacitary tangent norm as the reciprocal (N+M)-th root of the absolute leading polar coefficient. This proves the claimed exact radius. Their Remark 5.14 also allows taking the component containing the mark, without changing its norm. ∎

**Improvement without new analysis.** Replace L_p by the least common multiple of the L_{d,p}, normalized to constant term 1, and put N_p=deg L_p for this choice. Each L_{d,p} has all roots of p-adic norm one, because its coefficients are integral and both its constant and leading coefficients are units. The same holds for the normalized least common multiple and its quotients by each L_{d,p}. Thus at |t|≤1 these quotients have norm at most one, and for |t|>1 the leading term still dominates. The proof is unchanged, with the larger radius p^{K_p/(N_p+M)}. Here
$$2M\le N_p\le2\sigma(M).$$
This avoids artificial counting of common polynomial factors; it is an exact algebraic refinement of the displayed tubes. The tests below check the product version; this refinement follows from the proof.

If p=2 and k≤3, instead take the open disk
$$|t|_2<2^{-(3-k)/3}.$$
Indeed |s_d|≤|t|<1, denominator unit, and |T(s_d)|≤2^{-(k+1)}|t|^3<1/16. Its radius is exactly the displayed disk radius. At every odd good prime take the usual open unit disk. At infinity retain the B14 centered disk of radius $t_0=(1+s_0)^{1/M}-1$, where $1-\beta s_0^2-3\gamma s_0^3=0$ and s_0>0. These are actual analytic domains, with invariant complex domain at infinity and model residue tubes almost everywhere; all complements meet Definition 5.16. Thus all hypotheses of Bost–Chambert-Loir Theorem 7.9 except positivity are verified.

## B17. The positive gain and the exact remaining deficit

With the least-common-multiple convention, the certified total degree of the capacitary tangent is
$$\begin{aligned}
\mathcal D_{\rm orbit}
&=\log t_0+\sum_{p\mid\gamma,\ p\ne2}\frac{v_p(\gamma)}{N_p+M}\log p+L_2,\\
L_2&=\begin{cases}
(k_2-3)\log2/(N_2+M),& k_2>3,\\
-(3-k_2)\log2/3,&k_2\le3,
\end{cases}
\end{aligned}$$
where k_2=v_2(γ)≥1. For the product version replace every N_p by 2σ(M). These are equalities for the specified domains, not estimated capacity bounds for an unknown maximal domain.

The previous certified degree in B14 was log t_0−log4. Hence the gain is
$$\boxed{\Delta_{\rm orbit}
=\sum_{p\mid\gamma,\ p\ne2}\frac{v_p(\gamma)}{N_p+M}\log p+L_2+\log4>0.}$$
Already L_2+log4≥(4/3)log2. Unlike the closed-affinoid gain of B11/B14, this is a genuine gain in the degree of an adapted adelic OPEN tube. There is no new Archimedean loss for this same germ.

However the power-orbit degree cost is substantial. For c>2 the full odd support is nonempty (otherwise the only primitive positive triple would be 1+1=2), so M≥3. Since N_p≥2M, log(abc)≤3log c, and $s_0<2/c$ with $t_0\le s_0/M$, we obtain
$$\boxed{\mathcal D_{\rm orbit}\le-(1-1/M)\log c-\log M+\log2<0.}$$
This shows that the certified gain is not sufficiently large. It is an upper bound on the degree of the domains actually constructed, not an upper bound on every possible continuation of Psi.

## B18. A much smaller common two-argument germ

The power orbit introduces unnecessarily large rational-map degrees when all selected primes are already bad. We can retain genuine distinct rational arguments, but use just two of degree three:
$$T_1(t)=\frac{2\gamma t^3}{(1+at)(1+bt)(1-ct)},\qquad
T_2(t)=\frac{2\gamma t^3}{(1+at)(1+bt)}=(1-ct)T_1(t).$$
Define the single common germ
$$\boxed{\Xi(t)=G(T_1(t))/G(T_2(t)).}$$
It belongs to Z[1/2][[t]], both arguments vanish at zero, and it has positive analytic radius at every place. The argument maps have no common proper rational right factor: indeed $t=(1-T_2/T_1)/c$ belongs to Q(T_1,T_2). This construction is chosen to preserve the stronger local capacity at primes dividing c; no auxiliary exponent growing with the prime support is needed.

It is genuinely transcendental. Along t increasing to the positive s_0 of B16, T_1 approaches 1 and T_2 approaches $1-cs_0\in(0,1)$ (T_1 has its positive pole at 1/c and reaches 1 earlier). Thus G(T_1) has a log-squared singularity while G(T_2) is finite and nonzero. The integral formula and logarithmic asymptotic in B8 exclude algebraicity by the Puiseux test. Integrality away from 2 and actual local analyticity prove A-analyticity of its formal graph, by the sufficient condition after Theorem 7.9.

### Exact common open domains at every bad prime

Retain k,K_p,n_1,n_2 as above, and put
$$L_p^*(t)=(1+n_1t)(1+n_2t),\qquad
m_p=\begin{cases}3,&p\mid c,\\4,&p\mid ab.\end{cases}$$
For K_p>0 take
$$\boxed{\Omega_p^*=\left\{t:\left|\frac{p^{-K_p}L_p^*(t)}{t^{m_p}}\right|_p>1\right\},\qquad
\rho_p^*=p^{K_p/m_p}.}$$
The capacity formula again follows from Example 5.12. This time the domain is EXACTLY the common small-argument domain of T_1 and T_2 (with 1/16 at 2). To check this, at |t|<1 all denominators are units and both arguments are small. At |t|=1 the first argument requires $|L_p^*(t)|>p^{-K_p}$ and the second is then also small since |1-ct|≤1. For $1<|t|<p^k$ the first argument has norm $p^{-k-v_p(2)}|t|$. If p|c the second has the same norm; if p|ab the second has norm $p^{-k-v_p(2)}|t|^2$. The common cutoff is respectively $|t|<p^{K_p}$ or $|t|<p^{K_p/2}$, exactly the lemma's inequality since deg L_p^*=2. For $|t|\ge p^k$ the first argument has norm at least $|2|_p$ (at equality use the upper bound 1 on the nonunit denominator factor; beyond it all terms dominate). This is outside the required strict radius; its poles and its value 2 in magnitude at infinity are also excluded. The polynomial condition handles colliding unit residue roots at 2 without a disjoint-disc assumption. This proves the exact intersection claim.

At 2 when K_2≤0 use the same smaller disk as B16. At odd good primes use unit disks. At infinity take |t|<1/(2c); for r=1/(2c) both strict bounds
$$2\gamma r^3<1-\beta r^2-\gamma r^3,\qquad
2\gamma r^3<(1-ar)(1-br)$$
hold by β≤c² and γ≤c³/4, so both arguments lie in |s|<1 on this disk. All factors are holomorphic or meromorphic there; G has no zeros on |s|<1 by the integral formula, though only meromorphicity of the quotient is needed. The chosen domains are adapted adelically. For this germ the certified degree is
$$\begin{aligned}
\mathcal D_{\rm pair}
&=-\log(2c)+\tfrac14\log(a_{\rm odd}b_{\rm odd})+\tfrac13\log c_{\rm odd}+L_2^*,\\
L_2^*&=\begin{cases}(k_2-3)\log2/m_2,&k_2>3,\\
-(3-k_2)\log2/3,&k_2\le3.
\end{cases}
\end{aligned}$$
Here n_odd is the odd part of n. Relative to the standard finite disks of radii 1 at odd primes and 1/4 at 2, this is again a strictly positive net gain with no additional Archimedean loss. The coefficient is much stronger than the power orbit: the contribution of the full odd c-depth is divided by just 3 rather than at least 3M, and of the other odd depths by 4. But
$$\mathcal D_{\rm pair}\le-\log(2c)+\tfrac14\log(ab)+\tfrac13\log c
\le-\tfrac16\log c-\log2<0.$$
Even this improvement is insufficient.

The exact tubes also give a quantitative test in the dual-cotangent frame of B1: replace t by c² times a new coordinate, so that the Archimedean radius is c/2 in the new frame if one instead writes the new coordinate as c²t (equivalently t=new-coordinate/c²). At an odd prime dividing c to depth k the new radius is $|c^2|_p \rho_p^*=p^{-5k/3}$. Its inverse norm is still $p^{5k/3}$, not at most p. The finite scale redistributes the norm exactly by the product formula. Thus the original reduced-conductor target is not attained by these actual open tubes.

## B19. Why simultaneous individual-argument domains cannot give the positive degree

The exact B9 pullback barrier has a simple quantitative form for both the B14 orbit and the new pair, because they both contain the factor with argument T_1. Let G's basic domains be the unit disks at odd primes, radius 1/16 at 2, and the complex slit domain C minus [1,infinity) at infinity, where G is holomorphic and nonzero. Their total tangent degree at zero is log4−log16=−log4.

The rational map T_1 has unique zero at t=0 of order three with leading coefficient 2γ. The full inverse image of the disk at a finite place has radius $(r_p/|2\gamma|_p)^{1/3}$ by Example 5.12, since r_p/T_1 (choose a scalar of absolute value r_p) has a unique pole of order three. At infinity use the conformal map $w(s)=(1-\sqrt{1-s})/(1+\sqrt{1-s})$ from the slit to the unit disk, with w'(0)=1/4. The Green function on the inverse slit is $-\tfrac13\log|w(T_1(t))|$ on the component of zero, with the correct sole logarithmic pole and zero boundary values. Its regular part gives radius $(4/|2\gamma|_\infty)^{1/3}$. This is also the unique-preimage case of B9. The product formula proves the exact total degree
$$\boxed{-\tfrac13\log4.}$$
Therefore any adapted domains confined to these individual T_1 preimages at every place have degree at most −(log4)/3, by capacity monotonicity. This applies even if the complex disk is improved to the entire common inverse slit, and even with optimally chosen finite hole sizes inside the specified preimages. It does NOT assert that the ratios/products cannot continue beyond the individual factors' domains. It shows that such continuation beyond them, with genuine cancellation of analytic obstructions, is mandatory for a proof via these germs.

### A rigidity test for further rational-coordinate modifications

Here is a precise obstruction to making an independent extra argument in the simplest monomial class while preserving the original optimal depth-sensitive T_1 tubes. Fix nonzero rational λ, an integer s≥1, nonnegative integers m_a,m_b,m_c, and integer j≥1. Consider the tuple-dependent rational argument
$$U(t)=\frac{\lambda\gamma^s t^j}{(1+at)^{m_a}(1+bt)^{m_b}(1-ct)^{m_c}}.$$

Assume (i) for every positive primitive triple and every odd bad prime outside the fixed support of λ, U takes the WHOLE original domain $|T_1(t)|_p<1$ into $|U(t)|_p<1$; (ii) at infinity there is a uniform η>0 such that |U|<1 on |t|<η/c for every positive primitive triple. Then necessarily
$$j=3s,\qquad m_a=m_b=m_c=s,\qquad
U=\lambda\,2^{-s}T_1^s.$$

**Proof.** Fix an odd prime p not dividing λ and let the depth k tend to infinity at any chosen one of the three bad boundaries. Such primitive triples exist: use (a,b)=(p^k,1),(1,p^k), or (1,p^k-1). The other two signed entries n_i in (a,b,-c) are units with distinct residues up to their opposite signs. At a unit pole -1/n_i take $t=-1/n_i+p^{k-1}$, k≥2; all other denominator factors are units and the offending one has norm p^{-(k-1)}. Then |T_1|=p^{-1}, and $|U|=p^{-sk+m_i(k-1)}$. If m_i>s, this exceeds one for large k. By choosing the bad boundary different from i we obtain all three inequalities m_i≤s.

At the outer points $|t|=p^{k-1}>1$, still |T_1|=p^{-1}, the two unit denominator factors have norms |t| and the nonunit factor has norm 1. Thus (i) forces $j-\sum_{i\ne n}m_i\le s$ for every possible bad boundary n. At infinity take balanced primitive triples (a,b)=(n,n+1) and t=η'/c with fixed 0<η'<min(η,1/2). Each denominator factor has absolute value between fixed positive constants; γ is comparable to c³. Condition (ii) implies j≥3s. The outer inequalities and m_i≤s give j≤3s. Equality in all these bounds forces every m_i=s. The stated rational function identity follows. ∎

So within this explicit class of rational arguments, achieving both the full original local radii and the natural Archimedean scale forces a common rational argument after all. Genuine analytic cancellation, not merely a different monomial denominator, is needed. This is a restriction on the indicated class and small-argument domains, not a general impossibility theorem for S021.

## B20. A local analytic monodromy test for the next continuation attempt

To go beyond B19 one must cancel singularities of period factors, not only make their arguments p-adically close. At infinity there is a precise local test. The Legendre hypergeometric equation at s=1 is regular singular with repeated exponent zero; its solutions have one regular analytic solution and a logarithmic companion. This follows by the ordinary Frobenius method for the equation in B10, invariant under s→1-s. On the real branch of F the logarithmic coefficient is nonzero by the integral asymptotic of B8.

Suppose two rational arguments f,g approach 1 at a complex point z_0, and consider chosen continuations of F(f),F(g) which both have nonzero logarithmic coefficients there. On a punctured sector with coordinate z=t-z_0 they have the form
$$F(f(t))=A(z)\log z+B(z),\qquad F(g(t))=C(z)\log z+D(z),$$
with A,B,C,D holomorphic and A(0)C(0) nonzero. (The multiplicity of the zero of 1-f or 1-g is absorbed into A or C, and the logarithm of its unit factor into the regular term.) Then
$$\boxed{G(f)/G(g)\text{ extends meromorphically across }z=0
\quad\Longleftrightarrow\quad A D=B C.}$$
For necessity, going once around zero adds 2πi to log z. If the squared ratio is single-valued, the ratio itself changes by at most sign. Along a radial approach its limit before and after the loop is the same nonzero A(0)/C(0), so the sign is positive. Cross multiplication gives AD=BC as a holomorphic identity. Conversely that identity makes the ratio exactly A/C, holomorphic and nonzero near zero. In particular matching singularity location or multiplicity alone is insufficient. If just one factor has an uncanceled logarithm (as at the first positive singularity of the new pair), its ratio with a holomorphic nonzero factor is not meromorphic there.

This test is local and does not assert global algebraicity of all quotients with some cancellations. It suggests looking for simultaneous period identities in which the full connection, not just its selected unit-root line, supplies the canceling transport. There is a relevant known warning: Crew's *F-isocrystals and their monodromy groups*, Ann. Sci. ENS 25 (1992), 429–464, p. 430 (https://www.numdam.org/item/10.24033/asens.1655.pdf) explicitly contrasts the overconvergent rank-two relative elliptic cohomology with its non-overconvergent unit-root subobject. This supports caution with B11's closed ordinary affinoid; it is NOT used here to claim that our particular scalar ratios are non-overconvergent. A new candidate using full geometric connection transport must still establish A-analyticity of its formal graph and quantify genuine open domains.

## B21. Next independent task

1. Preserve the actual positive open-tube improvement B16–B18 as a rigorous benchmark. For the bounded-degree pair the local optimal common small-argument domain has been calculated exactly, but the Archimedean deficit remains at least (log c)/6 for the certified disks.
2. Seek common nonalgebraic germs whose analytic continuations really exceed the individual-argument preimages, rather than adding new polynomial factors that shrink the tubes. The natural new target is an integral regularized period/connection transport, potentially using the full rank-two overconvergent Gauss–Manin object, with exact cancellation identities such as the local test B20. A construction using a logarithmic companion or connection matrix must prove A-analyticity, not infer it from convergence radii or nilpotent p-curvature alone.
3. Prove actual capacity bounds on the enlarged source-specific open domains with the dual-cotangent scale and an independent net lower bound $(1-\epsilon)h-r-O_\epsilon(1)$. The exact pullback obstruction B19 rules out relying on one fixed outer germ's own adelic domains; the monomial rigidity test rules out one simple way of trying to evade it. No such sharp lower estimate or global positivity proof is supplied in this checkpoint.

## Verification and references

The actual standard-library script [check_open_tubes.py](../computations/check_open_tubes.py) was run locally with Python 3.13.5. Output: 187 primitive triples (1≤a,b≤15 plus deep boundary examples p^k, p=2,3,5,7 and k=3,6,9), 45,486 rational-point power-orbit tube membership checks for product denominators with selected M≤35, 16,666 exact bounded-degree intersection checks, 8,268 small-2-adic checks, and 10,000 exact Archimedean majorant tests. All passed. These test arithmetic inequalities at rational sample points; the proofs of the actual open domains and capacity formulas over geometric analytic points are given above.

Essential reference: J.-B. Bost and A. Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, arXiv:math/0702593v3 (https://arxiv.org/abs/math/0702593), original PDF checked at Example 5.12, Remark 5.14 (p.31), Definition 5.16 (p.35), Theorem 7.9 (p.48), and its integral-graph sufficient condition (p.49). The reference to Crew is contextual, not a hypothesis of the open-tube proofs. All other inputs are elementary factorization, hypergeometric series/regular singular theory already used in B8 and B14, and the product formula. No independent review or Lean verification. GP and abc remain open.
