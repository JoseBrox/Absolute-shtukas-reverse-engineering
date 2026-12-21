# Recovering the local laws from integral products

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a204d9501d480278f1bc0c32242caedee1b1d2a5/research/foundations-rebuild/recovering-the-local-laws-from-integral-products.md).*

**AP-007.15a.** In [AP-007.5c](primitive-products-at-every-depth.md) the prime-power lengths obtained by averaging come with auxiliary random lengths, and the product calculation is conditional on the same realization in both factors. In the signed word geometry the **joint distribution of all these local lengths is determined by the ordinary length table**. The distributions of depths between consecutive integers are determined too. This holds with systems of equations having witnesses at arbitrarily high precision.

Two different operations on a subobject $A$ do the work. Taking a product of the subobjects adds depths. Taking the ordinary tensor product of the quotients by the subobjects takes their minimum. The first operation separates the random lengths by concentration, the second recovers a depth profile by its moments. All the tests use integer windows and the integral operations of [AP-007.14a](the-product-of-arbitrary-integral-modifications.md) and [14b](derived-products-of-integral-relations.md).

This is uniqueness **from the full prime-power geometry at a given prime**, including its copies and disjoint products. It neither proves uniqueness of the starting tensor prices nor asserts that every conditional length table satisfies the global adelic estimates by itself.

## 1. What is identified

Fix a prime $p$. Use the finite sorts $Q_n^a$ and their lengths $w_n$ as in AP-007.14a §1. The tower unit is $O$. Work with any countable diagram, retaining renamed disjoint copies, the required products, and the finite-level and approximation tests appearing below. One may enlarge a diagram countably for each calculation. Statements of joint law mean all finite-dimensional distributions. Use the same signed realization throughout, including the same common limiting choices on normalized copies when used.

The [component construction of AP-007.5c §3](primitive-products-at-every-depth.md#3-conditional-distributions-in-a-bounded-window) gives, at a random component $\omega$, a positive measure $\mu^\omega_{A,n}$ on $[0,n]$ of mass $a$ for $A\in Q_n^a$. Write
$$
     w_n^\omega(A)=\int(n-x)\,d\mu^\omega_{A,n}(x),\qquad
                  w_n(A)=\mathbf E w_n^\omega(A).                    \tag{1}
$$
Depth zero is a full direction. Depth $n$ includes the missing directions. Reduction to $j\le n$ caps the measure by $x\mapsto\min(x,j)$. Renaming preserves it. Only the common component is random here. When integrating several measures at a fixed component we use their ordinary product.

**Theorem.** For $A\in Q_n^a$, $B\in Q_n^b$ on disjoint supports, the following are identities at the component. Write $A^b,B^a$ for the two cylinders in the array, and $f_*$ for pushforward of measures. Suppress $\omega,n$ on the measures.
$$
 \begin{split}
       \mu_{A\diamond_n B}
          &=(\min(n,x+y))_* (\mu_A\otimes\mu_B),\\
       \mu_{A^b+B^a}
          &=(\min(x,y))_* (\mu_A\otimes\mu_B).
 \end{split}                                                         \tag{2}
$$
Here and below the maps on the right have arguments $(x,y)$. Direct sums add the measures. These rules and (1) with the cap and copy conventions determine the entire joint law of the measures uniquely. In particular any choices of auxiliary limits in the component construction have the same joint effect on all these tests.

For the explicit reconstruction of a component length take $a>0$, put $\widetilde A$ equal to the tower pullback of $A$ containing $P_n=p^nO^a$ and put
$$
        Z^\omega=n-w_n^\omega(A)/a .
$$
Let $B_j=\widetilde A^{\diamond j}$ use $j$ disjoint copies. For $0\le t\le n$, $k=\lfloor jt\rfloor$, we have
$$
  \boxed{\quad
     \left|\frac{w_k((B_j)_k)}{j a^j}
               -\mathbf E (t-Z^\omega)_+\right|
                      \le\frac1j+\frac n{2\sqrt j}.
  \quad}                                                             \tag{3}
$$
Use $w_0=0$. No knowledge of the component probabilities enters the left test. Different finite systems can be combined in this test to recover their joint law.

## 2. Component identities in the completed sorts

We recall the limiting details needed for (2). The construction of AP-007.5c §§2–3 records the component at the positive word stage, then takes joint weak limits of compact tables in passing to signed windows. It permits all the clipped volume tests
$$
                     c_t(A)=\int(t-x)_+\,d\mu_A(x),\qquad 0\le t\le n ,
$$
at rational $t$. These determine the measure with its stated mass. At the positive stage this is the length obtained by joining the pullback with the ambient unit shifted down by $t$, relative to that floor. These auxiliary tests with nonintegral $t$ are used to prove existence, and will be recovered from integer tests in §4.

At this stage write $H,H'$ for the respective origins (including any common raise), and $L,M$ for the pullbacks of two finite predicates to the bands in their respective units. By [AP-007.5b (11)](convolution-for-arbitrary-linear-systems.md#5-two-moving-cutoffs) the join of the two cylinders has volume given by the smaller depth. Joining also with the floor at $t$ gives exactly
$$
                \iint (t-\min(x,y))_+\,d\mu_A(x)d\mu_B(y).
$$
Indeed use the two moving cutoffs there relative to the product origin, with both thresholds $-t$, giving $\max(0,t-x,t-y)$. The product of the two pullbacks inside the volume lattice, with floor at $n$ added, has clipped length
$$
                     \iint (t-x-y)_+\,d\mu_A(x)d\mu_B(y)
$$
by convolution, [AP-007.5b (1)](convolution-for-arbitrary-linear-systems.md). The same formula holds after applying an output matrix in each variable and using the image measures. To see it, add the target floor to each image before tensoring. The matrices are integral and terms with a floor component already lie in the output floor at $n$, hence below the one at $t$. The interchange rule there applies to the enlarged full-row presentations.

The product inside the volume lattice lies in the cylinder intersection. By [AP-007.5c (6)–(7)](primitive-products-at-every-depth.md#3-conditional-distributions-in-a-bounded-window) the length difference is
$$
              \iint \big(n-\max(x,y)-(n-x-y)_+\big)
                                             d\mu_A(x)d\mu_B(y).     \tag{4}
$$
This bounds the discrepancy on **every** $c_t$ after applying the two output matrices, by contraction of image distance and of adjoining a floor. These assertions are continuous statements in the component measures, lengths and clipped tests, hence hold also in the joint weak limits.

For clarity on the completions, a change of input of distance $\epsilon$ changes any clipped test by at most the component distance, of expectation $\epsilon$. For a cylinder one multiplies this bound by the opposite arity. Choose approximations with summable successive distances, so all these tests converge almost surely, and use the determinate weak topology on the compact depth interval. This passes the join identity and the discrepancy bound to completed inputs as in AP-007.5c §3. The length operations in the finite tests, including sums and kernels in a window, preserve their component identities by the same construction. Equalities in the measured quotient have zero expected distance and hence hold at the component on the countable diagram.

For primitive reductions, their measures are supported on $\{0,n\}$ almost surely by [AP-007.5c §4](primitive-products-at-every-depth.md#4-why-a-primitive-lift-has-deterministic-depth-law). Thus (4) vanishes with either such input. Apply output matrices to a pair of primitive reductions. By [AP-007.14a (4)](the-product-of-arbitrary-integral-modifications.md#3-construction-and-continuity) the image of the intersection is exactly the product of their images in the new sense. We have therefore proved the first identity in (2) for the dense family of primitive presentations, at every rational cutoff simultaneously. Continuity of the product in AP-007.14a (1) and the preceding approximation argument prove it throughout. The second identity has already been proved for all inputs. Direct sums use orthogonal row blocks, equivalently additivity of the clipped tests on separate rows.

Finally the measure at any depth $N\ge n$ of the lift $\widetilde A$ in §1 is the same measure on $[0,n]$ viewed inside $[0,N]$. Indeed it has that cap and is supported at depths at most $n$ by containment of the entire floor, also seen from $w_N^\omega(\widetilde A_N)=w_n^\omega(A)+(N-n)a$. These facts allow powers to be computed in larger windows.

## 3. Recovering all component lengths

At the same $\omega$ take independent variables $x_1,\dots,x_j$ of law $\mu^\omega_{A,n}/a$. By (2) in the window $jn$ the depth of $B_j$ with its mass normalized to one has the law of their sum. Thus the left numerical test in (3) is the average, first over these variables and then over $\omega$, of
$$
                      \left(\frac{k}{j}-\frac1j\sum_i x_i\right)_+ .
$$
The mean of each variable at the component is $Z^\omega$ by (1). Its variance is at most $n^2/4$. The positive-part function is 1-Lipschitz, proving (3). Right derivatives in $t$ of the resulting limiting function give the distribution function of $Z^\omega$, including its atoms (with the total mass fixed at the endpoint).

For several inputs $A_i$ use one common depth $n$, lifting by their floors. Form a direct sum with any nonnegative integer multiplicities $b_i$, not all zero. There is no independence assumption on the summands. Its variable $Z^\omega$ multiplied by its arity is exactly
$$
                  \sum_i b_i\big(n_i a_i-w_{n_i}^\omega(A_i)\big)
$$
in the original depths and arities $n_i,a_i$. Thus we know all moments of every such linear form. The moment of degree $k$ is a polynomial in the $b_i$ whose coefficients are the mixed moments multiplied by the multinomial coefficients. The nonnegative integer grid determines that polynomial by successive univariate interpolation. The joint variables are bounded, so their mixed moments determine their law by polynomial approximation on a compact box. This proves the joint assertion for lengths. In this argument the lift convention follows even just from the cap and the ordinary pullback length identity. The excess depth beyond $n_i$ in the lift has expectation zero and is nonnegative.

For example, the variance of the component length is detected by the limiting function in (3). A deterministic component length is equivalent to that function being $(t-\mathbf E Z^\omega)_+$ on the entire interval. This tests whether averaging loses information about that length.

## 4. Recovering the fractional depths

For an input $A$ at depth $n$, let $D_j$ be the sum of its $j$ cylinders on the $j$-fold array, using renamed disjoint copies. Thus the quotient by $D_j$ is the ordinary tensor power of the quotient by $A$, using [AP-007.14b (1)](derived-products-of-integral-relations.md#1-objects-and-supports) with the lifted denominators. Write
$$
                      q^\omega(t)=\mu^\omega_{A,n}((t,n])/a .
$$
By the second identity in (2), the normalized depth of $D_j$ has the law of the minimum of $j$ independent such depths at the component. Consequently
$$
               n-\frac{w_n^\omega(D_j)}{a^j}
                                =\int_0^n q^\omega(t)^j\,dt .        \tag{5}
$$
This is where using the other product would change the answer.

By §3 the left sides are jointly determined as random variables in distribution, for all $j$ and all inputs. For each realized moment sequence, (5) with the known zeroth moment $n$ determines the pushforward of Lebesgue measure on $[0,n]$ under $q^\omega$, since it is supported on $[0,1]$. A decreasing right-continuous function is recovered from this distribution. Explicitly at $t<n$ take the supremum of rational $s\in[0,1]$ for which the mass above $s$ exceeds $t$, with empty supremum zero. At $n$ take zero. These operations are measurable because interval masses can be computed by monotone continuous approximation and the continuous integrals by polynomial approximation. Thus (5) recovers the joint law of all the $\mu^\omega_{A,n}$, including mass at zero and the cap. This proves the theorem.

In particular the conditional law of every positive primitive formula, including a high-precision witness read in a low window, is already encoded by ordinary integral formulas, their completed products and lengths. There is no choice of a phase interpolation in this reconstruction. The numerical data do still include the lengths on **mixed** supports. No independence of torsion phenomena after averaging, or canonical coupling across different primes, is asserted. Paper proof.
