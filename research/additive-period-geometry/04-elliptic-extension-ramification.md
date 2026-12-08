# AP7–AP9 — Elliptic extension classes, interior ramification and exact specialization losses

**Status:** classical elliptic-surface inputs, elementary consequences and a restricted arithmetic obstruction proved here; independent mathematical review and formal verification pending. No new priority claim. This investigates the first genuinely non-mixed-Tate test object suggested by AP4–AP5: the 1-motive of a marked point on the Legendre curve. It is not a construction of the missing map from AP6 to AP4, and the estimates below rule out a particular direct globalization strategy rather than proving the target inequality.

## AP7a. Rank equals interior ramification minus Picard defect

Let $E_x:y^2=z(z-1)(z-x)$ over $\mathbb C(x)$. Let $\pi:C\to\mathbb P^1_{\mathbb C}$ be any finite nonconstant map from a connected smooth projective curve, of degree $n$. Define
$$
B=\{0,1,\infty\},\quad t=\#\pi^{-1}B,\quad
I=\sum_{\pi(Q)\notin B}(e_Q-1).
$$
Here $e_Q$ is the ramification index. Let $S\to C$ be the smooth relatively minimal elliptic surface with section associated to the pulled-back Legendre curve, and let $\rho(S)$ be its Néron–Severi rank. Then
$$
\boxed{\operatorname{rank} E_x(\mathbb C(C))
=I-(h^{1,1}(S)-\rho(S))\le I.}
$$
In particular every algebraic section defined over a finite cover unramified over the open three-punctured line is torsion. This last assertion is **Shioda's theorem**, not new: T. Shioda, *On elliptic modular surfaces*, J. Math. Soc. Japan 24 (1972), 20–59, and P. Corvaja–U. Zannier, *Unramified sections of the Legendre scheme and modular forms*, J. Geom. Phys. 166 (2021), 104266, [DOI](https://doi.org/10.1016/j.geomphys.2021.104266), especially §6 and their discussion of relative elliptic-logarithm monodromy. We record the rank-versus-interior-ramification formula because it quantifies the obstruction to using independent marked-point extensions in AP4. It is a direct consequence of the standard theory, and no literature priority has been established for the formula.

**Proof.** The three singular fibers of the original relatively minimal surface have types $I_2,I_2,I_2^*$ at $0,1,\infty$, respectively. At 0 and 1 the discriminant has order 2 and $c_4$ is a unit. At infinity, put $u=1/x$, $z=Z/u^2$, $y=Y/u^3$; the integral equation becomes $Y^2=Z(Z-u^2)(Z-u)$, with $\operatorname{ord}_u(c_4)=2$, $\operatorname{ord}_u(\Delta)=8$, hence the minimal fiber is $I_2^*$. All other fibers are smooth. These assertions are over characteristic zero.

Write $t_*$ for the number of points over infinity with odd ramification index. Under ramification index $e_Q$, multiplicative fibers become $I_{2e_Q}$, and the fiber over infinity becomes $I_{2e_Q}^*$ when $e_Q$ is odd, $I_{2e_Q}$ when it is even. This is the characteristic-zero base-change table for Kodaira fibers (Schütt–Shioda, *Elliptic Surfaces*, [arXiv:0907.0298v3](https://arxiv.org/abs/0907.0298v3), §5.2, Table 3). Pullbacks over smooth fibers remain smooth. For type $I_k$, the Euler number and component count are both $k$; for $I_k^*$ they are $k+6$ and $k+5$. Summing over the three boundary fibers and using $\sum_{\pi(Q)=b}e_Q=n$ for each $b\in B$ gives
$$
e(S)=6n+6t_*,\qquad \chi(\mathcal O_S)=\frac{n+t_*}{2},
\qquad \sum_Q(m_Q-1)=6n-t+5t_*,
$$
where the last sum may be over singular fibers and $m_Q$ is the number of irreducible components of the fiber. There is a section and the family is nonisotrivial, so the usual Hodge formula $h^{1,1}(S)=10\chi(\mathcal O_S)+2g(C)$ and the Shioda–Tate formula apply (Schütt–Shioda, §§6.7, 6.10 and Corollary 6.13). Lefschetz gives $\rho(S)\le h^{1,1}(S)$. Therefore
$$
\begin{aligned}
\operatorname{rank}E_x(\mathbb C(C))
&=\rho(S)-2-\sum_Q(m_Q-1)\\
&=2g(C)-2+t-n-(h^{1,1}(S)-\rho(S)).
\end{aligned}
$$
Riemann–Hurwitz gives $2g(C)-2=-2n+(3n-t)+I=n-t+I$. Substitution proves the identity. QED.

The same upper bound applies to the geometric generic rank for covers over number fields by embedding into $\mathbb C$. The torsion conclusion implies that the relative-point Kummer extensions of such sections vanish with rational coefficients, including all differences of pairs of sections. In mixed Hodge terms, the point class in the elliptic Jacobian modulo rational periods is zero exactly for torsion points. This obstruction is not an assertion that arbitrary normal functions, higher Chow classes, or absolute-shtuka extensions vanish.

## AP7b. An actual nonzero weight-one extension with the smallest possible interior ramification

Take the degree-two cover
$$
s^2=2(2-x),\qquad P=(2,s)\in E_x(\mathbb Q(x,s)).
$$
The cover is ramified at $x=2,\infty$ and nowhere else, so $I=1$. At the point over $x=2$ the elliptic fiber is smooth and $P$ specializes to the nonzero 2-torsion point $(2,0)$. If $P$ were generically torsion, it would be a section of a finite étale torsion group scheme over the connected smooth-fiber locus of the cover. The section $[2]P$, if it equals zero at one point there, is identically zero (equality locus of sections of a separated étale scheme is open and closed). But $s\ne0$ generically. Thus $P$ is not torsion and AP7a proves that the geometric generic rank is **exactly one**.

This gives a concrete algebraic family of 1-motives $[\mathbb Z\stackrel{1\mapsto P}{\longrightarrow} E_x]$, and a relative homology extension (over the complex smooth base)
$$
0\longrightarrow H_1(E_x,\mathbb Q)\longrightarrow
H_1(E_x,\{O,P\};\mathbb Q)\longrightarrow\mathbb Q(0)\longrightarrow0.
$$
The final arrow is the relative boundary, identifying the kernel of augmentation on the two-point set with $\mathbb Q$. Its integral realization uses singular relative homology; its de Rham realization is the corresponding relative de Rham cohomology and dual; its $\ell$-adic realization is the extension given by the elliptic Kummer cocycle. These are classical 1-motive constructions, not new comparisons with AP6. In the complex realization the extension class is the elliptic logarithm of $P$ modulo rational periods. In particular it is nonzero for a nontorsion fiber. It is a genuinely elliptic test object, with weights $-1,0$ in homological convention, unlike AP5's mixed-Tate connection. The cost of the new branch point is assessed next.

## AP8a. Exact net discriminant cost, including compensation at the original support

For a primitive positive triple let $x=a/c$, $h=\log c$, $S_0=\{p:p\mid abc\}$ and $R=\mathrm{rad}(abc)$. In particular $2\in S_0$. For any finite extension $K/\mathbb Q$ of degree $d$ let $S_K$ be the full inverse image of $S_0$, and keep the AP4 normalized quantities
$$
r_K(S_K)=d^{-1}\sum_{w\in S_K}\log Nw,\qquad
d_K=d^{-1}\log|\mathrm{Disc}(K)|.
$$
Write $e_w,f_w,\delta_w$ for the ramification degree, residue degree and local different exponent of $K_w/\mathbb Q_p$. Exact factorization of the discriminant and $\sum_{w\mid p}e_w f_w=d$ give
$$
\boxed{r_K(S_K)+d_K-\log R
=\frac1d\sum_{p\in S_0}\sum_{w\mid p}f_w(\delta_w-e_w+1)\log p
+\frac1d\sum_{p\notin S_0}v_p(\mathrm{Disc}K)\log p.}
$$
The first sum is nonnegative, by the local different bound $\delta_w\ge e_w-1$, with equality in the tame case. Thus reduced-support savings from ramification at original primes cannot compensate for the extra discriminant outside the original support. Enlarging $S_K$ cannot improve this estimate. This formula concerns the **direct** application of the number-field benchmark on the extended base; AP4's use of stable Hodge metrics on the original base is different and does not itself pay for such an extension. Any operation descended to the original base with controlled norms would have to be analyzed separately.

For the specialization of AP7b take $K_x=\mathbb Q(\sqrt{2(2-x)})=\mathbb Q(\sqrt{2c(2c-a)})$, allowing $K_x=\mathbb Q$ if the radicand is square. For an integer $N>0$, set $\operatorname{oddsv}(N)=\prod_{p\ne2,\ v_p(N)\ \mathrm{odd}}p$. Every odd prime dividing $2c-a=a+2b$ is outside $S_0$: its gcd with $b$ and with $c$ is 1, and its gcd with $a$ divides 2. Hence the quadratic discriminant formula gives the exact result
$$
\boxed{r_{K_x}(S_{K_x})+d_{K_x}-\log R
=\tfrac12\log \operatorname{oddsv}(2c-a)+\eta_2,\qquad 0\le\eta_2\le\log2.}
$$
For a nonsplit quadratic field, $\eta_2=0$ if 2 is unramified and $\eta_2=\frac12(v_2(\mathrm{Disc}K_x)-1)\log2$ otherwise. Quadratic discriminant valuations at 2 are 0, 2 or 3. In the split case both sides are zero with $\eta_2=0$. At old odd primes the ramification is tame and exactly cancels the reduced-support saving. At new odd primes the discriminant exponent is 1 exactly when the radicand valuation is odd. This proves the formula in all cases. In particular the cost is at most $\tfrac12 h+\tfrac32\log2$. This independent linear bound is sharp in its leading coefficient, as follows.

* For each odd prime $q\ge5$, take $a=1$, $c=(q+1)/2$, $b=c-1$. Then $2c-a=q$, so the extra loss is $\tfrac12\log q+\eta_2=\tfrac12 h+O(1)$.
* For every $c=2^k$, $k\ge2$, take a prime $c<q<2c$ (Bertrand's postulate), $a=2c-q$, $b=q-c$. The integers $a,b$ are positive and odd, $\gcd(a,c)=1$, and $2c-a=q$; again the loss is $\tfrac12 h+O(1)$.

These sequences also have genuinely nonzero elliptic Kummer classes after specialization, rather than only generic nonvanishing. Indeed for any of the triples just described $v_q(2(2-x))=1$, $q\notin S_0$, and $E_x$ has good reduction at $q$. The completion of $K_x$ above $q$ is ramified quadratic. The integral point $P=(2,s)$ reduces to the nonzero 2-torsion point $(2,0)$ and is not 2-torsion in characteristic zero. Thus $[2]P$ is a nonidentity point of the formal group over its maximal ideal. In the integer valuation of this completion $v(q)=2$; the formal logarithm $T+\sum_{j\ge2}c_{j-1}T^j/j$, with integral $c_i$, has a uniquely dominant first term for $v(T)\ge1$: $(j-1)v(T)>2v_q(j)$ for all $j\ge2$ when $q\ge5$. It is a homomorphism by integrating the invariant differential (standard formal-group logarithm, e.g. Silverman, *The Arithmetic of Elliptic Curves*, IV §5). It is therefore nonzero at every nonzero formal-group point and such points cannot be torsion. So $P$ is nontorsion. Equivalently, the specialized rational $\ell$-adic Kummer class is nonzero for each $\ell$, by the Kummer injection and the Mordell–Weil theorem. This is an actual arithmetic extension, but obtaining it by field extension has a provably linear budget loss.

## AP8b. Every fixed quadratic cover with an interior branch incurs at least half the height on some sequence

**Proposition.** Let $F\in\mathbb Q(t)^\times$ have an odd-order zero or pole at a geometric point of $\mathbb P^1\setminus\{0,1,\infty\}$, so that the quadratic cover adjoining $\sqrt F$ has an interior branch. For infinitely many primitive positive triples $a+b=c$, with $F(a/c)$ defined and nonzero, $K_x=\mathbb Q(\sqrt{F(x)})$ is quadratic and
$$
r_{K_x}(S_{K_x})+d_{K_x}-\log R\ \ge\ \tfrac12(h-\log3).
$$

**Proof.** Write $F$ as a nonzero rational constant times powers of distinct primitive irreducible integral polynomials. Choose an interior factor $Q(t)$ (not $t$ or $t-1$) having odd exponent, possibly negative. There are arbitrarily large primes $p$ at which $Q$ has a simple root $r\in\{2,\ldots,p-1\}$, and at which all other factors are nonzero at $r$. For completeness, Schur's elementary prime-divisor argument supplies infinitely many primes dividing a nonzero value of $Q$: if $A=Q(0)\ne0$, then $Q(Az)/A$ is a nonconstant integer polynomial of constant term 1. Given a finite list of primes, evaluate at sufficiently large multiples of their product to obtain an integer of absolute value greater than 1 and congruent to 1 at each listed prime. A new prime divisor also divides a value of $Q$. Exclude the finitely many primes dividing the leading coefficients, discriminant, pairwise resultants, $Q(0)Q(1)$ or the constant of $F$. This ensures the asserted root conditions.

Take the two rationals $r/(p+1)$ and $r/(2p+1)$. Both reduce to $r$ mod $p$ and their difference has exact valuation 1. Since $Q'(r)$ is a unit, their $Q$-values differ by an element of exact valuation 1, so at least one of the values has valuation exactly 1 (a zero value counts as infinite valuation). Choose that rational and reduce it to $a/c$; it lies strictly between 0 and 1, $p\nmid abc$ because its reduction avoids the punctures, and $c\le2p+1\le3p$. All other factors are units at this rational, so $v_p(F(a/c))$ is odd. Thus the quadratic extension is ramified at the new odd prime $p$. AP8a gives cost at least $\frac12\log p\ge\frac12(h-\log3)$. As $p$ tends to infinity the selected reduced rationals have unbounded height: each fixed rational with $F$ defined and nonzero has only finitely many odd valuations. QED.

Combined with AP7a, this shows a dichotomy for **any fixed quadratic section cover**: a section unramified over the original open curve is torsion; otherwise direct specialization and charging the new base discriminant cannot meet arbitrary epsilon-height loss uniformly. It does not show that there are no favorable individual specializations or no tuple-dependent families.

## AP8c. The same obstruction for a fixed finite library of quadratic covers

Let $F_1,\ldots,F_N$ be a fixed nonempty finite family, each satisfying the AP8b branch hypothesis. There are infinitely many common primitive positive triples on which **every** $K_i=\mathbb Q(\sqrt{F_i(a/c)})$ is quadratic and the direct net cost for each is at least
$$
\frac{h}{2N}-\frac12\log2-\frac{\log(N+2)}{2N}.
$$
In particular selecting the least costly cover from a fixed finite library of such covers is not an arbitrary-epsilon solution.

**Proof.** Choose an odd-exponent interior irreducible factor $Q_i$ for each $F_i$. Let $L/\mathbb Q$ be a finite Galois splitting field of their product. The ordinary Chebotarev density theorem implies that the number of completely split primes in $(T,2T)$ tends to infinity with $T$ (the asymptotic count to $T$ is $\operatorname{Li}(T)/[L:\mathbb Q]$). For large $T$ choose distinct $p_1,\ldots,p_N$ in this interval, excluding all the fixed exceptional primes in AP8b for all covers, and requiring $p_i>N$. Choose a simple root $r_i\not\equiv0,1$ of $Q_i$ mod $p_i$; complete splitting ensures existence.

Put $M=\prod_i p_i$ and $c_0=(N+1)M+1$. By the Chinese remainder theorem choose $0<a_0<M$ with $a_0\equiv r_i\pmod{p_i}$ for every $i$. For $k=0,\ldots,N$, the positive rational $x_k=(a_0+kM)/c_0$ lies in $(0,1)$, reduces to $r_i$ mod $p_i$, and its numerator changes by exact $p_i$-valuation 1 at each step. The nonzero derivative of $Q_i$ means that at most one $k$ in this range has $Q_i(x_k)\equiv0\bmod p_i^2$; other factors remain units. Avoid the at most $N$ excluded choices across all $i$. For the resulting $k$ reduce $x_k=a/c$. At every $p_i$ the corresponding $F_i(x_k)$ has odd valuation, and $p_i\notin S_0$. Thus the $i$-th cost is at least $\frac12\log p_i>\frac12\log T$. Also $h\le\log c_0\le N\log(2T)+\log(N+2)$. The stated bound follows, and unbounded heights follow as in AP8b. QED.

This uses unconditional Chebotarev only for a fixed field and fixed library (not an effective uniform-in-$N$ prime search). See, e.g., the classical asymptotic recalled in Thorner–Zaman, *A unified and improved Chebotarev density theorem*, [arXiv:1803.02823](https://arxiv.org/abs/1803.02823), Introduction. Covers without interior ramification can be removed from a library of genuinely nontrivial point extensions, by AP7a. A library growing with the requested precision, nonquadratic covers, derived descent and other geometries are not excluded by AP8c.

## AP9. Direct quadratic descent and the cup-square obstruction

For AP7b there is a direct $\mathbb Q$-object, rather than a section defined over an auxiliary field. More generally if $P\in E_x(K)$ satisfies $\sigma(P)=-P$ for the quadratic involution of $K=\mathbb Q(\sqrt F)$, it corresponds to a rational point $P^{(F)}$ of the quadratic twist $E_x^{(F)}$. For the displayed point and $F=2(2-x)$ one may use the equation $Y^2=Fz(z-1)(z-x)$, point $(2,F)$, and the isomorphism $Y\mapsto Y/\sqrt F$ over $K$. Its 1-motive is defined over $\mathbb Q$ and has a nonzero rational Kummer extension on the specializations verified above. For a fixed prime $\ell$ put $V=V_\ell E_x$ (covariant Tate module tensored with $\mathbb Q_\ell$) and let $\chi$ be the quadratic character. The coefficient module of its extension is $W=V\otimes\chi$.

This direct descent avoids paying the full base discriminant as such, but introduces new ramification in the coefficient representation. At an odd prime $q\notin S_0$ with $v_q(F)$ odd, the original $E_x$ has good reduction, so for $\ell\ne q$ the inertia action on $V$ is trivial (good reduction criterion), whereas $\chi$ is ramified quadratic and tame. Inertia acts by $-1$ on $W$ and its Artin conductor exponent is 2. Thus charging reduced support for the twist itself adds $\log q$. This does not imply the same cost for a hypothetical descended even tensor operation: $W^{\otimes2}\cong V^{\otimes2}$ since $\chi^2=1$.

The simplest proposed weight-changing cancellation, however, fails. For any continuous Galois 1-cocycle $z:G\to W$ representing a class $\kappa$, the projection of $\kappa\smile\kappa$ to $H^2(G,\operatorname{Sym}^2 W)$ is zero. Indeed use the continuous 1-cochain $g\mapsto z(g)^{\odot2}$ in the symmetric square. The cocycle equation $z(gh)=z(g)+g z(h)$ gives
$$
d(z^{\odot2})(g,h)
=-2z(g)\odot g z(h),
$$
so the symmetric cup-square is the coboundary of $-\tfrac12 z^{\odot2}$. This works over every characteristic-zero coefficient field, including $\mathbb Q_2$; no claim of integral half-division is made. The other summand is $\bigwedge^2W\cong\bigwedge^2 V=\mathbb Q_\ell(1)$ by the Weil pairing, hence Tate rather than the desired symmetric elliptic Hodge component.

In AP7b the geometric generic section space tensored with $\mathbb Q$ has rank one; therefore any two point classes from this *same family* are rationally proportional modulo torsion, and the symmetric projection of their cup product also vanishes. The point relations specialize wherever the elliptic curve is smooth, by properness and the group law; arbitrary extra points on specialized fibers are not included. The argument does not assert that cups of two genuinely independent classes vanish. Nor does it rule out other higher/filtered operations, mixed elliptic–Tate regulator classes or Frobenius-dependent descent. It only eliminates the single-point ordinary cup-square as a nonzero weight-two bridge.

## Exact remaining tasks and interpretation

AP6 gives an independently norm-controlled local graded Frobenius modification, and AP7b gives a genuine nonzero elliptic extension, but there is **no map between them** in the required global comparison category. AP8 is a quantitative obstruction, not the desired sublinear upper bound; it identifies a linear loss in direct quadratic-cover globalization, even after accounting for all original-prime compensation. AP9 shows why removing the quadratic character by an ordinary cup-square does not yield the sought symmetric extension. None of these establishes any AP4 map, an absolute Tate modification, or a new inequality for abc.

The next concrete candidate should use either an independently controlled class involving at least two genuinely independent elliptic extension directions (AP7a imposes an interior ramification budget for each), or a different relative/derived elliptic regulator not reducible to the marked-point rank or the symmetric cup-square. One must construct the operation on the original rational base and control the new conductor and metric losses rather than merely pass to a cover. For every candidate test the $a=1$ and high-prime-power sequences above, and the Bright exceptional families of AP3c; no upper bound along the latter is claimed here. The exact globalization estimates remain open.

All new calculations in this note are independent of any abc/Vojta-type assertion. For finite exact tests and limitations see [CP-C02](../../checkpoints/F0-5c-C02-period-transport.md).
