# Literal restriction is primitive; additive alphabet folding has arithmetic charges

In the [six-local-Walsh graphic module](frozen-m-six-local-walsh-graphic-geometry.md) inside the exact numerical 207 atlas, every literal coordinate restriction is primitive. A surjective **alphabet fold** is a different operation. There is a clean all-prime criterion for when a marked equality submodule itself descends, and an exact Smith matrix for the pushed-forward image when it does not. This is a result about the actual local integral Walsh modules, not about transporting their real covariances or embedding a single global parity atlas.

## Three operations, two notions of preservation

Let \(G\) be a graph on the codeword slots \(V\); the marked equality module \(W_G\subset R^V\) consists of functions constant on connected components of \(G\). A literal restriction is intersection with a coordinate submodule, as before. A change of alphabet \(f:V\to T\) also gives two different maps:
\[
 (f^* y)_v=y_{f(v)},\qquad (f_*x)_t=\sum_{v\in f^{-1}(t)}x_v .
\]
They satisfy \(f_*f^*=\operatorname{diag}(|f^{-1}(t)|)\), not the identity. Assume \(f\) is surjective.

* **Duplication/pullback** is clean: \((f^*)^{-1}(W_G)=W_{f(G)}\), where loops are deleted from the contracted graph. The equality equations are literally \(y_{f(a)}=y_{f(b)}\), and the spanning-forest pivots remain primitive over every coefficient ring.
* The **additive pushed-forward image** \(f_*W_G\) is the column image of
  \[
                 C_{t,K}=|f^{-1}(t)\cap K|
  \]
  with columns indexed by the connected components \(K\) of \(G\). This follows by pushing forward the component-indicator basis. Smith factors over \(\mathbb Z\) keep the same integral pivots after any fixed free multiplicity extension or base change. Bad prime powers measure nonsaturation of the image, even though the original module is primitive.
* The **marked submodule itself descends** through \(f_*\) iff \(W_G=f_*^{-1}(B)\) for some submodule \(B\subset R^T\). Since \(f_*\) is surjective, this is equivalent to \(\ker f_*\subset W_G\); then \(B=f_*W_G\). A pushed-forward image can be primitive while actual descent still fails.

The kernel has basis \(e_v-e_{r(F)}\) within each fiber \(F\), for one representative \(r(F)\). A normal \(e_a^*-e_b^*\) of \(W_G\) annihilates this kernel precisely when its coefficients are constant on every fiber. Over a nonzero coefficient ring with \(2\ne0\), this means that every tested edge has two **singleton-fiber** endpoints. Over a ring with \(2=0\) there is one further option: the two endpoints may form a doubleton fiber by themselves. For a family of graph edges that pair must be an isolated two-vertex component, because an edge to any third vertex would have coefficients \(1,0\) on the doubleton fiber. In particular over \(\mathbb Z/2\) folding the two endpoints of an isolated equality edge descends to the zero condition at its folded coordinate, but over \(\mathbb Z/4\) the same fold fails already on the source difference \(e_a-e_b\), whose normal value is \(2\). Thus the characteristic-two exception does not survive all finite dyadic depths.

For a concrete separation of both tests, let \(G\) have just edge \(01\) and fold physical slots \(0,2\) together, keeping \(1,3\) separate. With columns for components \(01,2,3\) and rows for fibers \(02,1,3\), the count matrix is
\[
           \begin{pmatrix}1&1&0\\1&0&0\\0&0&1\end{pmatrix}.
\]
It is unimodular, so the image is the full quotient. But the kernel shift \(e_0-e_2\) violates the marked equality. Thus image saturation cannot replace descent.

## Complete four-slot census

The only possible bad primes in \(K_4\) folds are \(2\) and \(3\): any nonzero maximal minor of the count matrix has absolute value at most the product of its positive column sums by the determinant bound, and the total count is four. The product is at most four. The exact enumeration for nonzero Smith profiles is:

| Profile | Component/fold partitions | Labelled graph/fold pairs |
|---|---:|---:|
| \(1\) | 28 | 447 |
| \(1,1\) | 104 | 224 |
| \(1,1,1\) | 36 | 36 |
| \(1,1,1,1\) | 1 | 1 |
| \(1,1,2\) | 6 | 6 |
| \(1,2\) | 36 | 72 |
| \(1,3\) | 4 | 16 |
| \(2\) | 6 | 117 |
| \(2,2\) | 3 | 3 |
| \(4\) | 1 | 38 |

There are \(225\) component/fold partition pairs and \(960\) labelled graph/fold pairs. The latter have 708 primitive pushed-forward images, but only 84 actual descended graph modules over \(\mathbb Z\) (also 84 over \(\mathbb Z/3\) or \(\mathbb Z/4\)); the genuine descent count is 105 over \(\mathbb Z/2\). For the bad-prime examples, a pair of components of size two folded separately gives the profile \((2,2)\); a triple component and a singleton folded separately give \((1,3)\); folding a connected four-block to one slot gives \((4)\). In larger local graphic arrangements a connected component of cardinality \(p^k\) folded to one slot produces the factor \(p^k\), for any prime \(p\): the small four-slot list does not imply a field-independent folding theorem on growing alphabets.

Run `python scattering-check/check_frozen_m_six_local_walsh_folds.py` for the exact component indicators, Smith profiles, root-difference kernel pivots, contracted pullback equations, and modular descent truth values.
