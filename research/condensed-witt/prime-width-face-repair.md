# Prime-width mixed-characteristic face repair

**G2710. Supplied labelled evaluations only.** This is an independent maintainer extension of [@artuskg's draft #96](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/96) (proof at [91be333c](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/91be333c38030bc2f7f3a2462d15bc6a210a8d10/research/condensed-witt/sharp-face-composition-and-the-mixed-characteristic-repair.md), §3) using the [Laurent Newton frame](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/058025fe38f38c37165a676119874359bf05f836/research/condensed-witt/all-face-interpolation-and-universal-witt-depths.md) of draft #89, Theorem B. The generalization is not claimed in either draft. This note uses neither a native absolute-shtuka identification nor Lean.

Let \(m\) be an odd prime, \(R=\mathbb Z[q,q^{-1}]\), \(d=q-1\), and keep the labels \(0,\ldots,2m-1\) in order, writing each as \(x+m y\), \(0\le x<m,\ 0\le y<2\). On the named powers of \(q\), let \(P=B_2^{2m}(q)\) be the source pairwise face order, \(C=B_2^m(q)\otimes_R B_2^2(q^m)\) the target pairwise product, and \(H\) the intersection of the height-one localizations of \(P+C\) inside the split fraction-space. In the fixed target Newton frame one has the actual diagonal quotient
\[
 H/(P+C)=\bigoplus_{\substack{p\ \mathrm{prime},\ a\ge1\\p^a<m}} R/(p,d),
\]
with each summand in the named direction \((p^a-1,1)\). In particular there is no \(m\)-summand; there are no relations coupling the recorded directions.

## Proof in the named frame

Write \(b_i=\prod_{e=1}^i\Phi_e(q)\), with \(b_0=1\). The source column of index \(k\) has scalar \(b_k\). The target columns have scalars \(b_i\) for \(y\)-index zero and \(b_i(q^m-1)\) for \(y\)-index one. At any relevant height-one prime \(\Phi_e\), use \(P=A+\Phi_e E\) for the native monogenic order \(A\) and ambient \(E=R^{2m}\): on each source Newton axis the two sides have the same scalar valuation \(0\) or \(1\), since \(A\)'s exponent is \(\lfloor k/e\rfloor\). Also \(A\subset C\) by evaluating the same polynomial on the product nodes, or by the native composition in draft #96 §2. Hence at \(\Phi_e\) the sum clips the exponent of each target coefficient at one. At the other height-one primes the orders already coincide. The target frame is unimodular over \(R\), so unique factorization gives the coordinatewise clipped \(H\). As \(m\) is prime and \(i<m\), only \(d\) can occur twice in any target scalar, precisely in the directions \(1\le i<m,\ y\)-index one. Their clipped scalar is \(h_i=b_i\Phi_m(q)\). Thus \(H/C=(R/(d))^{m-1}\), with these named frame directions.

Define \(L_i=\operatorname{lcm}(1,\ldots,i)\) for \(i\ge1\). The evaluation of \(b_i/d\) at \(1\) is \(L_i\): \(\Phi_e(1)=p\) for \(e=p^a>1\), and equals one for all other \(e>1\), by factorizing \((q^n-1)/(q-1)\) and induction on \(n\). The normalized Newton columns at \(q=1\) are the Pascal columns \(\binom{x}{i}\). Before dividing by the \(H\)-scalar, remove the common \(d\) from source and target. The mixed target Newton coefficient at \(q=1\) takes the \(i\)-th forward difference of the block difference of the source values. In particular
\[
 \left.\Delta^i\left[\binom{x+m}{k}-\binom{x}{k}\right]\right|_{x=0}
 =\binom{m}{k-i}-\mathbf1_{k=i},
\]
with the binomial zero outside its range. Thus the image of \(P\) in \(H/C=\mathbb Z^{m-1}\) is the column lattice of
\[
 A_{ik}=
 \begin{cases}
 L_k\binom{m}{k-i}/(m L_i),& k>i,\\
 0,& k\le i,
 \end{cases}
 \quad 1\le i<m,\quad 0\le k<2m .
\]
This is an integer matrix: \(L_i\mid L_k\); for \(0<k-i<m\) the binomial absorbs \(m\), and for \(k-i=m\) the ratio \(L_k/L_i\) does. In row \(i=p^a-1\) with \(p^a<m\), every entry is divisible by \(p\); the increase in \(v_p(L_k)\) is at least one for \(k>i\), and \(m\) is a \(p\)-unit. These row conditions give an upper lattice \(D_0\) of index \(L_{m-1}\).

The submatrix of columns \(2,\ldots,m\) is upper triangular with diagonal \(L_{i+1}/L_i\), hence determinant \(L_m\). Replacing its last column by \(2m-1\) puts zero in every row except the last, where the entry is \(L_{2m-1}/(m L_{m-1})\); this second determinant is \(L_{2m-1}/m\). Their gcd is exactly \(L_{m-1}\): the latter multiple of \(L_{m-1}\) is prime to \(m\), and \(L_m=mL_{m-1}\). The column-lattice index divides both minors and is a multiple of \(L_{m-1}\) by containment in \(D_0\); it equals \(L_{m-1}\). Consequently the image is exactly \(D_0\), not merely a group of the claimed order. Pulling it back before reduction modulo \(d\) gives the displayed quotient and the absolute mixed-direction ideals
\[
 H_i=h_iR,\qquad (P+C)_i=h_i(d,d_i),\quad
 d_i=\begin{cases}p,&i+1=p^a<m,\\1,&\text{otherwise.}\end{cases}
\]
The remaining target directions are identical on the two sides.

## Actual DVR images and named checks

For \(q=u\in D^\times\) in a DVR \(D\) with uniformizer \(\pi\), specialize the actual inclusions in the ambient module. The target frame remains invertible. In mixed direction \(i\), the actual cap quotient at depth \(t\) has length
\[
 \min(t,\beta_i+\epsilon_i)-\min(t,\beta_i),\qquad
 \beta_i=v_\pi(h_i(u)),\quad
 \epsilon_i=\min\{v_\pi(u-1),v_\pi(d_i)\}.
\]
Infinite valuations are allowed, with \(\min(t,\infty)=t\). This follows by reducing the two actual nested ideals in \(D/\pi^t\); it does not identify this quotient with base change of the abstract universal quotient. If \(h_i(u)=0\), the row contributes zero: e.g. at \(u=1\) both ambient images reduce to the same constant line, although the abstract quotient retains torsion. For a finite nonzero \(\beta_i\), a supported digit first shows at \(t=\beta_i+1\).

For \(m=5\), the row defects are \((2,3,2,1)\). At \(u=3\) and \(p=2\), the two dyadic rows \(i=1,3\) have valuations \(1,3\), respectively. Thus the actual index is \(2\) at depths two and three and \(4\) at depth four and higher. Direct cap computation gives \((|P|,|C|,|P+C|,|H|)=(8,16,16,32)\) modulo \(4\) and \((512,16384,32768,131072)\) modulo \(16\). At \(u=4\), \(p=3\), depth two, it gives \((81,243,729,2187)\). The integer \(u=67\) realizes these last two local caps simultaneously because \(67\equiv3\bmod 16\) and \(67\equiv4\bmod9\), yielding index \(12\) on the same ten labels modulo \(144\).

The [exact checker](../../computations/support/prime-width-face-repair.js) compares the left-hand image built from fresh pairwise cluster conditions with the independently clipped Newton image at these named caps. Independent audits also checked the Pascal reduction and the actual DVR specialization, including vanishing scalars. This proves an obstruction to height-one clipping as a replacement for the supplied mixed face conditions in this prime-width family. It does not construct an intrinsic Witt map, identify any original marked lattice, or assert that the sum of orders is an algebra.
