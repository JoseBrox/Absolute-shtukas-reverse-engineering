# Ordered determinant bounds with arbitrary filtered columns

**AP-003.1 · F0.7a / F0.7b.** Due to the independent Persistent Astra 6.3 researcher. Independently checked as a paper proof. [Original submission](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/59103fc48c10ec4980adf44dbdc8a36720629c6e/mailbox/replies/AP-003-ordered.md). A proof on the mixed-alphabet geometry of Alpöge, Anonymous and Claude, using [AP-002.2](direct-prime-determinant.md). The argument follows the choices inside the Lean proofs. It is a paper refinement of a particular existence construction, not a consequence claimed for every object satisfying the released final signature.

## 1. Statement

In the arithmetic Gaussian geometry [M32461, `v746865`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L26-L66) let $M$ denote the one-row rational object and $O_p$ the unit at $p$. Write $r$ for normalized rank, $\Lambda_p$ for the primitive local lift, and $\ell_p(A:B)$ for `rel`, the length of $A/(A\cap B)$ in units where $\ell_p(O_p:pO_p)=1$. All modules below are in the measured systems. A step is $F(x)_{\ge b}$ for an admissible partition path. Both zero and full are steps of the realized zero filtration (the source path `v665726`), at the respective thresholds.

There is **one** choice of the arithmetic geometry, also satisfying the pairwise primitive join rule of [M67195](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M67195.lean#L11-L40), with the following properties. Use natural logarithms and
$$
 K_B(a)=\tfrac12\inf_{z_i>0}\left[
       \log\det(B\operatorname{diag}(z)B^t)-\sum_i a_i\log z_i\right].
$$
Equivalently this is the maximum of mean log absolute maximal minor plus half basis entropy, over laws with marginals $a$ on nonsingular maximal column sets. Put $H_2(u)=-u\log u-(1-u)\log(1-u)$ with continuous endpoint values.

**Starting steps and full additions.** Start in $m$ rows with $S_0=\bigoplus_j U_j$ for arbitrary steps. In any order add integer columns $v_iM$, obtaining $S_i=S_{i-1}+v_iM$, and end at $M^m$. Set $B=[I_m\mid v_1\ \cdots\ v_n]$ and $a=(r(U_j),r(S_i)-r(S_{i-1}))$. Then
$$
 \sum_p\log p\sum_i
    \ell_p\big(\Lambda_p S_i:\Lambda_p S_{i-1}+v_iO_p\big)
                           \ \le\ K_B(a).                              \tag{1}
$$
In particular this proves `w626813` with half the full row entropy, including the identity columns, by Hadamard and the row formula of AP-002.2.

**Filtered additions in any order.** More generally start at zero and add $v_i U_i$ for **arbitrary** steps $U_i$, ending at full rank. Set $V=[v_i]$, $u_i=r(U_i)$, $d_i=r(S_i)-r(S_{i-1})$. Then
$$
 \boxed{\quad
 \sum_p\log p\sum_i
       \ell_p\big(\Lambda_p S_i:\Lambda_p S_{i-1}+v_i\Lambda_p U_i\big)
 \ \le\ K_V(d)+\tfrac12\sum_{d_i<1}(1-d_i)
                     H_2\left(\frac{u_i-d_i}{1-d_i}\right).\quad}       \tag{2}
$$
No simultaneous splitting, disjoint supports or ordering of the shifts is assumed. The identity steps of (1) can be entered first in (2), with no penalty. For a partial list, append full coordinate columns to reach full rank and use the completed matrix and marginals in the bound. The prime sum measures the successive indices exactly in the source length convention.

## 2. Which choices in the proof preserve a stronger bound?

Take the binary realization of AP-002.2, giving [M17294](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean#L49-L65). At a fixed matrix and fixed paths write $J(\beta),\Delta_p(\beta)$ for its scores. For each finite prime set $P$, all $a\in\partial J(\beta)$ and all $z>0$ the strengthened property is
$$
 L_P(\beta):=\sum_{p\in P}\log p\,(J(\beta)-\Delta_p(\beta))
 \ \le\ \tfrac12\left(\log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z\right).
                                                                    \tag{3}
$$

**Limit lemma.** This property passes to pointwise limits along any common filter where the matrix stays fixed and the presentations are eventually valid for all shifts. The functions $J$ are convex and both scores are $m$-Lipschitz in the sup norm on shifts, uniformly at fixed row count $m$. Put $h=\log z$. At $\beta+t h$, $t>0$, any subgradient of a prelimit geometric function pairs with $h$ at least as much as its backward difference quotient from $\beta$. Use this quotient in (3), take the limit, then $t\downarrow0$. The right derivative of the limiting convex function dominates $a\cdot h$ for every limiting subgradient. The same proof works with validity on each fixed pair of shift vectors. This avoids any choice of consistent maximizing transports.

There are three passages in [M27266, lines 65–69](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M27266.lean#L65-L69). In every passage the paths change while the matrix and shifts stay fixed.

1. For the change from binary to mixed alphabets, [M17735](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17735.lean#L16-L19) uses [M55900](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M55900.lean#L43-L65). Both scores converge along the dyadic pullbacks. The local Cauchy bound is the sum of geometric distances of the pulled-back flags. Use the limit lemma in place of just the compactness of row transports at [lines 131–138](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M55900.lean#L122-L138).
2. In [M42833](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M42833.lean#L15-L18) the argument [M36796](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M36796.lean#L18-L20) raises all paths on a common finite support to the positive domain. Use the same support for all shifts. The geometric limit is ordinary and the local limits use a refining ultrafilter. The [common-support convergence](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M38429.lean#L73-L78) and [actual choices](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M09407.lean#L108-L117) permit exactly the same application of (3).
3. [M35659](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35659.lean#L16-L23) uses the weighted independent copies selected for power invariance and joint Gaussian pair laws. [M30154](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M30154.lean#L18-L29) takes the two scores along the same ultrafilter, by precomposition on paths. This preserves (3) in the [passage to `w071617`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M36002.lean#L164-L178). Realization of the resulting scores keeps their values on every valid presentation.

We thus have (3) on the actual `v359527` chosen in this construction. Use the local systems and primitive lifts of [M53721](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M53721.lean#L19-L45), with the extra pair conclusion as in M67195. This gives all the fields of the arithmetic geometry. It remains to compare their local lengths to (3).

## 3. Why an unordered score controls successive lengths

Fix $P$ finite, a depth $\theta>0$ and $U_j=F(x_j)_{\ge b_j}$. Write $p^t$ for the source real shift to depth $t$, and $X^{[t]}=X+p^t O_p^m$. The local sum in (1) truncated at $\theta$ uses $\ell_p(\Lambda_p S_i:(\Lambda_p S_{i-1}+v_iO_p)^{[\theta]})$. Consider **one** presentation $s_\xi$ with $B$ as in (1), with $\xi=e^t\to\infty$,
$$
  (\xi x_j,-\xi b_j)\quad\text{on the identity columns},\qquad
  (0,-i\theta)\quad\text{on addition }i=1,\ldots,n .
$$
Here $\xi x$ dilates the path parameter. This is [M87586](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M87586.lean#L81-L93) and [M58771](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58771.lean#L17-L23).

The proof uses two different limits.

* **Slopes.** For any subgradient $a^\xi$ in the shifts, [M87586, `w900691` and `w399574`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M87586.lean#L142-L181) bound the addition coordinates by $r(S_i)-r(S_{i-1})$ and the identity coordinates by $r(F(x_j)_{\ge b_j-(\theta n+1)/\xi})$. Indeed, increasing an addition shift a little can change the rank integral only on the newly covered interval, where the preceding state is already present. The identity bound comes from the portion above the last addition. The latter ranks tend to $r(U_j)$ by left continuity, also at atoms. Since the slopes sum to $m$ by common raises and the bounds limit to numbers summing to $m$, every $a^\xi$ tends to $a$.
* **Lengths.** For each $p$ [M58771, `w999042`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58771.lean#L123-L144) gives the truncated sum at most $J(s_\xi)-\Delta_p(s_\xi)+o(1)$. The proof constructs a lattice containing the shifted primitive lifts of every rational step of the presentation. Its volume is $J$ and its length over the sum of the actual weighted column lattices is exactly $J-\Delta_p$, by [M53035, `w975088`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M53035.lean#L102-L155). It contains $p^{i\theta}\Lambda_p S_i$. Adjoin those pieces in order to the lower lattice
$$
    \Lambda_p S_0+\sum_i p^{i\theta}v_iO_p+p^{(n+1)\theta}O_p^m .
$$
At step $i$ the earlier pieces are in $\Lambda_p S_{i-1}$, the later ones already have an extra depth $\theta$. Purity therefore charges at least the indicated truncated index at that step, the argument of [M53035, `w540314`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M53035.lean#L38-L85). The only comparison error comes from replacing the dilated identity lattices clipped to $O_p$ by their limiting primitive steps. It is bounded by the sum of the one-row discrepancies **at fixed depth $(n+1)\theta$**, tending to zero by [M58771](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58771.lean#L55-L80).

Use the length inequality for $p\in P$ in (3). For fixed $z>0$, let $\xi\to\infty$, using the slope conclusion. The truncated sum is bounded by the right side of (3) with $a$. Now let $\theta\to\infty$ using [`w346951`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58771.lean#L74-L80), exhaust the primes, and take the infimum over $z$. This proves (1). In particular $a$ lies in the column basis polytope. The two limits were in this order to avoid any uniform tail assumption. The determinant test remains at fixed positive $z_i$ until after these limits and the finite prime comparisons.

## 4. A graph construction for the filtered case

Use $n+m$ rows, the first $n$ indexed by the additions. Initialize them by $U_i$, the last $m$ by zero. Successively add the full columns
$$
                   g_i=(e_i,v_i).
$$
After $i$ additions the integral shear $(y,z)\mapsto(y,z-\sum_{j\le i} v_j y_j)$ takes the rational state to
$$
             M^i\oplus\bigoplus_{j>i}U_j\oplus S_i .
$$
The primitive state goes to the corresponding direct sum, by the two integral inverses and the direct-sum rule. Thus the enlarged problem ends at full rank and addition $i$ has increment $1-u_i+d_i$.

The index at this step is exactly the one in (2). In the new coordinates the previously saturated state with the new full column adjoined has free $i$th row and last block $\Lambda_p S_{i-1}+v_i\Lambda_p U_i$ independently. Indeed its old $i$th component supplies $-v_i\Lambda_p U_i$ after the shear and the new column supplies $(e_i,0)$. All other factors agree. This computation uses actual additive relations of submodules and the length rule for coordinate maps.

Apply (1). The last $m$ identity columns have inclusion probability zero. Every contributing basis must select one or both of $e_i$ and $g_i$ in each of the $n$ pairs. The indices selected twice form a basis $I$ for $V$, by subtracting the first column of every double from the second. Its absolute minor equals $|\det V_I|$. The probability of a double at $i$ is exactly $d_i$, and conditional on no double the probability of choosing $e_i$ is $(u_i-d_i)/(1-d_i)$ when $d_i<1$. The chain rule and concavity bound the conditional entropy of the remaining choices by the sum in (2) before the factor $1/2$. This maximum is attained by choosing independently with those probabilities given $I$. Thus the displayed right side of (2) is the exact determinant budget of this enlarged problem.

**A check.** If the filtered images are independent and fill, $d_i=u_i$ for every $i$, and only the minor term with its basis entropy remains. When all $U_i$ are full, the extra charge again vanishes. A redundant addition with $d_i=0$ has zero actual cost by the map rule and may be deleted before applying the estimate. No equality of the charge with the true loss is asserted.

The [size and order analysis](ordered-filtered-entropy-penalty.md) gives sharp bounds on the extra entropy charge and distinguishes its order preference from the full budget and actual local loss.
