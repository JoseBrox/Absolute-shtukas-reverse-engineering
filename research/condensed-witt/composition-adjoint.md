# The adjoint of marked Witt composition

The [normalized integral pushforward](integral-pushforward.md) gives a return map for the supplied finite algebra comparison. It is integral even where the comparison drops rank. At the smallest dyadic collision, the return remains nonzero but its composite with the forward map vanishes.

## Adjoint and conductor

Over the Laurent ring \(R\), let \(A=A_{mn}(q)\), \(B=A_m(q)\otimes_R A_n(q^m)\), and let \(f:A\to B\) be the [marked composition](algebra-composition.md), \(z\mapsto xy\). Use the highest-coefficient functional \(\lambda_A\) on \(A\), and the tensor of the two highest-coefficient functionals \(\lambda_B\) on \(B\). Their multiplication pairings are perfect: each monic factor has unit antidiagonal, and tensoring identifies the tensor product with its dual. Thus there is a unique \(R\)-linear map \(T:B\to A\) satisfying
\[
  \lambda_A(T(b)a)=\lambda_B(b f(a)).
\]
It commutes with arbitrary base change, including nonflat specialization, since both perfect pairings do. The identity \(T(f(a)b)=aT(b)\) follows by testing both sides against all \(a'\in A\). Adjoint formation reverses composition. For three supplied factors, the common product pairing on the same terminal algebra therefore makes the two total returns equal. This does not identify their middle lattices.

Write \(Q_s(u;X)=\prod_{i<s}(X-u^i)\). On the generic split fiber, in the slot \((x_i,y_j)=(q^i,q^{mj})\), the map \(fT\) is multiplication by
\[
 J_{ij}=\frac{Q'_{mn}(q;x_i y_j)}
 {Q'_m(q;x_i)\,Q'_n(q^m;y_j)} .
\]
This follows from the two Lagrange weights \(1/Q'\) in the defining pairing. In particular \(J=fT(1)\) belongs to \(B\) integrally: the displayed fraction is only its expression on the split generic fiber. The identity \(fT(b)=Jb\) then holds over \(R\) by freeness, and after every base change.

On the unspecialized algebra \(f\) is injective and identifies the generic fibers. Its conductor in \(B\) is exactly \(JB=f(T(B))\). In fact \(\lambda_A\) on the common generic algebra is \(\lambda_B(-/J)\). If \(bB\subset f(A)\), then \(\lambda_B((b/J)B)\subset R\); perfection on \(B\) implies \(b/J\in B\). Conversely \(JB=f(T(B))\) is an ideal of \(B\) contained in \(f(A)\). At a discrete valuation ring with the same generic comparison property, \(T\) has the transpose matrix of \(f\) up to invertible changes of basis. Hence the conductor colength is twice the colength of \(f(A)\) in \(B\). The specialized image of this conductor is not asserted to be the conductor of the specialized image of \(f\).

## The collision distinguishes the return from its composite

At \(q=1\) use \(t=z-1,\ u=x-1,\ v=y-1\). These centered monic bases retain the normalized functionals; \(f(t)=u+v+uv\). In any index pair the coefficient of \(t^{mn-1-s}\) in \(T(1)\) is
\[
 [u^{m-1}v^{n-1}](u+v+uv)^s.
\]
Indeed this is the pairing with \(t^s\) in the truncated collision algebra. It is zero unless \(s\) is between \(\max(m,n)-1\) and \(m+n-2\). In this range the coefficient is the multinomial count with multiplicities \(s-n+1,\ s-m+1,\ m+n-2-s\) on \(u,v,uv\).

For \(m=n=2\), the literal values on the named basis are
\[
 T(1)=2t+t^2,\qquad T(u)=T(v)=t^2,\qquad T(uv)=t^3.
\]
The composite is multiplication by \(J=2u+2v+4uv\). Modulo \(2\) it vanishes, but the return has image \(\langle t^2,t^3\rangle=\ker(f\bmod 2)\). Thus a test of the composite alone misses the entire image of the return. More generally, if \((m-1)(n-1)>m+n-2\), then \(J=0\) integrally on the \(q=1\) collision, since \(T(1)\) starts in degree \((m-1)(n-1)\) and the target has no such degree, although \(T(1)\) itself has a nonzero coefficient from the top-degree binomial term.

The [exact replay](check-composition-adjoint.js) compares the return at \(q=1\) on the actual truncated polynomial products and checks the split derivative identity in rank four. These are controls on the supplied algebraic comparison and on a possible future intrinsic pushforward, not an extension of the AP middle-incidence pilot or a construction of the overlap.
