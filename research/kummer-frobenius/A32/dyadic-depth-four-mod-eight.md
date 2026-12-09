## Even contacts of depth four modulo eight

Suppose \(v_2(d)=2\), \(v_2(k)\ge d+1\), and \(t=(-1)^\delta 2^d5^v\) with \(v\in\mathbb Z_2^\times\). Put \(c_{\rm pl}=\operatorname{ord}(\eta\bmod H'_{\rm sat})\). Then
\[
 c_{\rm pl}=\begin{cases}2& k\text{ is a power of two},\\1&\text{otherwise},\end{cases}
 \quad s=d+2,\quad b_{\rm mix}=1,\quad
 w_2=d+2+c_{\rm pl},\quad w_3=d+3+c_{\rm pl}.
\]

**Finite data.** A136 gives \(s'=d-1,\ b'=0\), and \(a=v_2(d)=2\). Use radical coordinates \((\chi,c_2,c)\), with \(c=c_t=d c_2+z+\delta(\chi-1)/2,\ z=v c_5\). On the four generators \(S,F,U,B\) used in the preceding proof (the same values in these coordinates) we have \(z=\delta,-d-2\delta,-2d,1\). Their actions are unchanged. A146 supplies
\[
 H'\equiv 2^{d-2}z h\bmod 2^{d+2},\qquad
 Z'\equiv c_2 b_k\bmod2,\qquad
 \eta\equiv c b_0+2c_2 b_k\bmod4 .
\]
For \(H'\) this precision respects \(d+2\le v_2(k)+1\). The \(\rho\)-correction has valuation \(d+2\), the higher odd norm rows vanish, and \(h=(L_+b_0-L_-(e_0+e_1)^k)/(2^{d-2}v)\). For \(\eta\) the \(j=1\) connecting coefficient is \(k c^2\equiv0\bmod4\) and each \(j\ge2\) has a factor four. The remaining bottom term is \(2c_2 b_k\). Thus \(h_0\) has valuation one, \(h_k\) is odd, and \(h_j\) is an odd unit times \(\binom{k}{j}\) for \(j>0\). Moreover \(h\bmod8\) is supported on indices divisible by eight: for \(j>0\), \(v_2\binom{k}{j}\ge v_2(k)-v_2(j)\), and \(v_2(k)\ge5\). The translation \(B\) fixes \(h\bmod16\) by the binomial shift of both pure powers.

**Plane.** After division by \(2^{d-2}\), plane divisibility by \(2^e\), \(e=1,2\), means that for some rational \(x\) and \(\lambda\in\mathbb Z_2\)
\[
 (g-1)x=2c b_0+4c_2 b_k-\lambda z h\pmod{2^{e+1}T}.
\]
As in A132 any such solution has integral coboundary on the generators. The top \(B\)-row forces \(\lambda\) odd. If \(e=2\), for each \(j\equiv0\bmod4\) combine \(S\) and \(F\). The \(S\)-row gives \(x_j=\lambda\delta h_j/2\bmod4\). Since \(5^{j+1}\equiv5\bmod16\), substitution into the \(F\)-row gives
\[
 4\,\mathbf1_{j=k}+d\lambda h_j=0\bmod8 .
\]
For a non-power \(k\) the parity of the binomial coefficients supplies an interior \(j\equiv0\bmod4\) with \(h_j\) odd. Since \(d\equiv4\bmod8\), this rules out \(e=2\).

For sufficiency let \(J=4\) for any \(k\), or \(J=8\) if \(k\) is a power of two. Choose odd \(\lambda\) satisfying \(\lambda h_0=2\bmod J\), and start with \(x=\lambda\delta h/2\). The \(S\)-rows hold since the odd-index coefficients of \(h\) vanish modulo \(J\). The \(F\)-rows reduce to \(4\,\mathbf1_{j=k}+d\lambda h_j=0\bmod J\): on the support of \(h\bmod8\), \(j\) is a multiple of eight, and \((5^{j+1}-1)/2\equiv2\bmod8\). Off that support all terms involving \(h_j\) vanish. At \(J=4\) the condition is automatic; at \(J=8\) it follows because \(h\bmod2\) is precisely bottom for powers of two. The \(U\)-rows hold since \(2d\) and \(4c_2(U)=8\) are divisible by \(J\).

The remaining \(B\)-target is \(r=2b_0-\lambda h\bmod J\); the initial \(x\) is \(B\)-invariant modulo \(J\). The top vanishes, and \(r_j\) is supported on positive multiples of eight. Each component can be realized separately by adding \(r_j b_{j-1}/(2(k-j+1))\) to \(x\), using any integer lift of \(r_j\). Write \(n=k-j+1\equiv1\bmod8\). In its \(B\)-coboundary the first term is \(r_j b_j\); the coefficient at the second step is \(r_j(n-1)\) and at the third it is \(2r_j(n-1)(n-2)/3\), both divisible by eight. Steps four and higher have a factor \(2^{i-1}\) and odd denominator \(n\). The added term is fixed by \(S,U\) and has \(F\)-coboundary divisible by eight since \(8\mid j\) and \(v_2(5^j-1)\ge5\). This verifies rational witnesses with integral coboundaries. The plane order is bounded by \(a=2\) from its valuation row, proving the claimed values.

**Mixed order.** If the plane order equals two, \(\eta\) divided by four modulo the saturated \(H'\)-line gives an integral vector of unit valuation. It splits the valuation coordinate, so \(b'_{\rm mix}=b'=0\). Otherwise \(k\) is not a power of two. In A146.1 test just \(B_0=1\). After dividing by \(2^{d-2}\) it requires
\[
 (g-1)x=8(1-l)c_2 b_k-4l c b_0-m z h\bmod16T.
\]
At \(U\) the bottom row forces \(m\) even. At \(B\) the top row forces \(4l+m h_0=0\bmod16\). For \(j\) divisible by four, the even rows at \(S,F\) force
\[
 8(1-l)\mathbf1_{j=k}+d m h_j=0\bmod16 .
\]
Indeed \(x_j=m\delta h_j/2\bmod8\) at \(S\); the difference between \((5^{j+1}-1)/2\) and 2 is divisible by eight, and \(m\) is even. At a proper index with \(h_j\) odd this forces \(4\mid m\). The top \(B\)-equation then forces \(l\) even. The displayed equation fails at the bottom. Thus \(b'_{\rm mix}=0\) also for these weights. Restoring the original scales by A146.2 proves the theorem.
