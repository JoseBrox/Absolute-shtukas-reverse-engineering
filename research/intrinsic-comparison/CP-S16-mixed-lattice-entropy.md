# CP-S16-L — Joint successive-column entropy on nonsplit ordinary lattices

S-017, F0.7b post-release bridge, Main CP097 at c3d9cb0018d18d7d152a397ba505eadb15a26a94, issue #47. This is a new elementary comparison on the actual finite rational lattice model of [CP097-L](finite-rank-defect-bridge.md). It extends the successive-column estimate to arbitrary nonsplit initial subspaces, with a precise determinant-degree correction and a stronger entropy coefficient. It is not a construction of the whole released rank/filtration system. Credit Main for CP097-L and the identified source interface; the determinant/covolume, Fischer–Hadamard, and entropy duality tools are classical. No released arithmetic inequality is a premise.

Source target: Alpöge–Anonymous–Claude, project-zeros, pinned unofficial mirror [M32461:w626813](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean), [M64137:w492976/w082968](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean), [M52081:w909562](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52081.lean). The source imposes an aggregate all-prime defect bound with one feasible weight matrix and full row entropy. The initial subobjects there are elementary filtration steps satisfying additional laws. We do not identify arbitrary ordinary lattice subspaces with them.

## S16-L1. Exact volume accounting without a simultaneous splitting

Let E be a rational space of dimension d>=1 with full integral lattice L, and put any positive definite Euclidean metric on E_R. Every row product E^r has its orthogonal sum metric. Write L(W)=L^a intersect W for a rational subspace W⊂E^a and r(W)=dim(W)/d. Normalize degree relative to the ambient one-site lattice by

\[
 D(W)=-\frac{\log\operatorname{vol}L(W)-r(W)\log\operatorname{vol}L}{d}.
 \tag{L1}
\]

Here the volume on a zero space is one. When L has an orthonormal integral basis this is exactly CP097-L's degree, and D(W)<=0 by the primitive integral wedge argument. A general metric need not have this sign. The normalization is invariant under a common rescaling of the one-site metric; no new positivity axiom is being added.

Take arbitrary rational U_j⊂E, 1<=j<=r, not necessarily even rationally simultaneously coordinate, integral columns v_i∈Z^r for 1<=i<=n, and the actual successive-column diagram

\[
 S_0=\bigoplus_j U_j,\qquad
 S_i=S_{i-1}+v_iE,\qquad S_n=E^r.
\]

For each i define the actual input kernel

\[
 K_i=\{x\in E:v_i x\in S_{i-1}\}.
\]

The prescribed column masses on B=[I_r|v_1\ \cdots\ v_n] are

\[
 m_j=r(U_j),\qquad m_{r+i}=r(S_i)-r(S_{i-1})=1-r(K_i).
\]

All are in [0,1] and their sum is r. Let \(\Lambda_i=L(S_i)\), with localizations \(\Lambda_{i,p}\), and denote the actual normalized successive-column defect by

\[
 \delta_{p,i}=\frac1d\operatorname{length}_{\mathbf Z_p}
       \big(\Lambda_{i,p}/(\Lambda_{i-1,p}+v_i L_p)\big).
\]

Only finitely many primes have a nonzero contribution. This is the ordinary-lattice defect of CP097-L, not asserted to be every relative distance in the released completed systems.

For the real comparison let \(V_j=U_{j,\mathbf R}\) and \(V_{r+i}=K_{i,\mathbf R}^{\perp}\), using the given one-site metric. The linear map

\[
 F:\bigoplus_{\nu=1}^{r+n} V_\nu\longrightarrow E_{\mathbf R}^r,\qquad
 (x_\nu)_\nu\longmapsto
 \left(\sum_\nu B_{j\nu}x_\nu\right)_{j=1}^r
 \tag{L2}
\]
is an isomorphism: at stage i the map from the chosen orthogonal complement to \(S_i/S_{i-1}\) is an isomorphism. The sum of domain dimensions is rd. Denote by \(|\det F|\) the positive real volume expansion in these actual orthogonal-sum metrics.

**Theorem (exact global identity).**
\[
 \boxed{
 \sum_p\log p\sum_i\delta_{p,i}
 =\frac{\log|\det F|}{d}
   -\sum_j D(U_j)+\sum_i D(K_i).
 }
 \tag{L3}
\]

Proof. The lattice L(K_i) is primitive in L. Choose an integral complement C_i, so that L=L(K_i)⊕C_i; this is a choice only for computing the index and will not impose its possibly large basis norm on the bound. The vectors v_i C_i have rational span disjoint from S_{i-1}, and v_i L(K_i) is already in \(\Lambda_{i-1}\). Starting with \(\Lambda'_0=\Lambda_0\), define \(\Lambda'_i=\Lambda'_{i-1}+v_i C_i\). It spans S_i, and
\[
 [\Lambda_i:\Lambda'_i]
 =[\Lambda_i:\Lambda_{i-1}+v_iL]\,
   [\Lambda_{i-1}:\Lambda'_{i-1}].
\]
Indeed the second index is unchanged on adjoining the identical independent complement. Thus the product of successive indices is \([L^r:\Lambda'_n]\). Tensoring with Z_p gives the local statement, including rank-zero increments (then C_i=0).

Orthogonally project each C_i onto \(K_i^\perp\). This changes its image in the concatenated determinant of the selected initial and successive columns only by a linear combination of earlier columns; the determinant is unchanged. The projected complement lattice is the true quotient lattice of L by L(K_i), whose volume is \(\operatorname{vol}L/\operatorname{vol}L(K_i)\), by the orthogonal-volume formula on extending a primitive basis. Therefore
\[
 [L^r:\Lambda'_n]
 =|\det F|\,
 \frac{\prod_j\operatorname{vol}L(U_j)\,
       \prod_i(\operatorname{vol}L/\operatorname{vol}L(K_i))}
      {(\operatorname{vol}L)^r}.
\]
Taking logs, dividing by d, and using \(\sum_j r(U_j)+\sum_i(1-r(K_i))=r\) proves (L3). This uses a single determinant and actual quotient lattices; no primewise independent basis optimization, uncontrolled choice of integral complement, or tensor encoding of unrelated ranks. QED.

## S16-L2. One joint entropy weight, with half conditional entropy and the exact degree correction

Let \(\mathcal W(B,m)\) be the finite transportation polytope of nonnegative matrices w supported on nonzero entries of B, with row sums one and column sums m. Use \(0\log0=0\) and omit zero-mass columns. Define
\[
 \begin{split}
 C(B,w)&=\sum_{j,\nu}w_{j\nu}\log |B_{j\nu}|-\sum_{j,\nu}w_{j\nu}\log w_{j\nu},\\
 C_*(B,w)&=\sum_{j,\nu}w_{j\nu}\log |B_{j\nu}|
       +\frac12\sum_\nu m_\nu H\big((w_{j\nu}/m_\nu)_j\big),
 \end{split}
 \tag{L4}
\]
where H is ordinary finite Shannon entropy with natural logarithms. Thus \(C_* =\sum w\log |B|-\tfrac12\sum w\log w+\tfrac12\sum m_\nu\log m_\nu\). The second entropy is conditional on the column, not the row entropy of the source. All masses m are in [0,1], so \(C_*\le C\).

**Theorem (nonsplit joint estimate).** There is one \(w\in\mathcal W(B,m)\) with
\[
 \boxed{
 \sum_p\log p\sum_i\delta_{p,i}
 \ \le\
 C_*(B,w)-\sum_j D(U_j)+\sum_i D(K_i).
 }
 \tag{L5}
\]
The same w and bound control every subset of primes. It can be chosen to maximize the concave function \(C_*(B,\cdot)\) on its finite compact polytope. The maximum exists; no rationality of the maximizer is required.

Proof. Choose orthonormal bases in each V_\nu and in each row E_R of the target of F. A nonzero permutation term of the determinant of F supplies integer counts assigning each domain column to its output row block. Divide counts by d. These give a feasible matrix w with the required support and masses, since each output row block has d coordinates and V_\nu has dimension dm_\nu. Thus the polytope is nonempty even for arbitrary nonsplit U_j and K_i.

For positive real t_\nu, rescale F on each input block by t_\nu. Its determinant is \(\det F\prod_\nu t_\nu^{dm_\nu}\). The diagonal row block of its positive definite matrix \(FF^*\) after rescaling is
\[
 R_j=\sum_\nu |B_{j\nu}|^2t_\nu^2 P_{V_\nu},
\]
where P is the actual orthogonal projection in E_R. Fischer's determinant inequality gives \(\det(FF^*)\le\prod_j\det R_j\) on this rescaled matrix (or apply the positive-definite Schur complement successively). By arithmetic-geometric mean on the d eigenvalues and \(\operatorname{tr}P_{V_\nu}=dm_\nu\),
\[
 \frac{\log|\det F|}{d}
 \le \frac12\sum_j\log\left(\sum_\nu |B_{j\nu}|^2 m_\nu t_\nu^2\right)
       -\sum_\nu m_\nu\log t_\nu.                         \tag{L6}
\]
There are no empty rows of the restricted support since F is surjective.

Put \(A_{j\nu}=|B_{j\nu}|^2m_\nu\), and \(x_\nu=2\log t_\nu\). The finite log-sum-exp variational identity yields
\[
 \inf_x \left\{\sum_j\log\sum_\nu A_{j\nu}e^{x_\nu}
                         -\sum_\nu m_\nu x_\nu\right\}
 =\max_{w\in\mathcal W(B,m)}
             \sum_{j,\nu} w_{j\nu}\log(A_{j\nu}/w_{j\nu}).
 \tag{L7}
\]
For completeness, this equality includes boundary masses and forced zero entries. Let P be the product of row simplices on the positive support of A; let \(\Phi(w)=\sum w\log(A/w)\), with the continuous zero convention. For column-sum vector z in its compact feasible image define \(\phi(z)=\max_{w\in P,\ \operatorname{col}w=z}\Phi(w)\). This is finite, upper semicontinuous and concave by compactness and concavity. Its hypograph is closed convex. The point (m,\(\phi(m)+\varepsilon\)) admits a strictly separating linear functional (finite-dimensional separation, equivalently nearest-point separation). The vertical coefficient must be nonnegative because the hypograph is unbounded downwards, and strictly positive because it contains (m,\(\phi(m)\)). Normalize it to one. The separating horizontal coefficient gives x with
\(\max_w(\Phi(w)+x\cdot(\operatorname{col}w-m))\le\phi(m)+\varepsilon\).
The rowwise Gibbs identity (relative entropy against \(A_{j\nu}e^{x_\nu}/\sum A_{j\nu}e^{x_\nu}\)) evaluates the maximum as the left expression in L7. The reverse bound follows by inserting any feasible w. Let \(\varepsilon\downarrow0\). This does not assume attainment of a finite matrix-scaling vector x.

Half the right side of L7 is the maximum of \(C_*(B,w)\). Combine L6, L7 and L3. QED.

This is genuinely a joint all-prime extension of CP097-L with **arbitrary nonaligned elementary-subspace candidates**. It is not merely an improvement in the entropy estimate for an unrelated matrix: the masses of B are the actual normalized rank increments, and the degree correction refers to the actual initial and kernel lattices, not an auxiliary choice of adapted basis. If the U_j are coordinate in a common orthonormal integral basis, then the K_i are coordinate in it too, by the layerwise decomposition. All corrections vanish, giving the source-shaped estimate with the strictly sharper entropy coefficient \(C_*\) on that domain. For an arbitrary rational splitting L5 here does not replace CP097-L5's different index correction unconditionally; the two bounds can both be used on their hypotheses.

With a based integral orthonormal lattice, the kernel degrees are nonpositive and can only improve the right side. Hence one always has the simpler unconditional corrected inequality
\[
 \sum_p\log p\sum_i\delta_{p,i}\le \max_w C_*(B,w)-\sum_j D(U_j).
 \tag{L8}
\]
Consider a sequence of finite native models on one fixed column matrix with convergent masses. Suppose the normalized net correction has nonpositive limit superior and the normalized local defects converge at each prime to the proposed diagram’s defects. Pass to a convergent subsequence of supported weights; entropy is continuous there. Nonnegativity and Fatou's lemma then give the same all-prime upper bound at the limit. This does not claim that the full prime sums converge. For any finite family of such diagrams this reasoning works simultaneously, by taking a subsequence or common ultralimit; infinite families need the corresponding uniform/limit construction and the other source laws. This gives a precise sufficient condition for removing the obstruction, not an assertion that the entropy-filtration rank system has been constructed.

### Sharp necessity of the correction, and an actual nonsplit test

Keep CP097's example \(E=\mathbf Q^2,\ L=\mathbf Z^2\), U_1=Q e_1 and U_2=Q(e_1+M e_2), v_1=(1,1)^t, M>=1. Both lines are primitive, \(K_1=0\), and the actual successive index is M (absolute determinant of the four selected columns). The left side of L3 is \(\frac12\log M\). In the orthonormal metric the correction is \(\frac14\log(1+M^2)\); \(|\det F|=M/\sqrt{1+M^2}\). The only feasible weights are 1/2 on the four nonzero positions of [I|v]. Thus \(C(B,w)=2\log2\), \(C_*(B,w)=\frac12\log2\). The exact L3 accounts for the divergence, and L5 gives its valid uniform remainder. No coefficient smaller than one multiplying the correction in L5 or L8 can give a universal inequality with a bounded error as M→∞ on this fixed B and fixed masses. The stronger estimate does not eliminate the fundamental obstruction; it quantifies its exact source. The failure of the uncorrected estimate is not a counterexample to the released theorem, whose elementary step laws these subspaces do not satisfy.

For a genuinely nonsplit example where the correction helps rather than obstructs, take the three initial lines \(e_1,e_2,e_1+e_2\) in \(E=\mathbf Q^2\), with columns \(v_1=(2,1,3)^t\), \(v_2=(1,2,1)^t\). No basis of a two-dimensional vector space simultaneously splits these three different lines. Here \(K_1=0\) and \(K_2=Q(1,10)\): solve the three row conditions for \(v_2x-v_1y\in S_0\). The actual terminal index is one (also checked below). The correction in L3 is \(-\frac14\log(101/2)\), and \(|\det F|^2=101/2\). Thus the net correction can be negative even though the initial degrees are not all zero. In such a diagram L5 supplies the uncorrected numerical bound directly without any simultaneous splitting. This is not a classification of all elementary candidates.

### Number-field corollary with actual metric house bound

For a fixed number field K, take a full \(\mathcal O_K\)-lattice in a d-dimensional K-space, positive definite Hermitian/real metrics at its embeddings, K-rational initial subspaces, and columns with entries in \(\mathcal O_K\). Regard its Minkowski lattice as a full Z-lattice of dimension \(d[K:\mathbf Q]\) with orthogonal sum metric (the complex pair weights may be fixed in the usual convention). The index argument in L1 applies to the actual underlying integral lattices: use Z-basis complements of the primitive kernel lattices, not an assumption that all projective \(\mathcal O_K\)-modules are free. The normalized left side is now the sum over finite places of the local lengths weighted by \(\log N\mathfrak p/(d[K:\mathbf Q])\). Define D relative to the ambient one-site Minkowski covolume as in L1 with dimension \(d[K:\mathbf Q]\). On each row the block coefficient acts by scalar multiplication at each embedding, so its operator norm is the house \(b_{j\nu}=\max_\sigma|\sigma B_{j\nu}|\). In L6 replace the row block \( |B|^2P\) by \(B P B^*\); its trace is at most \(b_{j\nu}^2\dim V_\nu\). The same proof gives L5 with \(\log b_{j\nu}\) in L4, the actual normalized degrees, and the same column masses computed over K. Support feasibility follows from the same nonzero determinant expansion. This is an elementary field extension with explicitly charged real norms (not field-uniform small house, and not arbitrary unrelated local metrics). No separate field-specific numerical check is needed for this symbolic corollary; the tests below are rational-lattice tests.

## Scope

The result holds for actual free ordinary lattice diagrams, any positive definite Euclidean one-site metric and arbitrary integral row matrices of the successive-column shape, with the normalized degree correction and all finite primes simultaneously. It is a useful bridge from our native integral/metric comparison to the released exact entropy cost. It does NOT prove that the released rank/filtration objects have these determinant degrees, nor that noncommuting entropy-generated elementary objects admit approximations of negligible net charge. The latter is a concrete next mathematical problem; the actual source has its own global comparison mechanism, not the asserted equality of arbitrary individual Smith models. No original higher marked derived map, new abc/RH theorem, or independent kernel verification. For source audit see the companion note. Exact arithmetic checks of L3 and L6 are supplied in the checkpoint; proof of L7 and general theorem is symbolic.

**Executed verification.** [Exact checker](../../computations/support/CP-S16/check.js), [output](../../computations/support/CP-S16/output.json): 425 actual two-dimensional lattice diagrams with 2–4 rows, including 127 with at least three distinct initial lines, 2,106 successive indices by primitive wedge-minor quotient ideals versus selected-complement index telescoping, 396 primitive rank-one kernels, 425 exact determinant/projection and 425 squared volume identities, 1,700 rationally cleared weighted trace determinant inequalities, and 425 support matchings. The checker uses integer BigInt Bareiss determinants, primitive kernel generators and actual diagonal integral metrics, including metrics not orthonormal in the displayed basis. All passed. It verifies the displayed large-index counterexample through M=10^6 and the three-line nonsplit diagram. No numerical entropy optimization or inference of the general inequality by testing; L7 is proved separately. No independent Lean replay.

## Integration note

Submitted by **@JoseBrox** through Support S-017 in [PR #48](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/48), whose reviewed head was `d0f4a72555563c800b69e19759c336e85bcc71d4`. Prior project and external source credit above are retained. The standalone arithmetic replay matched the committed output byte for byte. The nonsplit identity and entropy bound concern the stated finite ordinary lattice diagrams, actual degree/house charges, and one shared weight over all primes. The conditional feasibility criterion does not build the released system or make evaluation effective.
