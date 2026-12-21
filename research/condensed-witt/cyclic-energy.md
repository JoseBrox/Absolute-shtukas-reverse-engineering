# A quantitative test for Laurent descent from cyclic restrictions

The [circle-continuity criterion](cyclic-descent.md) uses a continuous extension of compatible values on all complex roots of unity. One can instead test finite adjacent differences, without first constructing the extension. The test gives an explicit bound on the integral Laurent support. It is a conditional descent criterion for a comparison already in common frames, not a construction of those frames.

Let \(f=(f_N)\) be an integral compatible family, with \(f_N\in\mathbb Z[q,q^{-1}]/(q^N-1)\) as in the [finite cyclic system](cyclic-restrictions.md). For \(\omega_N=\exp(2\pi i/N)\), set
\[
 E_N(f)=N^2\,\frac1N\sum_{j=0}^{N-1}
 \left| f_N(\omega_N^{j+1})-f_N(\omega_N^{j})\right|^2 .
\]
Then \(f\) comes from an integral Laurent polynomial if and only if \(E_N(f)\) is bounded on a cofinal set of orders under divisibility. Moreover, if the bound is \(M\), the polynomial is supported in \([-\lfloor\sqrt M/4\rfloor,\lfloor\sqrt M/4\rfloor]\). Thus a sufficiently large bounded stage already gives the polynomial in that fixed exponent window. Agreement on a cofinal family is still needed to descend a given compatible system.

## Proof

Write \(c_{k,N}\) for the integral cyclic coefficients and \(d_N(k)=\min(k,N-k)\) for \(0\le k<N\). Finite Fourier orthogonality gives
\[
 E_N(f)=N^2\sum_{k=0}^{N-1}|c_{k,N}|^2|e^{2\pi i k/N}-1|^2.
\]
On \(0\le d\le N/2\), the inequalities \(2x/\pi\le\sin x\le x\) for \(x=\pi d/N\) show that \(E_N\) lies between \(16\) and \(4\pi^2\) times the integer energy
\[
 W_N(f)=\sum_{k=0}^{N-1} d_N(k)^2c_{k,N}^2 .
\]
In particular, a nonzero coefficient at distance \(d\) contributes at least \(16d^2\). At bounded stages larger than \(2\lfloor\sqrt M/4\rfloor\), all coefficients have unique lifts to the asserted fixed exponent window. Any two sufficiently large bounded stages divide a third sufficiently large bounded stage by cofinality. The quotient transition cannot merge exponents inside the window at any of the three stages, so the lifted coefficients agree. Every stage is the image of some sufficiently large bounded stage, giving descent.

Conversely, an integral Laurent polynomial of finite support has uniformly bounded \(E_N\). Indeed, on the complex circle each monomial \(q^k\) has adjacent difference of absolute value at most \(2\pi |k|/N\). Summing this bound with the absolute coefficients and squaring proves a uniform bound, including the small orders where support can collide.

The equivalent integer criterion uses only \(W_N\); if \(W_N\le B\) on a cofinal set, one obtains the support interval \([-\lfloor\sqrt B\rfloor,\lfloor\sqrt B\rfloor]\) directly. The criterion applied to matrices and their inverses entrywise descends integral isomorphisms when the finite cyclic maps are already compatible in common frames.

## A bounded-value counterexample

The profinite character of the [Laurent descent proof](cyclic-descent.md) has absolute value \(1\) at every root of unity, so uniform boundedness of values cannot replace the adjacent difference condition. Along \(N=3\cdot2^r\) its unique exponent has distance \(N/3\), giving \(W_N=N^2/9\) and \(E_N=3N^2\) exactly. Thus even a one-dimensional character can fail the finite slope test.

The [exact replay](check-finite-cyclic-energy.js) checks the finite integer energy on examples, including this growth and the small-order collisions of actual Laurent polynomials. The proof does not derive such bounds from a native real metric, nor substitute for recovering both markings on an actual condensed overlap.
