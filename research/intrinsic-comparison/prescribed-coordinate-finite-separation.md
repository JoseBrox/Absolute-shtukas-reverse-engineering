# Finite exponential-graph separation on prescribed rational slices

**Status and source.** This extends the [finite identity-chart selection](glazer-identity-jet-frame.md) to rational reference tuples with any specified subset of coordinates held fixed. One rational choice of the remaining arguments separates every pair of bounded integer tests except for the exact collisions forced by the prescribed rational slice. For each nonzero difference, the quantitative proof uses one application of a uniform Hermite integral estimate, not the identity chart's derivative interpolation. [Glazer's *Primitive Recursive Schanuel*, pinned theorem at lines 203–225](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L203-L225) (TeX SHA-256: `7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7`) treats supplied generally complex inputs, algebraic coefficients, simultaneous rank selection, and a nearby corrected point and relation rows. Here the reference arguments are rational and all movable arguments are **freely selected**. The resulting exponential values are real, not asserted to be rational. No full prescribed-input Schanuel or [Peano sentence](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel-isigma1.tex#L203-L247) is obtained.

## 1. Statement and forced collisions

Fix a reference tuple \(c=(A_1/Q,\ldots,A_n/Q)\) with \(A_i\in\mathbb Z\), \(Q>0\), \(n\ge1\). Fix which coordinates must remain equal to \(c_i\); the other \(r\) arguments may be selected within any prescribed positive rational tolerance \(\varepsilon\) of their respective \(c_i\). Tests are polynomials in the arguments \(Z_i\) of total degree at most \(D\) and Laurent polynomials in the graph coordinates \(W_i\), with each exponent in \([-N,N]\) and integer coefficients of magnitude at most \(H\ge1\).

For a difference of two tests form its normal polynomial as follows. In a ring with a **formal** Laurent variable \(E\), substitute
\[
  Z_i=c_i+X_i,\qquad W_i=E^{A_i}Y_i,
  \qquad X_i=0,\quad Y_i=1\quad\text{for each fixed coordinate}.
\]
Collect equal monomials after multiplying by \(Q^D\). There is one tuple of rational arguments, depending only on the reference tuple, the fixed subset, and the box and tolerance bounds, at which two tests agree **exactly when** this normal polynomial of their difference is zero. Every other difference has a uniform explicit positive rational lower bound in absolute value. The same tuple and gap work for tests on any literal coordinate restriction of this chosen chart: read such tests as ignoring the omitted variables. This does not compare independently resampled charts. If no arguments are free, the statement gives exactly the forced collisions and a quantitative nonzero gap on the fully prescribed **rational** tuple.

For a **single** nonzero prescribed coordinate \(a=P/Q_0\) in lowest terms, \(Q_0>0\), the normal form can equivalently be computed by substituting \(Z_i=a\) and keeping \(W_i\) formal. To see the equivalence, fix the free Laurent exponent tuple; the center shift on those variables only contributes a common unit power of \(E\), the translations of the free arguments are invertible, and the powers of the one fixed \(W_i\) map to distinct powers of \(E\). If \(D\ge1\), all distinct original tests separate if and only if
\[
                            \max(|P|,Q_0)>2H.
\]
Indeed, a nonzero test difference specializing to zero has a nonzero coefficient polynomial in \(Z_i\) vanishing at \(P/Q_0\). Remove its maximal initial power of \(Z_i\). The remaining constant and leading coefficients are nonzero and divisible by \(P\) and \(Q_0\), respectively, by the rational root theorem; both have absolute value at most \(2H\). Conversely \(Q_0 Z_i-P\), when \(\max(|P|,Q_0)\le2H\), is a difference of two allowable tests and vanishes on the slice. For nonzero \(a\) and \(D=0\), distinct tests always separate. At \(a=0\), use \(W_i=1\) in the normal form: there is a raw collision if \(D\ge1\) or \(N\ge1\), from \(Z_i\) or \(W_i-1\); if \(D=N=0\), only constants occur. With several fixed arguments additional Laurent collisions can occur, for instance \(W_2-W_1^2\) when the two prescribed arguments satisfy \(c_2=2c_1\).

## 2. A uniform Hermite bound at a nonzero rational endpoint

Let \(a=P_*/Q_*\ne0\) with \(P_*\in\mathbb Z\), \(Q_*>0\) integral. For an integer nonzero Laurent polynomial \(A(X)=\sum_{k=-m_0}^{m_0}u_k X^k\) with coefficient bound \(L\ge1\), we give \(|A(e^a)|\ge\lambda(a,m_0,L)\). When \(m_0=0\), take \(\lambda=1\). Otherwise define integers
\[
 \begin{gathered}
 m=2m_0,\quad R=m+1,\quad B=\max(1,m|P_*|),\quad T=2B,\quad G=T^R,\\
 C=2RL B\,3^B,\quad S=2G^2+2CG+L,\qquad
 \ell=1+2S Q_* |P_*|\,m!,\\
 J=(R\ell)!(Q_*+T)^{R\ell},
 \qquad \lambda(a,m_0,L)=\frac{1}{2J\,3^{m_0|P_*|}} .
 \end{gathered}
\]
Choose \(k_0\) with \(u_{k_0}\ne0\), and set \(b_k=(k-k_0)P_*/Q_*\), \(\beta_k=Q_*b_k\). Use only indices with \(u_k\ne0\). Define
\[
 f(x)=\frac{(Q_*x)^{\ell-1}}{(\ell-1)!}
           \prod_{k\ne k_0}(Q_*x-\beta_k)^\ell,\qquad
 F=\sum_{j=0}^{\deg f}f^{(j)} .
\]
Expanding the numerator at any \(b_k\) gives integral Taylor coefficients because \(Q_*b_k\) is integral. At every nonzero node the derivatives of orders below \(\ell\) vanish; the others are integers divisible by \(\ell\) since \(j!/(\ell-1)!\) is. At the zero node only order \(\ell-1\) is exceptional. Its value \(Q_*^{\ell-1}\prod_{k\ne k_0}(-\beta_k)^\ell\) is a unit modulo \(\ell\): every prime factor of \(Q_*\) and of the nonzero \(\beta_k\) divides \(Q_*|P_*|m!\), and \(\ell\equiv1\pmod{Q_*|P_*|m!}\). Hence \(\sum_k u_k F(b_k)\) is a nonzero integer, as its residue is a unit times \(u_{k_0}\) and \(0<|u_{k_0}|<\ell\). This argument does not require \(\ell\) to be prime.

Since \(F'-F=-f\), integration gives
\[
 e^{b_k}F(0)-F(b_k)=\int_0^{b_k}e^{b_k-x} f(x)\,dx
\]
with the usual orientation also for negative \(b_k\). On each segment the numerator factors have modulus at most \(T\), its length is at most \(B\), and \(e^{b_k-x}\le3^B\). For \(s=(\ell-1)/2\ge S\) the bound \((2s)!\ge s^s\) gives
\[
  \frac{T^{R\ell}}{(\ell-1)!}
       \le G(G^2/s)^s\le G\,2^{-s}\le G/(s+1).
\]
The weighted sum of the integrals thus has absolute value at most \(CG/[2(s+1)]<1/2\). The numerator's coefficient \(\ell_1\)-norm is at most \((Q_*+T)^{R\ell}\), so \(|F(0)|\le J\). It follows that \(\left|\sum_k u_ke^{b_k}\right|\ge1/(2J)\); multiplying by \(e^{k_0a}\ge3^{-m_0|P_*|}\) proves the stated nonzero gap. In particular the proof supplies nonvanishing rather than assuming a qualitative transcendence theorem.

## 3. One rational sampling denominator for all tests

Write \(B_c=\max(1,Q,\max_i|A_i|)\). After normalization, the exponent of \(E\) has magnitude at most \(N_E=N\sum_i |A_i|\), while each free \(Y_i\) retains its exponent bound \(N\). Each integral normal coefficient is bounded by
\[
             H_0=2H(2N+1)^n\binom{n+D}{D}(2B_c)^D .
\]
Indeed each original monomial contributes binomial factors of product at most \(2^D\), products of numerator and denominator powers of total degree at most \(D\), and an integer coefficient of size at most \(2H\). The remaining factor bounds the number of original monomials.

On the free coordinates use \(X_i=v_i t,\ Y_i=e^{v_i t}\), with positive primitive direction \(v_1=1,\ v_i=K^{q^{i-2}}\) for \(2\le i\le r\), where \(q=\max(2,D+1)\) and \(K=2+2\max(H_0,N)\). If \(r=0\) take the empty vector. Put \(A=N\sum_i v_i\), \(V=\max(1,v_1,\ldots,v_r)\), and \(H_1=H_0\binom{r+D}{D}V^D\). The resulting scaled difference is formally
\[
             Q^D(\text{difference})
                 =\sum_{k,b} C_{kb}(t)\,E^k e^{bt},
 \qquad |k|\le N_E,\quad |b|\le A,\quad
 C_{kb}\in\mathbb Z[t],\quad \deg C_{kb}\le D .
\]
A nonzero normal polynomial gives at least one nonzero \(C_{kb}\). First, two distinct Laurent exponent tuples give different frequencies \(b=\sum_i\nu_i v_i\) by leading-term domination in base \(K\), since the coefficient differences are at most \(2N<K-1\). Next, at fixed \(k,b\) and remaining argument degree \(j\), two distinct monomials with exponent tuple \(\gamma\) yield distinct powers \(K^{\sum_{i\ge2}\gamma_i q^{i-2}}\): radix \(q\) recovers \(\gamma_i\) for \(i\ge2\) and \(j\) then recovers \(\gamma_1\). Leading-term domination now detects their coefficient polynomial because the heights are at most \(H_0<K-1\). At \(r=0\) there is no monomial or frequency comparison to make. Each ordinary coefficient of \(C_{kb}\) has magnitude at most \(H_1\) by the count of monomials and the bound \(\prod v_i^{\gamma_i}\le V^D\).

Choose
\[
 M=1+\max\{2A,H_1,\lceil2V/\varepsilon\rceil,1\},
                   \qquad t=\frac1{QM} .
\]
The tolerance term can be omitted if no tolerance is requested. This makes \(v_i t<\varepsilon\) on every free coordinate. At the sample \(E=e^{1/Q}=(e^t)^M\). The Laurent exponents \(Mk+b\) of different pairs \((k,b)\) are distinct: a difference in \(Mk\) has magnitude at least \(M>2A\) if \(k\) differs. Moreover no nonzero \(C_{kb}\) vanishes at \(1/(QM)\). Removing any initial power of its argument leaves a nonzero polynomial whose leading coefficient has absolute value at most \(H_1<QM\), contradicting the rational root theorem if that rational were a root.

Consequently multiplying the sampled scaled difference by \((QM)^D\) gives a nonzero Laurent polynomial in \(e^t\) whenever the normal form is nonzero. Its exponent bound is \(m_0'=MN_E+A\) and its coefficient bound is \(L'=(D+1)H_1(QM)^D\). One application of the preceding Hermite estimate yields
\[
           |\text{test difference}|
              \ \ge\ \frac{\lambda(t,m_0',L')}{Q^D(QM)^D}.
\]
A zero normal form gives exact equality by substitution. The tuple and gap are selected before either test, and the formulas use primitive-recursive integer and rational operations. The circle estimate and the derivative interpolation of the identity-chart proof are not needed for this separate selection argument. The resulting numerical gap is not claimed to be sharper than theirs.

## Reproduction and limits

Run the [companion checker](../../computations/check_prescribed_coordinate_separation.py) with Python 3 (standard library only). It checks 36 composite-modulus Hermite congruences, 32,376 rational-root tests, and 18,744 certified Laurent interval signs. A separate exact substitution routine inside the checker verifies 288 shifted rational Laurent identities over all eight fixed subsets of \((-2/3,1/3,1/6)\), including eight zero normal forms. The quantitative nonzero estimate is proved by the integral argument, not extrapolated from these controls.

The theorem distinguishes bounded integer tests on a chosen real rational-coordinate chart. It neither supplies rank or relation rows at a prescribed input nor settles separation with arbitrary real or complex prescribed arguments or unrestricted algebraic coefficients. It makes no claim to a native arithmetic tensor frame or to an identification outside these literal coordinate restrictions.
