# F0.5c-A13 — Chart-covariant q-connections, cyclic gauge reduction and central carrying cohomology

**Track:** F0.5c-A. Continues [A12](F0-5c-A12-chart-phase-central-splitting.md), base 17c7e8e8aeb76b9e414e7bbab152ef3bef92e755. **Status:** exact chart covariance of the evaluated systems via a bounded gauge correction; explicit cyclic reduction on actual finite q-Witt orders; a common modified two-direction system on good overlaps with exact curvature; a first-graded obstruction to the wild three-direction relation; actual central cyclic cohomology and its carrying connecting map; bounded restriction of the C05 class lattice. These results do NOT construct the required global Hodge/transverse map or establish GP/abc. C remains independent.

## A64. Strict graded chart covariance

Use A11–A12's actual finite q-Witt orders, n=ell^r odd, theta=tau(zeta_n), X=tau(x), b=theta-1, a=b B(X), and depleted functions D_1,D_2. Here B(X)=X/(1-X) at p=ell and B(X)=X/(1-X)-X^n/(1-X^n) elsewhere. Only use a chart where t=x^n is integral and 1-t is a unit. The root shift sigma has sigma^n=1, sigma(X)=theta X. All identities below are over the specified orders or their explicitly bounded rationalizations, not on a nilpotent jet evaluated at a nonzero rational point.

Write U=E_21,V=E_32,W=E_31, so [V,U]=W. For the lower unitriangular group, use logarithmic coordinates
$$\exp(sU+tV+wW)=1+sU+tV+(w+st/2)W.$$
Its multiplication adds s,t and adds the central term (t s'-s t')/2 to w+w'. Give U,V degree one and W degree two. Two graded automorphisms are
$$\mathcal R:(s,t,w)\mapsto(-t,-s,-w),\qquad
\mathcal I:(s,t,w)\mapsto(s+t,-t,-w).$$
They satisfy the S_3 relations exactly (their degree-one matrices have determinant -1 and product of order three). Both commute with the grading dilation by (l,l,l²) for any scalar l, without division by l.

The first-chart connection A=1+aU+bV and normalized transport G=1-D_1 U-D_2 W of A56 transform as follows:
$$
\begin{aligned}
\mathcal R(A)&=1-bU-aV+abW,&\mathcal R(G)&=1+D_1 V+D_2 W,\\
\mathcal I(A)&=1+(a+b)U-bV-b^2W/2,&\mathcal I(G)&=1-D_1 U+D_2 W.
\end{aligned}
$$
In each row the functions are evaluated at the corresponding transported root. Reflection gives exactly A62's reflection matrix. Inversion differs from A62's original inversion matrix by the central term -b²/2. This discrepancy must not be dropped: an attempted nongraded automorphism sending V to U-V+(b/2)W instead would square to V-bW, not the identity.

**Theorem A64.** The original inversion system is isomorphic to the corrected system by the constant gauge C=1+(b/2)U. Indeed C^{-1} A_inv C=mathcal I(A), and G_inv commutes with C. Write l=[p]_theta and D_l=diag(1,l,l²). On raised arguments the gauge C' is 1+(lb/2)U, so D_l C=C' D_l. The raw Frobenius comparison F=D_l G therefore intertwines the gauge, also when l vanishes. At odd finite primes this is an integral isometry in the given max lattice norms; at 2 both directions cost at most a factor 2.

There is an actual linear realization of this graded chart covariance: use the four-coordinate space (1,s,t,2w), with left multiplication by the element (a,b,c) in the doubled-center coordinates represented by
$$\begin{pmatrix}1&0&0&0\\a&1&0&0\\b&0&1&0\\c&b&-a&1\end{pmatrix}.$$
This faithful group representation is integral even at 2. The graded automorphisms are the displayed integral linear substitutions on the last three coordinates and fix the first. The grading modification is diag(1,l,l,l²). These formulas verify the representation and its compatibility with chart maps by multiplication; in particular this realization is not an assertion that the rank-three standard representation itself admits all these constant linear conjugations.

Use the actual coherent field chart automorphisms of A60. Over the labeled chart copies of the evaluated coefficient ring, let a group element act by its coefficient pullback and the corresponding graded automorphism above, using consistent pullback composition. Transport the shift by conjugation and the matrix coefficients by this combined action. This defines a strictly S_3-equivariant family of group-valued q-connections, or the four-coordinate linear realization, with exact cocycle law and the indicated gauge identification of the original inversion. The three basic systems are exactly the verified matrices. All six chart copies are obtained by the action; their admissible domains are transported along it. Compatibility with coefficient tower maps follows from A59–60 and these universal formulas. This is genuine **chart covariance**. It is not yet a flat connection for the three different shifts acting simultaneously in one fixed arithmetic fiber, or descent to the full finite Heisenberg group. Those stronger conditions have separate tests below. The coefficient chart action here is over the cyclotomic bases as in A60; we do not claim compatibility with every cyclotomic splitting over Q.

## A65. An explicit bounded cyclic gauge on the actual orders

For any element B of the actual coefficient order and its finite shift sigma, use rational operators
$$\operatorname{av}=\frac1n\sum_{j=0}^{n-1}\sigma^j,\qquad
\mathcal H=\frac1n\sum_{j=0}^{n-1}\left(j-\frac{n-1}{2}\right)\sigma^j.$$
The coefficients in the numerator of H are integers since n is odd. They satisfy
$$(\sigma-1)\mathcal H=\mathcal H(\sigma-1)=1-\operatorname{av},\qquad
\operatorname{av}\mathcal H=0.$$
These identities follow by shifting the cyclic sum. At finite places both operator norms are at most |n|_p^{-1} on the actual orders (automorphisms preserve their lattices), not just on the ghost product.

Set
$$k=b\mathcal H B,\quad j=b^2\mathcal H^2 B,\qquad
K=1+kU+jW.$$
The letter j here is a scalar coefficient, not a ghost index. Then
$$\boxed{\sigma(K)^{-1} A K=\bar A=1+b\operatorname{av}(B)U+bV.}$$
Indeed in raw unitriangular multiplication the two altered entries are a+k-sigma(k) and bk+j-sigma(j); the identities for H give respectively b av(B) and zero. The gauge and its inverse have norm at most |n|_p^{-2}; it is integral outside ell. The same holds for the actual saturated central eigenlattices, since coefficient multiplication preserves them. At infinity on the single small chart t<=1/2, all orbit values of B are O(n), by |x|<=2^{-1/n} and the geometric-series bound. The sums defining H and H² give O(n²), O(n³) for their evaluated values, so the gauge has log-positive cost O(log n) there. This is a single-chart estimate, not the simultaneous global norm.

There is an especially useful exact reduction of the normalized Frobenius. Put B'=B(X^p) with the same subtraction convention. Define K'=1+b H(B')U+b² H²(B')W in the original coefficient order after allowing n denominators. The actual gauge evaluated at (theta^p,X^p) satisfies
$$K(\theta^p,X^p)D_l=D_lK'$$
by the grading powers; this equality does not divide by l. We apply H in the same original shift, which takes X^p to theta^p X^p. In terms of the two identities of A56,
$$\Delta D_1=b(B-B'),\quad \Delta D_2=bD_1,\qquad \Delta=\sigma-1.$$
Hence
$$k-k'=D_1-\operatorname{av}D_1,\quad
j-j'=b\mathcal H D_1=D_2-\operatorname{av}D_2.$$
Since all these gauges lie in the same abelian subgroup generated by U,W, the normalized comparison in the reduced gauge is exactly
$$\boxed{(K')^{-1}G K=1-\operatorname{av}(D_1)U-\operatorname{av}(D_2)W.}$$
This formula is over the actual rationalized order. On any noncollapsed ghost, let d>1 be the order of theta. At p different from ell, d=n and the coefficient sums omit n-multiples. At p=ell, d is a positive power of p and the sums omit p-multiples. In both cases the orbit average of every allowed monomial vanishes. The rational periodic approximants of A56 have invariant denominators, so averaging annihilates their limits too. Thus the boxed comparison is the identity on the noncollapsed quotient. On the collapsed ghosts b=0, K=K'=1 and the original depleted functions remain. Reflection and inversion have the same statement via A64, including its constant gauge.

**Consequence.** The normalized matrices in each single noncollapsed cyclic direction are removable by a bounded rational gauge, leaving the graded modification. The constant residues of the connection are not removed. In particular at any noncollapsed ghost the degree-one part of the full cyclic holonomy has V coefficient nb in the first chart. No change of unipotent gauge can make this cyclic holonomy the identity (the n-step product is conjugated and has the same abelianized residue). Thus no finite-group flat descent of the original cyclic systems, with sigma^n=1 as horizontal action, is possible. This is not a no-go result for logarithmic or infinite-path objects that retain monodromy. Nor do we infer that the nonabelian coefficient torsor itself is split.

## A66. Actual mixed-chart curvature and the wild residue obstruction

Work on a good overlap where u=a/c and v=b/c are units and 1-u=v is a unit. All three charts then have the integral denominators needed above. Use the independent shifts S,T of A47, acting on the two roots X,Y, respectively, and their lifts to the central coefficient field. Set a_x=bB(X), a_y=bB(Y). On the common rank-three module the original first and reflection systems have matrices
$$A_x=1+a_x U+bV,\qquad A_y=1-bU-a_y V+ba_y W.$$
Here S fixes the Y coefficients and T fixes the X coefficients. For the actual semilinear horizontal operators \widehat S=A_x^{-1}S, \widehat T=A_y^{-1}T the commutator is
$$\widehat S\widehat T(\widehat T\widehat S)^{-1}
=(1+(a_x a_y-b^2)W)\,Z.$$
This follows by multiplying the two lower unitriangular matrices and using ST=ZTS, since Z fixes their coefficients. The extra central factor need not be invariant under S,T. It cannot be declared the central action of a finite flat Heisenberg module. It is a mixed curvature of this common-frame proposal.

There is an exact modified common comparison. Reduce each leg by A65 and its reflected gauge, with K_x=1+k_x U+j_x W and K_y=1-k_y V-j_y W. Put K_tot=K_x K_y and
$$A_x^*=S(K_{\rm tot})\bar A_xK_{\rm tot}^{-1},\quad
A_y^*=T(K_{\rm tot})\bar A_yK_{\rm tot}^{-1},$$
where
$$\bar A_x=1+\bar a_x U+bV,\quad
\bar A_y=1-bU-\bar a_y V+b\bar a_y W,\quad
\bar a_x=b\operatorname{av}_S B(X),\quad\bar a_y=b\operatorname{av}_T B(Y).$$
These are explicit central corrections of the original two matrices: they have the identical abelianized entries, because each shift fixes the other gauge's coefficients. They are individually gauge-isomorphic to the original cyclic systems by comparison to their reduced frames. In particular this is a **modified** common two-direction system, not a claim that the original two matrices were simultaneously gauge equivalent to the constants. The entries of K_tot and its inverse have denominators at most n² (the cross term is a product of the two weight-one coefficients, each with denominator n). Hence the central corrections and the gauge comparison maps have bounded finite loss O(log n) at ell, and are integral away from ell. A convenient explicit bound on the norm of the corrected matrices is |n|_p^{-5} (multiply the two gauge norms and the average bound); no full inverse graded modification is omitted from the Frobenius cost. On noncollapsed ghosts the reduced normalized Frobenius is the identity for both legs by A65, and their constant residues are invariant under the normalized raised substitution: at tame primes the averages are zero; at wild primes the root order d is divided by p while X is raised to p, leaving X^d unchanged. Thus the two-direction comparison in this reduced frame is compatible with the un-divided grading dilation and its A57 quotient costs. This statement concerns the local noncollapsed overlap, not a simultaneous all-place descent.

The corrected central commutator, in the reduced frame, is
$$Z(1+b^2(\bar B_x\bar B_y-1)W).$$
It is invariant under both shifts since the averages are over independent directions. At p different from ell, the root order is n and averaging the subtracted B gives zero: use sum_{j mod n} X theta^j/(1-X theta^j)=n X^n/(1-X^n). At p=ell on a noncollapsed ghost of order d=p^s, the ghost argument satisfies X^d=u, Y^d=v (because d=p^{r-k+i} in ghost i). Therefore
$$\bar B_x=u/v,\qquad \bar B_y=v/u.$$
The extra curvature in the reduced common frame is consequently -b² W at tame primes and **zero at the wild noncollapsed ghosts**. This exact cancellation uses the actual additive relation; it would not follow from independent local valuations.

At tame good overlaps, b is a unit. The operation
$$b^{-2}(Z^{-1}[\widehat S^*,\widehat T^*]-1)=-W$$
in the reduced frame is integral, nonzero, of max operator norm one, and shifts the first filtration layer to the third. Here the semilinear operators are conjugated by the common K_tot, and the coefficient Z is the actual central action (it fixes K_tot). The raw commutator retains that action. The extracted nilpotent factor is universal, however: the same connection curvature occurs if the two coefficient shifts commute. We do not identify this factor with a new arithmetic regulator into a Hodge line. At the wild overlap it vanishes, so this particular normalized curvature cannot supply a common nonzero comparison across all places.

### Three-direction test

The inversion shift on E is S^{-1}T^{-1}; on L a choice of its lift can differ by a central power, which has no effect on the unipotent first-graded residue. The corrected inversion connection reduces via A65 and I to first-graded vector (b(1+\bar B_i),-b), where B_i is evaluated at X^{-1}. If the inverse product of the first two averaged horizontal directions supplied this third leg up to a central matrix factor, the required vector would be (b(1-\bar B_x),b(\bar B_y-1)). This follows from multiplying the two inverse semilinear operators, since their averaged matrices are invariant under the other coefficient shift. At tame primes all averages vanish. The third corrected matrix then differs from the inverse product by exactly -b² W/2, the central BCH correction of A64; the three directions can be represented in the common reduced frame with this explicit central relation and nontrivial cyclic holonomy. At a wild noncollapsed ghost, \bar B_i=-1/v and the difference of the two first-graded vectors is
$$\boxed{(-b,-b\,v/u).}$$
It is nonzero. In particular there is no repair of this relation by **only central corrections**. The first-graded residue is unchanged by periodic unipotent gauges, by telescoping the degree-one difference over n shifts. Thus the obstruction persists in this proposed simultaneous finite cyclic connection model with the fixed graded identifications. It does not exclude adding a new degree-one logarithmic modification or a more general relative category. The strict S_3 chart covariance of A64 remains valid; it is not the same condition as the inverse-product relation in one fiber.

### Archimedean obstruction to naive simultaneous small gauges

On balanced triples with u,v bounded away from 0, both orbit gauges have polynomial bounds in n as in A65. On unbalanced triples they do not have a uniform small-frame estimate. In particular fix n and take a=c-1,b_integer=1 with c tending to infinity along primitive triples. In the first root orbit with x=u^(1/n) real positive, the tame B(x)=x/(1-x)-u/(1-u) has magnitude (n-1)c+O_n(1). Its orbit average is zero. Any unipotent periodic gauge reducing this first-graded coefficient to its orbit average must have first-graded coefficient k with sigma k-k=b B. The maximum absolute value of k on this orbit is at least |b B(x)|/2, of order c. For the fixed RMS orbit metric this also forces log norm at least h-O_n(1) (the maximum controls the RMS up to the fixed rank factor). Thus a simultaneous small comparison in the two fixed orbit frames cannot be inferred from the single small-chart bound. Transported metrics or a genuinely different operation are needed. This is a restricted gauge obstruction, not a statement about every filtered comparison.

## A67. The actual central cohomology and a carrying connecting operation

At p=ell use n=p^r, k>=r and the actual P=P_k, W_0=W_{k-r}(C_E), K=V^[r]W_0, Q=ker(F^[r]|_P), I=F^[r](P) of A61. Thus P/(K+Q)=I/nW_0 and K=ker(Z-1). The coefficient automorphism Z has order n. The standard periodic cochain complex computing the cyclic group cohomology of <Z> on P has alternating differentials Z-1 and N_Z=sum_{i=0}^{n-1}Z^i starting with Z-1 (the cyclic resolution follows by the two factors T-1 and sum T^i of T^n-1 in the integral group ring).

**Theorem A67.** In the actual lattices,
$$N_Z=V^{[r]}F^{[r]}\quad\text{on }P,\qquad
H^0=K,\quad H^{2j+1}=Q/(Z-1)P,\quad H^{2j+2}=W_0/I\quad(j\ge0).$$
Indeed on the generic lower ghosts Z is the identity and N_Z=n, while it vanishes on all higher ghosts. The same ghost action holds for V^[r]F^[r]; injectivity of the actual ghost embedding proves the identity. Its kernel is Q, and its image V^[r]I. This gives the formulas. The two positive-parity modules have equal length
$$\boxed{\operatorname{length}(W_0/I)
=r\,\operatorname{rank}W_0-\operatorname{length}(I/nW_0),}$$
by A61's determinant computation (TS is an automorphism so the image of D equals that of Z-1). Both are killed by n. On the noncollapsed Q alone the cyclic complex has zero even cohomology and odd cohomology Q/(Z-1)Q. The inverse of Z-1 on Q after rationalization has norm at most n by the explicit A57 polynomial, giving a contracting homotopy of that rational periodic complex with this operator bound. At p different from ell, Z-1 is an integral unit and all cohomology is zero.

There is a concrete central-sensitive connecting map of finite lattices:
$$\boxed{I/nW_0\ \longrightarrow\ Q/(Z-1)Q,\qquad [w]\longmapsto[(Z-1)\tilde w],}$$
where \tilde w is any lift to P of w in I. A change of lift changes its image by (Z-1)Q, and replacing w by w+nz changes the lift by an element of K up to Q. Its kernel is zero since (Z-1)tilde w in (Z-1)Q implies tilde w in K+Q. Its cokernel is H^1(<Z>,P). This is exactly the connecting morphism from the central-invariant carrying quotient P/(K+Q) in the short exact sequence with K⊕Q, using that (Z-1)P is contained in Q. In the split first-stage model k=r=1, A61 gives I as the inverse image of the image of absolute Frobenius on C_E/p. Then H^1(P) identifies with its kernel and H^2(P) with its additive cokernel, by the first-stage graph description: under the split eigenlattice identification, Q consists of top-ghost elements whose reductions are in the kernel of Frobenius, and (Z-1)P is precisely the top ideal generated by zeta_p-1. Thus the derived carrying comparison recovers these actual Frobenius defect spaces, not merely their equal dimensions. No corresponding formula for all nonsplit higher stages is assumed.

This is a nontrivial integral derived operation if the carrying quotient is nonzero, but it takes values in p-primary torsion. After rationalization the noncollapsed central-character cohomology vanishes. More generally, over characteristic zero a finite group has exact invariants by averaging; the nontrivial central-character part has no invariant image in a central-trivial target. The explicit local carrying sequence does not overcome this restriction. A proposed nonzero Hodge regulator must use a genuinely relative operation, not simply take the ordinary derived central invariants.

## A68. Cross-track transfer of the independent Eisenstein class lattice

The main-branch [CB1–4 audit at 99b0b0f](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/99b0b0fd3277c1ee7b338f20111596b2ce9e2195/research/grh-comparison/03-C05-audit-and-lattice-bridge.md) refines C05's independently normalized class lattice. We use only its class-lattice formulation, not any unproved real-regulator estimate. The following comparison applies to any such indexed rational class space.

Let U be the finite-dimensional rational indexed coefficient space, with injective class maps at every coefficient prime nu into the direct sum of rational Galois cohomologies H^1(Q,V_nu), and actual integral lattices obtained from integral coefficient representations T_nu. Define Lambda_nu as the inverse image of the image of integral cohomology. Pull the classes to the Galois field L_n of A47 and define Lambda_nu^L by the same inverse-image condition there. Write d=[L_n:Q]=phi(n)n³.

**Lemma.** One has
$$\boxed{\Lambda_\nu\subseteq\Lambda_\nu^L\subseteq d^{-1}\Lambda_\nu.}$$
The rank of the pulled-back indexed space is unchanged. Restriction and corestriction of Galois cohomology carry integral classes into integral classes, and cor res = d on rational cohomology. This proves both inclusions and injectivity of restriction (over Q_nu the scalar d is nonzero). These transfer identities follow from the finite-index coinduction trace and Shapiro isomorphism; equivalently the ordinary restriction-corestriction theorem, e.g. A. Snowden, *Group cohomology*, Proposition 6.2, https://websites.umich.edu/~asnowden/teaching/2019/776/cft-07.pdf, whose stated group-cohomology identity was checked; the same finite-coset cochain formula applies to continuous Galois cohomology and preserves the indicated integral coefficients. For the relative central step L_n/E_n the identical bound has d replaced by n.

Intersecting at all coefficient primes gives the global coefficient-lattice inclusions Lambda⊂Lambda^L⊂d^{-1}Lambda and reverse positive finite operator cost at most log d<=4 log n in the fixed CB2 coefficient norm. There is no new coefficient-space rank and no worse minimum quotient slope: for a rational quotient the image of the smaller lattice is a sublattice of the image of the larger one, with the same quotient metric. The determinant degree increase per rank is at most log d. In particular the central restriction alone has finite comparison cost at most log n, independent of contact depths.

This provides an actual quantitative way to bring C05's base classes to the tower. It does **not** identify their real or integral filtered realization with the cyclic module. Restricted rational-base classes are invariant under the deck group; multiplying by a nontrivial central-character coefficient cannot give a nonzero invariant output without another compensating character or genuinely relative correspondence. Ordinary restriction and trace cannot create new independent regulator directions, and the rank of the real regulator is not made nondegenerate by the coefficient-lattice estimate. The main CB3 real-regulator dimension restriction and CB4 matching Hodge-covolume obligation remain binding. We keep C's research priority and independent branch unchanged; neither CB2 nor the lemma gives an independently negative Hodge-height main term.

## A69. Exact remaining work

1. A64 gives coherent chart covariance of the original systems up to an explicit constant gauge. A65 reduces each individual noncollapsed cyclic regulator with bounded denominators. A66 gives a modified common overlap and explicit central curvature, but the wild third-leg first-graded mismatch rules out gluing all three by central corrections alone. Construct an actual new degree-one logarithmic modification compatible with the finite tower and relative Bloch boundary.
2. A67 gives the exact integral carrying connecting map and identifies the collapsed/central cohomology. These classes are torsion; a characteristic-zero relative regulator must not factor through ordinary central invariants. Seek a genuinely relative filtered operation that interacts with the independent Eisenstein/elliptic directions of C05, and whose nonzero image is an actual Hodge/transverse class. Do not equate the universal curvature matrix W with such an image.
3. A68 provides a finite restriction bound in the coefficient metric. An independent real metric and integral bad-fiber filtration comparison, and the matching negative Hodge-height/short-column estimates of route D, are still absent. The unbalanced orbit obstruction and the wild curvature cancellation are essential tests for proposed globalizations. No epsilon-height theorem is proved.

## Verification

Run [check_cyclic_gluing.py](../computations/check_cyclic_gluing.py). Actually executed with Python 3.13.5, SymPy 1.14.0: exact symbolic graded chart, gauge and curvature identities, 1,452 noncollapsed finite-field orbit gauge/Frobenius cases, 82 split good-overlap curvature and first-graded comparison cases, and 120 exact ghost determinant/central cohomology length checks. The finite-field tests use characteristic distinct from the auxiliary and Frobenius primes; they test exact root-of-unity rational identities, not actual nonsplit wild lattices by sampling. The actual integral cohomology and carrying arguments are proved using A61, and the explicit chart identities hold over the indicated actual orders. SHA256 e5bc3f4260fec6b6804c72b793617f8a994874929ff0c9f5a51ba085fcb25d19. No independent review or Lean verification. No global positivity or GP/abc proof.
