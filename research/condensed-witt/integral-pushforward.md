# An integral pushforward recognizes the marked Witt order

Ordinary trace and norm can agree on distinct integral orders. The coefficient of the highest marked power gives a different functional: its multiplication pairing detects every enlargement of the monogenic order. It also has a geometric realization in the independent projective model.

## The normalized integral functional

Let \(R\) be a domain, \(K\) its fraction field, and \(C\) a finite torsion-free unital \(R\)-algebra of rank \(n\) with marked element \(z\). Assume \(z\) has generic characteristic polynomial \(Q\), monic of degree \(n\) over \(R\), with distinct roots over a splitting field. Cayley–Hamilton gives \(Q(z)=0\), and the generic multiplication operator has minimal polynomial \(Q\), by distinctness of the roots. A polynomial in that operator vanishes exactly when its value at \(z\) vanishes, by applying it to the unit. Thus \(A=R[X]/Q\) embeds in \(C\) with the same generic fiber. Define \(\lambda:A_K\to K\) to take the coefficient of \(z^{n-1}\) in the power basis.

Then \(C=A\) if and only if there is an \(R\)-linear map \(C\to R\) taking \(1,z,\ldots,z^{n-2}\) to zero and \(z^{n-1}\) to one. The moments identify its generic extension with \(\lambda\). If \(\lambda(C)\subseteq R\), then \(\lambda(ca)\in R\) for every \(c\in C,\ a\in A\), since \(ca\in C\). But the pairing matrix \((\lambda(z^{i+j}))_{0\le i,j<n}\) has zeros above the antidiagonal and ones on it; reversing columns makes it triangular with unit diagonal. It therefore identifies \(A\) with its \(R\)-linear dual. Its dual lattice inside \(A_K\) is exactly \(A\), so \(C\subseteq A\). Conversely \(A\) carries this integral coefficient functional. Normality of \(R\) and local freeness of \(C\) are not needed. Once \(A\) is identified, the same pairing remains perfect under arbitrary base change, even where the roots collide and the generic trace expression has no meaning.

On the split generic fiber the functional is
\[
  \lambda(c)=\sum_i \frac{c(z_i)}{Q'(z_i)}
\]
by the leading coefficients in Lagrange interpolation. This expression uses the full marked algebra, not the unweighted trace. The hypothesis on the pushforward is its integrality on **all** sections of \(C\); checking only the displayed moments on the already supplied polynomial subalgebra gives no information about that integrality.

## Exact controls and the projective model

For the [proper-face order](proper-subset-evaluation.md#all-indices-on-the-geometric-progression-including-wild-collisions) on consecutive powers over a discrete valuation ring, subtract a common lift on the first \(n-1\) evaluations. A residual \(w\) in the last slot contributes \(w/Q'(q^{n-1})\) to \(\lambda\) modulo the integral ring. The order of \(Q'(q^{n-1})\) is \(A_*\), and the allowed residuals have order at least \(B_*=A_*-v(q-1)\). Hence the resulting map on \(B/A\) is injective into \(K/R\) with image exactly the classes of \(\varpi^{-v(q-1)}R\). In the dyadic example \(q=3\) the extra tuple \((0,0,0,16)\) gives \(\lambda=16/(26\cdot24\cdot18)=1/702\), of order \(-1\). In the [rank-three torsion-divisor overorder](proper-subset-evaluation.md#several-residue-clusters-and-the-laurent-base), the added column instead gives \(1/(q+1)\), since the native last Newton polynomial is monic of degree two.

In the [independent projective model](projective-k-theory.md), let \(p:\mathbb P(V_n)\to\mathrm{pt}\) be the equivariant projective bundle and \(z=[\mathcal O(1)]\) in the quotient convention. The equivariant Euler pushforward applied to \(z^{-(n-1)}c\) has exactly the required moments. Indeed \(\mathcal O(-j)\) for \(1\le j<n\) has no cohomology, while \(\mathcal O\) has just the trivial degree-zero section; see the [projective-space cohomology calculation](https://stacks.math.columbia.edu/tag/01XS). Vanishing is equivariant as well, since the underlying cohomology vanishes. This supplies a concrete positive control: a normalized Euler pushforward, not merely the trace and norm, can identify the integral order. It neither supplies such a map on the absolute-shtuka overlap nor constructs that overlap.

The [exact replay](check-integral-pushforward.js) evaluates the weighted moments over several integral split progressions with integer arithmetic and checks the named dyadic residual. The proof of unimodularity, not the replay, gives the assertion over arbitrary base rings.
