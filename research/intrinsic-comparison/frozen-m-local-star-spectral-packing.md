# Sharp four-site spectral packing of local star source counterparts

The [local exact-M star source block](frozen-m-local-star-source-blocks.md) improves substantially if the ordinary score on its three counterpart words is allowed to use **all four site payloads**, while the final site Gram remains the same. With the same \(s=.01885\) numerical 207 atlas and the same conditional-centering support \(c=.004\) on each counterpart word, a single true rich block of mass \(m=.000558\) has genuine primitive source counterparts in **all three** local star comparisons. This is roughly 4.85 times the earlier hub-only witness. There is also a sharp local spectral packing inequality explaining the bound. There are still no closed global parity comparisons, no additional target repairs, and no implication of a general three-parity atlas.

## Fixed local model and sharp necessary budget

Write \(b\) for the exact constant rich amplitude and \(h\) for the exact optimal ordinary variance at the stated retiming. Keep the final ordinary site-score Gram \(hI_4\), the three opposite-middle words \(y_1,y_2,y_3\) and their equal positive counterpart masses \(m\), and conditional mean zero of the vector of ordinary site scores in each of those words. In each such word at most mass \(c\) outside the intended positive block is used to achieve that centering. Each true rich source grade retained by the local correspondence is \(+2b\). The source uses its original four singleton labels, so taking their mean on its counterpart shows that the two relevant ordinary components must sum to \(2b\). Let \(u_j=e_0+e_j\in\mathbb R^4\), and let \(v_j\) be the mean ordinary score vector on its positive block. Thus \(u_j^\top v_j=2b\). This allows nonconstant score vectors on each block; the same constraint follows by averaging.

Conditional centering forces the mean vector of the separate compensation to be \(-mv_j/c'\), with \(c'\le c\). Jensen's inequality for every linear functional gives the Loewner lower bound \((m+m^2/c)v_jv_j^\top\) from that word. If \(U,V\) have columns \(u_j,v_j\), this means
\[
  hI_4\succeq(m+m^2/c)VV^\top,\qquad
  6b=\operatorname{tr}(U^\top V)\le 4\|V\|_{\rm op}.
\]
For the last inequality, \(U^\top U=I+J\) where \(J\) is the three-by-three all-ones matrix. Its polar decomposition is \(U=F W\) with \(F=U(I-J/6)\) having orthonormal columns and \(W=I+J/3\) positive with \(\operatorname{tr}W=4\). Diagonalize \(W\) in \(\operatorname{tr}(W F^\top V)\) and bound each unit diagonal coefficient by \(\|V\|_{\rm op}\). Hence every such local packing requires
\[
                    \frac94 b^2(m+m^2/c)\ \le\ h.                \tag{1}
\]
The bound does not suppose the mean vector lives only on the tested edge, and it allows arbitrary additional ordinary scores off the three words (which can only add PSD variance). It is not a bound for unrestricted payload covariance matrices or for compensation allowed across words without conditional centering.

## The extremizer and finite calibration

Take \(V=(3b/2)F\). Its \(j\)-th column has value \(3b/4\) at the hub, \(5b/4\) at leaf \(j\), and \(-b/4\) at each other leaf. Thus \(u_j^\top v_j=2b\), and the three columns are orthogonal with norms \(3b/2\). Use uniform score vectors \(v_j\) on the counterpart subblocks and \(-mv_j/c\) on their reserved centering blocks, attaining the PSD bound. If (1) holds, let \(\rho=h-(m+m^2/c)9b^2/4\). The remaining ordinary Gram is
\[
       \rho FF^\top+h kk^\top,\qquad k=(1,-1,-1,-1)^\top/2 .
\]
Implement it by four separate opposite-sign pairs on zero-incidence ordinary rows, one along each of the three columns of \(F\) and one along \(k\), amplitudes rescaled to their required variances. They can have arbitrarily small positive rational paired row masses because their real score sizes are not bounded by the fixed stencil. They preserve literal-word centering and all incidence/bit orthogonalities; their support is off packets and the scalar signs remain independent. Therefore (1) is also sufficient at admissible rational local masses with spare literal cells, including the exact example below.

Use \(m=279/500000=.000558\), \(c=1/250\), paired residual row mass \(1/100000\), and base rank \(12000000\). The exact interval
\[
              \tfrac94 b^2(m+m^2/c)
                \in(.00005731901,.00005732035)
\]
lies strictly below \(h\in(.00005733845,.00005737318)\). The total nonzero ordinary support is at most \(.013754<1/64\); the true source block fits inside one literal rich minority cell of rank mass \(t/3\). The checker assigns all physical ranks after reserving the ordinary cells, proves the full \(I_{12}/4\) incidence ledger, and checks strict gaps. The original exact 207 numerical covariances therefore remain valid despite the new pointwise sharing: cross-site ordinary covariances are canceled exactly by the positive semidefinite completion, not assumed zero pointwise.

For edge \(0j\), \(y_j\) supplies exactly the true singleton mixed source grade for each of the four labels, and its spectator literal coordinates agree. Sibling words \(y_\ell\), \(\ell\ne j\), are literal \(++\) for \(0j\); their ordinary contribution on that edge is \(b/2\), and their resulting raw singleton grade is still higher than the true source by \(2p+8q-3b/2>0\). The same old pure-\(++\) packet targets absorb the actual shears as in the earlier local construction. Hence the three local Walsh graph flags still share the primitive basis \(x+y_1+y_2+y_3,y_1,y_2,y_3\) and the true correspondences survive actual singleton flag transport. This does not impose unverified comparisons on the rest of the physical middle cells.

Run `python scattering-check/check_frozen_m_star_source_spectral_packing.py` for the sharp polar factorization, exact residual Gram, certified numerical admissibility, literal ranks and simultaneous primitive pivots.
