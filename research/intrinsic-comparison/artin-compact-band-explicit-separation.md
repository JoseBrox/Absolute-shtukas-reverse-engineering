# Compact prime bands: Artin residues, square corrections and a nonabelian local countermodel

**Status.** The half-integer residue gap, the named monomial lower obstructions, and the prime-square calibration are unconditional, using classical Artin/Brauer and Hecke theory. The full spectral formula assumes Dedekind ERH for the fixed top field, not Artin holomorphy. The periodic countermodel is only local, even though its finite labelled prefixes come from genuine fields. This is a new application of the earlier exact Alpöge-kernel band, not a new unconditional proof of either analytic target.

Let \(F/\mathbf Q\) be finite Galois with group \(G\). For this note omit the fixed set of ramified rational primes from every prime sum, and use arithmetic Frobenius \(c_p\). Let \(\varphi\) denote the previous compact positive filter divided by its mass, with support \([-\log R,0]\), and let
\[
 J(s)=\int\varphi(y)e^{-sy}\,dy.
\]
For the explicit two-shift filter \(J\) has no zeros on \(-1<\Re s\le0\), is positive on the real axis, and is \(O((1+|\Im s|)^{-6})\) on fixed vertical strips by its six-factor expression. In particular \(J(-1/2+i\tau)\ne0\) for every real \(\tau\). Write
\[
 B_\chi(T)=\sum_p\chi(c_p)\frac{\log p}{p}\varphi(\log(T/p)),\quad
 P_\chi(T)=\sum_{p,j\ge1}\chi(c_p^j)\frac{\log p}{p^j}\varphi(\log(T/p^j)).
\]
For the total prime-power moment the coefficient is \(\log p\), not \(j\log p\). These are finite observations at each \(T\); the unramified rows agree with the arithmetic-Frobenius convention of the [released weight](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L50-L58).

## 1. Phase one: unconditional residue separation

Write \(D_\chi(w)=\sum_p\chi(c_p)\log p\,p^{-w}\) on \(\Re w>1\). For an irreducible nontrivial character \(\chi\), set \(\chi^{[2]}(g)=\chi(g^2)\) and \(\nu_\chi=|G|^{-1}\sum_g\chi(g^2)\). The identity \(\chi^{[2]}=\chi_{\mathrm{Sym}^2}-\chi_{\wedge^2}\) follows on the eigenvalues at each group element; it is an integral virtual character. Its trivial multiplicity is the Frobenius–Schur indicator \(\nu_\chi\), equal to 0 for a non-self-dual irreducible, +1 for orthogonal and -1 for symplectic. Indeed the invariant bilinear forms on a self-dual irreducible form a line (Schur's lemma), and that line is symmetric or alternating.

Logarithmic differentiation of the Euler product gives
\[
 D_\chi(w)=-L'/L(w,\chi)-D_{\chi^{[2]}}(2w)-H_{\ge3}(w)-H_{\rm ram}(w).
\]
The two last terms are holomorphic for \(\Re w>1/3\): the higher powers converge absolutely and the omitted finite ramified factors are units for \(\Re w>0\), as the invariant Frobenius eigenvalues have absolute value one. Also \(D_{\chi^{[2]}}(z)=-L'/L(z,\chi^{[2]})\) plus a holomorphic correction on \(\Re z>1/2\). Brauer induction and nonvanishing of finite-order Hecke factors on \(\Re z=1\) show that the only pole of this term on that line is at \(z=1\), with residue \(\nu_\chi\) if nonzero. The trivial Hecke factors in the Brauer sum occur with signed total multiplicity \(\langle \chi^{[2]},1\rangle\) by induction and reciprocity. Therefore with \(n_{\chi,\tau}=\operatorname{ord}_{1/2+i\tau}L(w,\chi)\) (negative for poles),
\[
 \operatorname*{res}_{w=1/2+i\tau}D_\chi(w)
   =-n_{\chi,\tau}-\tfrac12\nu_\chi\mathbf1_{\tau=0}.
\]
The factor \(1/2\) comes from \(2w-1=2(w-1/2)\). This is a meromorphic identity; the raw prime series is not asserted to converge there. For reference, the Hecke line-one and continuation inputs are the ones used in [Lagarias–Odlyzko §5](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=18) and the classical Artin-order restriction in [Wong, Prop. 3.1](https://www.math.nsysu.edu.tw/~pjwong/stuff/LowOrderZero.pdf).

**Unconditional force of the half-integer.** Compact Mellin transform gives \(\int_1^\infty B_\chi(T)T^{-s}dT/T=J(s)D_\chi(1+s)+E(s)\) on \(\Re s>0\), with entire correction \(E\) from the bounded initial region. If \(\limsup_{T\to\infty}|\sqrt T B_\chi(T)|\) is infinite the following inequality is automatic. Otherwise the Mellin integral converges for \(\Re s>-1/2\). Multiply by \(\epsilon\) at \(s=-1/2+\epsilon\), and let \(\epsilon\downarrow0\). The residue bounds the Abel mean in absolute value by the limsup, because after \(u=\log T\) it is the average with density \(\epsilon e^{-\epsilon u}\) on \([0,\infty)\). Hence
\[
 \limsup_{T\to\infty}|\sqrt T B_\chi(T)|
  \ge |n_{\chi,0}+\nu_\chi/2| J(-1/2).
\]
In particular for **any actual self-dual irreducible** the right side is at least \(J(-1/2)/2\), as \(n_{\chi,0}\) is an integer even if Artin holomorphy is not known. This is unconditional; no claim that the limsup is finite or that the residue is the entire fluctuation.

If \(\chi\) is real-valued and its L-function has no real poles in \((1/2,1)\), a stronger one-sided statement is possible whenever \(r_0=n_{\chi,0}+\nu_\chi/2>0\):
\[
 \liminf_{T\to\infty}\sqrt T B_\chi(T)\le -r_0 J(-1/2).
\]
The Landau argument from the preceding fixed-quadratic note applies without change in normalization. If \(B_\chi(T)+C T^{-1/2}\) is eventually nonnegative, the only possible real singularities of its Mellin transform in \(s>-1/2\) come from actual real zeros of \(L(w,\chi)\), and have negative residues because \(J(s)>0\). A real abscissa of convergence there would contradict positivity from the right. At \(s=-1/2\) nonnegativity forces the residue \(C-r_0J(-1/2)\) to be nonnegative. This does not require the absence of real zeros or ERH. If \(r_0<0\), reversing the test does **not** give a symmetric assertion from the same no-real-poles hypothesis: real zeros change the Landau residue sign. One can reverse the argument if instead there are no real zeros in \((1/2,1)\), or use the conditional formula below.

**Unconditional direct square calibration.** By fixed-field Chebotarev, \(\sum_{p\le V}\chi(c_p^2)\log p=\nu_\chi V+o(V)\). Applying partial summation to the square part of \(P_\chi\), on \(p\in[\sqrt{T},\sqrt{RT}]\), and substituting \(v=\sqrt T e^{-y/2}\), gives
\[
 \sqrt T\sum_p\chi(c_p^2)\frac{\log p}{p^2}\varphi(\log(T/p^2))
 \longrightarrow \tfrac12\nu_\chi\int\varphi(y)e^{y/2}dy
 =\tfrac12\nu_\chi J(-1/2).
\]
The terms \(j\ge3\) are \(O(T^{-2/3}\log^2(2T))\) before multiplying by \(\sqrt T\), by counting prime powers in the fixed ratio band. Thus the raw and corrected normalized bands differ by this exact limit without any analytic hypothesis. See [Lagarias–Odlyzko §9](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=35) for the classical fixed-field prime theorem used here.

### Actual named controls

- **Orthogonal \(S_3\).** Take the splitting field of \(X^3-2\). For the standard character the unramified cubic factorization types \(1+1+1,1+2,3\) give traces \(2,0,-1\). Their squares give \(2,2,-1\) on classes of sizes \(1,3,2\), so \(\nu_\chi=1\) and \(\chi^{[2]}=1-\mathrm{sgn}+\chi\). The character is induced from either nontrivial character of the cyclic order-three subgroup, hence its L-function is an entire finite-order Hecke L-function. The named unconditional upper bound is \(-(m_\chi+1/2)J(-1/2)\) for the liminf, regardless of the central order \(m_\chi\ge0\). At \(p=2,3\) inertia contains the order-three subgroup (the cubic is locally Eisenstein at 2 and its shift \((X-1)^3-2\) at 3), so the omitted standard Euler factor is exactly 1 at each.
- **Symplectic \(Q_8\).** The faithful real-valued degree-two character has values \(2,-2,0,0,0\) on classes of sizes \(1,1,2,2,2\). Squared traces are \(2,2,-2,-2,-2\), so \(\nu_\chi=-1\) and \(\chi^{[2]}=\lambda_1+\lambda_2+\lambda_3-1\) for the three nontrivial linear characters. It is induced from a faithful character of a cyclic order-four subgroup, again giving an entire Hecke L-function. For a named field with known central zero use Serre's \(\mathbf Q(\sqrt{(5+\sqrt5)(41+\sqrt{205})})\): [Ng, §2.5 and §5.3.3](https://www.cs.uleth.ca/~nathanng/RESEARCH/phd.thesis.pdf#page=94) reports the central zero there (no numerical value for its exact order is used). Consequently \(m_\chi\ge1\), and the unconditional upper bound on the liminf is \(-(m_\chi-1/2)J(-1/2)\), with the square correction **opposite** to the orthogonal case. The quaternion group can be checked directly: in the base \(\mathbf Q(u,v)\), \(u^2=5,v^2=41\), use square-root lifts of the two sign swaps with multipliers \((2u/(5+u))(6v/(41+uv))\) and \(6v/(41+uv)\); both square to central negation and anticommute. In particular the radicand was not a base-field square. The residue changes sign with the central order; this is not an eventual sign claim. A positive root number does not by itself imply a nonzero central value.

## 2. Phase two: the compact explicit formula under top-field ERH

Assume now that **the Dedekind zeta function of the fixed top field \(F\)** satisfies ERH, but do not assume Artin holomorphy. For every subgroup \(H\le G\), cyclic restriction of the Heilbronn character for \(F/F^H\) gives zero signed orders off the line in the open strip: on a cyclic subgroup the linear Hecke factors are holomorphic in the strip and multiply to \(\zeta_F\), hence have none of those orders; a virtual character vanishing on all cyclic restrictions is zero. In particular each finite-order Hecke factor appearing in a chosen Brauer expansion (also for \(\chi^{[2]}\)) has all its strip zeros on the line. All nontrivial Artin orders there are supported at ordinates of \(\zeta_F\). At \(w=1\), only the trivial constituent has the classical pole; the nontrivial \(\chi\) has no order there.

For \(u=\log T\) put \(R_\chi(u)=e^{u/2}B_\chi(e^u)\) and \(R^{\rm pow}_\chi(u)=e^{u/2}P_\chi(e^u)\). Then
\[
 \begin{aligned}
 R_\chi(u)
  &=-\sum_\gamma \big(n_{\chi,\gamma}+\tfrac12\nu_\chi\mathbf1_{\gamma=0}\big)
       J(-1/2+i\gamma)e^{i\gamma u}
       +O_{F,\chi,\varphi}(e^{-u/12}),\\
 R^{\rm pow}_\chi(u)
  &=-\sum_\gamma n_{\chi,\gamma}J(-1/2+i\gamma)e^{i\gamma u}
       +O_{F,\chi,\varphi}(e^{-u/12}).
 \end{aligned}
\]
Include zero as a potential ordinate even if the top field has no zero there. These series are absolutely and uniformly convergent for real \(u\). This is the compact-band counterpart of the centered spectral statistic in the earlier CP104 Artin comparison; it retains the exact square term and resolves all frequencies by the same locally supported filter.

**Contour proof and scope.** By Mellin inversion, \(B_\chi(T)=(2\pi i)^{-1}\int_{\Re w=3/2}D_\chi(w)J(w-1)T^{w-1}\,dw\); for \(P_\chi\) replace \(D_\chi\) by the unramified logarithmic derivative. Absolute convergence on the initial line justifies the inversion and interchange. Shift to \(\Re w=5/12\). The higher power and ramified expressions are holomorphic and bounded there except for the already isolated prime-square contribution, whose argument \(2w\) has real part \(5/6\). The only crossed poles are the stated signed orders and the square pole at \(w=1/2\). A fixed finite set of Hecke factors suffices by Brauer. Their local zero count is \(O_F(\log(2+|t|))\) and their logarithmic derivatives are a local sum of \((w-\rho)^{-1}\) plus \(O_F(\log(2+|t|))\) on the required strip, by [Lagarias–Odlyzko Lemmas 5.4 and 5.6](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=22). Consequently on the new vertical line logarithmic derivatives are \(O_F(\log(2+|t|))\) since it is separated from the zeros. For the horizontal portions pick heights near successive large integers avoiding all the finitely many factor zero ordinates by \(\gg1/\log^2(2+|t|)\); the exclusions have total length \(o(1)\) per unit interval. The horizontal logarithmic derivatives are then \(O_F(\log^3(2+|t|))\), absorbed by the transform's sixth-order decay. The new vertical integral is \(O(T^{-7/12})\), or \(O(e^{-u/12})\) after normalization. The sum of absolute signed orders per unit height is \(O_F(\log(2+|t|))\) from the same Hecke factors, verifying all convergence assertions. Only ordinary meromorphy is used at the Artin poles on the line.

**Uniform Fourier recovery and sign.** For any fixed real \(\tau\),
\[
 \frac1H\int_v^{v+H}R^{\rm pow}_\chi(u)e^{-i\tau u}\,du
 =-n_{\chi,\tau}J(-1/2+i\tau)+O_{F,\chi,\varphi,\tau}(H^{-1})
 \qquad(v\ge0).
\]
The raw version includes the central half-indicator. Indeed a fixed \(\tau\) is separated from all distinct frequencies in its neighborhood by discreteness; absolute summability gives \(\sum_{\gamma\ne\tau}|c_\gamma|/|\gamma-\tau|<\infty\), and the remainder is integrable on \([0,\infty)\). Division by the nonzero multiplier recovers the integer order as a limit. Thus, for a fixed nontrivial Artin factor under top-field ERH, excluding all critical-line poles is equivalent to nonpositivity of these deconvolved power-band coefficients at every candidate ordinate (the deconvolved values are real). Trivial-representation pole handling is separate. This does not give a way to bound the required integrals arithmetically or a uniform rounding threshold in the field/frequency. For a real-valued character whose mean \(\mu=-(n_{\chi,0}+\nu_\chi/2)J(-1/2)\) is negative, every sufficiently long *logarithmic* interval has a positive proportion where \(R_\chi\le\mu/2\): the uniform average tends to \(\mu\), and the spectral expansion bounds \(R_\chi\) uniformly. Similarly for positive mean. This gives a precise strengthening of the single-subsequence sign under ERH only.

## 3. A nonabelian periodic local countermodel

For the primes \(p\ge5\) in increasing order prescribe one repeating six-term word of **classes** of \(S_3\): \(e,t,t,t,c,c\), where \(t\) is the transposition class and \(c\) the three-cycle class. For each prime the powers are powers of its specified class, so all local permutation, character and Adams-square data use the same local assignment. The class frequencies are exactly their class-size proportions. For the standard character the first-power traces have mean zero per period; the squares have mean +1. The ordinary prime series \(\sum_p \chi(c_p)p^{-s}\) is holomorphic on \(\Re s>0\) by the bounded periodic partial sums and uniform summation by parts. The zero-mean part of \(\sum_p\chi(c_p^2)p^{-2s}\) is likewise holomorphic on \(\Re s>0\).

**Every prescribed finite prefix is a true labelled realization.** At each listed \(p\ge5\), choose a squarefree monic cubic of the prescribed type. Translate the variable modulo \(p\) to make it depressed (3 is invertible). Add Eisenstein congruences at a fresh prime and a transposition-type congruence at another fresh prime, and choose a depressed integral cubic \(X^3+bX+c_0\) by CRT, taking \(b>0\) in its progression. The latter makes the real discriminant negative, so complex conjugation is a transposition as well. Eisenstein gives irreducibility; the splitting field therefore has group \(S_3\). At every listed prime its splitting extension is unramified and its Frobenius class is prescribed, by the squarefree factorization.

The local splitting fields at 2 and 3 can be held fixed as those of \(X^3-2\) throughout: impose \(b\equiv0\), \(c_0\equiv-2\) modulo 4 and modulo 27. In the corresponding finite reference splitting field, for a reference root \(\alpha\) and normalized \(v_p(p)=1\), \(v_2(3\alpha^2)=2/3\) and \(v_3(3\alpha^2)=1\). The perturbation of the polynomial at the root has valuation at least 2 or 3 respectively; the derivative valuation is unchanged, and the strict Hensel inequalities hold. The root displacements have valuation at least \(4/3\) or 2 respectively, whereas the separation valuation of two reference roots is \(1/3\) or \(1/2\), from \(\alpha\zeta_3^i\) and \(v_2(1-\zeta_3)=0,\ v_3(1-\zeta_3)=1/2\). Thus the disjoint Hensel neighborhoods give an equivariant matching of all roots. The stabilizer of the perturbed full root list equals the stabilizer of the original full list inside the reference local Galois group, so the fields and inertia data coincide. Neither fresh-prime congruence obstructs these fixed low-prime conditions. Thus earlier observations may be frozen in subsequent realizations, but the realizing global field can vary.

At each prescribed prime use the formal standard local factor determined by the two standard eigenvalues of its class. In \(\Re s>1\) their product \(L_{*,\rm std}(s)\) converges. Log expansion, the preceding first- and second-power series, and absolute convergence of powers \(j\ge3\) now give
\[
 L_{*,\rm std}(s)^2=\zeta(2s)\exp H(s),\qquad
 H\text{ holomorphic for }\Re s>1/3.
\]
Any omitted primes or fixed finite reference factors change the holomorphic factor by a nonzero analytic factor near \(s=1/2\). The simple pole on the right makes a meromorphic standard Artin function at \(1/2\) impossible. Equivalently the first-band trace is \(O_\varphi(\log T/T)\) by bounded partial sums and variation, with zero normalized Abel limit, whereas a genuine fixed standard \(S_3\) factor has a nonzero half-shifted residue. This separates exact per-prime group labels, local powering, finite realizability, and even all-scale centered estimates from global analytic period/order compatibility. It does not construct an Artin factor with a noninteger order; rather it proves that the locally realizable infinite data are not globally realized.

**Checks.** The [exact controls](../../computations/check-artin-compact-band-explicit-separation.py) verify the group traces and prime squares, the two named group signatures, and a finite CRT cubic prefix with exact mod-prime degrees. Neither the central L-value in Serre's example nor ERH is reverified by the checker; the former uses the cited mathematical example, and the latter is explicitly a hypothesis of §2.
