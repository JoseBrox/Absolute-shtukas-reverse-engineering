# AHE30–31 — Discriminant-controlled base change and a genuine varying-field obstruction

CP-H06; H-004 (CP-082). Uses AHE1–3 (AHE1–2 accepted in CP-HM1), AHE6–7. New claims proved below, independent review pending. This is a result on the actual reduced-conductor arithmetic Hodge extension, with its prescribed metric, not on an auxiliary lattice.

## AHE30. Full-size stability with explicit root-discriminant charge

Write \(S_K=\exp(s(U_{E/K}))\), with zero allowed, for a semistable elliptic curve \(E/\mathbf Q\) base changed to a number field \(K\). Put \(A=\|w\|^2=(i/2)\int w\wedge\bar w\) in the accepted AHE1–2 normalization, \(N=N_E\), and \(\mathrm{rd}(K)=|D_K|^{1/[K:\mathbf Q]}\). Then

\[
 \boxed{\quad S_{\mathbf Q}/\mathrm{rd}(K)^2\ \le S_K\le S_{\mathbf Q}.\quad} \tag{30.1}
\]

If \(K/\mathbf Q\) is Galois, the exponent 2 can be replaced by 1. These estimates have absolute constants exactly as written, and apply even when degrees are unbounded. They do not assert stability with an absolute constant over arbitrary fields without a discriminant restriction.

**Actual stable lattice.** A minimal rational Weierstrass equation remains minimal locally in \(K\): at a good prime its discriminant is a unit, and at a multiplicative prime \(c_4\) is a unit. The regular semistable model after resolution at the latter prime has the AHE1 reduced nodal quotient. The proof of AHE1 by the primitive second-kind Čech lift and the ordinary/dualizing differential quotient applies over the DVR \(O_{K,\mathfrak P}\): a node on the regular model has the local equation \(xy=\pi_{\mathfrak P}\) after strict henselian localization; its residue sees the same abscissa on the minimal Weierstrass cubic, independent of the number of components. Thus \(w,v=xw\) give the global stable de Rham lattice and the actual admissible primitive lifts have coefficients
\[
 m\in O_K,\quad m\equiv r_p\pmod{\mathfrak P}
 \quad (p\mid N,\ \mathfrak P\mid p).
\]
Here \(r_p=-x_p\) in the rational residue field. The difference ideal is \(J=\prod_{p\mid N}\prod_{\mathfrak P\mid p}\mathfrak P\), not \(NO_K\) in the ramified case. Let \(\alpha\) denote the real Hodge coefficient of \(v\) along \(w\). The exact normalized norm of a lift is
\[
 (A/\pi)R(m),\qquad R(m)^2=[K:\mathbf Q]^{-1}\sum_\sigma|\sigma(m)+\alpha|^2 .
\]
This follows from the same conjugate Hodge component and quotient norm as AHE2; all archimedean base changes of the rational curve have the same metric. The rational admissible coefficients are precisely the original rational coset. In particular \(S_K\le S_{\mathbf Q}\le AN/(2\pi)\). Minima exist by discreteness of the Minkowski lattice.

**Nonrational lift estimate.** Suppose \(m\notin\mathbf Q\), put \(L=\mathbf Q(m)\), \(d=[L:\mathbf Q]\ge2\), and let \(F\) be its monic minimal polynomial. The conditions descend to \(O_L\) (contraction of every residue prime), and the RMS norm is unchanged. For its complex roots \(m_i\),
\[
 \sum_{i<j}|m_i-m_j|^2=d\sum_i|m_i+\alpha|^2-|\sum_i(m_i+\alpha)|^2
 \le d^2 R(m)^2 .
\]
Applying AM–GM to the pairwise squared differences gives
\[
 |\mathrm{disc}(F)|^{1/(d(d-1))}\le \sqrt{2d/(d-1)}\,R(m).
\]
For each \(p\mid N\), view the \(d\) embeddings into \(\overline{\mathbf Q}_p\) and normalize \(v_p(p)=1\). If embedding \(i\) belongs to a prime of ramification index \(e_i\), then \(v_p(m_i-r_p)\ge1/e_i\). All pair differences have valuation at least \(1/d\), so \(v_p(\mathrm{disc}(F))\ge d-1\). Also
\[
 \min(1/e_i,1/e_j)\ge1/e_i+1/e_j-1.
\]
Let \(a_p=v_p(D_L)/d\). The local different exponent is at least \(e_{\mathfrak p}-1\), and each prime contributes \(e_{\mathfrak p}f_{\mathfrak p}\) embeddings. Hence
\[
 a_p\ge1-d^{-1}\sum_i1/e_i,\quad
 {v_p(\mathrm{disc}(F))\over d(d-1)}
 \ge 2d^{-1}\sum_i1/e_i-1\ge 1-2a_p.
\]
Taking products, using nonnegative valuations of the integral nonzero polynomial discriminant at all other primes, yields
\[
 R(m)\ge \sqrt{(d-1)/(2d)}
      \max\{N^{1/d},N/\mathrm{rd}(L)^2\}. \tag{30.2}
\]
The root discriminant is nondecreasing under extension by the relative discriminant formula. Thus every nonrational admissible lift has norm at least \(AN/(2\pi\mathrm{rd}(K)^2)\ge S_{\mathbf Q}/\mathrm{rd}(K)^2\), whereas rational lifts have norm at least \(S_{\mathbf Q}\). This proves (30.1).

For Galois \(K\), choose \(\gamma\) with \(m-\gamma m\ne0\). Its difference lies in \(J\), hence its RMS is at least \(\mathrm{Norm}(J)^{1/[K:\mathbf Q]}=\prod_{p\mid N}p^{1/e_p}\) by AM–GM and divisibility of the integer norm. The triangle inequality gives \(2R(m)\ge \mathrm{Norm}(J)^{1/[K:\mathbf Q]}\). The different bound gives \(\prod_{p\mid N}p^{1/e_p}\ge N/\mathrm{rd}(K)\). This proves the claimed improvement. The argument does not require the field to be fixed.

**Consequences with scope.** In degree at most \(D\) a nonrational lift has norm at least \(A N^{1/D}/(2\pi)\); in bounded root discriminant, the actual size is stable up to an absolute factor depending only on the bound, even without a degree bound. A sublinear \(\log\mathrm{rd}(K)=o(h_F)\) budget therefore suffices for transfer of a hypothetical rational lower-size exponent with slack. Neither hypothesis alone proves that rational lower-size inequality. For the AHE6 low-dyadic stable Frey coset there is no rational admissible coefficient. Applying the same polynomial discriminant argument to the odd nodal residue conditions, with \(A_{\rm raw}\) and \(R_{\rm odd}\) of AHE6–7, gives
\[
 S_K\ge {A_{\rm raw}\over2\pi}
 \max\{R_{\rm odd}^{1/[K:\mathbf Q]},R_{\rm odd}/\mathrm{rd}(K)^2\}
\]
on the actual stable fields in AHE6 (using exponent 1 on root discriminant for Galois fields). The existing exact dyadic lattice is retained; no additional dyadic enlargement is used. This is a uniform bounded-degree nonrational-lift estimate. It does not convert the factor \(R_{\rm odd}\) into a power of height without an independent arithmetic theorem, so the fixed-field AHE7 barrier persists.

## AHE31. Counterexample when the stable field is unrestricted and its cost omitted

Here is a general elementary way of making the residue coset contain a small nonrational algebraic integer. Let \(N>1\) be squarefree and odd, prescribe \(r_p\in\mathbf F_p\) for \(p\mid N\), and let \(R>1\). Choose \(k\ge1\) with \(2N R^{-k}/(1-R^{-1})<1\). For each \(p\mid N\), choose a power \(q_p\) of \(p\) with \(q_p\ge k\) and \(q_p\ge p\), and put \(d=\prod q_p\). By CRT construct
\[
 F(X)=X^d+\sum_{j=1}^d c_jX^{d-j},\quad
 |c_j|\le2N,\quad
 F(X)\equiv (X-r_p)^d\bmod p.
\]
Impose \(c_j=0\bmod4\) for \(j<d\), and \(c_d=2\bmod4\). For \(1\le j<k\) the mod-\(p\) coefficients are zero since
\((X-r_p)^d=(X^{q_p}-r_p)^{d/q_p}\) in characteristic \(p\); we can take \(c_j=0\). The polynomial is Eisenstein at 2. On \(|X|=R\), the absolute ratio of its tail to \(X^d\) is at most \(2NR^{-k}/(1-R^{-1})<1\). Rouché therefore puts **all conjugates** of a root \(m\) in \(|m_i|<R\). Every such root is integral and has reduction \(r_p\) at every prime above \(p\). This is an actual admissible coefficient, not just a local approximation or a vector of unconstrained archimedean values. For even \(N\), the same proof uses a prime \(\ell\nmid N\) for Eisenstein and CRT modulo \(\ell^2\) instead of 4, with a corresponding coefficient bound. For \(N=1\) no approximation to a residue condition is required.

For example, the AHE1–2 coefficient \(r_{11}=6\) for 11a1 is realized by a root of \(X^{11}-6\). Its conjugates have modulus \(6^{1/11}\), and their sum is zero, so the exact RMS equals \(\sqrt{6^{2/11}+\alpha^2}\). The previously certified \(A<1.852\) and \(|\alpha|<0.048\) give a physical norm less than \(0.722\), whereas the rational minimum exceeds 2.97. In general one can shift the target by the nearest integer to \(-\alpha\), adjust the prescribed residues, and let \(R\downarrow1\); this gives \(\inf_K S_K\le(3/2)A/\pi\).

**Asymptotic obstruction on genuine curves.** Use AHE3's \(E_n:y^2+y=x^3-nx\) with \(3\nmid n\). It is semistable over \(\mathbf Q\), \(N_n\) odd prime to 3, \(A_n\asymp n^{-1/2}\), \(\alpha_n=O(n^{-1})\), \(h_F(E_n)=\frac14\log n+O(1)\). The actual singular abscissa at every bad prime satisfies \(8x_p^3=1\bmod p\), so is nonzero. For \(n\ge1\) the discriminant \(64n^3-27>1\); hence any admissible \(m\) is nonzero. An algebraic integer \(m\ne0\) has RMS at least 1 by the product of its conjugate absolute values. In particular \(R(m)\ge1-|\alpha_n|\) in every field. Apply the construction with \(R_n=1+1/n\), and let \(K_n\) be the actual splitting field of the resulting polynomial. It is finite Galois, all curves remain semistable there, and the constructed admissible coefficient has \(R(m)\le R_n+|\alpha_n|\). Consequently
\[
 S_{K_n}={A_n\over\pi}(1+O(n^{-1})),\qquad
 s(U_{E_n/K_n})=-2h_F(E_n)-\log\pi+O(n^{-1}). \tag{31.1}
\]
Thus a uniform estimate \(s(U_E)\ge-\delta h_F(E)-C\), \(\delta<2\), **with \(C\) independent of unrestricted varying base fields**, is false even on base changes of semistable rational curves. This disproves that stronger formulation only, not the fixed-field or discriminant-charged H-004 objective.

The omitted cost is essential: the constructed root is nonrational, so \(m-\gamma m\) has RMS at most \(2R_n\) in the splitting field. The proof of (30.1) gives
\[
 \mathrm{rd}(K_n)\ge N_n/(2R_n).
\]
The degree of \(m\) is also at least \(\log N_n/\log(2R_n)\), by the first part of (30.2) with the pair differences directly bounded by \(2R_n\). On the infinite subfamily with \(p=4n-3\) prime (Dirichlet, residue class 1 mod 4, \(p>3\)), the actual rational lift must be \(-1/2\bmod p\) since the singular abscissa there is \(1/2\). Thus every rational coefficient has absolute value at least \((p-1)/2\); \(S_{\mathbf Q}\gg\sqrt n\). On this subfamily \(\log\mathrm{rd}(K_n)\ge4h_F(E_n)+O(1)\), and \(s(U_{E_n/\mathbf Q})\ge2h_F(E_n)+O(1)\). The loss between the actual minima is at least \(4h_F+O(1)\). An unrestricted field cannot be treated as an inexpensive substitute for the rational lattice.

The companion exact finite checks implement the CRT/Eisenstein construction with a strict rational Rouché tail bound, including the 11 and 37 residue examples and a two-prime test. The asymptotic theorem uses the proof, not enumeration or computation of the enormous splitting fields.
