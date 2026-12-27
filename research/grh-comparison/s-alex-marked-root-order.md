# CP-S-Alex.1 — The marked root order and its derived finite-depth cost

**Credit and scope.** Alex ([ascendnoosphere](https://github.com/ascendnoosphere)) supplied the preliminary reconstruction and truncation results; this is the independently audited order calculation and simultaneous second-root extension from [Support's PR #27, exact revision cddcb9bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cddcb9bc282d7e141296f5f846d0efb9b2abfa6f/checkpoints/CP-S-Alex-partial-results.md), §1. The underlying private note is not redistributed. The distinct [ordinary comparison on the original Kummer row](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8a5fb8610f0f665df8ef5489a705a2e05a1e8b9d/research/grh-comparison/109-ordinary-conductor-and-thick-exceptional-kummer.md) concerns cohomology and must not be identified with the coefficient-order quotient proved here.

## The exact coefficient order

Let \(B\) be a commutative ring, \(r\in B\) a nonzerodivisor, \(a\in B^\times\), and \(v,M\ge1\) integers. Put \(D=B[V]/(V^M-a)\). The map \(B[Z]/(Z^M-r^{vM}a)\to D\), \(Z\mapsto r^vV\), is injective by its diagonal matrix in the two free monomial bases; denote its image by \(C\). For marked elements \(b_iV^{q_i}\) with \(b_i\in B^\times\) and \(q_i\in\mathbb Z\), set \(g=\gcd(M,q_1,\dots,q_s)\), with \(g=M\) when there are no marks. The smallest intermediate \(B\)-algebra containing \(C\) and all marks is

\[
 C_g=C[V^g]=\bigoplus_{j=0}^{M-1}r^{v(j\bmod g)}B\,V^j.
\]

Each marked element is invertible within the generated algebra, since its \(M\)-th power is a scalar unit. Bézout's identity for \(M,q_i\) produces \(V^g\), and conversely each mark is a scalar times a power of \(V^g\). The displayed module is closed under multiplication by subadditivity of the least residues modulo \(g\); wrapping exponents modulo \(M\) introduces only the unit \(a\). Each displayed generator is a product of a power of \(Z\) and a power of \(V^g\).

In particular

\[
 D/C_g\simeq\bigoplus_{i=1}^{g-1}(B/(r^{vi}))^{M/g},
 \qquad
 (C_g:D)=r^{v(g-1)}D.
\]

For each coefficient of a conductor element, multiplying by an appropriate \(V\)-power moves it to residue \(g-1\), without mixing coefficients or changing it except by a scalar unit. This proves necessity of \(r^{v(g-1)}\)-divisibility and also sufficiency. The basis-change determinant has \(r\)-exponent \(vM(g-1)/2\); the trace discriminant scales by its square. The trace identity can be checked after inverting \(r\) and then descended using injectivity. Nondegeneracy of a generic trace is not asserted without separability.

For any monic \(P(W)\in C_g[W]\) of degree \(h\ge1\), let \(C'=C_g[W]/(P)\) and \(D'=D[W]/(P)\). In the \(W\)-basis,
\[
 D'/C'\simeq(D/C_g)^{\oplus h},\qquad (C':D')=r^{v(g-1)}D'.
\]
Multiplication by constants from \(D\) proves the necessary conductor condition coefficientwise; this condition is sufficient for multiplication by the full \(D'\), as the conductor is an ideal of \(D\) and reduction of \(W^h\) uses the coefficients of \(P\). Thus the actual second-root choice \(W^M=1-Z\) gives \(M\) copies of the quotient. Inverting \(1-Z\) does not change it: a power of \(r\) annihilates this quotient, so \(Z^M=r^{vM}a\) acts nilpotently and \(1-Z\) already acts invertibly.

## Derived cost at precision \(p^N\)

For this paragraph let \(B\) be a DVR containing \(r\) with \(r^M=p\), where \(p\) is the relevant rational prime. Measure length in the valuation with \(\operatorname{ord}(p)=1\). In the derived tensor of \(D/C_g\) with \(B/(p^N)\), the only potentially nonzero degrees are \(H^{-1}\) and \(H^0\), each of length
\[
 \frac M g\sum_{i=1}^{g-1}\min(N,vi/M).
\]
Indeed each cyclic summand has the ordinary two-term free resolution by multiplication by \(r^{vi}\); on \(B/(p^N)\) its kernel and cokernel have equal length. For \(D'/C'\) multiply by \(h\). For the raw inclusion \(g=M\), let \(c=v/M\) and \(s=\min(M-1,\lceil N/c\rceil-1)\). Splitting the sum at \(s\) gives the exact one-root length
\[
 N(M-1-s)+\tfrac c2s(s+1).
\]
This is a coefficient-order calculation, not a reconstruction of actual supported syntomic maps, their marked homotopies, or a full cohomological index. Vanishing alternating length does not imply either group vanishes.

The [bounded exact replay](../../computations/support/s-alex-root-order-check.js) tests signed marks by min-plus reconstruction, exact truncated sums, and a finite second-root reduction. These are arithmetic controls, not Lean or general supported descent tests.
