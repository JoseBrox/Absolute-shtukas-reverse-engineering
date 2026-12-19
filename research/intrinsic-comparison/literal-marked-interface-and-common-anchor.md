# A single ordinary word repairs the literal two-site observation interface

**Scope.** This is an integral statement about the literal four-bit alphabet, the four one-minus lanes, and two separately tagged all-plus lanes. The tags remain distinguishable in every port, including the empty port. Port restriction means restriction of the source followed by deletion of empty rows. The result does not identify a literal word map with a placed ray or metric projection. All conclusions about equality modules hold over any commutative coefficient ring.

## 1. The defect is the number of forgotten components minus one

Write \(z_i\) for the ordinary word with its only minus at site \(i\), \(1\le i\le4\). Let \(S\subseteq\{1,2,3,4\}\) be the retained ordinary support. Both tag coordinates may be kept; keeping or deleting a tag does not affect the defect. For a bit-observation port \(J\subseteq\{1,2,3,4\}\), literal pullbacks are functions constant on each observation fiber. The ordinary fibers are the observed singletons \(z_i\) for \(i\in S\cap J\) and, when nonempty, the forgotten fiber \(F_J=S\setminus J\); each tag contributes a separate free coordinate.

For a nonempty family \(\mathcal J\) of ports, the intersection of their pullbacks imposes equality along every hyperedge \(F_J\). Put \(U=\bigcup_{J\in\mathcal J}F_J\) and let \(c\) be the number of connected components on \(U\), not counting observed sites outside \(U\). The intersection has one free value on each component of \(U\). The direct common port \(K=\bigcap_{J\in\mathcal J}J\) has the single forgotten fiber \(U=S\setminus K\). It therefore gives the diagonal common mode on those component values. Its quotient in the intersection is free of rank \(c-1\) if \(U\ne\varnothing\), and zero if \(U=\varnothing\). Subtracting the value of one fixed component from the others exhibits the split quotient without dividing by any cardinality.

For the six **two-site** ports, take all 16 retained supports and all 63 nonempty port families. Exactly **175 of the 1,008** comparisons have a defect: **171** of rank one and **four** of rank two.

| Size of \(S\) | Rank-one defects | Rank-two defects | Reason |
|---|---:|---:|---|
| 0 or 1 | 0 | 0 | At most one forgotten component. |
| 2 | 108 | 0 | For each of six supports, two ports give each forgotten singleton, one gives the whole support, and one gives the empty fiber. Choose a nonempty set of each singleton type, avoid the whole-support row, and optionally include the empty row: \(6(2^2-1)^2\cdot2\). |
| 3 | 60 | 4 | Per support, three ports give the three singleton fibers and three give the three pairs. No pair and exactly two singletons gives three rank-one cases; one pair and the isolated third singleton gives \(3\cdot4=12\). All three singletons alone give the single rank-two case. Two selected pair edges connect all three sites. |
| 4 | 3 | 0 | The forgotten fibers are the edges of the complete graph on four sites. A defect requires precisely two disjoint edges, one of the three complementary matchings. |

## 2. A unique single ordinary repair, with composable retractions

Adjoin the ordinary **untagged** all-plus word \(u\) and retain it in the support. Now every forgotten fiber is \(F_J\cup\{u\}\). These fibers share \(u\), so their equality constraints impose the one common fiber \(U\cup\{u\}\). The intersection and direct common-port pullback agree for every port family, not just for pairs. An explicit representative map \(r_J\) fixes \(u\), the two tags and all \(z_i\) with \(i\in J\), and sends the other \(z_i\) to \(u\). It has exactly the literal observation fibers. An ordinary \(z_i\) survives both retractions exactly when both ports observe \(i\); consequently \(r_Jr_K=r_{J\cap K}\). The same statement holds on every retained support containing \(u\); deleting \(u\) restores the unanchored problem.

The repair is unique among the 12 omitted **ordinary words** if a single word must repair all three complementary matchings. For a partition of the sites into observed halves \(A,B\), the original ordinary equality graph of the two ports has components \(A,B\). For an added word with minus set \(T\), its shadow at port \(A\) attaches it to component \(B\) if \(T\cap A=\varnothing\), to component \(A\) if \(T\cap A\) is a singleton, and to no old word if \(T\cap A=A\). The rule for port \(B\) is symmetric. So the all-plus word connects both components in all three matchings; each of the six two-minus words repairs exactly the two matchings crossed by its minus pair; and the four three-minus words and the one four-minus word repair none. The two tagged targets do not share the ordinary observation fibers and do not supply this repair.

## 3. Dyadic symmetry and the boundary of the literal claim

For a complementary pair of ports on the four ordinary lanes, the true common mode inside the two component coefficients is \(\operatorname{diag} R\subset R^2\). The quotient \(R^2/\operatorname{diag}R\) is free of rank one via the difference map \((a,b)\mapsto a-b\). Exchanging the two components acts by sign on this quotient. An equivariant section must send its primitive generator \(1\) to \((a,-a)\) and must satisfy \(2a=1\). This section exists exactly when 2 is invertible. The obstruction is to an **exchange-equivariant section**, not to an integral section or to torsion-freeness: \(1\mapsto(1,0)\) is always an ordinary section.

Two other distinctions matter.

- **Dropping rows versus zero extension.** Take retained \(z_1,z_3\) and port \(J=\{1,2\}\). Drop-row restriction allows independent values at both retained words. An assignment extended by zero to the full support and then required to remain in the old pullback must instead vanish at \(z_3\), because \(z_3,z_4\) share a full old fiber. Only drop-row restriction is used above.
- **Words versus placed operators.** Literal retractions compose, but even ordinary Euclidean fiber averaging does not. On \((z_1,z_2,u)\) the two singleton-port averages satisfy \(P_{\{1\}}P_{\{2\}}e_{z_1}=(1/2,1/4,1/4)\), while \(P_\varnothing e_{z_1}=(1/3,1/3,1/3)\). Thus metric or separately placed ray operators need an additional comparison; the literal construction does not transfer their composition law.

**Reproduction.** Run the companion check_literal_marked_interface.py with standard Python. It independently constructs the literal fiber relations for all 1,008 two-site cases, all support/family cases for unrestricted ports with and without the anchor, the 12-by-3 matching table, and every two-port word composition. It checks the splitting distinction over \(\mathbf Z/q\) for \(2\le q\le20\) and performs the metric example with exact fractions.
