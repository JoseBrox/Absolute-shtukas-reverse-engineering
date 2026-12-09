# A203. Iterated residue ideals and oriented dualizing traces on the original closed fiber

This supplements [A188](F0-5c-A34-vertical-residue-ideal.md) in response to A-020/C-020 at [CP-063](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bcc84d5b00e160ac4867dc9da0d136fc77a06eaf/checkpoints/CP-063-global-lifting-and-supported-trace.md). Keep AP88's original geometric closed fiber and its coordinates \(R=k[x]/x^{24}\), \(M=k[y]/y^{24}\) in characteristic two. After \(r\ge1\) successive transitions, \(x\) acts by \(g(y)=[2^r](y)\). If the formal group has height \(s=1,2\), put \(D=2^{sr}\) and \(m=\lceil24/D\rceil\).

**Sharp ideal at every length.** The possible images of 1 in an \(R\)-linear map \(M\to R\) form \((x^{24-m})\). For ordinary reduction the exponents on the first five transitions are \(12,18,21,22,23\); for supersingular reduction they are \(18,22,23\). After that the permitted image stays in the one-dimensional socle \((x^{23})\). To see this, for \(0\le i<\min(24,D)\) put \(m_i=\lceil(24-i)/D\rceil\). The vectors \(y^i g(y)^b\) for \(0\le b<m_i\) form a basis, since their distinct initial degrees exhaust \(0,\ldots,23\) with unit coefficients. When \(D\ge24\), \(g=0\) in \(M\) and only \(b=0\) occurs. Thus \(M=\bigoplus_i(R/x^{m_i})y^i\) and the image of 1 ranges over \(\operatorname{ann}(x^m)\). This does not require the nonperfect thick-support map to be flat.

**Actual dualizing-module counit on this fiber.** The finite-map trace on the dualizing modules over \(k\) sends \(\ell\in\operatorname{Hom}_k(M,k)\) to its restriction along \(f^*:R\to M\). This follows by the adjunction \(\operatorname{Hom}_R(M,\operatorname{Hom}_k(R,k))=\operatorname{Hom}_k(M,k)\), with counit evaluation at 1. Trivialize the two dualizing modules by the perfect Frobenius pairings
\[
  (a,b)_R=[x^{23}]ab,\qquad (a,b)_M=[y^{23}]ab.
\]
These are perfect by their antidiagonal unit matrices. With a general source orientation \(v(y)\in M^\times\) and target orientation \(u(x)\in R^\times\), the transferred unit \(T(1)\) satisfies
\[
 u(x) T(1)=\sum_{j=0}^{m-1}
            \big([y^{23}]\,v(y)g(y)^j\big)x^{23-j}.
\]
Indeed pair with \(x^j\) for each \(0\le j<24\); the terms with \(j\ge m\) vanish on the source.

In the monomial orientations \(v=u=1\) the transferred unit is **zero** at every length. In characteristic two the commutative formal group law gives \([2](y)=F(y,y)\) with only even powers: the off-diagonal terms cancel in pairs. This also holds for all iterates and powers of \(g\), so their degree-23 coefficients vanish. On the other hand put \(h=23-D(m-1)\), an odd positive integer, and take \(v=1+y^h\). Then \(v(0)=1\) and \([y^{23}]v g^{m-1}\ne0\) by the unit leading coefficient of \(g^{m-1}\); if \(m=1\) use \(g^0=1\). Thus the oriented finite-map counit attains the minimal permitted order \(24-m\), even among choices agreeing with the monomial orientation at the reduced origin. The fixed-target unit \(u\) does not affect the order.

In particular the height and normalization on the reduced point alone do not pick the actual first permitted nonzero multiplier for the prismatic extraordinary trace. The displayed coefficient formula is the exact test if its first graded map is the finite dualizing-module counit in specified orientations. [GT37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bcc84d5b00e160ac4867dc9da0d136fc77a06eaf/research/grh-comparison/62-vertical-cartier-endpoints.md) supplies a good-base scalar arrow at the two endpoints. Identifying its extraordinary analogue with a particular \(u,v\) on this closed fiber and descending the normalized full map are further geometric requirements.
