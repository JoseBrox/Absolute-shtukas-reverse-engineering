# AP163 — A223's d-parity as one prescribed mod-four lifting test

C32 / C-033. Use the actual A223 boundary result at pinned A39 38837cbedbed69f510e20a604a88840901dfed0c, and the stable integral rank-two classes of A210/A211/AP148. This reformulates the next arithmetic test with a specified input; it does not evaluate the missing parity.

Keep the actual \(L=(\operatorname{Sym}^4T_2E)^*\), the places \(S\) of AT-1, and
\[
 F_n=H^1(G_S,L/2^n),\quad
 I_n=\operatorname{im}(F_n\to F_1),\quad
 I_\infty=\operatorname{im}(H^1(G_S,L)\to F_1).
\]
Use the actual shifted integral dual class \(Y\) in A223 with residual \(e_3\chi_\mu\), \(\mu=119/215\). Write \(y_{\rm low}=e_3\kappa_4(\mu)\in F_2\) and let \(w=(D,E)\in I_5\) be its residual odd correction in the A223 norm-coordinate basis. A223 proves
\[
 [Y]_4=y_{\rm low}+i(w),\qquad i:F_1\longrightarrow F_2
\]
where \(i\) is the map induced by coefficient inclusion multiplication by 2. A223's exact character identity gives \(d\bmod2=c_1(w)+c_2(w)\). Here \(I_6\subset I_5\) is the actual kernel of \(c_1+c_2\), by A210. No choice of a candidate solution of the five-shadow pattern system is made.

For every \(n\ge2\) one has the exact criterion
\[
 y_{\rm low}\in\operatorname{im}(F_n\to F_2)
 \quad\Longleftrightarrow\quad w\in I_{n-1}.
\]
Indeed if \(w\) comes from \(z\in F_{n-1}\), subtract the coefficient inclusion \(2z\) from the reduction of the integral \(Y\) at level \(n\). This gives a lift of the desired specified mod-four class. Conversely if \(y\in F_n\) is such a lift, its residual equals that of \(Y\), hence \(Y-y\) is induced from some \(z\in F_{n-1}\) by multiplication by 2, using the exact coefficient sequence
\[
 0\longrightarrow L/2^{n-1}\xrightarrow{2}L/2^n\longrightarrow L/2\longrightarrow0.
\]
At level two this says \(i(w)=i(\bar z)\). The kernel of \(i\) is contained in \(I_\infty\): naturality of the integral connecting maps gives \(\delta_2(v)=\delta_4(i(v))\), and \(\ker\delta_2=I_\infty\). Thus \(w-\bar z\in I_\infty\subset I_{n-1}\), proving the claim. This accounts for cohomological inclusion kernels, rather than assuming pointwise equality of chosen cocycles.

In particular:
- The specific mod-four class \(e_3\kappa_4(\mu)\) has **some actual global lift to \(F_6\)**, because \(w\in I_5\). This conclusion does not identify that lift with A222's corrected representatives or with an unrestricted arbitrary candidate from the necessary-condition solver.
- \(d\) is even if and only if that specific mod-four class lifts to \(F_7\) (modulus 128). It is odd exactly when the specified lift is obstructed.
- Equivalently, writing \(B_{\rm glob}=H^2(G_S,L)\), the target is to decide whether \(\delta_4(y_{\rm low})\in32 B_{\rm glob}\). In general, lifting a given \(y\in F_2\) to \(F_n\) is equivalent to \(\delta_4(y)\in2^{n-2}B_{\rm glob}\). Necessity is naturality. For sufficiency choose a preimage of \(\delta_4(y)\) under multiplication by \(2^{n-2}\); it is killed by \(2^n\), hence comes from \(F_n\) by the integral coefficient long exact sequence. Correct the difference at modulus four by an integral class.

This gives a focused alternative to the A223 exact compact-support boundary pairing for the second parity. It does not construct an explicit lifting cocycle or determine \(d\). Higher \(b\) digits remain separate; AP156's \(F_9\) criterion remains in force. If \(b\ne0\) the exact two-zero ideal is zero, while if \(b=0\) it is \(16d\mathbf Z_2\), as in A211. This parity test alone cannot establish the exact vanishing of \(b\).

For asymptotic original-band scarcity, keep AP129/AP151/AP157 distinct from A225's calibrated exponent pool. The exact centered high-order tests still have no proved prime-density estimate. Neither the finite comparison improvements AP158–162 nor the present lifting criterion alters that arithmetic incidence obligation.
