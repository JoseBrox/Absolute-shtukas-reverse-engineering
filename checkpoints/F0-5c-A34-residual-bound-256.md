# A192. A forced residual drop by modulus 256

On the CB72 dual fiber write \(I_n\) for the residual image of global classes mod \(2^n\), \(S_n\) for the strict primal group, \(s_n=\log_2|S_n|\), and \(r=\operatorname{rk} H^1(G,L)\). Then
\[
 7\le \dim I_8\le 8,\qquad
 \dim I_\infty=5+r\in\{7,8\}.
\]
In particular at least one elementary divisor of \(H^2(G,L)_{\rm tors}\) has order in \(\{16,32,64,128\}\). If \(r=3\), the entire residual space is already stable at 256: \(I_8=I_\infty\). If \(\dim I_8=7\), it too has stabilized and \(r=2\). The unresolved alternative is \(\dim I_8=8,r=2\), permitting one later loss. Any independent strengthening of the bounds at intervening levels can be applied directly to these implications.

Indeed for \(n\ge5\) finite Poitou–Tate gives
\[
 \dim I_n=11-s_{n-1}+s_n-\dim S_n[2] =7+s_n-s_{n-1}.
\]
Here \(\dim S_n[2]=4\), and the everywhere locally liftable residual dual space has dimension eleven (A173 and CB77). We have \(s_4=5\) by A175. If \(\dim I_8\) were nine, the decreasing residual spaces and \(\dim I_4=9\) would force \(s_8=13\). On the other hand [A183](F0-5c-A34-fine-divisibility.md) and [A189](F0-5c-A34-fine-rank-bound.md) show that the full discrete \(K_1\) has two factors of order two, a factor of order eight, and at most one remaining cyclic or divisible factor. The injection \(S_n\to K_1\) identifies reduction with doubling. Since \(S_1=0\), \(S_n\) has exponent at most \(2^{n-1}\). Thus \(s_8\le 1+1+3+7=12\), a contradiction. The lower bound is the injected \(H^1(G,L)/2\); the stable reduction equals this subgroup by finiteness of the degree-two torsion (equivalently, compactness of the finite-level lifts). The order claim is the usual residual-drop count between \(I_4\) and \(I_8\). The completely elementary argument also gives \(s_n\le n+4\) for every \(n\ge4\).
