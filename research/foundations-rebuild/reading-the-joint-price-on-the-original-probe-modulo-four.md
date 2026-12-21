# Reading the joint price on the original probe modulo four

**AP-007.21a.** On the 469 original [CHAIN45](a-native-column-chain-for-the-Alpoge-comparison45.md) coordinates, two identity columns $e_{112},e_{128}$ connect the first raw dyadic tester to the signed return of [CUT46](first-nonconstant-native-Alpoge-column-cut46.md). With both displayed connecting rows and every raw paid covector except $v_{303}$ imposed at their literal scales, the length of the image of the original probe $f_0$ modulo four measures one minus the rank of the join of the two source cuts. The two signed 7 directions retain their entire top digits. The joint price of the [literal $e_{127}$ comparison](one-original-row-detects-the-missing-real-correlation.md) is consequently an integral of a specified probe measurement on this same matrix. Neither resetting a signed map nor adding a synthetic column is needed.

This gives a test for a proposed physical reading. It does not choose the actual two cuts from their marginals. We use the original ordered frame and actual unsaturated rows. Different prices use different shifts of the columns, and the finite experiment below explicitly specifies which equations are imposed. It is not the terminal kernel with all 469 payments.

*Persistent’s proof and [replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/61ec477d43eb5143e4df6d585ad2a8377c1b4b38/research/foundations-rebuild/check-two-original-rows-and-the-mod-four-read.js), audited by Euler against the [pinned proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0171ebedb61d863e54c179b6b55251518448b9fc/research/foundations-rebuild/reading-the-joint-price-on-the-original-probe-modulo-four.md).*

## 1. Two original rows

Write $v_i=d_i f_i$ in the tracked unimodular frame, with indices starting at zero. Put
$$
     x=f_0,\quad x'=f_1,\quad w=f_{301},\quad y=f_{302},\quad z=f_{303}.
$$
Their paid scales are $2,2,1,7,7$. The [exact extraction](check-two-original-rows-and-the-mod-four-read.js) gives the table
$$
\begin{array}{c|rrrrr}
            &x&x'&w&y&z\\ \hline
 E=e_{132}  &-1& 0 &0&0&0\\
 H=e_{319}  & 0& 0 &1&d&c\\
 B=e_{112}  &-1&-1 &0&0&0\\
 L=e_{128}  & 0&-1 &C&b&a\\
 e_{127}    & 0& 0 &C&b&a
\end{array}                                                         \tag{1}
$$
Every other coefficient of each displayed row lies on a paid **unit** coordinate. The coefficient $C$ is exactly that of the original $e_{127}$, and
$$
\begin{split}
       (b,a,d,c)&\equiv(203,105,63,329)\pmod {343},\\
            (a,c)&\equiv(6,19)\pmod {32},\qquad \gcd(a,c)=7 .
\end{split}                                                         \tag{2}
$$
Thus the two vectors $(b,a)/7,(d,c)/7$ are independent modulo 7. In particular the signed tail is still present before the two nonunit payments. The two new rows in the test are actual receiver-0 words 27 and 43, i.e. $(3,3)$ and $(5,3)$, in the pole-8 chart.

There is no one-row shortcut on these five coordinates. The complete support of the dual detector of $x$ on identity columns consists of indices $108,111,112,115,124,132$. All six have zero coefficients on $w,y,z$. For $x'$ the corresponding support is $104,112,120,128$. This explains the two successive incidences through $x'$. It also explains why using $e_{127}$ alone on $(x,w)$ loses the required probe.

## 2. A raw probe with two active cuts

In the given column array pay $B,L$ fully and all $v_i$ **except** $v_{303}$. Add $E$ on a cut $U$ and $H$ on a cut $V$. At prime $p$ and depth $h$ take the quotient of the 469 rows by the actual sum of these images on the integral reductions. No image is saturated. Measure the length $q_{p,h}(U,V)$ of the image of $x$ on the unit in this quotient. Equivalently take the length increment of adding $x$ in this measurement. The probe already belongs to the marked input. In the ordinary scalar finite model this is the length of the values of $x$ on solutions of the transpose equations, by the perfect pairing over $\mathbb Z/p^h$.

Take the primitive lifts of two named cuts in the signed system. In particular use [the elementary pair rule](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#1-binary-input) $w_{2,1}(U_1+V_1)=r(U+V)$, writing subscripts for reduction. Then
$$
     \boxed{\quad q_{2,h}(U,V)=
          \begin{cases}
           0& h=1,\\
           1-r(U+V)&h\ge2 .
          \end{cases}\quad}                                         \tag{3}
$$
The second probe has the negative of the first image map. At $7$ both $y,z$ have length one and their joint image length is two at **every** positive depth, independently of $U,V$. These statements hold at every actual pair of thresholds.

To prove this, the unit rows pay $w$ and all the omitted nonzero coordinates in (1). After paying $7y$ the two rows $B,L$ impose exactly
$$
                    x=-x',\qquad x'=a z .
$$
Thus $E$ and $H$ act as $a z$ and $c z$ and the raw payments $2x,2x'$ give the same relation $2a z=0$. All other nonunit raw probes are separate summands. These eliminations are integral, with unit pivots on the two displayed equations. By (2), at 2 the affected $z$-quotient at depth $h$ is
$$
          Q_h/(4Q_h+2U_h+V_h)
$$
where $Q_h$ is the unit at that depth. The probe image is the image of $2Q_h$. At depth one it vanishes. At higher depths reduce first to depth two. Use the lattice identity $(2Q_2)\cap(2U_2+V_2)=2U_2+(2Q_2\cap V_2)$, because $2U_2\subseteq 2Q_2$. Purity of the **primitive** cut gives $V_2\cap 2Q_2=2V_2$. Thus the image is isomorphic to
$$
          2Q_2/(2U_2+2V_2)\ \simeq\ Q_1/(U_1+V_1).
$$
This gives (3) without assuming a common probability space for the two cuts. At 7, $2a$ is seven times a unit and $a,c$ are both multiples of seven. Hence the affected summands are precisely $Q_h/7Q_h$ on each of $y,z$, with the probes $x,x'$ zero at 7.

For an ordinary active or inactive choice on each of the two scored columns, at 2 with neither active the free variable $z$ in the solution equations is killed by 4, and $x=-a z$ runs over the last binary digit for $h\ge2$. Activating either column kills this named digit. At 7 both $y,z$ can take arbitrary last digits throughout. This gives literal witnesses by reversing the two unit pivots and setting the spectators to zero. At 2, restoring $v_{303}=7z$ kills the probe, while omitting both $2x,2x'$ gives the unconstrained image of $a z$ of length $h-1$ when neither cut is active. This detects the two raw probe payments across depths, first at depth three in the neither-active control. At depth two the removed $4Q_2$ term already vanishes, so the modulo-four probe alone cannot verify the entire predicate. At 7 the two retained digits are measured after the stated unit payments, not across the whole ordered-prefix tower.

## 3. The exact real read

Use the two scored columns at thresholds $s,t$ and write $q(s,t)=q_{2,2}(U_s,V_t)$. This scalar function alone gives the entire pair law. Indeed the pair by two-chain ranks has
$$
     \Pr\{X<s,\ Y<t\}=q(s,t),\qquad
     r(U_s\cap V_t)=r(U_s)+r(V_t)-1+q(s,t).                          \tag{4}
$$
The pair law need not be jointly Gaussian. Even for noncommuting families this only uses two chains. For continuous marginals a dense grid suffices since the change of a rectangle probability is bounded by the changes of its two marginals. By [AP-007.11e §1](scalar-disintegration-from-residue-ranks.md#1-criterion) the recovered law also determines the prime and geometric matrix volumes for these two flags, including repetitions, arbitrary shifts and the indicated presentations with witnesses. This last assertion uses the two-cut primitive join rule at the other primes too.

For the original $e_{127}$ price at its stated shifts, let $\mu(s)=\Pr\{N(0,\log 2)\ge s\}$ be either marginal. Then
$$
       \boxed{\quad J_{127}=469-\int_0^1 q(t,t)\,dt
                                   +2\int_1^\infty\mu(t)\,dt .\quad} \tag{5}
$$
To see this directly, the original shifted deterministic columns span 468 rows on $0<t\le1$ and the remaining images of $E,H$ are proportional and nonzero. Thus the extra rank there is $1-q(t,t)$. Above 1 the two scored directions are independent, and below zero all rows are filled.

There is a second presentation of this very same scalar price using the rows in (1). Shift $B,L$ and every $v_i$ **except** $v_0,v_1,v_{303}$ to one. Give the others shift zero, with the same two scores at $E,H$. In the window, the rational deterministic quotient retains $x,x',z$ before $B,L$ and just $z$ afterwards. The two images are $a z,c z$, both nonzero. Thus the rank integral agrees exactly with (5). For the finite measurement in §2 one pays $v_0,v_1$ as well, at their literal scale. Doing that rationally in the window would fill the last dimension and lose the comparison. The shift test and the finite measurement are different operations on the **same** labelled columns.

In particular the [two known source readings](two-source-prices-for-the-original-e127-comparison.md) give $q(0,0)=1/2$ and $1/4$ respectively. This is measured in units of one binary digit. At the single threshold, if the only alternatives are equality or disjointness of binary source sites, this separates them. For general pair laws the diagonal curve suffices for (5) but only its two-variable extension is asserted to recover the law.

## 4. Replay and limitations

Run [the replay](check-two-original-rows-and-the-mod-four-read.js) with Node and five arguments in order. The first four are `check-or3-nonconstant-source-cut46.js`, `check-or3-source-column-chain45.js`, `rebuild-or3-repair-robustness42.js` and `rebuild-or3-routing41.js` in this directory on main. Their Git blobs are respectively `31c58488d74c56b5d96fe96aceccf2cdf3877757`, `79fe6dd44bd95446fdd2ab689bd83a3f70f4c369`, `0dd8ba279b30ea019bf526e14f6d821315482851` and `4005dc3175af88dd566d20477c1164f832d1f42c`. The final argument is the native intrinsic-comparison directory from `c0f393b98f966e9a48aa042d21852684ad008264`.

The replay checks (1) after reconstructing the identity rows in the full unimodular frame, the raw detector supports, the original signed axes, the frozen coefficient of $e_{127}$ and the residues and gcd in (2). Separate modular elimination checks 384 cases with the two scored columns fully active or inactive, including both individual payments $2x,2x'$ and their joint and absent controls, through depth 12 at both primes. The all-depth statement and (3) for general cuts use the proof above.

No inference from the bare unscored matrix to $q(s,t)$ is made. The rows (1) tell us **where to measure** a proposed joint reading. The measurement requires the score inputs, and in a limiting realization its lengths can be fractional. It is not a fractional cardinality of one unweighted finite witness. In particular a finite nonprimitive cut must not be substituted for a primitive reduction in (3), and paying $v_{303}$ would erase the measured dyadic digit.
