# F0.7a / F0.7b — An all-prime square bound for the ordinary mesh excess

Proposal by **@artuskg**, AI-assisted (Dot direct research). Status: audited transfer estimate under the stated AP28Z hypotheses. This does not claim a solution of the physical four-strip W bound.

## 1. Scope and pinned inputs

Use exactly the native fixed-anchor refinement and normalization of AP28Z, including the fixed physical word length and the whole right anchor. In [its high-precision companion](high-precision-ordinary-mesh-cap-transfer.md), the ordinary ambient reductions of the respective projected sums are denoted by \(\bar E_{n;p,h}\), \(\bar E^0_{n;p,h}\). Here the first superscript-free sum is the one that decreases, and the coincident-head sum increases. Set

\[
 d_{n,p,h}=\ell_{p,h}(\bar E_{n;p,h}/\bar E^0_{n;p,h}),
 \qquad d_{p,h}=\lim_n d_{n,p,h}.
\]

The limit is along \(n=9\cdot3^j\); existence at each fixed \(p,h\) and equal generic ranks of the limits are the ordinary convergence asserted in AP28Z companion §3. Consequently \(d_{p,h}\) is the nonnegative difference of ordinary limit ambient deficits in (T5) there. It is not the capped deficit of \(W\), nor the exterior of a primitive hull.

The proof below uses the following specific inputs, with \(\omega>0\) fixed.

* AP28Z companion (T1) gives the bound \(AH\omega/n\) on the fresh quotient at high depth \(H\), for a single prime, with \(A\) uniform.
* The original fixed-format single-head graph used in AP28Z companion §2 has the form of AP-006.2 §6, “Raw finite kernels and the original dyadic test”. For the graph at address \(s\) and prime \(p\), write \(f_{s,p}(k)\) for its image's saturation deficit at depth \(k\). It is nondecreasing and discretely concave, with \(f_{s,p}(0)=0\). Write \(f_{s,p}(\infty)=\sup_k f_{s,p}(k)\). The same signed coefficient format in AP28Z §2, together with AP-006.2 (5),(11), gives a uniform constant \(M<\infty\) such that
\[
     \sum_p\log p\, f_{s,p}(\infty)\le M
     \qquad(0\le s\le \omega).
\]
  This is the full-depth charge for the one-head scalar map \(g\) on the primitive graph, not for the mesh aggregate. Take \(M\) to be the fixed-format bound for that map. No finite exceptional-prime set is assumed. The exact loss reducing the high fresh kernel to depth \(h\) is \(f_{s,p}(H)-f_{s,p}(H-h)\), as in AP-006.2 §6. The projected loss is at most this amount.

These assumptions are precisely the input to the proof of (T3); we retain the individual concave profiles in place of replacing each increment with its estimate \(Mh/H\). Our contribution is the integration below. If \(A=0\) one may take any positive larger \(A\); the stated results with \(A>0\) are sufficient (and if the same finite \(M\) works for arbitrarily small \(A>0\), they force vanishing).

## 2. The profile inequality

Set \(a=A\omega>0\) and, for \(k\ge1\), set
\[
 u_{n,p}(k)=\frac1{n+1}\sum_{i=0}^n
         [f_{s_i,p}(k)-f_{s_i,p}(k-1)],\qquad s_i=i\omega/n .
\]
This is nonnegative and nonincreasing in \(k\). By telescoping and nonnegative summation,
\[
 \sum_p(\log p)\sum_{k\ge1}u_{n,p}(k)\le M.                 \tag{1}
\]
For \(H\) even and \(H\ge2h\), the same ordinary quotient contraction proof as (T3), before summing on primes, gives
\[
 d_{n,p,h}\le aH/n +(n+1)\sum_{k=H-h+1}^H u_{n,p}(k)
             \le aH/n +(n+1)h u_{n,p}(H-h+1).            \tag{2}
\]
In particular this uses fresh subobjects only at high depth, and the ordinary kernel before reduction. It does not identify either of the ordinary sums with a fresh sum.

Define \(q_{n,p}(t)=n u_{n,p}(\lceil nt\rceil)\) for \(t>0\). Its integral on \((0,\infty)\) is exactly \(\sum_k u_{n,p}(k)\). For fixed \(t>0\) and fixed \(h\), choose \(H\) to be the smallest even integer at least \(\max(2h,nt+h)\). Then \(H/n\to t\), and \(H-h+1\ge\lceil nt\rceil\). Monotonicity in (2) yields
\[
 q_{n,p}(t)\ge {n\over(n+1)h}(d_{n,p,h}-aH/n)_+.
\]
Take the lower limit along the genuine cofinal meshes. Since this holds separately for every integer \(h\), for each prime and \(t>0\),
\[
 \liminf_n q_{n,p}(t)\ge
 R_p(t):=\sup_{h\ge1}{(d_{p,h}-at)_+\over h}.             \tag{3}
\]
No uniform convergence in \(h\) is required; the supremum is taken only after the individual inequalities.

**Theorem (integrated profile and escaping depth).** For every \(\tau\ge0\),
\[
 \boxed{\quad
 \sum_p(\log p)\int_\tau^\infty R_p(t)\,dt
 \le \liminf_n\sum_p(\log p)\sum_{k>\lfloor n\tau\rfloor}u_{n,p}(k)
 \le M .
 \quad}                                                   \tag{4}
\]
Indeed use Fatou's lemma on every finite prime set and then take its supremum, or use Fatou on the product of the countable prime measure with weight \(\log p\) and Lebesgue measure in \(t\). For each \(n\), the actual integral from \(\tau\) is bounded above by the tail sum in (4): the only difference is the partially included first step. The upper bound is (1). The function in (3) is measurable as a countable supremum of continuous functions.

For a fixed cap \(h\), integrating the single triangular lower bound in (3) gives
\[
 \boxed{\quad
 \sum_p(\log p)(d_{p,h}-a\tau)_+^2
 \ \le\ 2ah\liminf_n\sum_p(\log p)
                       \sum_{k>\lfloor n\tau\rfloor}u_{n,p}(k).
 \quad}                                                   \tag{5}
\]
The elementary integral is \((d_{p,h}-a\tau)_+^2/(2ah)\). Thus at \(\tau=0\) the true ordinary limit difference has a **strong weighted square moment on all primes**,
\[
                    \sum_p(\log p)d_{p,h}^2\le2A\omega hM.           \tag{6}
\]
On a finite prime set \(F\), with \(b_F=\sum_{p\in F}\log p\), Cauchy–Schwarz gives
\[
                 \sum_{p\in F}(\log p)d_{p,h}
                      \le\sqrt{2A\omega hM b_F}.                     \tag{7}
\]
Compared with (T5), this replaces the factor \(2\) in front of the square root by \(\sqrt2\) when the same fixed-format constant bounds the full single-head charge. More importantly (6) supplies a strong square bound for one actual ordinary limit difference; AP28AB's weak-square estimate and its strong moments concern the separate moving primitive-hull exterior. This statement does not replace that exterior estimate.

## 3. A sufficient native test for equality, and a necessary obstruction

The profile supplies a concrete additional hypothesis to test on the original coincident-head sources. Define
\[
 T_n(\tau)=\frac1{n+1}\sum_{i=0}^n\sum_p(\log p)
 \big[f_{s_i,p}(\infty)-f_{s_i,p}(\lfloor n\tau\rfloor)\big].
\]
The sharp necessity furnished by (5) is that any positive ordinary limit discrepancy at a prime and fixed cap forces a nonvanishing mean full charge at depths proportional to the number of mesh cuts: for \(0<\tau<d_{p,h}/a\),
\[
 \liminf_n T_n(\tau)\ge
            {(\log p)(d_{p,h}-a\tau)^2\over2ah}>0.                  \tag{8}
\]
This is stronger than saying some individual primitive lift needs unbounded depth. It concerns the mean of the full saturation tails of the actual single-source scalar maps, with multiplicities and weights in the held normalization.

In particular if, for every \(\tau>0\), \(\liminf_n T_n(\tau)=0\), then \(d_{p,h}=0\) at every prime and every finite cap. An easier sufficient condition is uniform averaged tail tightness: if
\[
 \lim_{K\to\infty}\limsup_n\frac1{n+1}\sum_i\sum_p(\log p)
     [f_{s_i,p}(\infty)-f_{s_i,p}(K)]=0 ,
\]
then the former condition holds by monotonicity in the cap. Given the AP-006.2 reconstruction with equality of compatible reductions detecting equality in the ordinary closed category, this gives equality of the two ordinary limits on the same receiver. The no-escape condition itself has **not** been proved for the actual native family.

The conclusion of equality is only for the ordinary aggregate in (T5). The individual limit deficits could still be infinite in weighted first moment; even (6) does not imply a weighted first-moment bound. Nor does it commute the limits \(h\to\infty\), \(n\to\infty\). The prime sum in (6) is justified by the full one-source charge in (1), not by counting the number of primes in (T3).

## 4. Sharpness of the numerical transfer argument alone

At one abstract prime with weight \(w>0\), fix \(a,d>0\) rational and consider cap \(h=1\). Supply nonnegative concave increment data
\[
     u_n(k)={1\over n}(d-ak/n)_+ .
\]
For every positive integer \(H\), \(d\le aH/n+(n+1)u_n(H)\), so the numerical transfer inequality (2) with \(d_{n,1}=d\) holds (in particular at every admissible even \(H\)). The increments are finite-support and nonincreasing. For each \(n\) their total can be realized as a rationally normalized abstract diagonal divisor profile: take multiplicity \(u_n(k)-u_n(k+1)\) for elementary exponent \(k\), and use a common denominator for integer multiplicities. An arbitrary real weight does not alter the concavity. The tail sums converge by the elementary Riemann-sum identity to \(w(d-a\tau)_+^2/(2a)\), so (5) at \(h=1\) is sharp in this numerical transfer model as the budget tends to \(M=wd^2/(2a)\). All individual fixed-depth increments go to zero. This illustrates why the uniform one-source charge bound alone cannot force limit equality by this argument.

This is **not** a constructed native EX system or an escaping-prime example; it sharpens only the abstract numerical transfer from the exact high-depth increments. Proving native restrictions that exclude profiles of this form is a separate task.

## 5. Verification and provenance

Proof base: [9c623e08b2d2cd95a2e8112b08debff07f641f47](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/9c623e08b2d2cd95a2e8112b08debff07f641f47). Dependencies (Git blob SHA-1 at that commit):

* AP28Z [high-precision ordinary mesh cap transfer](high-precision-ordinary-mesh-cap-transfer.md), blob c6dc6aa76765f048eac987cf8da509fea61e3581, §§1–3.
* AP28Z [actual native mesh](no-generic-collapse-in-the-native-four-strip-mesh.md), blob f12afe40570711ce4543ed4509912ceb28a08ebb.
* AP-006.2 [prime-power tests](../intrinsic-comparison/geometry-from-prime-power-tests.md), blob e866031754f1ee54a05b34506185534e38e58f00, (5),(11), §6 raw finite kernels.

Distinct nearby results: [AP28AB exterior moments](all-prime-moments-for-the-actual-primitive-hull-exterior.md), blob eb137c57f629f3246e3834b49a0482a5903fd77a, and [retained diagonal joins](native-diagonal-join-primes-and-disappearing-retained-node.md), blob 2e19518d80d543b28f00a960bdff6a1b6a0369e2, study other quotients. Main advanced 11 commits/140 changed paths since proposal #82's publication base 6ae95adc; the latest AP28AC adds alternating-target and four-column results. Inspected the live CURRENT, master plan, proof index, research ledger and recent open issues and PR titles. #82 concerns ordered cut bounds and an abstract prime-sum obstruction, not this integrated native ordinary-cap transfer. No overlapping proposal identified in that scan.

Exact standalone controls: run `python3 -B research/foundations-rebuild/ordinary-mesh-depth-profile-check.py` (standard library only). The controls verify telescoping and discrete tail/rounding identities on rational divisor data, the triangle integral and a sharp rational family. CPython 3.15.3 on the connected Mac executed the assertion-enabled replay: 625 profiles, 22,500 windows, 9,375 tail checks, 128 rounding checks, 144 sharp-tail cases and 6,292 sharp transfer windows passed (exit 0). They do not establish the native input estimates, evaluate native valuations, or substitute for the paper argument. No Lean kernel verification or manuscript build was run.

Remaining test: establish or refute vanishing of the mean single-head depth tails in (8) on the unchanged original source geometry, and separately control the full weighted first-moment comparison.

## Integration note

Contribution by **@artuskg**, with the original AI-assistance disclosure above; [PR #83](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/83), reviewed at `5b37ab41bab21ce37d0499a02392b96c51d12b0a`. The accompanying finite controls replayed successfully; this is not a Lean verification or an unrestricted comparison theorem.
The square estimate remains useful before taking the limit; the fixed-cap native limit itself is zero by [#85](native-ordinary-mesh-limits.md). For finite \(n\), choose the least even \(H\ge\max(2h,nt+h-1)\) in the transfer inequality, so \(H\le nt+2h\) and \(H-h+1\ge\lceil nt\rceil\). Integration then gives \(\sum_p(\log p)(d_{n,p,h}-2ah/n-a\tau)_+^2\le 2ah(1+1/n)T_n(\tau)\), where \(a=A\omega\). This only controls the shifted relative discrepancy.
