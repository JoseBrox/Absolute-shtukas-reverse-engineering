# A full-roster charge difference for the small-parameter Hermite path

Use the [actual widened CP397 gain roster](native-or3-same-actor-rough-prime.md) and [the exact cubic projection](native-or3-hermite-infinity-peeling.md). In this note \(s=p/4\) is the high sheet, \(p=5764903\), \(Q=5764817\), \(r=4608\), and \(1\le N\le52\) is an integer. In the source cone write
\[
 a=Ny,\qquad u=\zeta_{F+Nd}(c),\qquad h=a\dotplus u,\qquad
 F=\mu b,\quad d=b.\mathrm{drop}\,1 .
\]
In the high sheet \(y\) uses the literal conjugate. The common full-norm frame for \(h\) is the actual ordinary tuple \((\kappa,c)\), with profile \((Nb,F+Nd)\): the graded shear to the marked complex value is allowed because \(Nb\le F+Nd\). The corresponding frame for \(a\) has \(\|a\|=N\sqrt{2\log5}\). Keep all actual records and right probes. Let \(B\) denote the roster's normalized sum of local pairings against those probes, with the charge convention \(H^B\) subtracting \(B\).

**Result.** In this range the literal charge difference satisfies
\[
 B(h)-B(a)>2\,653\,387\,588\,390\,600.
\]
At either \(Q\)-place, the boundary subtotal alone is already positive for \(1\le N\le4800\). The result identifies a difference of actual charges; in particular, it is not a lower bound for the directly charged cone-add construction or for intrinsic height.

## Boundary calculation

Let \(t_Q=r2^{24}\,\mathrm{Info}(V\bmod Q^r)\), with both coordinates, at either split place. For \(h\), use the [integer-coordinate Frobenius frame][frame] on the actual \((\kappa,c)\) in the same selected cone. Frobenius in that coordinate frame is the identity. The old boxes supply exact uniformity of the two integer residues modulo \(Q^r\). The [fixed-place digit estimate][exchange] has depth \(2\) and support in \([s,45s/8]\), verified separately for this sheet. This endpoint is at most \(2^{24}\) and \(Qs\); the bound concerns support, not profile amplitude. The norm and Lebesgue integrals use \(d\mu/\mu\) and \(d\mu\) in the respective source conventions. In particular
\[
 \operatorname{LebWeight}(b)=17s/2,\quad
 \operatorname{LebWeight}(d)=31s/8,\quad
 \operatorname{LebWeight}(\mu b)=435s^2/16 .
\]
It follows at each place that
\[
 \beta_Q(h,t_Q)\ge 4606\big[(435/16)s^2+(99/8)Ns\big].
\]
The right probe has norm \(r2^{24}\sqrt{2r\log Q}\). The unit-norm pairing estimate gives \(\beta_Q(a,t_Q)\le DN\) for \(D=53\,280\,000\,000\,000\), by exact squaring using \(\log5<1.61\), \(\log Q<16\). Set \(C=4606(435/16)s^2=66588188323641866490/256\). Thus the difference at each boundary place is at least \(C-ND\), positive up to \(N=4800\).

## The actual rough roster

At every potentially contributing rational rough prime \(P\), the actual probe is the source staircase \(t_P=\zeta_\theta(V)\). The [staircase formula][stair] has \(\theta_{\tau,j}=(r-j)\mu\) on the occupied count digits of sheet \(\tau\), since the profiles lie below \(2^{24}\). Integrating its square against \(d\mu/\mu\) and using the count in each sheet gives
\[
 \|t_P\|\le r\sqrt{(435/16)(1+s^2)}.
\]
The source [rough-place construction][rough] has full norm and finite support on the unchanged locally defined \(V\); the digit point is centered. Apply the [full-norm acuteness rule][rules] to \(h\), which has full norm in its actual integer frame, and the centered finitely supported point \(t_P\). It yields \(\beta_P(h,t_P)\ge\langle h,t_P\rangle\ge0\). No relation between reduced \(a\) and reduced \(u\) is needed. The unit-norm pairing bound gives \(\beta_P(a,t_P)\le EN\) with \(E=62\,350\,000\,000\), as follows by squaring \(r\sqrt{2\log5}\sqrt{(435/16)(1+s^2)}<E\) with \(\log5<161/100\).

The published roster sets zero-gain probes to zero and includes only possible inert primes \(Q<P<45p/32\). There are exactly 74,360 rational primes \(P\equiv3\bmod4\) in that interval, with endpoints 5,764,903 and 8,106,871. The two boundary degrees contribute a total weight \(\log Q>15\). Each inert weight is \(\log P<16\). The lower bound, even allowing the worst estimated rough terms, is therefore
\[
 15(C-ND)-16\cdot74360\,NE .
\]
It decreases with \(N\), and at \(N=52\) equals \(679267222627997350/256\), which gives the displayed strict estimate. The two elementary logarithm bounds can be certified with \(e<11/4\) and \(e^2>331/45\); for \(\log5<161/100\) use the positive exponential Taylor sum through term 7.

## Consequence for one accounting method

If an exact additive correction \(w\) satisfies \(h\dotplus w=a\), and one **adds the ordinary prices of the two pieces separately** before subtracting the target charge, the conversion term is
\[
 H^B_M(w)+B(h)+B(w)-B(a)
 \ \ge\ B(h)-B(a),\qquad M\ge\operatorname{Lip}(B).
\]
Indeed every shifted-height objective for \(w\), after adding \(B(w)\), is at least \(c'+(M-\operatorname{Lip}(B))d(w,z')\ge0\) for its ordinary witness \((z',c')\); take the infimum. This neither requires \(w\) be centered nor equates the shifted envelope with an ordinary envelope. **This term does not appear as a required surcharge in the direct subadditivity \(H^B_M(h\dotplus w)\le H^B_M(h)+H^B_M(w)\).** The estimate does not show that an antipode is expensive in that directly charged method. Nor does it exhibit an antipode with useful direct charge. No all-\(N\) claim or intrinsic height obstruction is made.

For reproducibility, the inert-prime count can be obtained by the following independent-friendly whole sieve (a segmented sieve over the interval also gave the same count and endpoints).
```python
from math import isqrt
Q, p = 5764817, 5764903
top = (45*p - 1)//32
prime = bytearray(b"\1") * (top + 1)
prime[:2] = b"\0\0"
for q in range(2, isqrt(top) + 1):
    if prime[q]:
        first = q*q
        prime[first::q] = b"\0" * ((top-first)//q + 1)
P = [x for x in range(Q+1, top+1) if x % 4 == 3 and prime[x]]
assert (len(P), P[0], P[-1], sum(P)) == (74360, 5764903, 8106871, 515429919944)
```

Two independent proof checks of the local frames, staircase estimate, prime counts and rational bounds. No Lean compilation claimed.

[frame]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/DigitPoint/LocalFrame.lean#L90-L101
[exchange]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/FixedPrime/DigitExchange.lean#L155-L181
[stair]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/ExplicitFormula/LocalPrimeSide.lean#L35-L48
[rough]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/HeightLowerBound/Main.lean#L59-L100
[rules]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L218-L228
