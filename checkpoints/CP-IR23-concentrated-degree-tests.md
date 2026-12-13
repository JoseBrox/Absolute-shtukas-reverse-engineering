# CP-IR23 — Sparse tests for the actual marked degrees

Independent all-lines experiment, branch `research/independent-all-bottlenecks`, scope [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20). Use the actual all-channel indexed, integral-image, period and mixed comparison domain of [IR21](CP-IR21-abundant-positive-degrees.md) and [IR22](CP-IR22-index-at-every-weight.md), on both originals and tests. Main pin `a26553bc902baaeecc984869e18ca43cecc0be38`, [C39 `3a87dff`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3a87dff68e9fc4bae46e994df17c5521a24142a9) for the actual rational periods and mixed image, and [A32 `c79e72d`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/checkpoints/F0-5c-A32-local-lattices-and-Tate-specialization.md) for the local lattice used in IR22. [IR23 proof](../research/independent/25-concentrated-degree-tests.md)

**BN-01 / BN-06, F0.5c.** At each eligible original triple of height $h=\log c$, keep precisely the prime powers $p^{v_p(abc)}$ with $p\ge5$ and $v_p(abc)\ge\sqrt K$, and put them into a single test $x^*=(3,C-3,C)$ with $v_2(C)=5+\lceil h/\log2\rceil$. Its height is between $h$ and $4h+O(1)$. For every original even weight $k\ge2\sqrt K$, the intrinsic cyclotomic sum is dominated by that of this same test. The IR22 identities imply

$$
\log I_k(x)\le(-\mathcal D_k(x^*))_++O(h^{9/10}),\qquad
\mathcal D_k(x)\ge\log\operatorname{rad}(abc)-h-(-\mathcal D_k(x^*))_+-O(h^{9/10}).
$$

They also give the direct index-to-index upper bound with the same error. The omitted $O(\sqrt K)$ small weights cost $O(h^{9/10})$ in each full-weight mean. A test deletion transfers with at most this additional number of original weight exceptions. The test family consists of $(3,C-3,C)$ with $32\mid C$, $3\nmid C$ and exponents at odd primes dividing $C$ at least $(\log C)^{1/10}/3$, and has at most $\exp(O(H^{9/10}))$ elements on $H\le\log C<2H$.

The full-weight mean index is $o(h)$ uniformly on all originals if and only if it is $o(h^*)$ on the tests alone. For the mean negative degree, the equivalent tests are the test-family mean negative part $o(h^*)$ and the qualitative radical lower bound on the originals. A fixed positive fractional weight cutoff gives the variant with $\exp(O_\tau(H^{4/5}))$ tests, larger-weight error $O_\tau(h^{4/5})$, and mean small-weight loss $O(\tau h)$. These are reductions on the actual same-object degree and index inputs. No new estimate on the test family or on the qualitative radical deficit is assumed to be proved. Independent review remains open.

1. Bound the mean intrinsic order on the specified tests while retaining every positive-depth cap and the original real and finite costs.
2. For a uniform degree result, also obtain the qualitative radical bound on the original domain and keep the supported comparison requirements separate.
