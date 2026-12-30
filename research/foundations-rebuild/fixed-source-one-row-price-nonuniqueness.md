# One-row agreement does not identify a fixed-source price

Keep the same chosen rational Gaussian source, its actual generated relations and its given primitive indices. Assume an admissible determinant \(f\) for these data as in [AP-007.34x6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4af315469802ca0a2641a7f7b450e8c0b6f66dcb/research/foundations-rebuild/print/recovering-the-determinant-from-bounded-presentations.tex), invariant under the required source physical action. This is a fixed-source counterexample **conditional on that admissibility**, not a construction or refutation of an all-field determinant. Let \(b\) be the unit-box height from \(f\).

## 1. Two legal source heights, same optimized one-row values

On these same actual relations put \(\eta_{\mathrm{box}}(S)=b(S)\), \(\eta_{\mathrm H}(S)=f(S,I)\), and let \(\eta_t=(1-t)b+t f(\,\cdot\,,I)\) for \(0\le t\le1\). These satisfy the actual [SubspaceHeight axioms](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Adelic/Degree/SubspaceHeight.lean#L13-L22), with zero top normalization and the assumed physical invariance. The nontrivial point for \(\eta_{\mathrm H}\) is the same kernel/index inequality. For an integral row matrix \(B\) on a generated \(A\), omit its zero rows and use target row radii \(\rho_i=\sum_j|B_{ij}|\). The Hilbert unit input contracts to these boxes, because the row Euclidean norm is at most \(\rho_i\). The image inequality gives
\[
 f(\ker(B|A),I)+D(B,A)+b_\rho(BA)\le f(A,I).
\]
Successive output projections give \(b_\rho(BA)\ge-\sum_i\log\rho_i\), using nonnegative unit-box heights and nonnegative integral projection indices. Each nonzero integral row has \(\rho_i\ge1\), and \(\sum_i\log\rho_i\) is at most the source Hadamard budget. The full index dominates every source capped finite index in the axiom. Linearity gives the claim for \(\eta_t\).

For a one-row relation \(U\), \(b(U)=f(U,I)\) (its unit box is already Euclidean). For every declared radius \(\rho>0\), the actual identity presentation with \(x=1/\rho\) attains score \(-b(U)+r(U)\log\rho\). For any other fitted presentation, the output radius is \(x\rho\) and its row \(\ell_2\) norm is at most \(x\rho\); the Hilbert contraction and full primitive index give the same upper bound for \(\eta_{\mathrm H}\). The box contraction gives it for \(b\); affine interpolation gives it for every \(\eta_t\). Thus **every optimized untruncated one-row function at every radius agrees**.

## 2. A sharp separation in three named output rows

Take the ordinary plane \(S=\{(x,y,x+y)\}\) on the same full scalar source. In the box case its fit is the two-dimensional covariance with inequalities \(G_{11}\le1,\ G_{22}\le1,\ (1,1)G(1,1)^{\mathsf T}\le1\). The maximizer is
\[
                  G_*=\begin{pmatrix}1&-1/2\\-1/2&1\end{pmatrix},
                  \qquad\det G_*=3/4 .
\]
Indeed \(G_*^{-1}\) is two-thirds the sum of the three row outer products, so \(\operatorname{tr}(G_*^{-1}G)\le2\) and determinant AM–GM gives the claim. Tensoring that identity gives the same optimum on every power. With the actual index-zero integral graph inclusion, the box-recovery theorem gives \(\operatorname{boxDeg}^{\eta_{\mathrm{box}}}_1(S)=-\tfrac12\log(4/3)\).

For \(\eta_{\mathrm H}\) allow **arbitrary fitted generated witnesses** \(A,B\), integral \(B\), with \(BA=S\) and each row \(\ell_1\) norm at most \(x\). Write \(B\)'s rows as \(b_1,b_2,b_3\). Then \(A\) lies in the ordinary kernel \(E=\ker(b_3-b_1-b_2)\). Choose a primitive integral basis \(C\) of \(E\) with an integral left inverse, and replace \(A\) by its pullback \(A_0\) under \(C\). The two integral maps preserve the required actual cap image in both directions, for \(A\) and the kernel of \(B\), hence the insertion contributes zero primitive index. Projection onto the first two outputs is also an integral isomorphism of \(S\) with its explicit graph inverse and no change of the index. The Hilbert covariance pulled back through \(C\) is \((C^{\mathsf T}C)^{-1}\). Apply the image inequality to the resulting two-row map onto the full two rows:
\[
 \eta_{\mathrm H}(\ker(B|A))+D(B,A)-\eta_{\mathrm H}(A)-2\log x
       \le \tfrac12\log\det\operatorname{Gram}(v_1,v_2),
\]
where \(v_i=P_E(b_i/x)\) and \(v_3=v_1+v_2\). This uses the actual signed index; no proxy cardinality for a hidden witness is substituted.

The sharp determinant upper bound on the right is \(1/3\), uniformly in the source row count. To see it, work in \(F=\operatorname{span}(v_1,v_2)\), omitting the trivial rank-deficient case. Put \(q_j=P_F e_j\). As a Parseval frame in \(F\), \(\sum_j q_jq_j^{\mathsf T}=I_2\), and \(v_i\) belong to the absolute convex hull of the \(q_j\)'s since their original rows have \(\ell_1\) norm at most one. Let \(\alpha=\max_j\|q_j\|^2\le1\).

- If \(\alpha\le2/3\), the matrix \(\sum_{i=1}^3 v_i v_i^{\mathsf T}\) has trace at most 2 and determinant \(3\det(v_1,v_2)^2\); AM–GM gives the bound.
- Otherwise orient \(q_0=\sqrt\alpha\,e_1\). Every other \(q_j q_j^{\mathsf T}\preceq I-q_0q_0^{\mathsf T}\). Testing the signed vectors \((\pm1,\pm\sqrt{2\alpha-1})\) shows the whole convex hull is in the diamond \(|u|+\sqrt{2\alpha-1}|w|\le\sqrt\alpha\). In the normalized unit diamond change coordinates to \(a=u+w,\ b=u-w\). Since \(v_3=v_1+v_2\), both \((a_1,a_2)\) and \((b_1,b_2)\) are in the hexagon \(\{|s|,|t|,|s+t|\le1\}\). Any pair of its vertices has absolute determinant at most one, so this holds for all points by separate linearity. Back in the unit diamond the area is at most \(1/2\). Undoing normalization gives squared area at most \(\alpha^2/[4(2\alpha-1)]\le1/3\) for \(2/3\le\alpha\le1\).

The identity presentation of \(S\) attains the upper bound: its integral graph basis has Gram determinant 3, so \(f(S,I_3)=\tfrac12\log3\). Thus \(\operatorname{boxDeg}^{\eta_{\mathrm H}}_1(S)=-\tfrac12\log3\) **even among all hidden witnesses**. The identity attains both endpoint scores. Each fitted score is affine in the chosen price, so the exact interpolated result is
\[
        \operatorname{boxDeg}^{\eta_t}_1(S)
               =-\tfrac12\log(4/3)-t\log(3/2).
\]

## 3. Exact failure of the finite inverse substitution, and the stronger source gate

On the full two-row Hilbert input with covariance \(G_*\) take \(n=1\) and \(\theta=1/2\), so 34x6 Theorem 11 permits a supremum over at most three observation rows. Substitute \(b'=-\operatorname{boxDeg}^{\eta_t}_1\) for \(b\) in the observed quantity, keeping the actual index. The literal graph observation \((x,y)\mapsto(x,y,x+y)\) is a contraction and has index zero. It attains the value \(\tfrac12\log(4/3)+t\log(3/2)\). This is the exact supremum: for any such full-column rational observation \(A\), the output identity presentation gives \(b'(AS)\le(1-t)b(AS)+t f(AS,I)\); add \(I(A,S)\) and use the box contraction for the first term. For the second, the restriction identity gives
\[
 f(AS,I)+I(A,S)=\tfrac12\log\det(A^{\mathsf T}A)\le\tfrac12\log3,
\]
because the trace of \(G_*^{1/2}A^{\mathsf T}A G_*^{1/2}\) is at most three, and \(\det G_*=3/4\). Dividing by the input rank two, the would-be nonnegative inverse error is **exactly** \(-\tfrac t2\log(3/2)\). This is the stated finite supremum test, not a result about an independently redesigned asymptotic inverse.

There is an important interface distinction. The Hilbert price, and every nontrivial mixture, **fails** the stronger [tower-price requirement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/AutomorphicForms/EigenvalueOneQuarter/Model/ProfileLaw.lean#L935-L946). In \(\mathrm{IsBuiltFrom}\), the coordinate map that duplicates a full row is zero-cost. It takes a full one-row space to the integral diagonal graph in two rows, whose Hilbert price is \(\tfrac12\log2\) despite input price zero. The unit-box price is zero on both sides, since the maps to and from that diagonal are unit-box contractions. Thus \(b\) meets the zero-cost rule but \(\eta_t\) violates it for \(t>0\). The example establishes nonuniqueness among the bare chosen \(\mathrm{SubspaceHeight}\) rules on one fixed source, not among prices satisfying the full \(\mathrm{ProfileModel.IsGood}\) package and not a claim about a specifically chosen Lean \(\eta\). No Lean compilation.
