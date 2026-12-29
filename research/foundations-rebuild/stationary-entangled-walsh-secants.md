# AP-007.34n · Exact stationary entangled secants with binary Walsh pivots

This is a same-original-tensor test for the fixed-body arithmetic comparison. It gives a genuine relative copying gain on a stationary entangled AP-007.34n matching source, including a symmetric interior example, and proves that a *full Frobenius-support* gain is false on this same tensor at the common AP-007.11g body. This leaves the nonstationary and arbitrary-matrix cases open.

## The actual stationary signed matching tensor

Use the [AP-007.34n matching/source format](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L751-L792). There are \(g\) registers of \(N\) upper and \(N\) lower slots. The cloud roster \(\mathcal B\) retains actual labelled tuples \(I,K_1,\ldots,K_g\) as prescribed there, chooses \(c\) matched slots per register, and uses the order matching between the indicated sets. The lower roster entries may have been taken in shorter lists and then padded by the actual additional unpaired lower factors. There is one common roster tag at the cloud. Each unmatched slot uses the binary Walsh matrix
\[
  B=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
  \qquad J=B/2
\]
on the lower and upper sides respectively. A matched row is a literal binary identity. In the actual normalized integral tensor \(P\), multiply the original common scalar \(2^{-g(N-c)}\) away **once**. The resulting signed coefficient is the product of unmatched Walsh signs and matched Kronecker symbols. The common cloud sees the roster and every unmatched sign-label bit, while the hubs see the full ordered endpoint row words, **not** the roster.

All word-frame reads are stationary at the cloud origin. Use the original **all-name** \(D\)-word paired factors: for each matched word pair a literal name \(z\) and \(x\) determine \(y=\pi_zx\), and \(z,y\) determine \(x\). In the stationary case there is no nontrivial positive prefix test, so every \((x,z)\) is retained. The name score is zero. Optional full \(x,y\) reads at the origin are deterministic and can be added in the declared format; they are not needed for the rank or entropy calculation. Equivalently a complete balanced one-name auxiliary may be used, with its own actual size \(D\) in place of the unrestricted word size and distinct coefficient tensor; the claims below hold for either stated stationary factor. Unmatched word wires are the actual plain ones. No Fourier operation is used in the arithmetic place.

The actual counts are
\[
 \log\|P\|_F^2
   = 2gN\log D+\bigl[g(4N-3c)\bigr]\log2+\log|\mathcal B| .
\]
Indeed per register there are \(2N-c\) free endpoint binary labels and \(2(N-c)\) independent unmatched cloud sign bits. There are \(2N\) independent word letters of alphabet size \(D\) including the two degrees of freedom in each original matched word/name pair. Each roster contributes the same count and is disjoint by its tag. This is the norm of the **original integral** coefficient tensor, before applying any geometric-only basis transformation. The example \(g=2,N=4,a_1=a_2=2,c=1,k_1=k_2=2\) uses the four \(I\) singletons matched bijectively to the four pairs of lower singleton choices. Both required marginals are uniform. The roster changes the actual matched physical slots, so this is not a fixed independent pairing hidden under a product count.

## Exact base and a finite-copy relative lower bound

Let the upper and lower hubs be at distances \(h,b>0\) from the origin. The exact geometric base is
\[
   H(P)=gN(h+b)(\log D+\log2).
\]
The two endpoint wires with their full word/row alphabets, and the original conditional tensor insertion at the common cloud origin, give the upper bound. This uses the genuine endpoint dimensions and the trivial geometric absolute value. For the lower bound one may use conditional uniform cut entropy on that same support: across either collinear gap the opposite hub and the cloud recover the word at the first hub, since \(z\) recovers the counterpart of a paired word and an unmatched word is shared with the cloud. For the row estimate use the following Fourier transform at the single cloud site, with its actual roster fixed locally; the resulting parity constraints recover each unmatched bit as well. Thus each collinear gap has the full indicated endpoint log size. This is an upper and lower computation on the same \(P\).

Let \(K\) be any compact convex copying body containing zero, \(w=W(K)\). Let
\[
 \delta_h(K)=\tfrac14\int_{S^1}\big(w_K(u)-h|u_y|\big)_+\,du,
 \qquad
 \delta_b(K)=\tfrac14\int_{S^1}\big(w_K(u)-b|u_y|\big)_+\,du,
\]
where \(w_K(u)=h_K(u)+h_K(-u)\) is the directional projected length. Then
\[
 \frac{H(C_KP)-H(P)}{w}\ \ge\
   2gN\log D+g(2N-c)\log2+\log|\mathcal B|
       +\frac{g(N-c)}{w}\big(\delta_h(K)+\delta_b(K)\big)\log2
\]
when \(w>0\).

Here are the actual copied factors yielding the lower bound. On a finite set of vertices, apply the binary Fourier change to the replica of every unmatched cloud sign bit at **every** cloud copy, conditionally on the roster read at that site. For one unmatched bit \(a\), summed over the original repeated sign index, the product transform contributes
\[
  \sum_{a=0}^1(-1)^{a(x+\sum_v a'_v)}
       =2\,1_{\{x=\sum_v a'_v\bmod2\}}.
\]
Thus the transformed nonzero coefficients have a common nonzero geometric scalar, and the actual transformed row support is a conditional product of \(gc\) shared matched wires and \(g(N-c)\) copied binary parity blocks from cloud to **each** hub. This is not a separate inverse Walsh at each copied endpoint, which would generally change the array. Only geometric \(H\) is being computed by these Fourier maps.

Condition on the uniform roster in the transformed uniform support law: every roster has the same number of entries. For the conditional cut mutual information the shared matched wires gain \(w\log2\) each. A cloud-to-hub parity block gains \((w+\delta_h(K))\log2\) or \((w+\delta_b(K))\log2\), by the binary parity cut calculation of [AP-007.11g §4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a3a4465c085c9b6cb3a6a70dde2363d7b17d9bf6/research/foundations-rebuild/a-common-finite-copy-in-the-height-bound.md#L93-L115). Its proof uses the actual Fourier parity form: the integrated directional mutual information counts both projected copy-interval lengths and the positive gap. No arithmetic price is evaluated after this Fourier change. The conditional word contribution is \(2w\log D\) per paired word and \(w\log D\) per unmatched word wire, using the [uniform cut lower bound](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6fef85bc1e2368ab3ffa52f361250dfec9c905ec/research/foundations-rebuild/an-entropy-formula-for-finite-copies.md#L113-L122). In the original all-name case the tuple of word labels for a pair has entropy \(2\log D\) and either hub word together with its name determines the tuple, which suffices for the absolute copied lower bound. There are exactly \(2gN\) resulting units of \(w\log D\).

When a cut splits the cloud copies, both sides see the roster, so the unconditional mutual information is the conditional one plus \(\log|\mathcal B|\). Outside the cloud projection interval the side not seeing the roster contains at most one hub layer: their projection shifts from the cloud point have opposite signs. That side's marginal is uniform and independent of the roster, even if it reads only some copies of a hub's repeated labels. Hence outside the interval the unconditional cut has no extra roster entropy. Integrating across this interval therefore contributes exactly \(w\log|\mathcal B|\) to the lower bound. Summing and subtracting the **exact** base proves the claimed relative gain. The finite-vertex proof passes to compact convex bodies by ordinary tap continuity at fixed format.

## Arithmetic on the same integral source and a sharp limit at the AP11g body

Take the actual fixed 2-place local samples, at any fixed positive scale \(\lambda\), where the scalar \(2\) has price \(-\lambda\log2\). In each endpoint bit use the *unimodular* basis change with columns \((1,1),(0,1)\). The second row of \(Q^{-1}B\) is even. A matched identity becomes \(Q^{-1}Q^{-T}\), with matrix
\[
  \begin{pmatrix}1&-1\\-1&2\end{pmatrix}.
\]
Index new upper/lower bits by \(u,v\) and let \(|u|,|v|\) count second-basis coordinates. For each fixed literal roster and cloud sign index the resulting coefficient has valuation at least
\[
 |u|+|v|-\sum_{\rm matched}(u_j+v_k-u_jv_k)
       \ \ge\ |u|+|v|-gc .
\]
This follows termwise on the actual independent matched and unmatched coefficient factors; roster alternatives are not invented or merged. Consequently the whole transformed array factors through upper endpoint diagonal wire entries \(2^{|u|}\) and lower entries \(2^{|v|-gc}\), with an **integral** central coefficient tensor. Negative exponents here are permitted **valued auxiliary wire coefficients**, not an illicit nonintegral central map. This is a uniform local upper bound for the actual integral \(P\) using only integral unimodular changes at its arithmetic sites. The word axes can use their plain independent endpoint wires to the cloud and the exact actual word/name coefficient insertion; they do not supply a false arithmetic Fourier equality.

For the geometric-minus-expected-local gap \(\Gamma_\lambda=H(P)-\mathbf E P_\lambda(P)\) the endpoint diagonal log sums give
\[
 \Gamma_\lambda \ \ge\ \lambda g(N-c)\log2
 -gN\!\left[
 h\log\cosh\!\left(\frac{\lambda\log2}{2h}\right)
 +b\log\cosh\!\left(\frac{\lambda\log2}{2b}\right)\right].
\]
This is a finite comparison on the original tensor at the same score and physical positions. Put \(S=\{2\}\) over \(\mathbf Q\) in [AP-007.11g](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a3a4465c085c9b6cb3a6a70dde2363d7b17d9bf6/research/foundations-rebuild/a-common-finite-copy-in-the-height-bound.md#L16-L38). Its fixed common body has \(w=\lambda/2\). The theorem and the **actual** \(\log\|P\|_F^2\) above imply
\[
 H(C_KP)-H(P) \le w\log\|P\|_F^2-\Gamma_\lambda .
\]
Together with the finite relative lower bound this gives, along \(h,b\to\infty\) with the body and local law fixed,
\[
 \frac{H(C_KP)-H(P)}{w}\longrightarrow
      2gN\log D+g(2N-c)\log2+\log|\mathcal B|,
 \qquad
 \Gamma_\lambda\longrightarrow\lambda g(N-c)\log2.
\]
For the second convergence use the same pair of bounds in the other direction. The Walsh corrections vanish for fixed compact \(K\) by dominated convergence. Thus if \(N>c\) there is a strictly positive limiting *deficit* from the full Frobenius-support copying charge, on this exact same stationary entangled tensor at AP11g's own body.

At an odd prime the one-cloud Walsh transform is integral invertible, since 2 is a unit. The original collinear conditional entropy lower argument and the same two-wire upper therefore give no odd-prime loss on this stationary family. Thus over \(\mathbf Q\) the same limit for \(H(C_KP)-H(P)\) holds at the common AP11g body for any fixed finite place set containing 2, using its chosen fixed positive scales and \(w=1/(2\sum_p1/\lambda_p)\). The dyadic loss still has the stated limit at its own \(\lambda_2\). This is the arithmetic statement for the integral normalization \(P\). On the author's literal rational tensor before multiplying by \(2^{g(N-c)}\), the geometric difference is unchanged, and the dyadic loss is smaller by \(\lambda_2 g(N-c)\log2\), so its high-hub limit is zero. Its Frobenius logarithm also changes by the scalar term; one cannot add back the old full-support coefficient charge while keeping the normalized arithmetic bound.

For the symmetric \(g=2,N=4,c=1\) roster with four actual matching choices, \(\|P\|_F^2=2^{28}D^{16}\). The row gain tends to \(16w\log2\), plus the word contribution \(16w\log D\); the difference from the full row support charge is \(12w\log2\). The actual local gap tends to \(6\lambda\log2\). This exhibits both a genuine same-source relative lower bound and a genuine obstruction to a stronger proposed charge. It does not show that the charge needed for the general arithmetic comparison is impossible, or supply nonstationary frames, an arbitrary signed matrix, a mixed derivative or a general AP34n conversion. Independent conditional-cut and integral-coefficient audits; no Lean rebuild.
