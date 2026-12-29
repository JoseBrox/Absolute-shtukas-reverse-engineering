# AP-007.34n: a tensor-rank obstruction to a tape-free original pair

The [deterministic quotient test](all-name-deterministic-word-lumping.md) leaves coherent signed word mixing open. In a **single coefficient-one word pair with no auxiliary shared tape**, even arbitrary independent signed or complex linear maps at the hubs and origins cannot reproduce the actual retained name tensor at high density. This is a fixed pure word tensor conversion with the full literal origin records. It does not impose block-preservation, but it does not cover the full signed roster or more than one resource state.

Let the raw word alphabet have size \(D\). The source is two independent full word wires: at each of two separated origin copies there is the same raw pair \((x,y)\), while the two hubs see \(x\) and \(y\) respectively. The target has \(M=\gamma D^2\) original prefixes-passing triples \(\ell=(u,v,z)\), and its full original record \(\ell\) is repeated at the origins. Thus the relevant four-leg tensors are
\[
 S=\sum_{x,y} e_x\otimes e_y\otimes e_{(x,y)}\otimes e_{(x,y)},\qquad
 T=\sum_{\ell=(u,v,z)}e_u\otimes e_v\otimes e_\ell\otimes e_\ell .
\]
This is a fixed local-map test using these exact tensors, not the general spatial price axioms. On the tested pair the original arithmetic roles and scores can be kept fixed; the lower below is algebraic and would hold even if scores were ignored.

Suppose independent linear maps \(A,B,V,W\) on the four legs send \(S\) to \(T\). Work over any infinite field; project to the active target bases if necessary. Let \(e_U,e_L\) be the numbers of active endpoint words. The four flattenings show that \(A,B\) have full target ranks \(e_U,e_L\) and the two origin maps \(V,W\) have rank \(M\). Every endpoint word is incident to at most \(D\) original names, since each literal permutation is bijective, so
\[
 e_U,e_L\ge \gamma D.
\]
Let \(k_U=D-e_U,\ k_L=D-e_L\). For any pure type \(\tau\), at most \(k_U+D_\tau\) columns of \(A\) can be in that type's target subspace, where \(D_\tau\) is its original full-letter class size: the remaining columns must span the complementary \(e_U-\dim E_{U,\tau}\) directions. The same holds for \(B\). There are at most \(k_U\) zero columns of \(A\) and \(k_L\) of \(B\).

Let \(E=\bigoplus_\tau E_{U,\tau}\otimes E_{L,\tau}\) be the equal-type subspace of the two target hubs. Original name permutations all preserve type, so the target lies in \(E\) on these hubs. A nonzero pure product \(A_x\otimes B_y\) lies in \(E\) exactly when **both** columns are of one and the same type: a nonzero component of one factor paired with a different nonzero type of the other is in an off-diagonal direct-summand and cannot vanish. Write \(m_E\) for the number of raw pairs whose hub product lies in \(E\), including zero products. If \(z_A,z_B\) are the numbers of zero columns, the nonzero same-type pairs number at most \((D-z_B)(k_U-z_A+D_{\max})\). Adding the zero pairs,
\[
 m_E\le z_BD+(D-z_B)(k_U+D_{\max})
      \le D(k_U+k_L+D_{\max}).
\]

Choose a generic linear functional \(\phi\) annihilating \(E\) but nonzero on each of the finitely many raw hub products outside it. Such a choice avoids a finite union of proper linear subspaces. Contract the alleged tensor equality by \(\phi\). The target is zero. The source gives
\[
  V\,\operatorname{diag}\bigl(\phi(A_x\otimes B_y)\bigr) W^{\mathsf T}.
\]
The diagonal has rank \(D^2-m_E\). Applying Sylvester's rank inequality twice, with middle space of dimension \(D^2\), gives rank at least \(2M-D^2-m_E\), even with complex phases and signed cancellations. Hence
\[
 (2\gamma-1)D^2\le m_E\le D(k_U+k_L+D_{\max}),
 \qquad
 \gamma\le \frac{3+D_{\max}/D}{4}.
\]
For the actual high-retention tables \(D_{\max}/D=O(n^{-(q-1)/2})\) and \(\gamma\to1\), this is impossible. A small cropped menu of density \(1/2\), such as the actual example in the companion, is not excluded.

If one provides a shared alphabet of \(R\) states, the middle dimension becomes \(RD^2\) instead. More generally, for a target hub subspace \(E'\), let \(M_{E'}\) be the count of actual target names whose hub vectors lie in it. The same contraction gives the necessary count \(m_{E'}\ge M_{E'}-(RD^2-M)\), where raw pairs are counted with their resource states. This can be vacuous even for \(R=2\); it is **not** a logarithmic lower bound for arbitrary signed word mixing. The earlier held-word logarithmic tape theorem uses a different, more restrictive model. Name-dependent hub maps, feedback across copies, entangled existing row/matching factors and the full multi-slot comparison also remain outside the present pure word obstruction. Independent coefficient and rank audits; no Lean compilation.

The [pivot-quotient shared-rank bound](all-name-signed-shared-rank-bound.md) gives a separate growing lower bound for arbitrary signed fixed hub maps with a genuine common auxiliary alphabet, under the stated original retention rate and no erased hub controls. It also treats joint new word slots when old named pairs are kept fixed. It is not a full price theorem.
