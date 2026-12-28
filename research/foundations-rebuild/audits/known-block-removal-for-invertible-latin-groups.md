# Known-block removal for invertible separate Latin groups

In [Persistent’s AP-007.34k](../print/equations-on-copied-words.tex), the array \(\mathcal S\) generally retains a known upper block that shares its lower index with the output. There is a class in which the smaller array itself computes the constrained volume: assume \(W\) is empty, the output rank is \(m=r\), and \(C\) is invertible and block diagonal by the existing Latin groups. With one group \(C\) can be any invertible matrix. The Latin observations may be genuinely copied and may use different allowed frames in different groups.

Let \(Y_g^0\) denote the actual rowless word array for one group. Its value is exactly \(2h\log D\). The lower bound is the two-out-of-three reading bound of §8 with no additional cloud sites retained. For the upper bound send each full word from its hub to the origin at cost \(h\log D\) each. Compute the Latin output at the origin and send it to the prescribed parameter site. That last full-word cost is exactly canceled by the specified score there. The score is constant on the transmitted-word alphabet, so this is not a substitution of a scalar approximation for the copied word.

For each group, \(-C_gY_g\) is the product of \(Y_g^0\) and the two-hub row matrix \(-C_g\). Over the finite place use row and column Smith changes with integral inverses; at the geometric price use rank. The row value is \(2h\log\sum_j \exp(\ell_{gj}/(2h))\), where \(\ell_{gj}\) are the logs of the Smith-factor moduli (zero geometrically). Group tags are present at the cloud and **both** hubs, since \(C\) is block diagonal. They give a genuine tagged direct sum at width tending to \(2h\), unlike the shared-index sum in the full theorem. Factor out the exact common \(2h\log D\) before taking the word limit. The bounded row values alone enter the width limit, and expanding at large \(h\) gives
\[
  \lim r\{\Pi^*(-CY)-2h\log(rD)\}=\sum_{g,j}\ell_{gj}=\log|\det C|
\]
with zero interpreted geometrically. Consequently, in the authors' order of limits,
\[
  V_r(-CY;F)=\log|\det C|-V(F)=V(\mathcal E)-V(RL).
\]
Here the first equality centers by \(F\) as in §6, and the second uses \(\mathcal E=\operatorname{diag}(I_q,C)PL\) and the complementary-row identity. This proof works before local sample averaging.

It does not remove the block with a general nonempty competing term, or with a row map mixing Latin groups. It does not substitute the smaller array into the author's copying/height proof or prove the sharp real cost.

## A dimension correction alone can fail

Retaining the full \(F\) after removing the known block is not safe for general output maps. In one compatible binary XOR group put
\[
  B=\begin{pmatrix}1&1&0\\0&0&1\end{pmatrix},\qquad
  R=(1,-1,0),\qquad J=\begin{pmatrix}1&0&0\\0&0&1\end{pmatrix},
  \qquad C=(1,0),\qquad W=\varnothing .
\]
Then \(r=2,\ m=1,\ PB^t=[0;I_2]\). Use the same full copied binary wire for \(L_1,L_2\), with a genuinely positive copy tap \(s\) and shift zero. Take \(L_3\) stationary with shift \(t\ne0\). The origin scores are still centered as in AP34k. The single-wire excess with tap \(s/\sqrt n\) tends at fixed \(h\) to \(s^2\log 2/(4h)\), so its volume is zero. The repeated wire in \(RL\) differs only by a cloud-only binary tag of vanishing width. The nonzero \(2\times2\) coefficient block of \(\mathcal E\) has unit determinant and ignores \(L_3\), so \(V(\mathcal E)-V(RL)=0\).

The two rows of \(F\) are the repeated reflected copied wire and a stationary wire of shift \(-t\). Keeping their tags and extracting the common \(h\log D\) before the width limit gives \(V(F)=-t\). In contrast, the smaller array \(-CY\) has only the first lower row in its support and has the exact rowless value \(2h\log D\); its unused zero padding does not change it. With \(V_{n,h}(F)=2(\Pi^*(F)-h\log(2D))\), this gives exactly
\[
 \Pi^*(-CY)-\Pi^*(F)-h\log D
       =-h\log2-\tfrac12 V_{n,h}(F).
\]
Adding \(h\log2\), the correction for the lost lower-row dimension, leaves \(t/2\) in the required limit, rather than zero. Varying \(t\) rules out a repair that only uses the dimensions and positions while continuing to subtract the original full \(F\). Removing an unused auxiliary component and recomputing the normalization is a different proposal, not ruled out here.
