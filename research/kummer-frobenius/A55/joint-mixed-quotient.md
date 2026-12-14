# A282–284 — Joint mixed-coordinate quotient, exact normalizer obstruction and a surviving global quotient cocycle

A-045 / F0.5c-A. Work on the actual A255 marked integral lift and the A54 mixed restriction, not a split scalar surrogate. See [CP-A55](../../../checkpoints/CP-A55-joint-mixed-quotient.md) for all dependency pins.

## A282. An actual two-coordinate quotient of the difference lattice

Let \(Y,Y'\) be two putative integral \(L\)-valued cocycles on \(G_{\mathbf Q,S}\) with the fixed \(y_8^*\) and prescribed five lower projections of A254–255. Put \(Z=(Y'-Y)/8\). The action is the actual \(D(g)=\operatorname{Sym}^4(g^{-1})^t\) of A278, where \(g=(a,b;c,d)\) denotes the marked elliptic matrix and \(\chi=ad-bc\). In particular \(a,d\) are odd and \(b,c\) even. The differences of the five projections modulo 64 are 32 times binary characters. Hence pointwise
\[
 Z\in M=\{v\in L:4\mid v_0,v_4,\ 2\mid v_2\}.
\]
Indeed the first and fourth pure coordinates are divisible by four; the sum row \(v_0+4v_1+6v_2+4v_3+v_4\) is divisible by four, forcing \(2\mid v_2\). The mod-two and mod-eight information used here is precisely A255, not a free choice of independent characters.

Define
\[
 Q(v)=v_4/4\bmod8,\qquad T(v)=v_2-v_3\bmod4,\qquad k(g)=ab/2\bmod4.
\]
Then \(M\) is a \(G_{\mathbf Q,S}\)-stable lattice and the surjective map \(v\mapsto(Q(v),T(v))\) realizes the following actual quotient module:
\[
 U=(\mathbf Z/8)\oplus(\mathbf Z/4),\qquad
 g(q,t)=(q+2k(g)t,\ \chi(g)t).
 \tag{282.1}
\]
To prove this, the pure rows are the coefficient vectors of \((dX-cY)^4/\chi^4\) and \((-bX+aY)^4/\chi^4\); their contractions with \(M\) are divisible by four. The middle row modulo two is the original middle coordinate. The last row, divided by four and reduced modulo eight, is
\[
 Q(D(g)v)=Q(v)-ba^3v_3+6(b/2)^2a^2v_2
          =Q(v)+2k(g)(v_2-v_3).
\]
Here \(\chi^4=1\bmod8\), \(a^3=a\bmod4\), \(v_2\) is even, and \(r^2=r\bmod2\). Modulo four the middle row is just \(v_2\), and row three is \(\chi v_3\) on \(M\): the coefficient of \(v_2\) is even, the coefficient of \(v_4\) is even, and the other off-diagonal terms are multiples of four. Since \(v_2\) is even, \(T(D(g)v)=\chi T(v)\). Surjectivity follows by taking \(v_4=4q,v_3=-t\), other coordinates zero. The actual A278 phase relation \(ab/2-\chi m=4a_0\bmod8\) identifies \(k=\chi m\bmod4\), where \(m=\kappa_{16}(\mu)\), \(\mu=119/215\). In particular \(k\bmod2=\chi_\mu\). This verifies the representation law also by the actual Kummer cocycle law. No artificial splitting of the quotient representation is used.

Writing \(q=Q(Z),t=T(Z)\) now gives globally
\[
 \begin{split}
 t(gh)&=t(g)+\chi(g)t(h)\pmod4,\\
 q(gh)&=q(g)+q(h)+2k(g)t(h)\pmod8 .
 \end{split} \tag{282.2}
\]
The binary reductions are the *difference* characters \(\bar q=\chi_{\Delta\alpha_4}\), \(\bar t=\chi_{\Delta\delta_3}\) in the slot ordering of A255. By Kummer theory, \(t\) has a class in \(H^1(G_{\mathbf Q,S},\mu_4)\) represented by a rational \(S\)-unit modulo fourth powers. This uses \(\operatorname{Pic}(\mathbf Z[1/S])=0\); it does not assert that every such Kummer class comes from \(M\). These equations retain a genuine coupled odd coordinate and are stronger than A278–280's isolated scalar restriction.

## A283. Normalizer constraint, exclusion of A54's particular character, and the exact limitation

Let \(H_0=G_{F_0,S}\), \(F_0=\mathbf Q(u)\), \(u^4=\mu\), so \(H_0=\{b=0\bmod8\}\). Then \(k=0\) on \(H_0\) and \(q|_{H_0}\) is an ordinary order-eight-valued character. Let \(\sigma\) be the actual automorphism of \(F_0\) sending \(u\) to \(-u\), represented by any \(r\) with \(b(r)=4\bmod8\). Such \(r\) exists on the pinned elliptic image, and \(m(r)=2\bmod4\), so it normalizes \(H_0\). It has \(k(r)=2\). Compare (282.2) on \(rh\) and on \((rhr^{-1})r\) to obtain the exact additional law
\[
 (q|_{H_0})^\sigma-q|_{H_0}
       =4\chi_{\Delta\delta_3}|_{H_0}.                 \tag{283.1}
\]
This is a constraint on every full-cochain difference, not a new scalar-only law on A54's original \(q\).

There is also a direct inhomogeneous form on the actual \(Y\), before taking differences. Use the notation \(q_Y=Y_4/32\) on \(H_0\) of A278. Write \(h'=rhr^{-1}\), with matrix entries \(a',b',c',d'\) and determinant \(\chi'\), and let \(a_r,b_r\) denote those of \(r\). Then
\[
 q_Y(h')-q_Y(h)=
  - (b_r/4)a_r^3\,Y_3(h)/2+3Y_2(h)
  +(b'/8)a'^3(\chi')^{-4}Y_3(r)\pmod8.                \tag{283.2}
\]
All divisions are integral on the indicated subgroup. Indeed the cocycle identity is \(Y(h')=D(r)Y(h)+(1-D(h'))Y(r)\). For \(r\) with \(b_r=4\bmod8\), the last-row contraction on \(Y(h)\), divided by 32, has only the displayed \(Y_3,Y_2\) off-diagonal terms: \(b_r^2=16\bmod64\), \(Y_2\) is divisible by four, and \(a_r^2=1\bmod8\). For the second contraction \(b'\) is divisible by eight and \(Y_4(r)\) is divisible by sixteen (from \(m(r)=2\bmod4\) in A278); the only surviving term is the displayed multiple of \(Y_3(r)\). A278 and the prescribed \(y_8^*\) therefore fix all of these lower readings except the actual odd-coordinate binary correction in \(Y_3(h)\bmod16\). Subtracting the identity for \(Y\) from that for \(Y'\) reproduces (283.1). This supplies a new actual joint readout, with the original phase normalization intact.

**Certified exclusion of the particular A54 difference character.** At the rational prime 11 the quartic field has two primes of residue degree two. Indeed \(\mu=7\bmod11\) is nonsquare, and \(11=3\bmod4\). Frobenius on the four roots is a reflection without fixed roots, interchanging adjacent roots in two pairs: it cannot send a root to its negative, which would make its square rational modulo 11. The involution \(u\mapsto-u\) exchanges the two primes. Every rational quadratic character unramified at 11 restricts trivially to their Frobenius elements of degree two. Thus (283.1) requires equal Artin readings there, independently of \(\Delta\delta_3\).

In the *certified* A54 quartic ray coordinates, the specific vector
\[
 (5,3,0,7,0,7,0,4,0,4,0,0,0)
\]
has readings \(4,0\bmod8\) at the two primes above 11, by dot product with the first two columns of the archived ray log. Hence that particular character **cannot** be the restriction of any actual full \(Z\) as in A282. This conclusion is independent of the incomplete degree-eight BNF. It does not contradict A280: that certificate proved preservation of the isolated scalar laws, not of a coupled coordinate.

The exact finite replay also enumerates all \(4^6 2^7=524288\) order-eight-valued ray characters with parity \(\chi_{10}\). The A255 homogeneous projection has \(\Delta\alpha_4\) masks \(0,10,120,114\) in the seven-slot basis; 120 represents \(\mu\), square on \(F_0\). The opposite-bit possibilities are 10 and 114 (256 of the 512 homogeneous directions). At primes with splitting \((1,1,2)\) the two linear primes are exchanged by \(\sigma\), and at primes \(p=3\bmod4\) with splitting \((2,2)\) the two quadratic primes are exchanged. The finite tests use all nine such pairs in the certified log: \(11,19,23,31,47,59,67,71,79\). At the quadratic pairs the readings must be equal, and at the linear pairs their difference must be \(4\chi_{\Delta\delta_3}(p)\). Exactly 131072 characters survive the quadratic-pair tests and 32768 survive all nine for at least one permitted homogeneous odd mask. No full conjugation certification is claimed from those nine tests alone.

**A genuine surviving quotient cocycle, not merely a finite sample.** The first mixed quotient (282.1) still cannot decide the opposite bit. Consider the actual A254 homogeneous direction \((1,10,6,15,1)\); its fourth-pure difference has binary \(\chi_{10}\), and its third-odd difference is zero. Set \(t=2\chi_2=\kappa_4(4)\), a continuous \(\mu_4\)-cocycle. Then \(2k(g)t(h)=4\chi_\mu(g)\chi_2(h)\bmod8\).

Construct a rational order-four character \(f\) as follows. On the cyclotomic unit group modulo 16 take the character sending 5 to 1 and -1 to 0; on the unit group modulo 5 take the character sending 2 to 1; add twice the quadratic character modulo 43 (the Legendre character, equivalently \(\chi_{-43}\)). Regard their sum via the cyclotomic Galois action as \(f:G_{\mathbf Q,S}\to\mathbf Z/4\). Its reduction is \(\chi_{10}\). The local minus-one reciprocity values and additive Hilbert symbols are
\[
\begin{array}{c|rrrrrrr}
 p&2&3&5&7&17&43&\infty\\ \hline
 f(\operatorname{rec}_p(-1))&0&0&2&0&0&2&0\\
 (\mu,2)_p&0&0&1&0&0&1&0 .
\end{array}
\]
For the latter, \(\mu\) is square in \(\mathbf Q_2\), positive at infinity, and has odd valuation only at \(5,7,17,43\); use the ordinary odd-prime formula. The first row follows directly from the three cyclotomic characters (at infinity the two nonzero contributions cancel). Local duality for \(0\to\mathbf Z/2\to\mathbf Z/8\to\mathbf Z/4\to0\), as in A279.3, identifies the local Bockstein of \(f\) with \(\chi_\mu\cup\chi_2\). The global localization map on \(H^2(G_{\mathbf Q,S},\mathbf Z/2)\) is injective by Poitou–Tate duality: its kernel is dual to the fine kernel in \(H^1(G_{\mathbf Q,S},\mu_2)\); a rational \(S\)-unit locally square at all \(S\) and positive at infinity has even prime exponents and is a rational square. Thus the global Bockstein equality holds. Taking any continuous set-theoretic lift of \(f\) to \(\mathbf Z/8\) and correcting by a \(4\)-valued continuous cochain yields \(q\) with
\[
 q(gh)-q(g)-q(h)=4\chi_\mu(g)\chi_2(h).
\]
The sign of this order-two class is immaterial. Consequently \((q,t)\) is a genuine global \(U\)-valued cocycle, with binary \((\chi_{10},0)\). Its restriction gives a different quartic character with the opposite bit and the required normalizer law. It can be added to the \(U\)-valued difference law at this quotient level; it is **not** asserted to lift to \(M\) or to realize the other three A255 slots. This is a proof of insufficiency of the first exact two-coordinate quotient by itself, and identifies the next necessary coupling. It is not a determination of \(\langle\Delta_{16},x_{714}\rangle\). Preserve the distinct strict 119 generator for full liftability.

Reproduction: from repository root run `node computations/CP-A55/check.js`. The finite replay was run in the ECMAScript tool, checks all 32768 marked matrices mod32 and 163840 lattice-basis contractions, and reads only the previously certified A54 quartic log, not new PARI data. Local Hilbert values are exact elementary computations; the global existence assertion is the above mathematical proof using standard Kummer theory, local Tate duality and Poitou–Tate fine-kernel duality. No uncertified BNF input or degree-eight class group is used. Independent mathematical review pending.

## A284. One logarithmic enlargement of the concentrated-pool full-contact range

Use exactly A257 (CP-A48 supplement), with its A229 cap, actual A241/IR9 concentrated pool, \(H,\bar H,H_0,J,\ell,\rho\), and \(m=2^jw\le U=H/\bar H\). Do not apply this to C's original logistic pool. Replace A257's integer progression count by Montgomery–Vaughan's Brun–Titchmarsh bound
\[
 \pi(Z;m,1)\le \frac{2Z}{\varphi(m)\log(Z/m)}\qquad(Z>m).
\]
Reference: H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, Theorem 2, [DOI](https://doi.org/10.1112/S0025579300004708). In the A257 polynomial-range regime \(Z_*\ge H^{1+\delta}\) for fixed \(\delta>0\) (in particular its stated \(H^{9/5-o(1)}\) guarantee), \(U\ll H\) and hence \(\log(Z/m)\gg_\delta\log H\) for \(Z\ge Z_*\). Each admissible \(p\) still contributes at most \(2H_0\) layer mass by the actual contact cap. Thus the last-\(\ell\)-factor sum in A257 is now \(\ll_\delta H_0 J\ell Z/\log H\). The same joint determinant energy and precursor abundance give mean
\[
 \ll_\delta\sqrt{\bar H H_0\ell Z/(J\log H)}.
\]
With all the previous earlier-factor, LTE and \(w\)-free charges kept, the new full-contact cutoff is
\[
 Z_{\rm BT}=\min\{H^3,\ H^2J\log H/(\bar H H_0\ell\rho^2)\}.
\]
The mean remains \(O(H/\rho)\), and A257's Markov/retained fractions carry over without altering the two calibrations. This is a genuine extra logarithmic factor in the noncapped range, not a larger fixed power or the unrestricted weighted residual. If the \(H^{1+\delta}\) premise is not available, use the displayed \(\log(Z/m)\) bound directly rather than claim this uniform saving. The weighted incidence above \(Z_{\rm BT}\) remains open.

## Next decisive test

1. Keep the actual pair (282.2) and inhomogeneous equation (283.2), now attach the other pure/odd block and the sum-row character, and compute the lifting obstruction of the actual cocycle through the kernel of \(M\to U\), or evaluate the original compact-support strict-714 pairing directly. A54's specific \(\theta\) is excluded, but a different opposite-bit quotient cocycle exists; no further isolated scalar-ray campaign.
2. Keep strict 119 separate; \(d/4\) and \(\epsilon=1+d/4\bmod2\) remain unevaluated.
3. Continue the actual concentrated weighted residual above the enlarged cutoff, independently of C's pool. No higher supported comparison, independent degree or central promotion follows.
