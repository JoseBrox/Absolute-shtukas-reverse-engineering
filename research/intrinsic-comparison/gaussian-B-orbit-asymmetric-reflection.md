# A shared-$B$-orbit reflection matches the right exponent, but fails on the left

This is a genuine phase beyond the [$B$-blind positive-reflection theorem](gaussian-positive-reflection-mass-obstruction.md). It preserves the exact inactive product reindex, the two extreme full-$Y$ conditional residual laws, and literal physical/parity projectors. In the deconvolved law the **right** Gaussian-tail rate of $Q_{-A}$ exactly equals that of $Q_c+N(0,\Delta)$, thus invalidating the old strict right-exponent comparison for this broader class. The **left** rates remain incompatible, so this is not full-law equality or an example matching an open rectangle.

## 1. Exact pair involution and shared-$B$ commutation

Let $M=\max(|h|,|z|)$ and, on the one shared $B$ rank $b$, let
$$
        \Lambda(b)=\max_{0\le j<64}|B(b+j/64\bmod 1)|.
$$
On finite cyclic registers of length a multiple of 64, this statistic is exactly invariant under every allowed cyclic shift. Take $\alpha=1/100$ and fixed large $L$. Outside bounded core changes the new local pair rule at each fixed physical $D$ and invariant $\Lambda$ is:
* if $M>L$, $\Lambda\ge\alpha M$, and $D/M\in[-7/10,3/4]$, apply the reflected exchange $(h,z)\mapsto(-z,-h)$;
* otherwise use the hard sign-matched far gate of threshold $9/10$ from [the gated proof](gaussian-gated-far-tail-rigidity.md), or identity off its support.

The reflected criterion is invariant under reflection and the ordinary swap, since both preserve $M$ and leave $D,\Lambda$ fixed. The two nontrivial choice regions are disjoint since $|D|/M\le3/4<9/10$ in the reflected region. In the standard-swap branch the sign of the dominant coordinate is also invariant (ties may be fixed in that branch). Thus at **every** fixed $D$ and $\Lambda$ the pair map is an involution, including negative contrast and old private labels of either sign. The full chart conjugating permutation need not square to identity, because it also includes the independent cyclic shift instruction.

On the two mirrored edges the local pair maps act on disjoint private pairs, both reading only the invariant $\Lambda$ of their shared rank. Rotating $b$ does not change $\Lambda$ and hence cannot change the other edge's rule. Any old bounded shutter is unchanged since the new modes start outside that core. The exact inactive joint reindex is therefore still a product bijection: from output $(U_f^\circ,b^\circ)$ read $\Lambda(b^\circ)=\Lambda(b)$, invert the inactive private pair map on that invariant level, then subtract its cyclic shift using the recovered old pair. This proves the same ordinary exterior independence in the pair Gaussian limit, even though the local pair operation is now $B$-rank-dependent. All operations use actual integral permutations, and preserve the fixed physical/parity projectors and native chart tests by conjugacy. Finite arbitrary-subset controls serve the same selected split two-flag arithmetic comparisons; no unrestricted mixed multi-flag arithmetic is claimed.

For a coupled ordinary conditioning $Y=y\to\pm\infty$, $|z|\to\infty$ while the old cyclic rank is fixed and $\Lambda(b)<\infty$ almost surely. Thus the reflected rule is eventually off for **all** active contrasts at these fixed labels. The base hard gate gives exactly the old matched extreme centered Gaussian residual laws. The new operation has positive mass for arbitrarily large old $z$ on the small-rank-endpoint sectors where $\Lambda$ is large; it is not a bounded-core edit. A large onset $L$ also leaves the old finite named cut sign proofs on their bounded good events unchanged; their covariance support estimates apply after the same finite sign calibration. No literal retention of the prior countably many unbounded patch choices is claimed.

## 2. Fixed deconvolved conditioning: notations and support sides

In the separated exterior representation the required law identity is still
$$
    (Q_{-A},W)\overset{\rm law}=(Q_c+N,W),\qquad
    W=Z+\lambda T,\quad N\sim N(0,\Delta)\text{ independent}.
$$
Fix $W=w$ and put $R=-T$, so $R$ is conditionally normal of variance $1/3$ and $z=2w+2\lambda R$. Write $b_*=2\epsilon\lambda$, to distinguish this constant from the old cyclic rank $b$. Then $c-b_*=\lambda(5p-2)>0$, and $.7 c>\epsilon$. For $|R|$ large, $|R|/|z|\to1/\sqrt2$, strictly between $.7$ and $.74$. On the contrast subset
$$
                   [-.74 |z|,\, R+1]
$$
the Gaussian mass is at least $\Phi(R)$ for all sufficiently large $|R|$: it omits a negative tail with magnitude threshold $>.74|z|$, whose mass is smaller than $\Phi(R+1)-\Phi(R)$. More explicitly the included extra unit interval has density at least $\min(\phi(R),\phi(R+1))$ while the omitted tail is at most $\phi(.74|z|)/(.74|z|)$. On this subset the standard gated swap is off since $|D|<.9M$. In the active reflected branch $\Lambda\ge\alpha M,\ M>L$, the entire subset above $-.7M$ is reflected; the remaining negative portion is unreflected but has $cD+H_e\le-.7cM+H_e\le0$. Consequently there
$$
  Q_c(\Phi(R),H,Z)\ \le\Lambda +\max(0,(c-b_*)R+C(w))
                                                               \tag{1}
$$
on the active-reflection label sectors. This uses $-\epsilon z=-b_*R-2\epsilon w$ and is valid also for $R\to-\infty$.

On the inactive sectors with $M>L$ and $\Lambda<\alpha M$, no part of that contrast subset swaps or reflects, so the quantile is at most $c(R+1)+H_e+\alpha M$. For $M\le L$ both private values and $R$ are bounded at fixed $W=w$, so the quantile is at most $\Lambda+C(w)$. Bounded exceptional ranges of $R$ outside the just-used subset estimate do not enlarge the exponential rate: $z$ is bounded there; one may use the appropriate half-line contrast subset, or a finite fixed contrast interval of mass exceeding the bounded $\Phi(R)$, on which the standard swap is off for all sufficiently large $|h|$. If $\Lambda<\alpha M$, this gives a bound $(1+\alpha/\epsilon)(H_e)_++C(w)$. If $\Lambda\ge\alpha M$ and $|h|$ is sufficiently large, that finite contrast interval lies entirely in the reflected gate, so the bound is $\Lambda+C(w)$; if $|h|$ is bounded it is the same up to enlarging $C(w)$. These observations also handle any bounded-core permutation.

Since $M\le |H_e|/\epsilon+|z|$, the inactive Gaussian upper scale is no more than
$$
              (c+2\lambda\alpha)^2/3+(\epsilon+\alpha)^2<.1 .
$$
Indeed the negative $R$ and negative $H_e$ parts do not enlarge the bound, as $c>2\lambda\alpha$ and $\epsilon>\alpha$. Equation (1), the finite Gaussian maximum for $\Lambda$, and the other cases consequently give a high conditional right-tail upper scale of $\sigma'^2+(c-b_*)^2/3$.

## 3. Exact right-hand exponents: they match after deconvolution

For the matching high lower bound require old $|h|\le1$ and let the Gaussian comparison variable be $(c-b_*)R+B_+$ at fixed $W=w$. Here $B_+$ is the old extreme-positive-bin rotation of the uniform shared rank, defined on every old label. Along the Gaussian upper-tail saddle, conditional on this variable tending to $+\infty$, $R,B_+$ both tend to $+\infty$ linearly and
$$
       \frac{B_+}{z}\ \longrightarrow\
       \frac{3\sigma'^2}{2\lambda(c-b_*)}
       =\frac{3\sigma'^2}{p-2\epsilon}>\alpha
       \qquad \text{in conditional probability}.
$$
This is an ordinary normal regression computation (the two independent variances are $1/3,\sigma'^2$). Hence $\Lambda\ge B_+>\alpha M$ on an event of conditional probability tending to one, since $M=z$ for bounded old $h$ and $R\to+\infty$. The positive contrast points $D\ge R-1$ are in the extreme bin. While the upper range $.75z$ is not crossed they reflect, yielding score at least $(c-b_*)R+B_+-2\epsilon w-c$. Beyond that range their hidden value is at least the old bounded $H_e$ (any standard transfer has $+\epsilon z$), hence also satisfies the same lower bound for large $z$. The contrast mass is strictly larger than $1-\Phi(R)$, which gives the indicated quantile lower bound. Thus the high raw conditional right exponential variance is **exactly**
$$
                         v_h^{\rm right}=\sigma'^2+(c-b_*)^2/3 .
$$
We use “variance” here only for the logarithmic Gaussian tail scale $v$ in $\log\Pr(Q>x\mid W=w)\sim -x^2/(2v)$, not for the actual variance of that conditional law.

The low right upper scale remains at most $\sigma'^2+A^2/3+\epsilon^2$, by the low rare-sector proof for signed exchanges of either contrast sign. That upper bound used the maximum over fixed Gaussian rotations, not independence of the decision from the old rank, and it applies unchanged. For a matching low lower bound go to the upper saddle of $AR+H_e+B_-$, again at fixed $W=w$. Conditional on this comparison score tending to infinity, $R,H_e,B_-$ have positive linear conditional means and fixed residual covariance. In particular
$$
           \frac{h}{z}\ \longrightarrow\
                 \frac{3\epsilon}{2\lambda A}
                 =\frac{3\epsilon}{1-p}<1 .
$$
Thus with conditional probability tending to one the old $h,z$ are positive and $M=z$. On the negative tail $D\le-R+1$ the new reflection is off, since $-R/z\to-1/\sqrt2<-7/10$. The standard far swap is also off by sign. These points yield $Q_{-A}\ge AR+H_e+B_- -A$ and prove the exact low right scale
$$
                        v_\ell^{\rm right}=\sigma'^2+A^2/3+\epsilon^2 .
$$
For adding the independent $N$ to high, the same upper Gaussian envelopes add its variance $\Delta$, and the same positive-saddle lower construction works with $N$ in the conditioning score (its addition does not change the ratio of the linear conditional means for $B_+$ and $R$). Crucially,
$$
                 v_h^{\rm right}+\Delta
                        =\sigma'^2+(c-b_*)^2/3+\Delta
                        =\sigma'^2+A^2/3+\epsilon^2
                        =v_\ell^{\rm right}.
$$
So the exact right-exponent comparison responsible for prior no-go proofs no longer separates the two sides. Neither their right-tail prefactors nor their full distributions are identified by this computation.

## 4. Independent adverse test: the opposite tail still differs

Simultaneously reverse all Gaussian coordinate signs, the visible and hidden labels and the packet rank; the negated pair now poses a right-tail test. The gate interval becomes $[-3/4,7/10]$. The old $B$ rotations may reverse their circle direction under this representation, but remain a finite list of normal-rank rotations with fixed extreme-bin values; $\Lambda$ is invariant under sign reversal as well as those shifts. Exterior variance gap and independence are unchanged.

For the transformed high reading at fixed transformed $W$, take the old positive hidden slab $H_e\in[\epsilon z-1,\epsilon z]$ as $R\to+\infty$. It has $M=z$. For all $D\ge R-1$, $D/M$ eventually exceeds $7/10$ because $R/z\to1/\sqrt2$, so the new reflection is off on the entire tail subset. A standard swap can only increase the hidden contribution there. Thus the same slab Gaussian tilt as in the gate-free proof yields a lower scale at least $\sigma'^2+\Delta+(c+b_*)^2/5$ for the transformed high plus noise. The transformed low upper remains bounded by $\sigma'^2+A^2/3+\epsilon^2$, by the two-sided reflected rare-sector proof. Their gap is
$$
              \epsilon/3-(1-7\epsilon)^2/60 > 7/120 .
$$
This is a true untagged left-tail contradiction to the required law identity for the explicit phase. Finite charts have exact permutations and fixed declared integral tests; the saddle and exponent statements are for the Gaussian limit only. Choosing both gate edges to cover both saddle directions would require a new analysis of the low exponents, and is not treated here.

## 5. The evident symmetric repair does not fix the left

Replace the reflected interval by $[-3/4,3/4]$, keeping the same $B$-orbit statistic and gated base. It is still an exact integral phase with the same extreme conditional residual laws. The high right scale stays $\sigma'^2+(c-b_*)^2/3$ by essentially the same bounds. But the low right scale now also falls, to $\sigma'^2+(A-b_*)^2/3$.

For the low upper bound when $|R|$ is large, use $[-R-1,.74|z|]$, whose Gaussian mass is at least $\Phi(R)$ by the same unit-interval comparison. Every point in this subset satisfies $|D|<.75M$ eventually, so with active reflection its score is at most $A(R+1)-\epsilon z+\Lambda$. Inactive sectors are bounded as before by a Gaussian maximum with scale at most $(A+2\lambda\alpha)^2/3+(\epsilon+\alpha)^2<.11$, or by $\Lambda+C(w)$ when $M$ is bounded. These scales are below the stated activated low scale. For its lower bound take bounded old $h$ along the upper saddle of $(A-b_*)R+B_-$, where $R,B_-$ grow and $\Lambda/M>\alpha$. On $D\le -R+1$ the near part is reflected and obeys the desired lower threshold from $-AD-\epsilon z+B_-$. Farther below $-.75 z$ the gate may perform an ordinary swap, which cannot happen on the negative side for old $z$ positive and dominating $h$; the hidden value there is the bounded $H_e$ and the score is still above threshold. The strict contrast-tail mass argument yields the matching lower Gaussian rate. All exterior cancellation and extreme-law assertions remain as before; the sign symmetry now gives the same exponent obstruction in either tail. In fact
$$
      \Delta+\frac{(c-b_*)^2}{3}-\frac{(A-b_*)^2}{3}
                  =\frac{\epsilon}{3}+\frac{2\epsilon^2}{3}>0.
$$
Hence the deliberate asymmetry in §3 preserved the low right saddle while suppressing the high one. Merely widening the reflection to catch both reflected high saddles also suppresses both low saddles and restores a strict ordinary law obstruction.

[Exact checker](../../computations/check_B_orbit_asymmetric_reflection.py).
