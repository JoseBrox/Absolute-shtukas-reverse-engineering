# A native binary first coordinate on the three-negative mixed star

On an actual four-site sign word with three negative sites, the three mixed edges have a common positive endpoint. There is an exact finite construction which reproduces their full literal joint second-coordinate law and retains the native binary first-coordinate cut \(X>0\). The complete binary/real score pair converges to \((1_{\{X>0\}},Y)\) for the original native bivariate Gaussian law. The first coordinate here is **one binary cut**, not the full Gaussian score. An [extension using one common score on a positive-width interval](sixteen-letter-three-negative-native-score-band.md) keeps more than this single cut without recovering the full first coordinate. The construction is complementary to the [one-negative star](sixteen-letter-one-negative-mixed-star.md) and does not give a joint law including the first-coordinate flags, or an arbitrary mixed/negative overlap.

## The exact native binary reference

Let \((X,Y)\) be the standard bivariate Gaussian pair of the [native four-cell comparison](sixteen-letter-four-cell-native-complete.md), put \(\kappa=\rho/\sqrt{1-\rho^2}\), and use \(4/5<\kappa<5/6\). Write \(H=--\), \(M=-+\ \cup\ +-\), \(Q=++\). At \(v=|Y|>0\), the actual mixed fraction is \(q(v)=2\overline\Phi(v)\), with the rest of the column negative for \(Y<0\) and positive for \(Y>0\). Let \(p(v)=\Phi(\kappa v)\). The full low-binary column fraction on \(Y=-v\) is \(p(v)\), and on \(Y=v\) it is \(1-p(v)\).

Set the mixed low-binary fraction on \(Y>0\) to \(1/2\). On \(Y=-v<0\), choose
\[
 m(v)=\frac{1-\lambda}{2}+\lambda\min\{1,p(v)/q(v)\}.
\]
Fill the residual low mass in each column with \(H\) or \(Q\) as dictated by its sign. This is feasible pointwise: \(q/2\le p\le1-q/2\), because \(1/2\le p(v)\le\Phi(v)\). Both mixed choices in the convex combination leave an \(H\) fraction in \([0,1]\), and on the positive side \(q/2\le1-p\le1-q/2\) gives the same conclusion for \(Q\).

Let \(P_0=\Pr(X\le0,Y<0)=1/4+\arctan(\kappa)/(2\pi)\), and let \(I\) be the low mixed mass on \(Y<0\), without normalization by the mixed-cell mass. The low mass on all of \(H\) equals \(P_0-I\), and the low mass on each of the two mixed labels equals \((I+1/8)/2\). Their equality, equivalent to a common binary marginal on all three nonquarter labels of mass \(1/4\), requires
\[
 I=I_*=(2P_0-1/8)/3.
\]
At \(\lambda=0\) the negative-side low mixed mass is \(1/8\); at \(\lambda=1\) it is \(R=\int_0^\infty\min(p,q)\phi(v)\,dv\). To see \(I_*\) lies strictly between them, put \(t=\Phi(v)-1/2\). Concavity of \(\Phi\) on the positive half-line gives \(p\ge1/2+\kappa t\), while \(q=1-2t\). Hence
\[
 R\ge \int_0^{1/2}\min(1/2+\kappa t,1-2t)\,dt
   = \frac14-\frac1{8(\kappa+2)}>\frac{23}{112}.
\]
Also \(\arctan\kappa=\pi/4-\arctan((1-\kappa)/(1+\kappa))\) and \(\arctan(1/11)>0.09\), by the first two Taylor terms. With \(\pi<4\), \(P_0<291/800\), giving \(I_*<241/1200<23/112\). Since \(P_0>1/4\), \(I_*>1/8\). The unique mixing coefficient lies in \((0,1)\). The common high probability in the nonquarter cells is \(\nu=1-2(I_*+1/8)>1/3\), since \(P_0<3/8\).

The mixed low probability decreases with actual \(Y\), since \(p/q\) increases with \(v\). In \(H\), the low fraction is the same convex mixture of
\[
 \frac12+\frac{p-1/2}{1-q},\qquad \frac{(p-q)_+}{1-q}.
\]
Both increase with \(v\). The first follows by integrating the increasing derivative ratio \(\kappa\phi(\kappa v)/(2\phi(v))\); the second follows from the decreasing upper ratio \((1-p)/(1-q)\) on its nonzero portion. Consequently the high binary score has nondecreasing conditional probability as \(Y\) increases in each nonquarter cell, which implies its one-edge quadrant comparison. On \(Q\), use the original opposite literal ordering rule with this binary marginal. The column construction itself recovers the exact Gaussian binary/real projection.

## A sign-blind private binary flag for the star

Let \(x>0\) denote a positive private magnitude drawn from the actual positive site law, and \(A<0\) an independent literal negative-law draw. For a mixed edge, define \(g(x)\) to be the conditional probability of high binary score obtained by using the exact mixed reference at \(Y=(x+A)/\sqrt2\) and averaging over \(A\). By the column construction \(0\le g(x)\le1/2\) and \(\mathbb E g=\nu>1/3\). Give every site an independent positive latent magnitude. On an addressed edge with endpoint latents \(x,z\), use an independent rank to choose high with probability
\[
 K(x,z)=g(x)g(z)/\nu.
\]
This is symmetric and between zero and one, and its conditional high probability given either endpoint latent \(x\) is exactly \(g(x)\). In particular, its rule does not read the literal sign assignment. On an actual mixed edge, use the latent at its positive endpoint and the selected binary value to draw the negative offset \(A\) from the conditional law in the above mixed reference. The resulting \((x,A,U)\) has exactly that joint law, even though \(A\) is sampled after the edge flag. On \(H\), sample the second score from the negative-cell reference conditional on its binary value.

Given the common positive site's latent, the other endpoint latents and edge draws on the three mixed edges are independent. Their resulting negative offsets, after averaging out the private binary choices, have the independent literal negative-site law. The entire three-score vector therefore has exactly the literal law. Disjoint edges use disjoint endpoint latents and private ties, with the original literal fine scores independent of this nonquarter rule.

## Exact finite realization and the literal transports

At finite stages, monotonically move the second-coordinate marginal on each sign label to its actual rational finite literal distribution. The binary conditional monotonicity on \(H,M\) and the upper bound \(1/2\) on the mixed high columns persist. Rationalize subject to these inequalities, the common binary marginal on the three nonquarter cells, the full binary marginal and the exact literal second-score margins. All constraints are linear, and the feasible rationals are dense; take the approximation close enough to keep \(\nu>1/3\). Apply the same \(g,K\) formula to the finite literal signed magnitudes and repaired table. All draws use rational probabilities and a common integer rank denominator. On the quarter use its binary first-coordinate anti-quantile and exact reference conditional second score. This provides exact finite literal score margins and an exact finite star law, with convergence to the stated native projection. It is not a claim about every pre-existing finite reference table.

Use this private endpoint kernel when the actual negative count is three, and other accepted private rules in other counts with the same one-edge reference tables. Actual count is invariant under both rooted branches. The private endpoint and edge-rank slots follow the addressed transposition on either branch. Since the binary kernel within this count is sign-blind, the first-coordinate flag carries even in an inactive negative-root switch between negative and mixed edges. Its second score is evaluated in the actual transported cell with the actual positive role, not reset to the pure target read. An admitted disjoint tuple product holds conditional on the literal sign word by endpoint locality; it survives mixing signs and counts because each single-edge conditional tuple law depends only on its own actual signs. The comparison does not assert independence from overlapping fine literal scores.

The binary allocation and star rule are due to the independent marked-index worker. The independent comparison worker supplied the analytic bound for the mixing coefficient and checked the exact finite repair and carried scopes.
