## 2. A closed formula at dyadic depth two

Use the actual local Tate parameter
\[
 t=(-1)^\delta4\,5^v,\quad q=t^2,\quad
 \delta\in\{0,1\},\quad v\in 2\mathbb Z_2,\quad 4\mid k,\quad k\ge4.
\]
These are precisely the depth-two parameters with \(t/4\equiv 1,7\pmod 8\). For a nonintegral exponent \(v\), define coherent radical roots of \(5^v\) by raising each fixed \(2^j\)-th root of 5 to \(v\). Each is a principal unit of its finite local field since its residue is a \(2^j\)-th root of unity in characteristic two. Its integer powers therefore extend continuously to \(\mathbb Z_2\). The roots are compatible and their Kummer translation is \(v c_5\), by continuity from integer powers. This gives the same actual radical quotient and all the norm polynomial calculations below. Write \(n=v_2(k)\) and let \(\epsilon_k\) be 1 if \(k\) is a power of two and 0 otherwise. In A146/A152's scales, \(X^*=A_+^*-A_-^*\), \(H'=X^*-\rho Z'\), \(v_2(\rho)=4\); \(Z'\) has cyclotomic coefficient one. We use the free rational image of integral Galois cohomology and its valuation-zero sublattice. The valuation map has torsion-free image, so divisibility of a valuation-zero class can equally be tested in the full free image. The quotient order \(b'\) is the divisibility of \(Z'\) after killing the saturated \(H'\)-line.

Define the convergent principal-unit logarithm \(\log_5(u)=\log(u)/\log(5)\) on \(1+4\mathbb Z_2\). Put
\[
 W(v)=2\sum_{a\ge1}\log_5(1+16^a5^{2av})-v/2,\qquad h_v=v_2(W(v)).
\]
There is a unique \(v_*\in\mathbb Z_2\) satisfying \(v_*=4\sum_{a\ge1}\log_5(1+16^a5^{2av_*})\).
Then \(v_2(v_*)=4\) and \(h_v=v_2(v-v_*)-1\), with infinity allowed. The two exact local orders are
\[
 \boxed{\operatorname{ord}(Z')=\min(n,h_v),\qquad
 b'=\min(n,h_v+\epsilon_k).}
\]
The original marked scales give \(s=3,\ w_2=4,\ w_3=5+b',\ b_{\rm mix}=1+b'\). The extra mixed saturation from the valuation direction is zero. In particular at \(v=0\), \(\operatorname{ord}(Z')=\min(n,3)\) and \(b'=\min(n,3+\epsilon_k)\).

### 2.1. Genuine finite cocycles

We use A113's norm polynomials, A146's certified radical image, and the AP42a normalization in A152/A157. Set \(N=n+1\). Through precision \(2^N\), all root-index variations in a degree-\(k\) row vanish. Indeed for \(i\ge1\),
\(v_2\binom{k}{i}+i\ge n-v_2(i)+i\ge n+1\).
The odd labels raised to \(k\) are also one modulo \(2^N\). Consequently the cyclotomic bottom is represented by \(c_2 b_k\), where \(b_k=e_1^k\) with its common Tate twist understood. The positive even rows of \(Z'\) are represented by \(2c_5\sum_{l\ge2,\,2\mid l}\log_5(1+t^l)(l e_0+e_1)^k\). Other moving coefficients in \(Z'\) are divisible by \(2^{k+1}\). Since \(l\) is even, \((l e_0+e_1)^k=b_k\bmod 2^N\), using the same binomial bound. Thus the representatives are
\[
 Z'(g)=(c_2(g)+A c_5(g))b_k,\qquad X^*(g)=c_5(g)X \pmod {2^N},
 \qquad A=2\sum_{a\ge1}\log_5(1+t^{2a}),
\]
\[
 X=\sum_{l\ge1,\ l\ {\rm odd}}\bigl[
  \log_5(1-t^l)(l e_0)^k-\log_5(1+t^l)(l e_0+e_1)^k\bigr].
\]
Only finitely many rows contribute at each precision. These formulas follow by projection and the row norm before evaluation on Galois elements. Changing a representative by an integral coboundary leaves the tests invariant. The A146 image has kernel translations \((c_2,c_5)\in2\mathbb Z_2\times\mathbb Z_2\) at \(\chi=1\); for general \(\chi\) the parity of \(c_2\) is \((\chi^2-1)/8\bmod 2\). This is where the actual splitting tower enters the proof.

Write \(f=e_0-\delta e_1\), suppressing the twist on monomials, and represent \(f^l e_1^{k-l}\) by \(x^l\). The twisted action on a rational polynomial \(Q\) of degree at most \(k\) is
\[
 (gQ)(x)=\chi^{k+1}Q\bigl((x+4c_2+2v c_5)/\chi\bigr).
\]
The leading coefficient of \(X\) (at \(x^k\)) has valuation exactly one. Its \(l=1\) contribution is \(\log_5((1-t)/(1+t))\), of valuation one since \(v_2(t)=2\). The contributions of odd \(l\ge3\) have higher valuation. The constant coefficient of \(X\) is odd. For each interior power \(x^j\), the coefficient is \(\binom{k}{j}\) times an odd 2-adic integer. To see the parity, at row \(l=1\) the two linear forms have constant terms \(\delta\) and \(\delta+1\), one odd and the other even, and both logarithm weights are odd. All higher row weights are even. It follows that the least valuation among nonconstant coefficients is \(\epsilon_k\). The same minimum is attained among *even* positive exponents: the leading exponent is even, and when \(k\) has two or more binary digits one can take a proper power of two belonging to its binary support. This last assertion also follows by expanding \((1+x)^k\) in characteristic two.

### 2.2. Lower and upper bounds from the cocycles

For \(B\le N\), divisibility of \(Z'-\lambda X^*\) in the free cohomology image means exactly that its representative equals \((g-1)Q\) modulo \(2^B T\) for some \(Q\in T[1/2]\), for all \(g\). Here \(T=\operatorname{Sym}^k H_q(1)\). Indeed, subtracting a rational coboundary then produces a continuous cocycle in \(2^B T\); conversely a divisible free image has such a representative. This also accounts for the torsion ambiguity.

For \(B\le n\), the rational coboundary of \(x/4\) has value \((c_2+(v/2)c_5)b_k\bmod 2^B T\). The coefficient of \(x\) is \((\chi^k-1)/4\in 2^n\mathbb Z_2\), and the factor multiplying the constant term is \(\chi^k\equiv1\bmod 2^{n+2}\). The coboundary is integral since \(v\) is even. It suffices that \(W(v)-\lambda X(x)\) vanish coefficientwise modulo \(2^B\). For the single class take \(\lambda=0\). For the quotient choose \(\lambda=W(v)/X(0)\). This gives the two asserted lower bounds with \(X^*\) in place of \(H'\).

For necessity modulo \(2^B\), first let \(4\mid v\). Take an element with \((\chi,c_2,c_5)=(1,-v/2,1)\), which acts trivially on the coefficient. It forces \(W(v)-\lambda X(x)\equiv0\). If \(v\equiv2\bmod4\), use the actual elements \((-1,0,0)\) and \((5,-v/2,1)\). In the coordinate \(x\) both act diagonally. On each even polynomial power, the first acts by \(-1\), and its prescribed cocycle value is zero. Thus \(2Q_j\in2^B\mathbb Z_2\) for every even \(j\). On those same powers \(5^{k+1-j}-1\) is even, so the second coboundary is zero modulo \(2^B\). It follows that the *even* coefficients of \(W(v)-\lambda X(x)\) vanish modulo \(2^B\). The constant coefficient and the even coefficient attaining \(\epsilon_k\) already force \(B\le h_v+\epsilon_k\) for the quotient, and \(B\le h_v\) for the single class. Indeed if \(B>h_v\) the constant coefficient forces \(v_2(\lambda)=h_v\). This argument used the raw representatives, so applies through \(B=n+1\).

There is a second, independent obstruction at \(B=n+1\), even when \(W(v)=0\). Take \(\tau=(1,2,0)\) and \(\gamma=(5,1,0)\). On these generators \(X^*\) is zero, and \(Z'\) is respectively the constant 2 and the constant 1. If divisibility held, a rational polynomial \(Q\) would satisfy
\[
 (T_8-1)Q=2+2^B U(x),\quad U\in\mathbb Z_2[x],\qquad
 5^{k+1}Q((x+4)/5)-Q(x)\equiv1\pmod {2^B\mathbb Z_2[x]},
\]
where \(T_8Q(x)=Q(x+8)\). On rational polynomials \(8\partial_x=\log(T_8)\) by the finite exponential identity. Since \((T_8-1)^j\mathbb Z_2[x]\subset8^j\mathbb Z_2[x]\), the operator \(\log(T_8)/(T_8-1)=\sum_{j\ge0}(-1)^j(T_8-1)^j/(j+1)\) preserves integral polynomials. Thus \(Q'(1)\in1/4+2^{B-3}\mathbb Z_2\). In particular \(v_2(Q'(1))=-2\). Differentiate the second congruence at its fixed point \(x=1\). It gives \((5^k-1)Q'(1)\in2^B\mathbb Z_2\). But \(v_2(5^k-1)=n+2\), so the left side has valuation \(n<B\). This contradiction proves the cap for both orders.

Applying the same trivial-action or even-coefficient tests to \(X^*\) alone at precision two shows primitivity because its constant coefficient is odd. The coefficient \(\rho\) is even, so \(H'\) is primitive as well. Since \(H'\wedge Z'=X^*\wedge Z'\), both give the same quotient order for \(Z'\). By A152 the reduction of \(\eta\) modulo two is \(c_t(g)e_0^k\), where \(c_t=2c_2+v c_5+\delta(\chi-1)/2\). Its residue is the rational coboundary of \(\delta e_0^k/2\) modulo two, since all nonleading terms in that coboundary have even coefficients. Thus \(\eta\) is divisible by two in the free image. Its valuation row is 2. Consequently \(\eta/2\) has valuation one and splits off that row even after quotienting by the primitive \(H'\). This proves the claimed plane order, absence of extra mixed saturation, and the scale conversion stated above using A152.

### 2.3. Evaluation of the single parameter

Let \(F(v)=4\sum_{a\ge1}\log_5(1+16^a5^{2av})\) for \(v\in\mathbb Z_2\). The \(a=1\) term has valuation four after multiplication by 4, and subsequent terms have larger valuation. For distinct \(v,w\), the logarithm difference in the \(a\)-th term, including the factor 4, has valuation at least \(4a+2+v_2(2a)+v_2(v-w)\). This follows by taking the quotient of the two units and using \(v_2(5^z-1)=2+v_2(z)\) for \(z\in\mathbb Z_2\), \(z\ne0\). Thus \(v_2(F(v)-F(w))\ge v_2(v-w)+7\). The contraction theorem gives the unique fixed point and \(v_2(F(v)-v)=v_2(v-v_*)\) whenever \(v\ne v_*\). Since \(2W(v)=F(v)-v\), the assertion follows. Bit lifting gives \(v_*\equiv6756696113844292976\pmod {2^{64}}\), in particular \(v_*\equiv112\pmod {256}\).

The stand-alone check_dyadic.py implements a second test by solving the actual simultaneous coboundary systems on all four A146 generators. It checks every primal solution and every dual obstruction in the original matrix. It uses \(2+\lfloor\log_2(k+1)\rfloor\) as the torsion exponent bound, since \(\gamma\) is diagonal in the integral basis \(f-e_1,e_1\) and the eigenvalues on the twist are \(5^j\), \(1\le j\le k+1\). Checks use both signs and weights up to 64, at every precision through \(n+1\). They comprise 1,416 congruence certificates on 140 chart inputs and 512 independent scalar versus fixed-point comparisons. The proof covers all even exponents and all weights in the stated range.

Project inputs for this section are [A146](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f3329f6ea5c3caa6c69e3cc4a8e6a07d5000391a/checkpoints/F0-5c-A28-trace-pairing-even-dyadic-weighted-mass.md), [A152](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c55237c91314bc6c64e27409e7fdb5257073c8d8/checkpoints/F0-5c-A29-cartier-norm-nonmatching-residual.md) and [A157(b)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/28ed81245a417a787260ce1d947cc5591f0b6a29/checkpoints/F0-5c-A30-normalized-log-norm-middle-gauge-and-dyadic-orders.md).

### 2.4. The single normalized order at other even contact depths

Keep \(4\mid k\), and now take \(t=(-1)^\delta 2^d5^v\) with any positive even integer \(d\) and \(v\in\mathbb Z_2\). Put \(a=v_2(d)\), \(n=v_2(k)\), and
\[
 A_d=2\sum_{l\ge2,\,2\mid l}\log_5(1+t^l).
\]
The normalized order of \(Z'\) is zero whenever \(v\ne0\) and \(v_2(v)\le a\). When \(v/d\in2\mathbb Z_2\), it is exactly
\[
 \operatorname{ord}(Z')=\min\{(n+1-a)_+,\ v_2(A_d-v/d)\}.
\]
These conclusions concern the single class at general depth. The marked quotient has the additional relation treated in §§2.1–2.3 at depth two.

In fact the even-row and bottom norm at precision \(2^{n+1}\) is \((c_2+A_dc_5)b_k\) by the same root-constant calculation: \(1+t^l\) replaces \(1+16^{l/2}5^{lv}\). The new action translates \(x\) by \(2d c_2+2v c_5\) before division by \(\chi\). If \(v_2(v)\le a\), evaluate at \((-1,0,0)\) and \((5,1,-d/v)\). Both act diagonally in \(x\). The first forces twice the constant coefficient of a putative rational coboundary primitive to be even. In the second the constant component of the coboundary is then even, while the actual prescribed value \(1-A_d d/v\) is odd. This proves primitivity.

In the second chamber the element \((1,-v/d,1)\) acts trivially and detects \(A_d-v/d\). Conversely, the coboundary of \(x/(2d)\) removes \(c_2+(v/d)c_5\) up to depth \(n+1-a\). The independent obstruction uses \(\tau=(1,2,0)\), translating by \(4d\), and \(\gamma=(5,1,0)\), fixing \(x=d/2\) in the affine change of variable. At precision \(2^B\), applying \(\log(T_{4d})/(T_{4d}-1)\) to the translation congruence gives
\[
 Q'(d/2)\in (2d)^{-1}+2^B(4d)^{-1}\mathbb Z_2 .
\]
Here \(d/2\in\mathbb Z_2\), and the operator preserves integral polynomials by the proof for \(T_8\). For \(B\ge2\) the derivative has exact valuation \(-1-a\); hence the derivative of the \(\gamma\) congruence forces \(B\le n+1-a\). Test at \(B=n+2-a\) if \(a\le n\), and at \(B=2\) otherwise. Both precisions are within the certified root-constant range. 
It remains to exclude divisibility by two itself when \(a>n\). Then \(a\ge3\). Assume a rational polynomial \(Q\) solves the single-class congruences at precision two. At \((-1,0,0)\) and \(x=0\) we obtain \(Q(0)\in\mathbb Z_2\). At \(\gamma\) and its fixed point \(z=d/2\) the equation becomes \((5^{k+1}-1)Q(z)\equiv1\pmod2\), so \(v_2(Q(z))=-2\). On \(\tau\), \((T_{4d}-1)Q\in2\mathbb Z_2[x]\). Applying the integral logarithm quotient proves \(U=2d Q'\in\mathbb Z_2[x]\). If \(U(x)=\sum_j u_jx^j\), elementary polynomial integration gives
\[
 4(Q(z)-Q(0))=\sum_{j\ge0}u_j z^j/(j+1)\equiv U(z)\pmod2.
\]
Indeed \(v_2(z)\ge2\), so the terms for \(j\ge1\) on either side are even. The left side is odd; hence \(v_2(Q'(z))=-a-1\). Differentiating at the same fixed point requires \((5^k-1)Q'(z)\in2\mathbb Z_2\), yet its valuation is \(n+1-a\le0\). This proves primitivity in the remaining chamber and determines the normalized single order at every positive even depth. The companion program checks the new formula at sample even depths 4 through 24.
