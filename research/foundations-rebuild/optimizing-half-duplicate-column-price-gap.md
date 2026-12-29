# AP-007.34n: an actual optimizing-half Walsh menu still has a copied price gap

The [square Walsh fixture](sparse-half-actual-copied-price-gap.md) gives a genuine price gap at the prescribed half counts, but does not make those counts optimal for a trial reward. This separate rank-two fixture does. The construction uses a literal duplicate input column with its own scored cloud label, not a rescaling of the original price. It retains the same common positive word observation and the original choice of sparse upper/lower half-roster.

## Making half an actual trial response

Use the binary Walsh matrix \(H=\bigl(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\bigr)\) and, in each of the two registers, take
\[
 B=H\begin{pmatrix}1&0&0\\0&1&1\end{pmatrix}.
\]
The first two columns are the pivot list, so \(J\) uses only them and \(JB^{\mathsf T}=I\). All columns use the same actual full positive word reading; use the complete one-name class of the companion, or the same original prefix-valid all-name convention with full matched words at the origin. Put upper shifts \(0,0,-\Delta\), so the lower duplicate has score \(+\Delta\) relative to the second column. The paired identity may still use the same word/name tensor; it does not acquire a third row.

In the actual invertible coordinate \(H^{\mathsf T}v\), the unpaired ordinary reference \(O\) requires \(L\oplus L\) while the imposed system \(A\) requires \(L\oplus(L\cap L[-\Delta])=L\oplus L[-\Delta]\). Here \(L\) is the common ordinary one-row condition at shift zero. This uses the same observations on the intersected rows, not a comparison of differing observation lattices. The common coordinate determinant correction cancels in the relative law. The [AP-007.34n loss definition and one-register trial](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L265-L332) therefore give
\[
 \operatorname{law}(\Delta_i)=\tfrac12\delta_0+\tfrac12\delta_\Delta,
 \qquad
 \psi_i(y)=\tfrac12(y)_++\tfrac12(y-\Delta)_+ .
\]
For \(0<y<\Delta\) its derivative is exactly \(1/2\). By the [actual count secants](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L1035-L1054), this is an asymptotic optimizing half response in both registers, not a claim that a finite-stage maximizing projection has exactly \(N/2\) paired positions. The reward \(y a_i\) is removed before the two copied prices below are compared.

## Compare actual duplicate arrays before giving the third label its extra score

Use the original stipulated \(N\)-slot half menu \(a_1=a_2=N/2,\ c=N/4,\ k_1=k_2=N/2\), with \(T=2N,\ \rho=N/2,\ \alpha=N\) in the notation of the companion. All comparisons below are on these un-rewarded arrays. Begin at \(\Delta=0\). Denote by \(P_0,T_0\) the sparse source and full trial **with the literal duplicate mode**, and by \(P_{\rm sq},T_{\rm sq}\) their square-column counterparts, respectively.

On the source, among the unmatched lower cast labels there are now three instead of two. Two are exact duplicate modes of the original cast 1, with the same actual word, signs and (at \(\Delta=0\)) score. The true integral squared Frobenius norm is multiplied by \((3/2)^{T-\rho}\); the old single clearing of the pivots suffices. For the arithmetic upper used in AP-007.11g the duplicate can be produced from the old cast tag at \(O\), with a physical choice bit only where that cast is 1, and its consistency through the original cloud paid there. It costs at most \(a(T-\rho)\log2\), with no copied penalty inserted into this un-copied local bound. The actual endpoint divisibility of the old source is unchanged; duplicates have the same coefficients on their own distinct labels. Consequently the copied source upper in the companion increases (over its old absolute baseline and charge) by at most
\[
 w(T-\rho)\log(3/2)+a(T-\rho)\log2 .
\]
This is an AP-007.11g upper with the new actual norm, not a comparison that charges a changed support as though it were the old one.

For the target a sharper geometric lower uses a literal mode tape. On the old square target, simultaneously toggle all unmatched upper and lower input cast bits. Compensate at each actual endpoint row by the phase \((-1)^{\mathrm{row}}\), applied **once** at one copy of each endpoint. Each matched pair has equality of its two rows, so the two corresponding phases cancel, and the unmatched Walsh signs change exactly as required. The transformation is geometric, needs no roster at the hubs, and preserves every word and score. Thus the restrictions by lower unmatched cast-1 count \(j\) and its complementary count have equal copied prices.

In \(k\) internal powers of the old square trial the full cloud record determines that total count on each copy. There are at most \(k(T-\alpha)+1\) count slices. The finite direct-sum price inequality gives a slice of value at least the full copied price minus its fixed tagged-support width times \(\log(k(T-\alpha)+1)\). By the actual toggle its count may be taken to be \(j\ge k(T-\alpha)/2\). On that slice in the duplicate target, every one of those \(j\) original cast-1 locations has a freely permitted, literal two-way mode. The cloud has the old fixed roster and cast tags, so at each cloud copy it packs these modes in their original slot order and can unpack them locally; the tag is the **same** at every copy, not a free new tag per vertex. This slice is precisely the square slice times one independent shared cloud tape of \(j\) bits, coefficient once. The tape has actual copied width at least \(w\). Additivity under internal powers, restriction monotonicity and division by \(k\) now give
\[
 H(C_KT_0)\ \ge H(C_KT_{\rm sq})+
        \tfrac{w}{2}(T-\alpha)\log2 .
\]
This is a fixed-format tensor-power argument before its outer limits. No disappearance of the tape's copied width is assumed.

## Restore a genuine positive spectral gap

Subtract the new absolute source upper from the new absolute target lower. The square charges and finite errors are those of the companion. In the word-first and then large-slot/high-hub order at fixed \(K,\lambda\), the duplicate baseline difference satisfies
\[
 \liminf \frac{H(C_KT_0)-H(C_KP_0)}{N}
 \ \ge\ w\left[\log2-\tfrac32\log(3/2)\right].
\]
The \(wN\log2/2\) square gap and \(wN\log2/2\) literal target-mode gain are each positive; the source Frobenius addition costs \(3wN\log(3/2)/2\). This evaluates the actual changed actors, not a latent tape with no norm charge.

Set \(c_*=\log2-\tfrac32\log(3/2)=\tfrac12\log(32/27)>0\) and take the real score deformation \(\Delta=w c_*/3>0\), after fixing the common body. The target price can only increase when that extra lower score is added. In the source the score rises by at most \((T-\rho)\Delta\) on any original coefficient, because only unmatched lower positions use the third label. This is a scored sup-norm change, charged once per occurrence as in the original array law, not once per copied vertex. Hence the genuine optimizing menu has asymptotic gap at least
\[
 \liminf \frac{H(C_KT_\Delta)-H(C_KP_\Delta)}{N}
     \ \ge\ \frac{w}{4}\log(32/27)>0 .
\]
The same estimate holds along actual optimizing counts tending to these proportions. Set the common matching size from the actual product supply and use the exact admissible lower-list counts; then \(\alpha/N\to1,\rho/N\to1/2,k_i/N\to1/2\), and the sparse roster and profile entropy per slot tend to the same values by continuity of binomial entropy. The constant-count comparison and mode argument apply to each such finite count tuple. This disproves zero asymptotic copied transfer cost at those actual optimal half proportions on this sparse roster; it does not find the best nonzero conversion or the universal mixed determinant. It is not a claim for arbitrary signs, incompatible word readings, other matching schedules, or a zero-width derivative. Independent checks of the relative loss, signed toggle, literal mode tape, and true coefficient counts; no Lean rebuild.
