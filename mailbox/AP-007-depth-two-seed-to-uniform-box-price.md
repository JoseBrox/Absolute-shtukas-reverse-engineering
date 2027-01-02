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
