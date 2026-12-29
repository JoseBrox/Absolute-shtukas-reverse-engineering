# AP-007.34n · A Walsh copying limit with two different observed bits

The [common-filtration result](common-filtration-nonstationary-walsh-secants.md) does not cover the case where the retained observations select different physical subalgebras in different input columns. This note treats one genuinely different-cut compatible case, by an exact copied Fourier computation **in the geometric law only** and an independent two-hub fixed-row estimate in the local law. It is not a general incompatible-frame comparison.

## The original signed scalar and word data

Use the actual sparse Walsh matching source and notation of the [stationary companion](stationary-entangled-walsh-secants.md): \(g\) registers, \(N\) slots, actual labelled roster \(\mathcal B\), \(c\) matched pairs per register, \(T=gN,\ \rho=gc\), Walsh matrices \(B,\ J=B/2\). For example take the genuine symmetric two-register four-slot sparse roster. Put \(U=(0,h),L=(0,-b)\) and \(X=(a,0)\), \(a=s/\sqrt n\) with \(s>0\). Each word has two genuine \(n\)-bit strings \(u,v\) in \(\mathbf F_2^n\); set \(d=2^n,\ D=d^2\). An unmatched column with sign label \(j=0\) reads \(u\) at \(X\) and a column with label \(j=1\) reads \(v\) at \(X\), with the actual column label at both \(O,X\). These are different observed subalgebras, not two names for the same record. In each case the full word is at origin and its own hub, and its score is \(-a\log d/2\).

Use the [compatible Latin-square option in AP-007.34n](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L333-L369) for each matched word factor: the actual name is the bitwise XOR of the two words. It occurs at \(O,X\) with original paired score \(-a\log D\); the paired words occur at the hubs. We take the author's convention without extra full paired-word copies at \(O\), and do not add them at \(X\). Every word pair occurs once. The two coordinate frames differ only by a swap, so each observed XOR bit is the sum of the two corresponding observed bits. This is the literal compatible option, **not** an identification with an arbitrary retained Hoskinson name table. The row on a matched pair is the signed-source binary equality. On each unmatched slot the original coefficient is its Walsh sign times the upper factor \(1/2\) if applicable. Clear the common scalar by \(2^{T-\rho}\) once, forming the actual integral \(P\). The common score \(-a(T+\rho)\log d\) may be subtracted once on both sides of any price difference. The actual unscored norm is
\[
  \log\|P\|_F^2=2T\log D+(4T-3\rho)\log2+\log|\mathcal B|.
\]

For \(K\) of width \(w>0\) supplied by AP-007.11g for the fixed 2-place at positive scale \(\lambda\), \(w=\lambda/2\), the word-first high-hub relative limit is
\[
 \lim_{h,b\to\infty}\ \lim_{n\to\infty}
  \left(\frac{H(C_KP)-H(P)}{w}-2T\log D\right)
   =(2T-\rho)\log2+\log|\mathcal B|.
\]
As before, matching nested upper and lower limits are meant if the fixed-height inner limits are not separately named. In particular the full log-support charge is too large even for this same named tensor with different visible bits.

## Geometric copied lower: conditional parity despite the different read

Use a finite set of vertices of \(K\). At **every** copy of either hub apply the same invertible word-only change: use \((w_0,z_0)=(u,u+v)\) as word coordinates and Fourier transform the \(w_0\) coordinate, keeping \(z_0\) and the original hub row bits. This operation never needs a cloud roster at a hub. At a cloud copy the actual roster can control separate operations on its paired and unmatched factors.

For an unmatched slot, the original cloud record is \((w_0,z_0,j)\) at \(O\) and \((w_0+jz_0,j)\) at \(X\). Fourier-transform \(w_0,j\) at each copy of \(O\), and the observed string and \(j\) at each copy of \(X\). Write \(\omega\) for the \(w_0\) characters at origin and hub copies, \(p_X\) for the observed-string characters at \(X\), and \(\alpha_O,\beta_X\) for the sign-label characters. The original signed row factor is \((-1)^{j x_{\rm row}}\) up to its fixed scalar. Summing the original repeated \(w_0,j\) after these transforms gives precisely
\[
 \sum\omega+\sum p_X=0,\qquad
 x_{\rm row}=\sum\alpha_O+\sum\beta_X+
                       \left\langle\sum p_X,z_0\right\rangle
\]
over \(\mathbf F_2\). The second equation uses the actual repeated hub row bit and the usual \(\mathbf F_2\)-dot product. Nonzero geometric coefficients have one common magnitude. There is no uncopied row basis applied independently at replicated hubs and no local arithmetic Fourier operation.

Consequently the word marginal is a single parity on the string variables at \(O,X\) and the hub, together with a shared \(z_0\)-wire between \(O\) and the hub. Its integrated word information is the triangle width plus \(w\) for these two string registers. Conditional on **all** word labels, the row law is just a shifted binary parity with independently varying cloud characters at \(O+K,X+K\) and the same repeated row at the hub. For every cut its mutual information is at least the stationary parity's: extending the cloud interval can only add cloud-side splits or replace a formerly separated cloud/hub pair by a split. The affine shift has no effect on these counts.

For a matched factor, split the two words and their XOR name into the same \(w_0,z_0\) components. Fourier-transform the \(w_0\)-component of the name at the actual \(O,X\) copies, leaving its \(z_0\)-component. Optional duplicate full word copies at the origin may be erased before this calculation. The original uniform XOR tensor is a linear-code indicator, and its partial Fourier transform is again a constant-coefficient linear-code indicator: this follows from character orthogonality on the projected linear subspace. At any cut, uniform mutual information of a linear-code indicator equals log flattening rank, since the nonzero blocks are complete rectangles indexed by quotient cosets. Local invertible maps at the cut sites preserve this rank. Hence the paired word contribution remains the original XOR contribution, at least \((h+b+a+2w)\log D\), by the ordered support calculation (name interval and dominant hub are the two highest directional supports). The paired row is still the separate repeated equality bit.

For each cut, if \(W_L,W_R\) are the word records and \(R_L,R_R\) the row records,
\[
 I(W_L,R_L;W_R,R_R)\ \ge\
 I(W_L;W_R)+I(R_L;R_R\mid W_L,W_R);
\]
this is just the chain rule with the other conditional mutual informations nonnegative. Apply it conditional on the actual uniform roster. Thus the conditional word and shifted row computations give a simultaneous lower bound, even though the entire transformed support is **not** a product of an independent row code and word code. Keep the roster on both \(O+K\) and \(X+K\), so the additional roster mutual information is exactly \(\log|\mathcal B|\) on cuts splitting its projection interval (and is nonnegative outside). These statements give the [uniform cut lower bound](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/an-entropy-formula-for-finite-copies.md#L115-L122) on the actual copied tensor. Compact convex bodies follow by ordinary tap continuity at fixed format.

## Actual base upper, and the same-tensor relative lower

At the **un-copied** upper hub use one fixed \(B\) change of row, and at the lower hub one \(B/2\) change. In the geometric law these are invertible. They make the unmatched row the literal input label at its hub, and preserve the matched equality because \(B(B/2)^T=I\). On this canonical tensor broadcast the true row+word wires to the origin and use the known row at each endpoint to provide the actual one-bit triangles at \(X\). A temporary row tag at \(X\) has at most \(2Ta\log2\) cost. At a matched pair both literal rows agree; send the other XOR string from the origin to \(X\) at cost \(a\log d\) per pair, exactly the difference between the paired and two unpaired scores. No roster is needed at either hub; matching is imposed at the cloud. The upper is an actual tensor generation and restriction with original coefficients and one name per pair. Undo the single fixed row changes if desired; these are **not** being applied independently in the copying lower bound.

Write \(d_h=(\sqrt{h^2+a^2}-h)/2,d_b=(\sqrt{b^2+a^2}-b)/2\). The triangle/score subtraction gives the relative lower
\[
 H(C_KP)-H(P)\ \ge\
 w\big[2T\log D+(2T-\rho)\log2+\log|\mathcal B|\big]
 -\rho(d_h+d_b)\log d-2Ta\log2 .
\]
Indeed the actual base upper pays \(T(d_h+d_b)\log d\) beyond the rank/word baseline, whereas the copied conditional word lower retains \((T-\rho)(d_h+d_b)\log d\) after the score. Positive extra paired Walsh corrections have been discarded. This uses a same-source **upper** at the base, not subtraction of two lower bounds.

## Matching arithmetic upper without a free local basis change

The geometric changes \(B,B/2\) are not assumed free at the 2-place. Instead use the ordinary high-hub determinant effect on a fixed row change on these actual tensors. Here is the finite-power justification.

Let \(P_0\) be the canonical coefficient-one tensor after the row changes on the original rational, unscaled \(P\). Its centered values are uniformly bounded at both geometric and normalized local prices for \(h,b\ge2\), all \(n\) (at fixed \(T\)). The upper is the paid actual bit/prefix comparison just used, valid there on coefficient-one row labels. For a lower, the uniform cut estimate at the original sites, conditioned on the **literal** canonical rows, retains each actual unpaired triangle and paired XOR term. The row cuts between the hubs and origin recover the full row from the opposite side and cloud; each conditional row fibre has the same word count. In the uniform law, combining row recovery and the conditional word entropies pays the common centering and leaves at least the centered baseline, up to bounded fixed tags if a redundant label is removed. Undoing either fixed row matrix and undoing any fixed Smith auxiliary row change costs only a bounded scalar error in local price: clear the fixed matrix and its inverse separately. These comparisons preserve the required centered bounds, uniformly in \(n\).

Write \(R=2^T\) for the row dimension at a hub. In a scored \(p\)-fold **power** (here \(p\) denotes the power length, not the prime), restrict to one exact row-frequency vector \(q\) at the upper hub. There are polynomially many such types at fixed format, with negligible width log-cost per power. Moving the upper hub from \(h/2\) to \(h\) on this slice costs at most
\[
     (h/2)p\,\big[T\log D+H(q)\big]+o(p),
\]
by the actual row-type alphabet and the word alphabet. At the lower height the same slice is a restriction of the same original array. The uniform centered bounds therefore force \(\log R-H(q)=O(1/h)\) for types contributing to a near-maximal price at \(h\), before or after a fixed diagonal row change, uniformly in \(n\). With \(h\ge4\), this uses only heights already in the uniform range. The lower hub has the same argument with \(b\). The exact row-count scalar contribution of a diagonal change is its weighted log determinant entry sum \(\sum q_i\log|s_i|\); Pinsker's inequality shows this tends to the uniform mean \(R^{-1}\log|\det G|\) for any fixed row change \(G\), via integral Smith diagonalization. This is the finite-count implementation of the [ordinary determinant-weight argument](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/the-hub-and-word-limits-commute.md#L64-L72), using the actual uniform centered estimates just checked, not assuming it for arbitrary entangled arrays.

The averaged local determinant corrections of \(B^{\otimes T}\) and \((B/2)^{\otimes T}\) cancel. Since \(P_0\) is integral coefficient-one, its local value is dominated by its geometric value. Restoring the **one** original common denominator clearing yields
\[
  H(P)-\mathbf E P_\lambda(P)\ge \lambda(T-\rho)\log2-o_{h,b}(1)
\]
uniformly in \(n\) for the fixed roster and format. No copied local Fourier or free local Walsh basis is involved. At AP11g's fixed common body \(w=\lambda/2\), this local estimate and the true norm give the matching relative upper. The excess in the geometric lower is \(O(T/h+T/b+Ta)\), since \(\log d=O(n)\), \(a^2=O(1/n)\). This proves the claimed word-first, high-hub limit. It does not assert an exact finite local price, commute a copying derivative, or extend to a third observed cut, arbitrary incompatible frames or arbitrary signed matrices.

The [finite parity checker](../../computations/support/ap34n-swapped-bit-parity.js) independently enumerates the real signed expansion for one-bit coordinates and one, two, or three copies. The proof uses the analytic formulas for every word length and number of vertices. Independent verification of the different-bit Fourier support, coefficient-once base, and finite-power local estimate. No new Lean formalization.
