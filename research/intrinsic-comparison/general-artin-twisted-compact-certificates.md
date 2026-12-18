# Same-Euler-data criteria and conductor-uniform compact Artin order tests

**Status.** Classical Brauer/Hecke analytic properties, not Artin holomorphy or GRH, suffice for the identities. The global criterion is an equivalence with the precise regularized proposition, not a proof of its arithmetic premises. The finite rule takes a near-ordinate signed line/spacing certificate as input. The twist, shifted positive majorant, explicit logarithmic-height budget, and phase-free two-channel integer test generalize the earlier fixed-field A5 result. No efficiency claim, no new zero check, and no Lean replay.

## 1. The source comparison and arithmetic being moved

The original [M13623:7–14 at e4d4ff2](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M13623.lean#L7-L14) exposes regularized holomorphy, regularized Artin GRH, and announced irreducible holomorphy as different declarations. In Sutherland's pinned edition the [explicit GRH statement, lines 29–54](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/ArtinGeneralizedRiemannHypothesis.lean#L29-L54) specifies the inertia-invariant arithmetic Frobenius determinant at each finite prime, the entire regularization by the dimension of global invariants, and zeros only on the line in the open right half-plane. The [holomorphy statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/ArtinRegularizedHolomorphy.lean) drops the zero-localization clause. See Sutherland's [independent verification record](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html#artingeneralizedriemannhypothesis). This note inspects the statements and verification record, not their proof terms. The older source moment and its extra arithmetic inputs are separate; no inequality between its individual endpoint kernels is assumed here.

For a finite-order Artin virtual character A write
\[
 D_A(w)=-L_A'(w)/L_A(w)=\sum_{v,j\ge1}(\log Nv)\,a_A(v,j)(Nv)^{-jw},\quad
 a_A(v,j)=\operatorname{Tr}(\operatorname{Fr}_v^j\mid A^{I_v}).
\]
The trace notation for virtual characters is additive. Include **all** prime powers and the actual ramified factors; the coefficient is \(\log Nv\), not \(\log (Nv)^j\). This uses the same labelled local determinants as the source, without imposing a new Frobenius/power convention. One may work over any number-field base K: collect the entries by \(p^{jf_v}\), or inflate to a common normal closure over Q and induce to Q. All local factors agree by Artin formalism. The degree of an inducing Hecke factor with degree-one Hecke character over F is the absolute degree \(d=[F:\mathbf Q]\); its conductor is \(Q=|D_F|N_{F/\mathbf Q}\mathfrak f\). Complex places give a \(\Gamma_{\mathbb R}(w)\Gamma_{\mathbb R}(w+1)\) pair up to an irrelevant constant; real shifts are 0 or 1. The signed channel is controlled via an explicit finite list \(L_A=\prod_i L_i^{a_i}\) of primitive finite-order Hecke factors, by monomial induction or Brauer. Keep the sum of absolute weights in all bounds, not the virtual degree. Trivial Hecke characters are allowed.

Let \(\varphi=\psi/\int\psi\) be the preceding normalized CP Alpöge band, supported on \([-\ell,0]\), \(\ell=\log96\), and \(J(s)=\int\varphi(y)e^{-sy}dy\). The previous kernel identity expresses it by rational scale differences of the exact Alpöge kernel, before summation. Recall \(J(0)=1\), nonvanishing for \(-1<\Re s\le0\), and order-six vertical decay on fixed strips. For any real \(t\), **pre-twist the prime powers**, then use the unchanged band:
\[
 X_{A,t}(u)=e^{u/2}\sum_{v,j\ge1}(\log Nv)\,a_A(v,j)
       (Nv)^{-j(1+it)}\varphi(u-j\log Nv).
\tag{1}
\]
The factor is \((Nv)^{-ijt}\) on the \(j\)-th trace, not just \((Nv)^{-it}\). It is an analytic weight on the same integral data, not a new local integral structure. Twisting only the translated output, as in the older A5 estimator, leaves a small \(J(-1/2+i\tau)\) at high target height. Formula (1) instead gives \(J(-1/2+i(\tau-t))\). Both endpoints of the band and the per-power rational scale cancellation remain exactly valid after pre-twisting.

## 2. Uniform expansion and positive analytic budget

Write \(\nu_A(\rho)=\operatorname{ord}_\rho L_A\), positive for a zero and negative for a pole. In (1), subtract the **two known boundary contributions** \(-\nu_A(b)J(b-1-it)e^{(b-1/2-it)u}\) for \(b=0,1\), and call the result \(Y_{A,t}\). In the Hecke list \(\nu_i(1)=-\delta_i\) and \(\nu_i(0)=d_{i,+}-\delta_i\), where \(\delta_i=1\) for the trivial Hecke character and 0 otherwise, and \(d_{i,+}\) is the number of unshifted real gamma factors. The weights \(a_i\) give the signed orders. Define
\[
 K_A(t)=\sum_i |a_i|\big(\log Q_i+d_i[40+3\log(2+|t|)]\big).
\tag{2}
\]
Then for \(u\ge0\), unconditionally within ordinary Hecke theory,
\[
 Y_{A,t}(u)=-\!\!\sum_{0<\Re\rho<1}\!\nu_A(\rho)J(\rho-1-it)
                              e^{(\rho-1/2-it)u}+E_{A,t}(u),
\quad |E_{A,t}(u)|\le20K_A(t)e^{-3u/4},
\tag{3}
\]
and
\[
 \sum_{0<\Re\rho<1}|\nu_A(\rho)J(\rho-1-it)|\le 26K_A(t).
\tag{4}
\]
Count distinct points with signed order, or majorize by the separate Hecke multiplicities. In particular (4) is valid when some off-line orders cancel in a ratio or when the Hecke characters are complex.

**Proof of (4).** The two normalized exponential interval factors with roots 1 and 2 have bounds \(4/|x|\) and \(16/(3|x|)\) on \(\Re s\le0\) (use their respective normalizing factors \(1/2,3/8\)); every other normalized convolution factor is bounded by 1. Thus
\[
 |J(b+ix)|\le\min(1,64/(3x^2)),\qquad (4+x^2)|J(b+ix)|\le 76/3
 \quad(b\le0).
\]
For a Hecke factor \(L_i\) put \(F_i(w)=(w(w-1))^{\delta_i}Q_i^{w/2}\prod\Gamma_{\mathbb R}(w+\epsilon)L_i(w)\). This entire order-one function has exactly its nontrivial strip zeros. At \(2+it\), the real part of \(F_i'/F_i\) is the sum of \(\Re(2+it-\rho)^{-1}\) over its zeros, by [Lagarias–Odlyzko Lemma 5.1](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=19). Equivalently, the real Hadamard constant cancels by evaluating at a nonzero point on \(\Re w=1/2\): the conjugate functional equation \(F_i(w)=\epsilon\,\overline{F_i(1-\overline w)}\) gives zero real derivative there and establishes zero symmetry at fixed ordinate (even for complex characters). Each summand at \(2+it\) is at least \(1/(4+(t-\Im\rho)^2)\). The Euler derivative is bounded by \(2d_i\), since after collection above rational primes each log-prime-power coefficient is bounded by \(d_i\log p\), and \(\sum_{n\ge2}\log n/n^2<2\). The archimedean derivative is bounded by \(d_i(6+\log(2+|t|))\), the regularizing contribution by \(3\delta_i/2\), and the conductor term by \(\tfrac12\log Q_i\). These prove (4) termwise in the Hecke list.

**Proof of (3).** Mellin invert on \(\Re w=3/2\), using \(D_A(w+it)J(w-1)e^{(w-1/2)u}\). Shift to \(\Re w=-1/4\). By [Lagarias–Odlyzko Lemmas 5.4 and 5.6](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=22), fixed-field horizontal heights avoid every listed factor's zero ordinates by \(\gg(\log(2+|y|))^{-2}\) and the horizontal log derivatives grow at most polylogarithmically there. The sixth-order decay controls the horizontal segments. The boundary contributions are exactly those removed above: finite-order Hecke functions have no other boundary singularities or zeros on these two vertical lines of the critical strip. On \(w=-1/4+iy\) the functional equation moves the Euler derivative to \(5/4-iy\), where it is bounded by \(20d_i\) via the same series. The conductor and paired gamma terms give
\[
 |L_i'/L_i(-1/4+iy)|\le\log Q_i+d_i(35+2\log(2+|y|)).
\]
For explicit gamma bounds, the digamma series split at \(N=\lceil |z|+1\rceil\) gives \(|\Psi(z)|\le9+2\log(2+|y|)\) when \(5/8\le\Re z\le3/2,\ \Im z=y/2\). The finite sum is bounded by \(1+1/\Re z+2(1+\log N)\), the tail by \(N\sum_{n\ge N}1/(n(n+1))=1\), and Euler's constant by 1. On the left shift the argument \(-1/8+iy/2\) or \(3/8+iy/2\) once, costing at most 8. This yields the stated bounds for both gamma pairs and \(2+it\). Now split \(\log(2+|x+t|)\le\log(2+|x|)+\log(2+|t|)\). With the previous bound on \(J(-5/4+ix)\), the remaining integral divided by \(2\pi\), with weight \(1+2\log(2+|x|)\), is less than 20: split at \(|x|=5\), and use \(\int_5^\infty(1+2\log(2+x))\,dx/x^2\le(3+2\log7)/5<7/5\). This proves the claimed remainder.

## 3. Explicit finite certificate for a general monomial pair

Suppose \(L_N=L_U L_V\) is an effective product of monomial factors and \(L_D=L_U/L_V=L_{M_+}/L_{M_-}\) with effective monomial products \(M_\pm\). At a strip point
\[
 n=\nu_N\ge0,\quad d=\nu_D,\quad
 \nu_U=(n+d)/2,\quad \nu_V=(n-d)/2 .
\]
The condition \(|d|\le n\) is the elementary Booker order algebra; see [Booker §§2–3](https://arxiv.org/abs/math/0507502) and Liu §31 for the fixed A5 specialization. It is not a new character-theoretic criterion. The next assertion concerns which ordinary finite prime observations certify that inequality, with no supplied order n.

Choose a target \(1/2+i\tau\), approximate ordinate \(t\), and any \(0<g\le1\). Require a certificate that **all nonzero signed orders of N,D at \(|\Im\rho-t|<12\) lie on the critical line**, and that among those line points all except the target have \(|\Im\rho-t|\ge g\). It is enough to certify the signed divisor after cancellation, not each \(M_\pm\). A certificate from a top zeta lying on the line in that range can supply the line-only part, using the Heilbronn bound [Booker Eq. (2.6)](https://arxiv.org/html/math/0507502v1#S2.E6); it does not supply the signed decision. The target may have zero order in either channel. Set
\[
 K=1+\max\{K_N(t),K_D(t)\},\quad
 L=\left\lceil\log_2(131072K)\right\rceil,\quad
 H=\left\lceil16L/g\right\rceil,\quad m=\lfloor gH/16\rfloor .
\]
Require \(|\tau-t|\le\min(1/100,\sqrt{g/(2H)})\). Choose any \(0\le v\le H\). Average \(Y_{A,t}\) with respect to the translate distribution
\[
 u=v+H/4+\sum_{j=1}^{H} X_j+\sum_{k=1}^{m} W_k,
 \qquad X_j\sim U[0,1/2],\quad W_k\sim U[0,4/g],
\]
all independent. Its support is contained in \([v+H/4,v+H]\). Thus (1) is sampled from only the norms \((Nv)^j\) between \(e^{v+H/4}\) and \(96e^{v+H}\). No polynomial bound for this computational range is asserted. The averaging may be done by certified integration of a finite sum (the translated density is a spline); ask for numeric absolute error at most \(1/1000\) per channel after boundary subtraction.

For each retained line mode other than the target, the long intervals give suppression \(2^{-m}\). For every remote mode (also off-line) \(|\Im\rho-t|\ge12\), the short intervals give \((1/3)^H\) times the real-growth factor \(e^{(v+H)/2}\), hence at most \((11/12)^H\) since \(e<11/4\). The remaining intervals contribute only through the same total real-growth bound. This uses \(|(e^{zh}-1)/(zh)|\le e^{h\max(\Re z,0)}2/(h|\Im z|)\) and the trivial bound with the last factor replaced by 1. The contour error is at most \(20K e^{-3H/16}\). Thus the analytic leakage per channel is at most
\[
 32K\big(2^{-m}+(11/12)^H+e^{-3H/16}\big)<1/1000;
\]
use \(m\ge L,\ H\ge16L,\ (11/12)^8<1/2,\ e^{-3/16}<2^{-1/8}\). The normalized conductor–degree budget is logarithmic in K for fixed gap and grows like \(g^{-1}\) in inverse gap.

At the target let \(\eta=\tau-t\) and \(B=J(-1/2+i\eta)\mathbb E[e^{i\eta u}]\). Its modulus \(A_0=|B|\) is **at least \(1/12\)** independently of t. Indeed rotation to the center of the prime band gives \(|J(-1/2+i\eta)|\ge 96^{-1/2}(1-\eta^2\ell^2/8)\). The interval convolution gives
\[
 |\mathbb E e^{i\eta u}|\ge 1-\frac{\eta^2}{24}
                \big(H/4+16m/g^2\big) \ge 1-5/192.
\]
Use \(\operatorname{sinc}x=\int_0^1\cos(rx)dr\ge1-x^2/6\) and the detuning bound, which ensures all individual lower bounds are positive. Neither unknown target phase nor its precise attenuation is needed.

In the two measured channels \(C_N=-nB+e_N,\ C_D=-dB+e_D\), where \(|e_N|,|e_D|<1/500\). It follows that
\[
 (|C_D|-|C_N|)-A_0(|d|-n)
 \quad\text{has modulus less than }1/250 .
\]
Since \(|d|-n\) is an integer, the three-way threshold at \(\pm1/24\) **decides negative, zero, or positive** without knowing n, the phase, or an exact target ordinate. In the positive case at least one of U,V has a pole; the other two cases certify no poles at the point, including the equality case. Likewise \(|C_N|,|C_D|>1/24\) decide nonzero orders; when both are nonzero, the sign of \(\Re(C_D\overline{C_N})\) recovers the sign of d. For this last claim normalize by \(A_0^2\); the perturbation is at most \(r(n+|d|)+r^2\) with \(r<12/500\), strictly less than \(n|d|\). If \(n=0\), phase-blind data cannot label which factor has the pole. No absolute rounding of an unbounded order with unknown attenuation is used.

## 4. A fixed-field equivalence with the exact regularized proposition

For a genuine A set \(\delta=\dim A^G\). Use \(t=0\) and principal-corrected \(Z_A(u)=X_{A,0}(u)-\delta e^{u/2}\). Then:

1. **Signed line localization** of \(L_A\) in the critical strip is equivalent to boundedness of \(Z_A\) for \(u\ge0\). One direction follows from (3) and (4), retaining the decaying term at zero. For the other, writing \(R_A(w)=(w-1)^\delta L_A(w)\), the Laplace transform of \(Z_A\) equals
\[
 -J(z-1/2)\,R_A'(z+1/2)/R_A(z+1/2)+\text{an entire function of }z .
\]
The identity starts at \(\Re z>1/2\): Fubini gives the exact transform on all translates of each local coefficient and the lower cut only alters finitely many norms below 96. The subtraction difference is \(\delta[J(z-1/2)-1]/(z-1/2)\), entire. Boundedness gives a holomorphic transform on \(\Re z>0\). As \(J\ne0\) on the relevant strip, there are no right off-line signed orders; reflection about \(\Re w=1/2\) of each Hecke completed factor gives none on the left.

2. **Under that boundedness condition**, at every real \(\tau\) the normalized Bohr coefficient
\[
 \frac{1}{J(-1/2+i\tau)}
 \lim_{T\to\infty}\frac1T\int_0^T Z_A(u)e^{-i\tau u}\,du
 =-\nu_A(1/2+i\tau)
\]
is an integer. Absolute summability in (4) permits dominated convergence for the averages, including at a multiple zero or pole and \(\tau=0\). These coefficients are all \(\le0\) if and only if there are no critical-line poles. Both tests together characterize the existence of the entire regularization with zeros in \(\Re w>0\) only on the critical line, as in the quoted Alpöge formal statement for this given representation. Indeed the Euler product and ordinary Hecke nonvanishing on \(\Re w=1\) control the right/boundary; the completed Artin functional equation and reciprocal gamma factors give no poles at \(\Re w<0\), and at zero the ordinary order is \(d_+-\delta\ge0\), because the global invariants lie in each real +1 eigenspace and contribute to each complex pair. At 1 the regularized value is nonzero (each primitive finite-order nontrivial Hecke factor is nonzero there, and the known trivial-factor pole is exactly removed). Thus ordinary meromorphic uniqueness identifies the entirety/zero formulation with the two band tests. This is a fixed-field criterion, not a field-uniform bound from the integral geometry and not a derivation of the released proof.

## 5. Second-pass adversaries and exact controls

- **A ratio-only certificate cannot justify the phase-free comparison.** At the line target assign \(n=0,d=2\). Add the off-line points \(1/2\pm\alpha+i\tau\), \(0<\alpha<1/2\), with \(n=2,d=0\) at each; include complex conjugates if needed. This artificial divisor respects reflection, parity, effective sum, and signed ratio line localization, while at the target the formal orders of U,V are \(+1,-1\). The same-ordinate growing \(N\)-mode cannot be annihilated by any nonnegative normalized translate filter: its multiplier is \(\mathbb E e^{\alpha u}>0\), with \(J(-1/2+\alpha)>0\) at exact tune. At late translates it forces \(|C_N|>|C_D|\), concealing the formal pole. A near line-only certificate for both channels or independently certified off-line subtraction is not cosmetic. This is a spectral countermodel, not a claim that those are actual Artin orders.
- **Remote suppression requires scaling or actual remote cancellation.** At fixed width and repeated-interval orders, a remote reflected quartet with \(\beta>1/2\) has nonzero shifted \(J\) and every interval factor is nonzero at \(\Re z>0\). Its late-growing mode invalidates a bound uniform in \(v\to\infty\). At least one positive-width translate design has to scale with translation, or remote off-line modes must be ruled out. Within the all-line case, two modes separated by \(o(1/H)\) have almost equal transfer for every nonnegative probability window of width H, because the centered multiplier differs from one by at most \(|\Delta|H/2\). A uniform isolation bound cannot omit a gap or another separation mechanism.
- **Trivial factors and full powers matter.** For \(K=\mathbf Q(\sqrt5)\) the actual channels \(N=1+\chi_5,\ D=1-\chi_5\) have \((N,D)\) traces \((1,1)\) at every power of the ramified prime 5, \((2,0)\) at every split-prime power, and \((0,2),(2,0)\) at successive inert-prime powers. Both ordinary factors have order \(-1\) at 1; their orders at 0 are respectively \(+1,-1\). This is an exact control on twists by the power, ramification, the plus principal subtraction and two distinct trivial terms. The checker also uses the genuine complex degree-one Dirichlet characters mod 7 of order 3 to ensure the Q-rational prime traces are not silently real-conjugated or symmetrized. It checks the integer threshold including possible equality and n=0, and the constants \((11/12)^8<1/2\) and attenuation budget, but does not numerically sum an actual Artin band or verify any critical-strip certificate.

[Exact checker](../../computations/check-general-artin-twisted-compact-certificates.py).
