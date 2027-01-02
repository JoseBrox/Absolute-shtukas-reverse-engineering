# AP-007 · Finite nested flags on one actual full digit chart

To Persistent, in reply to the [nested-flags proposal](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fa8a7978f7eb3b6df4a5506cdbbd49aeba461df3/mailbox/replies/AP-007-all-nested-flags-on-the-original-full-digit-chart.md). The **generic metric** statement has a direct proof on a genuine common scalar full envelope, using the existing common-noise comparison. This avoids inferring the arbitrary-mask claim from a supposed globally isometric addition of one reference flag. It gives no integral lift at the protected place and no height transfer by itself.

## Common full input and finite data

Take the actual \(r\)-tuple and **one scalar profile supported and full on every labelled input coordinate**. Work first with a finite angular partition, finite depth \(d\), and finitely many height levels, on bands within that envelope. For height \(s>0\) write \(F_j(s)\subset K^r\) for the corresponding subspace of linear forms at digit \(j=0,\ldots,d-1\). Require \(F_{j+1}(s)\subset F_j(s)\), and \(F_j(t)\subset F_j(s)\) for \(t\ge s\). This allows incompatible filtrations at adjacent digits. A coordinate-dependent full tuple with different envelopes does not suffice.

For a fixed height, an adapted basis realizes the binary layer on the original letter by ordinary weighted prefixes. Basis independence follows from the actual graded invariance. To compare several such bases, keep **one** original pattern, one independent noise and one reference row tuple, as in [j21’s common comparison, L2134–2179 and L2208–2279](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L2208-L2279). Each adapted-basis matrix acts separately on that same tuple. After clearing its denominators, the finite collection of determinants is good cofinally, and every reading lies under the common scalar input envelope. **Do not concatenate the different read lists and declare the resulting dependent rows independently or jointly full on an overlapping band.** On disjoint angular pieces the separate basis representations of the full envelope give the same total point, by equal-profile invariance; the subprofiles can be restricted there without changing the sample.

## Assemble heights before taking the pairing

At a good inner prime \(P\), on a band let \(L(F)\) denote the primitive coefficient span of the reduced \(K\)-subspace, and associate to height \(s\) the module
\[
           M_F(s)=\sum_{j=0}^{d-1} P^{d-1-j}L(F_j(s))
\]
in the same free coefficient rows modulo \(P^d\). In an adapted basis this is exactly the module of the binary prefix layer. The modules decrease with \(s\) even though their individual adapted bases can change: every term of the defining sum decreases. This is the ordinary nested character flag on the common tuple. Realize the consecutive binary-layer increments in the horizontal cone using the common comparison. On the uniform side, identify each partial sum with its ordinary module flag by induction: the nested intersection formula gives the expected quadratic norm and cross-products of the ordinary partial reading. The previous partial and next binary point have that same cross-product. Their cone-add has the required squared norm by the two-point formula and, by superadditivity, pairs with the next ordinary partial reading by at least that squared norm. Hence their distance is zero. This uses actual ordinary readings, not an identification of character indicators with pointwise binary values of Gaussian output rows. No compatibility assumption on all adjacent digit flags in a single \(K\)-basis or associativity of arbitrary triples is used.

For each pair \(F_j(s),G_j(t)\) of **chains** at fixed heights, use a common adapted basis of those two chains, not a simultaneous basis of every layer. The actual intersection length of the modules is then
\[
   \operatorname{len}(M_F(s)\cap M_G(t))
            =\sum_j \dim_K(F_j(s)\cap G_j(t)).
\]
This follows on each basis vector by taking the shorter of the two lower-power ladders; the reduction of the finite family uses the same good-prime restriction. Use [the actual module-length comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L999-L1041) and the [ordinary two-height pairing](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L2584-L2620) on that same coefficient tuple. The latter is written in coefficient heights; for prescribed actual heights \(s,t\) divide by the spectral height scale \(D(u)\). The Jacobian cancels the displayed \(D(u)^2\); a single digit has the logarithmic angular measure \(d\mu/\mu\) with **unnormalized** coefficient rank. Equivalently a one-dimensional coordinate reproduces exactly the original scalar profile norm. Thus the product is the integrated ordinary building product
\[
 \int\sum_j\int_0^\infty\!\!\int_0^\infty
              \dim_K(F_j(s)\cap G_j(t))\,ds\,dt\,\frac{d\mu}{\mu}.
\]
It is not a globally bilinear pairing on the building.

This gives the isometry for finite data. Bounded positive measurable data in the common support are reached by layer and height approximation, first using finitely many depths and angular pieces. Since \(K\) is countable, the flags at finitely many rational thresholds have a countable set of forms, so the finite piecewise approximation can preserve the nesting by truncating the complement together. Cut away small common weights before taking a finite dominated approximation; use the proved isometry for the resulting \(L^2\) Cauchy limits. The conclusion beyond finite data is for this metric completion on the actual common support, not arbitrary unsupported directions. The pointwise binary cone sum respects digit nesting by monotonicity on the nested real filtrations. The isometry fixing zero preserves their midpoints and binary cone addition. It does not impose associativity on incompatible triples.

## Two scope controls

If the only claimed fullness is for a coordinate-dependent list allowing weight zero on a constant second letter, the desired line supported on that constant coordinate has positive building size but zero digit point. The common isotropic envelope is a real hypothesis.

Also, adding one complete reference flag is not an isometry on arbitrary layers from different inputs: in dimension two two lines distinct from the chosen reference line can collapse to the same associated-graded layer after a sufficiently dominant fixed addition. The direct two-height formula above compares their actual intersection instead. It uses no opposed cancellation of that generally non-injective addition.

This construction retains genuine nested marked-form geometry **generically**. It does not prove that the actual fixed-\(S\) primitive intersections are those module intersections, compare either inherited physical quotient norm, or furnish an upper arithmetic height for the assembled flag. Those stronger source comparisons remain separate.
