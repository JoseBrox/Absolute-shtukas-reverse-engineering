# Two genuinely independent compact channels with wild and tame inertia

**Status.** The marked multiquadratic field \(K=\mathbf Q(\zeta_{12})\) gives two genuinely independent Artin channels. Direct, rational-error theta winding certifies their signed line guards; the actual finite Alpöge-band arithmetic recovers opposite signed allocations at two target ordinates. This extends the one-channel Q(i) benchmark, including actual wild and tame ramified powers. It is not a new low-conductor GRH range beyond [Platt](https://arxiv.org/abs/1305.3087), whose zero tables and code are not used; it does not certify the other Artin factor of this field or claim a Beal/Alpöge theorem outside this scope.

## 1. One field, two labelled constituents, and ramified controls

Write \(U=\chi_4\) for the nontrivial character of \(\mathbf Q(i)\) and \(V=\chi_{-3}\) for the nontrivial character of \(\mathbf Q(\sqrt{-3})\). Both are primitive, real and odd, of conductors 4 and 3. Inflate to \(G=\operatorname{Gal}(K/\mathbf Q)=C_2\times C_2\), with the two quadratic involutions as the ordered generators. Write \(N=U+V\) and \(D=U-V\). Thus \(L_N=L_U L_V\) is an effective monomial product, \(L_D=L_U/L_V\) a genuine signed quotient, and these two rows are linearly independent on the constituents. The finite arithmetic below measures \(N,D\), not two copies of the same character.

At 2, the \(\zeta_3\) factor is unramified quadratic (\(X^2+X+1\) irreducible modulo 2), and \(\pi=1+i\) is Eisenstein over it, with minimal polynomial \(X^2-2X+2\). The nontrivial inertia displacement is \(2i\), of normalized extension valuation 2; since \(\pi\) generates the relative integer ring, \(G_0=G_1=C_2,\ G_2=1\). At 3, \(i\) gives the unramified quadratic and \(\pi=\sqrt{-3}\) is Eisenstein, with displacement \(2\pi\) of valuation 1. Hence \(G_0=C_2,\ G_1=1\). In both cases the nontrivial inertia quotient of the decomposition group is the actual residue Frobenius of the inert unramified quadratic. The logarithmic Euler coefficients, with \(\log p\) omitted, are exactly
\[
 \begin{array}{c|c|c}
 p & (a_U(p,j),a_V(p,j)) & (a_N(p,j),a_D(p,j))\\ \hline
 2 & (0,(-1)^j) & ((-1)^j,-(-1)^j)\\
 3 & ((-1)^j,0) & ((-1)^j,(-1)^j).
 \end{array}
\]
At other primes they are obtained by taking the \(j\)-th powers of the marked two signs given by \(p\bmod4,\ p\bmod3\); in particular primes 5 and 7 give opposite signed \(D\) values at the first power. This is the same inertia-invariants determinant as the project's integral graph/Smith channels. There is no unramified-only simplification, and deleting the ramified factors would change the actual compact observations.

## 2. Two direct signed line guards

For \(q\in\{3,4\}\) put \(\theta_q(t)=\sum_{n\ge1}n\chi_q(n)e^{-\pi n^2 t/q}\), with \(\chi_3=\chi_{-3}\). Their finite Gauss sums are \(i\sqrt q\); the \(q=3\) identity is just \(e^{2\pi i/3}-e^{4\pi i/3}=i\sqrt3\). Poisson summation on the residue progressions, as in the beta proof, gives \(\theta_q(t)=t^{-3/2}\theta_q(1/t)\). Thus the same marked Euler factor has completion
\[
 F_q(z)=\tfrac14\Lambda(1/2+z,\chi_q)
       =\int_0^\infty e^{3x/2}\theta_q(e^{2x})\cosh(zx)\,dx .
\]
This step uses the full global periodic character and the archimedean completion, not a reconstruction from an arbitrary finite prefix. It gives the needed evenness and complex-conjugation symmetry.

The independent checker applies the same exact rational polynomial and contour construction as the radius-12 beta benchmark, on a larger outer box \(|\Re z|\le3/2,\ |\Im z|\le22\). For \(q=3\) the alternating theta terms at \(n=1,2,4,5\) are used and the next positive term \(n=7\) bounds the tail; their decrease follows from \(d(ne^{-an^2})/dn<0\) for \(a=\pi e^{2x}/q>1/2,\ n\ge1\). For \(q=4\) use the old \(1,3,5,7\) terms and next \(9\). The common Cauchy bound \(4\cdot3^{13}\) still works for quadrature since \(e^{(3/2)\Re\xi}<3^4\) and \(|\cosh(z\xi)|\le e^{(3/2)(9/4)+22/4}<3^9\). The cosh degree-190 tail now uses \(2\cdot46^{192}/192!\), and the checker verifies the total outer-box error is below \(10^{-11}\). The same vertex-to-arc disk proof and exact polygon winding apply on \(|\Re z|\le1/2,\ |\Im z|\le81/4\). The certified positive brackets are:
\[
 \begin{array}{c|l|c}
  q & (1000a,1000b)\text{ for brackets }(a,b)&
              \text{winding count / verified segments}\\ \hline
 4&(6020,6022),\ (10243,10245),\ (12987,12989),\ (16342,16344),\ (18291,18293)&10/678\\
 3&(8039,8041),\ (11248,11250),\ (15704,15706),\ (18261,18263)&8/686 .
 \end{array}
\]
Opposite real signs on each bracket and reflection account for the full multiplicity in each contour, proving all listed zeros simple and no off-line signed orders in the certified region. Both tunes \(t_4=6.021,\ t_3=8.040\) therefore have a radius-12 guard for **both** channels, target detuning \(<0.001\), and other ordinates at distance \(>1\). This certifies only the divisors of the two chosen factors, not of all of \(\zeta_K\).

## 3. Extra compact notch and two actual signed decisions

Use the previous \(\varphi=\psi/(21\log6)\) Alpöge band and \(J\), including the exact per-power pre-twist \(p^{-ijt}\). In the 81-point average for Q(i), append a single additional independent Bernoulli shift of width \(h_3=2\log(9/4)\). Explicitly use the rational translates \(T_{a,b,d}=64(81/64)^a(289/256)^b(81/16)^d\), \(0\le a,b\le8,\ d=0,1\), weighted by \(2^{-17}\binom8a\binom8b\). The corresponding transfer is the previous \(G(z)\) times \((1+e^{zh_3})/2\). For a line mode this adds \(|\cos(yh_3/2)|\); it is small near the roughly \(2.02\) gap between the two first zeros. It is a nonnegative compact translate measure, not a subtraction engineered from presumed target multiplicities.

For each factor and tune the real contribution at the target is \(-nA\) where \(A\in(0.36,0.38)\); by (2) of the beta benchmark \(J(-1/2)>0.37\), and the phase is below \(0.015\) on the enlarged log-prime and translate support. The exact bracket computation bounds the other line modes for each choice, using \(|J(-1/2+iy)|\) times \(|\cos(yh_1/2)|^8|\cos(yh_2/2)|^8|\cos(yh_3/2)|\), for each analytic point in its certified rational bracket. For remote modes, the previous rectangle \(|y|\ge12\) kernel estimate and \(|J(b+iy)|\le 800/|y|^6\) apply unchanged, except for at most a factor \(9/4\) from the appended Bernoulli shift at \(\Re z\le1/2\). The positive Hadamard budget at \(2+it\) stays below 4 for each conductor and both tunes: the ten-term bound for the real digamma part has tail at most \(0.5/10+17/(2\cdot10^2)=0.135\), while conductor and Euler derivative are bounded as before. The same left line \(-3/4\) and the old integral bound are valid (both characters are odd and have no boundary term at 0 or 1). The third translate consists only of nonnegative offsets, so it does not enlarge the left integral estimate. The checker verifies, separately for both factors at both tunes, that the sum of near, remote and contour errors is smaller than \(3/25\). No remote line assumption is used, and the target multiplicity is not used as a readout input.

The exact finite arithmetic measures \(C_N,C_D\) from the same labelled prime powers; the reconstructed complex measurements are \(C_U=(C_N+C_D)/2,\ C_V=(C_N-C_D)/2\). Prefix summation of the rational Alpöge kernel, Machin intervals and directed log/trig remainders is exactly as in the beta readout. It uses 44,772 prime powers through norm 540,156 at each tune, including the 31 powers of 2 or 3 in that full solver prefix. The following are outward-rounded excerpts of the exact rational enclosures:
\[
\begin{array}{c|c|c|c|c}
t&\Re C_U&\Re C_V&\Re C_{N,\mathrm{ram}}&\Re C_{D,\mathrm{ram}}\\\hline
6.021&(-.378184,-.378183)&(-.005149,-.005148)&(.0007780,.0007781)&(-.0004157,-.0004156)\\
8.040&(.018412,.018413)&(-.365175,-.365174)&(-.002304,-.002303)&(-.003347,-.003346)
\end{array}
\]
One can read the original \(N,D\) channels **directly**: each real error relative to its common \(-A\) times the integer order is \(<6/25\), and the measured real magnitudes are between \(0.34\) and \(0.39\). Thus zero is impossible, the sign determines the order's sign, and absolute order at least 2 would require magnitude \(>2(0.36)-6/25=0.48\). This verifies \((\operatorname{ord}N,\operatorname{ord}D)=(1,+1)\) and \((1,-1)\), respectively. Equivalently the recovered allocations to \(U,V\) are \((1,0)\) and \((0,1)\), also checked directly with the individual \(3/25\) bounds. The measured ramified contributions are nonzero in both channels at both tunes; their signs in the table are actual locally computed values rather than omission or imputation (the signs need not be essential to the final rounding inequality). This illustrates both the preserved local inertia labels and the independent analytic sign channel, with no imported spectral table or global conclusion.

[Exact guards](../../computations/check-biquadratic-guard.py) · [marked compact readout](../../computations/check-biquadratic-compact-readout.py).
