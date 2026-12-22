# Overlap of two incompatible primitive controller calibrations

**AP-007.25t.** A marked diagram can split under two incompatible primitive controllers without admitting a common scalar refinement. In a common integral controller chart there is nevertheless an exact overlap rule: the actual generic fibres match simultaneously, as do the raw finite fibres at each prime, provided those raw roles really split in both charts. The rule applies to the two-site affine example of AP-007.25s. It does not supply a single permutation matching raw fibres at all primes, and it does not permit resetting the metric in a new chart.

## 1. Exact overlap in a common actual controller chart

Let the controller have a chart \(A_c^k\) given by actual integral graph maps and their inverses. For example, the original three middle cuts of [AP-007.20d §1](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) give \(k=2\), with the axes \(e_1,e_2\) and a third native axis \(e_1+e_2\). A change between actual integral bases of this controller is a single matrix \(T\in\mathrm{GL}_k(\mathbb Z)\) acting on the chart; it is not an identification inferred from equal ranks. Other, physical coefficient rows are left unchanged.

A named role \(V\) (for instance the predecessor, terminal, an input, or a graph in the sum of input and output rows) **splits** in a controller chart if it is exactly the direct sum of its literal fibres along the controller axes. For a finite raw role this is equality of the actual finite subobjects, not equality after saturation or at the generic point. For the selected conditional degree require that the relevant cell objects themselves admit the split presentations of [AP-007.20c](an-absolute-product-degree-for-split-relations.md#1-formula-and-scope). Use the same selected relative determinant assignment and the same metric on the physical coefficients of the matching fibres.

Suppose a fixed list of named roles splits in both charts. Write \(V_i\) and \(V'_j\) for the actual fibres in the two charts, pulled back to the same residual object. The assumption implies
\[
                        T_{ij}\ne0\quad\Longrightarrow\quad
                                  V'_j\subseteq V_i                  \tag{1}
\]
generically: apply the \(i\)-th projection to the \(j\)-th embedded fibre and use that a nonzero rational scalar acts invertibly on a rational subobject. Choose **one** nonzero permutation term of \(\det T\). Under that matching all the inclusions (1) hold simultaneously for every named role. In each role the sums of the fibre ranks agree, since both compute the rank of the same role. All matched inclusions are therefore equalities of actual subobjects. This identifies the multisets of the whole named fibre records, not just the marginal rank distributions.

It follows that selected conditional heights with the same physical metric agree, and so do their differences on primitive predecessor/terminal pairs. Their ordinary cocycle thus persists across any chain of admissible controller changes in this class, even if a common commutative refinement does not exist. Controller factors are used as rank weights as in AP-007.25s. If one also includes a metric contribution from the controller lines themselves, then the induced metrics on the matched lines must be transported and compared too. This holds for the two native controller bases below in the same canonical symmetric metric, since all three native lines have equal length.

Now work at one prime \(p\). Choose a permutation term which is nonzero modulo \(p\). Its chosen entries are units at **every** depth \(h\) at that prime. For any raw role which literally splits in both charts, projection now gives the same inclusions as (1) with these unit entries. Equality of the sums of the lengths turns them into equalities of the raw finite subobjects. The chosen permutation works for all the finite roles and depths at this prime, and also gives a generic matching. In particular one may match a primitive predecessor \(P\), a primitive terminal \(E\), and the actual raw subobject between their reductions, then pass to the quotient. Their **total capped losses agree**. No finite reduction is replaced by a fresh intersection with the generic span.

The permutation at one prime need not work at another prime. Also, matching the predecessor, terminal and raw image does not by itself match the underlying map. For a map comparison include its **graph** among the marked roles. If the literal graph splits in both charts, the same argument matches the actual restrictions of the map on the corresponding cells. In the case of a map into a quotient one may use the lifted graph, with the primitive predecessor retained as a separate role. This distinction is essential in §3 below.

## 2. Two distinct actual controllers for the same AP-007.25s grade

Use the trimmed two-site affine input of [AP-007.25s](conditional-calibration-on-two-original-sites.md), on two original physical blocks. In its \(d=U_3(0),e=U_1(0)\) chart put \(x=de,y=ed\), \(\delta=x+y\), and \(W=dd\,\mathbb A\oplus ee\,\mathbb A\), where \(\mathbb A\) is the original two-site residual. The actual retained labels \(X',Y'\) are the primitive clipped mixed-sign portions of the true sum cut \(S_3^{(1)}+S_3^{(2)}\ge t\), in the two disjoint original high/low radial cells. They have the same normalized rank \(u>0\) and a primitive direct sum \(C'=X'+Y'\). These are the nonproduct clipped portions of the affine cut, not new artificial constant labels. Write \(Z'=xX'+yY'\).

On an independent original four-letter controller let \(R=e_1\) and \(R^c=e_2\) be its actual complementary zero cuts, and let \(R'=e_1+e_2\) be its third original cut. The two charts \((R,R^c)\) and \((R,R')\) are related by the actual integral unit shear. They do not have a common scalar refinement: \(R,R^c,R'\) have pairwise intersection zero and each has half rank in the same controller. In a common scalar refinement this would give three disjoint events of mass \(1/2\) on a controller of mass one.

Keep the same primitive predecessor and terminal throughout. In the original controller chart their fibres are
\[
 \begin{array}{lll}
  P^+=W+\delta\mathbb A,&\quad E^+=W+\delta\mathbb A+xC',&\quad\text{on }R,\\
  P^-=W,&\quad E^-=W+xX'+yY',&\quad\text{on }R^c .
 \end{array}                                                         \tag{2}
\]
The minus fibre is a literal subobject of the plus fibre in both rows. The second inclusion follows from \(y=\delta-x\). Therefore the very same fibres give a genuine splitting in the shear chart \((R,R')\); they are not split afresh after changing their ranks. This is the simplest concrete instance of (1). In fact if two actual fibres \(V^+\supsetneq V^-\) differ, the coefficient line \(e_1\) has fibre \(V^+\), while every other rational controller line has fibre \(V^-\). Thus any two-line primitive splitting of this genuinely unequal role must retain \(e_1\); replacing its complementary line by the third native line is a genuine change but does not permit changing the larger axis.

For clarity fix the same scale \(b\ne0\) on the actual current map on both controller cells. The raw subobjects above the predecessor are \(L^\pm=\Lambda P^\pm+b\Lambda Z'\), and \(L^-\subseteq L^+\) at every depth. More strongly the lifted graph \(v-bu\in\Lambda P^\pm\), with \(u\) in the same original current source and \(v\) in the literal terminal, is nested in the same direction. Consequently both the raw grade and the graph genuinely split in both controller charts. If a metric on the controller lines is charged along with the physical metric, use the same canonical \(Q\) on that chart. The three native lines \(e_1,e_2,e_1+e_2\) in this metric have identical squared norm \(2/\sqrt3\), so the induced tensor factors of the two matchings agree. No reference metric was reset.

For example, write \(\theta=r(R)=1/2\) and take the common symmetric physical metric \(Q\otimes Q\) of AP-007.25s on the two affine sites. Its Schur complement off \(W\) has diagonal \(4/5\) and off-diagonal \(-1/5\), and quotient off \(\delta\) has surviving squared axis norm \(1/2\). The conditional quotient log covolume and the post-\(W\) log Jacobian are, in **either** controller,
\[
 \begin{split}
 \mathsf h^\circ(E/P)&=(1-\theta)u\log(4/5)-\theta u\log2,\\
 j_{\rm cond}&=2u\log|b|+\theta u\log(5/8).
 \end{split}                                                         \tag{3}
\]
The second expression uses the source norm induced after removing \(W\), as in AP-007.25s. The capped loss is \(2u\min(h,v_p(b))\), since the unscaled raw grade is primitive in both cells. Thus \(b=14\) gives the same actual \(2\)- and \(7\)-adic losses and the same calibrated map on two incompatible original controllers. Only controller separation changed; the physical metric, predecessor, actual current and all quotient maps stayed fixed.

## 3. What fails if only the primitive hull or the numerical losses are kept

### A sharp raw-split criterion for the same actual shear

Keep (2), its metric, and the very same current label \(Z'\). Choose **one fixed raw diagram** with scale \(b_+\) on the original \(R\) cell and scale \(b_-\) on the original \(R^c\) cell. The primitive charts are unchanged. In the alternative controller the first fibre is still \(L^+\), and the fibre on \(R'\) is the **literal** intersection \(L^+\cap L^-\). Off \(W\) these fibres use
\[
                 \delta\mathbb A+b_+xC',\qquad
                 b_-xX'+b_-yY'
\]
on the original controller. Under the quotient by \(\delta\), an \(x a+y c\) from the second fibre maps to \(a-c\). Since \(X',Y'\) occur in distinct primitive residual cells, membership of \(a-c\) in \(b_+ C'\) is equivalent to membership of its two original components in \(b_+ X'\) and \(b_+ Y'\), respectively. This is valid on their actual lifts and after reduction, without a new solution in a saturated quotient.

It follows that the new second raw fibre off \(W\) is
\(\operatorname{lcm}(|b_+|,|b_-|)(xX'+yY')\), with the corresponding clipped valuations at each finite depth. Thus the raw grade splits in the shear chart exactly when \(b_+\mid b_-\) globally. At a fixed \((p,h)\) it splits exactly when
\[
                          \min(h,v_p(b_+))\le\min(h,v_p(b_-)).
\]
If one nevertheless reconstructs the raw image from its literal shear fibres, the additional missing length is
\[
 (1-\theta)2u\,
   \big(\max\{\min(h,v_p(b_+)),\min(h,v_p(b_-))\}
                             -\min(h,v_p(b_-))\big).                 \tag{4}
\]
In particular \(b_+=14,b_-=1\) adds a spurious loss \((1-\theta)2u\) at each of \(2,7\) and every \(h\ge1\). This is an exact failure of generic/primitive admissibility to guarantee **raw** admissibility on the same marked grade and metric. With \(b_+=2,b_-=14\) the raw grade really splits in both, and the total capped losses are \(2u\) at \(2\) and \((1-\theta)2u\) at \(7\).

The last assertion is about the raw image and the primitive heights. It is not a two-cell diagonalization of the fixed map with unequal scales. Under the shear an unscaled current \(v\) on the controller's new diagonal is sent to \(b_-v\) on that diagonal and has additional \(e_1\) component \((b_+-b_-)v\). Thus the graph need not split even where the raw image splits. Formula (3) compared the entire map only in the equal-scale case in which its graph actually splits.

### No one permutation need match the raw labels at all primes

Keep the same true marked affine current pieces, but give both controller cells the same full \(\delta\) predecessor. Let \(G\) be their common primitive grade; it is nonzero and the unscaled selected image is pure by the disjoint radial cells. In the original controller chart keep the literal raw fibres \(2G,3G\). Use the other actual integral controller basis
\[
                T=\begin{pmatrix}2&3\\3&5\end{pmatrix},
                \qquad \det T=1 .
\]
This is a fixed primitive coefficient chart from [AP-007.20d §2](rational-projective-heights-inside-one-row.md#2-a-full-family-of-scalar-tests), not another assignment of the physical labels. The raw fibres in it are \(G,6G\), and the raw global image is **exactly** the same: the two lattices differ by the source matrix
\[
       \operatorname{diag}(2,3)^{-1}T\operatorname{diag}(1,6)
                  =\begin{pmatrix}1&9\\1&10\end{pmatrix}
                    \in\mathrm{GL}_2(\mathbb Z).
\]
Thus both controllers are raw-admissible. Matching \(2G,3G\) to \(G,6G\) at \(p=2\) requires a swap, while at \(p=3\) it requires no swap. There is no single permutation preserving the full integral fibre packet. Nevertheless at every \(p,h\) each chart reports the same **total** capped loss, namely
\(r(G)(\min(h,v_p(2))+\min(h,v_p(3)))\).
These claims concern the fixed raw grade; they do not assert that a choice of unscaled parametrization splits its graph in both bases. If a nonnative controller line is itself metrically charged, one must also compare its actual induced scalar metric. The example makes no equal-length claim for the columns of \(T\).

## 4. A native two-site reset is a different physical metric, not a descent

A distinct failure occurs if one silently resets the physical reference. In the same AP-007.25s retained affine label use the native physical pair \((d,e)\) on both affine sites, and alternatively \((e,d-e)\) on both. Both choices are actual original pair charts. A transported common physical metric gives the same conditional calculation by the theorem. But resetting each pair's metric to \(I_2\) gives two **different** physical metrics on the same sites. In \((d,e)\) coordinates the second reset is
\[
                    \begin{pmatrix}2&1\\1&1\end{pmatrix}
\]
on each site, since the columns of the alternative chart are \(e,d-e\). On the two sites the first reset gives \(I\) off \(W=\langle dd,ee\rangle\); the second gives in \(x,y\) the Schur complement
\[
                    \begin{pmatrix}2/3&-1/3\\-1/3&2/3\end{pmatrix}.
\]
Indeed its \(W\) block is \(\left(\begin{smallmatrix}4&1\\1&1\end{smallmatrix}\right)\), with cross vector \((2,1)\) to each of \(x,y\). The squared surviving quotient norm off \(\delta=x+y\) is \(1/2\) in **both** resets. In the passive controller it changes from \(1\) to \(2/3\) on each retained axis. The exact change of the selected conditional quotient height, second reset minus first, is therefore
\[
                          (1-\theta)u\log(2/3).                        \tag{5}
\]
The raw cap is unchanged. For the post-\(W\) current map the source metric also changes, by \(u\log(2/3)\) in log covolume, so its log Jacobian change is \(-\theta u\log(2/3)\) with that source convention. Equation (5) is a counterexample to **resetting** the reference while claiming to have transported the same metric, not a counterexample to the fixed-metric overlap theorem.

The integral comparisons can be checked directly on a two-dimensional controller and three residual coordinates, taking the two trimmed original labels on separate residual axes. The checks use each fixed raw image, transform its controller chart and compute the literal fibre intersections modulo \(p^h\) by preimage lattices and Hermite form. There were 286 exact fibre-, length-, and prime-matching controls, along with direct checks of the noncommuting native projections and both Schur complements. The geometric statements for the original affine pieces use their actual labelled primitive decompositions; these finite matrix controls only verify the overlap and metric algebra.

**Scope.** The conclusion is a cocycle for the selected conditional values on genuine split records in a coherent controller chart with common transported metrics. It is not a claim that arbitrary incompatible refinements split a given raw object, that all-prime integral fibre labels can be matched once and for all, or that a global unsplit AP-007.20c degree now exists.
