# CP120-R. Persistent excess at every prime in the original construction

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-120-all-primes-and-new-flags.md) · [Phase law](primary-phases.md) · [Price criterion](persistent-loss.md)

## 1. Statement

Use the original plane words with high lines the two axes and the diagonal, common nonnegative weights of squared sum one, maximum tending to zero. Write $F$ for the standard normal upper tail, $\phi$ for the density. Fix three finite thresholds $a_i$ with $\sum_i F(a_i)=1$. Denote by $R_{p,h}$ the length of the kernel of addition modulo $p^h$, divided by depth $h$ and by packet dimension. These are the *total* relations. The arithmetic excess is obtained by subtracting the rational relation dimension in the same normalization.

**Theorem.** There is $c(a)>0$ such that at **every prime** $p$ and **every fixed depth** $h$,
$$
             \liminf R_{p,h}\ \ge\ \frac{c(a)}{\log p}.                      \tag{1}
$$
This includes the original random harmonic samples in mean. In the equal case $a_i=a=F^{-1}(1/3)$ the following strict lower bounds hold, also for the harmonic infinite-depth limits $r_{p,\infty}$ of [CP119-P](persistent-loss.md).

| Prime | Lower bound |
| --- | ---: |
| 2 | $0.0185$ |
| 3 | $0.0109$ |
| 5 | $0.0073$ |
| 7 | $0.0060$ |

In particular the finite flag condition of [CP115-B (1)](flag-balance.md) **fails over every field of positive characteristic**, by its implication for balanced harmonic ranks and base extension. This refutes the condition quantified over all coefficient triples at each prime. It does not by itself give a positive lower bound for the variance at a specified coefficient triple.

On the harmonic packet finiteness of the ordinary price forces $r_0>0.0185$ at equal cutoffs. If the rational mass is zero at any balanced triple, each prime separately gives infinite cost in depth, and even the first layers summed over primes have infinite cost by (1). We have not proved that the rational mass is zero or that two infinite-depth values differ. Lower bounds decreasing with the prime cannot by themselves show separation.

## 2. Use several progressions, then condition on a radius

Fix $k\ge1$. With $G_1,\ldots,G_{3k}$ independent standard normal variables and $S=\sum_j G_j^2$, put
$$
 A_k(T)=\sum_{i=1}^3\Pr(G_1\ge a_i,\ S\ge T)-\Pr(S\ge T),\quad
 x=\frac{\log p}{k},\quad
 \theta(x)=\arccos\sqrt{\frac{2\tanh(x/2)}{x}} .
$$
We prove, for any $T>0$,
$$
        \liminf R_{p,h}\ge A_k(T)-
              \frac{\theta(x)}{2\pi}\sum_i e^{-a_i^2/2}.                    \tag{2}
$$

Round to one progression of ratio $e^x$ by a common translate, projecting to unit norm as in [CP118-V §3](prime-balance.md). Indeed the ratio of rounded to original weight before normalization is log-uniform from $2/(1+e^x)$ to $2e^x/(1+e^x)$ under the random translate, with equal first and second moments $2\tanh(x/2)/x$. Some translate therefore gives angle at most $\theta(x)$ after normalization. The maximum still tends to zero. In the common word basis for each arm the two scores converge along a further subsequence to projections of a standard Gaussian onto unit vectors making at most this angle. Restricting the rounded kernel to the common inputs loses at most one normalized unit per deleted fraction, at every fixed depth. The lost probability on arm $i$ is at most $\theta(x)e^{-a_i^2/2}/(2\pi)$ by the angular argument of [CP118-R §3](collective-loss.md), using symmetry for negative thresholds.

The rounded progression is a union of $k$ progressions of ratio $p$. Take subsequences where the phases and their variance masses $v_j$ converge. Apply [CP119-H](primary-phases.md) at the chosen depth. It permits replacing each positive-mass progression by a **single equal-weight group** with the corresponding limiting phase and variance. Choose a weight in that progression tending to zero and the nearest integer to $v_j$ divided by its square for the length. Omit zero masses. This replacement compares primary readings, without asserting any rational rank invariance. On the resulting packet each primary reading is at least the rational kernel fraction by Smith form.

Use the rational chains of [CP114-H §1](pascal-boxes.md) independently in the groups. In a chain of degree $d$ and weight $s$ the score is uniform on $s(d,d-2,\ldots,-d)$. Under dimension weighting $sd$ tends to $\sqrt{v_j}|Z_j|$ for independent standard three-dimensional Gaussian vectors $Z_j$, by [CP119-Q §4](two-scale-rank.md). Conditionally on the radii, the sum of the chain scores tends to the sum of independent uniforms on the respective symmetric intervals. This is the conditional law of $\sum_j\sqrt{v_j} Z_{j,1}$, since a uniform point on the two-sphere has uniform first coordinate on $[-1,1]$. Uniform discretization in each chain costs at most $2s$ in score. Include independent dummy radii in the zero-mass groups.

On each product of chains the rational kernel is at least input dimension minus target dimension and at least zero. Keep the signed difference only on the event $\sum |Z_j|^2\ge T$, using the corresponding scaled chain radii before the limit. The spherical boundary and the score thresholds have probability zero, so this gives a valid limiting lower bound. By orthogonal invariance the linear combination is just one standard coordinate relative to the same radius. This proves (2). In particular **no equal sharing between the $k$ bins is required**. The argument applies on every minimizing subsequence. Random normalized arrays with infinitesimal maximum in probability follow by almost sure subsequences and boundedness, also allowing a normalization tending to one.

## 3. Why the gain beats rounding

Take $T=3k-1$, $m=(3k-1)/2$. For standard normal $Z$ put $B(Z)=\sum_i\mathbf1_{\{Z\ge a_i\}}-1$. Then $\mathbf E B=0$ and
$$
 A_k(2m)=\mathbf E\left[B(Z)\int_0^{Z^2} f_m(2m-u)\,du\right],
 \qquad f_m(y)=\frac{y^{m-1}e^{-y/2}}{2^m\Gamma(m)}\quad(y>0)
$$
where the expectation acts on the entire product and the density is zero elsewhere. This is conditioning on $G_1$ and subtracting the constant tail at $2m$ of the other squares. By Stirling's formula $\sqrt k f_m(2m-u)\to1/\sqrt{12\pi}$ for each fixed $u$ and the scaled densities are uniformly bounded for $k\ge2$ by evaluating at their mode. Dominated convergence and one integration by parts give
$$
            \sqrt k\,A_k(3k-1)\longrightarrow
              C=\frac{\sum_i a_i\phi(a_i)}{\sqrt{12\pi}}>0.                  \tag{3}
$$
If one $a_i=-b$ is negative then the other two exceed $b$ and their tails sum to $F(b)$. The function $t\phi(t)/F(t)$ is strictly increasing for $t\ge0$, since $\phi/F$ has derivative $(\phi/F)(\phi/F-t)>0$ by the elementary normal tail bound. Thus the two positive terms outweigh $b\phi(b)$. In the other cases positivity is immediate.

Meanwhile $\theta(x)=x/\sqrt{12}+O(x^3)$. For any fixed prime, large $k$ gives a positive bound. More precisely write $D=\sum_i e^{-a_i^2/2}/(2\pi\sqrt{12})$. Choosing $k$ nearest $(2D\log p/C)^2$ gives
$$
   \liminf_{p\to\infty}(\log p)\inf_{h\ge1}\liminf R_{p,h}
                      \ \ge\ C^2/(4D).
$$
Handle the finitely many smaller primes by choosing $k$ separately. This proves (1), with the packet limit always first.

## 4. Certified constants

For equal $a_i=a$ choose odd $k$ so $m$ is integral. Write $Q_\alpha(T)=\Pr(\chi^2_{2\alpha}\ge T)$. Then
$$
 A_k(T)=\tfrac12Q_{m+1/2}(T)
       -\frac{3e^{-T/2}}{\sqrt{2\pi}}\sum_{j=0}^{m-1}
            \frac{\int_0^a(T-z^2)^j\,dz}{2^j j!} .
$$
Indeed subtract the segment $0\le G_1<a$ from the positive half of the spherical event. The finite sum is the integral of the integer-shape gamma tail. The half-integer tail follows by starting with $2F(\sqrt T)$ and integrating by parts. The [certificate](../../computations/CP-120/check.py) uses $k=3,11,25,41$ in the table order and $T=3k-3/2$. It bounds the angle, gamma terms and quantile by rational enclosures. The bounds are strict on the common right side of (2) before taking an infimum over depths.

**Scope and removal.** This is a result on the original letters. The [replacement](shift-flags.md) changes the local flags. Without the CP119-H transfer the spherical estimate still applies to actual products of finitely many flat groups, but the passage from general original weights at every depth is lost.
