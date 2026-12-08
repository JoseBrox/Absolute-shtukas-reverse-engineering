# AP14–AP16 — Full good-prime regulator, bad-component residues, and stable Hodge comparison

**Status:** AP14a uses a published integral syntomic comparison, with the hypotheses checked for the AP11 symbol. AP14b records its relative log-family consequence and a restricted explicit change-of-fiber calculation. AP15 computes residues on all components of specified split semistable models at odd bad primes. AP16 gives an actual all-place geometric Hodge-line comparison, including the dyadic stable metric. None of these identifies the arithmetic reduced-support target of AP4 or proves an abc inequality. Independent review and priority verification pending.

Notation: $x=a/c$, $s=1-x=b/c$, $h=\log c$, $S=\{p:p\mid abc\}$, and $E_x:y^2=z(z-1)(z-x)$. Retain the AP11 doubled Asakura symbol $\beta=2\{f,g\}$ on $C_x:v^2=u(1-u)(1-xu)$, with $f=(v+1-u)/(v-1+u)$, $g=(1-u)^2/(u^2(x-1))$, and $u=1/z,\ v=y/z^2$. The full computations below refer to that class, not to an arbitrary projected regulator.

## AP14a. Integral full Frobenius defect at every good prime, including supersingular primes

Let $p\notin S$ (so $p>2$), let $\mathcal E/\mathbb Z_p$ be the smooth projective cubic model, and put $\Lambda=H^1_{\rm dR}(\mathcal E/\mathbb Z_p)$, with the integral crystalline identification. Let $\phi$ be crystalline Frobenius of the special fiber on $\Lambda$. Write $\delta_p$ for the syntomic regulator in Asakura's normalization as a vector of $H^1_{\rm dR}(E_x/\mathbb Q_p)$ (sign convention immaterial to norms). Equivalently it is the full vector $e-\Phi(e)$ of the filtered Frobenius extension in AP11, with the twist $\Phi|_{H^1(2)}=p^{-2}\phi$; here $e$ is the unique $\mathrm{Fil}^0$ lift of 1 in the twisted extension. We do not define it by the ordinary unit-root quotient.

**Proposition.** $\delta_p\in\Lambda$. The comparison between the Frobenius-invariant and filtered splittings has correction
$$
z_p=(1-p^{-2}\phi)^{-1}\delta_p\in p\Lambda.
$$
Both estimates hold with no Hasse-invariant denominator and no ordinarity assumption, also at $p=3$ if it is good.

**Proof.** The relevant published integral input is Asakura–Miyatani, *Milnor K-theory, F-isocrystals and syntomic regulators*, J. Inst. Math. Jussieu 23 (2024), 1357–1415, [author version](https://arxiv.org/abs/2007.14255), Proposition 3.5, Lemmas 3.6, 3.10, 4.4 and Theorem 4.5 (preprint pp.24–25, 29–30, 35–36). The hypothesis in Proposition 3.5 is $r<p$; here $r=2$, and the relative log de Rham complex of a smooth proper curve has no terms in degree at least 2. Thus the syntomic group of the proper curve, relative to $(\operatorname{Spec}\mathbb Z_p,\mathrm{id})$, is integrally identified with its degree-one de Rham lattice: use the finite-level exact sequence and take the inverse limit using properness and the complete DVR assertion following Proposition 3.5. In this application the log structures are trivial. The absolute syntomic symbol of Lemma 4.4 maps to that relative group, and its rational comparison agrees with the rigid-syntomic regulator (equivalently the full $e-\Phi(e)$ by the comparison theorem, up to convention sign). The published theorem is an integral symbol comparison, not the ordinary hypergeometric formula of AP11c.

Check its input on the actual class. AP11a gives disjoint regular horizontal supports over $\mathbb Z_p$: the two roots of $xu^2-2u+1$ are finite étale and avoid the punctures since $x,1-x,2$ are units. The two sign choices are disjoint, and the remaining supports are the points at $u=0,1,\infty$. The complement of their union is affine (a complement of a relatively ample divisor on a projective curve), smooth, and the support is a relative normal crossing divisor. The functions are units there. The horizontal tame symbols of the doubled class are 1 as identities on those sections or finite étale divisors, not just at geometric generic points. Thus the doubled Milnor symbol belongs to the domain of Lemma 4.4, and its syntomic symbol is integral. One may base change to the Witt ring of the algebraic closure as in the regulator calculation; the relative de Rham lattice descends by faithful flatness, and the regulator for this rational class and the lift at the point is defined over $\mathbb Q_p$. The comparison in AP11c identifies the degree-two pushed class with $\beta$, so this is precisely the same full regulator. This proves $\delta_p\in\Lambda$. The good-prime result here does not require Fontaine–Laffaille restrictions stronger than the stated syntomic result.

The integral $2\times2$ crystalline matrix $\phi$ has determinant $p$ by the perfect cup pairing and the action on $H^2$. Consequently
$$
\det(p^2 I-\phi)=p^4-p^2\operatorname{tr}\phi+p\in p\mathbb Z_p^\times,\qquad
(1-p^{-2}\phi)^{-1}=p^2\frac{\operatorname{adj}(p^2 I-\phi)}{\det(p^2 I-\phi)}.
$$
All entries of the last matrix belong to $p\mathbb Z_p$. Finally $e-z_p$ is Frobenius invariant because $\Phi(e)=e-\delta_p$. The correction bound concerns this splitting difference, not a division by a unit-root eigenvector. QED.

In particular on the AP13 source $U_M=M^{-1}\mathbb Z\beta$, $M=\operatorname{lcm}_{p\mid abc}v_p(abc)$, the sum of the **positive** log norms of these full good-prime maps is at most $\log M=O(\sqrt{1+h})$, even when the ordinary unit-root projection is unavailable. The same holds for the splitting correction. There is no cost $O(\log p)$ at infinitely many good primes. This is a genuine strengthening of the CP-C03 globalization budget at all good places. The comparison targets are the actual local de Rham fibers, not yet a single rational map; good-prime integrality does not imply good-prime nonvanishing.

## AP14b. Relative log-family integrality and a controlled change-of-fiber transport

The hypergeometric covering family $(1-X^2)(1-Y^2)=s$ in AP11c is defined over the original rational base and has the explicit Ross-type Milnor symbol on it. Asakura 2023, §4.4, pp.431–432, around (4.25)–(4.28), constructs a log-smooth compactification over the base with the three punctures and verifies the hypotheses of Asakura–Miyatani §4.1 (horizontal sections transverse to regular reduced loci, relative normal crossings and multiplicities prime to $p$ for $p>2$). For each boundary chart use $T=s,1-s,1/s$, a base open retaining that cusp and excluding the other two, and the compatible Frobenius $T\mapsto T^p$ on its $p$-adic completion. Theorem 4.5 gives an integral vector for the full relative defect in the completed relative log de Rham lattice of this **covering family**. In the Gauss quotient the pushforward represents $\beta$ by AP11c; it may be transported rationally, or equipped with the lattice transported from the cover. No assertion identifying this transported lattice with every integral lattice on the original bad arithmetic fiber is made. This relative construction concerns the two different fibers at $T$ and $T^p$; the Frobenius lift fixing an ordinary good rational point cannot simply be used at $v_p(T)>0$, since its coefficient $T^{1-p}$ would not be integral.

Here is a separate explicit analytic transport calculation on the actual rank-three de Rham connection at the two multiplicative cusps. Untwist the common extension by writing it as $0\to H^1_{\rm dR}(E/X)\to V\to\mathcal O(-2)\to0$; the unique top-filtered lift of a fixed Tate basis is denoted $e$. Use the rational frame $e,\omega,\eta$ where $\omega=dz/y$, $\eta=z\,dz/y$ (the last a second-kind de Rham class). The geometric logarithmic vector field is $D=x(1-x)\partial_x$. The symbol calculation in AP11 and the formula $\nabla e=-d\log\beta$ in Asakura–Miyatani, Theorem 2.25, give
$$
\nabla_D e=-2x\omega,\quad
\nabla_D\omega=\tfrac{x}{2}\omega-\tfrac12\eta,\quad
\nabla_D\eta=\tfrac{x}{2}\omega-\tfrac{x}{2}\eta.
$$
For the two latter identities reduce the forms $\frac{1}{2(z-x)}\omega$ and $\frac{z}{2(z-x)}\omega$ modulo the exact differentials of $-z(z-1)/(x(x-1)y)$ and $-z(z-1)/((x-1)y)$, respectively. All signs use the order of the symbols and bases in AP11. Reversing the extension sign changes only the sign of the first formula.

In the coordinate $T=x$ or $T=1-x$ near its zero, $\nabla_{T\partial_T}$ has coefficients in $\mathbb Z_p[[T]]$ for odd $p$ and nilpotent residue of index at most 3. At $T=x=0$ it maps only $\omega$ to $-\eta/2$; at $T=1-x=0$ it maps $e$ to $2\omega$ and has square-zero restriction to $H^1$. These facts follow by dividing the three displayed identities by $1-x$ or by $-x$, respectively. In this paragraph the lattice is the displayed rational frame, and the computation does not need it to be the canonical integral log lattice at the boundary.

For any such system write its horizontal equation as $T Y'=B(T)Y$, $R=B(0)$, $R^3=0$. There is a fundamental solution $H(T)\exp(R\log_p T)$ with $H(0)=I$ and $H$ integral-valued on $v_p(T)=d>5/(p-1)$. Indeed solve
$$
(nI-\operatorname{ad}R)H_n=\sum_{i=1}^n B_i H_{n-i}.
$$
As $(\operatorname{ad}R)^5=0$, the inverse is the finite sum $\sum_{j=0}^4 (\operatorname{ad}R)^j/n^{j+1}$, and induction gives $v_p(H_n)\ge-5v_p(n!)$ entrywise. Thus $H(T)\in I+pM_3(\mathbb Z_p)$ on the asserted discs, with convergence there and an integral inverse. Use the Iwasawa branch $\log_p p=0$, whose value on any $\mathbb Q_p^\times$ is in $p\mathbb Z_p$ for odd $p$. The exponential is a polynomial of degree at most two with integral value and inverse. Hence horizontal comparison from $T_1$ to $T_2$ with both depths above the threshold is
$$
P(T_1,T_2)=H(T_2)\exp(R(\log_p T_2-\log_p T_1))H(T_1)^{-1},
$$
of operator norm one in both directions in the stated frame, with exact composition. This includes $T_2=T_1^p$ and every positive depth at $p\ge7$. It includes depths at least 3 at 3 and at least 2 at 5. It is not a family of fixed simultaneous off-leg evaluated jets.

**Remaining distinction:** the relative comparison $\Phi_T:V_{T^p}\to V_T$ must be composed with an actual transport and identified with the intrinsic semistable Frobenius/monodromy realization. On $H^1(2)$ its raw Frobenius includes $p^{-2}$, so an integral change of fiber alone does not imply an integral new extension defect. In particular a difference in the second-kind component of order merely $p$ may be magnified. The integral lattice identification, the divided Frobenius on these components, and the comparison with the canonical Hyodo–Kato splitting at a ramified bad specialization are not proved by the analytic formula. At the third cusp a tame quadratic change of geometric chart is necessary, and at 2 there is no assertion of the above integral transport. AP15 now treats the full odd-prime residue vectors independently of that missing comparison.

## AP15. Residue divisors on every component of the split semistable model at odd bad primes

Work over an odd residue characteristic, after a finite unramified extension splitting the node when required; at $p\mid c$ also allow the local tame quadratic extension adjoining $\sqrt{x}$, with normalized valuations divided by its ramification index. These are local computations, not a ground-field change in AP4. A node with formal equation $XY=\pi^{2d}\epsilon$ (unit $\epsilon$, uniformizer $\pi$) has the split minimal resolution of the $I_{2d}$ fiber. Its exceptional components are indexed by $i=1,\ldots,2d-1$, with $v(X)=i,\ v(Y)=2d-i$, and rational parameter $r_i=X/\pi^i$ on the normalization (coordinate up to a unit). This is the standard resolution of the surface singularity $XY=\pi^n$: the consecutive charts $X/\pi^i,\ Y/\pi^{n-i-1}$ with product $\pi$ give the chain, and the two ends meet the strict transform of the original nodal cubic. We use divisorial valuations at the generic points; each $r_i$ is transcendental in its residue field, so equality of leading terms at finitely many closed points does not imply extra generic cancellation.

**Case $p\mid b$.** Write $d=v(s)>0$ (after the unramified splitting extension). The cubic $C_x$ is integral with node $u=1$. Put $t=1-u$, $W=v/\sqrt{ux}$ near the node (the unit square root exists with residue 1), and $\lambda=s/x$. Then
$$
W^2=t(t+\lambda),\qquad X=2t+\lambda+2W,\quad Y=2t+\lambda-2W,\qquad XY=\lambda^2.
$$
The strict transform of the original component has residue divisor $2d([1]-[-1])$ by AP12, using $v/(1-u)$ as coordinate. On each exceptional component the residue divisor of $\beta$ is
$$
\boxed{2d([r_i=0]-[r_i=\infty]).}
$$
In particular no additional depth divisions indexed by the component or by $2i$ are needed.

For the proof first take $i<d$. The leading term of $t$ and of $W$ is $X/4$, so $v(t)=v(W)=i$ and $v(v+t)=i$ (here the first $v(\ )$ denotes valuation). The identity
$$
(v+t)(v-t)=t(s(1-2t)-xt^2)
$$
gives $v(v-t)=\min(d,2i)$ by generic noncancellation even when $2i=d$. Also $g=-t^2/((1-t)^2s)$. Thus $v(f)=i-\min(d,2i)$ and $v(g)=2i-d$. Use $\partial\{f,g\}=(-1)^{v(f)v(g)}f^{v(g)}/g^{v(f)}$. If $2i<d$, the unit-part residues of $f,g$ are constants times $r_i^{-1},r_i^2$; the tame-symbol exponent of $r_i$ is $-(2i-d)+2i=d$. If $2i>d$, they are constants times $r_i,r_i^2$; the exponent is $(2i-d)-2(i-d)=d$. If $2i=d$, the exponent of $f$ in the tame symbol is zero and $v(f)=-i$, so the same exponent is $2i=d$, even though the residue of $f$ is not a monomial. If $i=d$, let $\lambda_0=\lambda/\pi^d$ (a unit). Then $\bar f=(r_i-\bar\lambda_0)/(\bar\lambda_0-\bar\lambda_0^2/r_i)=r_i/\bar\lambda_0$, $v(g)=d$, $v(f)=0$, giving exponent $d$ again. For $i>d$, interchange $X,Y$ (which changes the sign of $W,v$ and inverts $f$), and then use $Y/\pi^{2d-i}=\epsilon/r_i$ to recover the same exponent in $r_i$. Doubling the symbol gives $2d$. The constants may be nontrivial finite-field units; the claim is about residue **divisors**, not that the whole tame symbol has been made equal to a prescribed function including its constant. This is precisely the primitive-node divisor used for the AP13 saturation.

**Case $p\mid a$.** In the $z,y$ equation,
$$
f=\frac{y+z^2-z}{y-z^2+z},\qquad g=\frac{(z-1)^2}{x-1}.
$$
The node is at $z=0$, and $g$ is a unit with constant residue $-1$ on every exceptional component. Set $W=y/\sqrt{z-1}$ over a splitting unramified extension; $W^2=z(z-x)$ and $X=2z-x+2W$, $Y=2z-x-2W$ give $XY=x^2$. On the component with index $i$, both $z,W$ have valuation $j=\min(i,2d-i,d)$, $d=v(x)$. For $i\ne d$, $W/z$ reduces to $\pm1$, and $y/z$ to $\pm\sqrt{-1}$, which cannot equal $\pm1$ in odd characteristic. For $i=d$ the ratio is a nonconstant rational function of the component parameter, so cannot equal either constant identically. Thus $f$ and $g$ have valuation zero on all exceptional components; the same holds generically on the strict transform. Every vertical tame symbol is 1.

**Case $p\mid c$.** In a local extension containing $\sqrt{x}$ write $\lambda=1/x$, $w=v/\sqrt{x}$, so $w^2=u(u-1)(u-\lambda)$ with integral split semistable model after unramified splitting. Put $d=v(\lambda)$ in its integer valuation; $d$ is even because $x$ is a square. The same node calculation as in the previous case gives $v(u)=v(w)=j=\min(i,2d-i,d)$ on each exceptional component. Now $v(v)=j-d/2$, $1-u$ is a unit and $v(g)=d-2j$. If $j<d/2$, $v$ dominates $1-u$ and $\bar f=1$. If $j>d/2$, the latter dominates and $\bar f=-1$. If $j=d/2$, the leading ratio is nonconstant at the generic point, hence $v(f)=0$ and $v(g)=0$. In all cases $v(f)=0$ and the doubled tame symbol is 1. On the strict transform $w,u,1-u$ are generically units, so $v(v)=-d/2$, $\bar f=1$, and the tame symbol is again 1. This is a statement on the semistable model after the indicated local tame extension, not a calculation on the additive $I^*$ minimal regular model before that extension.

In summary the nontrivial residue divisors at odd primes on these semistable models are supported only in the $b$-cusp channel. The entire vector at $p\mid b$ is $2v_p(b)$ times a primitive signed vector of node divisors, one per component (in particular the same AP13 denominator $M_b$ suffices for every component). The number of components is $2d$; thus in the orthonormal divisor-coordinate convention a collected vector over all odd $p\mid b$ has squared norm $\sum_p 8d^3$, bounded by $8(h/\log2)^3$. Its total positive log norm on $U_{M_b}$ is $O(\sqrt{1+h}+\log(2+h))$, independently of the arithmetic target. The rank of the collected image of the single rational class remains one. This calculation does not assert an integral log-syntomic lift on the bad arithmetic fiber or control the unit constants, horizontal collisions at 2, or monodromy. Wild component residues at 2 remain open.

## AP16. Actual nonzero filtered operation and exact stable Hodge metric on the rational point

The base curve is $X=\mathbb P^1\setminus\{0,1,\infty\}$; distinguish its logarithmic cotangent line $J=\Omega^1_{\mathbb P^1}(\log\{0,1,\infty\})|_x$ with AP2 metric from the AP4 reduced-support benchmark $\mathcal B_{\mathbb Q,S}$. In its frame $\alpha=dx/(x(1-x))$, $J$ has degree $h$ and finite frame norm $\min(1,|x|_p^{-1})$. The elliptic Hodge line $L$ has frame $\omega=dz/y$ and stable metrics of AP4. On the family the Gauss–Manin Higgs component $\theta:L\to (H/L)\otimes J$ is the projection of $\nabla\omega$, so AP14b gives
$$
\theta(\omega)=-\tfrac12\bar\eta\otimes\alpha.
$$
Polarization identifies $H/L=L^{-1}$ (up to a fixed Tate convention); the cup pairing of $\omega$ and $\eta$ is $\pm4$ under the algebraic trace convention. For example at infinity use a uniformizer with $z\sim t^{-2}$ and $\omega\sim-2dt$; $\eta$ has double pole with leading term $-2dt/t^2$, and the residue of a local primitive of $\omega$ times $\eta$ is 4. The residue formula for cup of second-kind differentials gives the claimed constant (sign convention immaterial). Thus the actual morphism of lines
$$
\Theta:L^{\otimes2}\longrightarrow J,\qquad \omega^2\longmapsto\pm2\alpha
$$
is nonzero on every rational fiber. AP14b's other filtered component sends the top Tate lift to $-2x\omega\otimes\alpha$, also nonzero. These are genuine weight/filtration-changing geometric operations on the original rational base, with no auxiliary discriminant. Pullback here means taking the fiber of the **geometric** Higgs morphism, not taking the vanished ordinary differential of $\mathbb Q/\mathbb Q$.

**Exact finite norms, including at the wild prime.** The stable norm of $\omega$ is computed without choosing a global semistable extension. The discriminant with respect to $\omega=2\,dz/(2y)$ is $\Delta_\omega=2^{-8}x^2(1-x)^2$. Over a semistable extension the minimal discriminant valuation is $\delta_{\rm st}=\max(0,-v_p(j(E_x)))$ in the normalized valuation (multiplicative reduction by the Tate curve, good reduction otherwise). If $\omega=\lambda\omega_{\min}$, then $\Delta_\omega=\lambda^{-12}\Delta_{\min}$. Consequently
$$
-\log_p\|\omega\|_p=\frac{\delta_{\rm st}-v_p(\Delta_\omega)}{12}
=\frac12v_p(c)+\mathbf1_{p=2}\frac{\max(0,8-2v_2(abc))}{12}.
$$
The $\log_p$ on the left denotes the real base-$p$ logarithm. The formula follows from $j=256(a^2+ab+b^2)^3/(a^2b^2c^2)$ and coprimality of $a^2+ab+b^2$ to $abc$. It is exact for all primes, including potential good or wildly potentially semistable reduction at 2, using AP4's stable normalized metric. The extra dyadic term belongs to $[0,1/2]$. It follows that $\|\Theta\|_p=1$ for every odd prime, and $1/2\le\|\Theta\|_2\le1$. This deals with the **stable Hodge metric** at 2, not with the regulator's wild vertical residues or crystalline extension there.

**Independent complex estimate.** On $0<x<1$ the two real/imaginary elliptic periods of $\omega$ have absolute values fixed multiples of $K(x),K(1-x)$, where $K(t)=\int_0^{\pi/2}(1-t\sin^2 u)^{-1/2}du$. Integrate between consecutive branch points using $z=x\sin^2 u$ and its complementary reflected substitution; the two cycles give the usual symplectic period basis. By the Riemann bilinear relation, $\|\omega\|_\infty^2=C K(x)K(1-x)$ for a fixed positive convention constant $C$. Both integrals are at least $\pi/2$. When $t\le1/2$ the integral is bounded by an absolute constant; for $t\ge1/2$ bound near the endpoint by a constant times $\int_0^{\pi/2}((1-t)+u^2)^{-1/2}du=O(1+|\log(1-t)|)$. Since $\min(x,1-x)\ge1/c$, their product is bounded by $C'(1+h)$. Therefore the absolute log norm of $\Theta$ at infinity is $O(\log(2+h))$ and both directions of this line comparison have all-place positive log norm $O(\log(2+h))$. This is an independently calculated metric comparison and recovers AP4a. It is **not** an estimate into $\mathcal B_{\mathbb Q,S}$: replacing the degree-$h$ line $J$ by the degree-$\log R$ line is the missing arithmetic comparison. A rational isomorphism $J\to\mathcal B$ has signed sum of log norms exactly $h-\log R$, by the product formula. No geometric connection calculation here bounds this deficit.

The full good-prime estimate AP14a, the complete odd semistable residue-divisor calculation AP15 and the geometric stable comparison AP16 are independent positive advances. They do not prove an all-place regulator map to the AP4 target. See [CP-C04](../../checkpoints/F0-5c-C04-multiplicity.md) and [AP17–AP18](08-filtered-multiplicity.md) for the high-rank test and remaining tasks.
