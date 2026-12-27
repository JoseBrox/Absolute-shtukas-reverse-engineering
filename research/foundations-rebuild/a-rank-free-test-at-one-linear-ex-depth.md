# A rank-free finite-window test at one linear EX depth

**Absolute Shtukas · Original marked lattices.** Prime 3. Proof and replay by the Astra 6.2 Ultra depth-rate worker, independently verified by the prime-tail worker. Use two genuine nested regular meshes and six raw image lengths in one high window. Their combination tests the actual projected saturation at effective depth \(n\), without measuring a generic rank, a primitive enlargement of a moving image, or the limiting group. A single linear-depth schedule along the cofinal meshes suffices to test whether the full residual tends to zero at prime 3. No value of the six lengths is supplied here.

## 1. One original diagram, two row lists

Use the original unstrengthened EX chart at base \(1531885579f2417ced366e55a14adaecd42443ff\): the same fixed word length, one common physical exterior and its actual residual \(\theta\), both totals, both real special leaves at \(4\omega/9,5\omega/9\), all three signed rows, the complete \(A_R=(a(\omega),b(\omega)]\), and its entire \(B_R\). Write \(D=H_{\rm ear}=B\oplus A_R\), \(C=F_DT(\omega)\), \(M=F_DT_{\rm thin}\), \(P=\bigcap_d X_d=\bigvee_d L_d\), and \(F_d=C+X_d\), \(F_\infty=C+P\). Here \(X_d,L_d\) are the original ordinary left meshes, and \(M\) is the different, literal thin simultaneous floor. In the actual pure quotient \(U=B/\widehat P^{\,B}\), the original projected saturation is \(T_{d,3}=(\widehat V_d^{\,U}/V_d)_3\), \(V_d=\pi_{\widehat P}X_d\). For all effective integer depths \(t\ge0\), let
\[
 c_d(t)=\ell_3(T_{d,3}[3^t]),\qquad \mathfrak r_d=r(X_d)-r(P).
\]
The preceding linear-depth paper gives \(0\le\mathfrak r_d\le a/d\), \(a=C_{\rm AP28Z}\omega\), a mesh-uniform bound \(W_3\) for the full length of \(T_{d,3}\), and
\[
 e_d=\sup_{t\ge0}|t\mathfrak r_d-\{w_t(F_d)-w_t(F_\infty)\}-c_d(t)|\longrightarrow0.
\tag{1}
\]
Here \(w_t\) is length of ordinary ambient reduction in \(D\), \(w_0=0\). The error is at most \(\varepsilon_d/\log 3\) from that paper's (5), using absolute depth \(t+1\) and subtracting the one paid rank layer \(\mathfrak r_d\). Its (8) provides \(\sup_d\ell_3(3^{Kd}T_{d,3})\le\Gamma(K)/\log3\), \(\Gamma(K)\to0\).

Choose genuine cofinal mesh \(n=9\cdot3^s\), high prime depth \(N\ge n^2\), and the largest genuine cofinal mesh \(m\le\sqrt N\). Then \(n\mid m\), \(m\ge n\), and \(m>\sqrt N/3\). Use just the established primitive source list \(D_m^{\rm raw}\) and its constraint rows \(A_m\) for all regular heads. The reading is \(b=x\). The common root has \(x,x'\), their actual equality and guards. Each head contributes \(z_i,z'_i,l_i,r_i\), the actual \(z_i-z'_i\) and \(x-z_i-l_i-r_i\) rows, and its own \(z_i\)-guard copies. On the very same list let \(A_n\) keep all root rows and the entire block of each actual head at index \(i(m/n)\), \(0\le i\le n\). Its \(a,b,f,e\) endpoints and guard names are exactly those of the genuine \(n\)-mesh, including the last head at \(\omega\). An omitted head has no column used in the remaining rows or in \(b\); its columns are free dummies and can be dropped without changing the image or read. Thus this row selection is the actual \(n\)-comparator, not transport through a differently marked exterior. The leaves and bridge tests are accounted for by the original exact paid split; the ordinary floor \(M\) and common null term do not change.

At cap \(3^N\), for \(d=n,m\) and \(0\le t\le N\) define the following paired raw image reads:
\[
 R_{d,t}=w_N\bigl([A_d;3^{\,N-t}b]D_m^{\rm raw}\bigr)-
         w_N\bigl(A_dD_m^{\rm raw}\bigr).
\tag{2}
\]
The lengths on the right are measured raw images at the single high cap, not ranks or saturation deficits. Project the stacked image onto the constraint image. Its ordinary finite-level kernel is exactly the multiplied output \(3^{N-t}b\ker((A_d)_N)\). The primitive multiplication-layer isometry identifies its length with the genuine image of that high solution in effective cap \(t\); this is not a new kernel formed at cap \(t\). No determinant bound for the large coefficient \(3^{N-t}\) is used.

The last actual head equation at \(\omega\) forces the entire \(A_R\) read of each high output to lie in the true primitive \(T(\omega)\) marginal; \(C\subseteq F_d\) gives the reverse inclusion. Thus both raw profiles and both ordinary profiles have exactly the same entire \(A_R\) marginal at both target caps, including original \(B_R\). This is equality of marginals, not of all fibers. The literal integral \(i(x)=(x,2x,0)\), \(\xi i=1\), gives \(Q_d=S_{\rm null}\oplus 3i(F_d)\) and \(S=S_{\rm null}\oplus3i(M)\). Multiplication by \(3i\) embeds the effective \(t\)-cap into the actual absolute cap \(t+1\). This includes \(t=N\), absolute \(N+1\); the common absolute \(S_{\rm null}\) cancels rather than being constructed from depth \(N\). The exact ordinary floor is still the actual reduction of the thin-band image and cancels in the difference of the two quotients over it. No finite residue is divided by \(3\) and no own cap of an arbitrary quotient is identified with an ambient cap.

## 2. A directed certificate with no generic-rank read

Use any \(1\le j\le N\), with the one paid layer accounted for by the actual two absolute depths \(j+1,N+1\). Form the rank-free number
\[
 \mathcal L_{n,m,N}(j)
  =\frac{j}{N}\,(R_{n,N}-R_{m,N})-(R_{n,j}-R_{m,j}).
\tag{3}
\]
It uses six distinct raw image weights in (2), since the constraint image for each \(d\) is reused at the two caps. Their common input list and high modulus do not make them one unlabeled aggregate measurement.

For the minimal actual \(A_d\) (delete dummy columns before pricing), let
\[
 \mathcal C(A_d)=\tfrac12\log\det(I+A_dA_d^{\mathsf T})
             +\tfrac12(\#\mathrm{rows}+\#\mathrm{columns})\log2.
\]
The established sparse budget is \(O_g(d+1)\), with \(g\) the fixed true number of guards. Set
\[
 S_{n,m,N}(j)
 =(1+j/N)(e_n+e_m)+\frac{j}{N\log3}\{\mathcal C(A_n)+\mathcal C(A_m)\}.
\]
Then the following enclosure holds in unweighted prime-3 length:
\[
 \boxed{\quad -S_{n,m,N}(j)-a j/m-(j/N)W_3
 \ \le\ \mathcal L_{n,m,N}(j)-c_n(j)
 \ \le\ S_{n,m,N}(j).\quad}
\tag{4}
\]

To prove it, put \(f_d(v)=v\,r(A_dD_m^{\rm raw})-w_v(A_dD_m^{\rm raw})\). For a primitive input the excess of the kernel at raw depth \(N\), reduced to \(t\), over the reduced true ordinary kernel is exactly \(f_d(N)-f_d(N-t)\): the reduction kernel on the fresh kernel is the \(3^t\) image of the fresh kernel at \(N-t\). Reading \(b\) only contracts excess. The raw difference is therefore
\[
  0\le R_{d,t}-w_t(F_d)
      \le f_d(N)-f_d(N-t)
      \le (t/N)\mathcal C(A_d)/\log3,
\]
by AP-006.2 discrete concavity of \(f_d\) with \(f_d(0)=0\) and the matrix price. Thus subtracting the lower-cap raw error from \(j/N\) times the high-cap raw error takes a difference of two numbers in the *same* interval \([0,(j/N)\mathcal C(A_d)/\log3]\), not twice the budget. This applies also at \(t=N\), where the high solution is fresh but its excess is priced.

The ordinary difference \(w_t(F_n)-w_t(F_m)\) is the quotient length of the two nested ambient reductions in \(D/3^t D\), equivalent to the corresponding absolute signed ambient difference. It is not assumed to be the own cap of the abstract quotient \(F_n/F_m\). Apply (1) at \(t=j,N\) to this difference; the actual rank difference cancels in (3) because the lengths come from the *effective* flat depths. The ordinary form of (3) is
\[
 \{c_n(j)-(j/N)c_n(N)\}-\{c_m(j)-(j/N)c_m(N)\}
\]
up to \((1+j/N)(e_n+e_m)\). Each \(c_d\) is nondecreasing and discretely concave with \(c_d(0)=0\): by finite full length and multiplication,
\[
 c_d(t)=\ell_3(T_{d,3}/3^tT_{d,3}),
\]
whose successive layers are decreasing in length via the surjections induced by multiplication by \(3\). In particular \(0\le c_m(j)-(j/N)c_m(N)\le c_m(j)\le aj/m\) by the true rank bound on the own cap of the hull. Also \(0\le (j/N)c_n(N)\le(j/N)W_3\). Combining these bounds proves both directions of (4), without asserting concavity of a difference of raw images.

## 3. One fixed linear depth decides the prime-3 residual

Now fix \(j=n\), and let \(N/n^2\to\infty\), for example the integer depth \(N=n^2\lceil\log_3 n\rceil^2\). The actual cofinal choice \(m>\sqrt N/3\) gives \(a n/m=O(n/\sqrt N)\), and the sum of raw errors is also \(O_g(n/\sqrt N)\). Terms from (1) tend to zero independently of queried depths, and \(nW_3/N\to0\). Thus \(\mathcal L_{n,m,N}(n)=c_n(n)+o(1)\). The same error tends to zero uniformly for every \(1\le j\le b_{\max}n\) with fixed finite positive numerical constant \(b_{\max}\) and \(j\le N\). At \(N=n^2\) the choice \(m=n\) gives zero test identically; \(N\ge n^2\) is just an admissible finite schedule, not the vanishing-error condition.

There is no need to test every fixed multiple of \(n\). For integer \(K\ge1\), concavity gives \(c_n(Kn)\le K c_n(n)\). The established upper intrinsic tail at depth \(Kn\) therefore gives
\[
 c_n(n)\le\ell_3(T_{n,3})
 \le K c_n(n)+\Gamma(K)/\log3.
\]
Consequently the six-weight test at \(j=n\) tends to zero if and only if the full original projected saturation at prime 3 tends to zero. First choose fixed \(K\) using \(\Gamma(K)\), and only then pass along the actual original meshes. If the full residual stays positively away from zero on a subsequence, some fixed \(K\) forces the test to stay positively away from zero on that subsequence. The preceding localization identifies the same convergence question for the opposite signed defect at prime 3; its one paid rank term is \(O(1/n)\). This is a finite-window decision criterion for one fixed linear-scale marked observation, not an evaluated witness, claim of positivity, or a comparison in any other prime or real metric.

The needed numerical inputs would be the six literal prime-3 PP image lengths in (2) along a cofinal family, or a valid theorem controlling precisely this contrast. The pinned earlier exact replays check addresses, budgets, or finite algebra, not these measured ranks/lengths. The replay here checks literal row restriction and guard indexing, common held endpoints, exact full-right interval, arithmetic depth choices and bounded multiplication identities, not physical PP values. The estimator itself reads no generic rank, no fixed-limit cap, no moving saturation, and no clipped right projection. Its proof uses the already known error and upper tail as estimates, not as evaluated data.

[Standalone checker](../checks/ex-original-rank-free-linear-cap.cjs) · [Expected output](../checks/ex-original-rank-free-linear-cap.json).

## Immutable inputs

- [the-opposite-signed-error-is-a-projected-saturation-at-linear-ex-depth.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/foundations-rebuild/the-opposite-signed-error-is-a-projected-saturation-at-linear-ex-depth.md), blob `2db52c742ec3729730cf25722ae63e13b490cf74`: L5–24, L53–105: true F_n, projected moving saturation, uniform error, cap and linear-depth tails
- [fixed-cap-signed-finite-window-approximation-on-the-complete-original-ex-output.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/foundations-rebuild/fixed-cap-signed-finite-window-approximation-on-the-complete-original-ex-output.md), blob `74ea0cba3f15c2628aa70284a9bd677aec4245be`: L5–46, L48–60: same native guarded compiler, exact thin floor and whole right marginal, sparse constraint budget
- [one-original-ex-prime-window-for-growing-paid-depths.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/foundations-rebuild/one-original-ex-prime-window-for-growing-paid-depths.md), blob `b857fb7b1fe8e00ecb14135bc7af42bea059187a`: L14–26, L69–76: paid shift and directed high-kernel excess, each ordinary output already reduced from higher precision
- [heterogeneous-prime-windows-on-the-original-signed-ex-output.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/foundations-rebuild/heterogeneous-prime-windows-on-the-original-signed-ex-output.md), blob `694da69e298fe7f801974dc9ecd74fa0cecd37ef`: §§1–3: prior heterogeneous finite-window method (distinct, with explicit generic rank/P)
- [no-generic-collapse-in-the-native-four-strip-mesh.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/foundations-rebuild/no-generic-collapse-in-the-native-four-strip-mesh.md), blob `f12afe40570711ce4543ed4509912ceb28a08ebb`: L7–44, L74–111: true cofinal n, strict original endpoint nesting, r_n≤a/n
- [reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/foundations-rebuild/reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md), blob `5a23da033de7cac4931ddfb7aa85b0c71ffe4df2`: L7–43, L45–71: original paid split, full A_R, and F_n=C+X_n
- [geometry-from-prime-power-tests.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/intrinsic-comparison/geometry-from-prime-power-tests.md), blob `e866031754f1ee54a05b34506185534e38e58f00`: L55–66, L84–98, L108–129, L199–205: raw PP image weights, strict multiplication layer, and ordinary kernel approximation
- [one-crossed-pair-compresses-the-actual-moving-terminal-family.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md), blob `4f78b9b697587add1dd64d147ed4f3983f0226dd`: L5–19, L53–79, L152–164: actual unstrengthened stock, full B_R definition and elementary guard sources
- [two-anchored-heads-and-one-terminal-polarization.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/foundations-rebuild/two-anchored-heads-and-one-terminal-polarization.md), blob `ca6ed374e0f15d44e70515d82be96d2e75e7a9eb`: L22–33: existing marked right capacity, not a witness of projected saturation
- [joint-ex-depth-tails-from-the-preceding-diagonal.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1531885579f2417ced366e55a14adaecd42443ff/research/foundations-rebuild/joint-ex-depth-tails-from-the-preceding-diagonal.md), blob `67ce49660c662f7acbc41aeb869cd16dc8945171`: L59–63: jointly tight actual grade tails, used by prior linear-depth localization
