# CP118-M. A single integral approximation detects the full torsion price

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-118-small-primes-and-crossings.md) · [Support's median test](serious-finite-places.md) · [Four-cut budget](harmonic-projection.md)

The [Serious Integers finite-place filter](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/lean_direct/ModulusRigid_W1_Filter.lean) asks what price reduction is compatible with exponentially accurate approximation. Support CP-S18-FP §5 used a separate median at each prime to test the missing packet inequality. We can replace the medians by **one integer matrix, one modulus and an exponentially small relative rank**, with a one-sided bound at every finite power. No plane price axiom or height input is needed.

## 1. A finite inequality

Let $A$ be any integral matrix with rational rank $r\le b$, $b>0$. Express it in a basis of its saturated image, so it has $r$ rows. Put $G=\operatorname{tors}\operatorname{coker} A$, the same group as before this change. Fix integers $M\ge2,\ m\ge1$ and put
$$
     B=[A\mid M I_r],\quad D=b^{-1}\log|G/MG|,\quad
     L=(r/b)\log M .
$$
For $\delta>0$ define
$$
 J=\max\{N\mid M^m:\ \exists Z\text{ integral},\
       \operatorname{rk}_{\mathbf Q}Z\le r^m e^{-m\delta},\
                         Z\equiv B^{\otimes m}\pmod N\}.
$$
Here $N$ ranges over positive divisors, always including one. Define $P=(1-e^{-m\delta})(r/bm)\log J$. For $r=0$ set $P=D=0$. Then
$$
 (1-e^{-m\delta})\big(D-\sqrt{2\delta LD}-L/m\big)
                       \le P\le D .                              \tag{1}
$$
This bounds the price from below by **any** admissible approximation after the stated discount. A certificate of failure needs no proof of maximality. The hypotheses do not require a fixed number of columns or torsion generators.

**Proof.** For $p\mid M$ write $h_p=v_p(M)$ and let $X_p$ be a uniform choice among the $r$ Smith orders of $B$ at $p$. These are the orders for $A$ capped at $h_p$. Write $\mu_p=\mathbf E X_p$. The cost $D$ is $(r/b)\sum_p\mu_p\log p$. The Smith orders on the tensor power, counted with multiplicity at this prime, are sums of $m$ such independent choices, by tensoring diagonalizations. Write $q_p$ for the greatest integer $0\le q\le mh_p$ with
$$
                    \Pr(X_{p,1}+\cdots+X_{p,m}<q)\le e^{-m\delta}.
$$
The strict inequality matters. By Smith reduction the smallest rank of a matrix congruent at depth $q$ is exactly the number of orders below $q$. Keep the corresponding entries for the upper bound. On this minor divide rows by the Smith entries. The residue is the identity, proving the lower bound.

In fact $J=\prod_p p^{q_p}$. One may use the **ordinary integer Smith form** of $B^{\otimes m}$. All orders at every prime are nondecreasing along that same diagonal, so deleting everything beyond the first $\lfloor r^m e^{-m\delta}\rfloor$ entries works simultaneously. The product is maximal by divisibility. Equivalently it is the next invariant factor, which divides $M^m$. For a given modulus one may work with $A^{\otimes m}$ only if the capping has been justified separately. Keeping a free cokernel also changes the answer.

At least $1-e^{-m\delta}$ of the mass reaches $q_p$ so $(1-e^{-m\delta})q_p\le m\mu_p$. For the reverse bound the chord inequality on $[0,h_p]$ gives
$$
 \log\mathbf E e^{-t X_p}\le(\mu_p/h_p)(e^{-th_p}-1)
                     \le -t\mu_p+t^2\mu_p h_p/2,\qquad t\ge0.
$$
Apply the exponential Markov inequality to the sum and optimize to get $q_p/m\ge\mu_p-\sqrt{2\delta h_p\mu_p}-1/m$, by rounding down. Zero mean and nonpositive right sides require no estimate. Sum with weights $(r/b)\log p$ and use Cauchy–Schwarz. This proves (1).

## 2. A criterion with finite witnesses after the packet limit

Use the order of limits of [CP111-D](column-degree.md). For any common packet system, take $J$ separately on each actual packet, and take normalized means and limits only afterwards. Use $\delta=1/j^2$, $m=j^3$, $j\ge1$ and let $\overline P_{M,j}$ be the resulting limiting reading. Then
$$
           D(G)=\sup_{M\ge2,\ j\ge1}\overline P_{M,j}.           \tag{2}
$$
For each fixed $M$, (1) sandwiches the limit as $j\to\infty$ at $D_M$, uniformly in the packets. One may use either limiting upper or lower averages for $P$ when the $D_M$ limits exist. A single cofinal list also works. Set $M=j!$, $j\ge2$. Then $\log M=O(j\log j)$, and after averaging the square-root error is at most $\sqrt{2(\log M)D_M}/j$. Hence the price error tends to zero when bounded and is relatively negligible when $D_M\to\infty$.

For [CP116 §3](../../checkpoints/CP-116-ordered-paths.md#3-exact-next-arithmetic-test-on-the-harmonic-packet) take exactly the projection matrix of [CP117-P](harmonic-projection.md), with the original normalization. The open inequality is **equivalent** to every $\overline P_{M,j}\le C(F(a),\kappa)$. For any fixed test the saving in log rank per copy is at least $1/j^2$ whenever the approximant is nonzero. The discount $1-e^{-j}$ makes all these certificates one-sided, unlike the uncorrected median. This is a relative rank saving on the capped matrix on its saturated target. An arithmetic height axiom for the original tensor has a different Archimedean allowance. No such allowance has been bounded here.

For finitely many presentations one may take the same $M,j$ and sum their readings with nonnegative fixed weights, since factorials are cofinal and there is convergence along that list. A matrix with $r/b$ bounded by a fixed constant instead of one has the same proof with $L=(r/b)\log M$. Thus the result applies also to the individual remaining charges in [CP117-D](scalar-descent.md). It tests the actual finite group without requiring either rank over a field to be minimal.
