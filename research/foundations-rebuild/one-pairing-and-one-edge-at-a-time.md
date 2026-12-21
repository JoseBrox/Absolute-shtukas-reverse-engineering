# One pairing and one edge at a time

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2655c3df0fe747495804cdfdac1bd87fd277ca6e/research/foundations-rebuild/one-pairing-and-one-edge-at-a-time.md).*

**AP-007.12j.** We give a finite criterion for one integral comparison of the OR word marks on **any** family of pairings. A common rational chart is no longer assumed. Fix one reference pairing. Test each additional edge in isolation together with the reference pairing. A list of rank tests on a single low cut then resolves all remaining endpoint choices. The arithmetic obstruction of [AP-007.12g](the-local-and-global-ambiguity-of-paired-marks.md) survives exactly on those reference pairs that meet no additional edge.

The local chart tests can use just reduction modulo 4 and reductions modulo finitely many odd primes, with rational linear algebra. The full joint system need not be searched for a common integral basis. The resulting comparison fixes the positive word metric independently of the decoding chart.

## 1. Statement

Use $V=\mathbf Z[D]$ for $D=\mathbf F_2^d$, $d\ge2$, and write $W=V^{\otimes 2q}$ for $q\ge1$. Let $A$ be a perfect matching of the slots, with pairs $A_i$. Take an arbitrary set $E$ of additional edges, each joining two distinct reference pairs. On an integral free module $L$ of the same rank as $W$, suppose we have the full labelled family of [two-word OR marks](recovering-the-word-metric-from-the-marks.md#1-the-two-word-marks) for each edge of $A\cup E$, as primitive sublattices of the prescribed ranks. When a named edge is repeated in several pairings, require the same marks. All frame numbers have been converted to the indicated common binary labels.

**Local hypothesis.** The marks of $A$, and separately those of $A$ together with each one edge $e\in E$, have simultaneous model charts over every $\mathbf Z_p$. A chart is a single module isomorphism carrying every specified sublattice onto the model mark for its named edge. No agreement between these charts is required. Section 2 gives the finite test for this hypothesis.

Let $E_i$ be the set of additional edges incident with either end of $A_i$. Write $I=\{i:E_i=\varnothing\}$. Define
$$
     \mathcal C_I=\prod_{\substack{S\subseteq I\\ |S|\ge3}}
                               (\mathbf Z/2^{|S|})^\times/\{\pm1\}.
$$
For each nonempty $E_i$ choose a tree with vertex set $E_i$. Fix one nonzero binary functional $x$ and denote the corresponding low mark of an edge $e$ by $U_e$. For each tree edge $ef$ take the bit
$$
  b_{i;ef}=
    1_{\{\dim(U_{A_i}\cap U_e\cap U_f)>\frac12\dim W\}}
      \ \mathbin{\mathrm{xor}}\
    1_{\{e,f\text{ use the same end of }A_i\}} .                    \tag{1}
$$
The second indicator uses the prescribed edge names. Take dimensions over $\mathbf Q$, or reduce the marks at any single prime and then intersect.

**Theorem.** Under the local hypothesis the labelled integral isomorphism classes are in bijection with
$$
            \mathcal C_I\ \times\
              \prod_{i:E_i\ne\varnothing}
                        \mathbf F_2^{\,|E_i|-1}.                    \tag{2}
$$
The first entry is the class of the reference system, supported on $I$ in the coordinates of AP-007.12g (1). The other entries are exactly (1). Every choice occurs. A common integral model chart exists precisely for the neutral class and zero bits. When it exists it is unique up to sign and the flips of the untouched pairs.

In particular the first obstruction vanishes automatically if at most two pairs are untouched. For the family of all perfect matchings on $2q\ge4$ slots none is untouched. A common chart then gives one integral map at every depth and one word metric for the whole family. Any additional maps or arrow equations still have to be compared in that chart.

## 2. Finite tests for the local hypothesis

The following argument works for any standard graph of edge marks, even with isolated slots. For a graph $T$ form the integer matrix of carry equations
$$
 \Phi:\operatorname{Hom}(L,W)\longrightarrow
     \bigoplus_\alpha \operatorname{Hom}(L_\alpha,W/W_\alpha),
       \qquad f\longmapsto
          (L_\alpha\hookrightarrow L\xrightarrow f W\to W/W_\alpha)_\alpha ,
$$
one entry for each named mark. Write $\Phi_0$ for the standard system on both sides. Primitivity allows these equations to be reduced over any coefficient ring.

By [AP-007.12h §§1–2](overlapping-pairs-and-their-common-endomorphisms.md) the only nonunit nonzero invariant factors of $\Phi_0$ are 2. Indeed the free kernel generators extend to a basis of the ambient matrix module. Over a prime-power ring the only additional coefficients are killed by 2, on further independent basis vectors. Smith form now gives the assertion by testing each depth. Set $c_2=1$ and $c_p=0$ at odd primes.

Suppose
$$
              \dim_\mathbf Q\ker\Phi_\mathbf Q
                       \ge\dim_\mathbf Q\ker(\Phi_0)_\mathbf Q.       \tag{3}
$$
If the marks are simultaneously isomorphic modulo $p^{c_p+1}$, the reduced carry system is equivalent to the model carry system at that depth. Indeed the isomorphism transports the source module together with the inclusions of the source marks, while the target remains standard. The numbers of invariant factors of each valuation $\le c_p$ are thus the same, by Smith reduction. On the model they account for the entire rational rank. By (3) the other matrix has no room for any more nonzero factors, so equality holds in (3). In Smith coordinates a kernel element at this depth has all its constrained entries divisible by $p$. Set those entries to zero and lift the others to obtain an **integer** carry map with the same reduction modulo $p$. Starting from the chart, its determinant is a $p$-unit. Over $\mathbf Z_p$ this is an isomorphism on the ambient modules, and inclusion of the corresponding primitive marks of equal rank gives equality.

Conversely a local chart at any prime gives equality in (3) by passage to the fraction field, and a chart over $\mathbf Z_p$ gives the required reduction there. This yields a finite procedure for each system. Check (3) by rational elimination and test the chart modulo 4. Use the resulting integer carry map of odd determinant. Only the odd primes dividing this particular determinant need another check, each just modulo $p$. At every other prime the same map is already a chart. The procedure is finite, with no small running time asserted.

If one has isomorphisms modulo every odd prime and modulo 4, even (3) follows automatically. Away from the finite set of primes dividing nonzero Smith factors of the two integer matrices, reduced ranks are their rational ranks.

## 3. What adding one edge does to the integral class

First recall the needed fact about the local forms. For the standard reference system the rational endomorphism algebra is $\mathbf Q[G_A]$, where $G_A$ is generated by the $q$ independent flips. The integral endomorphism ring is the corresponding integral group ring. When $e$ joins $A_i$ to $A_j$, the component on their four slots becomes a path of length three. The corresponding rings now use only the remaining flips, by the connected case of AP-007.12h and the disjoint component formula. These same statements hold over $\mathbf Q_p$ and $\mathbf Z_p$.

Consequently the proof of [AP-007.12g §1](the-local-and-global-ambiguity-of-paired-marks.md#1-the-group-of-integral-forms) applies to $A\cup\{e\}$ with flip indices $J_e=\{1,\ldots,q\}\setminus\{i,j\}$. In detail, the local charts give a rational chart by solving linear equations and avoiding the zero determinant. In that chart a local change is a rational group-algebra unit. Its integral stabilizer is the unit group of the integral group ring. Valuations on the sign spaces can be cleared by rational scalars, leaving only a function with odd unit values on the dyadic character cube. The class of this function modulo integral group-ring units and arbitrary signs is $\mathcal C_{J_e}$. The extra path contributes multiplicity and no new flips.

Forgetting $e$ pulls the unit function back to the full character cube by dropping the two coordinates $i,j$ from its argument. In the multiplicative coordinates of AP-007.12g (3), this keeps the entries indexed by subsets of $J_e$ and sets the rest to 1. In particular this forgetful map of classes is injective. The reference class must therefore belong to the intersection of these subgroups for all $e$, which is precisely $\mathcal C_I$.

Represent that class by the corresponding standard lattice modified only on the untouched pairs, denoted by $W'$. Explicitly take the ordinary lattice at odd primes and change it at 2 by a unit-valued function on the character cube of the untouched flips. Intersect in the rational space and take all rational marks by lattice intersection. This gives a comparison model for all the edges at once, since the change on the untouched factors commutes with the other edge conditions. For the reference system fix an integral identification $L\to W'$. For each $e$ there is some integral identification for $A\cup\{e\}$ with the same $W'$ and its prescribed marks, by the injectivity just proved.

Any two such identifications on the reference system differ by an integral marked automorphism of $W'$. Its endomorphism ring is still $\mathbf Z[G_A]$, because the local changes commute with the entire rational reference algebra and thus leave its integral order unchanged. Its units are exactly $\pm G_A$. In fact they have eigenvalues in $\{\pm1\}$ at all characters. Orthogonality of characters implies that the sum of squares of the integer group coefficients equals one.

It follows that in the fixed chart for $A$ the actual marks at each extra edge are the standard ones on **some** choice of one endpoint of each of the two indicated pairs. No other ambiguity remains. These endpoint choices are uniquely read as edges in that chart. For example, different edges have different low coordinate cuts over $\mathbf Q$. Conversely arbitrary changes of these endpoint choices, independently for each additional edge, are realized by the corresponding submodules in $W'$, and each single new edge still has the required local charts since reference flips are allowed. The only remaining change of the fixed chart, apart from sign, is a simultaneous flip at any collection of reference pairs.

## 4. Reading the endpoint choices

A change of the endpoint assigned to $e$ at $A_i$ is one bit. A reference flip there changes all bits at $i$ together. Modulo that change, the differences on a tree on $E_i$ are independent complete coordinates.

To evaluate them, the calculation can be performed in standard word coordinates even over a residue field. Indeed the only modification in $W'$ is on untouched pairs, giving one local comparison for all the resulting endpoint choices. A uniform random word then reads the chosen nonzero functional independently with probability $1/2$ at each slot. The rank fraction of an intersection of the coordinate cuts equals the probability all edges in question see at least one 1.

Fix $i$ and use the actual assigned edges $e,f$. If they use the same end of $A_i$, a 1 at that end suffices. With a 0 there, require a 1 at the other end and at both outside endpoints, which may coincide. The rank fraction is $9/16$ for distinct outside endpoints and $5/8$ for coincident ones. If they use opposite ends, either both ends read 1, or exactly one does and the corresponding missing edge requires a 1 at its outside endpoint. The rank fraction is $1/4+2(1/4)(1/2)=1/2$, whether or not the two outside endpoints coincide. Thus the first indicator in (1) gives equality of the actual assigned ends. Comparing with the prescribed equality gives precisely the difference of the two change bits. This proves (2), including independence and realizability.

When all tests pass, applying the corresponding reference flips once straightens every edge. Only the untouched flips remain, since a flip at a touched pair changes the edge of at least one named extra family. With $\mathcal C_I$ neutral take $W'=W$. The resulting common chart transports all integer linear conditions generated by these marks, including actual sums, intersections, annihilators in a retained dual and witness projections with the same variables. Reduction of that chart is an isomorphism at every depth, including for equations with witnesses solved afresh there. This is a comparison on the labelled OR word modules. Transport of additional specified heads, real filtrations or independently prescribed comparison maps does not follow from the chart tests alone. Paper proof.
