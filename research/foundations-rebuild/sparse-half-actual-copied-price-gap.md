# AP-007.34n: a true copied price gap in the sparse symmetric half Walsh fixture

The [earlier capacity calculation](copied-transfer-and-matching-capacity.md) found a missing profile tape for a specified transfer. Here the actual fully copied target and source prices separate on the same prescribed sparse, single-class Walsh fixture. Thus changing only the decoder cannot give a sublinear additive transfer there. The result is not an obstruction to changing the actor, proving a mixed determinant by another argument, or using the original all-name tensor.

## Actual source, target and padding

Use \(g=2\), \(N\) divisible by 4, \(a_i=N/2\), \(c=N/4\), \(k_i=N/2\). The source is the actual G34TRANSFER sparse roster \(\mathcal B\) with both exact prescribed marginals, and its extra ordinary lower places. The target has its actual full trial profile roster \(\mathcal X\), each profile choosing \(N/2\) upper/lower paired places per register. On either side there are \(T=gN\) slots at each hub. The source has \(\rho=gc=N/2\) matched pairs, the target \(\alpha=\sum_i a_i=N\); each actual roster term has the same total count for its own array. Use the same binary Walsh \(B\), \(J=B/2\) and actual matched identities as in the [stationary calculation](stationary-entangled-walsh-secants.md). We compare the two un-rewarded arrays, with their separately correct common integral clearing. No extra message or uncharged labels are inserted.

For the word factors use the **complete one-name tilted single-class auxiliary** at the end of [G34TRANSFER](copied-transfer-and-matching-capacity.md#optional-uniform-height-paired-input). Its actual class size is \(M\), its raw alphabet size is \(D\), and every pair in the class has exactly one selected original prefix-valid name. Thus the words of a matched pair have \(M^2\) possible pairs, not the full original all-name support. Use its exact score, with either stationary reads or the same full positive read \(X=(a,0)\), \(a=s/\sqrt n\), in the common-filtration convention. The full original words may be read at the cloud origin. At every end the original paired and ordinary word marginals are uniform on the same class. The estimates below take the word limit at fixed positive hub heights and roster size, then large \(N\) and far hubs with the body fixed. The errors after the word limit are uniform per slot as the hubs recede; the hubs cannot be moved ahead of the word limit here.

## Absolute prices on the two arrays

For either actual array write \(P_{\beta,\mathcal R}\) with \(\beta\) its fixed total pair count and \(\mathcal R\) its actual roster. Under the original one-time integral clearing its squared coefficient norm is
\[
  \log\|P_{\beta,\mathcal R}\|_F^2
   =2T\log M+(4T-3\beta)\log2+\log|\mathcal R|.
\]
For each matched pair the row identity contributes one free bit, and each unmatched row position contributes its own endpoint bit and cloud sign index. Distinct rosters are actually tagged and disjoint. Both geometric comparison and the fixed local upper below use this same signed, scored tensor. The two arrays can have different integral clearing factors; the geometric price is insensitive to the resulting nonzero constant scalar, and each local inequality uses its own actual integral norm.

At the same AP-007.11g copy body for the fixed 2-place of scale \(\lambda>0\), let \(w=\lambda/2\) be its mean-width debit. Put
\[
 L=T(h+b)(\log M+\log2)+Ta(\log M-\log D),
 \qquad
 C_{\beta,\mathcal R}
    =2T\log M+(2T-\beta)\log2+\log|\mathcal R|.
\]
For the actual scored copied price one has
\[
 L+w C_{\beta,\mathcal R}
 \ \le H(C_KP_{\beta,\mathcal R})\
 \le L+w C_{\beta,\mathcal R}+E_{\beta,\mathcal R},
\]
where one may take
\[
 E_{\beta,\mathcal R}
 \le T(d_h+d_b)\log M
    +a\bigl[\log|\mathcal R|+2(T-\beta)\log 2\bigr]
    +T\!\left[h\log\cosh\!\left(\frac{\lambda\log2}{2h}\right)
              +b\log\cosh\!\left(\frac{\lambda\log2}{2b}\right)\right],
 \qquad d_v=\frac{\sqrt{v^2+a^2}-v}{2}.
\]
In particular \(E_{\beta,\mathcal R}/N=O(1/h+1/b)+o_n(1)\) in the stated orders for the two menus. The \(a\)-debit of extending actual row and roster tags is included, not a copied fee refunded by changing the roster.

For the lower bound condition on the actual roster under the uniform support after the same **geometric-only** cloud Walsh change. The row cut computation has \(\beta\) matched row wires and \(2(T-\beta)\) unpaired parity contributions, accounting for \(w(2T-\beta)\log2\), with nonnegative curvature terms omitted. The conditional word pieces have \(2T\) full word variables in aggregate: each unpaired triangle contributes its one word and each complete one-name matched tuple has joint entropy \(2\log M\), with uniform word margins. The name together with a hub word determines its mate, and the name alone has entropy at least \(\log M\), since a fixed literal permutation name admits at most \(M\) pairs. The [common-filtration finite cut computation](common-filtration-nonstationary-walsh-secants.md) therefore gives the stated \(L\) and \(2Tw\log M\). Cuts splitting actual roster replicas give another \(w\log|\mathcal R|\). All these steps use only the number of literal matches at a fixed roster, not the common-upper-set marginal. Thus they also apply when the target roster chooses its own paired set at each register.

For the upper bound apply the same integral endpoint basis as in the stationary proof. With endpoint row support counts \(u,v\), every coefficient at every literal roster is divisible by \(2^{|u|+|v|-\beta}\) whenever the exponent is positive; matched positions contribute a debit of at most one each. The two endpoint-valued diagonal factors and an integral central map therefore bound the expected 2-place price by
\[
 L-\lambda(T-\beta)\log2+E_{\beta,\mathcal R}.
\]
At positive read heights the independent full word broadcasts and legitimate horizontal name conversion operate on the original words, with the original score and the paid horizontal row and roster tags. No Fourier operation is free at 2 in this bound. Apply the [AP-007.11g common-copy inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a3a4465c085c9b6cb3a6a70dde2363d7b17d9bf6/research/foundations-rebuild/a-common-finite-copy-in-the-height-bound.md#L16-L38) using the actual norm above. Because \(\lambda=2w\), the \(-\lambda(T-\beta)\log2\) endpoint debit gives exactly \(wC_{\beta,\mathcal R}\). This proves an absolute upper and lower on each array, rather than subtracting two lower bounds.

## Actual sparse half difference and its scope

It follows that target minus source equals, up to \(o(N)\) in the stated limits,
\[
 w\left[\log|\mathcal X|-\log|\mathcal B|-(\alpha-\rho)\log2\right].
\]
Here \(|\mathcal X|=\binom{N}{N/2}^2\). The exact full product lower marginal forces \(|\mathcal B|\ge\binom{N/2}{N/4}^2\); the actual interval-partition sparse construction has \(|\mathcal B|\le\binom{N/2}{N/4}^2+\binom{N}{N/4}-1\). Central binomial estimates give \(\log|\mathcal X|-\log|\mathcal B|=N\log2+O(1)\). Because \(\alpha-\rho=N/2\), the actual target has the larger numerical copied price by
\[
 \frac{wN}{2}\log2+o(N).
\]
Thus any claimed transfer on these *unchanged copied arrays* with additive cost \(o(N)\) would contradict their actual prices, even if it did not use the former residual decoder. This compares the specified half profiles in a Walsh fixture, not a proof that a variational optimizer necessarily chooses those profiles. A larger roster or a type-sensitive modification changes the true norm and can change the gap. For instance the full product roster has \(\log|\mathcal B|=\log\binom{N}{N/4}+2\log\binom{N/2}{N/4}\). In that different actor the leading sign reverses: the gap per slot is \(w(\tfrac12\log2-h_{\rm bin}(1/4))<0\), even though the earlier deterministic assignment method still has a positive residual rate in the half menu. This distinction separates the actual price obstruction from a bound on a particular architecture. No derivative at zero, no general signed-matrix obstruction, and no Lean rebuild are asserted. Two independent whole-array checks.

## The original prefix-valid all-name actor

There is a separate version on the **original** AP-007.34n position-permutation names, with the original optional full paired words at the cloud origin. Use the same literal per-register permutation menus and all original prefix-passing names on both arrays; changing the roster count changes the number of matched factors, not any of their prefix tests. This is the common full positive read version of the [all-name calculation](common-filtration-nonstationary-walsh-secants.md), not the separate LATIN XOR fixture.

In this version take \(M=D\) in the common leading word price. At each matched factor with retained fraction \(\gamma_n\), the actual Frobenius logarithm includes \(\log\gamma_n\), and the ordered copied lower bound loses at most \((h+b+w+a)|\log\gamma_n|\) per such factor. The local upper uses the original deterministic prefix broadcasting at cost \(O(N\log n/\sqrt n)\), keeping all original names. Both the actual norm correction and these errors vanish per slot in the word-first order at fixed \(h,b,N\). The conditional parity calculation and the 2-endpoint divisibility proof still need only the constant literal total of matches, so apply equally to the trial and the source. It follows that the same sparse half gap \((wN/2)\log2+o(N)\) holds for the entire original all-name arrays in this common-read format. [The fixed-word endpoint-rank defect](retained-walsh-endpoint-smith.md) is a reason not to take the receding-hub limit first in that version. No new determinization or arithmetic Fourier map is used.

A separate [duplicate-column construction](optimizing-half-duplicate-column-price-gap.md) makes the actual optimizing count proportions one half, while retaining a rigorously positive gap on the declared sparse roster. It uses a different rank-two scored input; it does not change the claim about this square fixture.

Conversely a [modified multitype one-name actor](multitype-copied-profile-transfer.md) recovers the actual trial profile from original type readings at every copied origin. A true geometric price-deletion estimate removes accidental coincident types, so it avoids buying a separate copied profile tape. This changes the paired support and does not restore the arithmetic balance of the fixed actors in this note.

On the unchanged complete one-name/common-read **square** actor, a [signed matching transfer](sparse-half-signed-sharp-transfer.md) now attains the nonzero leading gap. This neither removes that debit nor constructs the additional all-name fibre synchronism or transfers the cast-shifted optimizing fixture.
