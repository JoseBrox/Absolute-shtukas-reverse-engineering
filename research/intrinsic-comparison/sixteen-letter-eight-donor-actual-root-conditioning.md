# Distortion of the actual max-11 marked isomorphism

**Result (F0.7a/F0.7b).** For the specific [eight-donor integral isomorphism with complementary transpose](sixteen-letter-eight-donor-complementary-transpose.md), take the [original reciprocal root metric](sixteen-letter-eight-donor-root-metric.md) at the volume-balancing scale \(a=10^{-1/5}\). The actual map \(F:P_3\to X_2\) satisfies
\[
  26<\|F\|<165,\qquad
  2.5\,10^{22}<\|F^{-1}\|<8.17\,10^{22}.
\]
It is severely ill-conditioned under this metric despite integral index and absolute real Jacobian both equal to \(1\). These are bounds on the **published max-11 witness**, not on an optimizer or every comparison preserving the marks. They do not strengthen the [universal forward floor](sixteen-letter-root-metric-forward-floor.md) by claiming its lower bound for all maps. The source and target throughout are the actual literal marks with their primitive bases.

## Exact certificates

The published transports between the four 456-dimensional groups are isometric for this family and its reciprocal true-dual. The actual matrix is their direct sum, so the operator norms reduce to one group (not the Hilbert–Schmidt norms, which double on the full sum). Reassemble the integer matrix on the literal \(P_3,X_2\) bases from the original max-11 raw blocks. Invert it modulo the five fixed primes listed in the [replay](sixteen-letter-eight-donor-actual-root-conditioning.js), reconstruct centered integers, and check **both** products equal the identity over the integers. Thus correctness of the inverse does not rely on an assumed CRT height bound.

In row convention, a block \(B_{UV}\) from a source component \(U\) to a target component \(V\) contributes
\[
 a^{\epsilon_V-\epsilon_U}
  \operatorname{tr}(H_U^{-1}B_{UV}H_V B_{UV}^{\mathsf T})
\]
to its squared Hilbert–Schmidt norm. Here \(H\) is five times the unscaled Gram in the actual basis and \(\epsilon=1,-1,0\) on a primal, dual, or scalar component. The factor of five cancels. All coefficients are nonnegative rationals. Exact calculation with the primitive target and source bases gives the following coefficients in the order \(a^{-2},a^{-1},1,a,a^2\):
\[
\begin{split}
 \|F\|_{\rm HS}^2 :\ & (47574/25,\ 55779/10,\ 51146/5,\ 9705/2,\ 0),\\
 \|F^{-1}\|_{\rm HS}^2 :\ &
 (145548616545838549823556707148815056797844157/5,\\
 &1732957765760063197855849356095505914286428460,\\
 &13264740732551442625303081924766569839484987401/5,\\
 &1900296817032821891196027971056113306369471779,\ 15813590947).
\end{split}
\]
Use \(6309/10000<a<6310/10000\), certified by fifth powers, and bound each Laurent term at the appropriate endpoint. This yields \(164<\|F\|_{\rm HS}<165\) and \(8.16\,10^{22}<\|F^{-1}\|_{\rm HS}<8.17\,10^{22}\). Only the **upper** Hilbert–Schmidt estimates bound the operator norm from above; its lower estimates come from the following individual unit scalar tests.

On the normalized group, the source unit at node 0, raw coordinate 17 (source row 7, all indices zero-based) gives squared forward expansion \((966/5)a^{-1}+346+84a\). The target unit at node 6, raw coordinate 31 (target row 127) gives squared inverse expansion
\[
 (992669956084572504688101450556182688162191246/5)a^{-1}
 +297968924722859399022668012646555784244557958
 +30039266170914751219361004420408419971795030 a .
\]
Endpoint arithmetic verifies the two strict lower bounds. A separate exact rational calculation at \(a=1\) matched the squared Hilbert–Schmidt sums \(564064/25\) and \(31576562263061706620386025267673481078630287488/5\). None of these comparisons asserts a canonical released height, or excludes another integral unit with much smaller inverse norm.

## Reproduction

Use Node 18 or later from this directory. The script checks the exact Git blobs of its five inputs before evaluating the published complement verifier or using its data, then checks the dimension, determinant trail, raw marked checks, both inverse products, Gram cofactors, and the endpoint inequalities.

```sh
node sixteen-letter-eight-donor-actual-root-conditioning.js \
  sixteen-letter-eight-donor-complementary-transpose.js \
  sixteen-letter-eight-donor-integral-isomorphism.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-complementary-transpose.json
```

A [paired marked correction](sixteen-letter-max11-inverse-witness-paired-repair.md) keeps the marks and unit determinants and strictly improves the inverse operator norm at the balanced scale. The displayed bounds above still describe the original map. The repair slightly increases the forward norm but lowers the overall condition number by more than 9.5% at the balanced scale. The same [marked comparison](sixteen-letter-max11-inverse-witness-paired-repair.md#the-condition-number-improves-on-a-closed-interval-of-scales) improves the condition number throughout the closed scale range from 0.45 to 2.
