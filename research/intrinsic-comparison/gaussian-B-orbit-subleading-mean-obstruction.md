# A subleading untagged mean obstruction for the two-tail-prefactor mode

The [orbit-tag/buffer counterexample](gaussian-B-orbit-two-tail-prefactor.md) matches the two leading deconvolved Gaussian tail prefactors at every fixed bounded $W=w$. It nevertheless has a strict untagged obstruction not depending on an untouched physical cut. In the same mode,
$$
 \mathbb E[Q_{-A}\mid W=w]<\mathbb E[Q_c\mid W=w]
       \qquad\text{for all sufficiently large }w>0 .           \tag{1}
$$
Ordinary full-law equality would give $(Q_{-A},W)\overset{\rm law}=(Q_c+N,W)$ with an independent centered Gaussian $N$, so would violate (1). This conditional mean is of the *deconvolved* untagged pair, not a measurement of an extra physical/private projector. It also rules out matching an open rectangle by the same sum-blind Gaussian analyticity. The result allows arbitrary bounded pair controls in the central region as in the established constructions; the counterexample's stated outer phase and separated exterior are essential.

## 1. Conditional exterior and ideal centers

Keep exactly the hard gate, orbit tag, diagonal buffer $.97$, short/long arms $[-.7,.75]$, absolute cyclic orbit maximum $\Lambda$, and activation threshold $\alpha=.01$ of that note. The independently reindexed ordinary exterior is unchanged, including when the two common $B$ rotation choices are mixed with private selectors. Put $W=Z+\lambda T,\ z=2Z$, old $h=H_e/\epsilon$, where $\lambda=1/\sqrt2$. Conditional on $W=w$,
$$
 T\sim N(4\lambda w/3,1/3),\qquad z=2(w-\lambda T)\sim N(2w/3,2/3).
$$
The old standardized hidden $h$ and the uniform main rank remain independent of $(T,z)$; the two extreme-bin rotations $B_+,B_-$ have individual $N(0,\sigma'^2)$ laws. We use only their marginal uniformity, not independence between them. Write the ordinary ideal centers as random variables
$$
       U_\ell=-AT+\epsilon z+B_+,\qquad U_h=-cT+H_e+B_- .
$$
Their means given $W=w$ are identical, since
$$
      -(A-c)(4\lambda/3)w+\epsilon(2/3)w=0 .
$$
The proof below separates exponentially small corrections to these same leading linear means. All quantiles and normal conditioning statements are in the true Gaussian pair limit, not on a single finite rank grid.

## 2. High reading is exactly ideal outside a much rarer set

For $w$ large use the event
$$
 z\ge .64w,\qquad T\ge(69/50)z,\qquad
 |h|\le z/40,\qquad \Lambda\le z/20 .                         \tag{2}
$$
On (2), $z$ dominates positively, the buffer is off, so the possible negative reflection arm ends at $D=-.7z$. The standard far gate never acts on negative $D$ for these old labels. At $D\le-T$ the score is therefore $cD+H_e+B_-$, and the desired lower-tail quantile candidate is $U_h$. For negative extreme-bin $D$ between $-T$ and the finite contrast cutoff, unchanged values are above the candidate. Reflected values can occur only for $D\ge-.7z$, hence are at least $-.7cz-\epsilon z+B_-$, also above it because
$$
                  (.68)c>\epsilon(1+1/40).
$$
For $D\ge-D_0$ with a common fixed extreme-bin bound $D_0$, any score is at least $-cD_0-\epsilon z-\Lambda$. It is still above the candidate for large $z$, since $1.38c-\epsilon(1+1/40)-.1>0$. All bounded-core edits are absent at such large old visible labels. Thus $Q_c=U_h$ exactly on (2) (the quantile boundary may be taken in the usual continuous normal sense on the correct tail).

The conditional failure of (2) is at most $C e^{-w^2/12500}$ for some constant $C$:
* $z<.64w$ is a Gaussian lower tail with exponent greater than $.0005w^2$.
* $T<(69/50)z$ is $T<(2\rho/(1+2\lambda\rho))w$, where $\rho=69/50$. Its gap from the conditional mean exceeds $.0074w$; variance $1/3$ then gives exponent $>.00008w^2$.
* On $z\ge.64w$, failure of $|h|\le z/40$ has exponent at least $.000128w^2$, and the $64$-rotation union bound for $\Lambda>z/20$ gives exponent $>.0012w^2$.

The exact inequalities are in the checker. In both readings absolute input quantiles satisfy a bound of the form
$$
           |Q_t|\le |t||T|+\Lambda+|H_e|+\epsilon|z|+C_0
$$
by pointwise comparison with $tD$; the ideal $U_t$ have the same form. All their conditional twentieth moments have $L^{20}$ norm $O(1+w)$ at fixed $w$, using the finite Gaussian orbit maximum. Hölder then yields
$$
    |\mathbb E[Q_c-U_h\mid w]|
      = O((1+w)e^{-(19/250000)w^2}) .                        \tag{3}
$$
Here $19/250000=.000076$. No sign claim on this high correction is needed.

## 3. Low reading has a negative correction of a heavier exponential order

On $T>D_0$, $z\ge.64w$, $H_e\le\epsilon z$, every $D\ge T$ has constant $B_+$ and hidden value at most $\epsilon z$, whether the new mode is standard, reflected or off. This contrast set has mass $\Phi(-T)$. Thus $Q_{-A}\le U_\ell$ there. Its complement has much smaller conditional probability $O(e^{-w^2/2000})$: $T\le D_0$ is a far Gaussian tail, $z<.64w$ has exponent above $.0005$, and $h>z\ge.64w$ is far rarer. The same moment bound shows that the expectation of the positive part of $Q_{-A}-U_\ell$ is $O((1+w)e^{-19w^2/40000})$.

Now take $T$ within one of its conditional mean, $|h|\le1$, and
$$
                       B_+\in[.01z,.01z+1].
                                                               \tag{4}
$$
For these labels $z=(2/3)w+O(1)$, $T/z\to\sqrt2$, and the visible label dominates, positively and outside the buffer. Since $\Lambda\ge B_+\ge .01z$, the reflection is active on every $D$ with $D/z\in[.73,.74]$. These are positive extreme-bin inputs, with score bounded by $-.73Az-\epsilon z+B_+$. Their Gaussian contrast mass dominates $\Phi(-T)$ for large $w$, since its logarithmic quadratic rate in $z$ is no smaller than $-.74^2/2$ while the rate of $\Phi(-T)$ is $-1$. Hence
$$
       Q_{-A}\le -.73Az-\epsilon z+B_+
                    \le U_\ell-.07 z .
$$
For the last inequality use $T/z<1.43$ eventually and $2\epsilon-.70 A>.07$. These are comparisons at fixed old labels: the rare Gaussian orbit shift makes the reflection operative at the conditional low cut, not an independently sampled fluctuation in $D$.

The first two events of (4) and its context have fixed positive conditional masses independent of $w$. For each such $T,z$, integrating $B_+$ over the displayed unit interval gives the lower bound of the Gaussian density at its right endpoint. Therefore the probability of this reduction event is at least $e^{-(3/50000)w^2}$ for all sufficiently large $w$, because
$$
       \frac{(.01)^2(2/3)^2}{2\sigma'^2}<3/50000=.00006 .
$$
The $z$ shift of order one and fixed normalizing factors are absorbed by the strict exponent margin. Combining with the bound on the positive part gives, for some $c_1>0$,
$$
   \mathbb E[Q_{-A}-U_\ell\mid w]
      \le -c_1 w e^{-(3/50000)w^2}
               +O((1+w)e^{-19w^2/40000}) .                   \tag{5}
$$
Since $3/50000<19/250000$, (3) and (5) prove (1). The estimates are uniform over the two prescribed $B$ choices and bounded-core selector mixtures with common bounds, so choosing such a mixture to match other declared moments does not erase this diagnostic.

This is a subleading ordinary obstruction independent of retaining any old guard, despite exact two-sided leading deconvolved Gaussian tail prefactors at fixed $W$. It uses a different regime, $W\to+\infty$ and an exponentially small $B$-trigger event under that conditioning. It is not a general impossibility statement for different reflection-routing rules or phases violating separated exterior.

## 4. Exact logarithmic rate of the correction

In fact let $\alpha=1/100$ and
$$
       d_*=\frac{\alpha^2(2/3)^2}{2(\sigma'^2+\alpha^2(2/3))}.
$$
The strict discrepancy in (1) has the exact logarithmic rate
$$
 \lim_{w\to+\infty} w^{-2}
  \log\!\left(\mathbb E[Q_c\mid W=w]-\mathbb E[Q_{-A}\mid W=w]\right)
                 =-d_* .                                    \tag{6}
$$
This is a rate in the parameter $W=w$, and is distinct from the fixed-$W$ leading prefactor result for $Q$-tails.

For the matching **upper** bound on correction magnitude, note first that low is exactly $U_\ell$ on (2) whenever $\Lambda<\alpha z$, so the reflection is off. On the positive extreme interval from the fixed bin threshold up to $.9z$ the unfired hard-gate values share $B_+$ with the transferred candidate; that interval's minimum exceeds the candidate because $A(1.38-.9)>\epsilon(1+1/40)$. On bounded or negative contrasts use the $B$ maximum bound as before: $A(1.38)-\epsilon(1+1/40)-.1>0$ puts those scores above the candidate for $z$ large. Beyond $.9z$ the pure monotone transferred bin supplies the exact conditional quantile at $T$. Thus outside faster exceptions from (2) a nonzero low correction requires $\Lambda\ge\alpha z$. Its probability is bounded by the union of $128$ normal events
$$
           \pm B_j-\alpha z\ge0 .
$$
At fixed $W=w$ each such Gaussian has mean $-\alpha(2/3)w$ and variance $\sigma'^2+\alpha^2(2/3)$, by independence of the old rank and $z$. This gives exponent at most $-d_*$. For the expected correction rather than just its probability, use Hölder with arbitrarily high moment order: all fixed conditional $L^r$ norms of the basic envelope are $O_r(1+w)$. Letting $r\to\infty$ after the exponential limsup preserves the rate $-d_*$. The other exceptional probabilities and (3) have strictly faster rates.

For the **lower** bound replace the auxiliary restriction $T$ within one of its unweighted mean by the actual Gaussian tilt: use $0\le B_+-\alpha z\le1$, whose conditional probability has exact exponent $-d_*$. Given this scalar value in $[0,1]$, $z$ is another Gaussian with
$$
  \mathbb E[z\mid W=w,\ B_+-\alpha z=u]
    =\frac{2}{3}\frac{\sigma'^2}{\sigma'^2+\alpha^2(2/3)}\,w+O(1)
      \qquad(0\le u\le1),
$$
and fixed variance; the bounded correction is uniform in $u$. The coefficient lies between $.6665$ and $2/3$, so $T/z=(2w/z-1)/(2\lambda)$ is eventually in a fixed interval within $(1,1.43)$ with probability tending to one under this tilted event. The old $|h|\le1$ restriction has a fixed positive mass. The reflected contrast band $[.73z,.74z]$ then supplies the same negative reduction of at least $.07z$, of order $w$. Hence the expectation of the negative part has lower exponential rate at least $-d_*$. The positive low corrections and the high mean deviation decay strictly faster, so there is no sign cancellation. This establishes (6) for the phase with either of the two $B$ options and their allowed mixtures.

[Exact checker](../../computations/check_B_orbit_subleading_mean_obstruction.py).
