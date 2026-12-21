# A real pairing that the finite half cuts do not read

Use the exact original 469-row [CHAIN45](a-native-column-chain-for-the-Alpoge-comparison45.md) carrier and the two literal [CUT46](first-nonconstant-native-Alpoge-column-cut46.md) columns $E=e_{132}$ and $H=e_{319}$. Write $v_i=d_if_i$ in the tracked primitive frame. The support sets of $E,H$ are
\[
 A=\{0,2,12,14,37,363,372,374\},\qquad B=\{156,162,301,302,303\}.
\]
They are disjoint, and the original signed arithmetic maps stay fixed throughout.

## What all the separate shifted prices leave undetermined

Give $E,H$ individual real scores $X,Y$, each of the prescribed centered marginal law $N(0,\log 2)$. In the ordinary rank comparison, integrate the mean span rank at height $t$ minus $469\cdot1_{t<0}$. An unscored column with shift $\beta$ is active when $\beta\ge t$; the two scored columns are active when the score plus shift is at least $t$. Include the original $v_i$ with arbitrary shifts $\beta_i$. Other identity columns can either be omitted for this comparison or all left below the smallest $\beta_i$; when those columns activate the original $v_i$ already span.

An active $E$ contributes an extra rank iff $t>\min_{i\in A}\beta_i$, and similarly for $H$. These contributions add pointwise, since any surviving parts have disjoint support modulo the active $v_i$. Thus the exact shifted price of this subpresentation is
\[
 J=\sum_i\beta_i+\mathbb E(X+\beta_E-\min_{i\in A}\beta_i)_+
                      +\mathbb E(Y+\beta_H-\min_{i\in B}\beta_i)_+ .
\]
This holds for atoms as well, using the same flag convention and finite first moments. Consequently all these prices, and the literal finite half-cut tests, agree for bivariate Gaussian completions of correlation $+1/2$ and $-1/2$. The marginal norms and pair Gram determinant $3(\log 2)^2/4$ are the same; the two squared distances are $\log 2$ and $3\log 2$. These are two completions of the specified data, not two claimed complete physical word models. In particular a joint law identifying the two source occurrences of the score with one random variable, or prescribing a disjoint independent real product, is additional information that these comparisons have not recovered.

## One original identity column gives a joint price

On the exact two remaining frame coordinates $(f_{12},f_{301})$, the projected columns are
\[
 E=(1,0),\qquad H=(0,1),\qquad e_{127}=(1,C).
\]
Here $e_{127}$ is the original receiver-0 word 42 $(5,2)$. Exact native extraction gives $C>0$, odd and a $7$-unit, and $d_{12}=d_{301}=1$. The decimal receipt for $C$ has 1039 digits and SHA-256 digest `1dd2ce483a0e6245b0afbcafba612265a3b42d319768d141c85186449e118224`. Only its nonvanishing is needed for the rank argument.

In the original presentation, shift every $v_i$ except $i=12,301$ to 1, and give the original $e_{127}$ shift 1. Leave both scores and every other column at shift zero. Below height zero the active $v$-basis already spans. Above height one all remaining deterministic columns are inactive and the scored columns are independent as vectors. Only for $0<t\le1$ does the correlation matter: the deterministic rank is exactly 468, and the two nonzero score images are proportional in its one-dimensional quotient. The random excess is the indicator that at least one score reaches $t$.

Put $\sigma^2=\log 2$ and let $g_\rho$ be the standard bivariate Gaussian density. Direct differentiation gives $\partial_\rho g_\rho=\partial_{xy}g_\rho$; integration over the upper rectangle yields the joint-tail derivative $g_\rho(t/\sigma,t/\sigma)>0$. Differentiation is dominated on compact subintervals of $-1<\rho<1$. Therefore the signed price difference for the two completions is
\[
 J_{-1/2}-J_{+1/2}
 =\int_0^1\int_{-1/2}^{1/2}g_\rho(t/\sigma,t/\sigma)\,d\rho\,dt
 \ge \frac{\exp(-2/\log 2)}{2\pi}>0.
\]
Thus this single original-row comparison is strictly monotone in the correlation and would determine it if its price were supplied. The finite tests and separate prices do not supply that value.

For controls, lowering only $e_{127}$ to zero leaves the two independent quotient images in the window. Raising either omitted $v_i$ while $e_{127}$ is raised makes the deterministic span full. An exact atomic control uses pairs in $\{\pm1\}^2$ with masses $(3,1,1,3)/8$ or $(1,3,3,1)/8$: the separate prices agree while the linked excess on $(0,1]$ is $5/8$ or $7/8$. No synthetic column or new signed finite operation is used. Nor is the mixed price itself constructed from the finite data.

## Exact checks

Run [the pinned checker](check-original-e127-correlation.js) with the existing native checker and dependencies listed in its header. The full pinned extraction checked the original-coordinate identity row, and 32,768 exact rank cases and the atomic control passed. This does not evaluate the joint Gaussian price on a supplied physical word law.
