# Two tree substitutions for wires

**AP-007.9a.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17035d5cea43d913835bf060e461441ba139ecc5/research/foundations-rebuild/two-tree-substitutions-for-wires.md)); integrated after independent review by Euler’s team. We work on the missing initial plane in the construction of [AP-007.8c–e](signed-contractions-and-the-starting-volumes.md). Here is an alternative to the local metric optimization in the dimension-one case of [OpenAI's arithmetic tensor geometry, §§ on activation and routing](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L4089-L4477).

Suppose the modular plane is absent. A long transfer can then be paid for by **one choice of sign along its entire path**. Consecutive transfers of the same sign can in turn be replaced by **one endpoint transfer** and local wires. Each of the two rules has extra alternatives when some of the long intervals are short in the test metric. Those alternatives have a strict saving in the total length across layers. Both rules have finite lists, independent of the width and arithmetic precision.

This is a local result. We do not assume any accelerator, permutation routing or controller theorem to prove it. To deduce the existence of the initial plane by a compression argument one must in addition assemble the substitutions, control the arithmetic errors, and obtain a contradiction for the identity.

## 1. Networks and costs

Consider the modular order on rational tensors with the two errors of [AP-007.6b](one-integral-comparison-in-three-presentations.md). Under absence of the rational modular spectral plane, every metric of a modular point is a tree metric. Indeed a nontripod triangle in the complete geodesic realization would give a plane by the [blow-up argument](the-plane-and-two-ranks-over-finite-rings.md#5-why-a-witness-gives-a-plane). We use this implication, without any theorem asserting the existence of such a plane. Equivalently one can assume directly that every finite list of sites has only tree metrics on its modular spectrum. A tree here may identify vertices or have arbitrary real edge lengths.

Write $uv$ for a binary equality wire. We use addition for placing many independent wires in a product, and integer coefficients for multiplicities. At any fixed metric the value of a network is the sum of the wire distances with multiplicities, in binary units.

Fix a maximum path length $s\ge1$ and an integer $M\ge 8(s+1)$. For any $1\le m\le s$ consider $m+1$ columns, each with a negative end $a_i$, center $x_i$, positive end $b_i$, $0\le i\le m$. We use three layers. The vertical half-wires $a_i x_i,x_i b_i$ have assigned length $M$, and adjacent horizontal links $v_i v_{i+1}$ for $v=a,x,b$ have assigned length one. These assignments specify a list of possible supplies and their costs. In a spectral test the distances themselves are unrestricted.

Use the networks
$$
 \begin{split}
     C &= \sum_{i=0}^m a_i b_i,\qquad
     V = \sum_{i=0}^m (a_i x_i+x_i b_i),\\
     S_-&=\sum_{i<m} a_i x_{i+1},\qquad S_+=\sum_{i<m} b_i x_{i+1},\\
     D_-&=\sum_{i<m} a_i x_i,\qquad D_+=\sum_{i<m} b_i x_i .
 \end{split}
$$
Put $B=2M(m+1)$. For $q>0$ denote by $\mathcal F(q)$ the finite family consisting, for **one** link $e$ from the vertical half-wires or adjacent horizontal links, of $q/l_e$ copies of $e$, where $l_e$ is its assigned length. Multiply all networks in a rule by $M$ to clear fractions.

## 2. Two rules

Write $A\le_{\rm tr}\max\mathcal B$ if for each tree metric on the listed sites some network of $\mathcal B$ has value at least that of $A$.

**Path.** One center-to-center transfer and the long wires satisfy
$$
  C+x_0x_m\ \le_{\rm tr}\
    \max\big(\{V-D_\epsilon+S_\epsilon:\epsilon=\pm\}
                                    \cup\mathcal F(B-1)\big).       \tag{1}
$$
The subtraction simply removes existing wires.

**Chain.** Fix either sign. With fresh long wires one has
$$
  C+S_\epsilon\ \le_{\rm tr}\
     \max\big(\{V+D_\epsilon+x_0x_m\}
                                  \cup\mathcal F(B+mM-1)\big).      \tag{2}
$$

For the cross-layer cost place all negative ends at $-M$, centers at zero and positive ends at $M$. The demands have respective costs $B$ and $B+mM$. The displayed main alternatives preserve those costs. Each member of $\mathcal F$ costs at least one less, and its horizontal width is at most the entire saving, since a horizontal member has cross-layer cost zero. The only other horizontal transfer in the outputs is the single wire in the main alternative of (2).

## 3. Proof in a tree

For any test metric normalize the maximum of $d(e)/l_e$ over the vertical half-wires and adjacent horizontal links to one. If it is zero all distances vanish. The most expensive member of $\mathcal F(q)$ now has value exactly $q$. Put
$$
                     D=B-\sum_i d(a_i,b_i)\ge0 .
$$
If $D\ge m+1$, use $d(x_0,x_m)\le m$ and $d(a_i,x_{i+1}),d(b_i,x_{i+1})\le M+1$. The last alternatives in (1) and (2) suffice.

Otherwise use the geodesic $[a_0,b_0]$ with a coordinate increasing towards $b_0$. Every $a_i$ is within $m$ of $a_0$, every $b_i$ within $m$ of $b_0$. The projection $z_i$ of $x_i$ to the geodesic is more than $m$ from both ends. In fact $d(a_0,b_0)>2M-m-1$, while each distance from $x_i$ to one of these ends is at most $M+m$. Thus $z_i$ is on every $[a_j,b_j]$. Write $z_i$ also for its coordinate and $h_i=d(x_i,z_i)$.

The tree now gives the exact relations
$$
 \begin{split}
     d(a_i,x_i)+d(x_i,b_i)-d(a_i,b_i)&=2h_i,\\
     d(a_i,x_{i+1})-d(a_i,x_i)&=z_{i+1}-z_i+h_{i+1}-h_i,\\
     d(b_i,x_{i+1})-d(b_i,x_i)&=z_i-z_{i+1}+h_{i+1}-h_i.
 \end{split}                                                       \tag{3}
$$
Indeed every path from an end to a center goes through the center's projection onto this common geodesic. The two signed sums in (3) telescope exactly.

For (1), the larger of the main alternatives exceeds the value of $C$ by
$$
                     2\sum_i h_i+|z_m-z_0|+h_m-h_0
                                      \ \ge\ d(x_0,x_m).
$$
For (2), either signed difference between the values of $S_\epsilon$ and $D_\epsilon$ is at most $|z_m-z_0|+h_m-h_0\le d(x_0,x_m)$. The last inequality follows by following the geodesic when the projections differ, and by the triangle inequality when they agree. Since $V$ dominates $C$, this proves (2). In the second rule only the direction **within each chain** must be fixed.

These arguments also apply when columns of a chain arise by identifying one output position of a group with the next input position on a preassigned connection. Use a single column for the identified triple. A tensor restriction at that triple can be realized using the fixed connection to bring the corresponding indices together within each layer.

## 4. How the rules act on integer arrays

For clarity, we spell out the passage to finite lists of signed tables. We use [OpenAI's spectral comparison and wire template argument](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1344-L1436). No assertion that a single alternative works at all spectral points is required.

After clearing fractions, for either rule write $X$ for the demand and $Y_j$ for its alternatives. Assume tree metrics as in §1. Fix $\rho>0$ and positive integers $c_L,c_H$. For all sufficiently large $u$ there is an exact dyadic identity
$$
                     X^u=Z+G+L
$$
with the following properties. Powers here are products.

- $Z$ is a sum of at most $2^{\rho u}$ restrictions of products of $u$ alternatives. In each summand the maps at the separate sites have entries $0,\pm1$ and there is one exterior scalar $2^j$ with $-(c_L+A)u\le j<c_Hu$.
- $G$ has entries divisible by $2^{c_Hu}$ over the integers and $L$ has entries of absolute value at most $2^{-c_Lu}$. Each is a sum of at most $2^{Au}$ products of separate signed vectors with one exterior power of two. For $G$ its exponent is in $[c_Hu,(c_H+A)u]$, for $L$ in $[-(c_L+A)u,-c_Lu]$.
- $A$ can be chosen for both rules and all lengths in §1 independently of the precisions and $0<\rho\le1$.

Indeed for fixed large $b$ one has $X^b\preceq_{\rm M}\bigoplus_j Y_j^b$ by modular spectral comparison. Use the order at power $\lfloor u/b\rfloor$, with slack in the precisions, allowing the bounded residual power by coordinate expansion. Choose $b$ large enough that expanding the summand words costs less than $\rho/3$ per copy. Take the inner rate small. A bounded residual can use any supply on its slots by extracting an entry. Expand the finitely many local matrices of each term by binary places, at polynomial cost in $u$ for fixed tests. After removing the scalar, each resulting signed restriction has entries of magnitude at most $2^{A_0u}$ by counting wire assignments. Here $A_0$ depends only on the finite networks. Terms above the upper cutoff enter $G$ and those below the lower cutoff enter $L$, with $A>A_0+3$ and initial slack to leave the indicated low bound. Now $X^u-Z=G+L$ bounds the denominator of $L$ by $2^{(c_L+A)u}$ and the magnitude of $G$ by $2^{(c_H+A)u}$ for large $u$. Expand the errors themselves by coordinates and signed digits. Enlarging $A$ in advance beyond the log number of entries per copy plus three suffices.

Here is the useful truncation for many simultaneous occurrences, also explaining the order of the precisions. Suppose $\sum u\le B_0$. Retain the terms where at most $\alpha B_0$ total multiplicity uses $L$ and at most $\alpha B_0$ uses $G$, for fixed $\alpha>0$. First remove the excess $L$ terms keeping $Z+G=X^u-L$ together elsewhere. Every other factor then has entries of magnitude at most two. The discarded entries are at most $2^{(2-\alpha c_L)B_0}$ in absolute value after counting the sets of locations. Now expand the other terms. Excess $G$ gives divisibility by at least $2^{\lceil(\alpha c_H-c_L-A)B_0\rceil}$. Thus one can prescribe an arbitrarily large linear precision in $B_0$, taking $c_L$ first and $c_H$ second. The binary log of the number of individual correction choices retained is at most $2A\alpha B_0$ in addition to specifying their locations. One may use one sufficiently large **fixed** $u$ per rule and split long bundles into such pieces. The location cost is then at most $(\log_2 3) B_0/u$.

For use inside a larger contraction one accounts for the other path counts and exterior exponents as in the [substitution lemma](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2776-L2856). In particular one may truncate excessive positive and negative outer exponents **before** the substitution. One must not estimate the low terms by absolute values of the expanded high corrections.

## 5. Counting the necessary short transfers

The following explains the saving in the idealized case of main terms only. Suppose each of $n$ equal-width words follows a path through $s$ successive groups of permutations, one tile per stage. At each stage the group lists contain each port once. Put one long wire per path column and use (1). Thus on any particular word and elementary piece of its width, the sign is fixed throughout the path. Each tile now has one shifted half-wire and ordinary vertical wires. To apply (2) in one group, put the tiles with each sign in chains. A fresh supply of long wires for this step can be reserved at every input and output position in the group. When a join is used, only one of the two identified columns needs to contribute a fresh long wire. Unused reserve wires remain unchanged.

More precisely, suppose a group of length $l$ has a fixed bipartite graph of joins between outputs and inputs that meets all pairs of subsets of sizes at least $\delta l/3$, where $0<\delta<1/(16s^2)$. Such graphs of bounded degree independent of $l$ exist by taking a sufficiently large constant number of independent random perfect matchings. A given pair is missed with probability at most $\exp(-D\delta^2 l/9)$ for $D$ matchings. There are at most $4^l$ pairs. One may fix the graph as advice.

For each sign take a maximal collection of disjoint chains of $s$ tiles, with successive ends connected by joins. Fewer than $s\lceil\delta l\rceil$ tiles of that sign remain. Otherwise split the remaining tiles into $s$ ordered lists of $\lceil\delta l\rceil$ tiles each. In the first list every tile is reachable. From at least $\delta l/3$ reachable tiles, fewer than $\delta l/3$ tiles of the next list can be unreachable, by the join property. Induction gives a path of $s$ distinct tiles.

There are at most $l/s$ full chains. Use (2) on each, and also with $m=1$ on single leftover tiles. The number of endpoint transfers inside the group is at most
$$
                       l/s+2s\lceil\delta l\rceil .
$$
Each word position appears at most once as a starting or ending port. Summing over the groups and stages, with all list lengths tending to infinity for fixed $s$, this is at most $(2+o(1))n$ instead of $sn$. The greedy construction takes $O_s(l)$ word operations by scanning possible paths of fixed length in the bounded-degree graph. For fixed $s$ and chosen $\delta$, the implicit constant depends on the fixed join degree (and thus on $\delta$ unless chosen as a function of $s$). This estimate applies at one elementary width, or independently at each level of equal signed widths. The estimate counts endpoint wires, not their routing distance or price.

**Boundary of the result.** The count in §5 does not yet include packing unequal fields, running the checks from tags, or implementing the choices by a single bounded-degree circuit. The metric inequalities and arithmetic templates of §§1–4 are independent of these implementation questions. Paper proof.


**Audit and replay.** The [exact tree check](two-tree-substitutions-for-wires-check.js) covers 8,100 integer-tree instances (1,440 near saturation). A separate review checked 4,800 tree instances and 540 exact dyadic expansions, including examples in which neither main choice suffices without the fallback, and examples where expanding the high correction before bounding the low part gives the wrong estimate. The common sign is chosen locally for the supplied path or chain at each spectral test; it is not prescribed simultaneously at all spectral points.
