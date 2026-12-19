# Rigidity of the discrete sum with both literal bit comparables

A possible response to the [Boolean Gaussian-tail obstruction](../astra63/G-011-boolean-gaussian-tail.md) is to replace the literal sum $D=a+b$ by an auxiliary flag $D'$ on the same integral object. Such a replacement cannot help if the two individual comparable covariances with the **same literal bit flags** and the variance of the discrete sum are retained. The argument does not assume $D'$ shares a coordinate basis with either bit.

## Superadditivity against diagonal tests

At a finite stage let $E$ be a subspace of rank $r$ in the product coordinate space, and let $w$ be a diagonal score. Call an $r$-element set of coordinates a basis for this calculation if projection of $E$ onto those coordinates has rank $r$. Write $m_E(w)$ for the minimum of the total $w$-weight of such a basis. For every threshold $s$, the rank of the restriction to coordinates with score below $s$ is
\[
  r-\dim(E\cap W_{\ge s}).
\]
The greedy choice of independent coordinates in increasing weight order attains this rank simultaneously in every such prefix. Consequently $m_E(w)$ is the score sum prescribed by the intersection ranks $E\cap W_{\ge s}$, by the finite layer-cake identity. Also
\[
  m_E(w+z)\ge m_E(w)+m_E(z),
\]
since every candidate basis for the left side has each separate weight sum at least the corresponding minimum. Applying this to each upper cut of an arbitrary flag $F$, with nonnegative increments of its score, shows
\[
  \operatorname{Cov}(F,w+z)
  \ge \operatorname{Cov}(F,w)+\operatorname{Cov}(F,z)
\]
for diagonal $w,z$ on the same coordinate basis. The bottom score and mean terms are additive and do not affect the inequality. The covariance is the ordinary finite two-flag rank pairing: the intersection ranks of two nested flags give a joint distribution by taking second differences on the two grids. Those differences are nonnegative by the dimension formula for the two nested subspaces. No simultaneous basis for three flags is used.

## The discrete flag cannot move without losing a comparable pairing

Use centered variance-one independent literal bit scores $a,b$, so $\operatorname{Var}(D)=2$. Suppose $\operatorname{Var}(D')=2$ in the limit, and put
\[
 \delta=2-\operatorname{Cov}(D',a)-\operatorname{Cov}(D',b).
\]
Superadditivity and Cauchy–Schwarz in the rank coupling of $D',D$ imply $\delta\ge0$ and
\[
  \mathbb E[(D'-D)^2]\le 2\delta.
\]
The same conclusion holds for convergent finite approximations with a vanishing variance error. The two native comparable covariances are both one, so preserving them gives zero rank-pair distance in the limit. In particular at every continuity threshold the normalized subspace distance between the corresponding upper cuts tends to zero. This statement concerns the actual cuts on the same object; it is stronger than equality of the marginal distributions.

For an explicit error budget let $m$ be the mismatch probability between the two upper cuts at level $d$ in their rank coupling (equivalently their normalized symmetric subspace distance). On that mismatch $|D'-D|\ge|D-d|$. The density of the variance-two Gaussian $D$ is at most $M=1/(2\sqrt\pi)$. Integrating the lower bound $m-2M\varepsilon$ for the mismatch outside the $\varepsilon$-band around $d$ gives
\[
 \mathbb E[(D'-D)^2]\ge\int_0^{m/(2M)}2\varepsilon(m-2M\varepsilon)\,d\varepsilon
                      =\frac{m^3}{12M^2}.
\]
The same bound for limiting mismatch follows from weak convergence of the diagonal $D$ marginal and the finite coupling estimates. Thus $\delta\ge\pi m^3/6$.

Now assume the Boolean upper transport and positive spectator independence of G-011 and retain the original Gaussian comparable laws $(P,a)$ and $(P,D')$. In its lower-threshold test $P>9/2,\ D'>41/10$, the defect of the literal upper containment must exceed $10^{-6}$ in normalized rank. That defect is at most the mismatch $m$ between $D'$ and $D$ at $41/10$, since the literal cut satisfies the inclusion. Hence $\delta>\pi\,10^{-18}/6$ under exact Boolean transport. In particular an auxiliary $D'$ retaining both native bit covariances cannot recover the source law in this route.

A replacement can still alter the comparable bit laws and prove recovery by a different argument, change the bit realization itself, or avoid the specified Boolean lift. This result identifies why replacing the discrete flag while preserving its ordinary comparable data is not such an argument.

## The usual upper-cut additions also retain the obstruction

There is a separate criterion not requiring diagonal simultaneous bit flags. Write $A_t=a_{>t}$ and $B_s=b_{>s}$ for the actual named upper flags, $A=A_0$, $B=B_0$, and $J=A_d$ for $d>0$. For the meet-convolution
\[
  \sum_{t+s>d}(A_t\cap B_s),
\]
every summand is contained in $J$ when $t>d$, or in $B$ when $t\le d$. For the dual join-convolution
\[
  \bigcap_t(A_t+B_{d-t}),
\]
the term at $t=d$ gives the same inclusion in $J+B$. Hence for either of these constructions, or for any candidate upper cut contained in this same $J+B$, modularity and $J\subseteq A$ give
\[
 A\cap D'_{>d}\subseteq (A\cap B)+J .
\]
This is exactly the finite inclusion tested by G-011. A repair that keeps the actual Boolean upper transport and the Gaussian/spectator pair laws must therefore lose this particular upper-addition inclusion on part of the actual split tail. Changing the fine score on the second bit while retaining its observed zero cut and either displayed convolution is insufficient. No inequality for a completely different auxiliary addition is asserted.

## The full square matters

The two covariances above come from replacing the *same* discrete quotient on both original bit-to-discrete comparable paths. They are not both implied by recovering just the chain from the first bit through $P$. For example take the [Boolean-only scalar construction](sixteen-letter-controlled-transport.md#boolean-transport-alone-admits-a-different-construction), and set $D'=P+Z/\sqrt2$ for a fresh independent standard normal $Z$. This gives the prescribed Gaussian $(P,D')$ pair and the first bit covariance $1$, without changing the Boolean transport of $P$ or its spectator independence. It has $\operatorname{Cov}(D',b)=1/2$, not $1$. This is a score comparison on one chain, not recovery of the original two-bit discrete observation.

When $D'$ and $D$ both have their native $N(0,2)$ marginal, the fixed-threshold quantitative bound can be sharpened. Put $\varepsilon=10^{-6}$ and $d=41/10$. The G-011 test forces an increase of more than $\varepsilon$ in the $P$-tail intersection on replacing $D$ by $D'$. In their two-flag rank coupling the crossing $\{D'>d,\ D\le d\}$ therefore has mass greater than $\varepsilon$; the reverse crossing has the same mass because the marginals agree. Both marginal densities on $[d-10^{-4},d+10^{-4}]$ are bounded by $M=1/100$. On an $\varepsilon$-mass part of either crossing, the integral of each variable's one-sided distance from $d$ is at least $\int_0^{\varepsilon/M}(\varepsilon-Ms)\,ds=\varepsilon^2/(2M)$. Cauchy–Schwarz gives a squared distance cost of at least $\varepsilon^3/M^2$ on each crossing. Thus $\mathbb E[(D'-D)^2]\ge 2\cdot10^{-14}$, and the sum of the two bit covariances is at most $2-10^{-14}$. The small constant quantifies a loss of an actual comparable statement; it is not an estimate of the best possible loss.

A [directed auxiliary construction](sixteen-letter-directed-score-recovery.md) gives an example of a genuine carried comparison after deliberately changing the second-bit law. It recovers specified chain and mixed pair laws, not the full native square.
