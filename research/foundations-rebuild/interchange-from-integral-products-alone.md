# Interchange from integral products alone

**AP-007.17f.** Take any volume on the integral diagram of [AP-007.17e §1](scalar-rigidity-at-extreme-integral-volumes.md#1-integral-diagrams-and-the-theorem). The real volume extension of [17a](continuous-volumes-from-integer-shifts.md) has a symmetric associative product on disjoint supports which commutes with rational equations and elimination of witnesses. In particular for all full presentations $S,T$ of positive arities,
$$
                    v(S\otimes T)=v(S)+v(T).                          \tag{1}
$$
This takes the integral product as input. It requires no probability law for the relative heights of disjoint systems, no complementary functional, and no spectral price.

The key is an exact one-step formula at an extreme volume. One inequality follows from submodularity and the scalar rigidity of 17e. For the other, a convex subgradient on binary words gives a probability on two letters by restriction. The available number of disjoint copies rules out a deficit in the second moment.

## 1. The scalar group

First let the integral volume be extreme. Use $c,\delta,\sigma$ of 17e (1). Put
$$
      G=\{t:\ c(P_i)\to t,\ \sigma(P_i)\to0
                       \text{ for some sequence of integral pairs}\}.
$$
It is a closed additive subgroup containing $\mathbf Z$. Indeed the means add under product, $\sigma$ is subadditive there by the triangle inequality and separate isometry, reversal negates the mean, and a diagonal selection gives closure. By [17e (2)](scalar-rigidity-at-extreme-integral-volumes.md#1-integral-diagrams-and-the-theorem), for $P_i=(E_i,A_i)$,
$$
        c(P_i)\to t,\ \sigma(P_i)\to0
                    \quad\Longleftrightarrow\quad
                    \rho(A_i,E_i[t])\to0.                            \tag{2}
$$

The proof of [AP-007.17c §4](the-value-group-of-integral-relations.md#4-interchange-on-the-group) now gives interchange and (1) on the systems with shifts in $G$. For clarity on dependencies, that proof uses only (2), substitution by **integral** auxiliaries and integral interchange. The substitution isometry follows immediately from the powers in 17a. It works for all real systems on tensoring with a fixed integral factor. To approximate any finite list with shifts in $G$, adjoin a separate realizing pair for each input. Tensor every system with the product of the auxiliary bases, then replace the appropriate base by the changed member at each shifted input. The errors in normalized distance tend to zero. Products between systems in this list on disjoint supports are approximated as well using separate auxiliaries. This proves the claimed interchange by integral approximation.

In particular any pair $P$ of systems with shifts in $G$ is approximable by integral pairs in the following sense. After substitution by a common auxiliary, the two errors tend to zero, and $c,\sigma$ converge by comparison on copies. Thus if $P_i$ are **such systems** and $\sigma(P_i)\to0$, every finite limit of the means is in $G$, and
$$
                        \rho(A_i,E_i[c(P_i)])\to0                    \tag{3}
$$
by the same uniform bound of 17e, applied before taking the approximation limit.

If $G=\mathbf R$ the extreme case is finished. Suppose $G=g\mathbf Z$, $g=1/d$ with $d$ a positive integer. We next work on the systems with shifts in $G$.

## 2. A lower bound on the join in one step

Take pairs $P=(E,A)$ and $Q=(F,B)$ with
$$
          E\subseteq A\subseteq E[g],\qquad F\subseteq B\subseteq F[g].
$$
Write $c=c(P),e=c(Q)$ and
$$
     L(P,Q)=v(A\otimes F+E\otimes B)-v(E\otimes F).
$$
We claim
$$
                       L(P,Q)\ge c+e-ce/g.                           \tag{4}
$$
Run the random iteration of [AP-007.17e §3](scalar-rigidity-at-extreme-integral-volumes.md#3-comparing-with-pairs-whose-swap-distances-tend-to-zero) starting with $P$ and keeping $Q$ fixed. The same proof applies with the product at group steps from §1. The one-step bounds persist. Indeed each intermediate $S$ between the meet and join of $A\otimes E,E\otimes A$ lies between $E\otimes E$ and its raise by $g$. Also $S\subseteq A\otimes A\subseteq S[g]$.

Write $P_n=(E_n,A_n)$ for the random pair at step $n$. We have
$$
 \mathbb E c(P_n)=c,\qquad
 \mathbb E \sigma(P_n)^2\to0,\qquad
 \mathbb E L(P_n,Q)\le L(P,Q).
$$
By (3) the means approach the set $\{0,g\}$ in probability, since a sequence of outcomes bounded away from that set with $\sigma\to0$ would have a subsequence giving an intermediate element of $G$. On replacing $A_n$ by $E_n$ or $E_n[g]$ according to the nearer mean, the normalized error is exactly the distance of the mean to the nearer endpoint, by the one-step bounds. The endpoint $g$ thus has limiting probability $c/g$. The join values for the two replacements are $e$ and $g$. They differ from the actual join value by at most the normalized error. Taking expectations gives (4).

## 3. An upper bound from symmetric subgradients

We start with **any integral pair** $P=(E,A)$ and arbitrary $g>0$. No step bound is needed yet. Set
$$
             h(t)=v(E+A[-t])-v(E),\qquad p(t)=-h'(t)
$$
where differentiable. Use two copies and write
$$
 \begin{split}
   U&=E\diamond E,\quad X=A\diamond E,\quad
   Y=E\diamond A,\quad Z=A\diamond A,\\
   l(t)&=v(U+X+Y+Z[-t])-v(U+X+Y).
 \end{split}
$$
Then
$$
             L(P,P)\le 2h(0)-\frac{(h(0)-h(g))^2}{g}.                \tag{5}
$$
In this section $L$ on integral systems uses $\diamond$.

Indeed the image product rule of 17a gives
$$
             v(U+X+Y+Z)-v(U)=2h(0).
$$
Thus $L(P,P)\le2h(0)-l(0)$. We show $-l'(t)\ge p(t)^2$ for almost every $t>0$. This implies (5) by integration up to $g$, since $l(g)\ge0$, and Cauchy–Schwarz.

For $N\ge2$ copies give each word $w\in\{0,1\}^N$ its own shift $s_w$ on the product using $E$ at zeros and $A$ at ones. The normalized volume of the sum is convex in these shifts by [AP-007.17a §4](continuous-volumes-from-integer-shifts.md#4-equations-and-witnesses). At $s_w=-t|w|$ take a subgradient averaged over permutations of the $N$ positions. Its coordinates are nonnegative and sum to one by monotonicity and the common shift rule. They are a symmetric probability distribution on words.

The marginal on two positions is a subgradient of the four-term volume at shifts $(0,-t,-t,-2t)$. Indeed shifts perturbed by an arbitrary function on those positions give exactly that two-position test plus an unchanged contribution of the remaining factors, by the product rule on images. The one-position probability of a one is $p(t)$ by the same restriction. Thus the probability $q_{11}$ of two ones satisfies
$$
          q_{11}=\frac{\mathbb E(|w|(|w|-1))}{N(N-1)}
                      \ge\frac{Np(t)^2-p(t)}{N-1}.                   \tag{6}
$$

Raise all four shifts by $t$. Then $q_{11}$ is at most the right derivative in $s$ at $s=-t$ of
$$
                          v(U[t]+X+Y+Z[s]).
$$
Replacing $U[t]$ by $U$ can only increase this derivative. This follows for every positive difference quotient since the gain on increasing the last summand decreases with the background. The new derivative equals $-l'(t)$ where $l$ is differentiable. Let $N$ increase in (6). The functions involved are Lipschitz, proving the asserted inequality almost everywhere.

For a pair $P$ with shifts in $G$ satisfying the one-step bounds of §2, apply (5) to its integral approximants from §1. After adjoining the common auxiliary, $h(0)$ and $h(g)$ converge to $c$ and zero respectively by contraction of joins. The left side converges to $L(P,P)$. Hence $L(P,P)\le2c-c^2/g$ and (4) gives equality.

For two pairs take their direct sum after padding to a common support. On comparing it with its disjoint copy the four blocks give the two individual values and two copies of $L(P,Q)$, with the respective row weights. If the weight of the first pair is $u\in(0,1)$, the sum is
$$
        u^2L(P,P)+2u(1-u)L(P,Q)+(1-u)^2L(Q,Q).
$$
The diagonal equality just proved evaluates this at mean $uc+(1-u)e$. Expanding gives
$$
                     L(P,Q)=c+e-ce/g.                               \tag{7}
$$

## 4. All real systems

For one downward step $E[-g]\subseteq A\subseteq E$, $F[-g]\subseteq B\subseteq F$, apply (7) to the upward pairs with lower endpoints $E[-g],F[-g]$ and upper endpoints $A,B$. Using the common shift rule gives, in total volume,
$$
        V(E\otimes F)-V(A\otimes F+E\otimes B)
                 =\frac{(V(E)-V(A))(V(F)-V(B))}{g}.                  \tag{8}
$$
This is exactly the identity used in [AP-007.17d §§1–3](phase-filtrations-and-interchange-of-real-systems.md#1-the-discrete-case). Those sections require only interchange at group steps and (8). They identify the extension of 17a by increasing filtrations of period $g$ with translation by $g$ per period, prove the volume formula by summing the one-step increments, and obtain interchange on all real systems by projection splitting. This completes the proof at every extreme volume.

Finally the matrix values of 17a and all presentation volumes are continuous affine functions of the integral table by the uniform error bound there. The proposed product uses paired blocks with added shifts, processing both sets of constraints and outputs in a specified order, as in [AP-007.17c (6)](the-value-group-of-integral-relations.md#4-interchange-on-the-group). The distance between the two orders is also continuous affine by joins and meets of the resulting presentations. Hence its vanishing and the volume formula pass from the extreme points to the whole compact convex set by the closed convex hull theorem. The same applies to the commutation rules. The sum rule and (1) give normalized isometry in each variable and independence from the presentation, including at a nonextreme volume.

The conclusion concerns the existence and identities of the product. Independence in distribution of relative heights is a separate assertion, since averaging normalized volume identities does not in general preserve independence.
