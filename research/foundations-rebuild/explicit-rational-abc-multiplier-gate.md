# An explicit rational multiplier test for the effective height bridge

This note recomposes a rational abc estimate from specified intermediate theorems of the pinned GL(n) source. It does **not** use that source's packaged abc conclusion. The ordinary rational choices and constants are explicit. The source supplies the Witt jet argument; the original marked native construction is not yet a substitute for that argument.

## One global scale and the actual local charts

Let \(a+b=c\) be a primitive positive integer triple, \(x=a/c\), \(h=\log c\), \(Q=\operatorname{rad}(abc)\), \(R=\log Q\). Set \(\ell_\infty=\log(c/\min(a,b))\). At each \(p\mid Q\) write \(k_p=v_p(abc)>0\) and \(s_p=+1\) if \(p\mid ab\), \(-1\) if \(p\mid c\). For integer \(r\ge1\) put \(n_p=\lceil k_p/r\rceil\), \(N=\prod p^{n_p}\). Choose the least integer \(M_0\equiv1\bmod Q\) with \(M_0\ge N\exp(\ell_\infty/r)\), and let \(u=N/M_0\). The choice is exact by comparing \(M_0^r\min(a,b)\) with \(N^r c\). Since \(N\ge Q\), it has
\[
  \ell_\infty/r\le o_\infty=\log(M_0/N)\le\ell_\infty/r+\log2,
  \qquad h(u)\le(3+1/r)h+\log2.
\]
At the old primes the scaled orders are \(o_p=n_p\log p\), with no denominator there. At any other finite place use the unscaled chart \(U=1\), so a prime of \(M_0\) does not create an active chart loss. The actual center is 0 or 1 chosen to be nearer, with signed order \(\ell_p=s_p k_p\log p\). Put \(m_p=\lfloor\ell_p/o_p\rfloor\) and \(m_\infty=\lfloor\ell_\infty/o_\infty\rfloor\). These lie in the prescribed integer interval \([-r,r]\) and the actual coordinate \(w=(x-c_v)U^{-m_v}\) is locally integral (norm at most 1). If \(m=0\) choose the unscaled chart, decreasing the multiplier cost. Use the unshifted \(e=1,i=0\) chart. These are simultaneous charts from **one** rational scale.

Use degree \(D\) and excess \(j\), with the source pole bound \(M_{\rm jet}=D+j\). For a nonzero signed exponent choice \(m\), the actual pole exponent of this chart is \(D(1-m)+j m_-\), where \(m_-=\max(0,-m)\). The idle \(U=1\) has zero cost. Put \(C=\sum_v\nu_v o_v\) for the signed pole costs. For \(a,b\)-primes and infinity the contribution is at most \(D(o-\ell)+D(\ell-mo)\); for \(c\)-primes add \(j(-\ell+\ell-mo)\). At finite old primes the rounding error lies in \([0,o-\log p]\), so the total finite rounding cost is at most \([2D\log(abc)+jh]/r\) relative to \(DR-D\sum\ell_v+jh\). Infinity adds at most \(2D(\ell_\infty/r+\log2)\). The exact identities
\[
 \sum_v\ell_v=\log\max(a,b),\qquad \log(abc)+\ell_\infty\le3h
\]
therefore give
\[
 C\le DR-(D-j)h+(6D+j)h/r+3D\log2,\qquad
 O:=\sum_v o_v\le (3+1/r)h+\log2 .
\]
The bound on \(O\) uses only the actual scaled marks; using unscaled idle charts can only lower it. No arbitrary local scalar has been patched into a global rational number.

## Effective conclusion when the named source jet inputs are available

Use exactly the pinned source auxiliary data
\[
 j=2984,\quad m=2^\ell,\quad D=r=512(\ell+3),
 \quad X=4(r+D+j+m+1),\quad Y=X^{2m+7},\quad
 E=2^{40}(100r+8)(m+1)(2m+7).
\]
Here the integer \(m\) denotes the jet size parameter, not the signed chart exponents \(m_v\). Work with the source height budget \(H=Yh\), the actual atlas inputs \(x,0,u,u^{-1}\), and the specified atlas interpolants and jet order. The top rational model has Minkowski threshold exactly \(8\), and the source supplies small rational interpolants. The single-place chart orders above are compatible with the source jet multipliers \(U_v^{X^2\nu_v+X}\); their averaged log absolute value is precisely \(-X^2 C-XO\). In particular
\[
 C+O/X+h/X^2\le0
\]
gives the source large-multiplier hypothesis with gain \(h\) and actual point height at most \(Yh\).

For \(h\ge X^E\) the stated rational interpolation and vanishing range hypotheses of the source intermediate theorems apply. The actual decaying relation obtained from their jet theorem then triggers the forced relation: in the gain convention \(g=h\), take the allowed \(G=1\) in the final estimate to get \(h<h\). This only uses the source intermediate vanishing/forced-relation rules, not the packaged output about abc. It follows that
\[
 (D-\kappa)h<DR+(3D+1/X)\log 2,\qquad
 \kappa=j+(6D+j)/r+(3+1/r)/X+1/X^2<2992 .
\]
For \(t\ge0\) integer, choose \(\ell=\lceil2992(t+2)/512\rceil-3\) (at least 9). Then \(D/(D-\kappa)<1+1/(t+1)\) and \((3D+1/X)/(D-\kappa)<7\). Splitting at \(h=X^E\) gives the explicit, very large rational bound
\[
       h\le\left(1+\frac1{t+1}\right)R+X^E .
\]
The checked equation-first adelic-family input of AP-007.34x5 can enter the source construction at its stated mathematical substitution point. This does not claim that a particular native marked module supplies the source jet or small-interpolant lift. It is not a new unconditional proof outside the pinned source hypotheses or a Lean build.

## The exact gap for the original marked construction

One original arithmetic benchmark is already literal. On the [native CP397 rows](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b632c8b/computations/support/cp397-growing-graph-pairing.js#L6-L18) the primitive point \(cU+aV\) has actual tag readings \((c,a-2c)\) and actual \(T=4a\). The tag decoder recovers \(c,a,b=c-a\) integrally at every prime; dividing the raw \(T\) by four at an unchanged dyadic cap would not. This makes the arithmetic input carriers explicit, but provides no native actions giving the source Witt jets.

The numerical signing has room. For example, with \(R\le(1-\eta)h\), \(D\eta\ge j+9\), \(r=D\), and \(h\ge6D\log2\), we have \(C/h\le-3/2\). If a comparison on the same marked charts transports the jet data and preserves the other source bounds, a one-sided adverse place-sum increase \(\Delta C+\Delta O/X\le h/2\) still leaves gain at least \(h\) for \(X\ge8\). Thus the essential numerical comparison is an adverse **signed** sum over all actual active places, not necessarily equality of two entire adelic models. It must keep the actual multiplier orders and input heights; reproducing positive cap lengths alone does not provide the signed jet certificate.

Two elementary controls show why fixed finite caps do not settle it. In a totally ramified extension of arbitrarily large ramification degree over the old prime 7, the same rational row \([7]\) keeps weighted full index \(\log7\); at any fixed uniformizer depth its weighted truncated index tends to zero. Scaling cut depth by the ramification index corrects that for an actual scalar extension of one fixed named row. Separately, bounded-house scalars \(p^{1/\lfloor\log_2p\rfloor}\) in moving ramified fields can put asymptotically \(\log2\) of normalized loss at one moving prime, already at depth one. Corrected depths do not control that prime tail. Nonnegative Fatou bounds for an upper finite-place sum do not require tightness in the same way; it is the missing direction/adverse signed tail that needs a bound.

Finally, merely postulating a nonzero ordinary rational \(G\) with all inequalities \(|U_v^{\nu_v}G|_v\le1\) is circular. The finite inequalities give a principal fractional ideal \(g_0\mathbf Z\). Its least nonzero absolute real value is \(g_0\); multiplication by the real multiplier gives \(\exp(-C)\). The archimedean inequality is possible **if and only if** \(C\ge0\), precisely the desired sign. The actual source uses a nontrivial vanishing/decay/forced-relation argument, not this ordinary global scalar assumption. Finding an analogous certificate carried by the original native marks remains open.

Exact source pins: [rational chart and near condition](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Vojta/Abc/Chart.lean#L31-L74); [auxiliary polynomial](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Vojta/Abc/AuxiliaryPolynomial.lean#L57-L77); [vanishing range](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Vojta/Abc/WittVanishingOnLine.lean#L205-L235); [decay and multipliers](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Vojta/Abc/WittVanishingOnLine.lean#L363-L446); [forced relation and its final height inequality](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/WittVanishing/ForcedRelation.lean#L118-L211); [rational Minkowski threshold](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/WittVanishing/Atlas/OrderWithModulus.lean#L128-L132); [rational small interpolants](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/WittVanishing/Interpolant/Subrings.lean#L68-L74); [adelic-family realization](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Adelic/Main.lean#L27-L46). Independent source hypotheses and coefficient checks; exact constants not optimized; no Lean compilation.
