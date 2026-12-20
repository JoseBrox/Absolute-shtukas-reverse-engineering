# Two nonsemisimple classes at the tree trace exponent

**Result (outstanding, scoped).** The full three-site trace exponent is exactly \(1/2\), at every fixed standard precision \(c\ge2\), for binary multiplication tensors of finite monomial lower-set algebras and of directed metric filtrations of matrix algebras. Neither class uses a modular plane. The second includes noncommutative algebras with square-zero radical, so the upper bound applies beyond degenerations of a diagonal tensor at minimal border rank.

## Extract the leading tensor without changing the exponential rate

Fix tensor leg dimension \(N\ge2\), write \(M=N^n\) and \(q=N^{cn}\). Suppose a fixed tensor \(B\) has exact traces of dimension \(\sqrt M\,e^{o(n)}\) on all powers, with coefficients in \(\mathcal O_L[1/u]\) for a fixed number field \(L\) and \(\gcd(u,N)=1\). This holds for split diagonal multiplication by the [integer triangle matching](group-tables-at-the-tree-trace-exponent.md#packing-the-trace-sum-without-paying-linearly-for-its-terms), and for ordinary matrix multiplication by its matrix-unit traces.

Apply fixed Laurent-polynomial coordinate maps over \(\mathcal O_L[1/u]\) on the three legs of \(B\), with result
\[
                        U(t)=t^k T+\text{higher powers of }t .
\]
Then \(U(t)^n\) has its lowest nonzero term \(t^{kn}T^n\) and a degree range of length \(O(n)\). Choose \(\ell\equiv1\bmod N\) larger than that range, with \(\ell=O(n)\). If \(\zeta\) is a primitive \(\ell\)th root, the coefficient extraction is exactly
\[
                 T^n=\frac1\ell
                       \sum_{j=0}^{\ell-1}\zeta^{-jkn}U(\zeta^j)^n .
\]
At each root apply the evaluated coordinate maps to the original trace families. They are defined even for negative powers because every root is a unit. Put the prefactor \(q^2\zeta^{-jkn}/\ell\) in one family and sum by block diagonal concatenation. All coefficients now lie in \(\mathcal O_{L(\zeta)}[1/(u\ell)]\), with the denominator coprime to \(N\). To descend, expand each of the three matrix families in an absolute integral basis; project the scalar coefficients of each blockwise trace by a \(\mathbb Z\)-linear map fixing \(1\), extended after localization. This costs a factor at most \([L(\zeta):\mathbb Q]^3=O(n^3)\); the \(\ell\) evaluated blocks likewise cost only a polynomial factor. Reducing modulo \(q^3\) therefore realizes \(q^2T^n\) exactly in dimension \(\sqrt M\,e^{o(n)}\). If fixed changes of coordinates have additional denominators at primes over \(N\), clear them at the three legs before the \(n\)th power; \(q^2\) absorbs them for all sufficiently large fixed \(c\). Neither application below needs that concession.

## A deformation for every finite lower set

Let \(S\subset\mathbb N^r\) be finite and downward closed, with \(N=|S|\). Its binary basis is \(\{x^\alpha:\alpha\in S\}\), with \(x^\alpha x^\beta=x^{\alpha+\beta}\) if \(\alpha+\beta\in S\), zero otherwise. Pick distinct \(a_0,a_1,\ldots\) (only finitely many are used) from the roots of unity of a fixed order coprime to \(N\). Distinct root differences are units at all primes over \(N\), since that root polynomial has simple reduction. Put
\[
 Q_\alpha(x,t)=\prod_i\prod_{j<\alpha_i}(x_i-a_jt),\qquad
 V_{\beta,\alpha}=\prod_i\prod_{j<\alpha_i}(a_{\beta_i}-a_j).
\]
Evaluation at \(x_i=a_{\beta_i}t\), \(\beta\in S\), is \(V\operatorname{diag}(t^{|\alpha|})\). Ordered by a linear extension of the coordinate order, \(V\) is triangular with unit diagonals locally over \(N\). Its inverse has only denominator primes away from \(N\). Thus the first two coordinate maps for diagonal multiplication are \(t^{|\alpha|}V_{\beta,\alpha}\), and the third is \(t^{-|\gamma|}(V^{-1})_{\gamma,\beta}\).

The polynomial \(Q_\alpha Q_\beta\) is a linear combination of \(Q_\gamma\) with \(\gamma\le\alpha+\beta\) coordinatewise. A term with \(\gamma\notin S\) vanishes on all evaluation points by the lower-set property. The coefficient on the leading index \(\alpha+\beta\) is one; every other retained coefficient is divisible by \(t\), by homogeneity. Consequently the contraction has no negative powers after evaluation and decoding, and its constant tensor is exactly the monomial multiplication table. This proves the trace upper bound at the standard moduli.

## A genuinely noncommutative family

For \(d\ge2\), give each matrix unit \(E_{ij}\) a nonnegative integer weight \(w_{ij}\) with \(w_{ii}=0\) and \(w_{ik}\le w_{ij}+w_{jk}\). Replace the matrix-unit multiplication by
\[
 E_{ij}E_{jk}=
 \begin{cases}
 E_{ik},&w_{ij}+w_{jk}=w_{ik},\\
 0,&w_{ij}+w_{jk}>w_{ik}.
 \end{cases}
\]
Noncomposable indices still give zero. On the first two legs of the ordinary multiplication tensor apply \(t^{w_{ij}}\), on the output dual apply \(t^{-w_{ik}}\). All powers on composable triples are nonnegative by the triangle inequality, and the zero-order coefficient is the stated law. Associativity also follows by specializing the polynomial family of associative laws. Thus the same integral trace bound holds over the standard moduli, now with \(N=d^2\).

If every off-diagonal weight is one, the off-diagonal radical is square-zero and the law is visibly noncommutative: \(E_{ii}E_{ij}=E_{ij}\) but \(E_{ij}E_{ii}=0\) for \(i\ne j\). This cannot be a degeneration of a rank-\(N\) diagonal tensor. Indeed, for a rank-\(N\) tensor and any invertible distinguished slice \(L_e\), its normalized slices \(L_xL_e^{-1}\) commute by a rank-\(N\) diagonal factorization. Clearing the inverse by adjugates gives polynomial commutativity identities on the closure as well. In a unital multiplication table \(L_e=I\), and \([L_{E_{ii}},L_{E_{ij}}]e=E_{ij}\ne0\) in this example. The matrix-unit degeneration above avoids that diagonal restriction.

## A matching lower bound at fixed precision

In either law contract the middle leg with the unit in every position and identify the first and third bases. This gives the identity slice \(q^2 I_M\). The monomial unit has one label. The matrix-filtration unit has \(d^n=\sqrt M\) middle words, so the coefficient error in the latter case is at most \(\sqrt M\,q\); in the former it is at most \(q\). The lifted matrix of pair traces still has rank at most \(D^2\), since the middle matrices are summed first. Hence \(q^2I_M-E=P+q^3Z\) with integral \(P,Z\) and \(\operatorname{rank}P\le D^2\). For \(q\ge M^2\), the left side is invertible: \(\|E\|_2\le M^{3/2}q<q^2\). Its row norms are at most \(q^2+Mq\), so its determinant is at most \(e q^{2M}\) in absolute value. Column expansion on the right makes it divisible by \(q^{3(M-D^2)_+}\). Therefore \(D^2\ge M/3-1/(3\log q)\), giving exponent \(1/2\) at each fixed \(c\ge2\).

## Other exponentially bounded moduli

The two explicit classes also work for integer modulus families \(M^2\le q(n)\le e^{Cn}\). Choose a prime \(\ell\) larger than the \(O(n)\) coefficient degree range and all fixed Newton node counts, but of size \(O_C(n)\), with \(\ell\nmid q(n)\). Indeed the elementary Chebyshev upper and lower bounds for the sum of \(\log p\) over primes give an interval \((An,Kn]\) whose prime-log sum exceeds \(Cn\) when \(K\) is sufficiently large relative to \(A,C\). Not all those primes can divide \(q(n)\). In the Newton proof use distinct powers of the same primitive \(\ell\)th root as nodes. Their pair differences have norms supported only at \(\ell\), so every interpolation denominator and the Fourier factor \(1/\ell\) remain units modulo \(q(n)^3\). All degree overhead remains polynomial. The identity-slice lower bound used only \(q\ge M^2\).

The [exact replay](nonsemisimple-tables-at-the-tree-trace-exponent.js) checks a lower set at powers one and two, including zero Laurent coefficients and the root-filter condition, and two full matrix-unit power tables and their associative products. The finite controls check the exact algebra of the construction and do not replace the asymptotic proof.

This rules out these full-slice table families as candidate witnesses, not general nonsemisimple tensors or the plane conjecture itself.
