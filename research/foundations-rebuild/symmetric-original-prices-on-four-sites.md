# A symmetric price law for four original sites

**AP-007.26p.2.** Three adjacent name-equality tests on four original sites give two different costs in a common price ray. The actual joint image of the two outer tests imposes one deeper prime digit per marked rank-625 factor. The sum of the two true triple images, on the other hand, misses six rational directions per factor. We compute the least symmetric price slope of an integral section of any full-rank sublattice of the ordinary meet. For fixed values of the relevant integral ranks, one section attains the best ordinary prime losses at all depths in the meet, the retained raw target and the original ambient target. With just one scalar price budget, the best losses at depths two and three in the raw target can require different sections.

## 1. The source and the three comparison lattices

Use the [original two-balance chamber](rare-class-raw-loss-in-two-score-windows.md), the [integral padding construction](exact-index-for-a-two-level-original-price.md), and the [ordinary four-site frame](four-site-original-overlap-raw-frame.md). As in that frame, the selected four shared sites are physical sites \(1,2,3,4\). Test \(j\) requires equal original names at sites \(j,j+1\). The two rare names agree; after choosing this common name and the four designated names, the residual shared score lies in \([-5,5]\). On a free \(C/A\) mask with at least six genuine \(C\) sites, the running-score basis on the free \(A\) sites ends in \([-1,1]\). The six \(C\) sites therefore supply the required residual for each actual tensor term. This never changes the four designated names, their prices, or the original score tests. We use only the native \(d=2\) chart and its documented \(d=14\) companion.

Write \(V=C\oplus A\), let \(U_i\) be the three original arm lattices, and set
\[
 R=\sum_i U_i^{\otimes 2},\qquad
 H_k=\sum_i U_i^{\otimes k},\qquad P=V^{\otimes 4}.
\]
For the free target \(M_f\) of the stated mask, the retained raw target, the original ambient target, and the true joint image are
\[
 L=R\otimes P\otimes M_f,\qquad
 M=V^{\otimes 2}\otimes P\otimes M_f,\qquad
 H=R\otimes H_4\otimes M_f.
\]
Let \(J_j\subset L\) be the actual image of the single test \(j\) and \(I=J_1\cap J_2\cap J_3\) their ordinary lattice meet. In general \(H\ne I\). The common high lines are retained in the original metrics and suppressed only in this integral notation. All assertions also apply to a direct sum of these masks. Put \(m=25\,\operatorname{rk}M_f\) for one mask and sum these multiplicities for several. The ordinary frame gives \(D=\operatorname{rk}I=625m\) and
\[
 I/H\cong \mathbb Z^{f}\oplus(\mathbb Z/d)^\tau,
 \qquad f=84m,\qquad \tau=16m.
\]
Let \(I_0\) be the ordinary meet on the four-site factor \(P\), before tensoring with \(R\) and \(M_f\). In one integral frame of \(P\) the types of \((H_4,I_0)\) are
\[
 (1,1)^{498},\quad(d,d)^{27},\quad(d,1)^{16},\quad(0,d)^{47},\quad(0,1)^{37}.
\]
Here \(0\) means absence from \(H_4\), not an axis of zero length. In \(M\), the rare factor multiplies each axis by \(d^r\) with \(r=0,1\); the multiplicities are \(24\operatorname{rk}M_f,\operatorname{rk}M_f\), respectively. These are ordinary coordinates for the same target, not a change of its inherited metric.

Partition the original direct-sum source \(E\) into cells by the set \(S\subset\{1,2,3\}\) of failed tests. For weights \(\alpha_1,\alpha_2,\alpha_3\ge 0\), multiply the squared norm in cell \(S\) by \(\exp(s\sum_{j\in S}\alpha_j)\), leaving its fixed original metric otherwise unchanged. A section of a full-rank \(L'\subset I\) is an integral lattice \(X\subset E\) obtained by lifting a basis of \(L'\), so the addition map identifies \(X\) with \(L'\). Its price slope is the coefficient of \(s\) in the asymptotic log of its priced squared exterior norm. The symmetric ray below has weights \((1,\beta,1)\), \(\beta>0\). Three separate tests of individual slopes are a different constraint.

## 2. Two intermediate images

For a lattice \(N\subset P\), write \(\widetilde N=R\otimes N\otimes M_f\), with the corresponding direct sum if there are several masks. Define
\[
 K=\widetilde{H_3\otimes V+V\otimes H_3},\qquad
 K'=I\cap K,\qquad B=I\cap\widetilde{R\otimes R}.
\]
The source of \(K\) consists of the common words and the words failing only test \(1\) or only test \(3\). The source of \(R\otimes R\) is the joint source of the disjoint outer tests \(1,3\): only test \(2\) may fail. These are equalities of ordinary integer images, by the original padding applied to each term, not product descriptions of the admitted word list.

**The outer pair digit.** In the original \(c=u-dx,x,z\) frame, with \(z=x+y\), the \(A\)-parts of the arms are
\[
 X_- =\langle c,x\rangle,\qquad
 X_0=\langle u_0,w\rangle,\qquad
 X_+=\langle c,z\rangle,
 \quad u_0=c+dx,\quad w=z-x.
\]
Let \(\ell(x,z)=1\), \(\ell(z,x)=-1\), with all other coordinate pairs zero. The ordinary pair image \(R\) is the kernel of this row modulo \(d\). In the outer pair tensor frame, each separate image scales one pair coordinate, whereas the true joint image scales their common coordinate by \(d^2\). Thus, on \(I\), membership in \(B\) is the condition \(\psi\equiv0\pmod{d^2}\) for \(\psi=\ell_{12}\otimes\ell_{34}\). All of \(I\) already satisfies \(\psi\equiv0\pmod d\). This row is supported on the physical all-\(A\) mask.

The extra digit can be supplied by actual triple words. In the all-\(A\) factor take
\[
 v=u_0\otimes w\otimes w\otimes x
      -c\otimes z\otimes z\otimes x
      -c\otimes x\otimes x\otimes z.
\]
Its first three factors in the three terms belong respectively to \(X_0,X_+,X_-\). The three consecutive row contractions are \(d\,w\otimes x\), \(0\), and \(-d\,x\otimes w\). Hence \(v\in K'\) and \(\psi(v)=-d\). It follows that
\[
 I/B\cong(\mathbb Z/d)^m,\qquad K'+B=I.
\]
Also \(B\) contains \(I\cap\operatorname{span}_{\mathbb Q}H\): on the all-\(A\) mask \(H\) is primitive inside its \(I\)-saturation by the ordinary frame, and elsewhere \(\psi=0\). Thus the extra digit is on a free direction of \(I/H\), not one of its existing torsion factors.

**The six missing directions.** Over \(\mathbb Q\) the three normals of the original arms are independent on \(A\); complete them with the two \(C\) duals. In this basis the annihilator of a true same-name span on a block consists of dual words containing all three normals in that block. The annihilator of \(H_4\) has dimension \(84\): there are \(36\) words with one normal repeated and \(48\) with one \(C\) dual. Each triple image has annihilator dimension \(30\). The annihilator of their sum has the six words
\[
 n_i\otimes n_j\otimes n_k\otimes n_i,
 \qquad i,j,k\ \text{distinct}.
\]
Consequently \(K'\) has rank \(619m\). This rational computation does not assume the normal-coordinate change is integral.

We also need primitivity of \(K'\) in \(I\). On a mask with a \(C\) site, choose a prefix or suffix triple with that site at its boundary. Its other sites either impose no \(A\)-pair condition or impose the ordinary condition of an adjacent pair already enforced in \(I\). Thus \(K'=I\) there. On the all-\(A\) mask, the exact price replay (`computations/four-site-symmetric-price/README.md`) constructs a basis of the primitive saturation of \(K\) using six integral annihilator rows with identity in their selected columns. In that basis \(K\) has Smith factors \(1^{69},d^6\). At every prime dividing the native \(d\), the three consecutive row contractions have joint rank \(22\) on the saturation and rank \(16\) on the image of \(K\) modulo the prime. The two native \(d\)'s are squarefree, so the two indices in that saturation are
\[
 [\operatorname{Sat}K:I\cap\operatorname{Sat}K]=d^{22},\qquad
 [\operatorname{Sat}K:I\cap K]=d^6d^{16}=d^{22}.
\]
The containment gives equality of the two sublattices. Therefore \(I/K'\) is free of rank \(6m\). This integral conclusion uses the exact check at \(d=2,14\), not extrapolation from rational rank.

## 3. Least price slope on the symmetric ray

For \(A_0\subset I\), let \(p_{L'}(A_0)\) be the largest rank of a primitive subgroup of \(L'\) lying in \(A_0\cap L'\), or equivalently the number of unit Smith factors of that inclusion. Set
\[
 t=D-p_{L'}(H),\qquad a=D-p_{L'}(B).
\]
Because \(B\) has full rank, \(a\) is the minimum number of generators of \((L'+B)/B\). The least slope over integral lifts of \(L'\) is
\[
 \begin{cases}
 \beta t+(1-\beta)a,&0<\beta\le1,\\
 t+6m(\min(\beta,2)-1),&\beta\ge1.
 \end{cases}                                                     \tag{1}
\]

First recall how a common ray reads a source subspace. Let \(0=w_0<w_1<\cdots<w_b\) be its distinct cell weights and \(E_{\le w}\) the direct sum of cells of weight at most \(w\). For \(W=X\otimes\mathbb Q\), the exact slope is
\[
 \sum_{j=1}^b (w_j-w_{j-1})\,
   \operatorname{rk}(W\longrightarrow (E/E_{\le w_{j-1}})\otimes\mathbb Q).
\]
Indeed a nonzero Plücker coordinate has at most the indicated rank of rows above each level. Extending an independent coordinate-row set from the highest level down attains all those counts at once. The price multidegrees are orthogonal in the fixed original direct-sum metric. A nonzero integer exterior coordinate has absolute value at least one, so the fixed metric supplies a uniform positive lower coefficient bound at this dimension, also if lifts are allowed to vary with \(s\). This argument does not add the independent one-test slopes.

Intersections of \(X\) with the cumulative direct summands are primitive in \(X\). If \(\beta<1\), the first two source images, restricted to \(I\), are \(H,B\) at weights \(0,\beta\). Weight at most \(1\) suffices for all \(I\) because \(K'+B=I\). This yields the lower bound \(\beta t+(1-\beta)a\). If \(\beta>1\), weight at most \(1\) has image \(K'\) in \(I\); its codimension is \(6m\). At the next relevant weight \(\gamma=\min(\beta,2)\) the image contains \(I\): use \(K'+B\) for \(\beta\le2\), or the genuine middle-equal words for \(\beta\ge2\), since \(I\subset J_2\). The lower bound is \(t+6m(\gamma-1)\). At \(\beta=1\) the first paid level contains \(I\).

For equality choose a primitive subgroup of \(L'\) inside \(H\) of maximal rank. Below \(\beta=1\), extend it inside \(B\cap L'\) to a maximal-rank primitive subgroup. This follows by Smith form after quotienting by the first primitive subgroup: the nonunit invariant factors of the \(B\cap L'\) inclusion are unchanged. Above \(\beta=1\), extend it to \(K'\cap L'\), which is already primitive in \(L'\). Complete to a basis of \(L'\) and lift each part at the indicated weight through the actual original words. Lifts at the final level can be sums of terms, padded separately. This proves \(1\) with the original metric; it does not assert equality of real norm coefficients.

For \(L'=I\) the two values are \(t=100m\) and \(a=m\). The exact slope is therefore \((1+99\beta)m\) below one and \((100+6(\min(\beta,2)-1))m\) above one. To preserve full rational rank without requiring exact image \(I\), the corresponding minima are \(84\beta m\) and \((84+6(\min(\beta,2)-1))m\). Below one, full rank can be obtained inside \(B\) with \(t=f\); above one, choose the \(f\) complementary directions after retaining \(\operatorname{rk}H\) primitive cheap directions in a full-rank sublattice.

## 4. Ordinary cap bounds and one integral section

For each of the three substrates \(Q=I,L,M\), depth \(h\ge1\) and prime \(p\), define
\[
 C_{p,h}(Q,A_0)=\log_p\bigl|Q/(A_0+p^hQ)\bigr|.
\]
These are ordinary reductions of the fixed image. No fresh solution modulo \(p^h\) is selected. If \(t\le f+q\), where \(0\le q\le\tau\), the image of \(L'\) modulo \(H\) is generated by at most \(f+q\) elements, by the primitive cheap subgroup. The gain \(C_{p,h}(Q,H)-C_{p,h}(Q,L')\) is at most the log-order of the image of \(L'\) in \(Q/(H+p^hQ)\). This upper comparison adjoins \(H\) only numerically; it does not assume \(L'+H\) has an admissible lift. The two gains agree when \(H\subset L'\).

The log-order of a subgroup generated by \(b\) elements in a finite abelian \(p\)-group is at most the sum of the \(b\) largest cyclic lengths of the group. In each layer \(p^jG\cap G[p]\), the corresponding layer of the subgroup has dimension at most \(b\) and at most the parent dimension. Summing proves the bound. Here the relevant parent group is the image of the allowed part of \(I\) in \(Q/(H+p^hQ)\).

At \(\beta\ge1\), a scalar ceiling \(f+q+6m(\min(\beta,2)-1)\) is equivalent by (1) to \(t\le f+q\), and all of \(I\) is the parent target. For a free axis of \(I/H\) let \(i\in\{0,1\}\) be its \(d\)-scale in \(L\) (\(37m\) of type \(0\), \(47m\) of type \(1\)). Its scale in \(M\) is \(d^{r+i}\). Write \(v_p(d)=v_p\). Its cyclic lengths in the three substrates, in order, are
\[
 h,\qquad (h-i v_p)_+,\qquad (h-(r+i)v_p)_+,
\]
where \(x_+=\max(x,0)\). A torsion axis has the respective lengths \(\min(h,v_p),\min(h,v_p),\min(v_p,(h-rv_p)_+)\). These lists retain the rare scale; ambient and relative capped exponents are not separately added.

## 5. The extra outer digit at a cheaper middle test

Below \(\beta=1\), impose \(t\le f+q\) and \(a\le a_0\), \(0\le a_0\le m\). The ordinary frame can be made simultaneous for \(B\). Let \(e_\psi\) be the free ambient axis whose square reading is a unit modulo \(d\). Its \(I\)-axis is \(d e_\psi\). Every other \(d\)-scaled \(I\)-axis already has square reading divisible by \(d^2\). From an unconstrained free \(I\)-axis subtract a suitable multiple of \(d e_\psi\) to kill its square reading modulo \(d^2\). This integral shear preserves the ordinary frame and \(H\); the \(I\)-saturation of \(H\) already lies in \(B\). Consequently \(B\) scales just the \(m\) square axes of \(I\) by another \(d\), and these axes are already \(d\)-scaled in \(L\).

Allow \(a_0\) of those square axes at their primitive \(I\)-scale, choosing \(r=0\) before \(r=1\). Put \(\eta=1\) on a square axis still forced to be scaled by \(d\), and \(\eta=0\) on all other free axes. For \(p\mid d\) in the two native charts \(v_p=1\). The allowed free lengths in \(I,L,M\) are now
\[
 (h-\eta)_+,\qquad (h-i-\eta)_+,\qquad (h-r-i-\eta)_+,
\]
and the torsion lengths are unchanged. At \(p\nmid d\), the square and torsion scales impose no \(p\)-loss in these lengths.

For an upper bound on the gain of arbitrary \(L'\), its image in the square quotient \(I/B\) has dimension at most \(a_0\) at \(p\). Take the preimage of that subspace for the finite comparison. In \(I,L\) all square axes have the same baseline length. In \(M\) the axes with \(r=0\) are one level longer than those with \(r=1\) when both are visible. A residue-field basis of the projection of the allowed subspace to the longer axes extends by a basis of its intersection with the shorter axes. Eliminate the shorter components of the first basis by shears from longer generators into shorter ones. Such a shear respects the actual ambient filtration: in the ambient primitive basis it adds the shorter axis with the extra \(p\)-multiple. Thus the allowed subspace can be put in coordinate form for this upper estimate, without changing its finite filtered lengths or claiming any global lift from the change. We may enlarge it to dimension \(a_0\). Releasing a longer rather than a shorter square replaces two heights \((l-1,l-1)\) by \((l,l-2)\), clipped at zero, with \(l\) the longer baseline height. At \(l=0\) this changes nothing, at \(l=1\) it increases the sum, and at \(l\ge2\) it majorizes the former pair. It never decreases a sum of largest lengths. This proves the claimed long-first upper list.

In both price regimes, the exact minimum capped loss is
\[
 C_{p,h}(Q,H)-\text{the sum of the largest allowed lengths, taking }f+q\text{ terms}.          \tag{2}
\]
One integral output lattice attains (2) at all primes and depths in all three substrates. Start with \(H\), and independently take \(q\) longest torsion axes, with \(r=0\) before \(r=1\). For a free axis \(e\) of \(I/H\), put \(e'=d^\eta e\), setting \(\eta=0\) throughout if there is no square constraint. List the free axes in decreasing lexicographic order of \((i+\eta,r)\), which is increasing visible length for each of \(I,L,M\), and list unresolved torsion axes in decreasing visible length. Pair those torsion axes with the first \(\tau-q\) free axes of the list. In a pair \((e,z)\), use \(e'+z\) and \(dz\); retain the unpaired allowed free axes. The first paired vector has length the larger of the two constituent lengths. Because the two lists run in opposite orders, the smaller values omitted in the pairs are precisely the globally smallest \(\tau-q\) entries: the omitted free lengths form an initial segment and the omitted torsion lengths a terminal segment, with the crossover at the first free length exceeding its paired torsion length. The pair supports are disjoint, so the resulting subgroup has the required order. The lattice contains \(H\), its quotient over \(H\) has \(f\) free generators and exactly \(q\) additional torsion generators, and its square quotient has exactly \(a_0\) released axes in the cheaper middle regime. Apply (1) to lift it at the stated price in the original source. Neither the integer lattice nor the section is changed with prime or depth.

In particular, at the native primes below \(\beta=1\) the additional cap over \(C_{p,h}(Q,I)\) in the relative and raw substrates is

| Substrate | Depth | Exact additional cap |
|---|---:|---:|
| \(I\) | \(1\) | \(\max(\tau-q,m-a_0)\) |
| \(I\) | \(h\ge2\) | \(\tau-q+m-a_0\) |
| \(L\) | \(1\) | \(0\) |
| \(L\) | \(2\) | \(\max(\tau-q,m-a_0)\) |
| \(L\) | \(h\ge3\) | \(\tau-q+m-a_0\) |

For \(I\), a forced free axis loses one level, so at depth one it can trade its place with a visible torsion axis. In \(L\) there are already \(47m\) zero free lengths at depth one, enough to retain all visible torsion; at depth two only the \(m-a_0\) forced square lengths still vanish. At the stated larger depths every allowed free length is at least one, and the two defects add. For example a pair using \(de+z,dz\) has relative Smith factors \((1,d^2)\), not \((d,d)\). This explains why adding the individually truncated defects gives an incorrect cap. At full depth the least ordinary index in \(I\) under the two allowances is \(d^{\tau-q+m-a_0}\): the attaining lattice has no other prime factors.

Now set \(\beta=2/3\) and give the single scalar ceiling \(\beta f+2/3\). By (1) the extra allowances have to satisfy \(2q+a_0\le2\). At depth two in the original raw target \(L\), the best additional cap is \(\tau-1\), attained by \((q,a_0)=(1,0)\). At depth three it is \(\tau+m-2\), attained by \((q,a_0)=(0,2)\). The original masks have \(m\ge25\), so the two strict optima are incompatible. Thus one fixed symmetric ray, even in this exact four-site native configuration, need not have a section simultaneously attaining both ordinary depth optima. Formula (2) is a simultaneous result at fixed integral allowances, not after independently optimizing their choice at different depths.

## 6. Separate slope ceilings

For comparison fix the *separate* middle slope to zero. A full-rank output section with separate outer ceilings \(k_1,k_3\) is possible exactly when
\[
 k_1,k_3\ge30m,\qquad k_1+k_3\ge90m.
\]
The separate minima follow from the ranks \(595m\) of the true triple images. Within the middle-equal source, at least \(84m\) directions leave the common words and at least \(6m\) also leave the two single-outer-failure cells together. The common outer ray then costs at least \(90m\), and the sum of the separate slopes bounds that ray from above. Conversely, modulo the rational span of \(H\), the single-outer-failure images each have dimension \(54m\) and intersect in dimension \(30m\). Choose \(78m\) independent directions allocating between \(24m\) and \(54m\) to each side. Complete with \(6m\) further directions through middle-equal words. Clearing denominators inside \(I\) uses the original columns and gives all allocations of the two costs from \((30m,60m)\) to \((60m,30m)\). This only asserts full rank, not zero finite index.

The two notions of slope differ even on an exact section of \(I\). In the all-\(C\) sector of the designated sites, the original words \((-,0,0,0)\) and \((0,0,0,-)\) have the same score and the same original \(C\) output but fail, respectively, only the first and the third tests. For each of the \(16m\) independent all-\(C\) axes use twice its lift of the first type minus its lift of the second type, which still gives the exact output axis. This sector contributes \(16m\) to each separate outer slope, but \(16m\max(\alpha_1,\alpha_3)\) to the common ray. Complete on the other \(C/A\) sectors through any actual integral lifts of a basis of their \(I\)-image. Price projection preserves the integral source masks, so the filtered ranks add across sectors; no orthogonality of masks is needed. The strict gap survives in the full exact section.

The exact replay (`computations/four-site-symmetric-price/README.md`) verifies the all-\(A\) primitivity calculation for \(d=2,14\), and checks the finite length rule, the opposite-order pairing, and the two incompatible raw-depth optima. The conclusions use the stated good masks and original source metric. They do not supply a law for all weight triples, optimal real norm coefficients, or arbitrary overlapping charts.
