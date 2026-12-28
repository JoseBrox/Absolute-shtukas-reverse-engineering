# Padding before copying a sparse common-word comparison

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Construction and coefficient accounting by the Astra 6.2 Ultra native-bridge worker, checked independently by the Callens-audit worker and the maintainer.

A copied sparse factor has too few tuples to reproduce the original middle copy slope directly. The second-choice comparison can restore that slope by inserting an independent label **before** copying. This changes neither the unreplicated scored value nor the original physical hub words. The additional squared norm is then of precisely the original second-choice size, rather than an exponential factor on all the ordinary columns.

## Fixed-fibre restriction on post-copy padding

Fix one actual tagged input \(i\), one retained pair of physical hub words and a lower coefficient row with nonzero \(B_{\alpha i}\). Take two distinct generic translated origins. In the original signed conversion all cloud labels on this fixed fibre have been determined. Without an already shared varying label, independent maps at the two origins can produce at most a rank-one tensor in any new padding indices. Copying an origin padding vector \(\sum_t a_t e_t\), using its coefficient once, instead gives \(\sum_t a_t e_t\otimes e_t\), of rank the number of nonzero \(a_t\)'s. Thus the two operations do not commute. Several distinct tagged input terms can supply additional rank for a fixed combination; that does not prove a conversion that must also work after selecting a single original upper input. This is a fixed-fibre obstruction, not a general no-go for sharing across columns.

## Use the second-choice comparison before making copies

Use the [almost-full sparse word factor][relay] \(Y_\chi\) with origin records and coefficients exactly as in its proof. The physical mask \(\chi(x,y)\) is common to all four matched reading profiles. The original signed map [AP34k, Eq. key][key] works on that support: at a common origin, test \(\chi\) on the actual two words, keep the same state records, and retain the original input tag for matching before the cloud erasure. At an observed tap the actual paired reading decodes the retained state. On a stationary arm the state is sent from the origin with cost at most \(\epsilon\log m\), paid by the target sparse-factor score (the paired one-positive-bit debit, not the stationary source debit) \(\epsilon n\log2\). The signed block \((0,Y_\chi,CY_\chi)^{\mathsf T}\) has the same literal cloud records as the old negative block. This comparison is before copying.

Take the original [second-choice format][second], with first block \((RA,JA,CJA)^{\mathsf T}\), middle block \((0,Y_\chi,0)^{\mathsf T}\), and unchanged competing block. At the middle block's origin only, add an independent label with \(L\) values with coefficient one; keep every other term at a distinguished label zero. Creation and selection of label zero are legal unit-entry same-site local maps before copying, with unchanged scores, so the resulting unreplicated scored value agrees with the unpadded second-choice array. The coefficient from each original term is used once.

After copying, the middle factor is literally \(C_{\mathcal K}Y_\chi\) times the common \(L\)-valued label recorded at every translated origin. That label is not created by a post-copy map. Its value is exactly \(w\log L\), \(w=W(\mathcal K)\), by the common-tag direct sum rule. The original second-choice type selection keeps \(j\) middle columns and \(j\) middle rows and removes the remaining \(JA\) entries; all ordinary slots retain label zero. No choice of a new subset \(Q\) is necessary. A converted signed branch is not being moved across the copies in this version.

## Copy slope and the actual squared norm

Write \(K\) for the actual number of \(Y_\chi\) tuples and \(D=8^n\). Choose \(L=\lceil D^2/K\rceil\). Then \(KL/D^2\to1\), since \(K/D^2\to0\). The [copied sparse price][copy] together with the actual origin tag gives the middle factor copy term \(w\log(KL)\) up to the stated \(O(n^{-2})\) error at fixed base heights. In particular it restores \(2w\log D\) in the required limit, independently of copy-body width in the existing fixed-width comparison.

With the original coefficient matrices \(P,C,J,U,B\) and middle row count \(r\), the actual squared Frobenius norm is
\[
  D^2(\|P\|_F^2+\|CJ\|_F^2+\|U\|_F^2)\|B\|_F^2 + KLr.
\]
Distinct column tags, hub words and actual origin labels index distinct entries. Normalizing by \(D^2\) now gives the original second-choice budget \((\|P\|_F^2+\|CJ\|_F^2+\|U\|_F^2)\|B\|_F^2+r+o(1)\). This pads only the middle term, not every ordinary block. The ordinary \(E\otimes F\) slots remain literal products.

One can instead preserve the signed original-column conversion after copying by expanding the origin labels of the old \(-CY_\chi\) block and of the ordinary first block only on matched input tags \(i=j\) and pairs accepted by \(\chi\). In converted slots keep the shared label; in unconverted slots select label zero. The same coefficient cancellation then holds for each surviving label. Besides replacing the middle mass by \(KL\|C\|_F^2\), this adds the exact ordinary mass
\[
 (L-1)K\sum_i(\|Pe_i\|^2+\|CJe_i\|^2)\|Be_i\|^2.
\]
This more expensive repair is not needed in the second-choice comparison. For a finite check on the actual two-letter three-state fixture, \(D=64,K=192,L=22\). With \(B=(1,1),R=(1,-1),J=(1,0),C=U=(1)\), the second-choice squared Frobenius mass is \(45{,}184=10D^2+KL\), and the signed local conversion on every retained physical pair gives the designated middle row. A separate exact signed replay of the more expensive repair checked 4,224 matched pair/label sums and 61,312 distinct nonzero coefficient slots.

## The arithmetic comparison on this literal frame group

For clarity, fix a single group of the AP34k input system. Each matched pair uses one of the four original observations at the common positive tap, or the stationary profile; the opposite keeps the same original physical word convention and reverses the shift. Other competing columns and the coefficient matrices obey the original AP34k rank and integrality hypotheses. Take equal hub heights \(h\) and row score \(c=0\). No nonuniform choice of trimming by row is used. When reversing the hubs use the transposed retained relation and the same state read from the reversed ordered pair.

In this setting the AP34k second-choice arithmetic bound extends to the specified incompatible frames:
\[
 2\sum_{p\in S}\log p
   \left(\frac{\Delta_p\mathcal E}{N}
        +\left(\frac1r-\frac1N\right)\Delta_pF\right)
 \le
 \log\frac{K_0-\|C\|_F^2+r}{Nr}+\rho\log r,\qquad
 \rho=r/N ,
\]
where \(K_0\), \(N,r,\mathcal E,F,\Delta_p\) are the original AP34k coefficient budget, ranks, arrays and local differences. In particular there is no subset-selection entropy term.

**Centered baseline.** The signed sparse conversion above is available for either sign, for an already-applied upper row map, and in the geometric and each local sample value. Its only extra cloud-tag cost tends to zero at fixed format; the stationary state wire is paid by the target sparse-factor score, not by a debit on the stationary input. The coefficient-one bounds on \(Y_\chi\) use the same local-map, diagonal, tap, and copying rules in both kinds of value. They give \(2h\log(rD)-o_n(1)\) after the score, with a deterministic error independent of the local sample. Consequently in the [complementary-row and joint comparison][center] one may replace the Latin \(Y\) by this \(Y_\chi\): the lower estimate for \(Z(Y;f)\) is unchanged up to \(o_n(1)\), and the reverse complementary comparison uses the transposed conversion with the same score. Both signed triangular comparisons remain literal on the same origin and tap records. Their two squeezes give the original limiting centered value \(V(\mathcal E)-V(F)\), first taking the word limit at fixed \(h\) and then \(h\to\infty\), geometric and after finite-place expectation. No ordinary \(G\otimes F\) product is masked. The padded second-choice array has this same unreplicated limit by selection of label zero, inverse to unit insertion in the value comparison.

**Copy and arithmetic bounds.** In the direct middle type keep the originally printed ordinary copied estimates and the original lower-hub type-label correction. In the middle use the copied sparse word price, the row identity worth \((2h+w)\log r\), and the independent origin-label price \(w\log L\). Since \(\log(KL)=2\log D+o_n(1)\), this is the original middle lower bound up to the vanishing word error, uniformly over bounded copy widths. The second-choice type hence has the original copied gain with no \(\mathrm h_s(\rho)\) cost. Its normalized Frobenius mass was computed above. Apply the [same finite-copy arithmetic comparison][second] at width \(w=(2\sum_{p\in S}\log p)^{-1}\) for nonempty \(S\). The copy gain cancels \(2\log D\); the unreplicated normalization yields \((\Delta_p\mathcal E-\Delta_pF)/N+\Delta_pF/r\), exactly as in the original corollary. All score operations were applied before taking these limits and no shear was moved to a copy. The empty \(S\) case follows from the same original nonnegativity argument.

This extends this particular arithmetic comparison, not the sharp AP34a mixed-real price, an identification with an original marked carrier, or a method for arbitrary differing frame profiles.

## Extension to fixed balanced binary single readings

The four named observations are not needed for this version of the comparison. Fix a finite family of balanced maps \(f_i:Q\to\{0,1\}\) on the same physical alphabet \(Q\cong\{0,1\}^b\); the maps need not be affinely related. In each matched profile use one positive literal reading string \(f_i^{\,n}\) at site \(s_i/\sqrt n\) and retain the whole word at the origin. Stationary inputs have \(s_i=0\). Put \(M=\max_i s_i\). Keep the original equal heights, paired opposite shifts, one group, ordinary binary-frame competing arrays and matrix hypotheses.

One family of position permutations works for all these maps: every \(f_i^{\,n}\) commutes with the position permutations, and balance makes its string uniform on independent uniform letters. In the [same trimming proof][relay], replace the factor four in the union bound by the fixed number of readings. The \(2^n/\operatorname{poly}(n)\) surviving states and the \(1-o(1)\) per-state coverage therefore still hold with exact literal decoders. No common affine frame is needed. A balanced map can also be completed to a binary letter frame by enumerating the two equal-size fibres; this keeps the original ordinary-frame hypotheses rather than asserting them for arbitrary competing arrays.

At the actual tap \(s_i/\sqrt n\), the state is already readable from the retained matched pair. At the origin it is readable from the complete pair throughout the construction. Extending it to \(M/\sqrt n\) costs at most
\[
  \frac{M-s_i}{\sqrt n}\log m .
\]
This is at most \((M-s_i)n\log2/\sqrt n\), exactly the available source-to-target score decrease. By the [original paired input-score convention][inputscore], the matched input's paired score is \(-s_i n\log2/\sqrt n\); move to the common factor's target score \(-M n\log2/\sqrt n\) while making this tap. For a stationary input the source paired score is zero and the whole wire is paid by that target decrease. These are same translated records and one shared coefficient array; the tap bound after copying has the same width difference by Minkowski additivity, although the second-choice construction does not need a copied conversion.

All remaining signed, transposed, unreplicated centered, and pre-copy-padded arguments above are then unchanged. Thus the same second-choice arithmetic bound applies to this finite family of single positive balanced binary strings at possibly different sites, not just the four displayed readings or a common positive site. The family of readings and the letter alphabet are fixed before the limit.

At the word-copy level, the construction also works for balanced maps to a fixed \(d\)-ary alphabet from a common physical alphabet of size \(d^b\). For typical \(d\)-symbol counts at distance \(O(\sqrt{n\log n})\) from uniform, the multinomial type size is \(d^n/\operatorname{poly}(n)\): the entropy loss is \(O(\log n)\) at fixed \(d\), and the multinomial type prefactor is polynomial. The same collision trimming gives \(n\log d-O(\log n)\) state log-size and pays the target debit \(Mn\log d/\sqrt n\) up to \(o(1)\). This is a word-level statement in the stated copy-and-map axioms. The displayed arithmetic comparison for a different letter base additionally needs the ordinary centered-volume/copy premises for that base; the binary proofs are not simply cited as \(d\)-ary results.

This extension still needs exactly the indicated single-positive-string profile. A general input with several positive readings can have a larger source debit and additional site constraints; it is not covered by this argument.

[inputscore]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L187-L200

[center]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L510-L585

[relay]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/82e9d279bed5b558d7ef9f601daae4b11565c81f/research/foundations-rebuild/audits/almost-full-shared-word-tap-at-original-score.md
[copy]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17fbd0083676221a60afa13a01d7ed5d5266d41d/research/foundations-rebuild/audits/copied-price-of-the-sparse-common-word-factor.md
[key]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L474-L508
[second]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L749-L805
