# Weighted moments of the rank-subtracted ordinary mesh

On the original AP28P/Z anchored EX mesh, the whole **signed, generic-rank-subtracted ordinary** cap discrepancy has a uniform weighted square bound over all primes. Higher weighted moments vanish at fixed cap. The same bound holds uniformly after projection by any retained common pure hull, and at a fixed such hull the removed cap contribution has weighted first moment tending to zero. This last assertion does not make the remaining projected discrepancy summable uniformly in the mesh. No assertion here bounds the physical \(W\) torsion.

## Original inputs and the signed observable

Keep the original cofinal \(n=9\cdot3^j\), one held product with its actual exterior residual, fixed word length, both special leaves \(4\omega/9,5\omega/9\), and the entire rightmost anchor \(A_n\) including the whole \(B_R\). Subtract the anchor once as in AP28P; no projected comparison below reconstructs or gauges it. In the actual primitive residual \(B=(a(0),a(\omega)]\), use AP28Z’s ordinary images \(X=E_n=F_B U_n\) and \(L_n^0=E_n^0=F_B Z_n\). These are respectively the \(n\) genuine successor donors and \(n+1\) actual coincident-head donors. The lower \(E_n^0\) increases, the upper \(E_n\) decreases, and \(E_n^0\subseteq E_n\). Let \(g_n=r(E_n)-r(E_n^0)\). Choose \(a=A\omega\) from a common valid width constant in the cited AP28Z and #83 inequalities; \(0\le g_n\le a/n\).

At a prime \(p\) and integer cap \(h\ge1\) let \(\bar X\) be the actual ordinary image in \(B/p^h B\), not a direct fresh solution. Set
\[
  \delta_X=h\,r(X)-\ell_{p,h}(\bar X),\qquad
  d=\ell_{p,h}(\bar E_n/\bar E_n^0),\qquad
  e=d-hg_n=\delta_{E_n^0}-\delta_{E_n}.
\]
The last equality is the exact comparison of lengths of the nested ambient images. In particular \(e\) is signed and cannot be substituted for an unsigned relative torsion length. Nor can \(d\) be replaced by the own reduction of \(E_n/E_n^0\).

Two separate input estimates are used:

1. AP28AB §2 compiles each of the **actual \(B\)-images**, before any primitive-hull exterior. Each source uses the real two terminal names and the two earlier halves cutting off its **whole** zero interval. The compiler shares one actual \(B\)-observer split and one set of \(G\) fixed held-guard equalities; the unchanged guard projection is applied to every donor on the same held product, not counted or tensored again at each donor. Its \(2\ell+3+G\) rows and \(4\ell+4+G\) columns, and the regularized shared Gram determinant, give the weighted full-deficit cost
\[
 J_G(\ell)=\tfrac12\log\!\big(2^G11^{\ell-1}[11(3G+17)+6\ell(G+5)]\big)
              +\tfrac{6\ell+7+2G}{2}\log2.
\]
The actual sums \(E_n,E_n^0\) are charged \(J_G(n),J_G(n+1)\), respectively. These bounds hold at the observed caps as well. In AP28AB’s notation,
\[
 C_G=\tfrac12\!\big(\log11+1+(3G+13)\log2+\log[11(3G+17)+6(G+5)]\big),
 \qquad J_G(\ell)\le C_G\ell .
\]
This is the actual finite-format charge, not AP28AB’s *different* weak-square bound on a primitive-hull exterior.
2. The finite-mesh estimate in @artuskg’s #83 integration, at \(\tau=0\), gives
\[
 \sum_p(\log p)(d-2ah/n)_+^2\le 2ah(1+1/n)M,
\]
where \(M\) is the uniform full weighted charge of a single genuine coincident-head graph. This is a shifted one-sided estimate; it does not already bound the unshifted signed comparison.

## The unshifted square

Put \(\lambda=ah/n,\ \gamma=h g_n\), and \(y=e_+,\ z=e_-\), so \(0\le\gamma\le\lambda\). Then
\[
 y\le\delta_{E_n^0},\quad z\le\delta_{E_n},\quad z\le\gamma,
 \quad (y-(2\lambda-\gamma))_+=(d-2\lambda)_+ .
\]
For \(u,b\ge0\), the elementary inequality \(u^2\le (u-b)_+^2+2bu\) follows on the two halves \(u\le b\), \(u\ge b\). Here \(b=2\lambda-\gamma\ge0\). Also \(z^2\le\gamma z\). Summing each nonnegative term first over finite prime sets and then exhausting all primes yields
\[
 \begin{split}
 \sum_p(\log p)|e|^2
 &\le 2ah(1+1/n)M+2(2\lambda-\gamma)J_G(n+1)+\gamma J_G(n)\\
 &\le 2ah(1+1/n)(M+2C_G).                                      \tag{1}
 \end{split}
\]
For the last inequality, the two nonnegative multipliers permit the separate linear estimates, giving \(C_G[4\lambda(n+1)-\gamma(n+2)]\le4\lambda C_G(n+1)\). This bounds both signs, including the near-floor contribution absent from the shifted estimate. The case \(a=0\) is included: the two charge arguments give zero.

## The exact retained-hull comparison

For any cofinal \(m\le n\) let \(P_m=\widehat{E_m^0}\) be the actual primitive hull in the same \(B\), and \(\pi_m:B\to B/P_m\). Both original modules contain \(E_m^0\), so their generic rank gap remains \(g_n\) on taking the **actual, unsaturated** projected images. Purity identifies the cap kernel of \(B\to B/P_m\) with \(\bar P_m\). For \(X=E_n,E_n^0\), the cap image of \(\pi_m X\) is the actual image of \(\bar X\) with kernel \(\bar X\cap\bar P_m\), whence
\[
 \delta_{\pi_m X}=\delta_X-hr(P_m)+\ell_{p,h}(\bar X\cap\bar P_m)
                  \le\delta_X .
\]
This uses powers of \(p\) in the ambient of a pure quotient, not exactness of intrinsic reduction on \(E_n/E_n^0\). Write \(d^{(m)}\) for the corresponding nested cap image quotient length and \(e^{(m)}=d^{(m)}-\gamma\). Exact additivity gives
\[
 e-e^{(m)}=d-d^{(m)}=c_{n,m;p,h}
 =\ell_{p,h}\!\left(\frac{\bar E_n\cap\bar P_m}
                         {\bar E_n^0\cap\bar P_m}\right),
 \quad 0\le c_{n,m;p,h}\le\min(d,\delta_{E_m^0;p,\infty}).          \tag{2}
\]
The denominator contains the cap of \(E_m^0\), so the latter inequality also follows directly by bounding the numerator by the cap of the hull. The individual projected deficits are no larger, and \(0\le d^{(m)}\le d\). Therefore the proof of (1) gives **the same right-hand side for \(e^{(m)}\)** uniformly in all retained \(m\le n\), even if \(m\) moves.

## Consequences at fixed, growing and arbitrarily normalized depth

For \(\beta>2\), use the pointwise inequality
\[
 \sum_p(\log p)|e|^\beta\le
       (\sup_p|e|)^{\beta-2}\sum_p(\log p)|e|^2 .
\]
It applies equally to \(e^{(m)}\). At every cap, both absolute values are at most \(\max(d,\gamma)\). By #85 and the #83 consequence recorded in its integration, \(\eta_n=\max(g_n,\sup_{p,h\ge1}d_{n,p,h}/h)\to0\). Thus (1) proves, for either observable and uniformly in retained \(m\),
\[
 \sup_{h\ge1} h^{1-\beta}\sum_p(\log p)|e|^\beta
     \le 2a(1+1/n)(M+2C_G)\eta_n^{\beta-2}\longrightarrow0.       \tag{3}
\]
In particular the unnormalized strong weighted \(\beta\)-moment tends to zero at each fixed \(h\). This normalized assertion is not unnormalized vanishing at all growing depths. The *public* offset-sublist estimate gives \(d \le \max(n^{-1/8}, O(\sqrt{h/\log n}))\) uniformly in primes for \(1\le h\le\log_2 n\), with constants from its (2). In that range \(\gamma\le ah/n\). Hence unnormalized \(\beta\)-moment vanishing also holds whenever \(h=h_n=o((\log n)^{(\beta-2)/\beta})\): the positive terms in the bound are proportional to \(h_n n^{-(\beta-2)/8}\) and \(h_n^{\beta/2}(\log n)^{-(\beta-2)/2}\), both tending to zero. None of these statements proves square-moment vanishing, or an \(\ell^1(\log p)\) bound independent of \(n\).

There is a genuine weighted \(\ell^1\) disappearance result for precisely the core removed in (2). Fix \(m\) and keep \(h\) fixed, or allow \(1\le h\le H_n\) with \(H_n=o(\log n)\). For fixed cap, #85 gives pointwise \(d\to0\); for the stated growing caps the public offset-sublist bound gives \(\sup_{p,1\le h\le H_n}d\to0\). For a finite prime set \(F\), (2) bounds the weighted core by
\[
   \sum_{p\in F}(\log p)d_{n,p,h}
     + \sum_{p\notin F}(\log p)\delta_{E_m^0;p,\infty}.
\]
Take \(F\) large using the fixed full charge of \(E_m^0\), then take \(n\) large, uniformly in the indicated cap range. This proves \(\sum_p(\log p)c_{n,m;p,h}\to0\).

There is also a non-effective choice of a moving retained hull with this property. Enumerate \(m_j=9\cdot3^j\). Choose increasing cofinal thresholds \(N_j\ge m_j\) so that for every \(n\ge N_j\) the last weighted core is at most \(2^{-j}\) for \(m=m_j\) and every \(1\le h\le H_n\). Existence follows from the fixed-\(m_j\) limit just proved. Set \(m(n)=m_j\) on \(N_j\le n<N_{j+1}\) and use any retained \(m\le n\) for the finite initial segment. Then \(m(n)\to\infty\) and (2) shows the original and projected signed discrepancies differ by a vanishing weighted first moment in this cap range. This is a localization only: no rate or prescribed speed of \(m(n)\) has been proved, since the finite-prime tails of the separate fixed hulls were not evaluated. The projected complement might still carry a nonvanishing weighted first moment.

## Scope, exact controls, and sources

The observable is \(e=d-hg_n\) on the original ordinary left residual with the complete original \(B_R\) preserved. This does not evaluate \(g_n\), the full weighted deficit of the common limit, or the genuinely rank-zero CT/CQ/CS projected-stripe residues behind their two whole-head credits. We have not identified those connector torsion terms with \(e\), its projected remainder, or the positive part of either. There is no physical \(W\) bound, unrestricted mixed determinant sign, or common metric claim.

A standalone synthetic checker verifies the exact shifted-to-unshifted scalar inequality and the genuine ambient-cap projection and signs on small integer lattices with one pure line. It performs 10,500 admissible scalar checks and 216 ambient projection checks. It does not evaluate native local measures. From the repository root, run `node computations/original-mesh-signed-weighted-moments/check.js | diff -u computations/original-mesh-signed-weighted-moments/output.json -`.

- [AP28P](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/76bcd80f9218261b873254494e3839908af0e7e2/research/foundations-rebuild/reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md#L45-L71), blob `5a23da033de7cac4931ddfb7aa85b0c71ffe4df2`: Original whole anchor, complete B_R, true left residual.
- [AP28Z](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/76bcd80f9218261b873254494e3839908af0e7e2/research/foundations-rebuild/no-generic-collapse-in-the-native-four-strip-mesh.md#L7-L80), blob `f12afe40570711ce4543ed4509912ceb28a08ebb`: Actual ordinary mesh and pure left receiver; generic width.
- [AP28Z ordinary transfer](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/76bcd80f9218261b873254494e3839908af0e7e2/research/foundations-rebuild/high-precision-ordinary-mesh-cap-transfer.md#L55-L61), blob `c6dc6aa76765f048eac987cf8da509fea61e3581`: Actual rank-subtracted ambient identity.
- [AP28AB](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/76bcd80f9218261b873254494e3839908af0e7e2/research/foundations-rebuild/all-prime-moments-for-the-actual-primitive-hull-exterior.md#L24-L55), blob `eb137c57f629f3246e3834b49a0482a5903fd77a`: Uniform guard compiler for the two actual ordinary sums, righthand full charge J_g, linear C_g.
- [Artuskg PR #83](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/76bcd80f9218261b873254494e3839908af0e7e2/research/foundations-rebuild/ordinary-mesh-depth-profile.md#L131-L136), blob `27084dc8a15a712e37677288cf45e13dacf21c18`: Finite-mesh shifted square at τ=0.
- [Artuskg PR #85](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/76bcd80f9218261b873254494e3839908af0e7e2/research/foundations-rebuild/native-ordinary-mesh-limits.md#L160-L188), blob `af07434404131d770f0345536493c3997fad0b1f`: Same ordinary cap equality and uniform-in-prime-and-depth normalized convergence.
- [Public offset-sublist rate](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/76bcd80f9218261b873254494e3839908af0e7e2/research/foundations-rebuild/depth-rate-for-the-native-ordinary-mesh.md), blob `ae66b440e525668d86cf0ed45f6794b8d869fa25`: Estimate (2), same original finite-mesh ambient cap and quantitative growing-cap rate.
