# The marked Beal archimedean mean as one integral spectral readout

**Status.** This recovers the actual two-pair archimedean term in the Beal paper using a single monic integral companion family and identifies the exact nonlargest rational envelope. It does not reproduce the local-gain inequalities, arithmetic height comparison, Beal's conjecture or the separate Lean proof.

**Primary source.** OpenAI, [Beal's conjecture and primes of order three, mean height and its monotonicity](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L935-L1096) and [the archimedean bound for rational signed sums](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2818-L2869), pinned d8a83e95f2784780115951f4e26343f0de305676, raw TeX SHA-256 186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a. The source already proves the exact two-root expression. Here the new calculation is a common integral readout, with a pointwise criterion for its simpler exterior-square implementation, and the exact maximization of the source's envelope. The ordinary companion is not the source's local six-flag pencil or weighted kernel.

## 1. An integral spectral readout on the actual triangle

Keep the source marks \(a,b,c>0\) (normalized by the same \(M\)) of \(A=B+C\). Write
\[
 Q=2(\sqrt b+\sqrt c),\quad
 x_\pm=b+c\pm\sqrt{(b+c)^2-a^2},\quad
 Y_\pm=x_\pm^{1/3},\quad P=a^{2/3},\quad S=Y_++Y_-.
\]
The source's dihedral value determines \(S\) without distinguishing the two pairs: \(S=Z_{2(b+c)}(P)=\exp(2R_D)\), where \(Z_Q(Y)\) is the positive root of \(z^3-3Yz-Q\). Indeed \(Y_+ Y_-=P\) and \(S^3-3PS=2(b+c)\). The source's \(X\)-mean is
\[
 R_X^*=\tfrac14\log\big(Z_Q(Y_+) Z_Q(Y_-)\big).
\]
The six roots of both cubics together are represented by the one polynomial
\[
 \begin{split}
 G(T)&=(T^3-Q-3Y_+T)(T^3-Q-3Y_-T)\\
     &=(T^3-Q)^2-3ST(T^3-Q)+9PT^2 .
 \end{split}
\]
Let \(C\) multiply \(T\) in the monomial basis of the finite free algebra \(\mathbb Z[P,S,Q][T]/G\) (or specialize the three indeterminates to one marked algebraic order with its denominator information). It is a literal integral companion family; its polynomial identities and its lattice commute with ring base change, and swapping the two opposition labels changes no coefficient. This asserts no compatibility of archimedean spectral radius itself with reduction mod primes.

For the source magnitudes the lower triangle inequality \(|b-c|\le a\) gives
\[
 0<Y_\pm^3=x_\pm\le b+c+2\sqrt{bc}=Q^2/4.
\]
Therefore each cubic has one positive root \(Z\) and two other roots forming a conjugate pair, or a repeated negative root on the discriminant boundary. Their modulus is exactly \(\sqrt{Q/Z}\) by their product, and \(Z>Q^{1/3}\). Hence the two positive roots are **the two largest moduli of the combined spectrum** even across the two different blocks. They may be equal, in which case they occur with the required multiplicity and the strict separation from all other roots still holds. Eigenvalues of the exterior square of a complex linear map are the pairwise products with multiplicity (put it in triangular form). This proves
\[
 \boxed{R_X^*=\tfrac14\log\rho(\wedge^2 C).}
\]
This finite mean is measured by one rank-15 exterior-square operator, not by choosing separate maximizing roots at different places or dropping one opposition cluster. If desired \(R_D\) itself is \(\frac12\log\rho\) of the degree-three companion for \(S^3-3PS-2(b+c)\): the triangle inequality for any complex root makes its modulus at most the positive root even when that cubic has three real roots.

There is also a rank-nine marked cross-pair operator even without the lower triangle inequality. Define
\[
 D(T)=\operatorname{Res}_U\big(U^3-3Y_+U-Q,\ T^3-3Y_-TU^2-QU^3\big).
\]
Each of its nine roots is the product of one eigenvalue from each cubic, including multiplicities: evaluate the second polynomial at each first root, or note it is \(U^3 f_-(T/U)\) and each \(U\ne0\) for \(Q>0\). This product polynomial is monic and symmetric in \(Y_+,Y_-\), so its coefficients belong to \(\mathbb Z[S,P,Q]\) by the fundamental theorem of symmetric polynomials. When \(Q>0,Y_\pm\ge0\), every root \(u\) of either cubic satisfies \(|u|^3\le 3Y|u|+Q\), so its modulus is at most the unique positive root. Thus the same readout is \(\frac14\log\rho\) of the degree-nine companion for \(D\), whether or not the lower triangle inequality holds. This specialization is a norm for the *pair of marked cubic factors*, not the field norm of one arbitrarily picked root unless further field hypotheses are supplied.

**Exact pointwise criterion and countercheck.** As \(Y_+\ge Y_-\), the largest modulus is \(Z_+=Z_Q(Y_+)\) and no modulus from the minus factor exceeds \(Z_-=Z_Q(Y_-)\). So the exterior-square equality holds iff the largest modulus of the other two plus roots is \(\le Z_-\). Those roots solve \(T^2+Z_+T+Q/Z_+=0\). When its discriminant is negative their modulus is \(\sqrt{Q/Z_+}\); otherwise their largest modulus is \(\frac12(Z_++\sqrt{Z_+^2-4Q/Z_+})\). The lower triangle is a simple sufficient condition, not claimed necessary.

Choose positive rational \(a=1/1000,\ b=1,\ c=1/10000\), with \(a<b+c\) but \(a<|b-c|\). Now \(Q=101/50,\ x_+>2,\ x_-=a^2/x_+<10^{-6}/2\), hence \(Y_+>5/4,\ Y_-<1/100\). The \(+\) cubic is positive at \(-3/2\), so it has a negative root of modulus \(>3/2\). The positive root of the \(-\) cubic is \(<3/2\), as its cubic is positive at \(3/2\). The leading positive \(+\) root is larger still and its product with that negative root has modulus greater than \(Z_Q(Y_+)Z_Q(Y_-)\). Thus unrestricted unmarked exterior-square readout can overestimate even with this polynomial format; the cross-pair readout does not.

## 2. Exact maximal archimedean correction for a nonlargest rational term

In the source's notation for rational signed sums let \(a<1\) and \(\{b,c\}=\{1,1-a\}\). The actual paper expresses the product of the two roots using \(v=(1-a)^{1/4}\), \(h=((1-v)/(1+v))^{1/3}\), \(u=h/(1+h^2)\) and obtains
\[
 \exp(12R_X^*)=\mathcal F(u)=64\,\frac{1-3u^2}{(1-3u^2+2u^3)^2},
 \qquad 0<u<1/2.
\]
Those substitutions are bijections on the appropriate intervals, so the full open \(u\)-interval occurs as the real normalized triangle varies. Its logarithmic derivative has the sign of
\[
 u\big(2(1-u)(1-3u^2)-(1-3u^2+2u^3)\big)
 =u(u-1)(4u^2+u-1).
\]
Since the factors divided out are positive on \(0<u<1/2\), the unique maximum is at \(u_*=(\sqrt{17}-1)/8\), increasing before it and decreasing after it. Reduction by \(4u_*^2+u_*-1=0\) gives
\[
 \boxed{\exp(12\max R_X^*)=\frac{107+51\sqrt{17}}4,\qquad
 \max R_X^*<0.364458.}
\]
For example the upper decimal follows by squaring the rational upper bound \(4.123106\) for \(\sqrt{17}\) and a rational logarithm-series comparison. This replaces the source's uniform \(0.3652\) bound in this branch, and no better constant is possible on all primitive rational signed triangles. Every reduced rational \(a=m/n\in(0,1)\) occurs via \((A,B,C)=(m,n,m-n)\), with gcd one; such \(a\) are dense. This supremal claim does **not** assert density when all three integers are required to be \(3\)-full, nor does it claim the downstream cutoffs improve by an integer bit.

Run **python3 check-openai-contact-and-beal-spectral-readouts.py** (SymPy). The checker verifies exact companion and cross-product polynomial identities at finite algebraic controls, rational strict inequalities in the outside-triangle example, the critical algebraic expression and the certified decimal. The new spectral surrogate is not used to infer the source's global archimedean/adelic comparison from independent local data.
