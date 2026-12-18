# Composite branch prices must account for actual primitive control kernels

There are two different costs in replacing a whole Cartesian root coefficient by a selected normalized branch. The Apéry index controls normalization **within the chosen generic branch**. A noncoprime projection can separately change a true constraint kernel or primitive output, even when the selected scalar branch is already integrally normal. The following exact sequence, conductor bound and marked examples identify the missing cost.

## 1. Projection onto a branch and the actual kernel defect

Let \(S\) be a finite flat Cartesian root coefficient over \(A=\mathbf Z_p\), with generic algebra a product of fields. Fix one branch and let \(\beta:S\to T\) be its actual coefficient image before normalization. On a \(p\)-torsion-free finite marked module \(D\), write \(D_{\rm off}\) for the intersection with the kernel of the selected generic projection, and \(D_i=D/D_{\rm off}\) for its actual projected lattice; likewise \(V,W\). Consider actual \(S\)-linear maps \(A_0:D\to V\), \(P:D\to W\) and \(K=\ker A_0\). Let \(K_i=\ker(A_{0,i}:D_i\to V_i)\) use the actual projected marked spaces. Then
\[
                 K_i/\beta K \ \simeq\
                    \frac{A_0(D)\cap V_{\rm off}}{A_0(D_{\rm off})}.      \tag{1}
\]
Indeed lift a branch kernel point to \(d\in D\) with \(A_0d\in V_{\rm off}\); send it to that value. Changing the lift changes its value by \(A_0(D_{\rm off})\); a zero class is exactly a lift differing from an actual kernel point by an off-branch point. This gives both directions. In the free case \(D_{\rm off}=I D,\ V_{\rm off}=I V\), \(I=\ker\beta\), so (1) is \(\operatorname{Tor}_1^S(T,\operatorname{coker}A_0)\) by the actual short exact sequence through \(A_0(D)\). Generic branch projection is flat, so (1) is finite \(p\)-torsion; it is not a generic rank drop within the chosen branch.

The true primitive-output discrepancy
\[
                      \Delta_P=P_i(K_i)/\beta(PK)
\]
is the corresponding quotient of (1), not necessarily the whole Tor group. In their common saturated output on that branch there is an exact sequence
\[
  0\longrightarrow\Delta_P
     \longrightarrow \operatorname{Sat}(P_i K_i)/\beta(PK)
     \longrightarrow \operatorname{Sat}(P_i K_i)/P_i(K_i)
     \longrightarrow0 .
\]
Thus the two output prices differ in total by exactly \(\ell_A\Delta_P\), and the layer-array difference has that same weighted \(\ell^1\) mass because each layer of a quotient is bounded by the corresponding original layer. This distinguishes “form the actual kernel then project” from “project the maps and recompute”. It requires actual marked projections and does not replace the lost other generic branches by a torsion correction.

## 2. A scalar upper bound that sees branch gluing, not just Apéry normalization

Let \(T_i\) be the images of \(S\) on all generic branches and \(e_i\) the corresponding generic idempotents. The branch gluing ideal is
\[
          \mathfrak c_i=\{t\in T_i:e_i t\in S\}\subset T_i .
\]
It is not the conductor of the single semigroup branch in its normalization. The finite quotient \(T_i/\mathfrak c_i\) is precisely the image of \(e_i T_i\) in the joint branch quotient \((\bigoplus T_j)/S\). For a genuine \(p\)-saturated source \(D\subset S^d\) and \(p\)-torsion-free target, \(K\) is \(p\)-saturated in \(S^d\). The actual branch-saturated shadow \(K_i^{\rm sat}=K_{i,\mathrm{gen}}\cap T_i^d\) then satisfies
\[
              K_i^{\rm sat}\cap\mathfrak c_i T_i^d\ \subset\ \beta K .
\]
Indeed a vector on the left can be extended by zero at the other branches as a vector of \(S^d\) and belongs to the rational kernel; saturation puts it in \(K\). Thus the branch kernel/output discrepancies above (or the comparison to that branch-saturated kernel, when the corresponding maps are actual there) are subquotients of \((T_i/\mathfrak c_i)^d\), level by level. This gives a useful *joint* scalar budget even when the individual branch maps appear primitive. No claim of flatness of a chosen branch projection is used.

For comparison **within** the same selected branch, now normalize \(T\subset R_L\) and put \(Q=R_L/T\), the actual Apéry quotient. A marked saturated lattice in \(T^r\) enlarges on intersecting its fixed rational space with \(R_L^r\) by a subgroup of \(Q^r\). Suppose the declared maps are actual on these enlarged lattices. The actual image, actual primitive output and projected image enlarge by quotients of the source enlargement; the bordered saturation and its projection enlarge by subgroups/quotients of the marked target enlargement, and the primitive saturation uses just \(W\). Thus an individual primitive price array changes in weighted \(\ell^1\) by at most
\[
               (\log p)(d+w)\,\ell_A(Q),
\]
before the common rank normalization, with \(d+v+w\) for the bordered/relative arrays (ambient generic dimensions over the chosen branch). The kernel and cokernel of the map between old and new charge groups are controlled by the corresponding actual lattice enlargements even if the charge group map is not injective. To prove the \(\ell^1\) bound use the common image of that map, whose Smith layers are dominated on both sides; the remaining sums are exactly lengths of kernel and cokernel. The same argument retains a depth bound by the Apéry layers, not just total determinants.

On intermediate tracked images **in a fixed final generic branch**, the Apéry coordinate differences telescope. The marked-control bounds above can therefore use the summed actual composite normalization costs without counting a chosen branch twice. At a step discarding other generic branches, include (1) or the branch gluing budget in addition; the scalar semigroup bound alone cannot see it. Uniformly **tight** normalized all-prime/depth budgets for the branch Tor images and normalization changes transfer tightness of a fixed finite marked list between these stages. One uses the exact subgroup-quotient tail inequalities and the kernel/cokernel sequences, not equality of layer arrays. Summable weighted costs over a composite path are a sufficient stronger bound. Merely uniformly bounded summed costs, without their prime tails, do not imply tightness.

## 3. Actual homogeneous counterexamples and an exact parity control

**Noncoprime branch, zero scalar normalization cost.** Let \(S=R_{mN}\otimes_{R_N}R_{mN}\), with the two genuine roots \(x,y\) and \(x^m=y^m\). Choose the branch \(x=y=u\), so \(T=R_{mN}\) is already normal and its Apéry cost is zero. For \(1\le a<m\) use the actual homogeneous constraint and output
\[
                    A_0(s,t)=x^a s-y^a t,\qquad P(s,t)=t.
\]
The two source lines have the corresponding negative grades of \(x^a,y^a\), so the comparison is a grading-preserving arrow even when the root grades in the pushout differ. Write \(t=\sum_{j<m}t_j x^j\) over \(A[y]\): divisibility of \(y^at\) by \(x^a\) requires \(t_j\in y^{m-a}A[y]\) for \(j<a\) and no condition for \(j\ge a\), by reduction of each distinct basis coordinate. Hence the actual kernel output is the ideal \((x^a,y^{m-a})\). Its branch projection is \((u^{\min(a,m-a)})\); the branch-recomputed kernel has output the whole \(T\). The exact loss \(\min(a,m-a)\) can be almost half the root ratio, with **zero** scalar normalization loss. The branch gluing ideal in this example is exactly \((m u^{m-1})\): over \(A[y]\) an element supported on the diagonal branch must be an integral scalar multiple of the monic \((x^m-y^m)/(x-y)\), whose diagonal value is \(m y^{m-1}\).

One may also tensor this true control with a third root coefficient, which is flat over \(R_N\) and preserves the original kernel ideal. On a selected three-root branch write \(x=y=w^h\); the projected output is \(w^{h\min(a,m-a)}T\) and the recomputed output is \(T\). This applies even when the third root supplies the common normalized \(w\), e.g. \((2,2,4)\), so no scalar semigroup gap is present at all and the primitive defect is still real. These are counters on actual noncoprime fibers, not a claim that an untracked family of unrelated generic branch projections is one fixed all-prime global comparison.

**Parity and the full Apéry defect.** On a selected branch with semigroup \(T=A[w^\Sigma]\) and actual gap-\(d\) saturated positive line \(H=J_d(e_s+w^d e_t)\), \(J_d=T\cap w^{-d}T\), take the actual coordinate line \(T e_s\) and the auxiliary coordinate target \(T e_t\). Constrain the sum of the coordinate and parity inputs to equal \(t e_t\) and output that \(t\). The true primitive output is
\[
                       w^d J_d=T\cap w^dT \ \subset T.
\]
Indeed the first coordinate may be canceled by a true \(T\)-integer and the parity coefficient already lies in \(J_d\); no rational coefficient from the saturation has been used as a free input. Its Smith exponents in the original named target are
\[
           \max\left(0,\frac{d+s_{(j-d)\bmod L}-s_j}{L}\right),
                                  \qquad 0\le j<L.
\]
Normalizing the actual same objects gives output \(w^dR_L\). Taking indices through \(w^d J_d\subset w^dR_L\subset R_L\) yields exact old length \(d+\ell_A(T/J_d)\). Thus normalization removes **exactly** the colon defect from the marked primitive test. Equivalently \(\ell_A(T/J_d)=\#\{e\in\Sigma:e+d\notin\Sigma\}\), independent of the multiple \(L\) used as the base ramification order, by counting within each Apéry residue. At \((2,3,7)\), \(d=1\), the old primitive total is \(12\) in base units and the normalized total is one, but its old factors are **all depth one**: \(1^{30},p^{12}\). The domain \(T/J_1\) had \(1^{32},p^9,p^2\). Thus actual output translation adds one to total while removing the higher layer. Conversely, for \(d=5\) in the same branch the domain quotient is entirely first-layer (\(1^{32},p^{10}\)), but the actual primitive output has \(1^{29},p^{11},(p^2)^2\), with normalized-root total five. The invariant relation is not equality of Smith profiles: at each source residue \(j\) the two arrays are the positive and negative parts of the signed displacement \((d+s_j-s_{(j+d)\bmod L})/L\), whose sum is \(d\). This is why the true kernel-output arithmetic must not be replaced by its domain quotient. The normalization price here is an actual weighted marked control rather than the untested index of an ambient ring alone.

These facts bound what a finite composite budget must retain: actual branch maps and their relative kernel/Tor images, actual Apéry normalization inclusions, and a tight common prime/depth normalization. A choice of one normal branch with ambient index zero is not such a budget.

**Checks.** Companion `branch_control_composite_prices.py` computes the true homogeneous kernel before branch projection by integer HNF at two and three root orders, verifies its projected Smith form and the same branch recomputation, checks actual gluing-conductor indices, and computes the actual parity kernel-output over Apéry bases before and after normalization.

[Exact checker](../../computations/branch_control_composite_prices.py).
