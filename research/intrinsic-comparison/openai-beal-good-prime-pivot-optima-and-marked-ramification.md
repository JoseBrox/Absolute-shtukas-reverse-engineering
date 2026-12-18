# Sharp good-prime pivots and an unbounded marked correction in Beal's actual covers

**Status.** For the two original profiles and the original flag charge, this computes the exact one-slot good-prime gain and its optimal continuous weight at every measured order \(m\ge3\). It also gives an exact obstruction to removing an unmeasured order-three loss and realizes that obstruction simultaneously with unbounded positive correction on genuine marked \(3\)-full triples. The result uses the source global inequality as an input; it is not an internal proof of that comparison, Beal's conjecture or the separate Lean argument.

**Source.** OpenAI, *Beal's conjecture and primes of order three*, pin d8a83e95f2784780115951f4e26343f0de305676, raw SHA-256 186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a. Actual [flags and contact L883–933](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L883-L933), [weight domain, slots and charge L1111–1158 and L1235–1266](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1111-L1158), [Witt readings, derivative rule and isolated gain L1440–1599](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1440-L1599), [chosen weights, increments and good-prime gains L1838–2130](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1838-L2130). The source allows \(w\ge0\); its restriction \(w\le c/2\) at L1856 is for evaluating convenient chosen weights, not a global constraint in the height theorem.

## 1. The isolated tests are exact in the one-slot model

Fix \(p\ge5\), so there are no frequency pairs, apart from irrelevant interval endpoints. In one marked unimodular integral chart write the primitive row as \([\alpha+s\beta]\). Put \(c=\mathrm v(s)\ge0\), \(d_*=\mathrm v(\partial s)\), \(d=\min(c,d_*)\). Take finite \(c\); at the flags themselves use the evident limiting statement. At frequency \(z\), put \(x=zw\ge0\) and write the actual input \(Y_1=T U,\ Y_2=T^{-1}V\), for \(U,V\in A_{\inf}\) and a bracket \(T\) with evaluation \(a\) of valuation \(x/2\). The source lift is \(\widetilde s=\langle s\rangle+\xi\,\partial s\), modulo \(\xi^2\).

The first pivot is exactly \(m_0=\min(x/2,c-x/2)\) by independent evaluation of \(U,V\). For the second, if \(x\le c\), bracket divisibility gives \(\langle s\rangle/T^2\in A_{\inf}\). The first kernel is exactly
\[
 U=-(\langle s\rangle/T^2)V+\xi U',\qquad V,U'\in A_{\inf}.
\]
After division by \(\xi\) its evaluated second outputs range over \(a\mathcal O_{\mathbb C_p}+a^{-1}\partial s\,\mathcal O_{\mathbb C_p}\). Therefore the first plus second pivot is \(\min(x,d_*)\). If \(x\ge c\), divide by \(\langle s\rangle\) instead and use
\[
 V=-(T^2/\langle s\rangle)U+\xi V',\qquad U,V'\in A_{\inf}.
\]
The second outputs now range over \((s/a)\mathcal O_{\mathbb C_p}+(a/s)\partial s\,\mathcal O_{\mathbb C_p}\), so the sum is \(\min(2c-x,d_*)\). The use of \(\theta(A_{\inf})=\mathcal O_{\mathbb C_p}\) makes these minima attainable; at ties one can choose either independent variable zero, so no cancellation changes the minima. These formulas prove the source tests for this fixed single-slot model as **equalities**:
\[
 I_1(x)=\min(x/2,c-x/2),\qquad I_2(x)=\min(x,d,2c-x).
\]
Moreover they are exact for rational weights and extend to real weights by the source continuity rule. Thus optimizing the source integrated \(g=(\int I_{a(z)}(wz)\,dz/z^2-Sw)/R\) is a sharp continuous optimization in this model. Nothing here equates separate lower bounds with true pivots at paired small primes.

## 2. Exact good-prime flag data

In the original \(D\) cover when \(B\) or \(C\) is divisible to order \(m\ge3\), put \(T_0=r\) or \(1/r\) according to the label, so \(T_0^2=p^m u\) with \(u\) an unramified unit. Divide \(U\) by the appropriate unramified flag \(\omega\), put \(U/\omega=1+T_0F\), and use \((U/\omega)^3=(1+T_0)/(1-T_0)\). The factor \(F\) is a unit and satisfies
\[
 -2+3(1-T_0)F+3T_0(1-T_0)F^2+T_0^2(1-T_0)F^3=0 .
\]
The derivative in \(F\) is a unit. The exact multiplication rule and the source unramified congruence give \(\partial\log T_0\equiv m/(2p)\pmod{\mathcal O_{\mathbb C_p}}\); in particular \(\partial T_0\) is integral since \(m/2-1>0\). The polynomial rule therefore gives \(\partial F\) integral. In any original flag basis, its \(s\) differs from \(T_0\) by a unit whose derivative is integral: \(U-\omega=\omega T_0 F\), and the row coordinate is an unramified unit times \(U-\omega\) divided by an unramified integral affine function of \(U-\omega\) with unit constant term. The unit-denominator polynomial rule applies again. Thus \(\partial\log s\equiv m/(2p)\) mod integers, independently of root choices. The exact **clipped** data for the source tests are \(c=m/2,\ d=c-\eta_p(m)\), with \(\eta_p(m)=0\) if \(p\mid m\), and \(1\) otherwise. When \(d=c\) no assertion is needed about possible higher derivative valuation.

For \(X\) measuring \(A\) with \(v_p(A)=m\ge3\), the two active flag quarters are unramified: \(t\) is obtained by simple-root lifting near \(i,-i\), and its unit cube-root covers use the unramified roots of unity. Their true flag coordinates have \(s=p^m u\) for an unramified unit. The data on each active quarter therefore have \(c=m,\ d=c-\eta_p(m)\). The other two quarters are treated at weight zero, where the source already gives zero gain. At all unit places the original zero-gain argument remains unchanged.

## 3. Closed optimal available rates

**The \(X\) profile.** With the source \(S_0=\frac12\log(2/\sqrt3),\ S_1=S_0+\frac12\log 3\), put \(E_j=e^{-S_j/2}\). On an active quarter the optimal weight and gain at contact \(m\), \(\eta=\eta_p(m)\), are
\[
 w_j^*=\frac{E_j}{2}\sqrt{m^2-\eta^2},\qquad
 g_j^*=\frac23\left(E_j\sqrt{m^2-\eta^2}-\frac m2\right).
\]
Indeed the two breakpoints \((m-\eta)/w,(m+\eta)/w\) are in \((1,4)\) at this critical point for all \(m\ge3\) (use \(m=3,\eta=1\) as the extremal ratio). Differentiating under the integral, the derivative changes sign at the product of the breakpoints \(4e^{S_j}\). The objective is concave in \(w\), since each cutoff is a minimum of affine functions. Thus the stationary point is globally optimal on this active flag. The mean with zero weight on the off quarters is exactly
\[
 \mu_X(m,\eta)=\frac{(E_0+E_1)\sqrt{m^2-\eta^2}-m}{6}.
\]
The improvement due specifically to \(p\mid m\) is \((E_0+E_1)/(6(m+\sqrt{m^2-1}))\), **of order \(1/m\), not a constant**. The leading coefficient is \((E_0+E_1-1)/6>0.1162793\), with error \(O(1/m)\). This is a sharp active-flag result and a stated zero-weight choice off, not a claim of an unrestricted cover/flag optimum.

**The \(D\) profile.** Write \(\rho=d/c\in[1/3,1]\), \(L_j=\sqrt{10}e^{S_j}\) (\(L_0=2\sqrt5/3^{1/4}\), \(L_1=2\sqrt5\,3^{1/4}\)) and \(v=w/c\). The exact maximum has \(w=cv\) and \(g=(10/13)c\,J\) with the following values:

| Flag | Condition | \(v\) | \(J\) |
|---|---|---|---|
| short or long | first branch: short \(\rho\le L_0/4\), long \(\rho\le4/L_1\) | \(\sqrt{\rho/L_j}\) | \(2v-\rho/2-1/5\) |
| long | \(\rho\ge4/L_1\) | \(2/L_1\) | \(v-1/5\) |
| short | \(L_0/4\le\rho\le 2L_0/(L_0+4)\) | \(2\rho/L_0\) | \(v+3/10-\rho/2\) |
| short | \(\rho\ge2L_0/(L_0+4)\) | \(\sqrt{\rho(2-\rho)/L_0}\) | \(2v-7/10\) |

To verify, normalize the pivots by \(c\). For \(v\le1/2\), the one-layer breakpoint is \(1/v\) in \([2,5]\) at the indicated candidates, and the two-layer active breakpoint is \(a=\min(2,\rho/v)\). The derivative of the unnormalized objective divided by \(c\) is \(\log(a/(vL_j))\), giving the first two rows. For \(v\ge1/2\), the entire one-layer interval is descending and the two-layer breakpoints are \(a=\rho/v,\ b=(2-\rho)/v\). The derivative is \(\log(2a/L_j)\) if \(b\ge2\), and \(\log(ab/L_j)\) if \(b\le2\), giving the last two rows. Direct integration of the linear pieces at these stationary points gives \(J\). All breakpoint bounds follow by substitution in their displayed \(\rho\)-ranges; \(3.3980<L_0<3.3982,\ 5.8856<L_1<5.8858\) suffice. The objective is concave globally, so this proof does not need any constraint \(v\le1/2\). The adjacent formulas agree at their endpoints.

In particular on short flags when \(m\ge14\), \(d=c-1\) already permits an optimizer with \(w>c/2\); \(d=c\) does also. On the final branch, using \(c=m/2\), the gain is
\[
 \frac{10}{13}\left(\frac{\sqrt{m^2-4\eta^2}}{\sqrt{L_0}}-\frac{7m}{20}\right),
\]
whose limiting slope \(>0.1480605\) per unit of \(m\) is strictly above the source guaranteed increment \(0.29349/2=0.146745\). Equivalently the \(c=d=1\) short increment is \(>0.296121\) in the single-slot model. The gain above the source's explicit short lower bound at order four plus its repeated increment **grows linearly** in \(m\), even without the \(p\mid m\) improvement. These values may be substituted as larger local lower bounds in the source's master inequality. The conclusion does not apply this one-slot optimization to the paired tests at 2 or 3.

### A finite-to-unbounded weighted correction in the actual height inequality

For \(m\ge25\), the last short branch applies even when \(\eta=1\). The loss relative to the new limiting slope times \(m\) is at most \(40/[13(2m-1)]\), using \(m-\sqrt{m^2-4}=4/(m+\sqrt{m^2-4})\), \(\sqrt{m^2-4}>m-1\), and \(L_0>1\). The source short guarantee at \(k=4\) is \(0.146745\,m-0.09902\). As \(40/[13(49)]<0.09902\), the new exact short gain exceeds even that full guarantee by \(0.0013\,m\) (not merely by comparison with the lower uniform rate \(mG_0(4)\)).

For a term \(T\), set \(\mathcal E(T)=.0013\sum_{p\ge5,\,v_p(T)\ge25}v_p(T)\log p\). On the source rational signed sum ordered by size \(A,B,C\), add the \(D\) inequalities in both orders (each larger term is measured on the short flag once), then combine the two \(X\) inequalities measuring \(B,C\), as in source L2893–2907 and L2940–2974. In the notation of the [shape-sensitive note](openai-beal-shape-sensitive-height-and-marked-density.md), let \(I=(2(R_D+C_D(q_{\mathrm{av}}))-F\log(1-a))/D_0\), \(D_0=.03120\), \(F=.17311\). The strengthened two-order \(D\) bound is \(\sigma_B+\sigma_C>\alpha H-I+(\mathcal E(B)+\mathcal E(C))/D_0\); then the two \(X\) tests give
\[
 \Sigma>\gamma H-\frac{K_{BC}+(z-\delta)I}{2z}
 +\frac{z-\delta}{2zD_0}\bigl(\mathcal E(B)+\mathcal E(C)\bigr).
\]
This is a uniform, explicitly marked improvement of the analogue obtained by summing the published scalar inequalities. The archimedean and bad-prime terms have not been altered. The high-order family below makes this additional term unbounded; it need not be a fixed positive proportion of the total height in that family.

## 4. Sharp off-flag loss on genuine nonsplit input

If \(X\) leaves an unmeasured \(B\) or \(C\) at order \(m=3\), then \(T=t\) or \(1/t\) satisfies \(T^4=p^3u\) for an unramified unit. Thus \(\mathrm v(\partial T)=-1/4\) exactly by the source unramified congruence and the compatible fourth-power rule. The maps \(U^3=\pm i(1+T)/(1-T)\), and the row in \(U\), have unramified unit determinants/derivatives and unit denominators in an appropriate integral chart, so the polynomial rule carries this **negative** valuation to \(\partial s\) exactly at all twelve marks. Changing any unimodular integral chart with unit denominator replaces it modulo integers by a unit multiple: the derivative of the fractional-linear transformation is a unit. Thus \(I_2\le-1/4\) for every \(w\), and at \(w=0\) equality holds. The \(X\) profile only has two-layer slots; its total measure divided by \(R=3/2\) is \(1/2\). The flag charge is nonnegative and zero at \(w=0\). Consequently the loss \(1/8\) cannot be improved by weights or a different rational flag in this isolated order-two model.

There is also a residue obstruction independent of the negative conormal. The limiting \(U\) satisfy \(U^6=-1\), and the slopes \((\zeta-\zeta^2 U)/(1-U)\) are the three conjugate pairs
\[
 -2\pm\sqrt3,\qquad (-1\pm\sqrt3)/2,\qquad 1\pm\sqrt3 .
\]
For instance substitute \(U=e^{i\theta}\), \(\theta=(2k+1)\pi/6\), in the rational function, which becomes \(-1/2-(\sqrt3/2)\cot(\theta/2)\); this is an identity of the algebraic roots. At a nonsplit prime \(p\equiv5,7\bmod12\) none of those reductions is an \(\mathbb F_p\)-rational line; their denominators are units. No rational primitive flag then even has positive contact. At split primes the residue obstruction disappears, but the weight obstruction remains in the present model. This does not prohibit genuinely different order profiles or nonrational/arithmetic comparison flags in a different theorem.

## 5. One actual progression with both sharp effects

Use the original \(E_9,Q\) and the [effective ratio-window selector](openai-beal-effective-marked-ratio-windows.md). Keep small formal neighborhoods of \(Q\) at \(S_0=\{2,3,73,271,919\}\), large enough in depth to maintain all five original valuation marks. The finite-field counts are \(\#E_9(\mathbb F_{73})=81,\ \#E_9(\mathbb F_{271})=243,\ \#E_9(\mathbb F_{919})=972\), so a modulus \(N_0\) ensuring this preservation has prime support in \(S_0\). On the same curve exact rational multiplication gives
\[
v_{13}(t(7Q))=v_{19}(t(7Q))=1 ,
\]
with good reduction order \(7\) at both primes. It matters to check the exact seed depth: at \(29\), the reduction order is \(5\) but \(v_{29}(t(5Q))=2\), so that prime does **not** supply a depth-one seed from this orbit. For this short Weierstrass curve \([-1]t=-t\), so every integral multiplication series is odd. For a formal point of positive depth an integer unit multiplier therefore preserves depth, and a \(p\)-multiplier raises it exactly one: the \(pt\) term dominates all terms of degree at least three.

For any integer \(L\ge1\), write the multiplier as \(n=7k\) and impose
\[
 k\equiv7^{-1}\pmod{N_0},\qquad
 k\equiv13^{L-1}\pmod{13^L},\qquad
 k\equiv1\pmod{19}.
\]
The moduli are pairwise coprime, so this is one nonempty arithmetic progression, preserving the original marks and giving exact formal depths \(L\) at \(13\) and \(1\) at \(19\). On \(E_9\) at either of the latter primes, \(v_p(X)=-2e,\ v_p(Y)=-3e\) at formal depth \(e\). Thus the two source variables \((Y\pm324)/(6X)\) have valuation \(-e\), and clearing their least common denominator \(h\) makes the numerator terms units while \(9h^3\) has valuation \(3e\). The retained \(3\)-mark ensures primitivity and \(3\)-fullness as in the source. In particular the **same term** \(9h^3\) has exact order \(3L\) at \(13\) and \(3\) at \(19\), together with all original five marks.

The progression step is a nonzero multiple of \(Q\). The ratio-window theorem applies with any starting translate of this orbit, so one may independently impose a real ratio window and force arbitrarily large heights. In a window where the numerator cube \(n_{\mathrm{cub}}^3\) is the smallest absolute term, label it \(A=m_{\mathrm{cub}}^3-9h^3\) and take \(B=-9h^3,\ C=m_{\mathrm{cub}}^3\). Then the actual \(D\) source cover measures the \(13\)-term on the short flags with the unbounded improvement above. The original \(X\) cover on those same labels leaves it unmeasured and retains the exact rational-flag obstruction at \(19\equiv7\bmod12\). This is a genuine finite-mark-to-unbounded pair of behaviors, not unrestricted freedom to assign independent local profiles.

Run **python3 check-openai-beal-good-prime-pivot-optima-and-marked-ramification.py** for exact affine-pivot checks, rational/algebraic checks of the optimizer regimes and numerical strict bounds, the algebraic slope factorization, and exact elliptic modular counts and formal seeds. The Witt equality and CRT family are mathematical arguments, not simulations of prisms or the large CRT progression.
