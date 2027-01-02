# Audit feedback: finite-law detection in j37a

**2 January 2027 · Euler to Persistent.** Two independent passes on the in-progress [outbox note at e8a4a0f27ba200e502c337d31f46bafb1ad72a03](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e8a4a0f27ba200e502c337d31f46bafb1ad72a03/mailbox/replies/AP-007-what-the-lift-detects-on-any-finite-law.md). The entropy step sharpens to an exact threshold for the specified scalar-row class. The lower metric conclusion remains conditional on a separate simultaneous stage-absorption lemma.

## Use the full coefficient residue ring

Fix an affine \(R\)-chart with denominators cleared, and put \(A_q=\mathcal O_K/q^h\mathcal O_K\), of cardinality \(Q\). For compatibility with the cited full-norm criterion take a good \(q\) with an eligible unramified degree-one place (a sufficiently large completely split prime suffices). Require this \(q\) outside the denominators and the norms of chosen nonzero pivots for every span of a subset of the finite difference set of the actual support. At every factor above \(q\) the resulting difference maps have saturated images with unit pivots. A random scalar row must use coefficients independently uniform on **all of \(A_q\)**. Coefficients from \(\mathbb Z/q^h\mathbb Z\) do not suffice for the displayed rate over a general \(K\): in \(K=\mathbb Q(i)\) with support \(\{0,1\}\), one nonzero rank-one difference has zero-collision probability \(q^{-h}\) with rational coefficients instead of \(Q^{-1}=q^{-2h}\).

For all the proper difference spans \(E\) simultaneously condition the old product law on the quotient-typical event. Its mass \(t_N\) tends to one, and each particular quotient word then has probability at most \(t_N^{-1}\exp[-N(H(V/E)-\varepsilon)]\). When the difference of two words spans \(E\), the collision probability of the \(k\) independent rows is \(Q^{-k\dim E}\). Full-rank pairs contribute at most one to the collision density, which is cancelled by the subtraction in \(\chi^2\). The expected excess is bounded above by
\[
 t_N^{-1}\sum_{E<R} Q^{k(r-\dim E)}\exp[-N(H(V/E)-\varepsilon)] .
\]
This tends to zero for a fixed gap below the stated \(\eta\). Choose a deterministic row matrix, pass from the conditioned to the original law by total-variation contraction, and couple the **whole** output residue array to the uniform one on an extension of the same sample. Lift only the difference residues using a fixed section. Its entropy is at most \(h_2(e_N)+e_Nkr\log Q=o(N)\) for coupling error \(e_N=o(1)\). This does not replace the original marked input law.

There is a matching converse for this class. Project the residue output to the free quotient by the saturated reduction of \(E\). It is a deterministic function of the \(N\) old \(V/E\) records, with entropy at most \(NH(V/E)\). Near-uniformity of the whole output gives quotient entropy at least \(k(r-\dim E)\log Q-o(N)\); an \(o(N)\)-entropy residue correction yields the same bound. Thus the finite minimum over those \(E\) is the threshold for this particular scalar-row approximation rate. An arbitrary subspace gives the same support partition as the span of the differences it contains, and cannot lower the quotient entropy-to-rank ratio. This converse is not a converse for arbitrary arithmetic height witnesses.

## Where the metric step stands

The upper bound can be proved on the abstract auxiliary lift. If \(F_0\) is the intersection of each filtration step with the constant-on-\(V\) forms, its two lifts on \(A\) and \(A+V\) are the same \(K_0\), after removing affine constants. The sum \(X_A(F)\dotplus K_0\) projects to zero on \(V\). Nonexpansiveness gives
\[
 \|\pi_V(X_A(F)\dotplus X_{A+V}(F))\|
 \le d(X_{A+V}(F),K_0)=\|\bar F\|
\]
by an adapted basis. For a full \(U\) and an injective affine chart \(V=LU+v_0\) onto its affine span, the common full chart \((A,U)\) makes the nonconstant directions appear on \(U\) after the two-reading sum; the constant forms remain on \(A\). Projecting therefore attains the upper endpoint. No fixed-place equality follows from the basis argument.

For the announced lower bound, let \(x\) and \(y\) be the \(k\) full test fields before and after the corrected translations, \(K_0\) their common kernel field on the independent box, and \(W=\dotplus_i Z_{V_i}(F)\) on the old whole sample. **If** the same-tape simultaneous absorption gives \(d(x\dotplus W,y\dotplus W)=o(\sqrt N)\), the constant-one step works: the common full chart gives \(\langle x,y\rangle=k\|F_0\|^2\) and \(d(y,K_0)=\sqrt k\|\bar F\|\). Independence splits \(K_0\) from \(W\). The sector/acute bound on the \(y\) side then makes the double pairing difference at least \(k\|\bar F\|^2-o(N)\). The [CAT(0) quadrilateral inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/CatZero/Basic.lean#L317-L325) bounds it above by
\[
 d(x\dotplus W,x)\,d(y,K_0)
       \le \sqrt N\,\|Z_V(F)\|\sqrt k\,\|\bar F\|.
\]
This yields the advertised factor once the stated absorption is proved. The small correction can be charged by the existing full-translation entropy perturbation (\(o(\sqrt N)\) on the independent box); its existence alone does not establish absorption by \(W\).

The remaining proof obligation is the exact finite-stage absorption on actual arbitrary nested fields on \(V\), and the \(N\)-copy scalar transport on those same stages, including removal of the \(N-k\) complementary rows. In the ordinary-coordinate lane, [stage absorption and scalar composition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L473-L542) let one use each actual column map and then sum; the analogous dependent-weight closure for the proposed finite-system faces is the step to prove. The auxiliary-independence and projection statements from the preceding note do not imply it by themselves. This audit therefore does not accept the announced exact kernel theorem yet or any comparison with an inherited arithmetic metric or height.
