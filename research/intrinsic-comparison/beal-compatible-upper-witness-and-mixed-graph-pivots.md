# Compatible upper witnesses and a sharp mixed-graph Beal comparison

Uses the [actual dyadic three-slot computation](beal-source-family-sharp-pivot-factors.md), [fixed rational-dyadic slope family](beal-weighted-kernel-conductor-depth.md), and the [actual CP216 graph marks, 33f7e1b9, lines 51–59](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/33f7e1b9490a9b7a0e16cdb7a03aa44124da72ee/research/intrinsic-comparison/beal-native-monic-witt-core.md#L51-L59). Source profiles and readings are [Beal d8a83e95, lines 1155–1217](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1155-L1217) and [lines 1483–1510](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1483-L1510). The fourth receiver and the mixed graph experiment below are tests in those same actual Witt rings, **not** new terms of the published Beal gain.

## 1. Which previously chosen minimizers lift optimally?

Use the genuine short-flag \(D\) point \((A,B,C)=(-5,16,-21)\) with its actual \(2\)-adic slope \(s=8u\in\mathbf Q_2\), \(u\in\mathbf Z_2^\times\). The identical formulas work in the previous source families with this exact contact and constant \(\mathbf Q_2\) slope. We do not replace the nonconstant unramified lift of a slope on an arbitrary other fibre by a constant. Fix \(\tau=1\), \(T=\langle2\rangle\), \(a=T^2\), \(f_i=\varphi^{-i}\langle2\rangle-2=-\xi_i\). Use one common actual bracket system on slots \(0,1,2,3\) and drop slot 3 by the literal quotient of the shared Witt ring; in a monic finite comparison keep the fourth-level bracket fixed on the retained slots. At base frequency \(9/8\) the **actual source** uses \(0,1,2\) with orders \((2,1,1)\); the added slot 3 has order one only for this test.

In the normalized inputs, after killing the two lower readings and the middle value exactly, the standard parametrization is
\[
   x=-B_0y+f_0^2 z,\qquad
   y=-\frac{8}{5u}z+f_1 w,\qquad B_0=2u(1-f_0).
\tag{1}
\]
It holds in the actual shared column (or for representatives in \(A_{\inf}\)); every parameter choice satisfies those earlier zeros. At slot 2 the row after division by \(T_2\), i.e. \(x+(s/a_2)y\), is
\[
             \frac{3087}{20}z_2+\frac{833u}{16}w_2 .
\]
The two coefficent orders are \(-2,-4\) and \(v(T_2)=4\). Thus the true upper source pivot is 0 and a prescribed minimizing column is exactly one with \(\theta_2 w\) a unit. The value of \(\theta_2 w\) is determined by the old restricted column: recover \(\theta_2 z\) from the first equation of (1) using the nonzero \(f_0(2)^2\), then \(\theta_2 w\) from the second using nonzero \(f_1(2)\), where the notation indicates evaluation at slot 2. Witt Frobenius implies \(\theta_2w\) is a unit if and only if \(\theta_0 w\) is, equivalently \(\theta_3 w\) is. In fact every \(w\) with this property is a unit in the actual integral Witt ring.

At the added slot, \((f_0,f_1,f_2)\) evaluate to \((254,14,2)\); \(v(T_3)=8\) and \(s/a_3=u/8192\). Put \(D_3=4145153\). The two normalized coefficients in (1) are
\[
 M_3=254^2-\frac{D_3}{5120},\qquad N_3=\frac{14D_3u}{8192},
                    \qquad v(M_3)=-10,\ v(N_3)=-12 .
\]
Consequently **every lift of every prescribed old upper minimizer** is also a minimizer at slot 3 if one keeps the same preceding zero conditions, giving measured value \(-4\). Conversely, a minimizing column at slot 3 in that comparison restricts to a minimizing old upper column. The canonical labeled ray is \(z=0,w=1\), i.e. \(y=f_1,\ x=-B_0 f_1\). Given any prescribed minimizer, one may normalize by the actual unit \(w^{-1}\), then discard the \(z\)-summand; it is strictly higher at both upper slots, so neither minimum is lost. This procedure selects a representative of the normalized leading witness, not a way to keep the specified input vector literally unchanged. If the restriction must be identical, all lifts already have the optimal orders. More precisely the possible **measured** value at slot 3 for a fixed restricted input is one coset modulo the ideal of elements of value at least \(-1\): a new lift can change only by \(f_0^2 f_1 f_2\) in each source coordinate, its value at slot 3 is 4, and the isolated minimum of \((T_3,s/T_3)\) is \(-5\). Surjectivity of the value map makes this the exact difference ideal.

There is a different sequential test if the actual old upper value is required to be zero before measuring slot 3. The old third-position witness cannot be reused under that new zero equation. In (1) the exact zero amounts to
\[
          w=-r z+f_2 t,\qquad
          r=\frac{3087/20}{833u/16}=\frac{252}{85u}.
\]
The resulting normalized coefficients at slot 3 have orders
\[
 v(M_3-N_3r)=-9,\qquad v(N_3 f_2)=-11,
 \qquad M_3-N_3r=254^2-\frac{229D_3}{512\cdot85}.
\]
The synthetic fourth pivot is \(-3\), attained exactly when \(\theta_3t\) is a unit. In terms of the **prescribed old exact kernel input** \((x,y)\), this is equivalent to \(v_2(\theta_0y)=3/4\): at the lower receiver
\[
 y= -\bigl(8/(5u)+r f_1\bigr)z+ f_1f_2 t
\]
with first coefficient of value \(5/2\) and second of value \(3/4\). Again Frobenius equates lower and top unit status. Thus any old exact kernel vector meeting that valuation has all lifts minimizing the new sequential read; an old vector failing it has no such lift. The exact same conductor coset shows the distinction is independent of the lifts. Here the canonical ray \(z=0,t=1\) requires lower ramification divisible by four; its lower canonical jet coefficients belong to \(\mathbf Q_2(2^{1/4})\), since \(X\) at that stage is a compatible pure fourth root at the lower value receiver and its first nilpotent correction is algebraic in the same field. More concretely \(f_1=\sqrt2-2-\xi_0/(2\sqrt2)\), \(f_2=2^{1/4}-2-\xi_0/(4(2^{1/4})^3)\) there. This synthetic stronger requirement does not alter the true source upper's sharp even-ramification result.

There is no canonical **module splitting** implicit in the canonical rays. For instance on the \(z=0\) line in the first comparison, with the shared fourth-level polynomial ring \(P=O[X]\), multiplication by \(f_1(-B_0,1)\) identifies its new parameter module with \(P/(f_0^2 f_2 f_3)\) and its retained module with \(P/(f_0^2 f_2)\). A coefficient-linear section would split this nontrivial quotient of the first local ring, and hence give an idempotent selecting its quotient summand. There is none: mod 2 it is a quotient by a pure power of \(X\), hence local, and the ring is finite over the complete DVR. This distinguishes canonical normalized leading representatives from a simultaneous splitting of literal input lattices. The exact actual source gain up through slot 2 is unchanged throughout the first comparison, and no gain is assigned by the paper to either slot-3 calculation.

## 2. Mixed actual physical graph flags: connected gain and exact sharp limits

In the same genuine dyadic three-slot test use the labeled 16-letter coordinate covectors \(V^\vee\). For a color \(g\) let \(R_g=A_g^\vee:V^\vee\to M_g^\vee\) be restriction to its CP216 primitive plus-graph mark. In the actual graph basis this reads \(F_x+F_{x+g}\). This is restriction of an **ambient covector** to the intrinsic dual of the mark; it is not identifying the mark's intrinsic pairing with its ambient dot product. Use the actual colors \(g=12\), \(h=13\), \(g+h=23\) in bit-difference notation. Read \(R_g\) at the lower jet (both layers), \(R_h\) at the middle value, and \(R_{g+h}\) at the last value. When a preceding graph read is killed, kill its **whole** vector. For a pivot value take the minimum over nonzero coordinates of the indicated graph read in its native labeled basis. This is a declared mixed test on source-weighted columns, not the paper's scalar flag functional.

The **actual local** mixed minima are exactly \((1,1,1,-1)\). The lower pair's bounds are the scalar ones coordinatewise, attained by support in a single cell, with \(x=1\) and then \(x=\xi_0\). The isolated middle minimum is 1. It is attained with \(x=0\) and \(y=e_v-e_{v+g}\) in ambient covector coordinates: the whole lower \(g\)-mark is zero and an \(h\) pair reads a unit times the middle isolated value. The isolated final minimum is \(-1\). Take
\[
                y=e_v-e_{v+h},\qquad x=-B_0 y
\]
as an actual shared input array. All lower scalar outputs vanish, the entire \(h\)-mark at the middle is zero, and one last \(g+h\) pair reads a unit times the dominant \(s/T_2\) value. This proves sharpness without treating the marks as independent input domains.

Now require one **connected global coefficient-jet factor** with the same global normalized row, the same physical cell basis and literal marked covector reads at its evaluations. Integral unit gauge of source input coordinates is allowed, and at a receiver it scales every physical copy coherently. A full lower zero on \(R_g\) then propagates to the global rational vector equation \(R_g F=0\) before reading; the middle exact scalar zero on \(R_h\) propagates to \(R_h\) zero on the scalar grade. In particular at the final scalar value the ambient output is anti-invariant under both \(g\) and \(h\). On each actual four-cell orbit its values have pattern \((c,-c,-c,c)\), hence the \(g+h\) read is a multiple of \(2c\). Each ambient scalar has value at least \(-1\) in the source normalization. Therefore the connected global final minimum in these mixed constraints is **0**, not \(-1\). It is attained by \(x=0\), \(y\) the sign character \((1,-1,-1,1)\) on one such orbit: \(g,h\) read zero and \(g+h\) reads twice a dominant ambient value. This is a sharp one-valuation loss even though changing physical marks evades the scalar three-factor count.

**Two pieces suffice and are necessary for the true mixed sequence.** Separate the lower jet from a single upper factor carrying the middle and final receivers. CP227 can place the latter in distinct completions of one field with a linked first-input unit gauge (as in the [mixed anchor construction](beal-one-source-mixed-anchor.md)); it keeps the common actual lower and upper arithmetic conductor, not a direct product of unconstrained input lattices. To lift the optimal final witness just displayed, prescribe complete lower row zero and prescribe \(h\)-anti-invariance of **both input arrays** in the upper factor. After its unit gauge these are still exact linear constraints on the arrays, because the gauge is cell-independent. The local witness is in their projected actual shared kernel at every selected completion; CRT inside that exact rational kernel lattice lifts it with the same nonzero final read. The first three mixed pivots can likewise be prescribed in the exact lower scalar or lower \(g\)-zero kernels (the middle witness uses \(g\)-anti-invariant input). If one instead shares the final receiver with the lower full jet, merely separating the middle is not enough: propagated \(g\)-anti-invariance forces \(Y_g=y_v+y_{v+g}\) at the actual top to be in \(2\mathcal O_{\mathbf C_2}\), since \(s/a_2\) has value \(-5\). The actual middle \(h\)-zero forces \(Y_h\) there into \(2\mathcal O_{\mathbf C_2}\) since \(a_1/s\) has value one, and Witt Frobenius propagates this parity to the top. Consequently the top \(Y_{g+h}\) is also even, so its graph pivot cannot reach \(-1\) in that grouping. This identifies the correct two-factor arrangement as well as ruling out one.

Thus a mixed physical test on the actual graph marks can lower the common exact-witness factor count from three to two, at the same source point and weights, but it does not yield one stabilized connected marked basis capable of preserving all true mixed minima. This arithmetic failure uses the triangle relation among the three physical flips, coefficient integrality and actual receiver restriction; it is not a claim about arbitrary coordinate mixers or the full Gaussian comparison.

[Exact checker](../../computations/check_beal_compatible_upper_witness_and_mixed_graph_pivots.py).
