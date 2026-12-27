# The original ordinary mesh: finite-stage rank gap and weighted relative index

This note gives an exact criterion for the **unshifted** relative prime sum on the original AP28P/Z anchored EX mesh. It does not evaluate the sign of any finite-stage generic rank gap. The newer offset-sublist depth rate is not used. We credit @artuskg's PR #85 for equality of the ordinary limit caps at every fixed prime and depth, AP28P/Z for the actual objects and rank bounds, and AP-006.2 for the ordinary image and saturation calculus.

## The same original receiver and two ordinary images

Use the original cofinal \(n=9\cdot3^j\), with the original physical word length, one common held product and its conditional exterior \(\theta\), both literal special leaves at \(4\omega/9,5\omega/9\), and the complete \(A_n=(a(\omega),b(\omega)]\) right read including \(B_R\). The original anchor is subtracted once on that full output. The primitive left receiver \(B=(a(0),a(\omega)]\), not \(B_R\), is fixed with \(n\). With the exact AP28Z (2) ordinary \(U_n\) and \(Z_n\), set \(E_n=F_B U_n\) and \(E_n^0=F_B Z_n\). Thus \(E_n^0\subseteq E_n\); the former increases and the latter decreases when refining the cofinal mesh. The residual contains no auxiliary right read and no independent local gauge.

At a prime \(p\) and depth \(h\ge1\), write \(\bar X\) for the actual image of the **ordinary** local tower \(X_p\) in \(B/p^hB\). Let \(g_n=r(E_n)-r(E_n^0)\ge0\), \(d_{n,p,h}=\ell_p(\bar E_n/\bar E_n^0)\), and \(\delta_{X;p,h}=h\,r(X)-\ell_p(\bar X)\). The quotient here is of ambient images, not the intrinsic reduction of \(E_n/E_n^0\). In particular we do not commute ordinary kernels with ambient reduction or solve equations freshly. The exact length identity from the ordinary companion is
\[
  d_{n,p,h}=h\,g_n+\delta_{E_n^0;p,h}-\delta_{E_n;p,h}.                 \tag{1}
\]

Each of the two ordinary images at a **fixed** \(n\) has individually finite weighted full saturation charge. For clarity, form its presentation separately on the actual named cuts. For each donor in its own \(T(s_i)\), use the existing two terminal half-cut predicates (with equal variable copies if needed), and impose the literal earlier overlap zero by writing \(z_i=l_i+r_i\), with \(l_i\) in the genuine prefix below or at the left endpoint and \(r_i\) in the genuine suffix strictly above the right endpoint. Use respectively the successor or coincident endpoints of AP28Z (2). The equation expresses the true earlier primitive direct split, not merely a vanishing restricted coordinate on a smaller interval. The fixed \(\theta\) guards stay on the same held product, whose exterior is normalized once. Finally split \(\sum_i z_i=l+y+r\) in the true earlier frame with \(y\in B\) and the two genuine outside bands. Output \(y\). This is a fixed finite system of integral equality rows \(A\) on an elementary direct sum \(D\) with integral output row \(g\). The ordinary homogeneous kernel \(J=D\cap\ker A\) is interpreted primitively, and the original ordinary image is \(g\Lambda_p J\) rather than the pure enlargement \(\Lambda_p(gJ)\). AP-006.2 (8), (11) reduces its saturation charge to the prefix \([A;g]\) bound in (5). In particular \(\sum_p\log p\,\delta_{X;p,\infty}<\infty\) for \(X=E_n,E_n^0\), with each capped deficit at most its full deficit. We do not assert a constant independent of \(n\) for either fixed-format presentation.

## Dichotomy

**If \(g_n>0\) at a finite stage,** for every \(h\ge1\), \(\sum_p(\log p)d_{n,p,h}=\infty\). Indeed, (1) on finite prime sets gives the lower bound \(h g_n\sum_{p\in F}\log p-\sum_p(\log p)\delta_{E_n;p,\infty}\). Exhausting primes makes this lower bound diverge. Thus the finite-stage divergence parameter is the generic gap, rather than a conclusion that torsion escapes toward some large prime. The signed, rank-subtracted difference in (1) remains a separate observable.

**If \(g_{n_0}=0\) for one finite cofinal stage,** then all later stages are rank-exact by nesting. The four ordinary endpoint modules of each later stage lie between \(L=E_{n_0}^0\) and \(E_{n_0}\). They all have the same pure hull \(H\) in \(B\): at each prime, pure inclusions of equal generic rank are equal in the measured category. Put \(T_p=H_p/L_p\). Its weighted total \(\sum_p(\log p)\ell_p(T_p)\) is finite by the charge of \(L\) just proved. For any intermediate \(X\), purity of \(H_p\) in \(B\) identifies its ambient capped deficit with the intrinsic quotient-cokernel length \(\ell_p((H_p/X_p)/p^h(H_p/X_p))\). This does **not** make \(X\) pure in \(B\).

Now \(D_{n,p}:=\ell_p((E_n)_p/(E_n^0)_p)\) is finite and \(0\le d_{n,p,h}\le D_{n,p}\le\ell_p(T_p)\). The quotient map \(H_p/(E_n^0)_p\to H_p/(E_n)_p\) induces a surjection on multiplication images, so (1) at \(g_n=0\) and exact lengths give
\[
  0\le D_{n,p}-d_{n,p,h}
     =\ell_p\!\big(p^h(H_p/(E_n^0)_p)\big)
        -\ell_p\!\big(p^h(H_p/(E_n)_p)\big)
     \le\ell_p(p^hT_p).                                               \tag{2}
\]
The right tail tends to zero at each \(p\) by the measured prime-depth exhaustion theorem; finite measured length has not been replaced by a discrete annihilator bound. The weighted sum of tails tends to zero by domination by the one fixed summable family \((\log p)\ell_p(T_p)\). For fixed \(h\), #85 gives \(d_{n,p,h}\to0\) for each \(p\), so with the same domination the weighted sum of \(d_{n,p,h}\) tends to zero. First choose \(h\) large in (2), and then let \(n\to\infty\). It follows that
\[
       \sum_p(\log p)\,D_{n,p}\longrightarrow0 .
\]
This also bounds varying caps on that branch. No interchange of a growing presentation with the all-prime sum was used.

Hence the unshifted prime sum is finite at a finite stage exactly when \(g_n=0\) there. Either this occurs at some finite stage and the later weighted relative index tends to zero even uncapped, or no finite stage is rank-exact and at every finite stage the sum at each positive cap is infinite. AP28Z gives the true nonnegative prefix-grade rank differences and their \(C\omega/n\) upper bound, not a finite \(g_n\) evaluation. Testing exact equality of the generic prefix grades on the actual held exterior is now the necessary decision on this observable. Equality of the two limit towers alone does not establish a finite rank-exact stage.

## Limits and replay

This result is for the original anchored ordinary **relative** image \(E_n/E_n^0\) in \(B\). It neither bounds the individual indices of the common limit nor resolves the genuinely rank-zero moving CT/CQ/CS projected-stripe residues behind the older whole-head credits. It asserts no unconditional torsion estimate, no full weighted rank-subtracted sum, no physical \(W\) estimate, no new metric, no unrestricted real-and-prime determinant/sign. The fresh widths and today's depth-rate proof are distinct.

The companion checker is synthetic and exact: it enumerates all nested subgroup pairs of \(\mathbb Z/p^2\oplus\mathbb Z/p\) for \(p=2,3\) and checks (2) with ambient reduction, including discrepancies from the intrinsic quotient cap. An elementary two-row free-lattice control also checks (1) with a positive generic gap at primes inside and outside finite torsion support. Neither test evaluates any native rank or prime/depth tail. From the repository root, run `node computations/original-mesh-rank-gap-and-weighted-relative-index/check.js | diff -u computations/original-mesh-rank-gap-and-weighted-relative-index/output.json -`.

## Immutable inputs

- [AP28P](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8a5fb8610f0f665df8ef5489a705a2e05a1e8b9d/research/foundations-rebuild/reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md#L45-L71), blob `5a23da033de7cac4931ddfb7aa85b0c71ffe4df2`: Same whole anchor A_n, complete B_R, actual left residual B.
- [AP28Z](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8a5fb8610f0f665df8ef5489a705a2e05a1e8b9d/research/foundations-rebuild/no-generic-collapse-in-the-native-four-strip-mesh.md#L7-L111), blob `f12afe40570711ce4543ed4509912ceb28a08ebb`: Originally nested ordinary cofinal meshes, literal ambient images, generic prefix grades and their upper bound.
- [AP28Z-ordinary-companion](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8a5fb8610f0f665df8ef5489a705a2e05a1e8b9d/research/foundations-rebuild/high-precision-ordinary-mesh-cap-transfer.md#L7-L68), blob `c6dc6aa76765f048eac987cf8da509fea61e3581`: Per-head graph presentation and the signed ambient-deficit identity.
- [Artuskg-PR85](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8a5fb8610f0f665df8ef5489a705a2e05a1e8b9d/research/foundations-rebuild/native-ordinary-mesh-limits.md#L160-L165), blob `af07434404131d770f0345536493c3997fad0b1f`: Equality of original ordinary limit caps at each fixed prime and depth, not finite-stage rank exactness.
- [AP-006.2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8a5fb8610f0f665df8ef5489a705a2e05a1e8b9d/research/intrinsic-comparison/geometry-from-prime-power-tests.md#L125-L155), blob `e866031754f1ee54a05b34506185534e38e58f00`: (5), (8), (11): finite weighted charge on a fixed-format ordinary image and reconstruction.
- [torsion-filtration](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8a5fb8610f0f665df8ef5489a705a2e05a1e8b9d/research/intrinsic-comparison/torsion-prime-depth-filtration.md#L7-L22), blob `8881162515f49a85163577df5026fb40096f245f`: Measured local multiplication-cokernel exhaustion; no discrete finite-prime-support hypothesis.
