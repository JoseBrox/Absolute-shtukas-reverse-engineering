# Extending the marked line through 2 by varying the cubic multiplication

The [prime-two obstruction](cubic-prime-two.md) rules out extending the fixed cubic torsor as a torsor over the original base. The degree-one line itself survives, and so does its Laurent family of frames. There is also an integral algebra-level realization of that Laurent family **if the target multiplication is allowed to vary**. It is not a family of fixed-endpoint automorphisms of the original order.

## The line and the family of algebras

Over \(A=\mathbb Z[\zeta_3]\) take \(L=Aa\) from the labelled cubic coefficient model. Its inclusion into the maximal order is primitive at every finite place: at places over \(2\) it is a basis summand by the Eisenstein power basis over the unramified quadratic base; elsewhere \(a^3=2\) makes \(a\) a unit, so its coordinates in a local free basis cannot all belong to the maximal ideal. In particular its frame torsor extends over \(2\), and on \(A[1/2]\) it agrees with the frame torsor obtained by [inducing the fixed Kummer torsor](induced-torus.md). Neither of these statements extends the original cubic torsor across \(2\).

An invertible module \(L\) with a map \(\eta:L^{\otimes3}\to A\) has a cubic graded algebra
\[
 A\oplus L\oplus L^{\otimes2},
\]
with multiplication given by tensor product and contraction by \(\eta\) when the degrees reach three. In a local frame this is \(A[z]/(z^3-u)\) for \(u=\eta(z^3)\); the multiplication is associative since these local constructions glue. The actual cubic power subalgebra uses \(u=2\). This graded description is not a claim that the power subalgebra is the maximal order at the other ramified place.

Given a unit \(q\), use the same summands but replace \(\eta\) by \(q^3\eta\) in the source. There is an integral map to the original algebra, equal in degree \(j\) to \(q^j\) for \(j=0,1,2\). In coordinates:
\[
 A[q,q^{-1}][z]/(z^3-2q^3)
 \ \xrightarrow{\ \sim\ }\
 A[q,q^{-1}][a]/(a^3-2),\qquad z\longmapsto q a.
\]
It is an isomorphism by the free basis and its unit diagonal. This is the unique graded isomorphism with that degree-one map, and multiplication of scalars gives its composition law. Conversely, if the degree-one map is \(q\), preserving multiplication forces the two maps from \(L^{\otimes3}\) to be related by \(q^3\). On fixed endpoints this specializes precisely to \(2(q^3-1)=0\), recovering the earlier obstruction. For example, on a flat extension at \(2\) it forces \(q^3=1\); on the residue ring it imposes no condition.

## What this comparison preserves

The degree-one transport reads the literal \(q\) on the shared graded module, and the trace and norm construction gives both Witt markings on that Laurent family. At \(q^3=1\) the endpoints coincide and the original ordered cubic maps are recovered. At \(2\) the entire Laurent parameter still acts on the frame line and the varying-endpoint cubic model remains finite free, but neither statement manufactures the fixed-endpoint torsor. In the literal \(q=\zeta_3\) fiber, the Witt algebra at index three splits even though both coefficient orders have nonreduced special fiber.

Thus the exact repair to the cubic Laurent model is to retain the multiplication map as part of the endpoints, not silently regard every frame change as an automorphism of the fixed order. The repair supplies actual graded algebra maps through the ramified prime in this explicit coefficient model; identification of their geometry with the independently proposed condensed overlap is still required.

The [exact replay](check-varying-cubic-multiplication.js) checks the maps on products, including cases where the fixed-endpoint specialization would fail.
