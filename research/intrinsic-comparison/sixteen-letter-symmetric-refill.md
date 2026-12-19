# A symmetric refill for the controlled sixteen-letter relabeling

**A verified repair of the stated covariances, not of all original score laws.** The [controlled relabeling](sixteen-letter-controlled-transport.md) can retain the original Gaussian pair $(P_{12},b_1)$, the comparable covariance with $D_{12}$, and the prescribed crossed covariance with the same $U_{13}$ at once. The construction uses the original shared bit lattice and does not change $U_{13}$. It exploits exchange symmetry of the two bit levels on the positive branch, without restricting their dependence to the sum of those levels. It does not show the full original law of $(P_{12},D_{12})$, independent products of disjoint factors, or the original three-color parity ranks.

## The finite choice of Gaussian ranks

Scale bit variance to one and put $a=b_1,b=b_2,c=b_3$, $s=H_{\rm bin}(1/4)/\log2$. Keep the quarter score $U=\kappa M(a,c)+\xi_{13}$ of the controlled construction, with $\kappa=s/v$, $v=\operatorname{Var}M$, and refill variance $v_\xi=s-s^2/v$. Write the two independent equal-variance Gaussian refills as
$$
\xi_{12}=F+J,\qquad \xi_{13}=F-J,
\qquad \operatorname{Var}F=\operatorname{Var}J=q=v_\xi/2.
$$
The controlled relabeling interchanges the refills by $J\mapsto-J$, leaving $F$ fixed. The new split score will be $P=a+R$ with $R\mid a$ exactly centered Gaussian of variance $1/2$ in the limit.

On the negative branch let
$$
R_t=(b-tF)/\sqrt{2(1+t^2q)}.
$$
This has the required conditional law and is invariant under the controlled word move on this branch. On the positive branch divide $a$ into eight equally probable half-normal bins. Divide each of $b,c,F/\sqrt q$ into eight equally probable normal bins. A group is the unordered pair of bit-bin labels and the refill-bin label. Its conditional probability is $1/512$ when the bit-bin labels agree, and $2/512$ otherwise.

For each anchor bin give the groups a fixed order using rational approximations to the corresponding means of
$$
L-t\chi,\qquad L=(b+c)/2,\qquad
\chi=\frac{\kappa}{2}\bigl(M(a,b)+M(a,c)\bigr)+F .
$$
A term depending only on the anchor bin does not affect that order. Give the groups consecutive intervals in a standard normal cumulative distribution, each of its exact probability. Within the selected interval choose a uniform cumulative value using an independent private uniform variable, and set $R_t$ to its normal inverse divided by $\sqrt2$. Regardless of the chosen group order, these intervals partition the cumulative coordinate with exactly the assigned weights. Consequently $R_t\mid a$ is exactly $N(0,1/2)$ for every anchor value in the limiting model. The assignment on the positive branch is invariant under exchanging the two bit levels and interchanging the refills. It uses an unordered pair of bin labels, not just the value $b+c$.

## Exact covariances by two independent mixtures

Let $L_t=\mathbb E[R_t b]$ and $M_t=\mathbb E[R_t U]$. On the negative branch the contributions before the branch weight $1/2$ are
$$
\frac1{\sqrt{2(1+t^2q)}}\quad\text{and}\quad
\frac{-tq}{\sqrt{2(1+t^2q)}}.
$$
On the positive branch, the conditional mean of $R_t$ in a cumulative interval $[\gamma_0,\gamma_1]$ is
$$
\frac{\varphi(\Phi^{-1}(\gamma_0))-\varphi(\Phi^{-1}(\gamma_1))}
{\sqrt2(\gamma_1-\gamma_0)}.
$$
The means of the bit and refill scores in their bins have the same formula without $\sqrt2$. The group moment for the old score $M(a,b)$ on this branch is exact: it is $c_0$ when the bit bin is negative, and the sum of the anchor and bit-bin means when it is positive. Exchangeability lets one average the two bit-bin means, and $\mathbb E[\xi_{13}\mid F]=F$. Thus these are finite exact formulas in normal quantiles and densities, not approximations obtained by replacing varying scores with means in a nonlinear expression.

Two independent interval certificates enclosed these moments for $t=0.68$ and $t=0.76$. For the ranking used in the replay they give enclosing intervals of the following sizes:
$$
\begin{array}{c|cc}
t&L_t&M_t\\\hline
0.68&[0.5181149,\,0.5181342]&[0.0197087,\,0.0197316]\\
0.76&[0.4911829,\,0.4912022]&[-0.0176828,\,-0.0176599].
\end{array}
$$
With an independent invariant tag, mix these two recipes with weight $-M_{0.76}/(M_{0.68}-M_{0.76})$ on the first. The resulting $M$ is zero and $L>0.5033>1/2$. Then mix this recipe with an independent centered $N(0,1/2)$ residual, with weight $(1/2)/L$ on the first. Both mixtures preserve the exact conditional law and the transport. The final score has
$$
(P,a)\ \text{jointly Gaussian with native covariance},\qquad
\operatorname{Cov}(P,a+b)=3/2,\qquad
\operatorname{Cov}(P,U)=s/2 .
$$
The covariance with $a+b$ does not restore its **joint Gaussian** law with $P$. The same outward certificate gives $\mathbb E[P(a+b)^2]\in[-0.41691,-0.41485]$ in normalized units; a centered joint Gaussian has zero mixed third moment. For this calculation expand $\mathbb E[P(a+b)^2]=2\mathbb E[aRb]+\mathbb E[Rb^2]$ and use the exact second moment of a standard normal in a bin $[z_0,z_1]$ of mass $1/8$, namely $1+8(z_0\varphi(z_0)-z_1\varphi(z_1))$. The replay also gives $\operatorname{Cov}(P,c)\in[0.15646,0.15725]$, so disjoint-factor independence fails; the untouched fourth score has zero covariance. In particular swapping the third and fourth sites cannot fix this calibrated profile convention.

## Integral transport and scope

Choose finite symmetric quantile lists for the bit variables and private registers and approximate the independent interval and mixture tags by finite equally weighted lists. The refills are represented by symmetric lists for $F,J$, so the refill exchange is the literal permutation $J\mapsto-J$. The nonlinear word relabeling is exact on every finite stage. In the positive branch the new score is constant on each reversed two-coordinate block for sites 2 and 3, since its bit-bin pair is unordered. In the negative branch it uses one literal bit and private variables. Thus the same two-dimensional integral bases split the displayed flags and give the same unit-shear bound in the literal Euclidean metric. For a fixed scalar row the active-column argument still gives finite depth readings and uniform arithmetic and real comparison. The exact normal laws and covariances here concern the limit of those staged lists, not Gaussianity of a finite diagonal score. Midpoint quantile grids on each interval and the analogous grids for the private variables have uniformly bounded fourth moments: the value of the fourth power at a midpoint is at most twice its average in that subinterval, by monotonicity on the half towards the corresponding tail. This gives uniform integrability of the mixed moments, and quantile cut boundaries have zero limiting mass.

This resolves the covariance obstacle for this **specified** transported diagram, not the original common comparison. The quarter score still lacks its original Gaussian law, and the paired-extremes parity still has its altered three-way rank. In particular this repair cannot be used to replace the first foundational requirement by a weaker list of moments. The two-factor independence and the remaining comparable and mixed rank laws have to be proved on the same integral objects.

The [outward interval certificate](../../computations/check_sixteen_letter_symmetric_refill.js) reproduces the finite-bin covariances and the strict margin above $1/2$. It uses integer interval arithmetic for the normal quantile brackets, densities and constants. A different independently certified rational ordering gives the same strict conclusion. The sorting key only defines the construction; optimality of that order is not required.

## A spectator covariance is unavoidable with this fixed quarter score

The failure of disjoint-factor independence is not an artifact of the particular order of bins. Keep the same $U$, its independent private refill registers, and the actual involution including the global interchange of the two refills. Suppose $R$ is invariant under that involution, has conditional mean zero and variance $1/2$ given $a$, and satisfies $\mathbb E[Rb]=1/2$ and $\mathbb E[RU]\le0$. The positive branch may depend on the full exchange-invariant bit data, not just the center.

Test $K=b-0.3c-0.5U$. Against $R$, on the negative branch this is $b-0.3c-0.5F$: the constant part of $U$ drops and the filler average follows by the **actual refill swap even on this branch**. On the positive branch symmetrization gives $0.7L-0.5\chi$ with $L=(b+c)/2$ and with the symmetrized $\chi$ above, centered in $a$. The variance on the negative branch is less than $1.111625$, since $q<0.0865$. On the positive branch the mean conditional variance of $\chi$ is
$$
q_+=\frac{\kappa^2}{2}\,\mathbb E\bigl[\operatorname{Var}(M(a,b)\mid a)\mid a>0\bigr]+q<0.523.
$$
The inequality uses $\kappa^2<0.621$ and the mean variance bound $1.405$ from the [Gaussian moment calculation](sixteen-letter-controlled-transport.md#a-bound-when-the-positive-branch-may-read-the-other-bit-through-the-center). As there, $\operatorname{Cov}(L,\chi)$ averaged on the positive branch is $s/2$. Therefore the mean conditional variance of the positive test is less than $0.245+0.25(0.523)-0.35s<0.0919$. Cauchy–Schwarz in each branch and averaging the square-root bounds give
$$
\mathbb E[RK]<\frac{1.055+0.304}{2\sqrt2}<0.481.
$$
But $\mathbb E[RK]\ge 1/2-0.3\,\mathbb E[Rc]$, so $\operatorname{Cov}(P,c)=\mathbb E[Rc]>0.063$ in normalized units. Thus the original disjoint-factor independence is impossible in this entire symmetric scalar class **with that fixed quarter score and those covariance requirements**. A broader construction must change the quarter realization or escape the scalar hypotheses, not just find a different order of the same bins.
