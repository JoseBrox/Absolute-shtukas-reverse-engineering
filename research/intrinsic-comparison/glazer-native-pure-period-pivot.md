# An effective transcendental pivot on the native pure-period slice

**Result (scoped Glazer comparison).** On the [typed period slice](glazer-typed-period-slice.md) with no Gaussian offset, put
\[
 \theta=2\pi i,\qquad z_j=m_j\theta/Q,\qquad W_j=\zeta_Q^{m_j},
\]
with supplied integers \(Q\ge1\) and at least one \(m_i\ne0\). There is an explicit primitive-recursive integer bound in \(H,Q,(m_j)\) giving a uniform nonzero gap for **all** one-coordinate algebraic-polynomial tests of Glazer's height \(H\) on the actual pivot \(z_i\), together with \(a-1\) independent exact integer zero rows on this same point. This treats a lifted source coordinate, not just the torsion values \(W\). It is an instance of the *shape* of the [primitive-recursive Schanuel alternative, Theorem 1](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L149-L225); it does not give the source's \(B\le H^{c(D)}\), a PA or \(I\Sigma_1\) derivation, or the alternative for arbitrary inputs.

## An integer-polynomial gap at the period

For a nonzero \(P\in\mathbf Z[T]\) of degree at most \(d\) and coefficient bound \(C\), take \(d,C\ge1\). Put
\[
\begin{gathered}
 R=C+1,\quad V=dR,\quad D_*=2C,\quad M=D_*V,\quad K=2^d,\quad A=(2M)^K,\\
 E=KV3^{2V},\quad L=D_* K M^K,\quad s=L!\max(2A^2,2EA,1),\quad \ell=2s+1,\\
 b=K\ell,\quad N_0=b!(D_*+M)^b,\quad T_0=2N_0 3^R(1+3^R)^d.
\end{gathered}
\]
Then \(|P(\theta)|\ge T_0^{-d}\). The constant case is immediate. Otherwise let \(\alpha_j\) be the roots with multiplicity; the Cauchy bound gives \(|\alpha_j|\le R\). Put \(\beta_j=\alpha_j/2\), \(D=2|\operatorname{lc}(P)|\), and let \(\gamma_S\) be all subset sums of the \(\beta_j\), with multiplicity. There are at most \(K\), and \(|\gamma_S|\le V\). The numbers \(D\gamma_S\) are algebraic integers. Let \(g_0\) count zero sums and put \(G(Y)=\prod_{\gamma_S\ne0}(Y-D\gamma_S)\). The subset multiset is Galois invariant, so \(G\in\mathbf Z[Y]\). Also \(1\le |D G(0)g_0|\le L\), which implies \(\gcd(\ell,DG(0)g_0)=1\).

Take the Hermite auxiliary polynomial
\[
 f(X)=\frac{(DX)^{\ell-1}G(DX)^\ell}{(\ell-1)!},
 \qquad V_f(X)=\sum_{k=0}^{\deg f}f^{(k)}(X),
 \qquad J=\sum_S V_f(\gamma_S).
\]
At nonzero \(\gamma_S\), all derivatives of order below \(\ell\) vanish. At zero, the only such derivative that can survive has order \(\ell-1\), with value \(D^{\ell-1}G(0)^\ell\). Derivatives of order at least \(\ell\) at every \(\gamma_S\) are integral and divisible by \(\ell\) in the ring of integers: their expansion in the integral variable \(D\gamma_S\) has the factor \(k!/(\ell-1)!\). Therefore \(J\) is a rational algebraic integer by Galois invariance, and
\[
 J\equiv g_0D^{\ell-1}G(0)^\ell\pmod\ell
\]
in \(\mathbf Z\), by contraction from the ring of integers. In particular \(|J|\ge1\). No primality of \(\ell\) is required.

The identity \((e^{-X}V_f(X))'=-e^{-X}f(X)\) along the segments from 0 to \(\gamma_S\) gives
\[
 J=V_f(0)\prod_j(1+e^{\beta_j})-\sum_S\int_0^{\gamma_S}e^{\gamma_S-u}f(u)\,du.
\]
On these segments, \(|Du|\le M\), every factor of \(G(Du)\) is at most \(2M\), and \(|e^{\gamma_S-u}|\le e^{2V}\). Thus the error has modulus at most \(EA^\ell/(2s)!\le EA(A^2/s)^s<1/2\). The coefficient sum of \((DX)^{\ell-1}G(DX)^\ell\) in absolute value is at most \((D_*+M)^b\), and its degree is at most \(b\); hence \(|V_f(0)|\le N_0\). The product of the \(1+e^{\beta_j}\) consequently has modulus at least \(1/(2N_0)\). Bounding the other factors by \(1+3^R\) isolates any one factor. Along the segment from \(\theta\) to \(\alpha_j\), the real part is at most \(R\); since \(e^{\theta/2}=-1\) this gives \(|1+e^{\alpha_j/2}|\le3^R|\alpha_j-\theta|\). Each distance is therefore at least \(T_0^{-1}\), which proves the asserted gap after multiplication. All displayed bounds can be computed without finding the roots.

## Full one-coordinate algebraic tests and exact zero rows

Glazer's \(\mathscr A_1(H)\) consists of polynomials of degree at most \(H\) whose coefficients lie in a field of degree at most \(H\) and have joint affine logarithmic Weil height at most \(H\). In particular each individual height is at most \(H\). Let \(L_h=3^{H^2}\) and \(D_h=L_h^{H+1}\). Each minimal-polynomial leading coefficient and absolute value of each conjugate are bounded by \(L_h\), by the standard height formula for the primitive minimal polynomial. The product \(D_0\) of these leading coefficients for all coefficients of \(P\) is a positive common integral denominator at most \(D_h\).

Fix a nonzero \(m=m_i\). For \(F(T)=D_0Q^H P(mT/Q)\), each conjugate coefficient is at most \(C_h=D_hL_h(1+|m|+Q)^H\) in modulus. The field norm of \(F\), taken as a polynomial product over embeddings, is nonzero and integral over \(\mathbf Z\), of degree at most \(H^2\) and coefficient bound \(((H+1)C_h)^H\). Apply the integer gap to this norm. All other conjugate evaluations at \(\theta\) have absolute value at most \((H+1)C_h8^H\), using \(|\theta|<8\). Dividing the norm lower bound by their upper product and by \(D_0Q^H\) gives an explicit reciprocal integer bound \(1/N\) for \(|P(z_i)|\), uniform for the whole \(\mathscr A_1(H)\). For example take
\[
 N=T_0^{H^2}D_hQ^H((H+1)C_h8^H)^H,
 \quad T_0\text{ evaluated at }d=H^2,\ C=((H+1)C_h)^H.
\]
Take \(B\) at least \(H\), the binary length of \(N\), and \(\max_j|m_j|\). Then \(|P(z_i)|\ge e^{-B}\). The \(a-1\) rows \(m_j e_i-m_i e_j\) for \(j\ne i\) are independent with each coordinate bounded by \(B\), and vanish exactly at the unchanged \(z'=z\). Thus there is no point displacement and no conflation of residue identity with exact zero. For example \((\theta,\theta/2)\) and \((2\theta,\theta/2)\) have the same torsion \(W=(1,-1)\) but different exact relation rows \((1,-2)\) and \((1,-4)\). The pivot really uses the lifted source.

The [exact SymPy control](../../computations/check_glazer_pure_period_hermite.py) exercises multiplicities and deliberately bad moduli in the Hermite congruence and checks an explicit quadratic-field norm. It is not a computation of the enormous uniform bound.
