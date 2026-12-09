# RA145–148. Integral entropy digits, Bregman descent, the central lift, and triangular Hecke markings

Continuation of [RA141–144](48-entropy-mark-and-primitive-kummer-frame.md) and RA64. E-019 / CP-E17. These theorems deliberately separate actual integral scalar Kummer data, analytic families, rational specialization, and higher elliptic coefficients. No identification of the original supported filtered trace is assumed.

## RA145. The all-place scalar order, including the missing dyadic finite-entropy formula

Keep $x=a/c$ for a primitive triple with all three channels active. Put
\[
 E_p=c^{-1}\kappa_p(a^ab^b/c^c),\qquad H_p=x\log_p x+(1-x)\log_p(1-x).
\]
In $H^1(\mathbb Q_p,\mathbb Q_p(1))$ the torsion-free integral Kummer lattice is exactly $\mathbb Z_p\oplus p^{\epsilon_p}\mathbb Z_p$ in valuation/log coordinates, where $\epsilon_p=1$ for odd $p$ and 2 at two. This follows from the actual decomposition of $\mathbb Q_p^\times$ into its valuation, torsion and principal units, and the isometric log on the latter. For a rational vector in this lattice tensored with $\mathbb Q_p$, write its content for the greatest integer $s$ such that it belongs to $p^s$ times the lattice (allow $s<0$). This is an integral-image invariant, not just a logarithm order.

**Exact local content of the normalized entropy.** For $p\mid abc$, let $d=v_p(abc)$, and say numerator if $p\mid ab$, denominator if $p\mid c$.

* For odd $p$: numerator content $d-1$, denominator content $-1$.
* For $p=2,d\ge2$: numerator content $d-2$, denominator content $-2$.
* For $p=2,d=1$: in the signed relation of RA2 write $A/B=2w$ and $r=v_2(1+w)$. If $r=1$, the numerator content is 0 and the denominator content is $-1$. If $r\ge2$, they are respectively 1 and 0, even when the log has much larger order.

Proof: valuation of the rational Kummer coordinate is $x d$ or $(1-x)d$ on numerator contact and $-d$ on denominator contact. As a $p$-adic number its order is $d+v_p(d)$ or $v_p(d)$. RA2 gives $v_p(H_p)=d-v_p(c)$ on odd or deep dyadic contact, and $2r-v_2(c)$ at shallow two. Taking the minimum of the valuation-coordinate order and $v_p(H_p)-\epsilon_p$ proves the formulas. The formula with infinite $r$ uses the valuation coordinate and still holds in the signed local model. On the positive three-active input the rational $U$ is not a power of $p$ (all three disjoint supports are nonempty), so its Iwasawa log is nonzero at every $p$: a positive rational in the kernel of the log belongs to $p^\mathbb Z$ by the local torsion decomposition. At $p\nmid abc$ the content is $v_p(H_p)-\epsilon_p\ge0$, with no uniform upper bound asserted. At off-coefficient places $r\ne\ell$ the rational Kummer line is the valuation line, and its actual coordinate is $a v_r(a)/c+bv_r(b)/c-v_r(c)$. Taking their integral conditions simultaneously yields RA141's global denominator, not the much smaller denominator in the coefficient-completion test. In particular at a deep denominator contact the coefficient-completion cost is just one or two digits even though the global normalization costs essentially $\log c$. All these claims concern ordinary Kummer cohomology; corrected elliptic dyadic depth and thick prismatic support are separate.

### Exact corrected finite entropy for partitions and all higher scalar digits

For a partition $u_1+\cdots+u_t=1$ with $u_i\in\mathbb Z_p$ (zero terms permitted, with $0\log0=0$), put $H_p=\sum u_i\log_p u_i$. For odd $p$ define the integer-valued Fermat difference $\delta_p(u)=(u-u^p)/p$. Then
\[
 \frac{H_p}{p}\equiv\sum_i u_i^{p-1}\delta_p(u_i)\pmod p.
\]
For a unit, $\log_p u/p\equiv-(u^{p-1}-1)/p\bmod p$ by applying the principal logarithm to $u^{p-1}$. For a nonunit the left contribution vanishes modulo $p$ and the factor $u^{p-1}$ kills its possibly nonzero boundary digit. Thus, writing the classical divided multinomial $\mathcal C_p=(1-\sum_i u_i^p)/p$, we obtain $\mathcal C_p-\sum_{p\mid u_i}u_i/p\bmod p$. This is precisely the required first-digit boundary correction; the factorized formula expresses it as a polynomial in the residue and first divided Fermat difference, without selecting cases. Leinster, *Entropy modulo a prime*, [arXiv:1903.06961v3, Prop. 8.2, printed p.22](https://arxiv.org/abs/1903.06961v3), identifies the classical divided multinomial with entropy of the residue partition. The correction here is to the logarithmic lift, not a change to that definition. In particular the uncorrected classical finite entropy cannot recover the local log at depth one: $x\equiv0\bmod p$ but $H_p(x)/p\equiv-x/p\not=0\bmod p$ when $v_p(x)=1$.

At two the correct first log digit is instead
\[
 \frac{H_2}{4}\equiv\sum_i \frac{u_i^4(u_i^2-1)}8\pmod2 .
\]
This is an integer-valued polynomial on $\mathbb Z_2$, not a polynomial with integral coefficients. For odd $u$, $u^2-1\in8\mathbb Z_2$ and $\log_2(u)/4=\log(u^2)/8\equiv(u^2-1)/8\bmod2$. For even $u$ the left term is even and the numerator of the right term has order at least four, so both reduce to zero. This applies in particular to binary partitions on the integral chart, even at shallow two. At a pole use the signed reciprocal chart and the exact transformation $H_p(1/x)=-H_p(x)/x$, not reduction of a nonintegral argument.

There is an all-precision scalar continuation. For nonzero $u\in\mathbb Z_p$ let $d=v_p(u)$ and $v=p^{-d}u$. Put $m_n=(p-1)p^n$ at odd $p$ and $m_n=2^n$ at two, $n\ge1$, and
\[
 F_{p,n}(u)=u\frac{v^{m_n}-1}{m_n},\qquad F_{p,n}(0)=0 .
\]
The torsion unit part of $v$ is killed by these exponents, so $v^{m_n}=\exp(m_n\log_p v)$. If $L=\log_p v\ne0$, its series gives
\[
 v_p(F_{p,n}(u)-uL)\ge d+n+2v_p(L)-v_p(2).
\]
Indeed the term of index $k\ge2$ has valuation $d+(k-1)n+k v_p(L)-v_p(k!)$, and these are all at least the displayed value by $v_p(k!)\le(k-1)/(p-1)$ and the principal log lower bound (with $k=2$ exact in the expression). If $L=0$, the equality is exact. Consequently $\sum_i F_{p,n}(u_i)$ approximates $H_p$ with error at least $n+2$ at odd $p$, $n+3$ at two, uniformly in the depths and number of terms. This is a finite-power, all-prime arithmetic formula on the normalized unit parts; it does not assert that the unit-part operation is a global algebraic function on the original thick support. Nor does it identify a second Witt ghost with a higher theta moment. The two Frobenius endpoints in C-021/AP128/GT40 remain separate.

## RA146. Exact Kummer specialization of the Bregman operation, and its algebraic descent obstruction

Use rational $x,y$ in $\mathbb Q\setminus\{0,1\}$ (positive probabilities for the real formula). Define in the rational multiplicative module
\[
 \mathscr B(y,x)=y[y/x]+(1-y)[(1-y)/(1-x)],
\]
and its actual rational Kummer realization at every coefficient $\ell$ by replacing brackets by $\kappa_\ell$. This realizes the log Bregman potential in the handoff; the rational weights are part of the mark.

**Integral specialization on the actual close chart.** Let $p=\ell$ and take $x,y\in\mathbb Q\cap\mathbb Z_p$ with $y/x$ and $(1-y)/(1-x)$ in $1+p\mathbb Z_p$ for odd $p$, in $1+4\mathbb Z_2$ at two. This includes RA64's rational selected-cusp close pairs in its specified ranges. Then the rational Kummer class $\mathscr B_p$ admits its actual integral representative
\[
 \kappa_p\left((y/x)^y\big((1-y)/(1-x)\big)^{1-y}\right)
   =\kappa_p\big(\exp B_p(y,x)\big)
 \quad\text{in }H^1(\mathbb Q_p,\mathbb Z_p(1)).
\]
Here the exponents on the left are the continuous $\mathbb Z_p$ powers of principal units, not algebraic choices of roots at other places. The principal-unit groups are torsion-free and their log and exponential are inverse; multiplication and $\mathbb Z_p$ powers commute with the finite Kummer maps (use the continuous completion). Thus equality is exact before rationalizing, at every finite level, not just equality of two logs up to roots of unity. This resolves the rational-vs-analytic scalar Kummer comparison on those specializations. It does not say that the rational coefficient class is globally integral at primes dividing the denominator of $y$.

On three rational points, direct prime-vector expansion gives the exact identity
\[
 \mathscr B(z,x)-\mathscr B(z,y)-\mathscr B(y,x)
       =(z-y)\big([y/(1-y)]-[x/(1-x)]\big).
\]
It holds in rational global Kummer cohomology at every coefficient and, on the same integral close chart with the ratios in the principal group, in the ordinary integral Kummer group by the preceding actual representative. The RA64 nonzero analytic curvature therefore has a rational arithmetic specialization, with its torsion factors determined on this chart; it is not an ordinary additive Čech two-cocycle proof or an assertion about the nonabelian elliptic curvature. For a rational partition of any length the same argument gives the grouping identity for $\mathscr E$ by expanding $[x_i y_{ij}]$, and its integral principal-unit realization whenever all the indicated exponentiations are in the stated domains.

**New obstruction (no ordinary algebraic Bregman family on the two-coordinate base).** Let $W$ be any nonempty algebraic open in the two-variable $(x,y)$ space over $\mathbb Q$ or $\mathbb Q_p$, excluding the punctures. Suppose its $\mathbb Q_p$-analytic points contain a nonempty open close chart of RA64's type, with the two coordinates locally independent. There is no class of ordinary rational étale $H^1(W,\mathbb Q_p(1))$ whose coefficient-completion logarithms at the classical rational $p$-adic points of that open are $B_p(y,x)$. This excludes in particular one algebraic weight-one Kummer local system giving RA64's actual analytic unit there.

Proof. Restrict to a principal Zariski open $W'=D(f)$ inside $W$ still meeting that analytic open; nonzero polynomials cannot vanish on a whole nonempty analytic two-dimensional open. Its coordinate ring is the localization of a polynomial UFD, so Pic is zero. Its units are constants times integer powers of the finitely many irreducible factors $f_j$ inverted there. By the finite Kummer sequence and inverse limit (the finite $H^0(\mu_{p^n})$ system is Mittag–Leffler), every integral degree-one class is given by the constant Kummer completion and these finite $\mathbb Z_p$ coefficients; after rationalization the coefficients lie in $\mathbb Q_p$. The constant part has constant local log. Therefore equality of the local logs would give on a nonempty analytic open
\[
 B_p(y,x)=C+\sum_j t_j\log_p f_j(x,y),\qquad t_j\in\mathbb Q_p .
\]
Its derivative in $y$ would be a rational function $R(x,y)=\sum_j t_j(\partial_y f_j)/f_j$. But $\partial_y B=\log_p(y/(1-y))-\log_p(x/(1-x))$, so $\partial_yR=1/[y(1-y)]$. Equality on the analytic open implies a rational-function identity. Over the field $\mathbb Q_p(x)$ the derivative of a rational function in $y$ has zero residue at $y=0$, whereas $dy/[y(1-y)]$ has residue 1. Contradiction. The RA64 annulus chart does have two locally independent coordinates: the Legendre inverse parameter $t(x)$ is analytic and its derivative is nonzero on the small cusp chart, and $u=t(y)/t(x)$. Rational pairs in these coordinates are dense in the resulting open of $\mathbb Q_p^2$. No algebraic identification of the full moduli product is used.

The same exclusion holds for a single algebraic Kummer unit on any finite algebraic extension of the two-variable function field, evaluated on even one analytic branch: the logarithmic derivative is algebraic, and its derivative would pull back $dy/[y(1-y)]$ on the algebraic curve over $\mathbb Q_p(x)$. At a point over $y=0$ its residue is the positive ramification index, while an exact algebraic differential has zero residue (expand in a local parameter in characteristic zero). The same proof holds for a finite constant linear combination of logs of algebraic functions. For an arbitrary rational étale class on a finite étale cover, if it realizes the pulled-back analytic class on the whole preimage of the open, transfer descends it up to multiplication by the degree, again impossible. We do not claim this last transfer argument when only one chosen branch of an arbitrary class is specified, nor exclude higher-dimensional bases with additional transcendental coordinates, analytic/syntomic or genuinely relative derived objects.

This is why the equality at each rational specialization cannot be promoted just by writing down a variable exponent as a horizontal algebraic coefficient. It is an obstruction independent of RA64's already known linear local inverse loss.

## RA147. A genuine central integral lift from the Steinberg relation, with its determinant loss

This is a nonabelian mixed-Tate arithmetic step beyond a mere scalar logarithm. It is **not** a lift of the original elliptic rank-30 or rank-31 translation diagram.

For $x=a/c$ let $A=\kappa_\ell(x)$ and $B=\kappa_\ell(1-x)$, in $H^1(G_{\mathbb Q,S},\mathbb Z_\ell(1))$ with $S$ containing the original primes, the coefficient prime and infinity. At every finite level $N=\ell^n$ the Steinberg cup $A\cup B$ vanishes integrally. For an explicit proof use the finite étale $S$-unit Kummer algebra $t^N=x$ (over the number field, unramified outside $S$), on which $A$ becomes zero and the norm of $1-t$ is $1-x$. The latter element is a unit outside $S$ in every component because its norm is a unit there and it is integral at those places. Corestriction of its Kummer class is $B$ by the norm compatibility, so the projection formula gives the vanishing. This works also at $\ell=2$ since $\ell$ is inverted outside $S$, and does not require the algebra to be connected. In continuous integral cohomology the cup still vanishes: the $H^1(G_{\mathbb Q,S},\mu_{\ell^n}^{\otimes2})$ groups are finite (restrict to a finite field containing the roots of unity and use the finite class group and finite-rank $S$-units, then inflation-restriction). Their inverse system is Mittag–Leffler, so the possible $\lim^1$ term in degree two vanishes. Equivalently one can take compatible cochain nullhomotopies using that exact sequence.

In fixed Tate bases let $\chi$ be the cyclotomic action. Choose integral inhomogeneous cocycles $A(g),B(g)$ and a central cochain $Z(g)$ of Tate weight two with
\[
 Z(gh)=Z(g)+\chi(g)^2 Z(h)+A(g)\chi(g)B(h).
\]
Such a cochain exists by the proved cup vanishing. The triple defines an actual unipotent upper triangular representation (the three graded coefficients are $\mathbb Z_\ell(2),\mathbb Z_\ell(1),\mathbb Z_\ell(0)$). Its central term is not set to zero; choices of nullhomotopy differ by degree-one central classes. The construction is an integral étale existence result; a particular common motivic/dilogarithmic Hodge normalization of $Z$ is not selected by this argument.

The entropy and odds variables are the change of adjacent cocycles
\[
 (E,L)=\big(xA+(1-x)B,\ A-B\big),\quad
 \det\begin{pmatrix}x&1-x\\1&-1\end{pmatrix}=-1.
\]
Consequently the rational entropy and odds pair has zero cup and retains the central Heisenberg commutator up to sign. This is stronger than the fact that their ordinary additive coboundary vanishes. Here is an explicit integral version: for the cleared pair $U=aA+bB$, $L=A-B$ use the group law
\[
 (u,v,z)(u',v',z')=(u+u',v+v',z+z'+uv')
\]
with its Tate actions on cochains. In alternating-center coordinates $z-uv/2$ the law adds the half alternating pairing. For a matrix $M$ on the two adjacent coordinates the center in these coordinates is multiplied by $\det M$. Return to the displayed group law to obtain, for the cleared matrix with determinant $-c$,
\[
 Z'=-c Z+\frac{a}{2} A^2-\frac b2 B^2+bAB .
\]
At odd $\ell$ this is integral and has the usual cross term $U(g)\chi(g)L(h)$. At two use the doubled central coordinate
\[
 Z''=-2c Z+a A^2-b B^2+2bAB
\]
with group law whose cross term is $2uv'$. This identity is a polynomial identity over the integers, equivariant for the Tate action. Thus it gives an actual all-level integral morphism into the stated doubled-center lattice, at most a fixed factor two of additional central normalization compared with the rational one. It does not assert that the undoubled formula is integral at two.

The two-row cleared coefficient matrix has Smith factors $(1,c)$ (one row contains $\pm1$); its rational inverse has exactly the denominator $c$ in the missing elementary direction. The central alternating map has the same determinant factor $c$, in addition to the stated fixed dyadic choice. These are exact coefficient-lattice costs on the abstract two-dimensional Kummer directions. Saturation of their actual evaluated classes may require separate accounting (RA141 for the entropy line), so these are not assertions about the whole elliptic coefficient. Normalization by $c$ preserves the rational determinant but cannot be treated as an integral comparison everywhere. The construction thus supplies a genuine arithmetic central lift and a nontrivial retained commutator, but only in a weight-two mixed-Tate coefficient. It does not close the weight-four supported comparison or remove the original two AP97 cup defects.

**Noncommutativity of the actual rational Galois image.** In this construction the adjacent Kummer classes are $\kappa(x)$ and $\kappa(1-x)$, for $x=a/c$ and $a,b>1$. Their independence over $\mathbb Q_\ell$ follows by taking valuations at primes dividing $a$ and $b$ separately. Let $G_1$ be the kernel of the cyclotomic character in $G_{\mathbb Q,S}$. Inflation–restriction and $H^1(\chi(G),\mathbb Q_\ell(1))=0$ imply that their restrictions remain independent on $G_1$. For the vanishing, the cyclotomic quotient is abelian and has an element acting by a scalar $t\ne1$; the central-element cocycle identity makes every cocycle a coboundary after division by $t-1$ in $\mathbb Q_\ell$. On $G_1$ the adjacent entries are additive homomorphisms, with image spanning the two-dimensional vector space. Thus two actual group elements have a nonzero alternating determinant of their adjacent coordinates. Their commutator in the lifted representation is nonzero in the center. The cleared change of adjacent coordinates multiplies this determinant by $-c$ (and the doubled central convention at two multiplies the center by a further two). This proves noncommutativity of the constructed arithmetic lift, not only noncommutativity of its abstract target group. It supplies no commutator identification with the discarded elliptic affine directions.

## RA148. The triangular elliptic marking reproduces the existing Hecke top loss

Audit Connes–Consani, *The Riemann-Roch strategy, Complex lift of the Scaling Site*, [arXiv:1805.10501v1](https://arxiv.org/abs/1805.10501), especially Theorem 6.2, Definition 6.3 and Proposition 6.3 (printed pp.56–57). Their triangular elliptic curve carries a pair $(\xi,\eta)$ of total Tate-module elements with $\xi\ne0$ and primitive character $\chi_E$ annihilating $\xi$ and satisfying $T(\chi_E)(\eta)=1$ after sign choice. The primitive character is a continuous character of the complex torus to $\mathbb R/\mathbb Z$, not a global algebraic group homomorphism to a Tate torus. An isogeny in their triangular category must preserve both marks; their Proposition 6.3 makes the character compatibility necessary. They explicitly warn that ordinary multiplication is not generally a triangular isogeny. We use only this actual geometry, not an asserted global arithmetic shtuka realization or an RH positivity result.

**Exact test on RA108's level-$P^2$ packet.** Fix a complex root $E=\mathbb C/\Lambda$ with $\Lambda=\mathbb Za+\mathbb Ze$, primitive character given by $\chi_E(a)=0,\chi_E(e)=1$ in the real linear lift. For clarity $a,e$ here are homology periods, not the integers of the triple. Let $C$ be a cyclic subgroup of order $P^2$, $P$ odd, and let $f:E\to E/C$ be the quotient. Write $j=\log_P|C\cap\ker\chi_E|$. Then:

* The pushed pair $(T(f)\xi,T(f)\eta)$ is triangular if and only if $j=2$.
* For general $j=0,1,2$ the primitive character of the target annihilating the pushed $\xi$ is the descended character whose real linear lift on the root is $P^{2-j}\chi_E$. Its evaluation on the pushed $\eta$ is **exactly $P^{2-j}$**, not one. Restoring unit evaluation changes the marked top by this index (it need not be possible to divide the whole $\eta$ integrally).
* In these normalized character frames the dual isogeny has top multiplier $P^j$ since $\widehat f f=[P^2]$. Thus RA108's normalized symmetric-power comparison $P^{-k}\operatorname{Sym}^k\widehat f$ has top multiplier $P^{k(j-1)}$, precisely RA109's top factor. This is an independent lattice interpretation, not a new cancellation of that factor.

Proof. The quotient lattice $\Lambda_C$ contains $\Lambda$ with index $P^2$. The character image of $C$ has order $P^{2-j}$ by the kernel-size formula. Hence the image of the real linear character on $\Lambda_C$ is $(1/P^{2-j})\mathbb Z$. Multiplication by $P^{2-j}$ gives a primitive integral character there; it annihilates the pushed $\xi$ and has the displayed evaluation on the pushed $\eta$. It is unique up to sign since the nonzero pushed $\xi$ has a one-dimensional primitive-character annihilator (as in Connes–Consani's Theorem 6.2; also follows by expressing a character as an integer linear form on the two periods). This proves the first two assertions. The third follows from the actual dual isogeny identity on the rank-one top quotient. On a compatible split Tate chart the same intersection calculation uses the cyclic subgroup's toric part, as already established arithmetically in RA108–109. We do not identify a fixed complex character with a globally horizontal arithmetic marking on all places.

The circle $\ker\chi_E$ contains exactly one cyclic subgroup of order $P^2$. Thus on a full RA108 frame the five distinct nonzero node kernels cannot all preserve a single triangular marking. Among all $P(P+1)$ cyclic subgroups the counts at $j=0,1,2$ are $P^2,P-1,1$: normalize primitive projective coordinates modulo $P^2$ as $(1,z)$ for all $z\bmod P^2$ and $(Pz,1)$ for $z\bmod P$, and use $j=\min(2,v_P(\text{second coordinate}))$. A family of primitive characters covering all such kernels by character-preserving arrows would require at least $P(P+1)$ choices of character, since each covers only one. Allowing the character to vary is possible in the topological geometry but no longer the same marked arrow. The full triangular pair cannot be defined as a fixed Galois-invariant total Tate pair over a finite number field: a nonzero invariant component would give compatible rational torsion points of arbitrarily high order at some prime, contrary to finite rational torsion (Mordell–Weil). Thus finite-level flags, or an appropriate descent object retaining the nontrivial character changes, are still needed.

This identifies exactly why the triangular framework is relevant and why its restricted isogenies cannot replace the transverse packet for free. It reinforces RA77/140 rather than providing a horizontal common-bottom descent. A natural next test is a relative category where these character changes are morphisms with their exact integral indices and retained coupled-divisor Gysin terms.

## Source and framework audit

The relevant pages of Connes's Witt paper (Thms 5.2–5.3, Lemma 7.1, Prop. 7.3) and Leinster's Prop. 8.2 were reread, including page images; the sign conventions and their hypotheses agree with the scalar lead. In particular $T\mapsto(a^{1/T}+b^{1/T})^T$ is a real positive-cone operation, not a Euclidean-isometric transported addition on a fixed complex metric. The real logistic Fenchel remainder is the same Bregman potential by elementary differentiation; no independent identification with the polarized Eisenstein regulator follows.

The Connes–Consani [Geometry of the scaling site](https://doi.org/10.1007/s00029-017-0313-y) is a relevant source for tropical prime-orbit divisors. No Riemann–Roch or positivity theorem from it is applied to our coefficient. The complex lift's cited triangular definitions and isogeny proposition were inspected directly for RA148. Scholze–Stefanich's [Geometry and Higher Category Theory, Lecture XIII, pp.117–118](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf) explicitly keeps Conjecture 13.7 open globally, and describes Tate-generated monoid motives at the underlying points; its restricted rational locus is not a global covering theorem. Any tensor Hodge realization preserving Tate objects cannot turn a Tate-generated category into the pure elliptic $H^1$ or its nontrivial symmetric powers: mixed Tate Hodge structures have only diagonal graded Hodge types, while these have off-diagonal types. Thus the scalar and Heisenberg constructions above need an enriched elliptic relative coefficient for the missing comparison. Lahoti–Manam, [Cohomology theories in the moduli of ring stacks, v3, Theorem 1.7.4 and Remark 1.7.7, pp.23–25](https://arxiv.org/abs/2510.09582v3), concerns the specified syntomification essential image over p-nilpotent bases and the indicated relative monoid-ring transmutation. No application of that theorem to arbitrary real semirings, Mon points or the original supported diagram is made here.

The logistic benchmark remains CB55–56 with its external provenance and pinned source, *Logistic Geometry and Large Primitive Sums*, [LogisticBounds.tex](https://github.com/ascendnoosphere/Stuff/blob/151aff3fdd08c14548ee192e51bea9e29ed6d2bb/Dec04/LogisticBounds.tex). In particular no positive linear deficit, exact leading units or equality between attained height and upper height parameter is inferred. The new scalar estimates above are either direct proofs or deductions from named actual project inputs. No external priority search beyond the stated sources or independent mathematical review is asserted.
