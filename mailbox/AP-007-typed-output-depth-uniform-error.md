# Output-depth-uniform error for actual typed quotient programs

Verified local family: TYPED-OUTPUT-DEPTH-UNIFORM-ERROR. This is a fixed-output improvement to the input-depth weighted estimate in the j17 mixed-depth setting. The comparison is between actual nested boxes carrying the **same maps**. The result does not construct an integral split for the native marks.

## Relative layer bound

Work in one actual represented bounded residue interval at depth N, with the scalar action and additive length on actual subquotients. Use the genuine common-depth embeddings for mixed-depth ports ([j17 audit](AP-007-34x8j17-exact-edition-audit.md)); throughout, lengths are unnormalized in depth. In a typed linear positive-primitive program write X for the product of its input boxes (including the unrestricted witness ports), Z = X ∩ ker C for the solutions, and Y = BZ inside the fixed output T. Compare actual boxes X₀ ⊂ X, with Z₀ and Y₀ defined by exactly the same C, B, and target.

For a represented subquotient M define
\[
 \gamma_h(M)=\ell(\pi^{h-1} M/\pi^h M)
            =\ell(\ker(\pi:\pi^{h-1}M\longrightarrow\pi^h M)).
\]
This decreases on subobjects by the kernel description, and on quotients by the layer-surjection description. These arguments use actual maps and rank additivity; they do not require integer rank, finite-dimensional Smith decomposition, or a chosen complement.

Now Z/Z₀ injects into X/X₀: the kernel of Z → X/X₀ is Z ∩ X₀ = Z₀. Also B induces a surjection Z/Z₀ → Y/Y₀. The output difference is therefore a subquotient of both X/X₀ and T, giving the layerwise result
\[
 \gamma_h(Y/Y_0)\le \min\big(\gamma_h(X/X_0),\,\gamma_h(T)\big).
\]
In particular, its length is at most the sum of those layerwise minima. This uses the given output maps, not equality of image sizes under a change of actor.

## Nested primitive input rays

Suppose the jth edited input compares the actual primitive rays A⁰ⱼ ⊂ Aⱼ at depth dⱼ, with \(\epsilon_j=\rho A_j-\rho A_j^0\); unchanged leaves have error zero. In the typed depth-dⱼ interval, the exact scalar-ball identity gives
\[
 \pi^h L_{d_j}(A_j)\cap L_{d_j}(A_j^0)
   =L_{d_j}(A_j^0)\cap B_h
   =\pi^h L_{d_j}(A_j^0).
\]
Thus \(Q_j=L_{d_j}(A_j)/L_{d_j}(A_j^0)\) has \(\ell(\pi^hQ_j)=(d_j-h)_+\epsilon_j\). The Smith profile here comes from the actual ray law and scalar normalization ([j16](../research/foundations-rebuild/print/gaussian-ranks-and-arithmetic-minors.pdf), [j17](../research/foundations-rebuild/print/when-equations-have-ordinary-arithmetic-fibres.pdf)), not just order lower bounds for scalars. Product additivity gives
\[
 \gamma_h(Y/Y_0)\le
   \min\left(\sum_{j:d_j\ge h}\epsilon_j,\gamma_h(T)\right).
\]
If all output ports are killed by \(\pi^e\), then
\[
      \ell(Y/Y_0)\le \sum_j \min(e,d_j)\epsilon_j
                    \le e\sum_j \epsilon_j.
\]
At fixed output depth and a bounded named input-occurrence budget, the bound is uniform as input and auxiliary-test depths grow. If a sequence of projected solution modules is decreasing in one fixed depth-e output, it is rank-Cauchy and converges by completeness. The same bound passes to the limit when both comparisons use such a fixed target, nested paired sequences, and actual uniformly bounded defects. It is not a lift of a solution to a changing equation, commutation of unrelated saturation procedures, or an estimate for full degree as the output depth grows.

The relative-layer estimate applies to nonprimitive quotients too, but the simpler formula in terms of generic codimensions does not. For nonnested comparisons one can replace both boxes by their actual meet and apply the estimate twice with the actual input quotient layers; that meet is not automatically a primitive ray. A common fibre law alone does not identify Y₀ with the value of an ordinary program. To use the estimate for a split-law calculation, supply one compatible **integral** split on all the relevant named occurrences, possibly after repetition, preserving the actual maps. Independent choices of reduced sectors or separate laws for the occurrences are not substitutes.

## Nonnested true-ray inputs

There is also a version that does not assume the meet of the two depth-d marks is a ray. For one pair of actual true rays A,A' in the same tower, let \(k(m)=\ell(L_m A\cap L_m A')\), \(u(m)=k(m)-k(m-1)\) with \(k(0)=0\), and \(\delta(m)=\rho A+\rho A'-2u(m)\). By the actual deep-part twist identity, \(u(m)\) is the length of the depth-one projection of that **depth-m meet**, not the length of the meet computed at depth one. Those projected meets decrease with m; hence \(\delta(m)\) increases. Applying the same deep-part identity to each oriented quotient of the depth-d meet shows that its symmetric defect \((L_d A+L_d A')/(L_d A\cap L_d A')\) has \(\gamma_h=\delta(d-h+1)\) for \(h\le d\), zero after that.

Run the unchanged program on the componentwise **actual meets**. Its output is included in both compared outputs; their symmetric difference module is a quotient of the direct sum of the two oriented differences to the common output. Applying the nested relative-layer result twice and the target cap gives
\[
 d_T(Y,Y')\le\sum_{h\ge1}
 \min\left(\sum_{j:d_j\ge h}\delta_j(d_j-h+1),\,\gamma_h(T)\right).
\]
Here \(d_T(Y,Y')=\ell(Y+Y')-\ell(Y\cap Y')\). In particular \(\delta_j(m)\le d(A_j,A'_j)\) at the primitive generic level, since the projected depth-m meet contains the depth-one image of the actual generic meet. A genuine output ray pair also satisfies monotonicity of its own average normalized discrepancy in depth.

A small average measured **only** at the program input depth d need not control a projected kernel. For example compare the horizontal ray with the graph of \(\pi^{N-e}\) over a DVR. Their depth-N discrepancy is \(2e\) for \(N>e\); imposing \(y=0\) then projecting to \(x\bmod\pi^e\) yields full versus zero. When N is large their shallow input reductions are identical, but the typed high-depth constraint distinguishes them. To turn an average input test into an error bound, one can test the SAME two true rays at depth H with \(H\ge 2d\): monotonicity of the increments gives \(\delta(d)\le d_H/(H-d+1)\le 2d_H/H\). This conversion uses a deeper test of the actual rays, not a rescaling of the original calibration.

## Exact checks and limit of the claim

In a finite two-coordinate example over the 2-adic quotient tower, use depths 5 and 2, replace each full box by its first-coordinate submodule, and keep the output at depth 3. Read the second coordinate of the first input by reduction, and the second of the second input by the typed multiplication-by-2 port. Enumeration gives 32 ambient output values and one comparison value, so the length loss is exactly 5 = min(3,5)+min(3,2). The bound is attained without changing the actor. A triangular shared-port version, reading (reduction of x + 2y, y) into depths (2,1) and keeping the same first-coordinate split on both inputs, has errors 2,3,3,3 at input depths 1,2,3,5 for x, as the formula predicts. Conversely, the nonprimitive inclusion \(8\mathcal O\subset\mathcal O\) has generic rank defect zero but loses two units of length in the depth-2 identity output at p=2. This is why the primitive-ray hypothesis must be checked on the actual nested lifts.

Consequence for the marked comparison: finite shallow checks can be made insensitive to how far up the source tower one tests, **once** an actual compatible nested comparison is available and its rank defects are bounded. This does not establish that the independently disintegrated signed charts have such an integral comparison, which remains the missing application step.
