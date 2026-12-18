# The weighted one-row parity calculation also permits all literal bit-mask cuts

On the binary score-level atlas, add any finite family of diagonal coordinate cuts to the [integer-weighted high parity edges](weighted-parity-one-row.md). A diagonal cut spans a specified set of bit words $e_S$; it is a collection of pins. In particular the upper cut of a common mask $D_A$ is the condition $|S\cap A|\ge k$ for a suitable integer $k$. Distinct pins or masks may carry different integer scalar coefficients. This is still a **one-row, finite binary-score** theorem, not an evaluation of arbitrary scalar arrays or Gaussian refinements.

For an unweighted graph $G$ and active coordinate pins, call a subset $J$ of its connected components *admissible* if no word consisting of one vertex from each component in $J$ belongs to any active pin. For a mask cut $(A,k)$ this is exactly the elementary bound
$$
                     |\{C\in J:C\cap A\ne\varnothing\}|<k;
$$
apply it for each active mask. Indeed the maximum number of occupied vertices in $A$ is attained by choosing a vertex there from each possible component. For arbitrary diagonal coordinate cuts use the definition directly. Let $c_*$ count all admissible subsets, and $b_*$ count the admissible subsets consisting only of bipartite components. Then the unweighted cokernel on the $2^r$ word basis is $\mathbb Z^{b_*}\oplus(\mathbb Z/2)^{c_*-b_*}$. This follows from the token-graph presentation: an additional generator $e_S$ kills its entire move component and nothing else. The only previously unpinned components were exactly the singly occupied subsets. Empty masks, thresholds beyond their range, and the empty component subset obey the same rule.

For integer weights and a prime $p$ let the active graph and active diagonal pins at digit $t$ be just those of coefficient valuation at most $t$. Write $b_*(t)$ for the preceding count with these data. Let $u_*(t)$ count the admissible subsets at time $t$ for which **none** of the chosen current components contains an odd cycle already present in the graph at time $t-1$ (take no old edges at zero). The image length at depth $a$, before the common multiplicity factor, is
$$
       \sum_{t=0}^{a-1}(2^r-b_*(t))\quad(p\ne2),\qquad
       \sum_{t=0}^{a-1}(2^r-u_*(t))\quad(p=2).
$$
In fact the unweighted cokernel hazard is still exhausted by one factor of two per surviving odd class, hence the digit identity (5) of the weighted parity note applies verbatim. A surviving current class has no representative in any current pin, so none of its older representatives can be pinned either. It receives an older odd generator exactly when a chosen physical component contains such an older odd cycle: place the one token there and the others arbitrarily in the other selected components. No extra class is identified with another. This proves the formula. Termwise the dyadic premium $u_*(t)-b_*(t)$ only removes terms from the unpinned-graph premium; hence the same sharp uniform upper bound applies, still attained when all masks are omitted.

The coordinate restrictions here are literal on all matching frames. The same proof handles negative weights and repetitions using ordinary valuation and the gcd rule, not by introducing signed physical events. This extends the comparisons for mixed finite cuts without presuming physical $S_{16}$-symmetry.

**Exact check.** The [mask parity checker](../../computations/check_parity_mask_smith.py) recomputes 1,800 prime-depth readings in 150 seeded weighted examples by integer Smith reduction (Python 3.12.16 and SymPy 1.14.0). These are tests of the displayed formula, not a proof for arbitrary masks beyond the argument above.
