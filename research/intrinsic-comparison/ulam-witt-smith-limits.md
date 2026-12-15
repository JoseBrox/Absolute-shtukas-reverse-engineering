# CP-S17-W2. Typical Smith loss in a digit polynomial cutoff

[Original CP-S17 argument by Support](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d03c02269da0e02aa0e4bf7deacd87240fb0415/research/intrinsic-comparison/ulam-witt-smith-limits.md) · [Main/D audit and scope](../../checkpoints/CP-108-support-audit.md) · CC BY 4.0

F0.7a–b, for review. We use [CP-S17-W, §4](ulam-witt-smith.md) and the uniform weight cutoff of [Ulam, §10, pp. 26–27](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf). The limit concerns the integral lift of the polynomial substitution. It describes the distribution over Smith entries. It imposes no distribution on the input lattice or its flags.

**Theorem.** Fix $p$ and a label map of rank $r>0$ with finite Smith exponents $a_1,\ldots,a_r$ as in CP-S17-W. Take digit depth $n\to\infty$ and cutoff $D=N p^{n-1}$, where $N$ may vary arbitrarily subject to $N\ge N_0>0$. Choose $E$ uniformly with multiplicity among the finite Smith exponents in all weights $0\le d<D$ together. Then
$$
 \frac{rn}{D}E \ \longrightarrow\
 Y=\sum_{i=1}^r\operatorname{sgn}(a_i)
   \sum_{0\le j<|a_i|}p^{-j}
       \left(|a_i|-j+\frac1{p-1}\right) Z_{ij}
$$
in distribution and in every positive absolute moment, with independent mean-one exponential variables $Z_{ij}$. Positive and negative parts converge in moments as well.

**Proof.** By CP-S17-W, choose a uniform nonnegative integer array $m=(m_{ij})$ with $\sum_{i,j}p^j m_{ij}<D$ for $1\le i\le r$, $0\le j<n$. For large $n$ only the fixed coordinates $j<|a_i|$ enter $E$. Replacing their floors by real arguments in §4 costs $O_B(n)$ in $E$. The resulting expression for $rnE/D$ is the displayed linear combination with $Z_{ij}$ replaced by $rn p^jm_{ij}/D$ and $1/(p-1)$ by $(1-p^{-(n-1-j)})/(p-1)$. The scaled error tends to zero deterministically.

We prove the exponential limit on every fixed list of distinct coordinates. Set $b=n-\lceil3\log_p n\rceil$. Call the $s=rb$ coordinates at levels $j<b$ low, the remaining $t=r(n-b)$ high. Write $W=r\sum_{j<b}p^j$, so $W/D=O(n^{-3})$. The number $L(R)$ of low arrays of cost $<R$ has bounds
$$
 \frac{R^s}{s!}\ \le\ V L(R)\ \le\ \frac{(R+W)^s}{s!},\qquad
 V=\prod_{j<b}(p^j)^r \quad(R>0).
$$
Indeed the half-open boxes with sides $p^j$ starting at the weighted grid points cover the simplex of budget $R$ and lie in that of budget $R+W$.

The total high cost $H$ satisfies $H/D\to0$ in probability. For $0<\epsilon<1$, scaling all high entries by $\epsilon/2$ and rounding down maps high arrays of budget $D$ into those of budget $\epsilon D/2$ with fibres of size at most $\lceil2/\epsilon\rceil^t$. Each of the latter admits at least $L((1-\epsilon/2)D)$ low completions. Therefore
$$
 \Pr(H\ge\epsilon D)\le
 \lceil 2/\epsilon\rceil^t
 \left(\frac{1-\epsilon+W/D}{1-\epsilon/2}\right)^s ,
$$
exponentially small in $n$ for each fixed $\epsilon$.

Condition on a high array with $H\le D/2$, and write $R=D-H$. Add uniform noise in each low grid box. This gives uniform measure on their union, within total variation $(1+W/R)^s-1=o(1)$ of uniform measure on the budget $R$ simplex. After scaling by $s/R$, fixed coordinates of the latter converge jointly to independent exponentials. Indeed their joint upper tail at nonnegative thresholds $z_l$ is $(1-\sum_l z_l/s)_+^s$ by translating the simplex. The scaled noise on each fixed coordinate tends to zero. Since $rn/s\to1$ and $R/D\to1$ in probability, this proves the joint limit.

For moments, conditional on $H\le D/2$ and the high array, the box bound gives
$$
 \Pr(s p^j m_{ij}/D>z\mid\text{high array})
 \le (1+W/R-zD/(sR))_+^s\le e^{2sW/D-z}
$$
for $z\ge0$. The exceptional event has exponentially small probability and the scaled coordinates are at most $rn$. This gives uniform integrability of every fixed positive power and completes the proof. ∎

**Centered changes.** If $\sum_i a_i=0$, the signed mean of $E$ vanishes even at finite depth. In every weight the determinant on the active block has this sum times a common exponent by symmetry in the rational ghost basis. If some $a_i\ne0$, independence gives $\operatorname{Var}Y>0$. Thus both $\mathbb E E_+$ and $\mathbb E(-E)_+$ are asymptotic to $D\,\mathbb E|Y|/(2rn)$. For jumps $1,-1$ the limit is $p/(p-1)$ times a difference of two independent exponentials, with mean absolute value $p/(p-1)$. This quantifies cancellation for a fixed label change. The increasing ranks and varying maps of the CP106 replicated samples require separate estimates.

## A finite bound when the label map varies

Keep the cutoff law above and put $K=\lceil D\rceil-1$, $\bar a=r^{-1}\sum_i a_i$. No rank, prime or depth is fixed in the following inequalities. Write $\mu$ for the mean of one level-zero multiplicity. Then
$$
 \frac K{rn+1}\le\mu\le\frac K{r+1},\qquad
 \frac{\mu}{2}\max\left\{a_r-a_1,\frac{\|a-\bar a\mathbf1\|_2}{\sqrt3}\right\}
 \le\mathbb E|E|
 \le\mu\frac{p}{p-1}(1-p^{-n})\sum_i |a_i|.
$$

**Proof.** Add a slack variable of weight one so the total cost is exactly $K$. Condition on all but a level-zero entry and one entry of weight $q=p^j$, leaving cost $S$. The latter entry is uniform from zero to $\lfloor S/q\rfloor$, so its expected cost is at most that of the level-zero entry. All $r+1$ entries of weight one are exchangeable. This proves the bounds on $\mu$ and $\mathbb E m_{ij}\le\mu p^{-j}$. Replacing floors by their arguments in the absolute scalar lists gives the upper bound by summing
$$
 \sum_{j<\min(n,b)}p^{-j}
 \left(b-j+\sum_{s=1}^{n-1-j}p^{-s}\right)=b\sum_{j<n}p^{-j}
 \qquad(b\in\mathbb Z_{\ge0}).
$$
Indeed, the second sum contributes $\min(l,b)$ to the coefficient of $p^{-l}$.

Pair the level-zero entries at opposite ends of the ordered list, leaving the middle one alone if necessary. Conditional on the unordered pairs and all remaining data, the orientations are independent fair signs (add a dummy sign for a tie). The exponent is $c+\sum_i \epsilon_i b_i$ where $c$ is fixed, $b_i\ge0$ and for the pair $i<i'=r+1-i$,
$$
 2b_i\ge(a_{i'}-a_i)|m_{i'0}-m_{i0}|.
$$
Indeed the correction $\sum_{s=1}^{n-1}\lfloor m/p^s\rfloor$ is increasing and is multiplied by the ordered signs of the exponents. The mean absolute difference of the two entries is at least $\mu$, since at fixed pair sum $S$ a uniform split has mean absolute difference at least $S/2$. Averaging over the first sign alone gives the spread bound for $r\ge2$.

By symmetry the conditional mean absolute exponent is minimized at $c=0$. For $Z=\sum_i\epsilon_i b_i$, expanding gives $\mathbb E Z^4\le3(\sum_i b_i^2)^2$. Interpolation between the first and fourth moments gives $\mathbb E|Z|\ge\|b\|_2/\sqrt3$. Take expectations and use convexity of the norm. Finally $\sum_{i<i'}(a_{i'}-a_i)^2\ge\sum_i(a_i-\bar a)^2$ by opposite ordering, since $\sum_i a_i a_{r+1-i}\le r\bar a^2$. ∎
