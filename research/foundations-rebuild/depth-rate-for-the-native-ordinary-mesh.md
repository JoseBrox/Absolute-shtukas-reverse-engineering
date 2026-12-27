# An explicit depth rate for the native ordinary mesh discrepancy

**Scoped extension of the ordinary fixed-anchor comparison.** This result concerns the actual AP28P/Z left residual receiver \(B\) on the original held chart, with the whole right anchor \(A_n\), its complete \(B_R\) read, both special addresses, and the original physical word length unchanged. It refines the fixed-cap conclusion of @artuskg's contribution in PR #85; no general determinant bound is asserted.

## Statement

Let \(n=9\cdot3^j\) be the original number of regular cuts, write \(d=d_{n,p,h}\) for the actual ordinary ambient quotient length
\[
 d_{n,p,h}=\ell_{p,h}\big((E_n)_{p,h}/(E_n^0)_{p,h}\big),
\]
and take \(a=C\omega\), where \(C\) is the uniform fresh-width constant of PR #85, equation (7). Let \(M\) bound the single-head charge \(\sum_p(\log p) f_{s,p}(\infty)\) on this same chart as in #85 (3); set \(P_p=M/\log p\). For \(a,d>0\), let \(J(d)\) be the number of powers of two in the closed interval
\[
 \left[\max\{4,\,2h,\,d/(4a),\,16hP_p/d\},\ nd/(4a)\right].
\]
An empty interval has \(J(d)=0\). Then
\[
 \boxed{d^2 J(d)\le 96ah\,U_{n,p}\le 96ah\,P_p, \qquad
 U_{n,p}=\frac1n\sum_{i\notin S} f_{s_i,p}(\infty)}
 \tag{1}
\]
where \(S=\{0,4n/9,5n/9,n\}\). The index set in this and later sums is \(0\le i\le n\). In particular, if \(1\le h\le\log_2 n\), then for every sufficiently large \(n\), with threshold independent of \(p,h\),
\[
 \boxed{d_{n,p,h}\le
 \max\left\{n^{-1/8},
 \left(\frac{96aMh}{(\log p)(\tfrac12\log_2 n-1)}\right)^{1/2}\right\}.}
 \tag{2}
\]
Thus the unscaled quotient tends to zero uniformly over the individual primes whenever \(h=h(n)=o(\log n)\). In the larger allowed interval \(1\le h(n)\le\log_2 n\), the same estimate tends to zero along any \(p=p(n)\) for which \(h(n)/((\log p(n))\log_2 n)\to0\). This is not a weighted sum over primes.

## Native subpartition bracket

Write \(s_i=i\omega/n\). For a finite ordered sublist \(\mathcal D\) of those addresses containing \(S\), write \(U_\mathcal D=\sum_{(u,v)\,{\rm adjacent}} K(u,v)\) and \(Z_\mathcal D=\sum_{s\in\mathcal D}C_s\), with the ordinary sources of #85 §1. Their images use the one actual read \(F_B\). For each fine edge \([s_i,s_{i+1}]\) there is a consecutive enclosing coarse edge \([u,v]\) in \(\mathcal D\). This includes \(s_0,s_n\); an edge sharing a coarse endpoint is understood on its own side. On the true held product the earlier endpoints \(a(s,\theta),b(s,\theta)\) increase in \(s\) and \(T(s,\theta)\) decreases. Consequently \(T(s_i)\subseteq T(u)\) and
\[
 (a(v),b(u)]\subseteq (a(s_{i+1}),b(s_i)].
\]
The same actual zero conditions give \(K(s_i,s_{i+1})\subseteq K(u,v)\) before reduction. Each coarse coincident head is a fine coincident head. The existing \(Z_n\subseteq U_n\) therefore gives, after projecting in the same \(B\),
\[
 E^0_\mathcal D\subseteq E_n^0\subseteq E_n\subseteq E_\mathcal D.
 \tag{3}
\]
These inclusions survive ordinary ambient reduction in \(B\). Thus the length of the fine quotient is bounded by the length of the coarse quotient at cap \(h\) by nonnegativity and additivity. No coarse edge acts on a different physical roster: \(\mathcal D\) is only a comparison sublist of original cuts, and the proof does not subtract a new right anchor or move \(F_B\) between charts.

Fix \(p\) and an even \(H\ge 2h\). Apply #85 §4 before its equation (8) to the coarse quotient itself, using (3). Its high fresh width is at most \(CH\Delta_\mathcal D\). The error for projecting each high fresh coincident head to the ordinary cap at \(h\) is bounded by its exact one-head loss \(f_{s,p}(H)-f_{s,p}(H-h)\); applying \(F_B\) can only decrease this loss. The sum of projected high fresh heads contains the ordinary coincident-head sum, and adding the head images one at a time bounds the excess by the sum of the individual losses. Therefore
\[
 d\le CH\Delta_\mathcal D+
       \sum_{s_i\in\mathcal D}\big(f_{s_i,p}(H)-f_{s_i,p}(H-h)\big).
 \tag{4}
\]
This uses raw high fresh lengths and **not** any identification with ordinary caps at the same precision.

## Offset average and disjoint depth blocks

For any power \(m\) of three dividing \(n\), let \(q=n/m\) and choose an offset \(r\in\{0,\ldots,q-1\}\). The sublist uses precisely the indices
\[
 S\cup\{i:0\le i\le n,\ i\equiv r\pmod q\}.
\]
It retains both special addresses, even when they are not in the offset lattice. Adjacent sampled indices are at distance at most \(q\) after inserting the endpoints; inserting the other two mandatory indices only reduces gaps. A mandatory index appears in all \(q\) lists, while any other appears in exactly one. Define the single actual mean profile, independent of \(m,H,h\), by
\[
 u_{n,p}(k)=\frac{1}{n}\sum_{i\notin S}
       \big(f_{s_i,p}(k)-f_{s_i,p}(k-1)\big),\quad k\ge1.
\]
It is nonnegative and nonincreasing by the discrete concavity of \(f\). Its sum is \(U_{n,p}\), which is at most \(P_p\). At each mandatory head the last \(h\) increments up to \(H\) sum to at most \(hP_p/H\) by monotonicity of the increments and the full charge. Averaging (4) over the offsets gives, simultaneously for every such \(m\) and even \(H\ge2h\),
\[
 d\le aH/m+4hP_p/H+
       m\sum_{k=H-h+1}^{H}u_{n,p}(k)
 \le aH/m+4hP_p/H+mh\,u_{n,p}(H-h+1).
 \tag{5}
\]
The physical inputs, prime, mesh, and one mean profile are the same in all inequalities (5); only the auxiliary list varies.

For each power of two \(H\) counted by \(J(d)\), set \(x=4aH/d\). The bounds in \(J\) give \(1\le x\le n\). Because \(n=3^{j+2}\), the least power \(m=3^{\lceil\log_3 x\rceil}\) is among the divisors of \(n\) and satisfies \(x\le m<3x\), also for \(x=1,n\). The first two terms of (5) are each at most \(d/4\). It follows that
\[
 u_{n,p}(H-h+1)\ge \frac{d}{2mh}\ge \frac{d^2}{24ahH}.
\]
For \(H\ge4\), the integer depth block \(H/4<k\le H/2\) has exactly \(H/4\) entries, all at most \(H-h+1\), since \(H\ge2h\). Its charge is at least \(d^2/(96ah)\). The blocks for distinct dyadic \(H\) are disjoint, including their touching endpoints. Summation gives (1). If \(a=0\), fix any permitted \(m\) in (4) and send even \(H\to\infty\), using the finite number of one-head losses bounded by \(hP_p/H\), to get \(d=0\). If \(M=0\) then (5) with \(m=n,H=2h\) already gives \(d\le2ah/n\); the case \(d=0\) needs no dyadic estimate.

For (2), put \(R=r(B)\); the ambient cap bound gives \(d\le hR\). If \(d\le n^{-1/8}\) there is nothing to prove. Otherwise, when \(h\le\log_2 n\), the lower endpoints of the \(J\)-interval are at most \(n^{1/4}\) for all sufficiently large \(n\): the linear terms in \(h\) are \(O_{a,R}(\log n)\), and \(16hP_p/d\le16(M/\log 2)\log_2 n\cdot n^{1/8}\). The upper endpoint is greater than \(n^{7/8}/(4a)\), which is at least \(n^{3/4}\) eventually. Hence every dyadic in \([n^{1/4},n^{3/4}]\) contributes, and \(J(d)\ge\tfrac12\log_2 n-1\) by integer floor/ceiling counting. Substitute into (1). For \(M=0\), the direct bound above is below \(n^{-1/8}\) eventually in the same range of \(h\).

## Scope, credits, and verification

The improvement is an effective finite-mesh estimate for the actual left relative discrepancy; qualitative fixed-prime fixed-cap convergence does not itself imply (2). The proof uses the native single-head charge from the prescribed raw comparison; it does not assert evaluated finite support or an explicit Smith list for a native head. It neither controls the unshifted weighted \(\ell^1\) sum over primes, the full \(W\) torsion, a prime-uniform absolute degree, nor the unrestricted real-and-prime comparison.

Credit @artuskg for the native nonuniform fresh bound and auxiliary-partition comparison of PR #85, as well as the single-head depth profile of PR #83; the underlying AP28P/Z and AP-006.2 arithmetic data remain those of the original project. The bounded replay checks sublist nesting and donor bracketing over synthetic finite diagrams, discrete profile averaging, and the dyadic interval bookkeeping. It does not construct an independent realization of the native held geometry or certify the underlying sources in Lean.

### Read-only source pins

- [native-ordinary-mesh-limits.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/53cae57fd37e402273e6a2d6ed4d7e594c6c0977/research/foundations-rebuild/native-ordinary-mesh-limits.md), blob `af07434404131d770f0345536493c3997fad0b1f`.
- [no-generic-collapse-in-the-native-four-strip-mesh.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/53cae57fd37e402273e6a2d6ed4d7e594c6c0977/research/foundations-rebuild/no-generic-collapse-in-the-native-four-strip-mesh.md), blob `f12afe40570711ce4543ed4509912ceb28a08ebb`.
- [high-precision-ordinary-mesh-cap-transfer.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/53cae57fd37e402273e6a2d6ed4d7e594c6c0977/research/foundations-rebuild/high-precision-ordinary-mesh-cap-transfer.md), blob `c6dc6aa76765f048eac987cf8da509fea61e3581`.
- [ordinary-mesh-depth-profile.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/53cae57fd37e402273e6a2d6ed4d7e594c6c0977/research/foundations-rebuild/ordinary-mesh-depth-profile.md), blob `27084dc8a15a712e37677288cf45e13dacf21c18`.
- [reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/53cae57fd37e402273e6a2d6ed4d7e594c6c0977/research/foundations-rebuild/reverse-signed-passage-on-the-original-zigzag-and-four-strip-deficit.md), blob `5a23da033de7cac4931ddfb7aa85b0c71ffe4df2`.
- [geometry-from-prime-power-tests.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/53cae57fd37e402273e6a2d6ed4d7e594c6c0977/research/intrinsic-comparison/geometry-from-prime-power-tests.md), blob `e866031754f1ee54a05b34506185534e38e58f00`.
