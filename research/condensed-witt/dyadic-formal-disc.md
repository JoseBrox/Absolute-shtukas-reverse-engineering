# Derived base change at the dyadic parameter \(-1\)

In weight two on one label, the two marked maps have the **same determinant order** on the characteristic-two formal disc around \(q=-1\), but different cokernels. The full finite-depth derived reductions distinguish them. This is a calculation with the original polynomial matrices, not an extension of a pointwise Smith basis to a formal disc.

## Integral presentation over the formal disc

Set \(R=\mathbb Z_2[[s]]\) and \(q=-1+s\). Fix a positive even forward index \(n\), and put \(F=[n]_q/s\in R\), using \([n]_q=(1+q)[n/2]_{q^2}\). In the basis \(h_1^2,h_2\), the dilation \(D_n\) is \(s^2F^2 I_2\). The forward map \(B_n\) is triangular with diagonal \(([n]_q^2,[n]_{q^2})\) and off-diagonal \(\sum_{a<b<n}q^{a+b}\). The polynomial identities
\[
 [n]_{q^2}=F(1+q^n),\qquad
 \sum_{a<b<n}q^{a+b}=q F [n-1]_q
\]
follow by factoring \(q^{2n}-1\), and by summing the geometric series for each \(b\), respectively. The second identity is the degree-two elementary symmetric polynomial in \(1,q,\ldots,q^{n-1}\). The factors \(q\) and \([n-1]_q\) are units of \(R\), because \(n-1\) is odd. Factoring \(F\) from the matrix and using the resulting unit entry gives an actual integral equivalence
\[
 B_n\sim\operatorname{diag}\bigl(F,\ s^2F^2(1+q^n)\bigr),\qquad
 D_n=s^2F^2 I_2 .
\]
Equivalence uses invertible row and column operations on \(B_n\), not simultaneous diagonalization of the pair. Both matrices are injective over the domain \(R\). Their cokernels have these two-term free resolutions, which can be base changed without requiring flatness.

## All depths on the characteristic-two disc

Write \(n=2^r m\) with \(m\) odd and \(t=2^r-1\). Over \(\mathbb F_2[[s]]\) the identity \(q^n-1=((1+s)^m-1)^{2^r}\) gives order \(2^r\) for \(1+q^n\). Hence \(F\) has order \(t-1\), and the elementary divisor exponents are
\[
 B_n:\ (t-1,3t+1),\qquad D_n:\ (2t,2t).
\]
In each case the determinant has order \(4t\); the exponent lists are distinct for every even \(n\).

For every \(h\ge1\) set \(R_h=\mathbb F_2[s]/(s^h)\), viewed as a quotient of \(R\). The ordinary specialization of each cokernel and the degree \(-1\) homology of its derived specialization each have one cyclic summand \(R_h/(s^{\min(h,b)})\) per listed exponent \(b\). In fact the degree \(-1\) summand is canonically the annihilator of \(s^b\) for the corresponding diagonal presentation, isomorphic to that cyclic module. In particular with \(n=2\), the two lists are \((0,4)\) and \((2,2)\). The reduced kernel lengths are \(\min(h,4)\) and \(2\min(h,2)\); the same lengths hold for the reduced cokernels. Already reducing modulo \(s^2\) gives lengths \(2\) and \(4\), although the unreduced characteristic-two determinant orders agree. Keeping only the determinant, even as a formal divisor, cannot recover this marked comparison.

The [exact replay](check-formal-disc.js) builds the original weight-two matrix over \(\mathbb F_2[s]\) by multiplying the marked series and independently checks the predicted elementary divisors from its entries and determinant. The formal disc here is a base change of the polynomial model. This does not show that an intrinsic condensed or solid reconstruction carries that formal base.
