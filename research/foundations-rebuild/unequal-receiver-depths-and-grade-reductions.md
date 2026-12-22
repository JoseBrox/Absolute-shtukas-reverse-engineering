# Unequal receiver depths can preserve a grade discrepancy

Keep the fixed repaired OR3/K return with its actual signed comparison \(H_{\rm fix}\) and the literal readings at receivers \(1,4\). The source is [the integral overlap calculation](gluing-overlapping-marked-receivers.md), §§1–3. The probe values are zero in both copies. We vary only the depths at which the two raw receivers must agree, not the physical readers, the signed return or the allowed raw witnesses. The [mixed-depth comparison](mixed-depth-sharing-between-rebuilt-or3-charts.md) therefore applies: checking the return tag, with those probes held fixed, is equivalent to literal sharing at the two specified depths.

Use the same plane and consecutive stages as in [the common-depth predecessor comparison](fresh-and-saturated-marked-predecessors.md), §3. The two axes \(X,Y\) are the actual supported stable unit returns at receiver 1 in the first copy and receiver 4 in the second. Fix the current raw stage \(A=196\mathbf ZX\oplus\mathbf ZY\). The preceding primitive line is \(H=\mathbf Z(X+sY)\) with preceding raw values \(196H\subseteq A\). Its saturated integral glued predecessor is zero: rational gluing requires the slope \(7/9\), whereas \(s\) is an integer. In both grades below we keep the same current numerator, consisting of the actual pairs in this plane that glue at the stated clocks.

## 1. One fixed change of coordinates for both clocks

Take \(p=2\) or \(7\), write \(R_j=\mathbf Z/p^j\mathbf Z\), and assume positive clocks \(a,b\) at receivers \(1,4\) and a common ambient depth \(d\ge\max(a,b,2)\). The tag of the return pair \((x,y)\) is the class of \((x,-y)\) in
\[
  (R_a\oplus R_b)/\langle(126,-98)\rangle.
\]
The minus sign records the difference of the two literal readings. Over \(\mathbf Z_p\) make the fixed integral change of coordinates
\[
       \xi=f_1/9,\qquad
       \eta=f_4+(7/9)f_1 .
\]
It is invertible since 9 is a unit. The return-kernel relation becomes \((14,0)\), while the two clock relations become \((p^a/9,(7/9)p^a)\) and \((0,p^b)\). Since \(v_p(14)=1\) and \(a\ge1\), the first component of the first clock relation is already in the return-kernel line. Thus the tag, in these same coordinates for every positive profile, is
\[
 R_1\oplus R_k,\qquad k=\min\{b,\ a+v_p(7)\}.
 \tag{1}
\]
As either clock decreases, the maps in (1) are the identity on the first factor and the indicated reduction on the second. This assertion follows from the fixed coordinate change, not from separately choosing Smith forms. For example, at 7 the clocks \(a=1,b\ge2\) give \(R_1\oplus R_2\), even though the untruncated two-receiver tag has just one cyclic torsion factor of order 7.

It follows that the actual glued current group \(J_{a,b,d}\) in the plane consists exactly of
\[
       x\in pR_d,\qquad y-(7/9)x\in p^k R_d .
 \tag{2}
\]
No division by a nonunit in a residue ring has entered (1) or (2).

## 2. The grade and all its reduction maps

Let \(T_{a,b,d}=J_{a,b,d}\cap A_d\), where \(A_d\) is the image of the specified raw stage. Since \(v_p(196)=2\), this imposes \(x\in p^2R_d\) and no further condition on the second coordinate. The grade using the reduced saturated predecessor is \(J_{a,b,d}/T_{a,b,d}\) because that predecessor is zero. It is one digit, with coordinate \(x/p\bmod p\). This notation means the canonical quotient \(pR_d/p^2R_d\simeq R_1\); it is well defined since \(d\ge2\). Surjectivity follows by taking \(y=(7/9)x\).

The grade using a freshly solved predecessor is the further quotient by \(J_{a,b,d}\cap H_d\). For \((x,sx)\in H_d\), (2) reads
\[
        x\in pR_d,\qquad (7-9s)x\in p^kR_d.
\]
Put \(n_p=v_p(7-9s)\). If \(k\le n_p+1\), the choice \(x=p\) gives a fresh preceding solution and fills the full grade digit. If \(k\ge n_p+2\), every fresh preceding solution has \(x\in p^2R_d\) and contributes nothing to that digit. Hence the kernel of the natural map from the saturated-predecessor grade to the fresh-predecessor grade is precisely
\[
 \begin{cases}
 R_1,&\min\{b,a+v_p(7)\}\le n_p+1,\\
 0,&\min\{b,a+v_p(7)\}\ge n_p+2 .
 \end{cases}
 \tag{3}
\]
For a reduction from larger clocks and ambient depth to smaller ones, all of ambient depth at least two, the comparison groups use the same coordinate \(x/p\bmod p\). Therefore the discrepancy maps by the identity when the source discrepancy is nonzero (the target then also has one), and by zero otherwise. This is a calculation with direct reductions of witnessed outputs, not a way to turn an arbitrary fresh shallow solution into a reduction.

## 3. A compatible dyadic discrepancy and the seven-adic threshold

Choose \(s=-266\), so \(7-9s=7^4\) is odd. At 2, the discrepancy in (3) occurs exactly when at least one of the two clocks is 1. In particular it vanishes at equal clocks \(d\ge2\). But at clocks \((1,d)\) for every \(d\ge2\), it has the same nonzero compatible class. One can take \((x,y)=(2,2s)\) at every depth: at receiver 1 the difference is zero modulo 2, and the same parameter \(t=s/49\in\mathbf Z_2\) gives \(-98t=-2s\) at receiver 4. The integral kernel and supported radicals supply the literal sharing, with probe values zero. The nonzero class \(x/2\bmod 2\) therefore survives every direct reduction in this tower. This discrepancy is not a fresh shallow tester.

At 7, (3) vanishes exactly when \(a\ge5\) and \(b\ge6\). The equal-clock case consequently gives the earlier switch at depth 6; increasing only one clock need not give that switch, regardless of the ambient depth. More generally, along a monotone path of positive-clock profiles the discrepancy has inverse limit \(R_1\) if the two threshold inequalities are never both met, and zero otherwise. When both clocks tend to infinity the discrepancy vanishes eventually, but no bound on the loss from direct reduction can depend on the ambient depth alone along arbitrary mixed-clock paths.

The proof concerns this fixed pair of receivers, these actual marked stages and positive clocks. It does not assert a simultaneous Smith basis for arbitrary profiles or a determinant estimate.
