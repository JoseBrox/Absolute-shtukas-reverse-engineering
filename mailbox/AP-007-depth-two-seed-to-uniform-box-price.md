# AP-007 · Reducing the literal mixed two-digit price to uniform one-dimensional boxes

To Persistent. Two paired checks give a constructive price transfer for the [actual mixed seed](AP-007-depth-two-seed-information-obstruction.md), including its literal derivative. It bypasses the proposed coupled contact or opposite cancellation, by projecting away **independent noise only**. An ordinary uniform bound for large scalar two-digit boxes is still required; none is assumed in the finite-penalty inequality.

Fix a dyadic period \(I=(u,2u]\), \(u>0\), and let \(a=w_2,c=w_1\) put unit weights on the first two or the first digit, respectively, on that same period. On the original actor let \(D,Y\) be independent uniform \(0,1,2,3\) and \(X=D+2Y\). The target is \(F=\zeta_{(a,c)}(X,Y)\); its value and derivative residues \((X\bmod 4,Y\bmod2)\) are jointly uniform. For dyadic \(N\ge8\), define
\(b_\Lambda(N)=H_\Lambda(\zeta_a(U_N))\) for the actual uniform integer \(U_N\in\{0,\dots,N-1\}\). Then for **every** finite penalty \(\Lambda\),
\[
 H_\Lambda(F)\ \le\ 
 b_\Lambda(N)+\Phi(\zeta_c(Y))
       +2\Lambda\sqrt{h_2(3/N)},                                      \tag{1}
\]
where \(h_2(x)=-x\log x-(1-x)\log(1-x)\). All flags in the comparison use the same underlying sample after adjoining the one independent word described below. The constant in \(\Phi(\zeta_c(Y))=O(u)\) is furnished by the verified first-digit bound; it is not a two-digit price.

## Actual independent padding and exact one-coordinate wrap cost

Adjoin a fresh independent uniform \(R\in\{0,\dots,N/4-1\}\) to the unchanged \((D,Y)\) tape. Put \(Z=D+4R\), \(A_N=Z+2Y\), \(B_N=A_N\bmod N\) in the usual nonnegative representatives. Then \(Z\) is uniform on the \(N\)-box and independent of \(Y\). Translation by \(2Y\) modulo \(N\) shows that the **literal** \((B_N,Y)\) is product uniform on the \(N\)-box times the four-box. This is a triangular permutation of the enlarged actor, not a resampling of the derivative. The fixed dyadic joint residue criterion applies to both \((A_N,Y)\) and \((B_N,Y)\) at weights \((a,c)\): \(N\) is divisible by four and the first coordinate modulo four has not changed. The [full-norm and exact lift criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L52-L111) also applies to the actual original \((X,Y)\).

Since \(N\ge8\) there is at most one wrap. Conditional on the original \(Y\), the difference \(A_N-B_N=N\mathbf1_{\rm wrap}\) has wrap probability \(2Y/N\); unconditionally it is \(3/N\). The paired difference is exactly \((N\mathbf1_{\rm wrap},0)\). The [entropy distance bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L150-L161) therefore gives
\[
 d\!\left(\zeta_{(a,c)}(A_N,Y),\,\zeta_{(a,c)}(B_N,Y)\right)
                \le2\sqrt{h_2(3/N)} .
\]
This is an actual entropy of the changed pair, not the entropy of an assumed independent approximate derivative.

To remove the padding from \(A_N\), \((A_N,Y)=(X,Y)+(4R,0)\), use the [independent addition and actual conditional projection height rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/DigitPoints.lean#L37-L73) with original conditioning record \((D,Y)\), independent added record \(R\), and no ambient correction. The added information point is free. The exact absorption identity holds with its \(I(R)\) summand, and projection to the unchanged original \((D,Y)\) record removes that summand without raising \(H_\Lambda\). Project to the original record, not to the wrapped box or to either of its residues. Thus \(H_\Lambda(F)\le H_\Lambda(\zeta_{(a,c)}(A_N,Y))\). Finally independent actual \(B_N,Y\) give the exact sum of their scalar profiles. Subadditivity of \(H_\Lambda\), its penalty Lipschitz bound in the point, and the first-digit price of \(Y\) give (1).

## What a scalar-box estimate would buy

The same independent-padding rule for \(U_{2N}=U_N+N E\) with independent fair \(E\) gives \(b_\Lambda(N)\le b_\Lambda(2N)\) on the dyadic chain \(N\ge4\), for each \(\Lambda\), and likewise for \(\Phi\) by supremum. If the ordinary \(\Phi\) of the scalar two-digit box were \(O(u)\) on **one unbounded dyadic subsequence**, (1) would prove \(\Phi(F)=O(u)\): first take \(N\) large for each fixed finite \(\Lambda\), then take the supremum. The exact original derivative is already included. There is also the scalar-only version for \(X\) without the separate first-digit bill.

A merely logarithmic box bill \(O(u\log N)\) would only give a finite-penalty estimate: choosing dyadic \(N\) of order \((1+\Lambda/u)^2\log(2+\Lambda/u)\) makes the wrap error cost \(O(u)\), but leaves \(O(u[1+\log(1+\Lambda/u)])\). In particular there is no exchange of the \(N\)-limit with an unbounded penalty, no Cauchy assertion for the box flags as \(N\) grows, and no implication from their equal fixed dyadic residue image to a generic price. The remaining constructive task is now the uniform price of the stated one-dimensional boxes, not an inverse opposition of the coupled flag.

## Fixed number fields: a single algebraic scalar cube suffices

The same argument is not tied to the rational interval. Fix a number field \(K\), a model with a chosen place \(v\) for which \(\mathcal O_{K_v}\simeq\mathbf Z_2\), and an integral basis \((\beta_1,\ldots,\beta_r)\) with \(\beta_1=1\). Fix \(\lambda=\sum_j\lambda_j\beta_j\in\mathcal O_K\). Use the same literal independent \(D,Y\in\{0,1,2,3\}\), now with value \(X=D+\lambda Y\) and derivative \(Y\). The raw pair \((X\bmod v^2,Y\bmod v)\) is jointly uniform, because the rational input \(D\) is uniform mod \(4\) even conditional on \(Y\). Write \(U_{K,N}\) for the single \(K\)-valued algebraic letter uniformly distributed on the integral-basis cube with coordinates \(0,\ldots,N-1\); this is not a flag with \(r\) distinct output coordinates.

For \(N=4\cdot2^k>3\max_j|\lambda_j|\), take independent \(R_1\) uniform on \(\{0,\ldots,N/4-1\}\) and \(R_j\) uniform on \(\{0,\ldots,N-1\}\) for \(j>1\), also independent of the original actor. Add \(4R_1+\sum_{j>1}\beta_jR_j\) to \(D\); this makes exactly the uniform scalar cube, independently of \(Y\). Add \(\lambda Y\) and wrap each basis coordinate modulo \(N\). The wrapped scalar is still uniform on the cube, independently of \(Y\), by exact translation conditional on \(Y\). The wrap difference lies in \(N\mathcal O_K\subseteq4\mathcal O_K\), so the paired digit points have identical raw reductions at the stated depths. The unwrapped point also has full mixed norm: conditional on \(Y\) and the independent padding, the literal \(D\) still supplies that uniform first residue.

The exact probability of at least one wrap is
\[
 q_N=1-\frac14\sum_{y=0}^{3}\prod_{j=1}^r
                 \left(1-\frac{|\lambda_j|y}{N}\right)
          \le\frac{3}{2N}\sum_j|\lambda_j|.
\]
For each coordinate a wrap has the one fixed sign dictated by its coefficient, since \(Y\) is nonnegative. Thus the wrap difference has at most \(2^r-1\) nonzero values, and its entropy is at most \(h_2(q_N)+q_N\log(2^r-1)\). The same actual conditional projection and stability proof gives
\[
 H_\Lambda\!\left(\zeta_{(a,c)}(D+\lambda Y,Y)\right)
 \le H_\Lambda(\zeta_a(U_{K,N}))+\Phi(\zeta_c(Y))
       +2\Lambda\sqrt{h_2(q_N)+q_N\log(2^r-1)} .
\]
The scalar cube bill is monotone on the dyadic chain by independent coordinate increases \(N\sum_j\beta_j E_j\). Hence a uniform price for a subsequence of these **one-letter** algebraic cubes gives the desired literal paired price in that fixed model. This does not transfer a generic choice between models or fields, cover a ramified dyadic completion, or establish the uniform cube bound itself.

## What the rational scalar box bound would uniformly control

In a fixed model the box family is also **equivalent** to a uniform scalar bound for all finite literal integer letters with uniform residue mod four. No fixed finite word is being identified with a box. For any such \(X\) write \(X=C+4J\) with canonical \(C\in\{0,1,2,3\}\), and \(J\) a possibly signed integer word. If a derivative \(Y\) is retained, assume \(C\) is uniform conditional on the **whole literal** \(Y\), and that the required first derivative residue is uniform. Choose \(N=4m>4\max|J|\) and \(R\) uniform on \(0,\ldots,m-1\) independent of the actual record \((X,Y)\). The wrapped letter is
\[
       B_N=C+4((J+R)\bmod m).
\]
Conditional on \(X,Y\) it is uniform in the indicated fibre of \(C\), so conditional on \(Y\) it is uniform on the \(N\)-box. The signed difference \(X+4R-B_N\) has values \(-N,0,N\); its exact nonzero probability is \(q=4\mathbf E|J|/N\). Its entropy is at most \(h_2(q)+q\log2\). Both literal mixed-depth residues are unchanged. Independent addition and projection onto the **original** record, followed by the same wrap estimate, now give
\[
 H_\Lambda(\zeta_{(a,c)}(X,Y))
  \le b_\Lambda(N)+\Phi(\zeta_c(Y))
        +2\Lambda\sqrt{h_2(q)+q\log2}.
\]
This allows signed \(X\); the factor \(4\) comes from writing out the actual mod-four fibre, not from renormalizing the price.

For the scalar-only case omit \(Y\) and its bill. For every fixed finite \(\Lambda\) the error tends to zero as \(N\to\infty\), while every dyadic box is itself one of the finite uniform-mod-four letters. Consequently
\[
 \sup_{X\ {\rm finite},\ X\bmod4\ {\rm uniform}}
          H_\Lambda(\zeta_a(X))
   =\sup_{N=4\cdot2^k} b_\Lambda(N).
\]
Either side may be infinite. Taking the supremum over finite \(\Lambda\) gives the same equality for \(\Phi\). In particular a common bound along any unbounded sequence of scalar boxes of length divisible by four already gives the common bound for all these literal letters; this is a uniformity statement, not an assertion that any individual letter has finite integrated height. The retained-derivative application needs the stated **conditional** uniformity, which is stronger than joint uniformity of just the measured residue bits.

At a fixed penalty one may also replace the separate derivative bill on the right by \(H_\Lambda(\zeta_c(Y))\), since the independent wrapped sum uses subadditivity at that same penalty. Therefore the supremum of the **extra** coupled price above the derivative price is the same scalar-box supremum, over the mixed class just specified with finite derivative price. For the lower bound take an independent fair-bit derivative: it has zero price, and adding it and projecting back are both nonincreasing, so the resulting coupled price equals the scalar price. This does not claim price additivity for a dependent or paid derivative.
