# AP-007.34k: the price of synchronizing the PR #94 name

The [common-word construction][pr] can branch over several permutation names at each origin. Its second copy argument needs no coordination among those branches. For the first copying attempt, retaining the very same name across separated translates costs a logarithmic amount, within the natural route that fixes the hub words and pays for a shared auxiliary. There is a matching construction at leading order. This neither disproves the first copying inequality by other methods nor upgrades the second-choice result to the first one.

## The forced amount of conditional information

Let \(q=2^b\ge2\) be the original physical alphabet size, \(D=q^n\), and take the literal retained set of the permutation-name construction, \(G\subseteq\Omega^n\times[D]\). It has density \(p_n=|G|/D^2\) tending to one. For a retained pair \((x,z)\) write \(y=\pi_zx\) and
\[
 F_{xy}=\{z:(x,z)\in G,\;\pi_zx=y\}.
\]
The two hub words have the same physical type. A type class has size \(B_T=n!/\prod_c T_c!\). Balancing the counts maximizes this size; Stirling gives \(B_{\max}\le C_q D/n^{(q-1)/2}\). Consequently the possible pairs \((x,y)\) number at most \(\sum_T B_T^2\le D B_{\max}\). On the uniform retained law \(Z\mid (X,Y)\) is uniform on the literal fibre. Hence
\[
 \mathbb E_G\log|F_{XY}|=H(Z\mid X,Y)
   \ge \tfrac{q-1}{2}\log n+\log p_n-\log C_q .
\]
This handles repeated permutations as distinct names, as they must be in the actual tensor. It is not a Latin-square obstruction.

Fix one pair of hub words and one matched row/tag with nonzero coefficient. For a cloud-only conversion the hub values do not change. At the translated origins the required retained tensor has the exact diagonal on the common name, not independent sums over the fibre. Its price after projecting to two extremal translate origins is \(w\log|F_{xy}|\) for a segment of length \(w>0\). For general compact \(K\) the same lower bound with \(w=W(K)\) follows by the original-site cut bound on the translated common record; diameter or a single segment need not account for all of \(W(K)\). The return record at the terminal cloud site only makes the exact common-name width larger. After fixing the original row and hub words, the unconverted input is scalar with deterministic tags. For any independent auxiliary used by integral cloud maps, contraction and multiplicativity therefore require at least
\[
 w\log|F_{xy}|-(s_{\rm in}-s_{\rm out})
\]
of auxiliary price. This statement even allows a scored auxiliary; the available score debit is displayed explicitly and cannot be presumed exhausted. There is a legal fully read input with all \(s_{ij}=M_g\); it has zero such debit. Additional frames with different readings can occur in the same fixed group. On that input the conditional synchronization cost is at least \(\tfrac{q-1}{2}w\log n-O(w)\) on some actual fibre, and in expectation over the retained pairs.

## The middle-row branch of the original first attempt

In the [actual array][array], the original \(-CY\) column vanishes on the middle rows; only \(JA\) is there before conversion. Projecting one copied converted slot to its middle row commutes with the stipulated cloud-only maps. The old column therefore cannot lend a shared name to that projected branch, regardless of the signed cancellation on the lower rows. On fixing a matched fully read tag and the actual two hub words, that branch is just the deterministic input above, but its prescribed output is the common-name diagonal. The standard scalar block \(B=(1,1)\), \(R=(1,-1)\), \(J=(1,0)\), \(C=(1)\) realizes this test with a fully read live first input and any additional allowed second frame. If one leaves a fixed finite set of original tags rather than conditioning one, their price only provides a fixed-alphabet allowance, not a growing decoded name. The same restriction can be made in a tensor-power division into old and new slots; each selected converted middle slot has no old branch on that row.

This is why the conditional charge is present on the specified first copying route, not merely on an artificially isolated \(Y\) tensor. It is not a bound for transformations that change upper rows after copying, mix hub-word blocks, use a correlated auxiliary already carrying the missing name in the surviving branch, or replace the permutation coupling. Nor does an unconditional comparison of bare input and target prices prove it: on a fully read row the independent two full words can have enough unconditional price to dominate the target while lacking the specific correlated name after those words are fixed.

A different shortcut, keeping at most one name per hub pair, has density at most \(C_q n^{-(q-1)/2}\). For its standalone tensor \(Y'\), the original two hub wires and the original terminal-name debit give the \(2h\log D\) word-price upper before copying. The [support upper bound for copies][copy-upper] adds at most \(w\log|G'|\). Hence this thinning cannot give the same unaltered standalone copied lower bound (W) at fixed positive \(w\): the bound loses at least \(\tfrac{q-1}{2}w\log n-O(w)\). This does not say a thin tensor loses the base volume identity; it fails the stated copied support target.

## A paid repair with the same leading toll

In the random list of the proof of [PR #94][pr] retain the original prefix-good pairs and also reject pairs in type-\(T\) fibres of load greater than
\[
 L_T=\lceil 2D/B_T+10\rceil .
\]
Conditional on the word \(x\) and the permutation at the chosen name \(z\), the number of names taking \(x\) to \(\pi_zx\) is \(1+\operatorname{Bin}(D-1,1/B_T)\). Since \(D/B_T\ge c_q n^{(q-1)/2}\), Chernoff gives a probability \(\exp(-c'_q n^{(q-1)/2})\) for the new defect, uniform in type. This is a bound on the fraction of bad **pairs**, not a union bound over all possible fibres. Combining it with all the fixed prefix tests and taking one favorable realization gives the same density \(1-O_A(n^{-A})\). On that set use the common lexicographic rank of a name in \(F_{xy}\), in an alphabet of size \(L_T\). Every translated origin sees the same \(x,y\), hence the same fibre and rank table. A single shared rank label on the translated origins produces the exact common diagonal. Given the name at the origins, the old score pays the inter-breakpoint prefix taps as in the original construction, with excess \(O(\log n/\sqrt n)\). Since the label is a shared index on \(K\), not a separate transmission per translate, its price at type \(T\) is \(w\log L_T\).

The type-average toll is sharp to its leading coefficient. In the unconditioned uniform law, \(\log L_T=-\log\Pr(T)+O(1)\). Also \(H(T)=\tfrac{q-1}{2}\log n+O_q(1)\): the lower follows from the largest type mass, and the upper from the \(q-1\) binomial counts (a discrete variable of variance \(O(n)\) has entropy at most \(\tfrac12\log n+O(1)\), by adding an independent uniform unit interval before using the Gaussian entropy bound). Conditioning to the retained set changes the expectation of the \(O_q(n)\)-bounded \(\log L_T\) by \(O(n^{1-A})\). Thus the retained average \(\nu_n=\mathbb E_G\log L_T\) has the same leading coefficient with an \(O(1)\) error. This is mean information, not by itself a code for the exact first copied comparison.

There is a robust shared-label repair without an averaging guard. Before constructing either the old or the converted \(Y\), restrict to physical word types whose counts differ from \(n/q\) by at most \(\sqrt{C n\log\log n}\), for sufficiently large fixed \(C\). Their uniform probability tends to one by the binomial tail bound. Stirling and Taylor expansion of the type entropy, uniformly in this window, give
\[
  D/B_T\le n^{(q-1)/2}(\log n)^{O_q(1)}.
\]
Together with the previous fibre and prefix trimming, the single common retained set therefore has density \(1-o(1)\) and a single alphabet of size \(H_n\) for the ranks, with
\[
 \log H_n\le \tfrac{q-1}{2}\log n+O_q(\log\log n).
\]
The two appearances of \(Y\) use the same trimmed set. For the [first-copy slot selection][first], budget one rank shared across all translated origins in each selected converted slot, padding the label to \(j\) slots if the converted subset has fewer than \(j\). There is no final type test and every old/new division is supplied for every surviving original word tuple. Each required converted rank list has exactly one valid shared label, including zero padding. After erasing it, the two identical signed terms still cancel as in the original array. The trimmed density contributes \(o_n(1)\) to the cut-based price at fixed \(h,w\), but the added synchronization price itself is \(\rho w\log H_n\) per tensor copy.

It is tempting to replace this uniform budget by an average mixed-radix budget and test only the final middle-row slots \(J\). That is not valid: before cancellation the desired old/new column set \(D\) and actual middle-row set \(J\) need not coincide. With two slots and \(j=1\), let \(D\) have a type above budget and the other slot an acceptable type. The old \(-CY\) branch in the first slot can supply an output row while an unconverted \(JA\) in the second supplies the middle row. A guard on \(J\) alone passes although the matching converted term of \(D\) is missing. This is a genuine surviving coefficient, not eliminated by the row count. The uniform trim avoids that trap. A joint guard checking the actual column set before cancellation would require its own charged construction.

The resulting conversion pays the sharp leading \(\rho w(q-1)\log n/2\) term, with an \(O_q(\rho w\log\log n)\) upper excess, on the stated conditioned route. It preserves the leading \(O(n)\) word term, but the toll is not \(o_n(1)\) at fixed \(K\). The original first-choice inequality could still use a route mixing hub blocks, a construction not based on position-permutation types, or a deduction in which this charge cancels. No such deduction is proved here. The [finite replay][checker] independently checks lexicographic ranks with repeated names on 4,096 pair-name terms, 57,344 budgeted division tests, and the explicit wrong-guard pattern.

[pr]: ../../checkpoints/AP007-one-word-tensor-for-arbitrary-binary-frames.md
[copy-upper]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a1131bffe3238ccf5fcfaff5fac3e1703c71dcb7/research/foundations-rebuild/directional-symmetries-and-the-full-cost-of-group-products.md#L26-L34
[array]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d160840fe0a5663bd130b07898895d5bbb45e5d4/research/foundations-rebuild/print/equations-on-copied-words.tex#L275-L299
[first]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d160840fe0a5663bd130b07898895d5bbb45e5d4/research/foundations-rebuild/print/equations-on-copied-words.tex#L667-L721
[checker]: ../../computations/support/common-word-first-copy-synchronization.js
