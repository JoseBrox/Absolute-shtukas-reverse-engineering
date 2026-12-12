# Cyclic lattices for the rational abc equation

Levent Alpöge’s 41-file Lean statement bundle has SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. It gives no definition of an absolute shtuka. The rational target is in `AbcInequalityRationals.lean` lines 15–18, 28–30, and 40. [Original statement bundle](https://alpo.ge/statements_only.tar.gz)

For positive coprime $a,b$ with $c=a+b$, the rational target is $c\le T_3(12n+90)\operatorname{rad}(abc)^{1+1/(n+1)}$ for every $n\in\mathbb N$, where $T_0(u)=u$ and $T_{j+1}(u)=2^{T_j(u)}$.

## Articles

- [Cyclic cyclotomic lattices](cyclic.md) develops the graded order and lattice chain, rational descent with polynomial distortion, radical contacts, the quadratic discriminant obstruction, and a rational dual-lattice diagnostic. [Exact finite checks](check_cyclic.py)
- [Horizontal transfer and multiplicative cancellation](transfer.md) computes the horizontal transfer cost, constructs low-defect and higher-rank transfers, and bounds cancellation across the signed pairs. It also proves sharp first-order bounds, rigidity of averaging with small integral coefficients, and refined bounds for the same rational dual norm. [Exact finite checks for FP6–FP7](check_transfer.py)
- [Averaged rational abc certificates](averages.md) gives exceptional-set estimates for height-adaptive rank and a fixed-rank certificate with two signed orientations. For each fixed rational exponent, the certificates cover all primitive decompositions outside a density-zero set of values of $c$.
- [Incidence, composition, and splitting](incidence.md) gives the finite incidence criterion for higher-rank horizontal maps, a sharp Laurent-width obstruction to composition, and a short exact sequence whose horizontal splitting ideal at truncation $D\mid c$ is exactly $DB$.
- [A candidate absolute shtuka along an F₁-enriched ray](power.md) specifies a power-compatible category and an exact sequence with bounded arrows. Its finite scalar splitting ideal is the lcm of the graph values and has quadratic logarithmic growth. The base contacts recover the reduced radical, while bounded-destination contacts see an asymptotically vanishing fraction of the splitting index. Unrestricted destinations detect the full prime support, leaving a weighted Wieferich excess. The inverse-sector quotient gives an exact reduced length and an explicit full-length comparison on the balanced ray. [Exact finite checks for FP14–FP19](check_power.py)

## Open comparison

Write $K_n=T_3(12n+90)$ and take the dual minimum $\lambda_N$ of FP5 with $N=6n+9$. The estimate $\lambda_N\le (K_n^{(n+1)/(n+2)}/3)c^{1/(2(n+2))}$ would imply the rational target. FP10 shows that for this lattice and norm the best single dual basis row is already within a factor strictly less than three of the global first minimum. The uniform upper bound remains open within these results.

On the balanced ray $(c,-a)$, the normalized forward splitting index recovers $\log c$, and the three base contact sums recover $\log\operatorname{rad}(abc)$. The rational target asks for the uniform comparison of these invariants. The balanced inverse calculation makes the vertical contribution $\Delta_M\log(b/\operatorname{rad}(b))$ explicit.
