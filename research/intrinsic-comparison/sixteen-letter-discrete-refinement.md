# Discrete quotient flags from primitive triangle diagrams

This is a conditional refinement for the original balanced zero-cut problem. Suppose a common integral model supplies the required product multiplicities for one triangle with two independent spectators and for two complementary triangles. Suppose that on each such list the marked diagrams realize these multiplicities as primitive decompositions, not just as separate ranks. Then both named discrete quotients can be given their required product laws on every fixed rational grid. The [balanced product construction](sixteen-letter-balanced-product.md) now supplies this hypothesis for the stated zero-cut lists. It does not derive the refined flags as convolutions of full continuously distributed signed bit scores.

## Five intrinsic steps

Write $A,B,C$ for the three positive cuts on a triangle in the common lattice $L$. The primitive diagrams consist of scalar summands, on which a prescribed subset of the cuts is full, and planes, on which the three cuts are three lines with each pair an integral basis. Use the filtration
\[
 L\ \supset\
 A+B+C\ \supset\
 \sum_{\mathrm{cyc}} A\cap(B+C)\ \supset\
 (A\cap B)+(B\cap C)+(C\cap A)\ \supset\
 A\cap B\cap C .
\]
In any such primitive decomposition, these five terms retain respectively: all types; all except empty; planes, doubles and full; doubles and full; and only full. To check the middle step, it contains all three lines on a plane, is full on a double or full scalar, and vanishes on an empty or singleton scalar. Thus this step and the other four are independent of the chosen decomposition. They are primitive and commute with base change for the stated diagrams, because they select whole summands in a primitive basis. They also commute with transport of the named cuts. In particular, when a compatible list splits as a product, the filtration of one triangle acts on its factor and is unrestricted on the other factor.

## Assign the prescribed quantiles compatibly

Use the [native type densities](sixteen-letter-exterior-balanced-model.md#both-spectators-and-the-refined-discrete-quotient) as functions of the discrete-quotient quantile $v$. Condition on each of the five types: empty, singleton, plane, double, full. Divide each density by its total mass, multiplying the plane density by two when discussing rank, to get its conditional distribution. These five distributions are in stochastic order from empty to full. Indeed the empty and singleton cumulative distributions differ by $6v-15v^2\ge0$ for $0\le v\le1/3$, and the empty cumulative is one thereafter. The singleton cumulative is at least $2/3$ for $v\ge1/3$, while the plane cumulative is at most $1/2$ up to $v=1/2$ and singleton is already one thereafter. Before $1/3$ the plane cumulative is zero. Reflection $v\mapsto1-v$ proves the other two comparisons.

For each physical triangle take one replica parameter, uniform on $[0,1]$, and use that same parameter in the inverse cumulative distribution of each type. Because the assigned quantiles are ordered by type for every parameter, every upper cut of the assigned discrete-quotient flag is one of the five intrinsic terms, or zero. This uses the named triangle, not a decomposition-dependent choice of complementary cuts. On a rational grid all probabilities of the required parameter intervals are rational. Realize them by repetitions of free lattices, with a common product of replica indices over all physical triangles. Further rational refinement only subdivides these index intervals and preserves earlier steps under common padding. Actual physical linear relabelings permute the triangles and their index coordinates, so the maps still carry the marked flags and compose.

Under a genuine primitive product decomposition for a tested list, the intrinsic flag cuts and the other marks split on the same factors. Conditional on the original types, the two distinct triangle parameters are independent, and they are independent of the spectator cells. If the zero-cut multiplicities match the native product, the refined multiplicities therefore also match it at the selected grid levels, using the same integral maps. This is a fixed-grid refinement inside the triangle diagrams; it does not give the full signed comparison, other non-bit observations, or the real and arithmetic bounds of the sixteen-letter foundation.
 
The primitive-plane assumption cannot be reduced to individual primitivity of its lines. For example, $\mathbf Z e_1$, $\mathbf Z e_2$, and $\mathbf Z(e_1+2e_2)$ each define a primitive line but two of them do not give a basis. For this triple the middle cyclic-sum step is $\mathbf Z e_1+2\mathbf Z e_2$, which is not saturated. Thus equality of rational type ranks alone does not give the claimed integral refinement.

Integral tensor factors do not imply that every subsequently formed mixed subspace is saturated. Already in the tensor product of two three-line planes, choose basis $a,b,c,d$ so the marked product lines include $a+b+c+d$, $a+b$ and $a+c$. Then
\[
  \bigl(\langle a+b+c+d\rangle+\langle a,d\rangle\bigr)\cap\langle b,c\rangle=\langle b+c\rangle,\qquad
  \bigl(\langle a+b\rangle+\langle a+c\rangle\bigr)\cap\langle b,c\rangle=\langle b-c\rangle.
\]
The sum of these two lines has index two in $\langle b,c\rangle$ and drops rank modulo two. The intrinsic steps and their product decompositions above do not remove such index effects from arbitrary further expressions. Any broader arithmetic comparison must account for them.
