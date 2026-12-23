# One original source section for a crossed count-row union

The [count-row construction](joint-section-on-an-original-fixed-count-row-union.md) gives a square signed witness in a single supporting reading. Here one uses the unchanged source list of one reading and imposes both readings' original tests on it. Above a fixed first-row fraction this source survives both. Its own signed minors bound the ordinary intersection after separate generation and pay one inherited full-row coefficient Gram. The resulting upper bound need not describe the entire ordinary intersection, even modulo a single prime.

## 1. The reference source and both native tests

Use the original six right directions, four left labels per direction, and \(q=(2,7,7,2,2,7)\) of the [compensated crossed-aperture square](supporting-windows-for-compensated-crossed-apertures.md). Compare its readings
\[
  s=(A_2\text{ high},V\text{ at baseline}),\qquad
  t=(A_2\text{ low},V\text{ moved}).
\]
The pair-2 upper quantile goes from \(406/480\) to \(404/480\); pair 1 and pair 3 keep their upper apertures. The three central quantile changes are \((7,-2,-5)/4800\). The right paths and right scores are unchanged. Each reading uses its own original full-array two-score thresholds, with vanishing tolerances \(\eta_N\ge 2N^{-1/8}\); no additional word-frequency tests are imposed.

Prescribe a count \(k\) of first-left-coordinate slots. Keep all original right coefficient rows with every left pattern of that count. This is the literal original row restriction, with full target rank \(M_k=3^N\binom Nk\). Let \(I_{N,s}\) and \(I_{N,t}\) be the actual projected images of the separate original unpadded windows in these rows, and \(J=I_{N,s}\cap I_{N,t}\) their ordinary intersection.

Use only the original physical source list and coefficient allocation of the count-row construction for reference \(s\). In each original left cell the first- and second-pivot labels are \((1,4)\) below the central aperture, \((1,3)\) between the central and upper apertures, and \((3,2)\) above the upper aperture. At the bottom the original terminal graph is retained. In each product physical sector \(\omega\) take just the pivot patterns of count \(k\), for each active original right-name word. The count-row factorization makes the resulting original signed integer matrix \(D_\omega\) an actual nonsingular \(M_k\)-square on the union rows. The coefficient selection and all the physical leaves are now fixed; there is no switch to the raw chart of \(t\).

On this same original source list impose both readings' actual score tests. The right test uses the same score in each reading. For each fixed original word, its two left score expressions differ only by a sum of original label constants. The two left cuts on that word are therefore a single cut at the larger translated lower bound in its own original score path. This operation is primitive on the original source. It is not a new projected threshold or a simultaneous scalar model across different labels. The resulting ordinary image \(T\) lies in \(J\), since each selected source piece is admitted in both original windows before its image is taken.

## 2. A positive left margin in both readings

Write \(g(x)=\mathbb E|S+x|\) for the centered normal score at actual scale \(\sigma\), and put \(f(A,V)=c+\tfrac12(g(A)+g(V))\), \(c=A-U\). This is the full normalized left mean in a companion of aperture \((A,V)\). Let \(a=a_{A_{j,s}}\) and \(v=a_{V_{j,s}}\) be the reference upper and central Gaussian masses in pair \(j\). For first-row fraction \(\theta\) the reference selected masses in the four original left labels, in order, are
\[
 \theta a,\quad (1-\theta)(1-a),\quad
 \theta(1-a)+(1-\theta)(a-v),\quad (1-\theta)v .
\]
Indeed the first pivot uses original label 1 on \(P_A\) and label 3 on \(R_A\); the second uses 4 on \(P_V\), 3 on \(P_A\cap R_V\), and 2 on \(Q_A\). The original right-name weights within each pair add to one, and each pair weighs \(1/3\).

The mean on the first pivot is \(f+\Delta_j\) and on the second it is \(f-\Delta_j\), where
\[
 \Delta_j=\tfrac12\big(g(A)-g(V)\big)+(A-V)\bar\Phi(A/\sigma)
                                      >27\sigma/400 .
\]
Here \(\bar\Phi=1-\Phi\). This is the reference pivot computation: the extra constant \(A-V\) on the literal \(R_A\) tail is evaluated in its original \(S_3\) path. The displayed lower bound follows from \(A>19\sigma/20\), \(V<\sigma/2\), \(a\le17/20\), and monotonicity of \(g\) for positive arguments. Thus the reference-selected mean exceeds its own full \(\alpha_{L,s}\) by \((2\theta-1)\bar\Delta\), with \(\bar\Delta=\tfrac13\sum_j\Delta_j\).

Now evaluate the **same selected original leaves** at the scores of \(t\). Per right pair let \(\Delta A=A_{j,t}-A_{j,s}\) and \(\Delta V=V_{j,t}-V_{j,s}\) in physical score units. The four original shifts are \(2\Delta A,0,\Delta A-\Delta V,\Delta A+\Delta V\). On the unchanged reference incidences the corresponding mean shift is
\[
 (\theta+a)\Delta A+
     \bigl(2v-a+\theta(-1+2a-2v)\bigr)\Delta V.                \tag{1}
\]
At \(\theta=1/2\) these coefficients are \(\partial_A f=1/2+a\) and \(\partial_V f=v-1/2\). Thus at the balanced incidence the selected mean shift is the tangent of the full supporting mean, not an identification of the two score profiles.

The uniform bound \(g''(x)\le4/(5\sigma)\) gives a convex remainder after averaging of at most
\(\sum_j((\Delta A_j)^2+(\Delta V_j)^2)/(15\sigma)\).
The physical inverse-normal slope bounds of the crossed-aperture comparison give
\[
 \sum_j|\Delta A_j|/\sigma\le d_0=221/9600,\qquad
 \sum_j|\Delta V_j|/\sigma\le v_0=13/1500 .
\]
Indeed, use the upper slopes \((17/8)\sqrt{2\pi}\) and \((8/7)\sqrt{2\pi}\), respectively, with \(\sqrt{2\pi}<13/5\). The first quantile change is \(2/480\), and the sum of absolute central quantile changes is \(14/4800\). In (1), \(|-1+2a-2v|\le1\) on these apertures. For \(\theta\ge1/2\) the common source therefore exceeds the actual full mean of \(t\) by at least
\[
 \sigma\bigl[(\theta-1/2)\Gamma-R\bigr],\qquad
 \Gamma=\frac{1991}{16000},\qquad
 R=\frac{1394081}{34560000000},
                                                               \tag{2}
\]
where \(\Gamma=27/200-(d_0+v_0)/3\) and \(R=(d_0^2+v_0^2)/15\). At the benchmark fraction \(2/3\) this lower bound is **greater than \(\sigma/50\) per slot**, and at \(501/1000\) it is greater than \(\sigma/12000\). The reference surplus exceeds these lower bounds. No measure weights have been reselected by the scores of \(t\).

For each fixed pivot pattern the actual reference source laws are independent across the original disjoint slots. The right mean is the same \(\alpha_R\) in both readings; both true left tests have the positive reserves above. The score marginals have exponential moments uniformly over their finite slot types, still so after adding the actual label constants of the other reading. Concentration on the actual tests loses at most \(O(3^Ne^{-cN\eta_N^2})\) source rank in each prescribed pattern. Sum these deletion counts only after establishing the single nonsingular square on the full union. For any fixed limiting \(k/N\to\theta\ge501/1000\), this gives
\[
                     \Xi=O(M_k e^{-cN\eta_N^2})
\]
omitted source rank from the common section. In particular \(T\) has generic rank at least \(M_k-\Xi\). This is a joint statement in the original count-row target, not a rank sum of separately surviving row patterns.

## 3. Bounds on the true ordinary intersection

Let \(S\) be the **uncut reference selected** image. Its source is generically injective and the combined source cut is primitive inside it. Thus \(T\) is the intersection of \(S\) with the retained generic subspace and its quotient in \(S\) is primitive with rank at most \(\Xi\). An intrinsic loss bound consequently holds **inside this strict reference section**:
\[
                    C_{p,h}(S,S\cap J)\le h\Xi .
\]
Here the relative cap uses reduction in \(S/p^hS\). Neither actual endpoint has been substituted for \(S\), and no leading endpoint-relative claim follows.

For the full union ambient cap, use the reference physical initial segments from the count-row construction. Right spill lies earlier in the right pieces; if the right factor is diagonal, left spill lies earlier in the left pieces. Projection to the fixed original coefficient rows commutes with these physical projections and cannot move an earlier term later. The actual combined source cut is taken before these physical maps. Thus the image of its graded diagonal contains the primitive restricted diagonal sources with the same signed integer square \(D_\omega\). Deleting source rank costs at most \(h\) times that rank in ordinary length. If \(\theta_\omega\) is the uncut reference product-sector weight, this gives
\[
            C^{\mathrm{amb}}_{p,h}(J)
              \le \sum_\omega\theta_\omega v_p(\det D_\omega)+h\Xi .
                                                               \tag{3}
\]
This numerator is the missing length in the full original union, not the difference of two clipped endpoint defects. The inequality uses the ordinary output of the common admitted source; no reduction is interchanged with the intersection of the actual windows.

At \(2,7\) the right factor of a sector square is a unit. The reference left count-principal blocks are integer unitriangular after removing the row factors given by the \(q_r\) in second-pivot positions below \(V\). In each such actual position every entry of its second row has that factor. The corresponding diagonal caps sharpen (3) to
\[
 \begin{aligned}
 C^{\mathrm{amb}}_{p,h}(J)
    &\le M_k\,\mathbb E\min(h,B_{p,N-k})+h\Xi,\\
 B_{p,N-k}&\sim\operatorname{Bin}(N-k,\mu_p),&
 (\mu_2,\mu_7)&=(7/18,5/18).
 \end{aligned}                                                    \tag{4}
\]
The reference charged right rank sums are \(7/4,5/4\), the reference central mass is \(2/3\), and the right row unit is \(3\). Conditional on a prescribed count pattern, the clocks are independent over its second-pivot slots. These are diagonal upper bounds on ambient loss of the **actual** common image, not capped equalities for the physically triangular strict image or the actual intersection.

## 4. The same signed squares pay one inherited Gram

Give arbitrary positive prices \(z_{\mathbf i}\) to the original unpadded words and use
\[
         G_{N,k}=C_{N,k}\operatorname{diag}(z_{\mathbf i})C_{N,k}^{t},
\]
where \(C_{N,k}\) is the full original coefficient array restricted to the literal union rows. Its metric is unchanged. At one slot give the reference sector of rank weight \(\theta\) capacity \(\theta/(17/20)\). This is feasible because labels 1 and 4 are absent on the common bottom piece and 2 and 3 on the common top. Tensor capacities spend at most one on every original word in the chosen lists. The weighted sum of the actual priced signed-square Grams is therefore dominated by \(G_{N,k}\). Applying logdet Jensen on these same squares and using (3) yields the common-output estimate below for each fixed finite prime set \(\mathcal P\):
\[
\begin{aligned}
 &2\sum_{p\in\mathcal P}(\log p)C^{\mathrm{amb}}_{p,h}(J)
      +\sum_{\mathbf i}d_{\mathbf i}\log z_{\mathbf i}\\
 &\qquad +M_kN\log(20/17)
     \le \log\det G_{N,k}
             +2h\Xi\sum_{p\in\mathcal P}\log p .
\end{aligned}                                                      \tag{5}
\]
The coefficients \(d_{\mathbf i}\) are the reference rank-weighted assignments of the original words of this common witness, before charging deletion under both true tests. Thus (5) uses the same signed blocks as the ordinary comparison. It is not a pairing of two independently minimized endpoint profiles. At \(h_N=\lceil N^{5/4}\rceil\) the additional term is \(o(NM_k)\), uniformly in the chosen prices. No physical graph-lift norm or alternate coefficient metric is supplied.

## 5. A literal outside word at depth one

The actual ordinary meet need not reduce to the reference selected image. Fix \(p=2\) or \(7\) and \(0<k<N\). At \(p\) the original common strict right section is an ordinary local isomorphism. Use its inverse only to define an arithmetic detector on the target, keeping a fixed word of \(p\)-charged original plus names. That inverse acts on the right and commutes with the original left count projection. Next keep a fixed projected pivot pattern, and a specified second-row slot in that pattern. In this slot keep the original physical middle interval
\(C_{\rm mid}=\{-V_{\min}<S_2<V_{\min}\}\) of the opposite \(S_2,S_3\) frame by projection along the two primitive tails \(Q_{V_{\min}}\oplus R_{V_{\min}}\).

Call the resulting detector \(\chi\). It vanishes on the reduction of \(S\) modulo \(p\). Every non-top left source of the reference grid is either an \(E,Q\) leaf in \(Q_{V_{\min}}\), or a \(D,R\) leaf in \(R_{V_{\min}}\), and its physical component is killed. On a top left source the second coefficient is zero for label 1 and \(q_r\) for label 4. Both are zero modulo \(p\) on the specified charged names. This checks the actual original leaves, including their graph spill, and does not rely on killing a putative diagonal part only.

For an outside source use the fixed original right word on positive subcuts in \(P_1\) whose own scores are sufficiently high. On the second-row slots use original label 2, with its input supported in \(C_{\rm mid}\) in the designated slot and on bounded-below original \(S_2\) subcuts elsewhere. On the first-row slots use original label 1 and choose one high original \(S_1\) subcut to meet both left score tests. There is such a filler slot because \(k>0\). These are actual positive-rank primitive choices in the original Gaussian paths. The two readings differ only by fixed original label constants for this word, so the high right and left subcuts can meet both true tests. Labels 1 and 2 give precisely the selected coefficient pattern, and \(\chi\) sees its primitive middle contribution modulo \(p\).

This offer belongs to both original source tests **before** either image is taken, so its projected reduction belongs to the reduction of the ordinary \(J\), not merely to a fresh intersection computed after reduction. Hence \(\overline J\not\subseteq\overline S\) at depth one. This exact obstruction does not quantify the leading ambient deficit or a relative index above an actual endpoint.

## 6. Exact checks and scope

The [exact margin replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/common-crossed-count-union) certifies the rational constants and reserves in (2). The [original count-row replay](../../computations/fixed-count-original-row-union/verify.py) checks the signed coefficient selection used here. The proofs of physical graph compatibility, common score admission, and the original outside offer are the source arguments above; they do not follow from a finite Gaussian model. The conclusions concern these two separately generated unpadded windows on the fixed count-row union, not arbitrary crossed readings, simultaneous full-array rank, or endpoint-relative optimization.
