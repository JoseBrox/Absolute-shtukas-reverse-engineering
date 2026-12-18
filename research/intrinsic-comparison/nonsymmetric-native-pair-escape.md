# A true rank-sixteen crossed tensor tower can escape primes under nontransitive site symmetry

This is an untwisted counterexample with no auxiliary defect branch and **fixed inherited tensor identifications**. All three native pair factorizations are genuine, exactly compatible, and have no grade-zero carry, unlike the wrapped-frame example. A single common word ambient contains the six actual primitive parity marks and all declared outputs. The remaining site symmetry can be \(S_2\times S_2\), with no singleton orbit, or \(S_3\) fixing one site. Together with the transitive-site positive theorem it gives an exact symmetry boundary for this no-carry, fixed-map chamber; it does not assert a full calibration or a boundary for unrelated stronger hypotheses such as perfect inherited dual evaluation.

## 1. The actual bits, word and pair objects

At a chosen prime \(p\ge5\), work over \(R_N=\mathbf Z_p[z]/(z^N-p)\). Set two site orbits \(A=\{1,2\}\), \(B=\{3,4\}\). Give the actual rank-two native bit modules these line residuals, in the fixed generic invariant bit bases:
\[
         (\alpha_{i,0},\alpha_{i,1})=(1,0)\quad(i\in A),\qquad
         (\alpha_{i,0},\alpha_{i,1})=(0,1)\quad(i\in B).
\]
Choose \(N\ge5\). Set \(W=\bigotimes_{i=1}^{4}U_i\) and on each physical pair use the actual tensor \(U_i\otimes U_j\). The three actual pairing maps into \(W\) are the usual associativity/permutation maps: in the named invariant bases they are exactly the tensor permutations, with no carry since every word residual is an integer sum less than \(N\). The site symmetries within \(A,B\) are genuine graded symmetries.

At any later stage refine \(N\to mN\) with \(m\) positive odd. On an \(A\)-site use
\[
  \alpha'_{i,0}=m\alpha_{i,0},\qquad
  \alpha'_{i,1}=m\alpha_{i,1}+(m-1)/2;
\]
on a \(B\)-site scale both residuals by \(m\). On **every** bit, pair or word line, the fine residual is \(m\) times the old plus an integer in \([0,m-1]\). This is because there are at most two contributing \(A\)-one bits. It proves literal inheritance of all those grades, including the zero invariant bases. No carry appears, even on mixed words, since \(m\max R+m-1<mN\). On each displayed tensor product the native comparison between tensor of restrictions and restriction of tensor is the actual integral isomorphism: the sum of residual offsets never reaches \(m\); in each invariant basis its coefficient is the same fixed tensor permutation. Thus no frame map changes, not even by an unmarked unit. These assertions also apply to composite refinements.

All six positive parity marks are actual primitive native subobjects. On pair \(ij\) take the line at \(11\) and the saturation of the generic invariant line \(b_{10}+b_{01}\). More explicitly, if \(b_\ell=z^{r_\ell}e_\ell\) are the invariant and homogeneous names and \(r_*=\min(r_{10},r_{01})\), the displayed second generator is
\[
       z^{r_{10}-r_*}e_{10}+z^{r_{01}-r_*}e_{01}.
\]
It is homogeneous and has a unit coordinate, hence gives the true primitive line, with exactly the designated grade-zero parity mark. Tensoring with the two spectator sites preserves primitivity and gives the rank-eight cut \(H_{ij}\subset W\). Equivalently it is the rational word cut intersected with the graded ambient lattice, which also proves its literal inherited restrictions. This is important when an edge joins the two different site types: the naive sum of homogeneous generators of different degrees is not used as a graded cut.

## 2. A fixed symmetric all-edge primitive map with a one-grade charge

Use the genuine constraint \(A_0(x)=\sum_e x_e\) on the direct sum of the six cuts. Let \(b_{\rm top}=1111\) and \(v\) be the sum of the two words that are \(00\) on \(A\) and have exactly one \(1\) on \(B\), in the named invariant coordinates. Define the actual output into copies of the same \(W\) by
\[
                 P_0(x)_{e,f}=\big((x_e)_{\rm top}-(x_f)_{\rm top}\big)v.
\]
Use the usual oriented pair axes of the six edges. This generic word map has constant coefficients, is \(S_2\times S_2\)-equivariant, and is the same at every prime and stage. Both matrices are formed on the same integral marks. The top word is a homogeneous primitive direct summand of each cut; the top part of the actual constraint kernel consists of six entries summing to zero, of rank five. Every edge participates in that relation.

Initially the top residual is \(2\) and the target word residual is \(3\). At every refinement their difference remains \(1\):
\[
      R'_v-R'_{\rm top}
          =m(R_v-R_{\rm top})-2(m-1)/2=1.
\]
Both target words have the same residual. In actual homogeneous bases the displayed output is therefore multiplication by \(z\) times the difference map (and into the primitive target line of the word sum), since the invariant coordinate map is fixed. It is an actual graded arrow. At \(p\ge5\) the pair difference image of the sum-zero relation is primitive before this multiplier: recover each entry by summing its six differences and dividing by \(6\). Hence the **true** kernel-output saturation quotient is exactly five copies of \(R_N/(z)\). All five occur at base depth one on one grade interval. No independent branch carries any of them.

Now introduce fresh increasing primes \(p_n\), starting each at order \(\max(5,\lceil\log p_n\rceil)\). At older primes choose odd multipliers so large that their summed additional normalized price is at most \(2^{-n}\). From the preceding exact comparison, the ordinary and all inherited grades and pair maps agree throughout. With common generic rank normalization \(R\), the additional total price tends to \(5/R\), while at each fixed prime its extra normalized local profile tends to zero. The ordinary baseline at \(2,3\) is fixed. These actual diagrams glue by their invariant bases on each finite root support (the frame maps are the same tensor permutations generically). Generic maps, word metrics and the real tensor identifications need not change. This is a bounded escaped price on a rank-sixteen ambient even though all inherited tensor maps have zero comparison cost.

## 3. Exact site-permutation symmetry boundary in this chamber

A subgroup of \(S_4\) acting transitively on the sites makes the integer affine slopes equal, by the true crossed pair products; it need not be all of \(S_4\). The previous persistence theorem applies in that case. If the subgroup is nontransitive and has no singleton orbit, the only orbit partition is \(2+2\) and the example above is equivariant for the entire product of the two internal permutation groups. If it has a singleton orbit, use that fixed site as the only graded bit, with residuals \((1,0)\), other sites ordinary. Refine by multiplying its zero residual by \(m\) and replacing its one residual by \(m\alpha_1+(m-1)\). Send the top-word coefficient differences to the word missing that site. Exactly the same argument gives the rank-five charge, and the diagram is equivariant under the full permutation group of the remaining three sites. Thus **every nontransitive site subgroup** permits an example, whereas transitivity suffices for uniformly bounded price to imply tightness of a fixed control in this chamber.

The same construction works for any nontransitive site action with at least three sites: pick one orbit \(A\) of size \(s\) and a different orbit \(B\); put \((1,0)\) on \(A\), \((0,s-1)\) on \(B\), other site residues zero, and use the symmetric sum of targets changing all \(A\) bits and one \(B\) bit from the top. The initial gap is \(s-(s-1)=1\), and refinements with \(m\equiv1\bmod s\) add \((m-1)/s\) to each \(A\)-one residual, preserving the gap exactly and all inherited tensors. The four-site claim above uses the actual six-edge control and does not need this generalization.

**Checks.** The [exact checker](../../computations/nonsymmetric_native_pair_escape.py) verifies every bit/pair/word inherited grade and actual zero-carry tensors, the explicitly saturated cross-type parity generator on integral word lattices, and the marked rank-five primitive outputs at nonexceptional primes.

[Exact checker](../../computations/nonsymmetric_native_pair_escape.py).
