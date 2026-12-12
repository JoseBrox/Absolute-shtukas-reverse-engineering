# Audit of the analytic reduction and a conditional transfer

The source is OpenAI, *The extended Riemann hypothesis for Dedekind zeta functions*, release pinned by [history](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026). I read the 145-page version, SHA-256 `95af7eae4661b66b4a4b2e21ca84f96dcb7558a5cde6b7ef7611898bea903ac1`. I treat its main statement as a hypothesis throughout this note. The analytic part uses ordinary complex analytic theory of finite-order Hecke characters.

## Scope of the claim

Theorem 1.1 on p. 1 quantifies over every number field. Together with the classical continuation, simple pole of nonzero residue at 1 and zero-free edge for Dedekind zeta, this is precisely the proposition in `ExtendedRiemannHypothesis.lean`. In one direction take the entire extension of $(s-1)\zeta_F(s)$, with value at 1 equal to the residue. In the reverse direction the identity theorem identifies the stated entire function on the whole plane. The local bundle has `theorem statement : Statement := sorry`. No machine proof follows from that file. Proposition 3.4 on p. 21 permits reduction to Galois fields over the rationals. It does not require the Dedekind quotient conjecture for arbitrary extensions. The extension from a field to its normal closure is Galois.

Corollary 1.2 on pp. 1 and 142 gives the strip location of **zeros and poles** of Artin L-functions, including over arbitrary number fields. This is strictly less information than asserted in `ArtinHolomorphy.lean`, which asks for an entire function realizing the Euler product of every nontrivial irreducible actual representation. In particular it leaves open poles on the line. Likewise it supplies no order comparison needed for the two quotients in `DedekindConjecture.lean`.

## Independent checks of §§3.1–3.6

* On pp. 20–22, $F_C=1_C/|C|$ has mean $1/d$ for $d=|G|$. Counting the $d$ homomorphisms of the residue algebra to an algebraic closure, or directly counting centralizer cosets, gives (3.3) with the inverse of the automorphism acting on the signal. For $g\in C, U=\langle g\rangle$, the conjugate character coefficient in the induced-character expansion is essential. The residue at $\rho$ is $-d^{-1}\sum_{\chi\in\widehat U}\overline{\chi(g)}\operatorname{ord}_\rho L_\chi$. The p. 22 display has the conjugation. Each order on the cyclic subgroup is nonnegative, their sum is $m_K(\rho)$, and the class $1$ gives $-m_K(\rho)/d$. For a real $0<\rho<1$ the weighted sum of residues is zero because $\zeta_{\mathbf Q}(\rho)\ne0$. This forces a positive residue in another class. This sign explains why the obstruction in §3 is an excess for a variable conjugacy class, whereas PL1 uses a smooth split-prime statistic with a different Mellin kernel.
* In (3.8) on pp. 22–23 the Mellin variable is shifted by one. The pole of the logarithmic derivative at zero therefore contributes at $z=-1$. On the new line $z=-3/2+it$, the dual absolutely convergent line has real part $3/2$. The Gaussian transform and compact smooth transforms permit the indicated shifts through heights separated polynomially from zeros. The prime powers at bad primes remain in the identity.
* For Lemma 3.5 on pp. 23–24, writing $T=\log X$ and $w=1-\log s/T$ gives the real exponent $(\beta-1)w+c((1-\beta)^2-\gamma^2)/2$. Ties of the affine functions of $c$ at $w=1$ occur identically only for a conjugate pair or the same zero. The Gaussian term makes high ordinates negligible uniformly on a neighborhood of 1, so a maximal rightmost real part is unnecessary. The interval-transform factor is nonzero as its argument has negative real part. Nonreal maximizers yield a cosine on the log scale with fixed positive interval lengths and gaps. Taking $c$ small enough for both tests works even for small $\delta$. The Gaussian truncation tail is exponentially small because $R^2/(2cT)=(\xi^2 a^2/(18c)+o(1))T$. The convolution still sums to one on every orbit modulo the period. Omitting powers costs $O(X^{-1/2}m^\xi\log^2 X)$, and replacing $1/p$ by $(p-1)/p^2$ costs $O(X^{-1}m^{2\xi}\log X)$. Both are little-oh of $X^{-1/2+7\delta}$.
* In §3.4 on pp. 24–25, the separation within each half-period group is at least $X^{-1}m^{-2\xi}\gg m^{-8}$. At a fixed dilation the membership event depends on a bounded number of neighboring mesh variables, disjoint within each group. Trimming twice costs $O(m^{-12}/m^{-8})$ in probability for each point and permits the net-to-interval passage. With $D=m^{-1+\xi}$, $M=O(\log m)$, $\sum w_p=O(\log^2m)$, $\max w_p=O(m^{2\xi}\log m/X)$, the exponent in Hoeffding is at least a constant times $X/(m^2\log^5m)$. It dominates the polynomial net's logarithm because $X/m^2\asymp X^{2\delta}$. The slack is valid since $D/X^{-1/2+7\delta}\ll X^{-6\delta+a\xi}$. This randomization proves existence for a *single* common band for all tested dilations.
* On p. 26 averaging in the dilation smooths even a merely measurable set. The inferred error is multiplied by $|E|_{\log}$, as shown in the rendered (3.1), p. 19. For §3.6 balancing uses weights one at real places and two at complex places. The principal split prime provides norm $q$, not $q^d$, hence the cost $(j/d)\log q+O_K(1)$. Rounding in an integral basis commutes with integral translations for the stated tie convention.
* I also checked Appendix A, pp. 142–144, conditional on its premise. The degree-one lift count contributes $|Z_G(g)|=\delta_C^{-1}$, exactly compensating the normalization. The bound $n_L\ll\log(2D_L)$ uses Minkowski. When $x<H_L^2$, the full count with a smooth majorant bounds the discarded terms because the inertia-invariant character sum is nonnegative even at ramified primes. When $x\ge H_L^2$, $n_L\log D_L\ll\sqrt x H_L$. These estimates support the stated absolute constants.

These checks do not address the tensor steps establishing the incompatible upper and lower bounds in §§4–20.

## Consequences for BN-10 and IR7 conditional on Theorem 1.1

Take a fixed splitting field $L/\mathbf Q$, group $G$ and complex representation $\rho$ with character $\chi$. Let $b=\dim\rho^G$, $\nu=|G|^{-1}\sum_g\chi(g^2)$, and $m_\gamma$ the signed order of the corrected completed function at $1/2+i\gamma$. Proposition 3.4 makes every strip singularity lie at a zero of $\zeta_L$. At a simple zero the lone nonzero irreducible order is positive and linear. Only multiple zeros can support adverse poles. No hypothesis about simultaneous simplicity is made.

Use the notation $P,W,w,C,E_T,D_T$ of IR7. Its signed explicit formula and the smoothed class estimate (3.8), applied at time $t/2$ with test $W(2\cdot)$ to $g\mapsto\chi(g^2)$, yield

$$
P(t)-\sum_\gamma m_\gamma w(1/2+i\gamma)e^{i\gamma t}
      =O_{\rho,W}((1+|t|)^2e^{-|t|/6}).
$$

Indeed, strip contributions there are $O(e^{-t/4})$, omitted higher powers on that scale cost $O((1+t)^2e^{-t/4})$, and the powers of exponent at least three in IR7 cost $O((1+t)^2e^{-t/6})$. The archimedean kernel on the positive ray decays at least as $e^{-t/2}$ by the digamma expansion. Bounded times can be absorbed in the implied constant. This gives an integrable and square-integrable error, uniform in time for each fixed representation.

It follows that $E_T,D_T^2=O_{\rho,W}(1/T)$ if the signed orders are nonnegative, in particular for any genuine sum of inductions of degree-one characters. In fact the positive series has absolutely summable coefficients and can be approximated uniformly by positive polynomials, leaving only this square-integrable error in the definition of $D_T$. The inequality $E_T\le D_T^2$ is unconditional. For arbitrary actual representations the exact negative-mass formula in IR7 still applies. At every fixed real $y$, the tapered transform satisfies

$$
Y_T(y)/T=m_y w(1/2+iy)+O_{\rho,W,y}(1/T)
$$

with zero order away from the support. All other frequencies are a positive distance from $y$, and their normalized Fejér tails are $O_y(T^{-2})$ by absolute summability.

### A finite first-prime recovery formula with exponential error

Here is a version that uses neither a frequency integral nor prime powers as input. Fix $0\le \eta\le1$ smooth, supported inside $(1/2,3/2)$, equal to one on $[3/4,5/4]$. Put

$$
g_T(t)=\eta(t/T)(2\pi T)^{-1/2}\exp(-(t-T)^2/(2T)),\qquad T\ge 1.
$$

For every fixed $y\in\mathbf R$, conditional on the same zero-location hypothesis,

$$
\begin{aligned}
 &b\int e^{(1/2-iy)t}g_T(t)\,dt
 -\sum_{p\text{ unramified}}\frac{\log p}{p^{1/2+iy}}
       \chi(\operatorname{Frob}_p)g_T(\log p)
 -\tfrac{\nu}{2}\mathbf 1_{y=0}
 \\ &\hspace{35mm}=m_y+O_{\rho,y,\eta}(e^{-cT})
\end{aligned}
$$

for some $c>0$ depending on the fixed data. The sum is finite. Thus every adverse pole produces a negative integer limit with an exponentially small error. There is no uniform zero-separation assumption, and the bound is not asserted uniformly for moving frequencies.

For the proof apply the positive-ray explicit formula in §1 of `sampled-prime-energy.md`, equation (7), with test $g_T(t)e^{-iyt}$. The gamma kernel and decaying pole term cost $O(e^{-T/4})$. The contribution of exponents at least three is $O(T^3 e^{-T/12})$ by bounding each unit interval as in IR7. At ramified primes the powers contribute $O_\rho(T e^{-T/4})$. For the unramified squares, the smoothed prime-power formula (3.8) applies to the class function $g\mapsto\chi(g^2)$, with log-norm test $u\mapsto g_T(2u)e^{-2iyu}$ and shift zero. Its pole term is $\nu\int g_T(t)e^{-iyt}\,dt/2$. Every other term is $O_{\rho,y,\eta}(T^A e^{-T/8})$ for a fixed $A$, since on the support $u\ge T/4$, and repeated integrations by parts give summable vertical decay on the shifted contours and over the line zeros. Removing the additional powers contributes $O(T^3 e^{-T/8})$. The normalized Gaussian transform in this main term differs from $\mathbf1_{y=0}$ by an exponentially small amount for each fixed $y$.

Finally, the transform of the uncut Gaussian on each signed line ordinate is $e^{i(\gamma-y)T}e^{-T(\gamma-y)^2/2}$. Its cutoff error is $O_{N,\eta}(e^{-T/64}(1+|\gamma-y|)^{-N})$ for each fixed $N$, by integration by parts on the tails where $|t-T|\ge T/4$. The polynomial absolute counting bound gives an exponentially small total error. The remaining Gaussian sum differs from $m_y$ by an exponentially small term by discreteness of the fixed divisor. The sign of the square correction follows by moving the prime-power terms to the same side as the leading prime sum.

The recovery formula isolates the remaining problem. Nonnegativity of these limits for all irreducible genuine characters and all $y$ would settle Artin holomorphy and signed positivity, once the claimed zero-location input is available. The formula itself gives no such sign. Local data alone do not suffice, as the virtual-character obstruction of `local-pole.md` demonstrates.
