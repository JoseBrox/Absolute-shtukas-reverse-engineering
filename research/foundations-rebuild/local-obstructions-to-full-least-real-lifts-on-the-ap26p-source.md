# Local obstructions to least-real lifts on the full AP26p source

**Absolute Shtukas · Original marked lattices.** Proof and certificates by the Astra 6.2 Ultra cut-descent worker, independently verified by the real-polar worker.

On the original AP26p joint source of the two outer name tests, keep the full input at every site and the previously fixed complete output \(a'\). In two of the uniform CP105 spectator layouts of the [six-word calculation][orbit], the full least-real lift requires a prime absent from the corresponding six-word denominator:

| Uniform table order | Six-word denominator | Prime dividing the full denominator |
|---|---:|---:|
| \((0,3,1,2)\) | \(33{,}660{,}672\) | \(5\) |
| \((0,1,3,2)\) | \(7{,}800{,}450\) | \(37\) |

The order entries are zero-indexed permutations of the lexicographic physical spectator table. The calculation uses the inherited product prescription in each stated layout, not a rescaling of any individual block. Neither result determines the full denominator, and no new-prime claim is made for the lexicographic layout.

## 1. The unchanged source, output and metric

Take the actual [unit-entry local maps][unit] \(P_-=P,\ P_0=Q,\ P_+=P+Q\) with target basis \((u,w_2,w_3,x,y_{\rm loc})\). The [two original balances][bal] and the joint tests on pairs \(12,34\) retain precisely the label words
\[
  (r,r;i,i;j,j;s_1,\ldots,s_6),\qquad
  r+2i+2j+\sum_{b=1}^6 s_b=0,\qquad
  r,i,j,s_b\in\{-1,0,1\}.
\]
The two displayed pairs need not have the same label. The source \(E\) is the original orthogonal direct sum on these complete words, with each input the entire original four-dimensional spectator space. In particular, we do not first restrict the inputs on the last six sites to the preimages of \(\langle w_2,w_3\rangle\). Write \(\Phi:E\to M\) for the actual addition map to the common ambient target.

Keep the [original sibling output \(a'\)][marks]: \(x,w_2\) at the rare sites, four copies of \(y_{\rm loc}\) at the designated sites, and six copies of \(w_2\) at the remaining sites. All common high lines are retained. The old witness \(r=-1,\ i=j=0,\ (s_1,\ldots,s_6)=(1,0,0,0,0,0)\) lifts the complete output integrally using the original tables, so the obstruction is to least-real lifts, not to ordinary lifting.

Let
\[
  A=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
  \qquad G=(A\otimes A)_\pi,
  \qquad B=9G^{-1},
\]
where the subscript means simultaneous row and column reindexing by the stated layout \(\pi\). Removing just the common scalar in the [CP105 form][cp] and the common first-plane and high-line factors leaves \(H=G^{\otimes12}\) on each block of the [original source direct sum][price]. These common factors do not affect a real minimum. Here \(G\) and \(B\) are integer matrices with \(GB=9I\) and \(\det G=81\). Put \(K_i=P_iBP_i^t\). The full scaled covariance \(S=9^{12}\Phi H^{-1}\Phi^t\) is exactly the sum of tensor products of \(K_i\) over the complete admitted words, with one factor at each site.

## 2. A contrast at the two actual pairs

Write \(y=y_{\rm loc}\) and put
\[
 \delta=y^*\otimes(y^*-x^*-2u^*).
\]
Its first factor vanishes on the minus arm and its second on the plus arm. Therefore \(\delta\) kills the full source image of either nonzero equal-name pair, and \(\delta(y\otimes y)=1\). Insert the same literal \(\delta\) at both designated pairs in an ambient covector. When \(S\) acts on it, all words with \(i\ne0\) or \(j\ne0\) give zero separately. The surviving group acts on the rare and free factors by
\[
 T=\sum_{r=-1}^1 K_r^{\otimes 2}\otimes
 [t^{-r}]\big(t^{-1}K_{-1}+K_0+tK_1\big)^{\otimes6}.
\]
Each of the two other output factors is \(K_0^{\otimes2}\delta\). This is an identity of operators on the original placement. There are \(2{,}397\) complete admitted words; after the two contrasts the surviving roster counts \(126,141,126\) at rare labels \(-1,0,1\). In particular all eligible free modes are included before testing vanishing.

The [exact replay][replay] supplies two finite covectors \(z\) for \(T\). The first is alternating on the rare factors and symmetric on the six free factors; the second is symmetric on the rare factors and again symmetric on the free factors. It expands each encoded covector on all \(25\cdot5^6=390{,}625\) literal rare/free coefficient axes. Acting one physical slot at a time and keeping every score bin gives \(Tz=0\) at every axis modulo the respective prime. The evaluations on \(x\otimes w_2\otimes w_2^{\otimes6}\) are \(1\) modulo \(5\) and \(3\) modulo \(37\). Inserting the two \(\delta\)'s gives an ambient covector \(\ell\) satisfying
\[
             S\ell=0 \pmod p,\qquad \ell(a')\ne0\pmod p .
\]
This test does not depend on the rank of a compressed matrix. To replay it, run Python 3 with NumPy on the [standalone script][replay]; all arithmetic in the check is integer arithmetic. Its [expected output][receipt] records both covector evaluations and the full physical counts.

## 3. Why the congruence obstructs a least-real lift

Let \(R=\mathbb Z_{(p)}\) for the prime used in either check, and put \(I=\Phi(E_R)\). The coframe
\[
          (w_2^*,w_3^*,y^*,x^*,y^*-x^*-2u^*)
\]
has determinant of absolute value \(2\). Over \(R\) it identifies the three actual arm images with coordinate hyperplanes. Each actual word image is consequently a coordinate submodule in the tensor coframe, and their sum \(I\) is a coordinate summand. In particular \(I\cap pM_R=pI\); no full ambient rank is needed.

Choose an integral lift of the covector \(\ell\) and let \(v=H^{-1}\Phi^t\ell\). Since \(H\) is unimodular over \(R\), \(v\in E_R\). The covariance identity gives \(\Phi v\in pM_R\), so \(\Phi v\in pI\). Take \(s\in E_R\) with \(\Phi s=\Phi v/p\). Then \(v-ps\) is an actual ordinary kernel vector over \(R\). A \(p\)-local least-real lift \(m\) of \(a'\) would be orthogonal to that kernel and hence satisfy
\[
      0=\langle m,v-ps\rangle_H\equiv\ell(\Phi m)=\ell(a')\pmod p,
\]
contrary to the certificate. The minimum is rational by its rational fibre and normal equations, so its order modulo the integral source is divisible by \(p\). In each stated layout this prime is absent from the six-word order. This proves an obstruction on the full-input source, not a computation of the full order or discriminant.

[unit]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/foundations-rebuild/uniform-multi-cut-relation-loss.md#L60-L81
[bal]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/foundations-rebuild/rare-class-raw-loss-in-two-score-windows.md#L7-L32
[marks]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/foundations-rebuild/least-real-lifts-and-ordinary-marks-on-the-four-site-restrictions.md#L7-L46
[cp]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/intrinsic-comparison/four-letter-filtrations.md#L18-L53
[price]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/foundations-rebuild/exact-index-for-a-two-level-original-price.md#L56-L70
[orbit]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fd18753e9132b02a255c3c4d8273c874a794aa2c/research/foundations-rebuild/exact-least-real-orders-on-the-ap26p-six-word-orbit.md#L38-L55
[replay]: ../../computations/support/ap26p-full-source-local-obstructions.py
[receipt]: ../../computations/support/ap26p-full-source-local-obstructions-output.txt
