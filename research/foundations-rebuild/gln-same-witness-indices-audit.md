# AP-007.34x7: witnessed indices in the reconstructed local model

This is a numerical comparison **on the same generated objects** in the pinned 34x5 realization. It does not identify a separate arbitrary Gaussian source model or independently chosen native integral lattice.

## Keep the shared input, and keep both limits

Fix a labelled primitive step box \(X\), integral equations \(A\), and a named output \(M\), on one common input. At actual cap \(H\) let \(\mathcal R_B(H;\mathbf d)\) be the length of the joint image of \(Bx\) at row depths \(\mathbf d\). The source steps compute each length from the actual fully rectangular bordered degree test and its common large-parameter limit. An equation presentation that is not onto can be made onto by adjoining identity slack variables with **bottom** labels; this does not change the relation being evaluated.

The output of \(M\) on raw solutions of \(A\) at depths \(\mathbf d\) has length
\[
 \mathcal R_{[A;M]}(H;(\mathbf d,n))-\mathcal R_A(H;\mathbf d).
\]
This is projection of the **joint** image. A witness needed for a later named read stays in the stacked output. For example, with two free word slots, \(A=(1,0)\), and \(M=(1,0)\) or \((0,1)\), the two individual row ranks agree while the output on the same kernel is zero in one case and full in the other.

For the literal depth-\(H\) raw kernel \(C_H\) and its generic kernel \(K\), the actual source cap at fixed \(n\) is
\[
 K_n=\lim_{H\to\infty}(C_H\vee B_n).
\]
This is the ray layer identity for an inverse image of the ball; it is not raw kernel \(C_n\). Thus the length of \(M K_n\bmod B_n\) is the corresponding stacked difference above with \(\mathbf d=H\), then \(H\to\infty\).

An arbitrary integral observer \(t\) of the **resaturated** image \(S=M K\) has actual cap image length
\[
 \lim_{s\to\infty}\lim_{H\to\infty}
 \bigl(\mathcal R_{[A;M;tM]}(H;(H,s,s+n))
       -\mathcal R_{[A;M]}(H;(H,s))\bigr).
\]
Indeed \(J_m=M K_m+B_m\) is a coherent family and \(S_n\) is the limit of layer_{s,n} \(J_{s+n}\). Untwisting the layer imposes the actual condition \(Mx\in B_s\) and reads \(tMx\bmod B_{s+n}\) on that same \(x\). The inner limit first defers the original equations until \(H\) grows with \(s,n\) fixed. Do not exchange these limits. Subtract the capped length from \(n\dim(tS)\) for the actual truncated index; generic dimension comes from the same joint span computation for \([A;tM]\) and \(A\). This handles a generated witness-bearing term, rather than only a neutral single row.

An exact small hostile test over the ordinary dyadic DVR uses \(A=(2,4)\), \(M=\left(\begin{smallmatrix}1&2\\0&4\end{smallmatrix}\right)\), \(t=(1,1)\). The actual generic image is the saturated vertical line; its observer cap has length \(n\). With sufficiently large \(H\) the displayed inner difference equals \(\max(0,n+s-\max(s,2))\). At \(n=2\), the premature choices \(s=0,1\) give \(0,1\), while \(s\ge2\) gives the correct 2. Taking \(H=n,s=0\) instead gives the spurious raw bit 1. Both deferral and saturation are necessary, independently of exact generic rank.

## Exact test for forgetting a named observer

Let \(G\) be the actual joint generic object \((M,Q)\ker(A|X)\) whose kept output is \(M\), and \(\pi:G\to S\) the projection to \(M\). First require generic injectivity; otherwise the extra named value \(Q\) is not determined even generically. Under that condition, on the fixed source the actual \(\operatorname{truncIndex}(\pi,G,n)=0\) is equivalent to the reduced projection being a bijection onto the cap of \(S\). Image inclusion and equality of valuation give surjectivity; the source cap-versus-generic kernel identity and the generic zero kernel give injectivity. Thus vanishing at every depth is an exact internal joint mark descent test. The graph of \(Q=x,M=\pi_v x\) is generically injective but has a nonzero index, so generic injectivity alone cannot remove the old name. If \(Q=B M\) on the same witnesses with a globally integral \(B\), the actual graph split gives zero index at every cap.

## Base-local coefficients versus the conditional closure

For a base coefficient \(a\in\mathcal O_K\) at \(v\), the actual bordered test \([a,1]\) gives \(\operatorname{val}(aB_0+B_n)=-\min(\operatorname{ord}_v a,n)\). Strict valuation and the order inclusion identify that image with the corresponding ball. The cap therefore uses the base-local quotient \(\mathcal O_{K,v}/\mathfrak p_v^n\) faithfully on scalar points: invert a base \(v\)-unit using its inverse representative modulo \(\mathfrak p_v^n\). This gives a compatible coefficient action on the actual caps, not equality of their entire point sets with finite residue rings.

For an extension \(L/K\) inside the same conditional closure law, fix the coefficients of a labelled term in a common finite field. Put \(e_w=e(w/v)\), \(\alpha_w=[L_w:K_v]/[L:K]\). The same boxed rectangular test has downstairs length equal to the sum of the upstairs lengths, each weighted by \(\alpha_w/e_w\) and with all its depths and signed labels multiplied by \(e_w\). This follows by the 34x5 tower formula before taking the common bordered limit, and commutes with the finite place sum and the successive fixed-depth/reopening limits above. Thus actual joint indices compare numerically with the **weighted** source branches. Generic ray ranks have weights \(\alpha_w\) after division by depth. When a matrix is genuinely over the extension rather than the base, its global generic object must likewise be typed over the extension. No arbitrary identification of point modules across separately selected models follows.

The simplest warning against a **single chosen prolongation** of the whole algebraic closure is the exact split-5 case already visible in 34x5. Take \(a=2+i,b=2-i\) over the rational base. In the conditional law above 5 the two places have valuations one and zero in opposite order, half weight each. In the actual first scalar cap \(a\) has image rank \(1/2\), although it is a unit at one of the chosen prolongations. At that cap \(5=0\), \(a+b=4\), \(ab=0\), so \(a/4,b/4\) are complementary idempotents exhibiting two actual measured half-rank pieces. Inverting \(a\) on the whole cap would delete one. A branch-labelled comparison can be useful; a single-prolongation model of the entire conditional cap does not work.

This answers the numerical rank/cap/index question on the common labelled terms. It does not choose the native marks, prove exact-product selection preserves sharp inequalities, or imply Lean compilation.

Exact source pins: [joint bordered steps](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/Steps.lean#L145-L188); [generated reduction](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/RankModule/GeneratedHom.lean#L50-L76); [coherent rays and layer limit](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/Place/LatticeRays.lean#L124-L149); [actual cap image, kernel and index](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/Place/Reduction.lean#L153-L181). The weighted formula and split 5 example come from [34x5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4af315469802ca0a2641a7f7b450e8c0b6f66dcb/research/foundations-rebuild/print/adelic-models-from-the-arithmetic-determinant.tex#L1225-L1348).
