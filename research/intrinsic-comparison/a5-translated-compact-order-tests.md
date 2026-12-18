# A genuine degree-three A5 comparison with translated finite-band errors

**Status.** The induction and conductor data are classical or published, and the low-height zero information is credited to Liu, not recomputed. New here: a sharp separation of analytic hypotheses in the two compact-band channels; explicit increasing-order translated window bounds, including a finite-certified-strip case with arbitrary remote off-line zeros; and a signed order readout robust to a fixed small detuning through a common phase and attenuation. No global RH, new finite zero allocation, or Artin holomorphy proof.

## 1. Named field and exact arithmetic channels

Use the totally real splitting field \(F\) of
\[
 f(X)=X^5-19X^3-X^2+25X-9 .
\]
[Baiying Liu, *Two alternative proofs of Artin holomorphy and applications*, §31 and Thm. 34.8](https://hexagonmath.org/pdf/2612.02665v1#page=98) uses this field and attributes the monomial generators and signed-formula approach to [Booker, *Artin's conjecture, Turing's method, and the Riemann hypothesis*, §§2–3](https://arxiv.org/abs/math/0507502). The matching numerical identifier on arXiv is unrelated to Liu's paper; use the Hexagon primary link. We inspected the statements, hypotheses and cited proof steps, but did not replay the computations or audit the paper's separate proof of its global Theorem 1.1.

The [exact checker](../../computations/check-a5-translated-compact-order-tests.py) verifies \(\operatorname{disc}(f)=69457^2\), irreducibility mod 2, factorization type \((1,1,3)\) mod 3 and five disjoint intervals with real sign changes. Thus the group is transitive in \(A_5\) and has factors of orders 5 and 3. It cannot have order 15 (a unique Sylow 5-subgroup would place it in the order-10 normalizer) or 30 (a quotient of order two would kill the generating 3-cycles); hence it is \(A_5\). For a good unramified prime of order five, computing \(\prod_{i<j}(r_i-r_j)\) on consecutive Frobenius iterates distinguishes the two classes, with \(+69457\) matching Liu's labelling. The checker uses finite quotient-ring arithmetic and the indicated lift mod 4 at 2. At \(P=69457\), the mod-\(P\) multiplicities are \((1,3,1)\). The index of the polynomial order is 1, since the only other possibility would give a quintic field of discriminant 1, excluded by Minkowski. Thus the cubic ramification is tame of index 3. The decomposition group fixes the two simple roots and lies in \(A_5\), so it is the same order-three group as inertia. For either three-dimensional character the invariant dimension is one, from the average of traces \((3,0,0)\) on this group; the Frobenius quotient is trivial. On the sum channel the local factor is exactly \((1-P^{-w})^{-2}\); on the difference channel it cancels.

Write \(U,U',V,W\) for the two degree-three characters and the degree-four and degree-five characters respectively; Liu uses the same letters. With \(\phi=(1+\sqrt5)/2,\phi'=(1-\sqrt5)/2\), the class values on \((1,2,3,5_+,5_-)\) are
\[
 U=(3,-1,0,\phi,\phi'),\quad U'=(3,-1,0,\phi',\phi),\quad
 V=(4,0,1,-1,-1),\quad W=(5,1,-1,0,0).
\]
Neither \(U\) nor \(U'\) is monomial: a monomial degree-three irreducible would come from a subgroup of index three, impossible since the coset permutation action would give a nontrivial homomorphism from simple \(A_5\) to \(S_3\). Induction of a nontrivial linear character \(\lambda\) of \(C_5\) and its square, in compatible ordering, gives
\[
 M_+=U+V+W,\quad M_-=U'+V+W,quad N=U+U'=\operatorname{Ind}_{D_{10}}^{A_5}\epsilon,
\]
where \(\epsilon\) is trivial on rotations and negative on the five involutions. These follow from the five-class table (Booker and Liu); all three named inductions are genuine entire nontrivial Hecke L-functions. For the degree-five character, the same table gives \(W=\operatorname{Ind}_{A_4}^{A_5}\omega\) for a nontrivial cubic linear \(\omega\). These identities are exact for the Euler factors including ramification.

Let \(\Sigma=U+U'\), \(\Delta=U-U'\), and denote the two analytic channels by
\[
 \mathcal N=L(w,N),\qquad \mathcal R=L(w,M_+)/L(w,M_-).
\]
At any strip point let \(n=\operatorname{ord}\mathcal N\) and \(d=\operatorname{ord}\mathcal R\). Then
\[
 n_U=(n+d)/2,\quad n_{U'}=(n-d)/2,\quad n\ge0,\quad d\equiv n\pmod2 .
\]
Absence of poles in both factors at that point is exactly \(|d|\le n\), equivalently \(|d|<n+2\) by parity. This is the known order algebra and magnitude criterion of Liu §31 (before Prop. 31.4); the new readout below exploits the common translation multiplier in the two channels. Swapping the two five-cycle class labels swaps \(U,U'\) and \(d\), leaving that decision intact.

## 2. What analytic hypotheses each channel actually uses

Write “line localization” for absence of nonzero signed orders in the open strip away from \(\Re w=1/2\), not for holomorphy. Simultaneous line localization of \(U,U'\) is **equivalent** to that of \(\mathcal N,\mathcal R\), by invertibility of the order formulas. It is sufficient to assume ERH for \(N,M_+,M_-\), or ERH for the top Dedekind zeta; neither stronger list is necessary as a premise for the two-channel argument. In particular common off-line zeros of \(M_+,M_-\) cancel in \(\mathcal R\), if present. Ratio-localization alone excludes off-line **poles** of both \(U,U'\): their orders agree there and sum to the nonnegative order \(n\). It does not exclude equal positive orders. In contrast \(\mathcal N\)-localization alone allows opposite signed orders. The abstract character \(U'-U+V\) already used in repository CP104 is such an order-data adversary; it even has genuine restrictions to proper subgroups. These are scope checks, not constructions of actual off-line zeros or poles.

The Fourier tests below use full prime powers. The raw first-prime version needs care: the Adams squares satisfy
\[
 U^{[2]}=1+W-U,\quad U'^{[2]}=1+W-U',\quad
 \Delta^{[2]}=-\Delta,\quad \Sigma^{[2]}=2+2W-\Sigma.
\]
The difference has no trivial square bias, and the prime-square analytic continuation only refers back to \(\mathcal R\) at doubled argument. The sum has central square bias \(+J(-1/2)\) on the normalized prime-square statistic and additional analytic pieces from \(\zeta_{\mathbf Q},W\). Do not invoke line localization of only \(\mathcal N,\mathcal R\) and silently use the same raw sum contour. Full prime powers with exact local factors avoid this extra hypothesis; deleting the finitely many ramified factors is harmless for the asymptotic readout after bounding their band contribution.

## 3. Two-channel translated readout with exponential quantitative error

Let \(\varphi\) be the preceding positive Alpöge-kernel band with mass one, support \([-\log R,0]\), and transform \(J(s)=\int\varphi(y)e^{-sy}dy\). It is nonzero on \(-1<\Re s\le0\) and \(O((1+|\Im s|)^{-6})\) on bounded vertical strips. For \(\Theta\in\{\Sigma,\Delta\}\), define the normalized **full** prime-power observable
\[
 Z_\Theta(u)=e^{u/2}\sum_{p,j\ge1}
   \frac{\log p}{p^j}\operatorname{Tr}(\mathrm{Fr}_p^j\mid\Theta^{I_p})
                              \varphi(u-j\log p).
\]
The trace for a virtual character is a difference. Fix a translation \(v\ge0\), length \(H>0\), inner offset \(0<\vartheta<1\), number of averages \(m\ge1\), and common width \(h=(1-\vartheta)H/m\). Average \(Z_\Theta(u)e^{-i\widetilde\tau u}\) over \(u=v+\vartheta H+X_1+\cdots+X_m\), with independent \(X_i\) uniform on \([0,h]\). This is a compact nonnegative convolution in the translate variable, in addition to the compact prime filter. A pure exponent \(e^{z u}\) is multiplied by
\[
 G_{v,H,m}(z)=e^{z(v+\vartheta H)}
       \left(\frac{e^{zh}-1}{zh}\right)^m ,
\]
using its continuous value at zero. This finite convolution is the source of the quantitative gain over a single uniform average; Liu also uses powers of sinc in a different fixed-width certification architecture (§33).

**Spectral formula on the full finite-order data.** Under line localization of \(\mathcal N,\mathcal R\), the preceding CP161-successor contour argument works with just these named channels: the logarithmic derivatives are linear combinations of those of the genuine finite-order Hecke factors already displayed. Local zero counts and logarithmic derivatives are controlled by [Lagarias–Odlyzko Lemmas 5.4 and 5.6](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=22). If individual Hecke orders cancel off-line, pair the singular terms of the logarithmic derivatives **before** bounding on the left line; no spurious ratio poles are introduced.

For the further finite-height result below it is convenient to give an unconditional expansion including off-line signed orders. Invert Mellin on \(\Re w=3/2\) and shift the **full** logarithmic derivative to \(\Re w=-1/4\). On this line the functional equation moves the non-gamma logarithmic derivative to \(5/4\), where its Euler product converges absolutely; Stirling gives \(O(\log(2+|\Im w|))\) for the gamma terms. Good heights can avoid the union of the finitely many Hecke zero sets with distance \(\gg1/\log^2(2+|t|)\), by the local zero count; on those horizontal lines the logarithmic derivative grows at most polylogarithmically and \(J\)'s sixth-order decay controls the shift. Functional equations and nonvanishing at \(1+it\) exclude zeros/poles at \(it\ne0\); the only additional boundary term crossed is the trivial zero or pole order at \(w=0\). For real \(u\ge0\) this gives
\[
 Z_\Theta(u)=
 -\sum_{\rho\,{\rm in\ strip}} n_\Theta(\rho) J(\rho-1)e^{(\rho-1/2)u}
 -n_\Theta(0)J(-1)e^{-u/2}+O(e^{-3u/4}).
\]
At each fixed \(u\) the series is absolute by the Hecke local zero counts and \(J\)'s decay; the sum of absolute coefficients without the exponential factors is finite. For this totally real field \(n_\Sigma(0)=6\) and \(n_\Delta(0)=0\), since the degree-three ordinary L-functions have order three at zero by the functional equation and nonzero value at one after completion. If using the unramified-only series the omitted finite factors contribute \(O_F(e^{-u/2})\) after normalization in the log support band. The full normalization avoids introducing artificial nontrivial imaginary poles from omitted local factors on the boundary.

**Line leakage and signed ratio.** Assume an ordinate \(\tau\) with exact line point \(1/2+i\tau\), and distance at least \(\Delta_0>0\) to every other retained line frequency. If \(\eta=\tau-\widetilde\tau\), the target contribution to the two channels is
\[
 C_\Sigma=-nJ(-1/2+i\tau)G(i\eta)+E_\Sigma,
 \qquad C_\Delta=-dJ(-1/2+i\tau)G(i\eta)+E_\Delta .
\]
For other line modes and \(|\eta|<\Delta_0\) the multiplier modulus is at most
\[
 \left[1-\frac17\min\!\left\{1,\left(\frac{(\Delta_0-|\eta|)h}{2}\right)^2\right\}\right]^m.
\]
Indeed \(|\sin y/y|\le1-y^2/7\) for \(|y|\le1\) by the Taylor bound; on \(1\le |y|\le\pi\) it decreases, and beyond \(\pi\) it is at most \(1/\pi\), giving the global cap \(6/7\) for \(|y|\ge1\). Multiplying by the finite absolute spectral coefficient sum bounds the leakage, uniformly in \(v\). A simpler exact-gap bound with \(\eta=0\) is \(\min(1,2m/((1-\vartheta)H\Delta_0))^m\). Taking \(m\) proportional to \(H\Delta_0\) gives exponential decay against a fixed positive gap, rather than the single-average \(O(1/H)\).

The target modulus is \(|G(i\eta)|=|\operatorname{sinc}(\eta h/2)|^m\), and for \(|\eta|h/2\le1\) it is at least \((1-\eta^2h^2/24)^m\), hence at least \(1-m\eta^2h^2/24\). The phase drift potentially grows with \(v+H\), but cancels exactly between the two channels. For \(n>0\), if \(|E_\Sigma|\le n|JG|/2\), then
\[
 \left|\frac{C_\Delta}{C_\Sigma}-\frac dn\right|
 \le \frac{2\big(|E_\Delta|+|d/n|\,|E_\Sigma|\big)}{n|JG|}.
\]
Measurement errors, if present, must be included before the division; fixed detuning can still make \(|G|\) exponentially small. If the known integer \(n>0\) is supplied, signed \(d\) can be recovered by calibrated rounding. If \(n=0\), no ratio is available, but a magnitude readout with controlled \(|JG|\) and error separates \(d=0\) from \(|d|\ge2\) without determining the sign. Mere closeness of a measured ratio to \(1\) or \(-1\) does not certify the borderline \(|d|=n\) without integer calibration or independent margin.

## 4. Finite-strip localization suffices for a named low-frequency test

No global ERH is needed for a low target if the finite line-only region is sufficiently wider than the target. Suppose all possibly off-line signed zeros/poles are at ordinate distance at least \(\Omega>0\) from \(\widetilde\tau\), and no near-target off-line signed orders occur. For an off-line mode with \(z=\beta-1/2+i(\gamma-\widetilde\tau)\), \(0<\beta<1\), the exact transfer gives
\[
 |G_{v,H,m}(z)|
 \le \exp((v+H)/2)
       \left(\frac{2m}{(1-\vartheta)H\Omega}\right)^m.
\]
This follows from \(|e^{zh}-1|\le2e^{h/2}\), \(|z|\ge\Omega\), and the offset. It also bounds distant on-line modes. The sum of signed spectral magnitudes against \(J\) is finite even without ERH, as before. In particular choose \(m=\lfloor(1-\vartheta)H\Omega/(2e)\rfloor\) to obtain remote suppression if its exponent beats \((v+H)/2\). For the exact finite calibrated case below simpler integer choices suffice.

**Liu's first pair, as a calibration and not a new computation.** In Liu's notation the first positive simple \(N\)-ordinate is in the interval centered at \(0.461442507\) with radius \(25\cdot10^{-9}\), labelled \(U'\) by Thm. 32.4 (its hypotheses are certified in Prop. 32.6). The next \(N\)-ordinate is near \(0.508782538\). The published Thm. 34.8, in the same fixed field, localizes the pair and gives holomorphy through height \(13.629854\ldots\), including these first pairs. We use only this **finite** localization and the nearest interval spacing as hypotheses for the estimator's error; the allocation tells us what the readout should converge to, not an input used to distinguish the two transfer phases.

Take \(\widetilde\tau=0.461442507\), integer \(H\), \(m=H\), \(\vartheta=1/4\), \(0\le v\le H\), hence \(h=3/4\). Other frequencies in the certified region have separation at least \(1/25\) from \(\widetilde\tau\), giving near-line leakage \((1-9/280000)^H\) times the absolute coefficient bound. All remaining possibly off-line modes have distance greater than 12, giving remote bound \((2/3)^H\) (use \(e<3\)). The contour term is \(O(e^{-3H/16})\); the trivial term at \(w=0\) is either subtracted exactly or \(O(e^{-H/8})\). Detuning shrinks the common target modulus by at most \((1-\eta^2h^2/24)^H\), and even the coarser \(|\eta|\le10^{-3}\) gives a loss far smaller than the near-line exponential rate. Since the known sum order is one, the translated ratio tends to \(d=-1\) with exponential quantitative error, uniformly for the indicated \(v\). This illustrative estimator was **not** evaluated over the resulting very long prime intervals, and is not an independent allocation proof or a claim that the finite-height certificate itself implies any global RH. It gives a finite-line-strip sufficient condition for exponential translated isolation instead of assuming ERH at arbitrarily high ordinates.

**A sharper mixed-width bound with explicit constants.** Use the original \(R=96\) arithmetic band. The two normalized exponential interval factors with roots 1 and 2, interval width \(\log 2\), have transform bounds \(4/|y|\) and \(16/(3|y|)\) on \(\Re s\le0\) (integrate the exponential, using denominators \(1/2\) and \(3/8\)). All other normalized convolution factors have modulus at most one there by positivity and nonpositive support. Thus \((4+y^2)|J(b+iy)|\le76/3\) for \(b\le0\). For each of the genuine real Hecke factors \(N,M_+,M_-\), the real logarithmic derivative of its completed function at 2 equals \(\sum_\rho\Re(1/(2-\rho))\) by the Hadamard identity in [Lagarias–Odlyzko Lemma 5.1](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=19). Each term is at least \(1/(4+\gamma^2)\). Those factors have respectively degrees 6,12,12, conductors \(P^4,P^8,P^8\), and even real gamma factors (as in [Liu §31](https://hexagonmath.org/pdf/2612.02665v1#page=103), also the conductor exponents follow from tame \(C_3\)-invariants). The gamma contribution at 2 is nonpositive, and \(|L'/L(2)|\le d\sum_{k\ge2}(\log k)/k^2<2d\). Using \(\log P<12\), the absolute spectral coefficient sums are therefore at most **912 for \(\Sigma\)** and **3648 for \(\Delta\)**. This bound counts multiplicities and does not assume they are simple outside the certified strip.

For completeness an explicit remainder constant is available on the left line. On \(w=-1/4+iy\), the functional equation bounds \(|L'/L(w)|\) for such a factor of degree \(d\) and conductor \(Q\) by \(\log Q+d(35+2\log(2+|y|))\): the Euler product at \(1-w\) is bounded by \(d\sum_{k\ge2}(\log k)/k^{5/4}<20d\), and the sum of the two \(\Gamma_{\mathbb R}'/\Gamma_{\mathbb R}\) terms is bounded by \(15+2\log(2+|y|)\) per gamma factor. For the latter bound, use the digamma series at real parts \(7/8,5/8\), split at \(\lceil |z|+1\rceil\) to get \(9+2\log(2+|y|)\), and shift \(-1/8+iy/2\) once, costing at most 8. This yields at most \(1100+50\log(2+|y|)\) for either channel on that line. Integrate with \(|J|\le\min(1,64/(3y^2))\), splitting at 5, to get a normalized contour remainder bounded by \(4000 e^{-3u/4}\). The trivial-order term on \(\Sigma\) is at most \(6e^{-u/2}\), and on \(\Delta\) is zero.

Now instead average over the sum of **\(H\) independent intervals of width \(1/2\)** and **\(\lfloor H/512\rfloor\) of width 128**, offset by \(v+H/4\). This is still contained in \([v+H/4,v+H]\). At \(\Omega\ge12\) the short intervals alone give \((1/3)^H\) before the growth factor, hence \((11/12)^H\) with \(v\le H\) and \(e<11/4\). At \(\Delta_0\ge1/25\) the long intervals alone give \((25/64)^{\lfloor H/512\rfloor}\). For the first pair \(|J(-1/2+i\tau)|>1/25\) directly: rotate the phase to the midpoint of the band and bound by \(e^{-\log(96)/2}\cos(\tau\log(96)/2)> (1/10)(2/5)\), using \(\tau<47/100\), \(\log96<23/5\) and \(\cos z\ge1-z^2/2\). At \(H=8192\) the near-line errors are at most \(912(25/64)^{16}<0.00027\) and \(3648(25/64)^{16}<0.00108\); the remote, trivial and contour errors are below \(10^{-6}\). If \(|\eta|\le10^{-3}\), the common attenuation is at least \(1-10^{-6}(H(1/2)^2+16\cdot128^2)/24>0.988\) by the same sinc Taylor bound. Consequently the ratio error bound above is less than \(0.1\) at the first simple sum zero with **exact** input prime-power measurements. This is a finite sufficient arithmetic budget, not an efficient numerical computation (its terminal prime bound is enormous), and no such prime sum was evaluated.

## 5. Adversarial checks on stronger deductions

1. **No spectral separation without a gap.** For any normalized nonnegative translate density of width \(H\), a second line mode at separation \(|\omega|\ll 1/H\) has transfer within \(|\omega|H/2\) of one after centering at the interval midpoint, by \(|e^{it}-1|\le|t|\). No uniform small leakage follows from bounded amplitudes alone. Two synthetic modes suffice; this does not assert such gaps occur among a given field's zeros.
2. **Finite-strip knowledge alone does not justify fixed width at late translates.** A synthetic off-line term \(e^{\alpha u+i\gamma u}\) with \(0<\alpha<1/2\) and \(|\gamma|\) above any fixed certificate has nonzero convolution multiplier for every finite repeated interval filter: \(e^{(\alpha+i\omega)h}\ne1\). At fixed \(H,m\) it grows like \(e^{\alpha v}\) and defeats late-translate decay. The joint growth \(m\asymp H\) and the remote gap inequality in §4 overcome this countermodel; the countermodel is not an actual zero claim.
3. **A single signed channel needs phase or calibration.** For even one mode, an arbitrarily small unknown detuning flips the measured phase at a sufficiently late translate. The ratio removes the common phase when the sum order is positive; without that reference, magnitude does not distinguish which of \(U,U'\) has a pole. Magnitude nevertheless tests existence via \(|d|\le n\) when both magnitudes are integer-calibrated.
4. **Rational data or entire induced factors are not signed allocation.** The CP104 order adversary can share the rational-character data of a nonnegative order assignment, because every rational-valued character sees \(U,U'\) with equal multiplicity. Even nonnegative orders for \(N,M_+,M_-\) allow \(n=0,d=\pm2\) with a large enough common background \(\operatorname{ord}(V+W)\). A simple product order \(n=1\) and parity only allow, for example, \(d=3\), hence orders \((2,-1)\). These are formal consistency countermodels, not actual A5 singularities. The signed compact ratio or another genuine arithmetic input is precisely what those assumptions omit.

**Verification boundary.** Exact controls concern the actual polynomial, discriminant, local Frobenius powering, finite ramified factor and transform bounds, not reproduction of Liu's extensive explicit-formula prime sums or zero isolation. The global top-field ERH and Artin holomorphy are not concluded.
