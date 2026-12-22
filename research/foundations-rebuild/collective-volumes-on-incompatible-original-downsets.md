# Collective determinants for three incompatible original cuts

**AP-007.25o.** A list of short vectors is not needed to control the volume of a large primitive cut. In the repeated chart of the original three complementary half-cuts, a single self-dual family of Boolean cuts works in all three coordinate systems. The three resulting subspaces cannot be disintegrated together as scalar events. Nevertheless their collective determinants, and the prime losses of their actual integral maps, admit a common comparison. The error in the real log squared determinant is at most \((\log(2/\sqrt3))/\sqrt N\) per packed coordinate and per factor on the lower side. This concerns the fixed symmetric chart metric, not an arbitrary absolute degree.

## 1. Three original cuts and a common Boolean rule

In the [original complementary triple](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), the three physical cuts have directions \(e_1,e_2,e_1+e_2\) in one integral chart. This identifies the maps themselves: the third cut is the graph of the map obtained from its two complementary projections. On \(N\ge1\) disjoint copies use the product of those marked maps. Their independent products and inverse identities are valid at every depth by [the primitive product formula](primitive-products-at-every-depth.md#1-statement). Denote the finite coefficient lattice by \(E=(\mathbb Z^2)^{\otimes N}\), its ordinary rank by \(D=2^N\), and the half-rank by \(r=D/2\). These ordinary ranks and lengths give the values in one packed physical row upon multiplication by \(D^{-1}\).

Let \(\mathcal D\) be a downset of subsets of \([N]\): it contains every subset of each element it contains. The indices in \(S\in\mathcal D\) are the sites left free. For each of the three native directions \(i\), let \(V_i(\mathcal D)\) be the sum, over \(S\in\mathcal D\), of the primitive products with the whole site lattice on \(S\) and its original \(i\)-th half-cut on the other sites. In the integral tensor basis using the \(i\)-th line and either of its original complementary lines at each site, this is **exactly** the span of the basis words with free-site masks in \(\mathcal D\): expanding a whole site only introduces subsets of the indicated mask. This description is valid integrally and at each prime-power depth. In particular these are primitive subobjects retaining the original marks, not independently selected representatives of equal rank. They are finite expressions of joins and products of the given half-cuts, of the type allowed by [the lattice-expression calculus](scalar-disintegration-from-residue-ranks.md#5-matrices-equations-and-nonlinear-scores).

Assume that \(\mathcal D\) is self-dual, in the sense that exactly one of \(S,S^c\) belongs to \(\mathcal D\), for each \(S\subseteq[N]\). For example take odd \(N\) and allow at most \((N-1)/2\) free sites. Write \(V_i=V_i(\mathcal D)\). In the common tensor basis of the original directions \(i,j\), the coordinate sets of \(V_i,V_j\) are \(\mathcal D\) and \(\{S^c:S\in\mathcal D\}\). Thus
\[
 V_i\oplus V_j=E\qquad(i\ne j),
 \tag{1}
\]
as a primitive sum with the actual inclusion maps. All three are nonzero and of half-rank. They are genuinely incompatible as a simultaneous scalar calculation: scalar events of mass \(1/2\) with pairwise intersection mass zero cannot occur in a probability space of mass one. No joint scalar law of the three cuts is used below.

## 2. One fixed real metric and its collective covolumes

Put
\[
 c=2/\sqrt3,\qquad
 Q=\frac1{\sqrt3}\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
 \qquad H=Q^{\otimes N}.
\]
The three native directions have squared norm \(c\); every pair is an integral basis whose Gram determinant is one. In either such basis the Gram factorization has an upper unitriangular factor and diagonal entries \(c,c^{-1}\), in that order. In the tensor product the column of that triangular factor indexed by \(S\) is supported on subsets of \(S\). Its restriction to a downset still has determinant one, so
\[
 h(V_i(\mathcal D)):=\log\operatorname{covol}_H V_i(\mathcal D)
     =\frac{\log c}{2}\sum_{S\in\mathcal D}(N-2|S|)
     =:H_{\mathcal D}.
 \tag{2}
\]
This uses the original integral word basis of each cut; it does not assert that any one of its vectors is short. Both factors in the computation matter: the first site weight is \(c\), the other is \(c^{-1}\), and all factors refer to the same metric \(H\).

The sum in (2) is the edge boundary of the downset in the Boolean cube: an edge in direction \(j\) with both endpoints in the downset contributes \(+1\) and \(-1\), and a boundary edge contributes \(+1\) at its lower endpoint. As the sum over all masks is zero, the sum of all positive contributions is \(\tfrac D2\mathbb E|\varepsilon_1+\cdots+\varepsilon_N|\) for independent uniform signs. Hence
\[
 0\le 4H_{\mathcal D}\le D\sqrt N\,\log c .
 \tag{3}
\]
For odd \(N\) and the central majority cut \(k=(N-1)/2\), the exact value is
\[
 H_{\mathcal D}=\frac{\log c}{2}\,N\binom{N-1}{k}.
 \tag{4}
\]
In fact \((N-2j)\binom Nj=N(\binom{N-1}j-\binom{N-1}{j-1})\), so summing \(0\le j\le k\) telescopes. This central cut maximizes (2) among half-size downsets for odd \(N\), since it takes the \(D/2\) largest summands.

For comparison only, every nonzero vector of the full integral lattice has squared norm at least \(c^N\). At the next site split it into \(u,v\); its squared norm is \(c(\|u\|^2+\|v\|^2+\|u-v\|^2)/2\), and at least two of the three integral vectors are nonzero. This proves the bound by induction and a product line attains it. Thus the sum of the individual log norms of any \(r\) nonzero integral generators is at least \(rN\log c/2\), whereas their collective covolume in (3) is only \(O(D\sqrt N)\).

There is also an exact height for a **primitive quotient** within any of the three frames. For downsets \(\mathcal D_0\subseteq\mathcal D_1\) put \(F=\mathcal D_1\setminus\mathcal D_0\), \(\alpha=|F|/D>0\). The log covolume of \(V_i(\mathcal D_1)/V_i(\mathcal D_0)\) in the induced quotient metric is
\[
 \frac{\log c}{2}\sum_{S\in F}(N-2|S|).
 \tag{5}
\]
The quotient is primitive and the covolume identity follows by projecting an adapted integral basis orthogonally from the predecessor. Dividing by \(|F|\), the absolute value of (5) is at most
\[
 \frac{\log c}{2}\sqrt{2N\log(1/\alpha)}.
 \tag{6}
\]
Indeed, writing \(W=\sum_j\varepsilon_j\), Jensen's inequality gives
\(t\,\mathbb E[W\mid F]\le \log(1/\alpha)+Nt^2/2\) for \(t>0\), since \((\cosh t)^N\le \exp(Nt^2/2)\); similarly for \(-W\). Optimize in \(t\), with the full band treated directly. Thus every such band of relative rank \(\exp(-o(N))\) has quotient log covolume \(o(N)\) per retained rank. In particular this estimate does not require the quotient generators themselves to be short.

## 3. Exact arithmetic on all three original inputs

For nonzero integers \(a_1,a_2,a_3\), keep the raw image
\[
 L=a_1 V_1+a_2 V_2+a_3 V_3\ \subseteq E
\]
without taking its saturation. In the actual splitting \(E=V_1\oplus V_2\), each projection of \(V_3\) is an integral isomorphism by (1). Thus \(V_3\) is the graph of an integral isomorphism \(V_1\to V_2\), specified by the original inclusion and these two projections. Using it to identify the two coordinate lattices, the raw map has the \(2\)-row block
\[
 \begin{pmatrix}a_1&0&a_3\\0&a_2&a_3\end{pmatrix}
\]
on \(r\) copies. This is one integral presentation for all primes, not a basis selected separately at each prime. The Smith factors are \(g_1\) and \(g_2\), each repeated \(r\) times, where
\[
 g_1=\gcd(a_1,a_2,a_3),\qquad
 g_2=\gcd(a_1a_2,a_1a_3,a_2a_3)/g_1.
\]
At a prime \(p\), write \(u_p\le v_p\le w_p\) for the ordered three valuations of \(|a_i|\). The capped loss of the same raw map at depth \(h\) is exactly
\[
 e_{p,h}(L)=r\big(\min(h,u_p)+\min(h,v_p)\big).
 \tag{7}
\]
For \(a=(2,7,14)\) it is \(r\) at both \(2\) and \(7\) and zero elsewhere, at every positive depth. In one packed row these losses are each \(1/2\).

## 4. The real determinant uses the same three subspaces

Let \(P_i\) be the \(H\)-orthogonal projection to \(V_i\otimes\mathbb R\). For \(x_i>0\) put \(F(x)=\sum_i x_i P_i\). For a pair \(i,j\),
\[
 \log\det(x_iP_i+x_jP_j)
        =r\log(x_ix_j)-4H_{\mathcal D}.
 \tag{8}
\]
Indeed the map from the orthogonal direct sum of the two source spaces to \(E\otimes\mathbb R\) given by addition has Jacobian
\(\operatorname{covol}_H(E)/(\operatorname{covol}_H(V_i)\operatorname{covol}_H(V_j))
=\exp(-2H_{\mathcal D})\), by the integral identity (1) and \(\det H=1\). Take its square and insert the two scalar weights, each of multiplicity \(r\).

If \(x_i\ge x_j\ge x_k\), monotonicity of the determinant gives the lower bound from this pair. For the upper bound use \(F(x)\preceq x_i P_i+(x_j+x_k)I\). It follows that
\[
 r\log(x_ix_j)-4H_{\mathcal D}
   \ \le\ \log\det F(x)\
   \le\ r\log(x_ix_j)+r\log 6 .
 \tag{9}
\]
This is uniform in all positive prices, including ties and exponentially disparate weights. The exact lower expression is approached when the third weight tends to zero with the other two fixed.

For the price optimization, the supporting group profiles \(d\) are precisely
\[
 0\le d_i\le r,\qquad d_1+d_2+d_3=2r.
 \tag{10}
\]
Here these profiles are the convex hull of counts in actual full bases selected from the three labelled groups, not counts in three separately optimized bases. Every actual full basis satisfies (10), and the three vertices \((r,r,0),(r,0,r),(0,r,r)\) are realized by the original pair bases (1), proving equality of the convex hull. In fact every integer profile in (10) is realized: hold any \(d_1\) distinct original group-one basis columns fixed and pass to their quotient. The other two groups remain individually independent of rank \(r\) and jointly span rank \(2r-d_1\). Extending each whole group to a basis gives the two endpoint counts in group two, and basis exchanges between these bases attain every intermediate integer count. The support polytope is the same when computing \(P_i\) using an orthonormal basis of the labelled space, since a spanning change within one group does not change the feasible group counts.

For the actual scaled generators set \(x_i=z_i a_i^2\) and define
\[
 \mathcal B(d;a)=\inf_{z_i>0}
 \left(\log\det\big(\sum_i z_i a_i^2P_i\big)-\sum_i d_i\log z_i\right).
\]
Average (8) at fixed \(z\) in a mixture of the three pair profiles with mean \(d\), then take the infimum. For the other direction take \(z_i=a_i^{-2}\) and use the arithmetic–geometric mean on the eigenvalues of \(\sum P_i\), whose trace is \(3r\). Thus
\[
 2\sum_i d_i\log|a_i|-4H_{\mathcal D}
       \ \le\ \mathcal B(d;a)\
       \le\ 2\sum_i d_i\log|a_i|+D\log(3/2).
 \tag{11}
\]
The lower bound is exact at each pair profile, by setting the excluded price to tend to zero in (8). Finally \([E:L]\) divides the index of the actual scaled pair \(a_iV_i+a_jV_j\) for each pair, because that pair is contained in the raw image using all three groups. Equivalently this follows directly from (7). Average the three bounds at a profile (10). For every common depth \(h\) and every finite set of primes \(\mathcal P\) the resulting real–prime comparison is
\[
 2\sum_{p\in\mathcal P}e_{p,h}(L)\log p
          \le \mathcal B(d;a)+4H_{\mathcal D}.
 \tag{12}
\]
All ranks and costs above are in coefficient-lattice normalization. Divide by \(D\) for one physical row, and by \(ND\) for a rate per factor in that row. In this last normalization the remainder in (12) is at most \(\log c/\sqrt N\), uniformly in the prices, the allowed profile, the nonzero integer scalings, the caps, and the finite prime set. Log covolume rather than log squared determinant uses half that normalization.

A related direct quotient comparison explains where the saving occurs. Keep \(V_1\) as primitive predecessor, and let \(T_j:V_j\otimes\mathbb R\to(E/V_1)\otimes\mathbb R\) be the original quotient restriction for \(j=2,3\) with the induced metric. Both maps are integral isomorphisms on the primitive quotients and real contractions. Each has log Jacobian \(-2H_{\mathcal D}\), since \(h(E/V_1)=-H_{\mathcal D}\) while \(h(V_j)=H_{\mathcal D}\). Therefore for \(s=x_2+x_3>0\),
\[
 r\log s-4H_{\mathcal D}
 \ \le\ \log\det(x_2 T_2T_2^*+x_3 T_3T_3^*)\ \le\ r\log s .
\]
The lower bound uses concavity of \(\log\det\) after dividing by \(s\), and is exact in a one-label limit. In this grade the actual scaled raw images have index \(\gcd(a_2,a_3)^r\). This is a joint collective calculation in the same primitive quotient, not a choice of two separate metrics.

## 5. Why self-duality matters, and a stability estimate

Balanced rank alone does not give (1). With \(N=4\), take the downset
\[
 \mathcal D=\{\varnothing,1,2,3,4,12,34,13\},
\]
writing for example \(12\) for \(\{1,2\}\). It has eight elements, but admits both \(12,34\) and excludes both \(14,23\). In the actual basis of every pair of original directions, the two cuts therefore overlap in two coordinates and both miss another two. All three pairs have rank \(14\), not \(16\). This fails without changing any of the individual ranks or replacing any native direction.

The failure of self-duality also gives a quantitative estimate. For a balanced downset define \(\bar{\mathcal D}=\{S^c:S\in\mathcal D\}\) and \(\delta=|\mathcal D\cap\bar{\mathcal D}|\). There is a self-dual downset \(\mathcal D'\) at symmetric difference exactly \(\delta\), and no closer one. To construct it, keep \(\mathcal D\cap\mathcal D^*\) and discard the complement of \(\mathcal D\cup\mathcal D^*\), where \(\mathcal D^*=\{S:S^c\notin\mathcal D\}\). Both the kept set and the union are downsets. The undecided masks form a set closed under complementation. Repeatedly keep a minimal remaining mask and discard its complementary mask, which is maximal among the remaining masks. This preserves the downset property. Exactly one flip is necessary and made in each complementary pair that was originally either admitted twice or excluded twice. There are \(\delta\) such pairs by balance, so \(\delta/2\) masks are added and \(\delta/2\) removed.

The common downset \(\mathcal D\cap\mathcal D'\) supplies literal common inputs in each of the three native frames. Each input changes by \(\delta/2\) primitive coordinates in either direction from this common part. At fixed \(p,h\), the length of the raw image of the whole list thus changes by at most \(3h\delta/2\), comparing each image to the common raw image. The generic rank deficit of the unrepaired full image is also at most \(3\delta/2\). The length bound measures loss relative to the **full target**; it does not identify a deficient target with the saturated image. For the real calculation, retain \(\epsilon I\) in the covariance for \(\epsilon>0\). Orthogonal projection to the common subspace is contained as an orthogonal summand in either input projection. The difference from the common covariance is a positive update of rank at most \(3\delta/2\) and norm at most \(\sum x_i\) for each list. Comparing both determinant logs to the common one gives
\[
 \big|\log\det(\epsilon I+F_{\mathcal D}(x))
        -\log\det(\epsilon I+F_{\mathcal D'}(x))\big|
       \le \tfrac32\delta\,\log(1+(\sum_i x_i)/\epsilon).
\]
This is a fixed-metric stability statement. It does not remove a regularization from a rank-deficient list.

The finite checks used the actual product columns and the integer Gram form \((\sqrt3 Q)^{\otimes N}\). For eight weighted self-dual rules through \(N=5\), they checked 24 height identities, 80 pair/weighted determinant identities or bounds, and 2,352 finite prime-depth Smith identities. Across all 197 downsets in dimensions \(1\) through \(4\) the edge-boundary count agreed with (2); the rank-\(14\) failure above was checked in each of the three original pairs. For direct reproduction, enumerate the masks of a rule, form their columns by tensoring the indicated native line and a native complementary line, and apply Gram determinants and Smith normal form to those same columns. No nonprimitive input has been replaced by its saturation in the arithmetic tests.

**Scope.** These are real and integral comparisons on native Boolean cut expressions in a supplied symmetric coefficient metric. In particular, majority is an upper cut of a sum of the indicators of the original half-cuts. It is not asserted to be an elementary linear sum of their Gaussian magnitudes. Nor is it asserted that general rectangular cuts in [AP-007.24c](rectangular-cuts-at-one-supporting-direction.md) admit a same-witness approximation by near-self-dual Boolean downsets. The theorem supplies a collective substitute for a short-vector bound on an incompatible class, and the stability estimate specifies how good such an approximation would have to be for this method to transfer.

