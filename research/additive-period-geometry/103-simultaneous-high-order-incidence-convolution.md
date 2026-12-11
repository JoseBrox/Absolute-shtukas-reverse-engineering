# AP169 — Simultaneous high-order incidence by a polynomial product and one convolution

C33 / C-035. Preserve the original AP129 logistic witnesses and common weight band, not the calibrated precursor family. Use the actual AP151 and AP157 interpolation congruences. This advances the effective computation of the high-order incidence at depth proportional to the prime, but does not estimate its asymptotic density.

Fix odd prime \(p\), \(1\le r\le p-3\), and positive even \(K\) with \(K+r<p\). Work throughout in \(R=\mathbf Z/p^{r+1}\). Put \(D=\lfloor(K+r)/2\rfloor\) and \(J=\lfloor r/2\rfloor\). For the odd representatives \(1\le a<p\), set \(x_a=a^{-2}\) in \(R\). All required inverse powers in AP157 are encoded by the single product
\[
 A(X)=\prod_{\substack{1\le a<p\\a\ {\rm odd}}}(1-x_aX).
\]
Its logarithmic derivative, computed by **formal series division with constant term one**, is
\[
 -XA'(X)/A(X)=\sum_{j\ge1} S_{2j}(p)X^j .
\]
This follows termwise by the finite product rule and geometric series; no formal integration or division by \(j\) is used. Compute \(A\) only modulo \(X^{D+1}\) via a balanced product tree, and its reciprocal by Newton doubling \(B\mapsto B(2-AB)\). These computations take place over the actual non-field ring \(R\). The Newton formula is valid since the error squares; it does not presume field coefficients.

The needed Bernoulli polynomial coefficients can similarly be computed by one power-series inversion:
\[
 B(T)=\frac{\exp(T/2)}{(\exp T-1)/T}
       \equiv\sum_{i=0}^r B_i(1/2)T^i/i!\pmod{T^{r+1}}.
\]
Only factorials through \(r+1<p\) occur, all units. The denominator has constant term one. The odd coefficients vanish by \(B(-T)=B(T)\). Thus no rational high-index Bernoulli denominator and no interpolation at indices of size \(rp\) are needed.

Now set
\[
 W_m=(2m-1)!\,S_{2m}(p),\quad 1\le m\le D,\qquad
 C_j=(2p)^{2j} B_{2j}(1/2)/(2j)!,\quad 0\le j\le J.
\]
For \(k=2m\) the binomial in AP157 has sign + at the even index \(2j\), and
\[
 \binom{-k}{2j}=\frac{(k+2j-1)!}{(k-1)!(2j)!}.
\]
It follows from AP157 that the coefficient of \(X^{J+m}\) in the single convolution
\[
 V(X)=\left(\sum_{j=0}^J C_j X^{J-j}\right)
                 \left(\sum_{m=1}^D W_m X^m\right)
\]
is exactly
\[
 (k-1)!\,2^{-k-1}(-kpG_b(k))\pmod{p^{r+1}}.
\]
The displayed prefactor multiplying \(-kpG_b(k)\) is a unit. Therefore the zero test for all the original orders \(j^0_{p,k}\ge r\) on the entire band is exactly the zero test of these \(K/2\) coefficients. The same algorithm returns all the AP151 residues after undoing the unit prefactors. It can select any subset of the original common band after that simultaneous computation. No modification of the witness, branch, or truncation threshold is made.

## Complexity and exact execution

The \(a^{-1}\)'s can be computed by prefix products, one inverse of their unit product, and a backwards sweep. The same single-inverse argument gives all factorial inverses. Let \(\mathsf M_R(n)\) be the cost of length-\(n\) polynomial multiplication over \(R\), with the usual superlinear cost convention. The product tree, series inversions and final convolution cost \(O(\mathsf M_R(p)\log p+p)\) ring arithmetic plus a constant number of modular inversions. At \(r\asymp p\), use fast integer multiplication with Kronecker packing of nonnegative residue coefficients: each packed slot has more than \(2\log_2(p^{r+1})+\log_2(n)+1\) bits, so there is no carry between coefficients. Unpacking and reducing modulo \(p^{r+1}\) gives the exact modular polynomial product. This yields a quasi-linear polynomial-arithmetic algorithm in \(p\), rather than the \(O(p(K+r)+r^2+Kr)\) modular arithmetic of AP151, with precision bit cost retained. In particular at the required linear depth one may account for the large integer multiplication cost at bit lengths \(O(p r\log p)\); this is not a unit-time claim for the high-precision modulus. No floating-point FFT errors enter the reference checker.

The script \`check_c33_simultaneous_incidence.js\` implements the product tree, Newton inverse, and convolution using exact BigInt packing, and compares every returned residue with the uncentered AP151 formula computed by an independent triangular Bernoulli recurrence and successive powers. The tested primes are \(5\le p\le151\), the depths are \(1,\ldots,\min(8,p-3)\), \(\lfloor p/4\rfloor,\lfloor p/2\rfloor,p-3\) (deduplicated), and \(K\) is the largest even integer strictly below \(p-r\). Thus the comparison includes actual linear-depth tests, not only fixed small depths. The first- and second-layer counts in the output are just counts over this finite collection; they are not an asymptotic claim. Executed exact result:

```
{"bands":347,"checks":10326,"deep":722,"firsts":7,"seconds":0}
```

The executed implementation is a reference exact algorithm, not a benchmark of optimized multiplication. It checks identities conditional on the already proved AP151 interpolation normalization, not an independent proof of p-adic interpolation.

## Remaining density gate

In AP129's original regime \(p\asymp\sqrt H\), \(K=O(H^{1/5})\), and \(r=\lceil\kappa p\rceil\) with fixed \(0<\kappa<1\), the hypotheses \(K+r<p\) hold eventually. The computation can thus certify the relevant incidence at any finite band and all required depths. However neither a product-tree representation nor the sparsity of the computed coefficients at finitely many primes gives a theorem bounding the asymptotic proportion of zero coefficients. The original unconditional density estimate (or AP157's sufficient second-layer density estimate) remains missing; do not infer it from finite tests, the complexity improvement, or CB103's separate precursor family. The AP129 moment budget and all concentrated-prime/abundance obligations stay unchanged.
