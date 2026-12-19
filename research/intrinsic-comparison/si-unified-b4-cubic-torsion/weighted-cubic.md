# A log-free bound for the fixed cubic grid selection

**Status: conditional on the fixed Q1–Q8 selection; no estimate on the grid
supremum is proved.** This strengthens the cubic count in [the PR #59
adaptation](torsion.md#cubic-fields), not the held Q12(a) choice claim.
The selected points and the weighted log-odds strategy are due to
[@artuskg / Serious Integers](README.md#source-and-licence); the latter appears
in the [quadratic weighted-price argument at the pinned source](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/grid_price.md#L261-L281).
The cubic envelope and the reduced weighted charge below are the maintainer's
adaptation. All counts concern ordinary ideal classes and use the absolute
field discriminant.

## The weighted cubic estimate

Let $j\ge1$, $t=j+1$, $\epsilon=1/(18jt)$, and
$\kappa=(2j+1)/(2jt)$. With the notation and score in
[the grid definition](torsion.md#the-grid), set
$$
 C=\sqrt2\,3^{5/12},\quad
 \lambda=e^{-64}C^3 6^{1/t}36^\epsilon\Delta^\kappa,
 \qquad M=4/3.
$$
For the fixed Q1–Q8 selected set $Z_2$,
$$
 |Z_2|\le b_j\lceil M\lambda\rceil,
 \qquad h_2\le2+3 b_j\lceil M\lambda\rceil.
$$
The finer multiplicities for the two signatures in the source are unchanged.
In particular the power is $\kappa$, with no logarithmic factor; at $j=4$
this is $9/40$, rather than the submitted corollary's $1/4$. The estimate is
vacuous if $b_j$ is infinite and does not pay any specified finite target.

**Proof.** Put $X=27\Delta n^4$, $Y=4|t'|^3$, $W=f^2$, and write
$B_0=\max(X,Y,W)$, before primitive normalization. The other quantities sum
to $B_0$, and $B_0\le36\Delta^3$. By Q6, if $G$ is the common gcd, then
$RG\le6n|t'|f$. Since $H=B_0/G$,
$$
 \frac RH\le C
       (X/B_0)^{1/4}(Y/B_0)^{1/3}(W/B_0)^{1/2}.
$$
According as $B_0=X,Y,W$, the exponents on the chosen pair $(z,1-z)$ are
$(1/3,1/2),(1/4,1/2),(1/4,1/3)$ respectively. In all cases this is bounded by
$C F(z)$, where $F(z)=z^{1/4}(1-z)^{1/3}$. Use log odds $v=\log(z/(1-z))$ and the density $F(z(v))^3$.
Since $dv=dz/(z(1-z))$, its mass over rational-coordinate endpoints
$m<M_0$ is
$$
 I=\int_m^{M_0} z^{-1/4}\,dz > (M_0-m)M_0^{-1/4}.
$$
For any three points $z_i$ between these endpoints, including repetitions,
$\prod_i F(z_i)\le M_0^{3/4}(1-m)$. Consequently
$$
 I>\frac{M_0-m}{M_0(1-m)}\prod_i F(z_i).
$$
The total mass is $M=4/3$. Partition the real line by its quantiles into
$\lceil M\lambda\rceil$ bins of mass at most $1/\lambda$, assigning shared
boundaries to one bin. This amounts to equal increments in $z^{3/4}$.

For a legal triple in a bin let $m<M_0$ be its extreme rational values and
$d>0$ the difference in their log odds. The maximum absolute $U$ divided by
the product of the three denominators is $M_0-m$; that for $P$ is at least
$M_0(1-m)$, using different indexed slots even in a triple with repetition.
The gcd ratio can only increase the gain. Hence
$$
 e^g\ge \frac{M_0(1-m)}{M_0-m}
 =\frac{1}{1-e^{-d}}>\lambda\prod_{i=1}^{3}F(z_i).
$$
The strict comparison uses the density inequality between distinct extrema,
whose interval lies in one bin.
Charge the support of $6\Delta$ once over the full row. Substitution of
$R/H\le C F(z)$, $H\le36\Delta^3$ and the triple gain gives
$$
 S_j>t\log\lambda-\log(6\Delta)-3t\log C
                     -3t\epsilon\log(36\Delta^3)=-64t .
$$
Here $t\kappa=1+9t\epsilon$; the powers and constants cancel exactly. Thus
each bin is bad by the original strict score, including singleton bins
vacuously. Summation gives the bound.

For $j=4$ one may instead take the simpler upper parameter
$\lambda=e^{-61}\Delta^{9/40}$:
$61\cdot5+\log6+15\log(9/4)+\log(36)/24<320$. This gives
$h_2\le2+3b_4\lceil(4/3)e^{-61}\Delta^{9/40}\rceil$.
