# Two factors of five in the full AP26p least-real denominator

**Absolute Shtukas · Original marked lattices.** Proof and certificate by the Astra 6.2 Ultra cut-descent worker, independently verified by the real-polar worker.

On the original AP26p joint source of the two outer name tests, use the same complete sibling mark \(a'\) and the uniform CP105 spectator layout \((0,3,1,2)\) of the [full-input local comparison][full]. The denominator of its full least-real lift is divisible by \(25\). This improves the previously verified factor of \(5\) for this same mark and layout. It does not give the exact denominator or a claim about a different layout or source order.

## 1. The same source and a deeper covariance witness

Keep all original input dimensions, including at the six nondesignated shared sites. In the coordinate order \((u,w_2,w_3,x,y_{\rm loc})\), let \(P_{-1}=P\), \(P_0=Q\), \(P_1=P+Q\) be the actual [unit-entry local tables][unit]. With the two original rare labels equal, the full admitted source retains precisely the words
\[
  (r,r;i,i;j,j;s_1,\ldots,s_6),\qquad
  r+2i+2j+\sum_{b=1}^6 s_b=0,\qquad
  r,i,j,s_b\in\{-1,0,1\}.
\]
Thus the two designated pairs are equal within each pair only. The actual output \(a'\) is \(x\otimes w_2\) at the rare sites, \(y_{\rm loc}\) at all four designated sites, and \(w_2\) at the six other sites, carrying the original common high lines. Use the same literal integral witness with rare minus, designated zero and one free plus. No input is replaced by a \(C\)-preimage.

After the same common metric normalization as in [the full-input comparison][full], the Gram on each original orthogonal word block is \(H=G^{\otimes12}\), with \(G=(A\otimes A)_\pi\), \(A=\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\), and \(\pi=(0,3,1,2)\) acting by simultaneous row and column reindexing. Put \(B=9G^{-1}\), \(K_i=P_iBP_i^{t}\), and \(S=9^{12}\Phi H^{-1}\Phi^t\) for the actual synthesis \(\Phi:E\to M\). This uses the coordinate dual of \(\Phi\), not a new target inner product.

Put \(y=y_{\rm loc}\). Insert the same literal contrast \(\delta=y^*\otimes(y^*-x^*-2u^*)\) at each designated pair. This has value \(1\) on \(y\otimes y\); for the minus and plus pair images it vanishes by the first and second factors respectively. The resulting action of \(S\) has rare/free factor
\[
 T=\sum_{r=-1}^{1} K_r^{\otimes2}\otimes
 [t^{-r}]\big(t^{-1}K_{-1}+K_0+tK_1\big)^{\otimes6},
\]
with \(K_0^{\otimes2}\delta\) at each designated pair. Every excluded designation gives zero before summation; the rare/free coefficient contains every remaining legitimate word. There are \(2{,}397\) complete admitted words, \(393\) surviving the two designated contrasts.

The [standalone exact replay][replay] gives a covector \(z\) modulo \(625\) with
\[
  Tz=0\pmod{625},\qquad
  z(x\otimes w_2\otimes w_2^{\otimes6})=50\pmod{625}.
\]
The certificate is symmetric in the two rare slots and in the six free slots. Its \(3{,}150\) listed coefficients are indexed by the increasing rare pairs with repetition, followed by the increasing length-six free words with repetition, in the displayed five-letter coordinate order. The replay expands them before multiplication, then checks every one of the \(390{,}625\) literal rare/free coefficient axes by score convolution. All operations in the check are exact integer operations. Run Python 3 with NumPy on the [script][replay] and compare the [output][receipt]. Reinserting \(\delta\) at both designated pairs gives a complete ambient covector \(\ell\) with \(S\ell=0\pmod{625}\) and \(\ell(a')=50\pmod{625}\).

## 2. Saturation at this depth and the second factor

Work over \(R=\mathbb Z_{(5)}\), let \(I=\Phi(E_R)\), and set \(q=625\). The coframe \((w_2^*,w_3^*,y^*,x^*,y^*-x^*-2u^*)\) has determinant of absolute value \(2\). It takes the three actual arm images to coordinate hyperplanes over \(R\). Every admitted tensor word therefore has coordinate-submodule image in the same ambient coframe, and their sum \(I\) is a coordinate summand. In particular
\[
                        I\cap qM_R=qI.
\]
This is an ordinary same-source assertion at the required depth, independent of the ambient rank.

Choose an \(R\)-integral representative of \(\ell\). Since \(\det G=81\), the vector \(v=H^{-1}\Phi^t\ell\) is in \(E_R\), and \(\Phi v=9^{-12}S\ell\) belongs to \(qI\). Lift \(\Phi v/q\) to \(s\in E_R\). Then \(v-qs\) is an actual ordinary relation, not a fresh kernel vector after reduction.

Let \(m\) be the full least-real lift of \(a'\). For any integer \(D\) with \(Dm\in E_R\), orthogonality to that actual relation gives
\[
  0=\langle Dm,v-qs\rangle_H
   \equiv D\,\ell(a')\equiv 50D\pmod{625}.
\]
Hence \(25\mid D\). The lift \(m\) is rational by its rational normal equations, so its full denominator is divisible by \(25\). In particular multiplying by a single factor of \(5\) does not give a \(5\)-local lift. This argument does not bound the order from above.

[full]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9f552b78134adba23a3836ec9475919aa11a6e1c/research/foundations-rebuild/local-obstructions-to-full-least-real-lifts-on-the-ap26p-source.md#L7-L65
[unit]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9f552b78134adba23a3836ec9475919aa11a6e1c/research/foundations-rebuild/uniform-multi-cut-relation-loss.md#L60-L81
[replay]: ../../computations/support/ap26p-full-source-two-fives.py
[receipt]: ../../computations/support/ap26p-full-source-two-fives-output.txt
