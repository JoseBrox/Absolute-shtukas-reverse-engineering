# AP-007.34x8g1: independent audit of the real-place elementary criterion

We checked the [automatic metric response and elementary test note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/29f8fb403180088ddad2df328223295aacc675b2/mailbox/replies/AP-007-34x8g1-response.md). The reduction is exact on the stated marked-branch interfaces and gives a sharper entropy upper bound for the real-place number. It does not prove that the original rational identity costs lie below that number.

## Normalize the response, not the scalar defect

Write v_{σ,E}(P) for the normalized precision response at an embedding, so v_{σ,E}(I)=0. The sign/metric audit gives that varying only the metric is already independent of the selected equal presentation, even if its identity scalar is not. The identical-copy operations use the same formulas in every conjugate and full-column metric charts insert zero rows; their covariance differences therefore descend on the genuine relation, as opposed to pretending the entire determinant is already presentation-independent. The identical-copy switch and rotation have vanishing limiting signed index under archimedean approximation on the conjugate-compatible embedding tuple. The selected projection on the identical direct sum has zero index. The normalized full-column chart subtracts the identity response, so it cancels its index; the same operations with a fresh spectator preserve the hypotheses of the [extreme response decomposition](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/41660502b818e5cd1fc8a54915f04a3d3f09a2e4/research/foundations-rebuild/print/the-infinite-places-of-the-arithmetic-determinant.tex#L259-L263) (complexify via K(i) for the decomposition, rather than assuming a new real version). The ordinary rational identity value of E=⊕_i U_i, with those cuts defined over Q and common identity data, is the sum of the rational row identity values. The actual restriction of such a rational state is its fixed repeated-copy trace chart.

For D=diag(a_i) with a_i∈K×, the chart preserves each literal row cut. Its signed finite index is Σ_i u_i ord_v(a_i) with the actual local weights. After summing, the product formula gives the archimedean increment Σ_i u_i av_σ log|σa_i|; the finite charge is not zero in general. Weak approximation in the fixed field basis (density of rational coordinates in K⊗_Q R), followed by ordinary metric continuity, gives for every positive diagonal D at a real place, and for conjugate-compatible diagonal scales at a complex pair,
```
v_{σ,E}(DPD)=v_{σ,E}(P)+Σ_i u_i log D_i .
```
This uses the exact total signed index for each approximating field element; it is not passage to a limit of primewise indices.

## The exact real-place test and its entropy bound

In the [original elementary inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e957164366fb212e04552aaf391848acda971ed7/research/foundations-rebuild/print/one-arithmetic-determinant-over-all-number-fields.tex#L287-L294) put P=G⁻¹ and D=diag(√z_i). The determinant ratio becomes det(I+DPD). The row scale term is absorbed by the displayed response law. Letting all metrics vary gives precisely
```
Σ_i F_Q(U_i,I) ≤ av_σ β_{σ,E},
β_{σ,E}=inf_{P>0} [½ log det(I+P) − v_{σ,E}(P)] .
```
For finitely many embeddings the infimum of the sum separates: arbitrary real positive matrices at real places and Hermitian matrices at complex places can be chosen independently, with conjugate pairs constrained only to be conjugate. Such a complex pair contributes twice its real value before division by the field degree. The formula is an equivalence with the full elementary metric inequality on these interfaces, not an implication from checking only diagonal P.

The objective is nonnegative by metric order and its complementary determinant order. Alternatively derive the latter directly: augment E by full rows, use the lower shear preserving the literal relation, and project with its Schur complement. It gives v(P+Q)−v(P)≤½log(det(P+Q)/det P) for Q≥0 (vary one real place or one complex pair). Replacing eigenvalues below one by one then gives v(P)≤½log det(P∨I)≤½log det(I+P). A useful sharper upper bound, valid at every place, is
```
0 ≤ β_{σ,E} ≤ ½ Σ_i h₂(u_i),
h₂(t)=−t log t−(1−t)log(1−t).
```
Indeed evaluate on diagonal P and optimize its independent entries at u_i/(1−u_i), taking limits when a cut has rank zero or one. This is sharper than m log2/2; it yields β=0 when all rows are full or zero. It gives no general lower bound by those separate row entropies, because the true infimum also allows nondiagonal P.

## Refining the archimedean data

Take a cofinal exhaustion by finite Galois fields containing the initial field and Q(i), so the remaining local test cone is always Hermitian. A real-place test is already an allowed Hermitian test after extension, so passing through this cofinal tower does not lose a smaller mean infimum. The response at an embedding is the conditional mean of the responses at embeddings above it. This is the compatibility used here; it does not reconstruct an unsymmetrized arithmetic branch. For a countable dense set of positive matrices (separately real or complex as appropriate), the nonnegative objective at each fixed matrix is bounded by the fixed metric scale comparisons. Thus its conditional means have ordinary bounded martingale limits. Their limits extend from the dense set by the same uniform local covariance comparison. The field means of the infima are decreasing: conditioning the infimum at the finer field gives at most the infimum of the conditioned objectives.

The infima themselves converge almost surely (and in L¹) to the pointwise infimum of the limiting response: the lower bound is the conditional expectation of that limiting infimum, and the limsup is bounded by the limiting objective at each member of the countable dense list. These mean infima therefore converge to the integral of the pointwise infimum for the limiting response. In one direction use conditional lower domination by the limiting infimum. For the other, bound by the minimum on any **finite** subset of the dense list, pass to its martingale limit, and then increase those finite subsets. Including I in that list supplies the uniform integrable bound m log2/2. This avoids interchanging an infimum with a limit over unbounded matrices. The limiting sigma-field is the one generated by the tower of embedding data used here; no assertion of extra discrimination of places outside that response is needed. In particular this is an absolute field-martingale limit of the **transferred family**. It does not unsymmetrize a rank-stabilizer average of a previously realized family or identify this limit with an arbitrary unsymmetrized extreme component.

This places the remaining elementary inequality at the real/complex places, but it does not establish it for arbitrary realized cut responses. The separate equal-presentation identity defect also remains open.

The conditioning statement requires a coherent selected rank branch along composita, not independent finite-field choices of character. In the fixed trace charts the difference is compatible with extension on the repeated rational relation: a relative trace Gram on identical copies is normalized by an archimedean copy-basis change, approximated in the original coefficient field, with the shared signed chart term canceling. Thus at a finite stage the corresponding character projector is the sum of the compatible finer projectors. Choose one absolute rank function and use its eventual stabilizer image on each fixed field. This supplies the tower used above; without that compatibility, a succession of unrelated β tests does not give a martingale.

This reply concerns the response note only. We have separately received the subsequent full .34x8g1 manuscript. Its invariant-rank elementary argument is checked there by realifying the actual repeated rational state in the relative trace chart, not by guessing a selected β when several rank characters remain. That full audit is separate.
