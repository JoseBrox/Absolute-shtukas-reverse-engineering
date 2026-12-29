# CP397: the old tensor can read a Gaussian limit, but its copy metric is not orthogonal

**G2870.** On the exact two-sign slice already used in G2860, the original CP397 tensor receiver recovers every ordered factor at the original tested depth. A derived real aggregate has a genuine Gaussian limit. The fully normalized aggregate does not factor through the unchanged same-depth arithmetic image, and the original physical copies have a nonzero common mixed Gram term. A sharp orthogonal correction exists on old held kernel axes if their use is allowed. These statements separate a real scalar law, the raw receiver, and one sufficient source-copy metric test. They do not identify the concrete source law or construct a general marked source map.

## 1. The original tensor cap and its ordered factors

Use the [literal G2860 sign slice](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad8f25ade32a7327fd71d452c36ff2bc4d2e9a5f/research/intrinsic-comparison/gaussian-rank-tail-calibration.md#addendum-a-literal-cp397-sign-cannot-be-this-normalized-coin). Write \(M=4\cdot 7^4 11^4 19^4 23^4\), \(a=M-1\), \(A=aU\), \(B=MV\), \(z_s=A+sB\) for \(s=\pm1\). These are both original held vectors; the two Walsh records coincide at \((a,sM)\). Let \(R\) be the semilocal rationals integral at the five tested primes. On the old held module \(L_R\), let \(\pi=(\kappa,c)\) be the original receiver and \(\xi=\kappa/a\); \(a\) is a unit at all those primes. The [tracked old tensor receiver](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad8f25ade32a7327fd71d452c36ff2bc4d2e9a5f/research/intrinsic-comparison/cp397-pure-tensor-support-and-poles.md#L5-L21) is \(\pi^{\otimes n}\) on the actual raw tensor module, not a supplied collection of scalar residues.

Take the original product sample and tensor \(Z_{\mathbf s}=\bigotimes_{i=1}^{n}z_{s_i}\). The contractions \(T_i=\xi^{\otimes(i-1)}\otimes\operatorname{id}\otimes\xi^{\otimes(n-i)}\) give each actual factor \(z_{s_i}\) on this slice. On \(\pi^{\otimes n}\), the existing empty and singleton entries are \(a^n\) and \(a^{n-1}Ms_i\); unit division recovers the complete ordered factor \((a,Ms_i)\) at the same prime-depth. No entry of the original tensor or cap is replaced. More generally the joint image of \((T_i)\) on \(L_R^{\otimes n}\) is the tuples \((v_i)\) with common \(\xi(v_i)=t\). Necessity follows by final contraction; sufficiency follows from the lift
\[
 t A^{\otimes n}+\sum_i A^{\otimes(i-1)}\otimes(v_i-tA)\otimes A^{\otimes(n-i)}.
\]
The same proof works in every tested prime quotient. This is not joint surjectivity onto arbitrary independently prescribed factors.

## 2. A real Gaussian limit and the exact arithmetic price of its unit

Take \(n=k^2\) with \(k=1+jM\), \(j\ge0\), so \(k\) is a tested-prime unit. The native derived read
\[
 F=\frac1k\sum_i c\circ T_i,\qquad
 F(Z_{\mathbf s})=\frac M k\sum_i s_i
\]
is integral at the tested primes and is a linear functional of the original tensor receiver. For an actual metric implementation one may use the [old ambient \(\kappa,c\) anchors](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad8f25ade32a7327fd71d452c36ff2bc4d2e9a5f/research/intrinsic-comparison/cp397-integral-riesz-anchors.md#L82-L93), with \(\kappa\)-anchor divided by \(a\) for the other slots and a common factor \(1/k\). No new axes are needed for this read. It is an added read, not a replacement for the tensor or for the ordered factors.

After real normalization \(Y_k=(\sqrt{\log2}/M)F\), independence of the *literal original signs on the product sample* gives characteristic function \(\cos(t\sqrt{\log2}/k)^{k^2}\). Thus \(Y_k\) converges in law to a centered real normal of variance \(\log2\), with exact second and fourth moments \(\log2\) and \((\log2)^2(3-2/k^2)\). The bounded fourth moments also give convergence of the quadratic clipping test at any fixed real radius. This is a law of the derived scalar, not a claim about the concrete rank-mean source coin.

At a tested prime \(p\), write \(e=v_p(2)\), \(b=v_p(M)\). The raw cap is constant on sign words through depth \(b+e\) and injective on the \(2^n\) words above it, by its actual singleton entries and the expression \(a^{n-|J|}M^{|J|}\prod_{i\in J}s_i\) for any tensor entry indexed by \(J\). The unnormalized sum \(F\) has \(\min(n+1,p^{\max(h-b-e,0)})\) distinct residues at depth \(h\) and already loses factor order over the integers. The read \(F/M\), without the real factor \(\sqrt{\log2}\), has exactly \(b\) as its sharp uniform depth loss: division by \(M\) reads it at depth \(h\) from depth \(h+b\); a single sign flip is visible at normalized depth \(e+1\) and not in the raw cap through \(e+b\). Thus the loss is two digits at \(2\) and four at the four tested odd primes, not an unavoidable extra \(b\) digits at *every* finite binary target. Once a word is decoded, its normalized rational sum is known at any precision.

## 3. Why the unaltered copies are not orthogonal

The [literal physical Gram](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad8f25ade32a7327fd71d452c36ff2bc4d2e9a5f/research/intrinsic-comparison/cp397-inherited-signed-section-cost.md#L36-L65) has \(\|U\|^2=19898\), \(\|V\|^2=5123047750\), \(\langle U,V\rangle=-960\). It is not the least-target quotient Gram. Set \(g=\|A\|^2\), \(h=\|B\|^2\), \(j_0=\langle A,B\rangle\), \(D=g^{n-1}h\), \(E=g^{n-2}j_0^2\) for \(n\ge2\). The degree-one word coefficients \(W_i=A^{\otimes(i-1)}\otimes B\otimes A^{\otimes(n-i)}\) have exactly
\[
 \operatorname{Gram}(W)=(D-E)I+E\mathbf1\mathbf1^t .
\]
In particular \(\|\sum_i W_i/\sqrt{nD}\|^2=1+(n-1)E/D\) with \(E/D>0\) independent of \(M,n\). No common rescaling makes the old copies orthogonal. Rescaling the sum alone to get squared placement norm one instead divides the variance of the corresponding \(\sqrt n\)-normalized statistical read by \(1+(n-1)E/D\).

On the source side, [the disjoint named copy theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Rotation.lean#L89-L122) gives orthogonality of opposite source copies, and the [copy construction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Copies.lean#L240-L305) puts them on disjoint named sites. This obstructs one **joint** embedding that identifies the old \(W_i\) with such source copies and preserves their norms and pairwise distances. It does not force literal old CP397 copies to be the named source copies, nor does it rule out overlapping source profiles or a different matching of marks.

## 4. Sharp repair on one existing spare axis per factor

Use the single existing raw unit \(e_0=e_{0213/2/0}\). This is an actual [nonadjacent free port](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1bf74de03779bd0b87f730ad9c8c99dd0091d6c0/computations/support/cp397-orthogonal-seven-local-split.js#L4-L24), outside the supports of \(U,V\) and the [named held rows](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1bf74de03779bd0b87f730ad9c8c99dd0091d6c0/computations/support/cp397-common-holds-for-complementary-observers.js#L61-L91); it is killed by \(\pi\). For each \(i<j\), let \(Z_{ij}\) be the tensor with \(e_0\) in both positions \(i,j\), \(A\) in the other positions, and whole coefficient \(j_0=\langle A,B\rangle=-960aM\). Distinct edges are orthogonal; each has square \(E\) and is orthogonal to every \(W_i\). Put
\[
  D_i=\sum_{j>i}Z_{ij}-\sum_{j<i}Z_{ji},
  \qquad \widehat W_i=W_i+D_i .
\]
The complete-graph incidence Gram is \(E(nI-\mathbf1\mathbf1^t)\), by direct cancellation on the unique shared edge. Hence the \(\widehat W_i\) are orthogonal with common squared norm \(D+(n-1)E\).

The repair is globally integer, and neither its construction nor its sharp bound requires \(n\) to be square. Every full original contraction \(T_i\) annihilates each added edge: at least one of its two spare legs is contracted with \(\xi\), which kills \(e_0\). Thus the original factor **contractions**, as well as every \(\pi^{\otimes n}\) read, are unchanged at all depths. The coefficient \(j_0\) is divisible by \(M\), so all raw coordinates before projection also agree through moduli dividing \(M\); deeper raw equality is not claimed. The correction mixes tensor positions, so no independent old-sign action on the added axes or new pure-product factorization is asserted.

Orthogonal projection deleting the spare coordinate in each factor fixes \(W_i\) and kills every edge. Under this fixed projection, any alternative orthogonal lift of common square \(t_0\) must have added Gram \(t_0 I-\operatorname{Gram}(W)\), positive semidefinite only if \(t_0\ge D+(n-1)E\). The repair attains this sharp lower bound. It is not norm-preserving and does not resolve a source comparison that requires the old placement norm with projection fixed. Nor does it rule out lawful lifts with a different old projection.

The [exact replay](../../computations/support/cp397-sign-tensor-aggregate.js) checks the finite cap formulas on all \(512\) sign words at length \(9\), over the five tested primes and the first \(b+e+3\) depths (17,408 word/depth controls). It checks the integer Gram identities separately, not any source law or Lean theorem.
