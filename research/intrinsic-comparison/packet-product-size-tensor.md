# External tensor and Tor for CP121-C packet quotients

**Proved and independently reviewed at the stated packet scope (BOL-GAP-003).** Use the actual abelian-group sequence construction of [CP121-C §2](completion-boundary.md), with one common nonprincipal ultrafilter. CP121-C leaves tensor unasserted. The statement below keeps both supplied packet sizes and uses their product in the output; it is not an internal tensor on a fixed-size category.

## 1. Stage dimensions and denominators

For a sequence of positive sizes b, let B_b be the CP121-C category of sequences X of finitely generated abelian groups with O(b_n) generators. Write N_b for the Serre subcategory of all X with e_p(X)=0 at every fixed prime, and T_b for the subcategory with normalized rational rank r(X)=0. Thus the arithmetic quotient is A_b=B_b/N_b and the generic quotient is B_b/T_b.

For a finite stage group X let r be its free rank and t_p the number of cyclic p-primary summands (counted with multiplicity). Write g_p=r+t_p. The identities, before any normalization, are:

```
g_p(X ⊗ Y) = g_p(X)g_p(Y),
g_p(Tor₁(X,Y)) = t_p(X)t_p(Y),
rank(X ⊗ Y) = rank(X)rank(Y),       rank Tor₁(X,Y) = 0.
```

The first is reduction modulo p followed by tensor over F_p. The second follows from the cyclic resolution: the same-prime pair of p-power cyclic groups gives Tor a cyclic group of the lesser exponent; different primes or a free factor give zero. The minimum number of integral generators is max_p g_p (combine the primary groups by the finite Chinese remainder theorem). Thus both functors land in B_bc, not merely in a category whose size may depend on the input. Ultralimits of bounded real products multiply for the common ultrafilter, so in these respective sizes
```
e_p(X ⊗ Y) = e_p(X)e_p(Y),
e_p(Tor₁(X,Y)) = (e_p(X)−r(X))(e_p(Y)−r(Y)).
```
Either functor is N-negligible if either argument is; tensor is T-negligible if either is and Tor is always T-negligible.

For a finite control, take b=2, c=3, X=Z²⊕Z/4⊕Z/9 and Y=Z⊕(Z/8)²⊕Z/3. The tensor has rank 2 and generator counts 9 at 2 and 6 at 3. The Tor term is (Z/4)²⊕Z/3, with counts 2 and 1. All normalized readings use the same output size 6.

For denominators use the localization description of the Serre quotient ([Stacks, Tag 02MS](https://stacks.math.columbia.edu/tag/02MS)); it is not enough just to send its zero objects to zero without checking the nonexact functor's denominators. Factor a denominator f as an epimorphism with kernel K then a monomorphism with cokernel C. In the first step, the kernel of tensor is a quotient of K⊗Y and the map is surjective. In the second step its kernel is a quotient of Tor₁(C,Y) and its cokernel is C⊗Y. For Tor in the epimorphism step, its kernel is an image of Tor₁(K,Y) and its cokernel embeds in K⊗Y. In the monomorphism step it is injective (Tor₂=0 over Z) and its cokernel embeds in Tor₁(C,Y). Each defect is negligible for the corresponding Serre ideal by the product formulas and the Serre property. Symmetry gives the same conclusion for the second variable. Thus tensor and Tor₁ are well-defined additive bifunctors A_b × A_c → A_bc. The analogous generic tensor is ordinary rational tensor with the product normalization; Tor goes to zero there.

The canonical associativity, symmetry and constant rank-one unit in size 1 descend from the stage tensor maps; all comparisons have target size bcd for a triple, and the coherence diagrams commute before localization. In the arithmetic quotient a short exact sequence lifts, up to isomorphism, from a representative subobject of its middle term and the actual quotient (the lifting used in CP121-C). The stage six-term Tor–tensor sequence therefore gives the corresponding quotient exact sequence. To see naturality without choosing compatible representatives in advance, express a quotient arrow between middle objects as an actual map from a subobject of the source of negligible quotient to a target quotient by a negligible subobject, as in the Serre localization. Restrict the source exact sequence by intersecting with this smaller middle object; push the target exact sequence to its quotient middle object. The image of the new source left term in the new target right term is negligible because the quotient square commutes. Enlarge the target left term to contain the image of the source left term, a negligible enlargement. There is now an actual morphism of short exact sequences, equivalent to the original one in the quotient. Stage naturality followed by inverting these equivalences gives naturality and independence of lifts (compare two lifts by the identity of their quotient sequence). This is not a claim about projective objects in A_b or that the descended Tor is computed by taking a projective resolution in A_b.

## 2. Fixed-depth invariant, not an arithmetic-height comparison

For h≥1 let g_{p,h}(X)=rank(X)+#\{p-primary cyclic summands of exponent at least h\}; it is the dimension of p^(h−1)X/p^hX over F_p. Use its normalized ultralimit in each size. The same cyclic calculation gives the exact layer formulas with g_{p,h} in place of g_p and g_{p,h}−rank in place of t_p. These layers are invariant under the arithmetic quotient: for a denominator with negligible kernel and cokernel, the errors after tensor with Z/p^h are the three kinds of defects above and have p-length bounded by h times their fixed-prime generator counts, which are negligible. Thus the finite truncated lengths agree after normalization; taking their difference between consecutive h proves the claim for layers. This gives fixed-p, fixed-h formulas, not an interchange of infinite sums, a metric comparison, or a Frobenius law. The Tor in these formulas is over Z before reading a finite layer; it is not Tor over Z/p^h after base change (even X=Y=Z/p^h distinguish the two).

## 3. Boundaries visible on the same sequences

- **Fixed-size tensor fails even when the answer fits.** Suppose b_n tends to infinity along the ultrafilter and X_n=Y_n=(Z/p)^(floor sqrt(b_n)) for a fixed p. Both X,Y are zero in A_b. Yet their stage tensor and Tor each have floor sqrt(b_n)² copies of Z/p, so they fit B_b and are nonzero in A_b with normalized p-rank 1. At size b² both are negligible, as required. The free-group analogue gives the same obstruction in the generic quotient. In particular this is a failure of descent, not merely an excessive upper bound on the number of generators.
- **Not left exact.** Tensor the injective map p on Z^(b_n) by (Z/p)^(c_n) at a fixed p. The induced map is zero on a group of normalized p-rank 1 at size bc, so the failure survives the quotient and the Tor layer is necessary.
- **Escaping primes are not priced.** A sequence (Z/p_n)^(b_n) for distinct p_n vanishes in A_b, while its ordinary normalized log-size is log p_n. Thus unbounded weights or growing depths cannot be recovered from these functors by treating all fixed-prime layer comparisons as a uniform arithmetic bound.

## 4. Optional bounded stage-derived variant

Take uniformly bounded families of objects of D^b(finitely generated abelian groups), with cohomology generator counts O(b_n) in each degree and with all componentwise derived maps. Quotient by the thick subcategory whose cohomology is N_b-negligible in every degree. This defines a **stage-derived localization**, without identifying it with D^b(A_b). The ordinary stage-derived external tensor descends to these localizations: the [bounded Künneth spectral sequence](https://stacks.math.columbia.edu/tag/0H7Z) has only tensor and Tor₁ columns over Z, and each diagonal is a finite sum of the groups estimated in §1. Uniform bounds on amplitudes keep these sums bounded independently of n. Their subquotients and extensions preserve O(bc) and N-negligibility whenever one argument is negligible. Hence tensoring takes each cone-negligible map to a cone-negligible map; derived tensor coherence then descends from the stages. Rationalization likewise respects the product sizes, kills the torsion column and is compatible with the generic stage quotient. None of this identifies the full absolute-shtukas category or gives its marked, metric or Frobenius operations.

## Dependency and verification

The proof is direct componentwise structure theory, localization and bounded Künneth; the independent hostile pass specifically checked denominators in both variables, raw generator bounds, and the fixed-size counterexample. CP121-U already uses product normalization for selected flag diagrams; that does not localize arbitrary componentwise maps. CP093's root-stack graded descent and Ulam's labelled simultaneous linear descent have different inputs. The escaping-prime observation here is a boundary control, not a new summed-height obstruction. The [bounded-input tail theorem](packet-tensor-torsion-tails.md) gives a separate summation result: Tor has no escape when both raw input heights are bounded, and the full tensor inherits escape only from its free-rank terms. A separately implemented [cyclic-order replay](../../computations/check_packet_tensor_layers.js) matched both layer formulas on 48,400 pair, prime and depth cases. The finite replay does not substitute for the descent proof. No Lean verification is claimed.

For maps with finite-mass kernel and cokernel, the [Tor-corrected arithmetic index](packet-virtual-index.md) satisfies a rank-weighted product rule, even with an arbitrary second packet. This is separate from the bounded-input statement about raw stage heights.
