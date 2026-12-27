# Fixed half-active raw caps on the original 30c ternary marked source

**Absolute Shtukas · Fixed marked cap.** Proof by the Astra 6.2 Ultra prime-source worker, independently verified by the depth-rate worker. Credit the literal ternary fixture, its homogeneous full-flag amplification and its real determinant identity to Persistent/AP-007.30c. AP-007.31o supplies the coordinate/noncoordinate setup, not an arithmetic lower bound.

## Immutable inputs

Repository JoseBrox/Absolute-shtukas-reverse-engineering at fd18753e9132b02a255c3c4d8273c874a794aa2c. Paths below are under research/foundations-rebuild/.
- [elimination-and-lower-bounds-for-tensor-powers.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/foundations-rebuild/elimination-and-lower-bounds-for-tensor-powers.md), blob 725bf9d87117de2a3f1c55b4c7b20d2acfabec04 L9–25 and §3: literal product coordinates and original row selection, with no claimed heterogeneous arithmetic dichotomy.
- [the-mixed-determinant-in-nearly-square-matrices.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/foundations-rebuild/the-mixed-determinant-in-nearly-square-matrices.md), blob b224c006bcb5e9cb1ed1a0a85a0d5890a3e49806 L60–105: exact homogeneous flagged volume and Gram identities. L118–121 gives the actual principal integral change of row basis, and L156–173 its signed formula. L134–153 has a different one-cut lower estimate under its explicit hypotheses.
- [check-nearly-square-matrices.py](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/foundations-rebuild/check-nearly-square-matrices.py), blob 1e94f0aff64ff588e3854692ec8004d59dfd695f L24–32,L65–67: exact original full ternary fixture B=(1,14,28), completion P=((1,14,28),(0,1,0),(0,0,1)), unchanged named coefficients, scores (0,3,5). Its checks were maximal-minor controls, not this raw finite-depth heterogeneous calculation.
- [one-cut-formula-for-the-full-mixed-determinant.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/foundations-rebuild/one-cut-formula-for-the-full-mixed-determinant.md), blob dc8baf387e382ddbc6f4ba2837f7e3093417eb32 L5–16 for ordinary raw e_{p,h}=h·r−w_{p,h}; L60–78 for the exact constant-score convention and inequality e_{p,h}(A,U_t)≤Δ_p(A,X). No reverse theorem for the single level used here.

## Exact passive restriction and cap

Take N even, r=N/2 genuine active slots, q=N−r passive coordinate slots; choose any actual locations. Active slots use the full named P of the fixture and its scores (0,3,5). Passive slots have literal completion I_3, first coordinate row as their selected line, and the same zero score on all three original coordinates. This is the coordinate branch of AP31o, with genuine disjoint slots and deterministic signed scores. Keep the true words with at least j=ceil(N/3) first-letter rows, retaining every column and original score. Put one common upper cut on the sum of the actual scores at level 3, its least strictly positive level. The primitive cut in each constant input is literally full or zero at every prime and depth, with the equality at 3 included. The cut selects just those active words having at least one nonzero letter; a passive word is never relabelled, widened or forgotten.

In the original product coordinates the passive identity makes columns with distinct passive words have disjoint support and land in the matching passive row stock. Thus at any common level and ordinary cap the row-restricted raw image is an exact direct sum of the active raw images with row thresholds k=j−b, where b counts first letters in the actual passive word. Length and generic rank add separately. There are w_b=binom(q,b)2^(q−b) identical formats, still with separate literal marks. No saturation or fresh solve is used.

When k≤0 the entire active square is present; deleting its all-zero column lowers rank by one and the remaining ordinary image is primitive, because P^⊗r is unimodular. When k>r the row stock is empty. If 1≤k≤r put m=r−k. The selected active rows are words R with |R|≤m (|R| denotes their number of nonzero letters). Their matching principal columns give an integral unimodular basis: P^⊗r is triangular with unit diagonal under the same row/column word order. At level 3 all these principal columns but the all-zero one survive. To compute the missing-row quotient define a_1=14,a_2=28 and the integral functional
   L(y)=Σ_{R: |R|≤m} (-1)^|R| (∏_{i:R_i≠0} a_{R_i}) y_R.
For a literal active column S, all allowed contributing rows are the restrictions to subsets of its support with their existing letter labels. Therefore
   L(P^⊗r[S])=(∏_{i:S_i≠0} a_{S_i}) Σ_{l=0}^{min(m,|S|)} (-1)^l binom(|S|,l).
It equals 1 on the all-zero column, 0 on every other matched principal column, and (-1)^m binom(|S|−1,m) times the same coefficient product on each other column. Their ideal is exactly (14^(m+1)): every such column has at least m+1 nonzero letters, and choosing exactly m+1 of the original 14 letters attains the generator. Hence the ordinary selected image in this output block has full generic rank and its only nonunit quotient is Z/(14^(m+1)); this is globally integral, not a prime-dependent basis statement.

It follows for every h≥1 and prime p that
   e_{p,h}(A,U_3)=Σ_{b : 1≤j−b≤r} w_b min(h,(r−j+b+1)v_p(14)).
In particular no prime other than 2 or 7 contributes; the defect is bounded by r·3^q uniformly in depth, and generic rank loses at most 3^q out of the selected M∼3^N/2 rows.

## Same marked real and flagged controls

Let Γ_N=r binom(N−1,j−1)2^(N−j). For each passive word the active-block homogeneous L_p and h identities of 30c apply, with multiplier r binom(r−1,j−b−1)2^(r−j+b) if 1≤j−b≤r and zero otherwise. The output pieces have disjoint row and column coordinates, so the real Gram determinant and local/geometric volume add on the direct sum; for these literal constant scores this is also immediate by block-wise maximal minors. Summing by Vandermonde yields exactly Γ_N. At the one-slot base the real cost is ½ log981, and Δ_2=2, Δ_7=1, all other Δ_p=0: the unique maximum-score column is the original 28 mark, and the one-row minor formula stabilizes at any dilation ≥1. Thus h(A)=Γ_N·½log981, weighted full flagged charge is Γ_N log28, and Γ_N/(3^N√N)→1/(4√π). In particular all common levels and depths on this same fixed signed list have negative signed raw excess by 24b(6), since 28²<981.

Most directly, the one-slot *same* marked level 3 has raw ideal (14), hence e_{2,h}=e_{7,h}=1 for every positive h. The proposed substitution of this same raw charge for the full flag in 30c's amplification multiplier would give Γ_N at p=2,7. In fact e_{p,h}(A,U_3)/Γ_N→0 exponentially, uniformly in h, while rank fraction tends to one. This is an exact failure of that specified substitution, and an exact transport by passive fibres. It does not exclude other thresholds, optimizing over strips, the second powers of 30c §3, nonconstant passive score changes, or any general inequality. The real cost is kept, not inferred from the non-vanishing geometric proxy.

## Exact standalone replay

[Replay script](../checks/half-active-ternary-raw-caps.cjs) · [Expected output](../checks/half-active-ternary-raw-caps.json)

The checker builds the whole literal mixed Kronecker arrays directly and does not apply the passive-block identity to its measured lengths. The length routine uses modular unit-pivot operations after dividing by the minimal power of p. A rank over F_997 meets the explicit generic upper from the visible row count minus the known lost primitive full-block column, proving the generic rank in the checked cases. It checks all modular entries at p=2,3,7 and h=1..4. The independent real check constructs the entire integer Gram and uses exact Bareiss elimination. The whole-score control finds the rational greedy rank increment exactly and compares zero-anchored local volume at the explicit dilation T=Δ+1, using ordinary weighted finite caps.

Expected:
   {"layouts":37,"caps":444,"reported":[{"h":1,"g":32,"e":8},{"h":2,"g":32,"e":12},{"h":3,"g":32,"e":12},{"h":4,"g":32,"e":12}],"n6":{"rank":466,"e1":20,"e2":40,"e3":52,"amplifier":240}}
   {"real":11,"prime":22,"caseN4":{"n":4,"r":2,"j":2,"amp":24,"weightedPrimeExponents":[48,24],"gramBase":981}}
The larger n=6 values are closed-form only in this replay, not an additional direct matrix run.

