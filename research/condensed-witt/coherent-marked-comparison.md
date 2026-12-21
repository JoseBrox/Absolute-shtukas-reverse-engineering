# A common change of coordinates for the two Witt maps

The [varying-parameter comparison](varying-parameter.md) simplifies a single forward map at a time. Here one integral change of coordinates at each fiber works for **every** index \(n\), on all \(q\in\mathbb Z_p^\times\), including the dyadic class \(3+4\mathbb Z_2\). The same change of coordinates transports the dilation map, so both markings and both composition laws remain on the same integral objects. This uses the given polynomial lattice; it does not construct an absolute-shtuka model.

## One change of coordinates on each fiber

Fix a \(p\)-typical sector \(k\), \(p\nmid k\), and put \(x_j=q^{kp^j}\). Let \(G(q)\) be multiplication by the Witt unit with the ghost components \(g_j(q)\) defined below. Change coordinates using \(G(q)^{-1}T_n(q)G(q^n)\) for either marked map \(T_n\). Thus the forward and dilation multipliers become, respectively,
\[
 [n]_{x_j}\frac{g_j(q^n)}{g_j(q)},\qquad
 [n]_q^{kp^j}\frac{g_j(q^n)}{g_j(q)} .
\]
This is a simultaneous comparison, not a simultaneous Smith diagonalization.

For odd \(p\), let \(e\) be the order of the residue of \(q\) and set \(z=q^e\). With \(L(x)=\log(x)/(x-1)\) and \(L(1)=1\), use
\[
 g_j(q)=
 \begin{cases}
 L(x_j),& e\mid k,\\[2pt]
 \dfrac{k}{e}\dfrac{L(z)}{x_j-1},& e\nmid k.
 \end{cases}
\]
The two cases are continuous on clopen residue classes. The expression in the second case has unit denominator. The unit criterion and the Lipschitz bound in the [preceding comparison](varying-parameter.md) give \(g_j\equiv g_{j-1}\pmod{p^j}\) in both cases. Write \(e'=e/\gcd(e,n)\) and \(d=ne'/e\). The transformed forward multipliers are
\[
 \begin{cases}
 n,&e\mid k,\\
 n(z-1)p^j,&e\nmid k,\ e'\mid k,\\
 n/[d]_z,&e'\nmid k.
 \end{cases}
\]
For the middle formula, \(x_j^n=z^{(kn/e)p^j}\), so \((x_j^n-1)L(x_j^n)=(kn/e)p^j(z-1)L(z)\). For the last formula \(q^{ne'}=z^d\), and \([d]_z L(z^d)=dL(z)\). These identities include \(z=1\) by continuity. The last row is a constant-in-\(j\) unit because \(d\) and \(n\) have the same \(p\)-adic valuation and \([d]_z/d\) is a unit.

For \(p=2\), use \(g_j(q)=L(x_j)\) when \(q\in1+4\mathbb Z_2\) or \(j\ge1\). If \(q\equiv3\pmod4\), put \(g_0(q)=[k]_{-q} L(q^{2k})\). Here \([k]_{-q}\) is the alternating polynomial equal to \((1+q^k)/(1+q)\) off \(q=-1\); at \(-1\) its value is \(k\). It is odd. The transition at \(j=1\) is a congruence between odd units. Subsequent transitions follow from \(x_j-x_{j-1}\in2^{j+1}\mathbb Z_2\) and the loss of at most one power of \(2\) in the Lipschitz bound for \(L\). The transformed forward multipliers are \(n\) except at \(q\equiv3\pmod4\), \(j=0\), where they are
\[
 \begin{cases}
 n/[n]_{-q},&n\ \text{odd},\\
 n(q+1)/2,&n\ \text{even}.
 \end{cases}
\]
For odd \(n\) the identity follows from \((q^{2kn}-1)L(q^{2kn})=n(q^{2k}-1)L(q^{2k})\). For even \(n\), first split \([n]_{q^k}=(1+q^k)[n/2]_{q^{2k}}\). All identities extend through \(q=-1\). In the odd-index case the entire transformed forward operator is a Witt unit.

These continuous ghost sequences define actual integral changes of basis on every weight piece, since the Witt recursion uses only divisions on the corresponding divisible submodules. The coordinate changes and their inverses commute with restriction to every profinite test space. For composition, the intermediate pair \(G(q^m)G(q^m)^{-1}\) cancels; no inverse of a marked map is used. In particular this remains a statement about both marked maps at parameters where one of them has a kernel.

## Two integral tests

For \(p=2,\ q\equiv3\pmod4\), one label and weight \(2\), take even \(n\) and let \(r=v_2(n)\). In the original basis \(h_1^2,h_2\), the forward matrix has diagonal \(([n]_q^2,[n]_{q^2})\) and off-diagonal \(([n]_q^2-[n]_{q^2})/2\), by expansion of the original product of curves. For \(q\ne-1\), the diagonal valuations are \(2(r+v_2(q+1)-1)\) and \(r\); the off-diagonal valuation is \(r-1\). The Smith exponents are
\[
 (r-1,\; 2v_2(q+1)+2r-1).
\]
At \(q=-1\) the second factor is zero, while the first is still \(2^{r-1}\). At that same parameter the weight-two dilation map is zero. In particular, with \(n=2\), the forward map at \(-1\) has a unit factor whereas the dilation map has none. Even over the same base and at the same parameter, the markings cannot be interchanged.

For odd \(p\), fix an inactive sector that becomes active at the source, with \(q^e\ne1\). Absorb the scalar unit in \(n(q^e-1)\) by Witt multiplication and put \(A=p^a\), \(a=v_p(n(q^e-1))\ge1\). In that sector the first carry is on \(y_0^p,y_1\) in weight \(kp\). From the ghosts \(y_0\) and \(y_0^p+py_1\) the transformed map has diagonal \(A^p,Ap\) and off-diagonal \(A-A^p/p\). Because \(ap-1>a\), its Smith exponents are
\[
 (a,\;pa+1),
\]
not the exponents from the rational ghost diagonal. At \(q^e=1\) the whole block vanishes. For mixed sectors, tensor these blocks only with the pieces in complementary weights and take the direct sum over sector degrees. This calculation does not determine the higher carry blocks.

The [replay](check-varying-parameter.js) checks the finite list of identities reported by the script, including exact model compositions, native ghost valuations, and 182 complete native Smith profiles for the two tests. The native matrices are built from the product of the original complete-symmetric-function series, not the normalized formulas. Smith reduction uses precision \(p^{48}\); the asserted zero factors follow from the proofs above, not from numerical truncation. No statement here identifies a condensed model constructed independently of the original Witt tower or addresses the real metric.

The [formal-disc calculation](dyadic-formal-disc.md) keeps both original matrices under nonflat base change near the dyadic parameter \(-1\).

The [two-generator calculation](collision-window.md) extends the odd-prime collision profile up to the second carry and treats the unscaled formal disc separately.
