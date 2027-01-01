# AP-007 · Actual contact for two different maps with a retained second row

This is a scoped extension of [j22's different-map character intersection](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4db065b66c27b80f2c06a8c73405438146a1eb2b/research/foundations-rebuild/print/reduction-of-digit-filtrations-at-a-fixed-prime.tex#L1910-L1959) and the earlier [one-period clipped actual contact](AP-007-j22-actual-contact-on-one-period.md). It uses the actual source lattice pairing, not equality inferred from a residue intersection.

## A mixed two-row inequality

Use the source split-residue hypotheses, one common period $(t,pt]$, and a finite named original tuple containing $L,D$ jointly uniform modulo $p^nR$. For clarity the shear argument may be stated with the source’s Frobenius-separated hypothesis; j22's one-period centrality is the substitute for its independent-cancellation step under pairwise residue separation, as in the one-period note. Keep the two actual rows $(L+p^kD,D)$ on the right, with $1\le k\le n$, and the actual row $L$ on the left. Let $a,c,f$ be the profiles for those right and left rows respectively, decreasing in the zero-based digit index $i$, with at most $n$ digits per row in that period. All comparisons are on the same marked actors; auxiliary variables used below are restored and eliminated. For the arithmetic of the exponent $k$ we use the rational prime $p$, not an ambient ramified uniformizer.

At fixed sheet and $\mu$, put $(Ta)_i=\max(a_{i+1},a_i-\mu,0)$, interpreting out-of-range entries as zero. Define
\[
 a^\#_i=\min\!\left(a_i,\min_{0\le s\le\min(i,k)}
          \{c_{i-s}+(k-s)\mu\}\right),\qquad
 a^{\rm cap}_i=\begin{cases}
 a_i&i<k,\\
 \min(a_i,c_{i-k})&i\ge k.
 \end{cases}
\]
Writing $Y=\zeta_a(L+p^kD)\dotplus\zeta_c(D)$ for the actual full-norm paired reading, we have
\[
 \sum_{j,i}\int f_{j,i}a^\#_{j,i}\,\frac{d\mu}{\mu}
 \ \le\ \beta_v(\zeta_f(L),Y)\
 \le\ \sum_{j,i}\int f_{j,i}a^{\rm cap}_{j,i}\,\frac{d\mu}{\mu}.
\]
Thus equality holds wherever the weighted gap is zero, including the chain case below. Keeping a second nonzero right row allows exact contact beyond the first $k$ digits. For instance take $c_i=C\mu$ on the first $n$ digits with $C>0$, and $a_i=c_i+(k-i)_+\mu$ there. When $n>k$ and the left has weights past $k$, those weights contribute to the exact mixed pairing.

## Upper bound: the actual residue graph

At positive thresholds of left, first-right and second-right depth $d_f,d_a,d_c$, the two right character rows generate the restrictions of $(1,p^k),(0,1)$ with the indicated powers of $p$. To meet the left character row, the first coordinate must lie in both depth subgroups and its $p^k$-multiple must be cancellable by the second-right row. The length is precisely $\min(d_f,d_a,k+d_c)$. This calculation is in the actual common tuple and the same Frobenius phase in both lists; it is not intersection from marginal dimensions. Layer-cake integration yields $a^{\rm cap}$ and [the source residue upper bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L286-L305) gives the inequality.

## Lower bound: iterate actual shears without changing the retained marks

First suppose $a\ge c$ and $T^k a\le c$. The profiles
\[
 a^{(r)}=\max(c,T^r a),\qquad 0\le r\le k,
\]
are an adjacent staircase: they are decreasing with $r$; adjacent profiles interlace in the digit index and their differences are at most $\mu$. This follows from preservation of maxima by $T$, $T c\le c$, and $a_{i+1}\le (Ta)_i$. Assign these profiles to $L,T_1,\ldots,T_{k-1},D$, with fresh independent uniform actors $T_\nu$ at the intermediate positions, enlarging the original finite pattern in the same ambient sample space without changing $L,D$. Each adjacent elementary shear $I\pm pE_{r,r+1}$ preserves the whole right pairing class, by the [source small-gap shear](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Shear.lean#L252-L298). For the plus sign apply the minus sign statement to the already sheared pair and reverse the equality. Every word is unimodular modulo $p^n$, so full joint residue uniformity holds at each step. Spectators form the same actual remaining tuple. Their cross pairings vanish for each of the two adjacent-pair versions both generically and after actual reduction, by common-period full norm and j22's marked directness. Apply [preserved addition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L262-L273) against those spectators; no reassociation of an arbitrary cone sum is used.

For $k=1$ the adjacent source shear is already the desired move. For $k\ge 2$ the matrix commutator $[I+pE_{0,1},I+p^{k-1}E_{1,k}]$ is $I+p^kE_{0,k}$. Induct in the suffix to express this move by the above adjacent shears; the word restores every intermediate actor and keeps $D$ unchanged. Then [cancel each fresh actor](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L66-L110) with its true conditional uniformity relative to the original tuple and other remaining auxiliaries. This proves equality of the whole right pairing classes of $(L,D)$ and $(L+p^kD,D)$ under the chain condition. On the former tuple, the generic and reduced pairing with the original left reading are both $\langle f,a\rangle$; hence this is the actual pairing. The conclusion depends on retaining the right $D$ profile. It does not give unaccompanied periodicity for $a$ beyond its staircase.

For arbitrary $a,c$, iteration of $T$ gives the displayed $a^\#$, the maximal profile bounded by $a$ for which $T^k a^\#\le c$. To apply the preceding chain use the subprofile pair $(a^\#,c')$ with $c'=\min(c,a^\#)$. We have $T^k a^\#\le c'$ since $T$ never raises a decreasing profile. Right monotonicity on the product algebra, by the pairwise-separation replay in the [one-period note](AP-007-j22-actual-contact-on-one-period.md), transfers the lower bound from this subprofile back to the full right tuple. A single separator for the original algebra need not separate the product. This step does not claim that the full tuple has the clipped tuple's pairing class. The formula applies with separate sheet weights in the stated framework.

## Physical interpretation and scope

In the unmodified chain case the same right pairing class controls *all actual left step witnesses* in the source ultrapower. If some actual stage indicators of bounded normalized rank kept a nonvanishing normalized contact discrepancy, choose one at each offending outer stage. The sequence represents a left test in the [whole source ultrapower](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/Defs.lean#L131-L139), contradicting equality of the right classes. The zero means of the centered digit points then give the same uniform statement for the lengths of projected weighted joins via the [stage identity](AP-007-top-polygon-weighted-join-transfer.md). In finite-free stages a simultaneous relative Smith basis of the two full Rees lattices gives a further literal comparison: test the span of positive relative exponents and the span of negative relative exponents separately. The two quotients over their common intersection are $o(h)$ in source length units along the source hyperfilter at $h=k!$, after the inner adic limit. This does not claim equality of projected submodules. No such basis is assumed in the abstract source.

A second scoped test applies when both original row lists admit a common $p$-unit, profile-compatible Smith chart on the one tuple, fixed at coefficient depth $n$ rather than varying with the physical stage. In that chart suppose the active right rows have the exact form $A'_{\sigma(j)}+p^{k_j}T_j$ with common $k_j$ on all named sheets, distinct matched left rows $A'_{\sigma(j)}$, and a primitive $p$-unit transverse completion modulo $p^n$. Use the actual Smith exponents capped at $n$; at $k_j=n$ no transverse slot is needed. The upper graph length for a matched pair is then the minimum of its two threshold depths and $k_j$. For the lower bound clip the matched profiles to $\min(b_{j,i},(k_j-i)_+\mu)$ on the actual right tuple, and give any $k_j=0$ transverse rows zero weight in this lower test (keep them in the original upper graph). Replace the positive-depth clipped right rows one at a time by their actual matched left rows modulo $p^{k_j}$. Each replaced row agrees modulo $p$, so the full fixed row list stays surjective modulo $p$ and therefore modulo $p^n$ by the primitive $p$-unit condition. The named truncated residues also agree pointwise. Preserved grouped addition gives the lower sum without an associativity assumption. Equality follows whenever the left-weighted clipping loss vanishes. The row changes must preserve profiles (e.g. changes inside equal-profile blocks); a $p$-unit Smith operation by itself need not do that. This is not a blanket claim that arbitrary weighted matrices admit that chart.

This gives a genuinely different-map subcase and quantitative candidate bounds, not unrestricted equality for all different matrices or their ambient Gram data. No Lean replay is asserted. The commutator words and profile recurrence were checked separately from the source proofs.
