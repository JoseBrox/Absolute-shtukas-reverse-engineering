# Finite quadratic prime windows with a prescribed local prefix

**Status.** Two unconditional finite-family extensions and a positive planted example. A last comparison uses external Dirichlet GRH and is explicitly conditional. In all cases the field family varies with the scale. The moment is centered against the same rational prime data, not against an unproved absolute rational power error.

## 1. Arbitrary ordinary prefixes through a logarithmic length

Fix \(A\ge1\), \(U=x^A\), \(q\in[U,2U]\) prime, and \(L\le C_0\log U\). Prescribe any quadratic étale \(\mathbf Q_p\)-algebra at each odd \(p\le L\), including either ramified unit class. Require splitting at 2 and \(q\). There is one squarefree progression family giving exactly these local algebras and the prescribed-q, arbitrary fixed higher-moment estimates of the previous polynomial-height note. In particular the logarithmic discriminant is \(O_{A,C_0,k,J}(\log U)\), with a prescribed polynomial exceptional order, uniformly on the same polynomial window \([x,U]\).

Let \(r\) be the product of those odd prefix primes whose prescribed algebra is ramified, and let \(M=8q\prod_{3\le p\le L}p\). Choose units \(a\bmod M\) by CRT as follows. At primes outside \(r\) require the Legendre sign of \(r a\) to be the prescribed unramified sign. At primes in \(r\), require the Legendre sign of the unit \((r/p)a\) to be the prescribed ramified unit class. Impose \(r a\equiv1\pmod {8q}\). This is legitimate since \(q>L\) and \(r\) is odd. Take all squarefree \(E\equiv a\pmod M\) on a progression of \(H=\lceil x^D\rceil\) consecutive steps, and put \(d=rE\). The residue constraints make \((r,E)=1\), so \(d\) itself is squarefree; it is 1 mod 8 and gives the prescribed full local étale algebra at each prefix prime, not just its unramified trace. At a ramified odd \(p\), the squareclass is \(p\) times the specified unit modulo squares. Distinct \(E\)'s give distinct fields.

The squarefree count is \(H\prod_{p\nmid M}(1-p^{-2})+O(\sqrt{MH})\), with absolute main density bounded below. On the active comparison range \(p\ge x^{1/3}\), every prime apart from the removed \(q\) is coprime to \(Mr\) for large \(x\). Thus the sign for \(d\) is the corresponding sign for \(E\) times the fixed sign of \(r\). The truncated Möbius/Gauss sum with even-power unit conditions is unchanged, with error \(O_k(R\sqrt m\log(2m)/H+1/R+\sqrt{M/H})\) after normalization, where \(m\) is the modulus of the active odd-support Jacobi character and \(R\) the sieve truncation. By Chebyshev, \(\log M\le\log(8q)+O(L)=O_{A,C_0}(\log x)\), and also \(\log r=O(L)\). Taking the fixed exponent \(D\) large enough for the desired error therefore preserves the prior moment proof and makes \(\log |\operatorname{Disc}|=\log(rE)=O(\log U)\). The cutoff, verified derivative, ramified-prime cost and polynomial-window net arguments apply literally to the same actual weights. The height power constant depends on the desired exception rate; this is not the short-height exponent in §2 below.

## 2. A reference local prefix through \(\log U\log\log U\)

The following trades arbitrary prescribed residues for a **given reference squareclass**. Let \(d_0>0\) be squarefree, possibly \(1\) (the split reference), with \(d_0\le U^\beta\), \(0\le\beta<\gamma<1\). Fix \(q\in[U,2U]\) split in the reference squareclass. Put \(m=\#\{p:3\le p\le L\}\), and assume
$$
 2^m\le U^\eta,\qquad
 \eta<(\gamma-\beta)/2,
 \qquad \beta+\eta<\min\{\gamma-2\delta,\ (1-2\delta)/A\}
$$
for some fixed \(\delta>0\). For large \(x\) there is a family of at least
$$
 \gg_{\beta,\gamma} U^{\gamma-\beta-\eta}/(\log U)^2
$$
distinct real quadratic fields of discriminant at most \(U^\gamma\), with \(q\) split and with the same full local quadratic algebras as \(d_0\) at **every** prime through \(L\). All but a power-small fraction have the rational-centered original paired moment \(O(t^{-\delta})\) simultaneously for every \(t\in[x,U]\).

**Construction and count.** Put \(Y=\tfrac12(U^\gamma/d_0)^{1/2}\). Take the primes \(r\in[Y/2,Y]\), avoiding divisors of \(d_0\). These primes exceed both \(L\) and 2 and are below \(q\) for large \(U\); the entropy bound on \(m\) and the PNT imply \(L=O(\log U\log\log U)\). By the PNT there are \(N\gg Y/\log Y\). Group them by residue modulo 8, Legendre signs at the \(m\) odd prefix primes, and their sign at \(q\). There are at most \(8\cdot2^m\) buckets. For distinct primes \(r,s\) in the same bucket, \(rs\) is a square unit at every prefix prime and at \(q\) (at 2 use \(rs\equiv1\pmod8\)). Thus \(d=d_0rs\) gives precisely the required completions, including ramified ones. It is squarefree and nontrivial, and the fundamental discriminant is at most \(4d_0rs\le U^\gamma\). Distinct unordered pairs give distinct radicands. Cauchy–Schwarz bounds the number of such pairs below by \(\tfrac12(N^2/(8\cdot2^m)-N)\). The strict \(\eta<(\gamma-\beta)/2\) makes the diagonal subtraction negligible and gives the claimed lower count.

**Uniform analytic estimate on the selected subfamily.** Use the argument of the previous small-height note, §3, with [Heath-Brown's quadratic large sieve, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa72/aa7234.pdf#page=2), threshold \(U^\gamma\), and the same fixed \(q\). For clarity about the reference squareclass: write \(d=2^e d'\) with \(e\in\{0,1\}\) fixed by \(d_0\) and \(d'\) odd squarefree. The residue class of \(d'\) modulo 4 is fixed by the reference because \(rs\equiv1\pmod8\). Reciprocity changes \((d/p)\) to \((p/d')\) times the fixed prime coefficient \((2/p)^e(-1)^{((d_0/2^e-1)/2)((p-1)/2)}\) at every active odd prime; this remains true when \(p\mid d\) (both sides vanish). Absorb the coefficient before applying the sieve. Hence the mean-square estimate for the weighted prime sum and for its scale derivative incurs only the density loss \(\ll U^{\beta+\eta}(\log U)^2\) on the collision family compared to an ambient normalization of \(U^\gamma\). On dyadic scale blocks use the integral bound on the supremum from the preceding note (not a pointwise net). Thus the exceptional fraction is
$$
 O_{A,\gamma,\beta,\eta,\delta,\epsilon}\!left(
 x^\epsilon U^{\beta+\eta}(x^{2\delta-1}+U^{2\delta-\gamma})\right)
$$
for each \(\epsilon>0\), absorbing fixed logarithmic rates; the hypotheses make this a power saving for small enough \(\epsilon\). The same cutoff estimates and the uniform \(O((\log t)^2/t)\) correction for ramification apply, as \(\log d=O(\log U)\). Nonnegativity also gives the preceding one-sided consequence for all finite prime sets in each passing field.

By the PNT, \(L=c\log U\log\log U\) has \(m=(c+o(1))\log U\), so any \(c\log 2\) strictly below the available \(\eta\) works. This is a genuine unconditional gain over encoding fixed residues by CRT, at the shorter height \(U^\gamma\). Taking \(d_0\) fixed preserves arbitrary prefixes realized in that fixed reference, with \(\beta=0\) replaced by any arbitrarily small positive \(\beta\) unless \(d_0=1\); for any fixed positive reference the same proof with constants depending on \(d_0\) allows \(\beta=0\) directly. It does **not** permit independently chosen signs at all primes through that longer length.

**Entropy boundary.** If every unramified split/inert prefix through \(L\) were realized at discriminant at most \(U^\gamma\), the \(2^m\) distinct sign patterns would require \(2^m\ll U^\gamma\) distinct quadratic fields, even before imposing \(q\) or an estimate. Consequently \(L\le(\gamma/\log 2+o(1))\log U\log\log U\) is necessary for that arbitrary-prefix problem. This shows the length order available for the all-split or one-reference construction is the same as the entropy ceiling for all patterns, not that its coefficient is optimal or that the ceiling applies to all-split alone.

**Sharper density estimate for a fixed twist.** One can apply the sieve to $rs$ rather than $d_0rs$. The fixed factor $(d_0/p)$ is absorbed in the prime coefficient (including its ramified zeros). The squarefree sieve cap then has size $O(U^\gamma/d_0)$, while the collision family has a proportion $\gg 2^{-m}/(\log U)^2$ of that size. The same scale-block proof gives an exceptional fraction bounded by
$$
 O\!\left(x^\epsilon 2^m
     [x^{2\delta-1}+d_0U^{2\delta-\gamma}]\right).
$$
A sufficient condition is therefore $\eta<(1-2\delta)/A$ and $\beta+\eta<\gamma-2\delta$, still with $\eta<(\gamma-\beta)/2$ for the pair count. This removes the reference-height exponent from the low-scale term.

For arbitrary **ramified as well as unramified** local prescriptions, the all-ramified prefix alone forces the product of its odd primes to divide the discriminant. Consequently the order $L=O(\log U)$ in the fully arbitrary statement is optimal in order of magnitude; the larger entropy length above is a bound for unramified sign patterns, and the longer existence theorem prescribes just one reference.

## 3. Positive planted deviations at a smaller height

The earlier two-sided planted obstruction at exponent \(0<\delta<1/2\) used exact CRT and logarithmic discriminant \(O(T^{1-\delta})\). For the **positive** deviation with a split low prefix, collision signatures improve this to \(O(T^{1-\delta}/\log T)\). Use either the fixed positive compact filter or the original paired moment at \(x=T\) with \(T\le q\le T^B\) and a prescribed split \(q\). In the compact case a fixed interior prime interval has weights \(\asymp \log T/T\); in the paired case use \(T<p\le2T\), with weights \(a_p=\log p[K_T(p)-K_{qT}(p)]\asymp_B\log T/T\) there. Select \(m_1=\lceil C' T^{1-\delta}/\log T\rceil\) such charge primes, avoiding \(q\), and let \(m_0\) count odd primes through the desired split prefix \(L\le T^{1-\delta}\). They are disjoint at large scale. Choose auxiliary primes \(r\) in a dyadic range of size
$$
 Y\asymp 2^{m_0+m_1}T^{D}(1+m_0+m_1),
$$
where \(D\) is fixed sufficiently large. They exceed the observation cutoffs (in the paired case take \(Z=qT^2\)). Group by signatures at all the indicated primes, \(q\), and by residue modulo 8. The PNT and pigeonhole give a bucket of size \(N\gg T^{D-1}\), increasing the constant or \(D\) if needed. Its distinct unordered prime products are all true real quadratic discriminants, split at every charge and prefix prime and at \(q\).

The crucial extra fact is not just existence of a collision. For any unplanted prime in the finite observation the average of its product sign over the distinct pairs in this **same** bucket is
$$
 \frac{(\sum_{r\,{\rm in\ bucket}}(r/p))^2-N}{N(N-1)}\ge -\frac1{N-1}.
$$
No uniformity of the auxiliary primes' unplanted signs is needed. All weights are nonnegative, and the total observed weight is \(O(1)\) for the normalized compact band or \(O_B(\log T)\) for the paired moment. Hence the average centered identity-label error is at least half the charge mass minus \(O_B(\log T/N)\); the discarded paired tail is \(O(T^{-1})\). Taking \(C'\) large gives some field with positive deviation at least the prescribed constant times \(T^{-\delta}\). Its log-discriminant is bounded by
$$
 2(\log 2)(m_0+m_1)+O_{B,C',D}(\log T)
 = O_{B,C',\delta}(T^{1-\delta}/\log T).
$$
For the full allowed split prefix this saves a logarithm over the earlier CRT planting. The positivity of the pair average is one-sided: it does **not** prove the negative deviation at this height, and in particular is not a counterexample to the identity-only lower compact estimate. The two-sided ordinary CRT construction remains valid at its previously stated height.

**Conditional comparison of the missing sign.** Under external GRH for the quadratic Dirichlet characters of conductors used in the prescription, the same smaller log-discriminant order works for arbitrary prefix signs and either planted sign. Briefly, prescribe the \(s\) odd-prime signs (including the split \(q\)) on a prime discriminant \(r\equiv1\pmod8\) in \([Y,2Y]\). Expand its indicator as the Fourier average of the \(4\cdot2^s\) characters of these conditions. The standard GRH prime-character estimate \(\sum_{Y<r\le2Y}\chi(r)=O(\sqrt{Y}\log^2(2MY))\) for a nonprincipal character with conductor dividing \(M\) follows from the quadratic special case of the [Lagarias–Odlyzko explicit formula and GRH estimate](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=35), or directly for Dirichlet L-functions. All Fourier terms but the all-trivial one are nonprincipal by the Chinese remainder theorem. The count is \((\pi(2Y)-\pi(Y))/(4\cdot2^s)+O(\sqrt Y\log^2(2MY))\). Inserting the sign at any additional unplanted prime in the finite observation gives no principal term (the new local factor is nonprincipal); include that prime in the conductor bound. Choosing \(Y=4^s T^{D}\) with fixed sufficiently large \(D\) gives relative error \(O(T^{-2})\) for the count and these additional sign means because \(\log(MY)\) is polynomially bounded in \(T\); then the desired planted sign dominates. This proves only a conditional comparison at the same logarithmic order, not an unconditional lower bound on discriminant or a proof of GRH.

**Conditional near-entropy result for most arbitrary prefixes.** The same external character GRH gives a stronger aggregate statement under the short height in §2. Let \(Y=U^\gamma\) and take the base prime discriminants \(D\in[Y/2,Y]\), \(D\equiv1\pmod8\), with \(q\) split, for any given \(q\in[U,2U]\). The character estimate gives base count \(N\asymp Y/\log Y\). For each of the \(2^m\) allowed unramified prefix sign patterns let \(N_\sigma\) be its count in this base. Every nontrivial Fourier coefficient of the counts is \(O(\sqrt Y(\log U)^{O(1)})\): the two base filters only add the characters modulo 8 and at \(q\), so a nonempty prefix sign product is still nonprincipal. Here \(L=O(\log U\log\log U)\), so the logarithm of the full conductor bound is polynomial in \(\log U\). Parseval on the sign cube yields
$$
 \sum_\sigma |N_\sigma-N/2^m|^2
 \ll Y(\log U)^{O(1)}.
$$
For \(2^m\le U^\eta\), \(\eta<\gamma\), all but a proportion \(U^{\eta-\gamma+o(1)}\) of patterns therefore have \(N_\sigma\asymp N/2^m\). This reaches the counting ceiling in the limiting coefficient for **most** arbitrary sign patterns, not necessarily every one. The unconditional large-sieve/scale-derivative proof from the preceding small-height note bounds the failing fraction in the whole base by \(\epsilon_U\ll U^{-\omega}\) for some \(\omega>0\) if \(\delta<\gamma/2\), because passing from all discriminants to this base costs only \(O(\log U)\) density. For each dense pattern having bad fraction larger than \(\sqrt{\epsilon_U}\), at least \(\gg\sqrt{\epsilon_U}N/2^m\) of its fields are bad. The count of such patterns is therefore \(O(\sqrt{\epsilon_U}2^m)\). Consequently most arbitrary prefixes, almost up to the entropy ceiling, have a power-small exceptional fraction for the same uniform window and unchanged range \(\delta<\gamma/2\). Only prefix equidistribution here uses the external GRH input; the averaged paired estimate does not.

**Scope.** These fields share linked finite local algebras or controlled quadratic reference prefixes, but the prefix length and the fields depend on the observation scale. No compactness or passage to a fixed number field on unbounded windows is justified. The exact finite checker tests the local reference twist, arbitrary ramified-prefix CRT, and the bucket-pair sign average. It does not evaluate the asymptotic large sieve, prove the rational baseline, or replay Lean.

**Exact control.** The [reproducible finite checker](../../computations/check_quadratic_prefix_windows.py) was rerun with Python 3.12.16; these finite checks are not asymptotic evidence used in place of proofs.
