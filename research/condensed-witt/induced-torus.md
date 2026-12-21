# A Laurent parameter from extension of a fixed torsor

The [finite Kummer comparison](kummer-towers.md) distinguishes restriction of one line from the maps in a further-root tower. The restriction system of a fixed Kummer torsor has a direct algebraic extension. It produces a Laurent parameter scheme and both markings on the extended **coefficient model** without recovering an algebraic ring from an inverse limit.

## Constructing the algebraic family

Let \(P\) be a \(\mu_{N_0}\)-torsor over a base \(A\), with its character of weight one. Extend its structure group by the fixed inclusion \(\mu_{N_0}\hookrightarrow\mathbb G_m\). Denote the induced torsor by \(P_\infty\). Equivalently, if \(L\) is the invertible module of degree-one functions on \(P\), its coordinate algebra is
\[
 C_\infty=\bigoplus_{j\in\mathbb Z} L^{\otimes j},
\]
with negative tensor powers interpreted using the dual and with the usual tensor multiplication. To see this identification, trivialize the original torsor by a faithfully flat extension. The induced space then has one invertible coordinate, and changes of trivialization multiply it by the same original weight-one character. This also shows that the construction and its grading commute with base change. The fixed torsor gives a trivialization of \(L^{\otimes N_0}\) from multiplication in its coordinate ring.

For a Kummer presentation \(P:\ x^{N_0}=u\), a coordinate \(y\) on the induced torsor restricts to \(x\) and gives \(C_\infty=A[y,y^{-1}]\). The description by \(L\) does not require choosing this frame. For \(N_0\mid M\) the finite induced torsor is the subscheme \(y^M=u^{M/N_0}\) in this chart; intrinsically it is cut out by the induced trivialization of \(L^{\otimes M}\). These are exactly the [finite restrictions](kummer-towers.md), with coordinate \(y\), not \(y^{M/N_0}\), on the surviving line.

## Recovering the parameter and the two markings

The torsor identity gives an isomorphism
\[
 P_\infty\times_A\mathbb G_m\ \xrightarrow{\ \sim\ }\ P_\infty\times_A P_\infty
\]
by sending the point and group element to the ordered two points. It is an isomorphism after a faithfully flat trivialization and hence before it. The group coordinate \(q\) is consequently the intrinsic ordered relative translation on this algebraic model. Equivalently, the ratio of two ordered equivariant deck maps acts on the degree-one line by \(q\). The weight-one character identifies the relative translation scheme with \(\operatorname{Spec} A[q,q^{-1}]\) and fixes its orientation. Its power maps \(q\mapsto q^m\) are induced by tensor powers of that same marked line. This argument constructs the algebraic parameter scheme; it does not deduce algebraicity of an arbitrary compatible cyclic family.

On the symmetric power of the sum of the relative line and the identity line, take the trace dilation and determinant norm. The [projective and finite algebra comparisons](trace-norm-overlap.md) give both literal maps on the series lattice over this actual Laurent ring. Taking the characteristic polynomial of the same endomorphism gives the finite presenting algebra, with its multiplicities retained. For the cubic model over \(\mathbb Z[\zeta_3,1/2]\) this algebraic family restricts to the [original ordered Galois pair](cubic-coefficient-line.md). At index three and the original parameter \(q=\zeta_3\), the algebra splits into three field factors at the chosen place above \(7\) and has a triple root at the place above \(3\).

Restriction to all finite induced deck groups detects Laurent identities over any \(A\): the exponents of each finite Laurent support are distinct modulo a sufficiently large \(M\) divisible by \(N_0\), so a nonzero coefficient cannot be hidden. This proves detection and compatibility of maps already constructed in the algebraic family. It does not identify this Laurent ring with the full inverse limit; the [profinite character counterexample](cyclic-descent.md) still applies.

The [exact replay](check-induced-torus.js) verifies the character restrictions and the finite-support separation over sample coefficient rings. To use this as a native bridge, one needs the fixed torsor on the proposed condensed overlap **and** a justification that its induction, character line and determinant comparison occur there compatibly with the native tensors and markings. The coefficient model supplies a concrete object and comparison to seek; it is not that identification.

The [prime-two obstruction](cubic-prime-two.md) explains why the original cubic torsor cannot be used there, and separates the surviving line from maps of the coefficient algebra.
