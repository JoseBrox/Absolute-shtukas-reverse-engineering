# A direct first-zero certificate for the Q(i) channel, and what finite local data cannot certify

**Status.** A self-contained, rigorously bounded computation proves exactly one simple critical-line pair in \(0<\Re s<1,\ |\Im s|\le61/10\) for the nontrivial Artin factor of Q(i). This known finite statement is independently obtained by a short theta sign method; it is weaker than [Platt's large-height results](https://arxiv.org/abs/1305.3087), whose zero tables or analytic count estimates are not used in the certificate. An unconditional family of actual integral geometries shows the **exact count and order certificate** cannot be recovered from any finite local prefix with unbounded conductor. It does not show the existence of off-line Dirichlet zeros.

## 1. Complete exactly the inertia/Frobenius coefficients for a fixed field

Write \(\chi_4(n)\) for \(0,1,0,-1\) on residues \(0,1,2,3\) modulo 4. The integral basis \(1,i\) of Q(i) gives full inertia at 2 and hence a zero-dimensional invariant space in the nontrivial character. At every odd prime \(p\), arithmetic Frobenius sends \(i\) to \(i^p\), which is \(i\) or \(-i\) in the residue field as \(p\equiv1\) or \(3\bmod4\); the trace is correspondingly \(+1\) or \(-1\). Thus the exact all-power Artin factor is \(L(s,\chi_4)\). The use of a known field and this **global period law** is additional input beyond any fixed list of local Smith forms. For positive real \(t\), put
\[
 \theta(t)=\sum_{n\ge1} n\chi_4(n)e^{-\pi n^2t/4}.
\]
Then \(\theta(t)=t^{-3/2}\theta(1/t)\). For completeness, on the four residue classes apply Poisson summation to \(x e^{-\pi (t/4)x^2}\), whose Fourier transform is \(-i\xi(t/4)^{-3/2}e^{-\pi \xi^2/(t/4)}\) under \(e^{-2\pi i x\xi}\). The finite sum is \(\sum_{r\bmod4}\chi_4(r)e^{2\pi i nr/4}=2i\chi_4(n)\). With the \(1/4\) progression factor and argument \(n/4\), the transformed two-sided sum is exactly \(t^{-3/2}\) times its value at \(1/t\). Both two-sided sums are twice the one-sided sums.

Integrating \(\theta(t)t^{(s+1)/2}dt/t\) gives \(\Lambda(s)=(4/\pi)^{(s+1)/2}\Gamma((s+1)/2)L(s,\chi_4)\) initially on \(\Re s>1\). Split at \(t=1\), use the exact inversion and take \(t=e^{2x}\). With
\[
 W(x)=e^{3x/2}\theta(e^{2x}),\qquad
 F(z)=\int_0^\infty W(x)\cosh(zx)\,dx
\]
one obtains the entire identity \(\Lambda(1/2+z)=4F(z)\). In particular this is a computation from the *same* finite Euler determinants and a separately verified archimedean completion, not a second unrelated L-function. The gamma factor is nonzero and finite on the closed strip \(0\le\Re s\le1\). The terms \(n e^{-\pi n^2t/4}\) decrease for \(n\ge1,t\ge1\). This makes \(W>0\) on \(x\ge0\), and gives the elementary two-term lower and three-term upper theta estimates used below.

## 2. A single uniform imaginary-part sign and two real signs

Let \(T=61/10,\ a=1/2,\ b=16/25\), and use \(\operatorname{sinc}(y)=\sin(y)/y,\ \operatorname{sinhc}(y)=\sinh(y)/y\) with continuous values. For \(0<|\sigma|\le1/2,\ 0<\tau\le T\),
\[
 \frac{\Im F(\sigma+i\tau)}{\sigma\tau}
   =\int_0^\infty W(x)x^2\operatorname{sinhc}(\sigma x)
          \operatorname{sinc}(\tau x)\,dx .
\tag{1}
\]
The continuous \(\sigma=0\) version is \(-\frac1\tau\frac d{d\tau} F(i\tau)\). The following lower bound for (1) is independent of \(\sigma,\tau\):
\[
 I_*=\int_0^a Wx^2\operatorname{sinc}(Tx)\,dx
    +\int_a^b Wx^2\operatorname{sinhc}(x/2)\min(0,\operatorname{sinc}(Tx))\,dx
    -\frac14\int_b^\infty Wx^2\operatorname{sinhc}(x/2)\,dx .
\tag{2}
\]
Indeed \(\operatorname{sinc}\) decreases on \([0,4]\). On \([0,\pi]\) this follows by differentiating \(y\cos y-\sin y\), which has derivative \(-y\sin y\); on \([\pi,4]\) the numerator starts at \(-\pi\) and increases by at most \(2(4-\pi)^2<\pi\). For all positive arguments, sinc is at least \(-1/4\): on \([\pi,4]\) use \(|\sin y|\le y-\pi\le y/4\) because \(\pi>3\), and for \(y\ge4\) use \(1/y\le1/4\). Here \(Ta<\pi\) and \(Tb<4\), and \(\operatorname{sinhc}(\sigma x)\) lies between 1 and \(\operatorname{sinhc}(x/2)\); multiplication must use the upper bound when bounding a negative contribution. Thus (2) also gives the line derivative bound at \(\sigma=0\).

The [exact directed-integer checker](../../computations/check-beta-first-line-certificate.py) gives the rational bounds
\[
 I_*>1968/10^7,\qquad
 F(6i)>1034/10^7,\qquad
 F((61/10)i)<-7193/10^7 .
\]
Then (1) is nonzero at every off-line point in the certified range of nonzero ordinate (negative ordinate follows by conjugation); \(F(\sigma)>0\) at ordinate zero directly from the positive integral. On the line, \(F(i\tau)\) decreases strictly for \(0<\tau\le T\). There is consequently exactly one positive ordinate, in \((6,61/10)\), and a negative one by reflection. The strict derivative at the crossing proves simplicity as a complex analytic zero, not just a numerical sign change. This does not constitute a \(12\)-wide guard around the first positive ordinate for the previous two-channel theorem; that separate sufficient guard cannot be inferred. No off-line or sign claim is made beyond this explicitly certified range.

**How to audit the computation.** On each of 16,000 closed cells of width \(1/8000\) in \([0,2]\), enclose the entire real integrand, and integrate the resulting interval (no floating-point point samples). Each operation is directed integer fixed point at scale \(10^{30}\). Set \(y=\pi e^{2x}/4\); the alternate theta bounds are \(e^{-y}-3e^{-9y}\) and this plus \(5e^{-25y}\). Enclose \(\pi\) by Machin's identity with alternating rational arctangent sums. For \(\exp\) on \([0,32]\) reduce the argument by 256, take 13 terms with tail bounded by \(2/(8^{13}13!)\), and square eight times; negative arguments use reciprocal or the \(10^{-12}\) clip at \(-30\). Use degree-63 Taylor for cosine (odd coefficients vanish), remainder at most \(13^{64}/64!\), and integrate that polynomial on \([0,1]\) for sinc via \(\operatorname{sinc}y=\int_0^1\cos(uy)du\). To enlarge midpoint enclosures to a whole argument interval, use Lipschitz constants \(1,1/2\) respectively. Use eight positive sinhc terms and tail \(2/17!\) at \(x/2\le1\). For the uncomputed \(x=2+r,\ r\ge0\), \(W\le e^{3+3r/2}e^{-(75/2)(1+2r)}\) since \(e^4>50,\ \pi>3\). For (2) also \(x^2\operatorname{sinhc}(x/2)\le xe^{x/2}\). These bound both discarded tails in absolute value by \(10^{-10}\), for example using \(e<3,e>8/3\) and elementary integration against \(e^{-73r}\). Thus the strict signs use analytically bounded self-contained rational error, not an external certified-numerics library.

## 3. Varying conductors with exactly the same prescribed local fields

Fix **any** finite prime prefix \(p\le Z\), \(Z\ge2\), and put \(M=8\prod_{3\le p\le Z}p\). There are arbitrarily large positive squarefree \(m\equiv1\bmod M\). In fact Möbius inversion gives the count through \(X\) as
\[
 (X/M)\prod_{p\nmid M}(1-p^{-2})+O_M(\sqrt X).
\]
For each square divisor \(d^2\), only \((d,M)=1\) contributes; count \(k\equiv d^{-2}\bmod M\) for \(m=d^2k\) and sum over \(d\le\sqrt X\), bounding the omitted absolutely convergent tail. One can strengthen the modulus to prescribe any finitely deep basis jets.

The actual quadratic field \(K_m=\mathbf Q(\sqrt{-m})\) has fundamental discriminant \(-4m\), odd quadratic character, and the same imaginary signature as Q(i). For every \(p\le Z\), \(m\) is a square unit in \(\mathbf Q_p\): by Hensel at odd primes, and by \(m\equiv1\bmod8\) at 2. Thus \(K_m\otimes\mathbf Q_p\) with its integral algebra and labelled quadratic action is isomorphic to \(\mathbf Q(i)\otimes\mathbf Q_p\). It preserves the local ramification filtration, compatible Frobenius on inertia invariants, and every prime-power Euler coefficient there, not only the split ranks. It also preserves local Smith data transported by the isomorphism; this is not a claim that arbitrary predesignated ambient global generators have identical exact numerical coefficients in an untransported basis.

By [Bennett–Martin–O'Bryant–Rechnitzer, Theorem 1.1](https://personal.math.ubc.ca/~bennett/BeMaObRe-MathComp-2021.pdf#page=2) for primitive Dirichlet characters, for \(T=61/10\) and \(q=4m\) large enough for their logarithmic condition,
\[
 N(T,\chi_{-4m})\ \ge\
 \left(T/\pi-0.22737\right)\log(4m)-O_T(\log\log(4m)).
\]
Their counting convention counts the zeros of \(0<\Re s<1,\ |\Im s|\le T\) with multiplicity. The coefficient is strictly positive. In particular with any exact finite local prefix (including all powers and the complete local field at each prime in it), the possible counts in this **same fixed strip height** are unbounded, whereas Q(i) has exactly two. As one fully specified control, use \(Z=11,\ m=9241\). The exact checker verifies squarefreeness, \(m\equiv1\bmod9240\), and a lower bound greater than 7 from Theorem 1.1 at \(q=36964,\ T=61/10\), using only rational inequalities for its logarithms. Hence this explicit field already has at least eight zeros in the same range, irrespective of their horizontal positions. This rules out a finite-prefix-only rule for certifying the exact signed-order/one-pair output in this model. It does not rule out a general theorem placing all these additional zeros on the line. It is not a fixed-field or bounded-conductor impossibility result. For a known field, the global period and archimedean transformation used above are expressly available.

The obstruction also applies to a finite adaptive local query algorithm for this exact count when it is given only degree, signature and local-field answers, not conductor or a defining field. Run it on Q(i) until it stops and take \(Z\) at least its largest queried prime; a matching \(K_m\) with more zeros produces the same transcript and output. For a randomized algorithm that stops almost surely with zero error, choose a finite prime-query sequence occurring with positive probability on Q(i) (there are only countably many); use the same random choices on a matching \(K_m\). The positive-probability error gives the same impossibility. This concerns exact zero-error algorithms in the stated input model, not algorithms with separate global data or a positive tolerated error.

## 4. Equal-conductor refinement, with a different height quantifier

There is a separate obstruction even when the degree, conductor, archimedean type and invariants are supplied: for every finite prime prefix, two actual marked monomial products with these common data and that prefix can have different signed orders at **some** finite height. The height is not controlled independently of the fields in this refinement.

Fix an odd prime \(r>Z\). Choose four positive pairwise coprime squarefree \(d_1,\dots,d_4>1\) all \(1\bmod8\) and \(1\bmod p\) at every odd \(p\le Z\), with Legendre signs \((-1,-1,1,1)\) at \(r\). Impose congruence 1 at each prime in the already chosen \(d_i\) to retain pairwise coprimality. Each choice follows from the same elementary squarefree progression argument, with the progression now a general reduced residue, or CRT followed by that argument. Characters \(\chi_{d_i d_j}\) are primitive, even and quadratic of conductor \(d_i d_j\). Define genuine representations of the multiquadratic group on the shared field \(\mathbf Q(\sqrt{d_1},\dots,\sqrt{d_4})\) by
\[
 U=\chi_{d_1d_2}\oplus\chi_{d_3d_4},
 \qquad
 V=\chi_{d_1d_3}\oplus\chi_{d_2d_4}.
\]
Both have degree two, conductor \(d_1d_2d_3d_4\), two even gamma factors, no invariant line, and both are split in the entire prime prefix. This can equally be seen as keeping the *symbolic* marker \(X_{12}\oplus X_{34}\) and exchanging the second and third generator labels in the two completions. Their traces differ at \(r\), namely \(2,-2\). The checker verifies \(Z=11,\ r=13,\ (d_i)=(9241,18481,46201,55441)\) as concrete data for this refinement. If the two entire completed functions had the same signed order everywhere in the critical strip, classical Hecke nonvanishing/functional equation puts all their zeros there. Hadamard factorization of order one would give ratio \(e^{as+b}\), and their common gamma/conductor normalizations cancel. But \(L_U(s)/L_V(s)\to1\) on the real axis as \(s\to+\infty\), forcing \(a=0,e^b=1\). This contradicts the Euler coefficient at \(r\), by uniqueness of the logarithmic-derivative Dirichlet series. If the full globally labelled representation is supplied, of course one knows more than this prefix and common metadata. Neither varying-conductor nor equal-conductor argument claims a binary off-line obstruction, a new completed L-function, or any result on Beal.
