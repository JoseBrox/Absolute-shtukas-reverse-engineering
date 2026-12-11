# AP188 — Nonnegative class descent on the actual first log Nygaard grade, and the first joint-fiber correction

C38 / C-039. Continue AP186–187 on the very same bounded prelog prism and literal ordinary conductor square with inherited prelog charts. This is a positive truncated comparison on an actual relative scalar filtered diagram despite the noncartesian result AP186. It does NOT identify the original higher supported mapping complexes or either of their actual cup maps with these scalar tests. The distinction between class descent, mapping-space descent and multiplicative descent is essential.

## 1. Exact nonnegative comparison

Use the notation B,E,F,E0,F0,b,c,M,A_W and log charts of AP186. Let X_T denote the actual first derived Nygaard graded complex gr_N^1 Delta_T^(1) on each of the four logged vertices, with its native divided-Frobenius comparison of KY Theorem 5.1. Put
    P_X = holim(X_F -> X_F0 <- X_E0),
    C_X = cofib(X_E -> P_X).
All are B-complexes (not complexes with a stipulated E-module structure on the geometric base changes). AP186(b,c), including its full total-cofiber identity rather than only the single H^-2 group, gives
    C_X = (tau_<=-2 L_E0/E)[-1]
up to the common invertible base twist. Indeed tc(X)=tc(L^log)[-1]=tau_<=-2 L_E0/E by the vanishing of the degree-zero ring total cofiber, and C_X=tc(X)[-1]. In particular C_X lies in cohomological degrees <=-1, with
    H^-1(C_X)=G,
    G=A_W^(M(M-1)/2),
    A_W=(B/b)[W]/(W^M-1).
Here G is killed by b (hence by p on the six original tests). The full comparison retains every lower group of the quotient cotangent; no truncation of the derived conductor nerve was used.

On the top-left old raw chart the relative log cotangent is the actual two-term matrix with determinant M^2 W^(M-1). This determinant is regular because E is B-free and W is a unit. Thus L^log_E/B has only H^0. By the first two conjugate stages, X_E lies in cohomological degrees 0,1 and
    H^0(X_E)=E
with its invertible base twist. In particular H^0(X_E) is B-torsionfree. The comparison triangle gives H^j(X_E)->H^j(P_X) is an isomorphism for j>=1 since H^(j-1)(C_X) and H^j(C_X) vanish. At j=0 its only possible kernel is the image of G in E, which is zero by b-torsion versus b-regularity, and the cokernel is zero. Therefore
    H^j(X_E) -> H^j(P_X) is an isomorphism for every j>=0.
At degree -1, H^-1(P_X)=G and H^-1(X_E)=0. In fact in all negative degrees the cohomology of P_X is the shifted quotient cotangent specified by C_X. So the failure of cartesianness in AP186 is a genuine negative-degree (higher homotopy) failure, not a failure of descent of every positive-degree class on this first grade.

The same assertions in nonnegative degrees hold at **any finite p^N coefficient precision** on this integral diagram. Derived reduction is exact on its finite homotopy limits. For every complex K use the multiplication-by-p^N triangle and the exact universal-coefficient sequence
    0 -> H^j(K)/p^N -> H^j(K tensor^L Z/p^N)
      -> H^(j+1)(K)[p^N] -> 0.
The preceding isomorphisms in consecutive nonnegative degrees show the corresponding reduced comparison is an isomorphism in all those degrees, without assuming p-flatness of P_X. Also H^0(P_X)=H^0(X_E)=E is p-torsionfree, so
    H^-1(X_E tensor^L Z/p^N)=0,
    H^-1(P_X tensor^L Z/p^N)=G/p^N G.
At the original M=5 and25 precisions this last group is precisely G, because p kills it at v=1,5,2. Thus the exact failure persists at finite precision, but not in nonnegative cohomology. This argument corrects the possible mistaken inference from AP186 that its nonzero negative total-cofiber group itself obstructs lifting a specified degree-one cohomology class.

For clarity on what the positive statement means: on this actual grade every compatible pair of degree-q classes on F,E0, q>=0, can be supplied with a homotopy of its restrictions and has a raw class lift. If a matching cochain homotopy is specified, the class of that triple is an element of H^q(P_X) and the displayed theorem gives its unique preimage in H^q(X_E). This is just the long exact sequence for a homotopy pullback followed by the proved isomorphism; it neither asserts a multiplicative split nor gives an arbitrary simultaneous system of higher homotopies. On the mapping space out of the free B[-q] (or (B/p^N)[-q] in the reduced category), the comparison induces isomorphisms on homotopy groups pi_i for 0<=i<=q (including the pointed component group), and its first failure is at pi_(q+1)=H^-1, exactly G/p^N. In particular for q=1 it preserves the class and the first homotopy group, but not the next one.

The same proof tensors with a finite free B-module placed in degree zero: finite homotopy limits and cofibers commute with that tensor, and the B-flatness gives the same cohomology result with G tensored by that module. It also applies on any actual trivializing frame where the coefficient comparison is proved to be of precisely this form. It does not assert such a frame or tensor formula for a separately specified filtered gauge over the conductor square. In particular the actual finite F-gauge from AP171 and its original non-strict supported mapping spectrum cannot be assumed constant simply because their generic fibers have finite rank.

## 2. A precise simultaneous-fiber interface

Here is the useful algebraic consequence for E's actual task. This is a **conditional interface with exact hypotheses**, not an evaluation of either of the original marked cup homotopies.

Suppose a diagram of scalar or free-base-coefficient first-grade comparisons as in section 1 is actually supplied, with complexes X,Y_1,Y_2 at every vertex, and the genuine cochain maps f=(f_1,f_2):X->Y_1+Y_2, including their compatibility homotopies with the comparison square. Normalize target shifts as part of this hypothesis: here X and Y_i denote the already shifted complexes for which the cohomology properties of section 1 hold at the degrees stated. In particular this lemma is NOT a justification for shifting the two original marked targets arbitrarily to make the hypothesis hold. Write J=fib(f), use actual homotopy limits, and P_X,P_Y,P_J for the pullbacks over F,E0,F0. Finite limits commute, so P_J=fib(P_X->P_Y). Write G_X=H^-1(P_X) and G_Y=H^-1(P_Y1)+H^-1(P_Y2), with H^-1(X_E)=H^-1(Y_E)=0. Then the long exact sequences give
    H^j(J_E) -> H^j(P_J) is an isomorphism for j>=1.
Indeed H^j of a fiber is an extension of the cokernel in H^(j-1) of its map by the kernel in H^j. All these terms are nonnegative for j>=1, and the comparison is natural on them.

There is also an exact first correction:
    0 -> coker(G_X -> G_Y) -> H^0(P_J) -> H^0(J_E) -> 0.
In fact the natural comparison H^0(J_E)->H^0(P_J) is a section of the last arrow. To verify, identify H^0(J_E) with the kernel of H^0(X_E)->H^0(Y_E), since H^-1(Y_E)=0. The comparison identifies that kernel with the corresponding one for P_X,P_Y. Apply exactness at H^0(P_J); the extra term on the left is precisely the cokernel of the induced negative-degree map. Naturality of the maps from the fibers to X proves the section identity. This is a cohomology-module decomposition, not a splitting of the derived comparison or a multiplicative operation.

Both conclusions apply after the actual finite p^N derived reduction if the stated coefficient comparison is verified there, with the exact G_X,G_Y of section 1 (and the actual induced maps on them). Consequently in this particular degree range a degree-one simultaneous marked *class together with both homotopies* on the conductor pullback can be lifted as a class of the joint fiber, and its next homotopy group contains the precise additional coker term. Determining the two maps on the genuine negative AQ groups, with the actual cup target shifts, is the required additional computation; replacing them by two unrelated vanishing tests loses the joint cokernel. This is a concrete typed first-grade target for AKS36/E-037. The actual original theta/source mapping complexes and cup morphisms are not identified by the preceding scalar comparison, so the hypotheses of this interface for the real marked problem remain to be verified.

## 3. Distinct from the total Cartier support lift

Use AP177's ambient ordinary transfer and AP181's full single total Cartier equation F=b^M f on its blowup chart; that is a different logification from the relative row monoids in AP186. The results here concern the **actual literal two-root conductor square** with its inherited prelog structures and the fixed relative prism. They demonstrate that a complete filtered-excision theorem for that square is false even for its scalar first grade, and that positive-degree class comparison on that grade is nevertheless possible. They do not prove any cartesian comparison for the original total-Cartier log-supported spectra. To lift the genuine ambient map, one must still compare the actual scalar/higher coefficient and its two genuine endpoints through the full total support, retain the two given cup maps and their secondary nullhomotopies, and check the target shifts and coefficient hypotheses of the above interface if using it. AP176's actual mixed Bockstein, AKS38's product correction and A240/AKS40 thick-unit tests remain binding. The actual animated saturation AP187 must not be replaced by discrete F0. RA192 already supplies the full saturated row system. Neither a whole-residue section (AP185) nor an arbitrary multiplicative inverse of the ordinary conductor is introduced.

All claims in this note are exact cohomological deductions from AP186–187 and the first two KY conjugate stages (their precise hypotheses and page inspections are recorded there); the finite-level assertion uses the actual derived reduction exact sequence. No additional reference, computation of prismatic stacks, global higher class construction, scalar digit or independent degree lower bound. No gate promotion.
