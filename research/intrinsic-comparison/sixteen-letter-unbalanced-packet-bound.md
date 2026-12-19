# A covariance bound for shared quarter-score corrections

This gives a quantitative obstruction to keeping the prescribed bit coefficients and repairing the unbalanced quarter scores by sharing the residual factors used in the [one-color comparable-chain construction](quarter-anchor-repair.md). It allows arbitrary sharing among incident edges, but assumes that an actual named comparable chain uses the same color whenever both residuals are active in one factor. The latter is a property of the specified construction, not a consequence of comparable covariance or a hypothesis on all possible repairs.

## The frozen comparisons

Put $h=\log 2$, $p=H_{\rm bin}(1/4)/(2h)$, $R=2p(1-p)$ and $\rho=p/\sqrt R$. The [coefficient prescription](quarter-corrections.md) has $2/5<p<5/12$. In units of $h$ a singleton quarter score $U$ on edge $\{i,j\}$ has bit coefficients $(p,p)$ and residual variance $R$. A three-class split $C$ that always reports bit $i$ and also reports bit $j$ on a specified sign of $i$ has bit coefficients $(1,1/2)$ and residual variance $1/4$. Normalize each residual to variance one.

For the two quarter flags on the split side of $C$, comparability requires residual pairing $\rho$: the bit contribution is $3p/2$ and the target is $2p$. If a neighboring edge is $\{i,k\}$, then $C$ together with bit $k$ determines the two bits of that edge. The bit contribution for comparison with each quarter there is already $2p$, so the anchored adjacent residual pairing should be zero. Allow a one-sided upper slack $\eta$ in its normalized units. This requirement concerns the always-reported shared bit $i$, not the conditionally reported bit $j$.

Let $r$ be the average within-edge residual covariance over pairs sharing a sign at one endpoint, and $c$ the average residual covariance over adjacent edges with opposite choices on their common endpoint. The corresponding bit contributions to the two disjoint-quarter comparisons are $2p^2$ and $p^2$. The frozen invariant comparison therefore asks for $c=r+\rho^2$.

## The bound

In the auxiliary model, each residual uses a nonnegative amplitude on one color per independent factor, or is zero there. Pairings are $+1$ on the same color and $-1$ on distinct colors on a factor, and add across independent factors. For each of the actual on-edge and anchored adjacent comparable chains just stated, the active colors agree if both amplitudes are nonzero. We make no such assumption about unrelated flags.

For one fixed edge, endpoint and sign, the two quarter amplitudes $x,y$ on each factor define a nonnegative vector $d$ over factors: its coordinate is $x+y$ on the same color and $|x-y|$ on distinct colors. If $r_{\rm cell}$ is their covariance, then $\|d\|^2=2+2r_{\rm cell}$. Let $t$ be the unit amplitude vector for the corresponding split. On its active support the quarter colors match it, so $\langle d,t\rangle=2\rho$. Hence for $w=d-2\rho t$,
\[
 \|w\|^2=2+2r_{\rm cell}-4\rho^2,\qquad r_{\rm cell}\ge2\rho^2-1 .
\]
For an adjacent cell $d'$ on an edge sharing this always-reported bit, the same-color premise gives $\langle t,d'\rangle\le2\eta$. This equality with the sum of two signed pairings would not follow from the numerical covariance constraint alone without the premise.

The sum of the four signed cross pairings from two cells is at most $\langle d,d'\rangle$. Factor by factor: if both cells use distinct colors, agreements form a partial matching, and completing it can only increase the sum. The larger of the two completed sums is $|x-y|\,|x'-y'|$. If just one cell uses a single color, at most one label of the other can agree, giving at most $(x+y)|x'-y'|$, or its transpose. If both use a single color the result is immediate. Expanding with $w,w'$ and using $\langle t,t'\rangle\ge0$, we have
\[
  \langle d,d'\rangle
  \le \frac{\|w\|^2+\|w'\|^2}{2}+8\rho\eta .
\]
There are 24 sign cells (six edges, two endpoints, two signs), and each is used by exactly two comparisons with an opposite sign cell through its endpoint. The 24 unordered cell comparisons each count four individual covariance terms, so the cross average divides by 96. This gives
\[
    r\ge2\rho^2-1,\qquad
    c\le\frac{1+r-2\rho^2}{2}+2\rho\eta .
\]
The computation uses only ordinary Euclidean inequalities for amplitude vectors, not a positivity assumption on arbitrary noncommuting flag covariances.

## Consequences

If the disjoint-quarter invariant comparison is exact, substitute $c=r+\rho^2$. It forces $2\rho\eta\ge3\rho^2-1>0$. In raw covariance units, the necessary excess on some anchored comparable comparison is at least $h(5p-2)/4$. If instead those comparable laws are exact, the within-edge average exceeds the adjacent disjoint-quarter average by at least $hp(5p-2)$. These conclusions use all three pairings and cannot be avoided merely by correlating the residual factors within this recipe.

The result does not rule out changing the frozen coefficients with a proof of source recovery, using comparable chains with genuinely opposing residual colors and a different proof of descent, or constructing nonadditive mixed flags. The [balanced integral product](sixteen-letter-balanced-product.md) is not affected.

## How much opposite-color overlap a repair would need

Retain the additive nonnegative-amplitude model but now permit different colors on the comparable chains. Let $\zeta$ be the average, over the 96 anchored adjacent split–quarter comparisons used in the proof (including both orientations), of the amplitude product summed over the factors where the two active colors differ. The exact on-edge comparable pairings still imply $\langle t,d\rangle\ge2\rho$. Indeed, factor by factor the sum of the signed pairings against $t$ is at most $t|x-y|$ when the two quarter colors differ, and at most $t(x+y)$ otherwise. Thus the same squared-norm calculation gives $\|d-2\rho t\|^2\le2+2r_{\rm cell}-4\rho^2$.

For an adjacent split and sign cell, the bound for $\langle t,d'\rangle$ is now the signed sum of the two comparisons plus twice their opposite-color amplitude overlaps: $d'\le x'+y'$ pointwise. Summing the previous calculation with this correction gives
\[
 c\le \frac{1+r-2\rho^2}{2}+2\rho\eta+4\rho\zeta .
\]
In particular a repair with both the exact comparable laws and exact disjoint-quarter transport needs $\zeta\ge(3\rho^2-1)/(4\rho)>0$. Allowing cancellation only formally is not enough; the actual comparable arithmetic would have to accommodate this positive amount of opposite-color overlap. The inequality does not say whether such a realization is possible.

## A local integral operation that allows opposite colors

The necessary overlap above is realizable on an individual two-color chain, so it is not an all-prime impossibility. For a finite number $m$ of colors choose distinct primes $\ell_1,\ell_2>m$, set $q=\ell_1\ell_2$, and use $O=\mathbf Z[\zeta_q]$. In $O^2$ take the lines $L_j=O(1,\zeta_q^j)$ for $0\le j<m$. Every two distinct lines are a primitive direct sum: the determinant is $\zeta_q^i(\zeta_q^{j-i}-1)$ up to sign; its second factor is a unit since the exponent is coprime to $q$ and $\Phi_q(1)=1$. This gives an integral splitting of the underlying free $\mathbf Z$-module at every prime and depth.

On a specified ordered pair of distinct lines, use opposite scores $r,-r$ on the two summands, with matched nonnegative magnitude lists on replicated copies. A weighted sum of the two opposite scores then has the difference of the weights as its signed amplitude on this **same** primitive split. This gives a genuine arithmetic operation on the chosen pair. For example, taking an independent scalar of unit variance with the same coefficient $1/\sqrt2$ in each of two normalized residuals cancels their opposite-color covariance $-1/2$ against the shared scalar covariance $+1/2$. The signed covariance can therefore be zero with an opposite-color overlap of $1/2$.

This example only concerns a selected pair and carries its chosen complement. It does not choose compatible complements for every color in every chain, does not justify three-color additions on one split, and does not realize the entire system of quarter and split scores on the sixteen letters. It shows concretely what must be generalized to use cancellation as source recovery, rather than treating a signed covariance cancellation as an arithmetic comparison by itself.
