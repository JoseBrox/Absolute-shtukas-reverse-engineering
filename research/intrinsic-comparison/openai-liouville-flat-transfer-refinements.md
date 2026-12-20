# A direct congruence bound and a smaller Liouville constant

These independently reviewed refinements follow the [Liouville certificate transfer](openai-liouville-flat-transfer.md). The first uses only OpenAI’s published all-scale comparison, without constructing its prime functionals or identifying them with Alpöge’s. The second keeps the exact source certificate and strengthens its constant.

## A direct common-scale estimate

Let \(A\ne0\) be an integral placed tensor with geometric value \(a\), positive width \(W\) and \(h=\log\|A\|_{\mathrm F}\). For each prime \(p\) in a finite set assume \(A\equiv Y_p\bmod p^{b_p}\), where \(Y_p\) is integral and either zero or of smaller geometric value than \(A\). Put \(d_p=b_p\log p\), \(B=\sum_p d_p\), and \(\rho_p=\exp((H(Y_p)-a)/W)\) for nonzero \(Y_p\), with \(\rho_p=0\) otherwise. No coefficient bound is needed on \(Y_p\). For any common scale \(\lambda>0\),
\[
 B\le h+\frac W\lambda\sum_p\log\!\big(1+(1+e^{\lambda d_p/W})\rho_p\big).
\tag{1}
\]
Indeed \(C_p=(A-Y_p)/p^{b_p}\) is nonzero integral and the geometric sum estimate gives \(e^{(H(C_p)-a)/W}\le1+\rho_p\). Applying the local sum estimate to \(A=p^{b_p}C_p+Y_p\) and using the comparison on \(C_p,Y_p\) gives
\[
 e^{(P_\lambda(A)-a)/W}\le e^{-\lambda d_p/W}(1+\rho_p)+\rho_p .
\]
This holds on the support of the local law. All bounds are on the *same* tensor \(A\) and at the *same* scale \(\lambda\), so taking expectations in the global comparison proves (1); losses at other primes are nonnegative. At width zero, geometric values of nonzero tensors vanish and the strict gap forces all \(Y_p=0\), so the assertion follows directly from entrywise divisibility.

For a family indexed by \(m\), keep the placements fixed, assume \(h=O(m)\), and let \(g(m)>0\) be a uniform lower bound for the geometric gaps. Remove zero exponents and write \(s\) for the number of remaining primes. For \(B>0\), choose \(\lambda=W\log(s+1)/B\). Convexity bounds the exponential on \([0,B]\) by its chord, so (1) gives
\[
 B\le h+\frac{3Bs}{\log(s+1)}\,e^{-g(m)/W}.
\tag{2}
\]
The possible absence of an a priori bound on \(B\) causes no problem. For a fixed \(K>1+\sup_m h/m\) beyond finitely many \(m\), take the shortest sublist in any fixed order whose sum exceeds \(Km\), if one exists. Its preceding subtotal is at most \(Km\), so the ordered distinct-prime bound \(\sum\log p\ge\log((s+1)!)\) for that preceding list shows that the prefix has \(O(m/\log m)\) primes after adding one. This count does not bound the overshooting exponent and is not required to. Since \(s/\log(s+1)\) increases, (2) for the prefix gives \(B_{\rm prefix}\le h/(1-o(1))<Km\) whenever \(g(m)\ge 2W\log m-(2W-\delta)\log\log m\), \(\delta>0\). Thus the entire list has \(B=O(m)\) and \(s=O(m/\log m)\). Applying (2) once more gives the uniform bound
\[
 B\le h+O\!\left(\frac{m^2}{(\log m)^2}e^{-g(m)/W}\right).
\]
In particular a linear gap gives an exponentially small remainder, and at the displayed logarithmic threshold the remainder is \(O((\log m)^{-\delta/W})\). These are sufficient gap conditions, not sharp necessity.

## Lowering the constant in the actual certificate

For the proposed singleton flat the Liouville clause is valid with
\[
 C(\kappa)=\max\{0,(1-\kappa/\pi)/2\}.
\]
The order of the source quantifiers is unchanged. Let \(N\ge1\) be the actual support bound and \(a_\infty=\log\max|T|\). Supported coordinate tensors have value zero, so \(H(T)\le W\log|\mathrm{supp}(T)|\le WN\). The placement condition gives \(W\le\pi\), by bounding the directional support function by \(1\) and integrating. Since the flat test gives \(v\le H(T)\), the conclusion holds directly if \(\kappa\ge\pi\) or \(W=0\).

Otherwise suppose the conclusion fails. Then \(\epsilon_0=H(T)-s>\kappa N\), including when \(s<0\), and we can choose \(\kappa/\pi<\beta<1\) with \(\pi\beta N<\epsilon_0\). Take actual active coordinate sets of sizes \(d_i\) with \(\sum_i\log d_i\le N\). For fixed large \(k\), split the \(k\)-block coordinates at each site into pieces of size at most \(\lceil d_i^{k(1-\beta)}\rceil\). Their product partitions \(T^{\otimes k}\) into at most \(2^\ell e^{k\beta N}\) integral restrictions, each supported in at most \(2^\ell e^{k(1-\beta)N}\) positions, where \(\ell\) is the number of labels. By the geometric sum inequality one of these restrictions \(R\) satisfies
\[
 H(R)\ge kH(T)-W(k\beta N+\ell\log2),\qquad
 \log\|R\|_{\rm F}\le k(a_\infty+(1-\beta)N/2)+(\ell/2)\log2 .
\]
For large fixed \(k\) the first is strictly greater than \(ks\), and the second strictly less than \(k(a_\infty+C(\kappa)N)\).

In every original witness of degree \(m=kn+r\), apply the same coordinate projection on each full block, leaving the remainder unchanged. It preserves all congruences, keeps every nonzero projected approximant at value at most \(ms\), and gives a nonzero main tensor \(R^{\otimes n}\otimes T^{\otimes r}\) with a fixed positive linear gap. Its Frobenius logarithm is at most \(m(a_\infty+C(\kappa)N-\eta)+O(1)\) for some \(\eta>0\). By (1)–(2) the sum of precisions is strictly less than \(m(a_\infty+C(\kappa)N)\) for all sufficiently large witnesses. The original, unprojected witness at a maximizing coefficient gives the reverse bound with exactly the same exponents. This contradiction proves the clause, in particular allowing \(C=1/2\) uniformly.

For the zero-constant range, a separate estimate is stronger: $H(T)\le\sum_i\|y_i\|\log d_i\le N$. Put one rank-$d_i$ diagonal between the origin and each label, and contract all origin legs by the coefficient tensor at the single common origin. Geometric restriction is allowed with arbitrary rational coefficients, and the total diagonal value is the displayed sum. Thus the Liouville conclusion is already immediate for $\kappa\ge1$, where one can take $C=0$. This does not improve the stated positive upper constant when $0<\kappa<1$.

### A positive lower bound for this singleton

For \(0<\kappa<1\), let \(\alpha_\kappa\in(0,1/2)\) satisfy \(h_2(\alpha_\kappa)=(1-\kappa)\log2\), where \(h_2(x)=-x\log x-(1-x)\log(1-x)\). A universal constant for this particular singleton must be at least \(\alpha_\kappa/2\). Use \(T=\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\) at two unit antipodes, \(N=\log4\), \(v=2\log2\), and no tests. The two-site value is \(2\log\operatorname{rank}\) by integral-format rational restrictions to the rank diagonal and back. The factorization
\[
 T=\begin{pmatrix}1&0\\1&1\end{pmatrix}
 \begin{pmatrix}1&0\\0&-2\end{pmatrix}
 \begin{pmatrix}1&1\\0&1\end{pmatrix}
\]
gives an integral congruence modulo \(2^{\lfloor\alpha m\rfloor}\) by dropping the diagonal slots of valuation at least \(\lfloor\alpha m\rfloor\) in the tensor power. For \(\max(0,2C)<\alpha<\alpha_\kappa\), the rank of the retained part is at most \(e^{m h_2(\alpha)}\) by the binomial generating-function bound. Its coefficients are bounded by \(3^m\) because the two outer matrix powers have only 0 and 1 entries. The original coefficients have absolute value 1, so the final precision inequality holds eventually at \(C\), but the Liouville conclusion fails for \(s=2h_2(\alpha)\). This does not show that the improved upper constant is optimal or give a lower bound for other choices of the certificate.
