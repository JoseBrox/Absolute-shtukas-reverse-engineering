# AP-007.34n · A nonstationary signed Walsh-roster copying limit

The [stationary same-tensor calculation](stationary-entangled-walsh-secants.md) extends to an actual positive horizontal read, when **every** ordinary direction reads the same full word at that endpoint. This is a relative gain for the same nonstationary signed matching tensor with its actual original prefix-valid, all-name support. A final section also treats common partial/multiple positive reads. It does not treat incompatible frame-dependent readings.

## Actual format and two-sided estimate

Fix the stationary Walsh-pivot matching roster of the companion, with \(g\) registers, \(N\) slots for each; let \(T=gN\) and \(\rho=gc\) be the total number of slots and matched pairs respectively. Use original binary word alphabets \(D=2^{bn}\) with a fixed number of bits per letter and full readings at \(O,U,L\) as appropriate to the upper and lower factors. Put the **same positive original read** \(X=(a,0)\), \(a=s/\sqrt n\) with \(s>0\) fixed, on every \(b\)-bit column. An unmatched factor reads its full word there. A matched AP-007.34n paired factor records the actual name at \(O,X\) and the two words at the hubs; take the optional full words at the origin. Keep the actual prefix-passing names and their literal \(y=\pi_zx\) support. In this case the reading has \(k=b\) observed bits, so a common prefix of \(a_n=O(\log n)\) bits at \(O,X\), together with \(x,y\), uniquely decodes each retained name. Denote the actual retained fraction by \(\gamma_n\to1\), as in the [original conversion](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L355-L409). No selection of a different one-name word-pair support is needed for this version.

Use the actual roster attached to the cloud and its original sign/column labels. Clear the common \(2^{-g(N-c)}\) coefficient factor once, as in the stationary companion. The result is a nonzero integral placed tensor \(P\), with a single common score \(-Ta\log D\): each paired word has score \(-a\log D\), and each unmatched upper or lower word has score \(-a\log D/2\). The score is subtracted once per original term in every copying or local comparison. Its **unscored integral** squared Frobenius norm is
\[
  \log\|P\|_F^2
   = 2T\log D+\rho\log\gamma_n+(4T-3\rho)\log2+\log|\mathcal B|.
\]
Indeed each matched word support has exactly \(\gamma_nD^2\) retained original pairs \((x,z)\), including separate names when they are retained; all unmatched word choices are free. The cloud roster is disjoint and the normalized Walsh signs are unchanged.

For the common AP-007.11g body \(K\) at the fixed 2-place scale \(\lambda>0\), \(w=W(K)=\lambda/2\), the actual finite difference obeys
\[
\begin{split}
 \lim_{h,b_0\to\infty}\ \lim_{n\to\infty}
 \left(\frac{H(C_KP)-H(P)}{w}-2T\log D\right)
   &=(2T-\rho)\log2+\log|\mathcal B| .
\end{split}
\]
The inner limit may be read as matching upper and lower limits after the stated outer limit; no finite-height convergence of the local samples is needed. The cloud read moves by the original \(s/\sqrt n\), not by setting \(s=0\). At fixed \(h,b_0\), the proof gives a two-sided estimate with explicit errors below. The hub limit is taken **after** the word limit. This also applies along the original word ultrafilter.

## Base upper from actual original words, not from a lower-bound subtraction

Let \(H_{\rm row}=T(h+b_0)\log2\), the exact un-copied row value at the stationary cloud. Build this signed row core at \(O\). Send its actual roster and any unmatched cloud sign/column-record bits needed at \(X\) from \(O\), at cost at most \(a(\log|\mathcal B|+2(T-\rho)\log2)\). Now broadcast every ordered word independently on its own \(O,X,\) upper or lower hub triangle. This gives both full words for every matched pair at **both** \(O,X\), with the genuine roster at those sites. Thus they can locally select the matched roles without giving the roster to either hub. Give one shared \(a_n\)-bit prefix across \(O,X\) for each paired factor, decode the same actual \(z\) at both sites and keep the term exactly when it passes the actual original tests. A fixed retained \((x,z)\) has exactly one such prefix; each prefix at fixed \(x,y\) selects at most one retained \(z\). Erase the unused word copies. These are deterministic integral maps or restrictions, with one occurrence of every original retained coefficient and the original signed row tensor; the prefix does not remain as a new independent output factor.

For \(H_0>0\) define \(d_{H_0}=\tfrac12(\sqrt{H_0^2+a^2}-H_0)\) and \(\delta=d_h+d_{b_0}\). The two triangle widths are \(h+a/2+d_h,\ b_0+a/2+d_{b_0}\). The common original score cancels \(Ta\log D\) exactly. With
\[
  B_0=H_{\rm row}+T(h+b_0)\log D+a\log|\mathcal B|,
  \qquad
  e=T\delta\log D+2(T-\rho)a\log2+\rho a a_n\log2 ,
\]
this gives \(H(P)\le B_0+e\). At the local place use precisely the same maps starting from the actual stationary local row tensor, not its geometric value. If \(\Gamma_{\rm row}=H_{\rm row}-\mathbf E P_\lambda(\text{stationary row})\), then \(\mathbf E P_\lambda(P)\le B_0+e-\Gamma_{\rm row}\). All row operations in this upper bound are integral operations or the valued endpoint wire factors of the stationary companion, never a cloud Fourier change at the 2-place.

## Copied lower and arithmetic upper on the same integral tensor

For the geometric lower bound on \(C_KP\), discard only redundant copies of the unmatched cloud sign bits at \(X+K\); all are kept at \(O+K\). Keep the roster on both \(O+K,X+K\), and apply the actual conditional parity transform at \(O+K\) from the stationary calculation. This is a lower estimate for the actual original copied tensor, not an arithmetic operation or a replacement of the norm in AP11g.

Condition on a roster choice in the uniform supported law. The parity-row contribution is the stationary conditional one, with added \((2T-\rho)w\log2\) except for the nonnegative Walsh interval corrections. Each unmatched word is now a literal triangle wire; compared with un-copied length its additional width is \(a/2+d_h+w\) or \(a/2+d_{b_0}+w\). For each matched word the two largest directional supports are its name on \([O,X]+K\) and the dominant hub on its \(K\)-translate. In either order their joint entropy is \(\log(\gamma_n D^2)\); the leading marginal is at least \(\log D+\log\gamma_n\) because fixing either the name or a hub word leaves at most \(D\) terms. The [uniform ordered-entropy lower bound](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/an-entropy-formula-for-finite-copies.md#L115-L122) then gives the paired contribution at least \((h+b_0+a+2w)\log D-(h+b_0+a+w)|\log\gamma_n|\). Optional origin words may be dropped for this lower bound, but not from the source availability needed for the previous upper bound.

Cuts splitting actual roster copies contribute \(\log|\mathcal B|\) of additional mutual information over the projected interval of \([O,X]+K\); elsewhere any extra roster term is nonnegative, which suffices. Integrating gives \((a+w)\log|\mathcal B|\). This does **not** assume that the full matched/unmatched word marginal is uniform independent of the roster after prefix trimming.

Consequently, dropping nonnegative curvature and Walsh terms, with \(e_\gamma=\rho(h+b_0+a+w)|\log\gamma_n|\) and
\[
 C=2T\log D+(2T-\rho)\log2+\log|\mathcal B|,
\]
one obtains \(H(C_KP)\ge B_0+w C-e_\gamma\). The very same lower calculation at \(K=\{0\}\) gives \(H(P)\ge B_0-e_{\gamma,0}\) with \(e_{\gamma,0}=\rho(h+b_0+a)|\log\gamma_n|\). This non-copied lower retains the genuinely horizontal word reads; erasing them would lose the leading score. Combine it with the actual local upper to get
\[
 H(P)-\mathbf E P_\lambda(P)
   \ge \Gamma_{\rm row}-e-e_{\gamma,0}.
\]
AP11g uses this same integral \(P\), with the displayed actual Frobenius count. The stationary integral endpoint divisibility estimate for \(\Gamma_{\rm row}\) now bounds the copied gain above by \(wC+e+e_{\gamma,0}\) plus the stationary \(O_\lambda(T/h+T/b_0)\) error (discarding the favorable \(w\rho\log\gamma_n\)). The geometric lower for the gain is \(wC-e-e_\gamma\), using the explicit **upper** for \(H(P)\), not subtracting two lower bounds.

For fixed \(h,b_0,N\) the prefix error is \(O(N\log n/\sqrt n)\) and the roster/sign-tap error is \(O(N/\sqrt n)\) in a fixed roster format; \(\gamma_n\to1\) at the original rate. The only possible retained word-length error at this order is \(T\delta\log D=O(N/h+N/b_0)\), which then vanishes in the hub limit. This proves the claimed finite-copy comparison and the sequential limit. The strict gap to the full-support charge persists, because the actual unscored integral coefficient count has \(2(T-\rho)\log2\) more than \(C\) in the limit. No arithmetic Fourier map, change of original signs or name multiplicities, or differentiation at zero was used.

## Several actual readings with a common filtration

The same proof permits partial positive reads, provided all columns in each register use the **same ordered letterwise filtration and the same weights**. In the fixed common \(b\)-bit frame, let each whole bit string of log-size \(L_\nu=n\log2\) end at its own position \(x_\nu=s_\nu/\sqrt n\ge0\), \(a=\max_\nu x_\nu>0\). Put
\[
  A=\sum_\nu x_\nu L_\nu,\quad
  \mathcal D=\sum_\nu
   \tfrac12\bigl(\sqrt{h^2+x_\nu^2}-h+\sqrt{b_0^2+x_\nu^2}-b_0\bigr)L_\nu .
\]
This includes a two-bit example with one bit retained at a positive site and the other only at zero, and actual multiple positive breakpoints. The two ordinary scores together are \(-A\) and a paired score is \(-a\log D\). The total score is the common constant \(-(T-\rho)A-\rho a\log D\).

For the un-copied upper, independently broadcast every original bit string along its own \(O,x_\nu,\) hub triangle, for every physical slot, regardless of the roster. Both word observations at each successive breakpoint are then the literal observed projections in the original prefix rule. At \(O\) locally expand each pair over its **actual** retained names, exactly as in the original AP-007.34n conversion; send the required prefixes along the actual successive horizontal intervals and decode at each site of the original convention. The one retained name determines all its prefix assignments and survives once. The horizontal prefix upper is \(a\log D-A+O(a a_n\log2)\) per matched pair. This is an upper on the **un-copied** array and does not posit free copied prefix synchronization. Unmatched independent bit triangles consume \(A+\mathcal D\) in excess of their two hub lengths. The original common score therefore cancels the leading triangle and prefix cost, leaving exactly the replacement \(T\delta\log D\rightsquigarrow T\mathcal D\) in the preceding upper error. Keep actual column/roster tags throughout the ordered cloud; these costs do not require a hub to see the roster.

For the copied lower, the matched name still has only the required origin and farthest supports, with the original retained names and coefficient count; its entropy estimate is unchanged. For unmatched words use their independent actual bit triangles, not a simultaneous transformation of incompatible frame alphabets. The score cancellation leaves \((T-\rho)\mathcal D\ge0\) in the base lower. All roster sites lie in \([O,X]+K\); retaining its endpoints gives the same positive roster term, and dropping nonnegative outside contributions is valid even if prefix trimming makes one hub marginal roster-dependent. Now \(\mathcal D=O(1/h+1/b_0)\), and the rest of the comparison is unchanged. This establishes the same relative limit with common partial or multiple nonzero reads. Separate column frames are also harmless when they determine the **same** nested wire observations and are related by actual local recodings at those sites. Arbitrary differing observed filtrations are not covered.

The construction permits a fixed number of registers and their literal bounded-format matching roster. It does not cover varying incompatible horizontal filtrations across columns, reads needing different frame-dependent selection at the hub, or an arbitrary nonstationary signed matrix. In particular it is not the unrestricted mixed determinant sign. Independent geometric support, original-prefix, and local-integral audits; no Lean rebuild.
