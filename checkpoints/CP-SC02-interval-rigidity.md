# CP-SC02 — The growth scale for congruence-preserving first differences

Independent all-lines experiment on `research/independent-all-bottlenecks` under [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), [main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38). Direct specification [Alpöge’s statement bundle](https://alpo.ge/statements_only.tar.gz), SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, rational abc target. See [the second construction](../research/independent/second-construction/README.md) and [background](../references.md#congruence-rigidity-sc4sc5). These elementary obstruction proofs are independent of assumptions on the arithmetic comparison.

**BN-01/02, F0.7a and D1, proved here subject to independent review.**

- [SC4](../research/independent/second-construction/rigidity.md) computes the least transverse norm on a three-point lattice to within $1/2$. For a function on $[0,L]\cap\mathbb Z$, just $F(n+p^2)\equiv F(n)\bmod p$ forces polynomiality of low degree under the explicit prime sum condition in Theorem SC4.1. All primes suffice for $\log H\le c_0\sqrt L$, $c_0<1/(8\sqrt{20})$, eventually. A single supported value gives a degree-$L$ counterexample at $\log H\sim\sqrt L$. The order of growth is sharp. The constant is open.
- [SC5](../research/independent/second-construction/permutations.md) treats unordered fibers with integral coefficients, including variable branch labels, and gives a bound uniform in fields of bounded degree. For monic families of fixed rank and all roots of magnitude $o(L^2)$, even a common field changing with the interval forces affine splitting. A nonlinear component requires the number of fields to grow at the rate in Theorem SC5.3.

**Verification.** SC4 isolates the prime sums, the Hankel minor, and a squarefree-layer resultant argument including degree drops modulo primes. SC5 gives the simultaneous-embedding count by a monotonicity subdivision of bounded complexity. The primorial example, the degree-two example and the varying quadratic fields specify the scope. No numerical data or unverified effective approximation statement enters the proofs.

1. Find a transverse derivative on a sparse domain, or an arithmetic object whose growth and congruences evade the interval theorem.
2. Bound its norm in terms of the reduced radical. The rank-two reformulation alone leaves that inequality open.
