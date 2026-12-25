# The uniform charged-slack crossover on the original entry-11 switch

This companion keeps the same original physical word count but separately declares fixed weights on the actual optional and observer slack variables. Only two first-row optional differences add the leading \(2\omega/P^2\) term. A positive observer weight gives a separate positive two-dimensional least-lift volume, not a second direction of positive physical word cost. No weighted monotonicity, general recovery theorem, or W form is claimed; the native arithmetic remains the original EJ arithmetic.

Use the original signed 181-coordinate entry-11 switch, with EJ's switch primes \(p=2,7\), the actual measured internal return \(m=qA_0\) and its unchanged two-tag reader equations. Count the physical words exactly as in EL and EP, and, in a *separately fixed convention*, give every original optional slack the same weight \(\omega\ge0\) and the original observer slack the weight \(\tau\ge0\). For fixed \(p,\omega\) there is a uniform finite plateau expansion as both chain length \(n\) and coupling \(P=p^r\) vary. Exactly the two first-row optional differences give the new \(2\omega/P^2\) term. The free origin has an exact finite rational correction at \(P^{-1}=0\), which can be retained instead of replacing it by its \(1/n\) limit. In particular for large \(r\) the ambiguity in the sign of the real plateau difference lies in a bounded window of integer stages. No change to native arithmetic is involved, and no W metric or general recovery theorem is inferred.

## 1. Count, exact rescaling, and the original two tag slacks

Write \(q=126\) and \(c,u,v\) for the frozen EL physical one-tag stiffnesses of an unshared zero terminal, a terminal whose raw 0-reader is also copied into an unrestricted splice, and a terminal whose raw 1-reader is also copied. They use the actual signed zero return and all 181 stable coordinates. Do not count a reused terminal again as an independent vertex; count a literal shared reader at both of its actual distinct physical vertices. The common positive-OR3 \(f\)-Riesz projection in EL is supported radical for the remaining original signed return and commutes with the four full coordinatewise switch equations. These facts justify exact elimination in the original full source, including both actual shared slots. The optional/observer slacks below are the original private scalar variables, not new spare words.

Let \(\epsilon=P^{-1}\) and put \(d_k=\epsilon D_k\), changing only the real calculation coordinate of the original relative \(\beta\)-signal \(D_k\). For positive \(\epsilon=p^{-r}\) this is invertible over \(\mathbf R\); it is not a reduction, cancellation or operation at a prime. Put \(o=(o_1,o_2)\) for the free absolute two-tag origin and keep the actual relative signals \(a_{k,0}=0,\ a_{k,1}=A_k,\ a_{k,p}=A_{k+1}\) with \(A_n=0\) at the reused origin. The true two tag gauges of the two test terminals in cell \(j\) are
\[
  U_{k,j}=(o_1+a_{k,j},\,o_2-\epsilon a_{k,j}),\qquad
  V_{k,j}=(o_1+a_{k,j+1},\,o_2+d_k-\epsilon a_{k,j+1}).
 \tag{1}
\]
The word cost includes \(u\|U_{k,j}\|^2+v\|V_{k,j}\|^2\), the true \(\alpha\)-terminal costs \(c(o_1+a_{k,j})^2\) for \(1\le j<p\), and the actual one \(\beta\)-terminal cost
\[
 \frac{c}{1+\epsilon^2}(o_2+d_k+\epsilon o_1)^2 .
 \tag{2}
\]
As in EP, the fixed charge \(u\|o\|^2\) counts the original origin and its one measurement copy, and \((v-c)(o_1+A_0)^2\) replaces the first unshared \(\alpha\)-signal cost with its actual copied-reader cost. Thus the special \(A_0\) terminal is priced exactly once as \(v\), in addition to the distinct switches that read it. The final signal \(A_n=0\) creates no extra \(\alpha\)-terminal, but its final \(V\)-read in the last cell is present. For \(p=2\) there are no middle \(\alpha\)-signals; for \(p=7\) there are five in each row.

Let \(\Delta_{k,j}=a_{k,j+1}-a_{k,j}\). The original optional actual read is \(q(V_{k,j}-U_{k,j})\). Its exact two original private slacks are obtained by dividing this read by \(p^{k+r}\) in the real solve. Consequently the added fixed-weight objective is exactly
\[
 E_{\rm opt}(\epsilon,Z)=
 \omega q^2 \epsilon^2\sum_{k=0}^{n-1}p^{-2k}
     \sum_{j=0}^{p-1}\bigl[\Delta_{k,j}^2+(d_k-\epsilon\Delta_{k,j})^2\bigr].
 \tag{3}
\]
It has no explicit origin dependence, since the identical actual origin cancels in each difference. All original optional rows still hold at \(\omega=0\). At the final row the sum of its literal increments is \(A_n=0\); more generally it is \(A_{k+1}\), since \(a_{k,0}=0\), not \(A_{k+1}-A_k\). The actual outside equation is \(Px=m+p^{r+1}t_{\rm obs}\), \(y=x\), so the real observer scalar is \(t_{\rm obs}=x/p-m/p^{r+1}\). This observer scalar does not constrain the competing words once \(x,m\) are fixed. In particular if \(C_n(\omega,\epsilon)m^2\) denotes the least objective without the observer term, the exact full observed objective is
\[
       Q_n(x,m)=C_n(\omega,\epsilon)m^2+
                        \tau (x/p-m/p^{r+1})^2 .
 \tag{4}
\]
No two-dimensional positive word-only form is asserted.

## 2. Grounded coefficient uniform in the number of literal rows

In this section ground only the comparison \(o=0\) and normalize \(m=1\), hence \(A_0=1/q\). Let \(C_*=(u+2v)/q^2\). The expressions (1)–(3) define real analytic coefficient matrices even near \(\epsilon=0\) after rescaling; their value at zero is a limiting coefficient model of the positive-\(\epsilon\) real objective, not another native prime-power diagram.

At \(\epsilon=0\) the unique grounded minimizer has all free relative coordinates zero. All \(\alpha\)-terms are then independent positive squares and all \(d_k\)-terms have the same coefficient \(pv+c\). Only the fixed \(A_0\) contributes: its \(\alpha\)-terminal cost is \(v A_0^2\), and its actual \(U_{0,1}\) and \(V_{0,0}\) first tags cost \(uA_0^2+vA_0^2\). This gives \(C_*\) even at \(n=1\).

Evaluate the true objective at that same trial for positive \(\epsilon\). The only nonzero relative optional differences are the first two actual cells of the first row: \(+1/q,-1/q\), including at \(p=2,n=1\) when the endpoint is literally the origin. All later \(\Delta\)'s and all \(d_k\)'s are zero on the trial. Hence (3) contributes exactly \(2\omega\epsilon^2(1+\epsilon^2)\); no term from the last row or from reusing a signal is counted twice. The second tags in the actual \(U_{0,1}\) and \(V_{0,0}\) add \((u+v)\epsilon^2/q^2\). The trial cost is therefore
\[
             C_*+\left(\frac{u+v}{q^2}+2\omega\right)\epsilon^2
                       +2\omega\epsilon^4 .
 \tag{5}
\]
One must still optimize unrestricted competitors; this will remove the \(v^2/(pv+c)\) part, not the new \(2\omega\) part.

Let \(a,d\) denote all free \(\alpha\)- and scaled \(\beta\)-coordinates, excluding the fixed \(A_0,A_n\). The grounded objective has the form (5) plus \(2h_a^{\mathsf T}a+2h_d^{\mathsf T}d+(a,d)^{\mathsf T}M(a,d)\). Its half-gradients at the trial satisfy, uniformly in \(n\),
\[
 h_a=O(\epsilon^2),\qquad h_d=-(v/q)\epsilon\,e_{d_0}.
 \tag{6}
\]
Indeed only local optional increment squares can give an \(\alpha\)-off-diagonal drive there. The \(D\)-coupling in their literal sum is \(-2\epsilon d_k\sum_j\Delta_{k,j}=-2\epsilon d_k A_{k+1}\), zero at the trial for every stage, including the final one. The only first-order \(d\)-drive is the \(V_{0,0}\) second-tag square \((d_0-\epsilon/q)^2\) multiplied by \(v\). The empty \(\alpha\)-block at \(p=2,n=1\) is interpreted as having no term.

The original signal terms give a uniform positive lower bound on the free matrix \(M\), since each free \(\alpha\) occurs in its own \(c\)-square and each \(d_k\) occurs in (2) with coefficient \(c/(1+\epsilon^2)\). The remaining squared increments are nonnegative for real \(\epsilon\). For \(|\epsilon|\le1/2\), \(M_{dd}=(pv+c)I+O(\epsilon^2)\) and \(M_{ad}=O(\epsilon)\), in operator norm uniformly in \(n\): these are direct same-row or next-boundary coefficients of (1)–(3), with block widths bounded by \(p\) and \(p^{-2k}\le1\). Eliminating the free \(a\)'s first therefore gives a \(d\)-matrix \((pv+c)I+O(\epsilon^2)\) and a \(d\)-drive \(-(v/q)\epsilon e_{d_0}+O(\epsilon^3)\): the Schur correction to the drive is \(M_{da}M_{aa}^{-1}h_a\). The direct \(a\)-gain is \(O(\epsilon^4)\). Exact completion of the square for \(d\) removes \(v^2\epsilon^2/[q^2(pv+c)]+O(\epsilon^4)\). In particular the actual grounded cost satisfies
\[
 \overline C_n(\omega,\epsilon)
   =C_*+\delta_p(\omega)\epsilon^2+O_\omega(\epsilon^4),\quad
 \delta_p(\omega)=\frac{(u+v)-v^2/(pv+c)}{q^2}+2\omega>0 .
 \tag{7}
\]
Every constant can be fixed uniformly in all \(n\ge1\) and integer \(r\ge1\) for fixed \(p,\omega\); an estimate first derived near zero extends to \(\epsilon\le1/2\) by the same uniform coercivity and boundedness. The positive rational \(\alpha_p=\delta_p(0)\) is a real coefficient, not a prime index. Positivity follows already from \(pv+c>v\), so \(v^2/(pv+c)<v\).

## 3. Uniform unconstrained-origin calculation and its exact finite denominator

Write the original full objective without the observer term, after all free relative variables have been minimized at fixed \(m,o\), as
\[
  \overline C_n(\omega,\epsilon)m^2
     +2m\,b_n(\epsilon)^{\mathsf T}o+o^{\mathsf T}S_n(\epsilon)o .
 \tag{8}
\]
All dependence on \(\omega,p\) in these coefficients is understood. The origin is a genuine free two-tag word gauge, never newly grounded in (8).

At \(\epsilon=0\) for fixed \(o\) every free relative \(\alpha\)-signal simultaneously minimizes at \(-o_1\), in each of its actual uses, and every \(d_k\) minimizes at \(-o_2\). There is no penalty (3) at that limiting parameter. The surviving exact costs are:
* the one reused origin word and its measurement copy, \(u\|o\|^2\);
* the \(n\) genuine initial \(U_{k,0}\) first tags, \(nu o_1^2\), and the second tags of all \(pn\) genuine \(U\)'s, \(pn u o_2^2\);
* the fixed \(A_0=m/q\) terminal with its measurement copy and its \(U_{0,1},V_{0,0}\) first tags, \((u+2v)(o_1+A_0)^2\);
* the final \(V\) first tag, \(v o_1^2\), because \(A_n=0\) is the relative origin and not a free signal.
All beta-terminal and V-second-tag squares vanish with \(d_k=-o_2\). There is no double count between the \(U_{0,1}\) first tag and the \(n\) \(U_{k,0}\) first tags. If \(n=1\) the same two endpoint terms remain in the one original row. It follows exactly that
\[
 b_n(0)=\binom{(u+2v)/q}{0},\qquad
 S_n(0)=\operatorname{diag}\bigl(u n+2u+3v,\ u(pn+1)\bigr).
 \tag{9}
\]
The notation zero in (9) is the real parameter \(\epsilon=0\), not an assertion that \(o=0\) or \(\omega=0\).

We give uniform bounds for returning from (9) to the original \(\epsilon=P^{-1}\). For each \(m\), let \(Z\) denote the free relative stage coordinates and \(M\) their squared matrix before minimization. Let \(J\) be their cross matrix toward \(o\) and \(K\) the direct origin block. The entries of all of (1)–(3), and their first two derivatives on \(|\epsilon|\le1/2\), are uniformly bounded per row, including the \(p^{-2k}\) optional weights. Every \(Z\) block meets at most its two adjoining rows, and retained endpoints are fixed. Thus \(M\) and its first two derivatives are bounded in operator norm uniformly in \(n\), \(J\) and its derivatives are \(O(\sqrt n)\), and \(K\) and its derivatives are \(O(n)\). The uniform lower bound on \(M\) from its distinct \(\alpha,\beta\) signal costs holds independently of \(o,m\), since these are quadratic increments. Consequently \(M^{-1}\) and its first two derivatives are uniformly bounded, using \((M^{-1})'=-M^{-1}M'M^{-1}\) and the second derivative of that identity. The exact Schur matrix \(S_n=K-J^{\mathsf T}M^{-1}J\), computed with the genuine fixed \(m=0\) endpoints, has bounded first two derivatives of size \(O(n)\). Additionally \(S_n\succeq nu I_2\) on this whole real interval: each actual \(U_{k,0}\) has gauge \(o\) by (1), and all other source terms including the optional squares are nonnegative. This lower bound does not ground the origin.

For \(b_n\) a crude operator norm \(O(\sqrt n)\) on \(J\) would not suffice. The coupling of the fixed \(A_0=m/q\) to \(Z\) is supported on only the first two blocks, with its first two derivatives uniformly bounded; (1)–(3) show this directly. In the block-summed norm \(\sum_k\|Z_k\|\), \(M^{-1}\) has a uniform operator bound. Indeed the matrix has uniform spectral interval \([\lambda,\Lambda]\) and is block tridiagonal; the Neumann inverse \(\Lambda^{-1}\sum_{h\ge0}(I-M/\Lambda)^h\) has entry norm at most a constant times \(\theta^{|i-j|}\) for fixed \(\theta<1\). Summing those bounds gives the claimed operator bound, even with a shorter first block. The first two derivatives of \(M\) are bounded in this norm by locality, so the first two derivatives of its inverse are bounded there too. The stagewise bounded coefficients of \(J^{\mathsf T}\), and of its derivatives, give a uniform bound only from this block-summed norm into the two origin coordinates; that is the required bound. The exact formula for \(b_n\), obtained from eliminating the free \(Z\) using the supported first-column drive and the direct \(A_0\) cross terms, consequently has its first two derivatives \(O(1)\). This uses the genuine fixed physical normalization \(A_0=m/q\) throughout.

As a real quadratic identity the substitutions
\[
       (\epsilon,d_k,o_2)\longmapsto(-\epsilon,-d_k,-o_2)
 \tag{10}
\]
preserve (1)–(3): the second member of each gauge pair changes sign, the numerator in (2) changes sign, and so does the inner second difference of (3). The retained \(\alpha\)-signals, \(m\), and the origin first tag do not change. This algebraic sign device is not a new negative switch prime or exponent. It makes \(S_{11},S_{22},(b_n)_1\) even in \(\epsilon\) and \(S_{12},(b_n)_2\) odd. The uniform derivative bounds imply
\[
 \begin{split}
 S_{ii}(\epsilon)&=S_{ii}(0)+O(n\epsilon^2),&
 S_{12}(\epsilon)&=O(n|\epsilon|),\\
 (b_n)_1(\epsilon)&=(u+2v)/q+O(\epsilon^2),&
 (b_n)_2(\epsilon)&=O(|\epsilon|).
 \end{split}
 \tag{11}
\]
The origin \(2\times2\) Schur formula and \(S_n\succeq nuI\) now yield
\[
 (S_n^{-1})_{11}=(u n+2u+3v)^{-1}+O(\epsilon^2/n),\qquad
 (S_n^{-1})_{12}=O(|\epsilon|/n),\qquad (S_n^{-1})_{22}=O(1/n).
 \tag{12}
\]
For example \(S_{11}-S_{12}^2/S_{22}=(u n+2u+3v)+O(n\epsilon^2)\) and its positive lower bound is \(nu\). Taking the reciprocal proves the first assertion; the other two follow from the same formulas. Thus the exact gain from freeing the original origin is
\[
 b_n^{\mathsf T}S_n^{-1}b_n
    =\frac{(u+2v)^2}{q^2(u n+2u+3v)}+O_\omega(\epsilon^2/n).
 \tag{13}
\]
This derivation needs no nonuniform fixed-\(r\) estimate on bulk or boundary and no positivity of an unscaled \(D\)-coordinate coefficient as \(r\to\infty\).

## 4. Joint crossover and the separate observed volume

Combining (7) and (13) gives the promised sharper finite formula
\[
 \boxed{\quad C_n(\omega,P^{-1})-C_*=
     \delta_p(\omega)P^{-2}
      -\frac{(u+2v)^2}{q^2(u n+2u+3v)}
      +O_\omega\!\left(P^{-4}+(P^2n)^{-1}\right).\quad}
 \tag{14}
\]
The companion-dependent error is uniform at each of the two \(p\)'s and for every \(n,r\ge1\) with \(\omega\) fixed. With \(L_*=(u+2v)^2/(u q^2)\), replacing the exact rational correction by \(L_*/n\) costs \(O(n^{-2})\), recovering the single-scale-coefficient statement. All these coefficients use the original observed \(m\) without dropping the factor \(q\).

Along \(n,r\to\infty\) with \(n/P^2\to \ell\in(0,\infty)\), the limit of \(P^2(C_n-C_*)\) is \(\delta_p(\omega)-L_*/\ell\). Thus the critical ratio is \(L_*/\delta_p(\omega)\), strictly smaller than the word-only one when \(\omega>0\). If the ratio tends to zero, \(n(C_n-C_*)\to-L_*\); if it tends to infinity, \(P^2(C_n-C_*)\to\delta_p(\omega)\). These statements are for joint limits; when \(n\) is instead fixed, (9) gives the exact different finite plateau. A uniform bounded-window version follows from (14). Set
\[
 n_{\rm c}(P)=\frac{L_*}{\delta_p(\omega)}P^2-\frac{2u+3v}{u}.
\]
The leading expression of (14) is \(\delta_p(\omega)P^{-2}(n-n_{\rm c}(P))/(n+(2u+3v)/u)\). On any fixed compact positive interval of \(n/P^2\) its magnitude outside \(|n-n_{\rm c}(P)|\le C\) dominates the uniform \(O(P^{-4})\) error for sufficiently large fixed \(C\). Below a sufficiently small fixed multiple of \(P^2\), the negative \(1/(n+(2u+3v)/u)\) term dominates the possible positive \(P^{-2}\) and the remainder, including bounded \(n\); above a sufficiently large fixed multiple of \(P^2\), the positive \(P^{-2}\) term dominates the negative term and error. The same \(C\), enlarged if needed, therefore excludes sign ambiguity outside a bounded interval of actual integer stages for all sufficiently large \(r\). No monotonicity of the whole finite sequence or sign inside this interval is claimed.

If \(\tau>0\), the separate positive least-lift volume in the original \((x,m)\) coordinate plane is \(V_n=\sqrt{\tau C_n}/p\), by (4). It has the same sign of the plateau difference from \(V_*=\sqrt{\tau C_*}/p\). Both \(C_*\) and every \(C_n\) are bounded below independently of \(n,r\): the two distinct counted original reads giving \(m=f_1(A_0)-f_1(O)\) already force \(C_n\ge1/6\), as in EL. Taylor expansion at the positive fixed \(C_*\) multiplies the first two terms of (14) by \(\sqrt\tau/(2p\sqrt{C_*})\), with error \(O_\omega(P^{-4}+(P^2n)^{-1}+n^{-2})\) for fixed \(\tau>0\). In the word-only count \((\omega,\tau)=(0,0)\), the report is rank one on the observed \((x,m)\) plane and only the positive measured line has a nonzero least-lift volume. The choice of \(\tau\) does not enter (14) or the real crossover.

For the literal original integer and prime-power diagram none of the real reparametrizations are used. The existing \(m=qA_0\) still has EJ's raw/fresh discrepancy with first subsequent agreement at \(H=n+2r-1+v_p(q_4)\) for \(r\ge3\), where \(q_4=-98\) and the valuations are 1 at 2 and 2 at 7. The outside input has its separate first failure \(r+1+v_p(q_4)\). The observer coefficient \(P\) is the originally specified coefficient for that chosen \(r\), while the measured internal word read is unchanged in these comparisons. In particular the arithmetic stages or primes are not altered to produce the real crossover.

**Attribution and exact checks.** Artuskg (AI-assisted research), [unmerged PR #79 exact §8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b239be28246718557a2a0408387d77dbec36344/research/foundations-rebuild/recovery-under-joint-receiver-equations.md#L458-L523), note blob f5a6f3da81fee2931474d181de460d744211cfea, provided the actual marked switch, ladder and observation for unit primes, not this ES account. The genuine change to switch primes 2 and 7 and the exact clocks are in EJ accepted hashes e514cd831a91cc2c5f7958c9a3968166657b974269873a16227bc7b587fe006f and 7098dca90b23400841154c54707af3560246e4bf7597c35541354820c368cd7a. The accepted EL full quotient and fixed finite signed stock are fixed by proof hashes e96cc919730aa01927b1f29872f73a4771c84b0452db84a83163d068b3f436a1 and 72ce34a4aa31619d1f011096f9f4d535a54a45a6d5a45daf7a2c665ce09d1a3a. The exact accepted EP primary e660b89fb6a450460e3500c4b2830163d2a2c34463e78383880d07400a80502b and corrected-only companion  
1d78858792b1f09c4b31383824b879cbd8b1eab469b94aed260baf9889118aeb fix the original optional/word conventions and half-line setting; their fixed-\(r\) conclusions are not used as a claim of uniformity. The immutable [signed physical stock](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/different-receiver-overlaps-and-the-cycle-obstruction.md), article blob 1ef45d2bd90def6142dd174dc1e9191a8501db21 and signed capture checker 6430cb5f8c33f04bf0647e1766d9021c9b6a0655, underlies the exact physical Gram and Riesz row already reconstructed. The in-memory finite replay uses those fixed native coefficients to check the true original-row Taylor coefficients, free-origin finite plateau, exact parity and the two literal optional tags on the 64-coordinate stock reader for both primes. No finite fixtures are used as evidence in place of the uniform operator estimates above.

## Navigation and verification

- [The joint length-and-coupling crossover on the original entry-11 word count](joint-length-and-coupling-crossover-on-the-original-entry11-word-count.md)
- [Exact replay README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-entry11-joint-length-and-coupling-crossover/README.md)
- [Original signed receiver marks](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/gluing-overlapping-marked-receivers.md)
- [Original signed capture checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/check-actual-cyclic-native-overlap.js)
- [Original signed repair checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.js)
- [Artuskg's unmerged proposal and attribution](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/79)
