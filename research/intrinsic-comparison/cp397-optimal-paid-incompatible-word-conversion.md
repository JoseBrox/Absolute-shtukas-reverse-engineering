# Exact leading price for the incompatible nested word read

The [compatible rectangular-reference proof][compatible] requires the old paired name; a new observation is not free just because it has the same underlying word alphabet. Here we retain the actual XOR name and give the sharp leading price of an **exact cloud-only paid conversion** for one incompatible nested read. The best exact word-level implementation uses joint colors, not independent wires or repeated one-letter codes. Its resource cost remains strictly above the original permitted debit. This result is about the literal converter, not the full ordered arithmetic price after paying for it.

## 1. The input and price model

For two three-bit physical letters \(x,y\), write \(e=c+ab\) in \(\mathbf F_2\). The fixed old name is \(u=x\oplus y\) in the frame \((a,b,c)\). At origin both full words are read and their literal hub symbols are preserved. At the early cloud point \(t/\sqrt n\) read \((a,e)\) of both words; at the late point \(M/\sqrt n\) read only \(e\) of each, with \(0<t<M\). The required output records the **same old** \(u\) at origin and at the late point, with coefficient one on every original pair. The old paired score funds
\[
  \frac{M}{\sqrt n}\,n(1+s)\log 2,\qquad
  \theta=t/M,\quad s=1-\theta,
\]
because the nested read lacks one bit in the first interval and two in the second. Reversing the orientation exchanges \(x,y\), not the names; old source records may be carried alongside and then erased. This is not an inverse recovering both words from XOR alone.

Use the [ordinary price rules][rules] at one fixed component: products add, local linear maps with entries bounded by one do not increase the price, a shared diagonal tag of size \(d\) at two locations contributes distance times \(\log d\), and a fully tagged direct sum gives the width times log-sum-exp. We permit an arbitrary independent paid cloud resource \(R\), at arbitrary cloud points, including signed coefficients and correlations across three or more locations. Every branch/control transmission must be included in that resource; maps are local and do not read or alter the literal hubs. An exact-return catalyst is permitted only with exact output \(K\otimes\) the **full literal target**, not merely unchanged marginals. Local restrictions in the proof have entries 0 or 1, so the bounds work independently at each allowed price component. Pre-correlated or consumable old slots, hub-dependent protocols and support thinning are not part of this theorem.

## 2. Optimal color resource at finite word length

Normalize \(q=(u_a,u_b,u_c+e(x)+e(y))\) coordinatewise. At each position, if \(u_a=1\), all four possibilities \((u_b,q_c)\) occur given the early readings. If \(u_a=0\), the common \(a\)-value is known early; there is one central possibility \((0,0)\), and a leaf \((1,a)\). Altogether there are seven possible \(q\) per letter; the late readings convert the realized \(q\) back to the original \(u\).

A proper color has at most one possible \(q\)-word in any early context. Use the actual unit-coefficient resource
\[
 \sum_q |\operatorname{col}(q)\rangle_0\;|q\rangle_{t/\sqrt n}\;|q\rangle_{M/\sqrt n}.
\]
The origin computes the correct color from both full words. The early node filters the color to the unique admissible \(q\); the late node decodes \(u\) from \(q\) and its own \(e\)-readings. Early and late selection merely read original records. No term is duplicated, so this gives the original coefficients, labels and all their reductions. Each color is recoverable from \(q\) at both non-origin points, hence the tensor is reversibly the tagged direct sum of its color branches. If the color loads are \(b_i\), the actual price is
\[
   \frac{M}{\sqrt n}\log\sum_i b_i^s
\]
in each component, not the sum of separate cut-rank prices. Its squared Frobenius norm is \(7^n\). This is minimum integral resource support: freeze the late readings and use real flattening rank at a cut just before the late point. The input there has rank one, the final exact code has rank at least \(7^n\) (choose one original representative per \(q\)), and exact product return cancels catalyst rank. Integral coefficients pay squared norm at least the number of supporting entries, which is at least rank.

The optimal finite load vector **within this color form** is explicit, with no factorwise restriction. Fix a pattern \(v=u_a\in\{0,1\}^n\), of weight \(k\), and let \(m=n-k\). The early choices at its \(m\) zero locations are the vertices of a Boolean cube. Each \(q\) represents a subcube: a central symbol leaves that early choice free, and a leaf specifies it. Different \(q\) in a color must have disjoint subcubes. For each wildcard set \(J\) and fixed four-way string on the \(k\) one positions, one color takes all assignments of the other leaves; this tiles the early cube exactly. The loads are \(2^{m-j}\), with multiplicity \(\binom mj4^k\) at \(j=|J|\). For any \(L\) colors the sum of the subcube volumes used is at most \(L\,2^m\). Buying the smallest cubes first bounds the number of possible labels by exactly the partial sums of that sorted tile vector: each tile has total volume \(2^m\). Align these vectors in decreasing order across the mutually exclusive \(v\)'s. This attains every partial-sum bound together. By concavity of \(x^s\), it minimizes the displayed price.

The single-letter loads are \((3,2,1,1)\). At two letters the joint loads are \((9,7,7,6,3,3,3,3,1,1,1,1,1,1,1,1)\), strictly majorizing the tensor square of the one-letter loads, with the same \(49\) unit entries. Consequently at every \(0<\theta<1\) the two-letter price per letter is strictly smaller than that of the one-letter code. The latter is already strictly below the separate-edge price \((1-s)\log4+s\log7\) after normalization by \(M\sqrt n\), by strict concavity and its four unequal loads. The [exact replay][replay] checks 4,160 physical pairs across one and two letters and both orientations.

## 3. Leading-order lower bound on arbitrary exact paid cloud resources

Fix the two literal late \(e\)-strings. Choose a set \(\mathcal C\) of early contexts, and one actual \((x,y)\) representative for each different permissible \(u\) in their union, with its early read in \(\mathcal C\). Prepare their names at origin, the early contexts at the early point, and the same late constants. The intermediate tensor has disjoint origin supports per used context and is integrally equivalent to a shared index of the number of used contexts: prepare the local sum for each context and take one representative back in reverse. Its price is at most \((t/\sqrt n)\log |\mathcal C|\). The physical hub indices serve only as exact separate witnesses in the original protocol; since the maps act only on the cloud, restrict the same protocol entry by entry on these representatives and keep the chosen origin label. The output has a shared index of the union size at origin and the late point, with exact catalyst returned and no change of positions. Thus additivity and monotonicity on the **actual supplied tensor** give
\[
 \Pi(R)\ \ge\ \frac{M}{\sqrt n}\left(\log|\operatorname{union}|-\theta\log|\mathcal C|\right).
\]
No sum of cut-rank logarithms or additivity of scalar ordered gains is used.

For each of the \(N_k=\binom nk\) patterns of weight \(k\), fix the early orientations at the one locations; independently pick \(2^j\) contexts at the zero locations uniformly with replacement. A word with \(j\) specified leaves is covered with probability at least \(1-e^{-1}\). There are \(\binom mj2^j\) such zero-location words and \(4^k\) independent one-location labels. Some choice of the contexts therefore satisfies
\[
 \frac{|\operatorname{union}|}{|\mathcal C|^\theta}
 \ \ge\ (1-e^{-1})\,N_k^s4^k\binom mj2^{sj}.
\]
The best \(j\) loses at most \(m+1\) against the sum \(N_k^s 4^k(1+2^s)^m\). Conversely, the sorted-color price from §2 is bounded above by the sum of these expressions over \(k\), because \((\sum_k N_k b_{k,i})^s\le\sum_k N_k^s b_{k,i}^s\) for each aligned load. The largest term loses at most \(n+1\) against that sum. Taking slot types, or applying the binomial theorem in \(\ell^{1/s}\), yields the exact leading normalized charge
\[
 \frac{\inf_R\Pi(R)}{M\sqrt n}
  = s\log\left(4^{1/s}+(1+2^s)^{1/s}\right)
      +O\!\left(\frac{\log(n+1)}n\right).
\]
The error and the lower bound hold for the exact protocol class in §1 (not a claim of the exact unrestricted finite-\(n\) optimum). The charge is at least \(\log4>(1+s)\log2\), so even optimally coding the old words does not supply the missing conversion within the old debit. In absolute price units the error is only \(O((M/\sqrt n)\log(n+1))\), while the excess over the authorized debit grows as \(M\sqrt n\) times a positive constant. At the midpoint the normalized logs are about \(1.03972\) for the funded debit, \(1.54161\) for the leading optimum, \(1.62265\) for repeating two-letter codes, \(1.63827\) for repeating one-letter codes, and \(1.66610\) for separate wires.

## 4. Even arbitrary dense thinning exceeds the funded debit

Allow an arbitrary retained set of density \(1-o(1)\) of the original uniform physical pairs, before the conversion; this is a different target from the full literal array of §§1–3. The sharp leading normalized resource rate in the same cloud-only class is
\[
  (3/2+5s/4)\log 2.
\]
For the upper bound keep only typical word types: \(k=n/2+O(n^{2/3})\) ones in \(v\), and \(j=m/2+O(n^{2/3})\) leaves among the other \(m=n-k\) positions. Both are fair-binomial at fixed late readings. The same color resource restricted to these types has cost controlled by the maximum \(N_k^s4^k\binom mj2^{sj}\), times a polynomial. Stirling gives the displayed rate.

For the converse select fixed late readings and a typical pair of types with retained conditional density \(1-o(1)\), which exist by the uniform typical probability and averaging. For each \(v\) freeze one-location early orientations maximizing the remaining retained density; orientations for distinct \(v\) can be selected independently. At the selected type, each \(q\) is compatible with the same fraction \(2^{-j}\) of the zero-location contexts. Let \(\eta(v,q)\) be the fraction of those compatible contexts with a retained physical witness. Its average is at least the retained density: count a context with at least one witness rather than the conditional probability of retaining a particular witness. The same \(2^j\) random contexts now cover the label with probability at least \(1-\exp(-\eta)\ge(1-e^{-1})\eta\). The representative and produced-diagonal argument of §3 applies to the retained target, giving the same exponential type count as the upper bound. The rate gap over the old funded \((1+s)\log 2\) is \((1/2+s/4)\log2>0\). This allows arbitrary dense thinning, but does not show that thinning preserves a centered ordered-array price or an old matched coefficient array.

## 5. A genuinely signed same-array check

The two-row original system uses
\[
 B=\begin{pmatrix}1&0&1&0\\2&1&2&1\end{pmatrix},\
 R=\begin{pmatrix}1&0&-1&0\\0&1&0&-1\end{pmatrix},\
 J=\begin{pmatrix}1&-2&0&0\\0&1&0&0\end{pmatrix},\
 C=(1,1)
\]
on \((O,O,L_a^M,L_b^M)\), with the original XOR. Use the rectangular reference \((O,L_{\text{nested}})[-z]\) with summing row \((1,1)\). In the [prior rectangular augmentation][compatible], \(S=(2,-1)^{\mathsf T}\), \(K=(-1,1)\) add columns \((2,2,-1)^{\mathsf T},(-1,-1,1)^{\mathsf T}\). The new equation row is \((-1,1,0,0,1,1)\), and the new \(J\)-row is \((0,0,0,0,1,2)\). The augmented matrix is unimodular, the original signed \(C\) is untouched and the auxiliary paired output vanishes. The paid code commutes with these constant coefficient maps and produces each original paired coefficient once. The affected old real coefficient array therefore does not change; the independent resource is nevertheless paid separately, including its nonzero integral support.

This is not a vacuous stationary example. In the geometric component the old scalar ceiling is \(-\min(\Delta_a,\Delta_b)\), whereas the reference's nonnegative excess is \((tG_a+MG_e)_+/\sqrt 2\) for independent centered standard Gaussians in the physical score frame \((a,b,e)\). The favorable event at zero reward is the intersection of \(\{G_a\ge0\text{ or }G_b\ge0\}\) with \(\{tG_a+MG_e\le0\}\), whose Gaussian mass is \(3/8-\arctan(\theta)/(4\pi)>0\) by angular measure. This computes the geometric full reference test only; a separately priced, incompatible conversion does not automatically give the compatible rectangular ordered-supply theorem or a finite-place Gaussian law.

**Provenance.** The Callens-audit lane found the joint code and the priced-context lower bound, following Persistent’s actual paired-word conversions and the compatible augmentation. The replay checks the literal code and integer identities of the signed augmentation, not the asymptotic price axioms. No Lean compilation or global catalytic no-go is claimed.

[compatible]: rectangular-reference-exact-ordered-supply.md
[rules]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/519f76941d96c5eda270391075424c2b2e69c840/research/foundations-rebuild/print/how-many-opposite-words-are-needed.tex#L124-L164
[replay]: ../../computations/support/cp397-optimal-paid-incompatible-word-conversion.js
