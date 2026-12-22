# A consecutive grade that depends on the full three-pole cycle

A fixed integral family of returns on the three rebuilt OR3/K charts has a grade that can be detected only after observing enough digits around the whole cycle. Replacing the finite glued predecessor by the reduction of the integral glued predecessor predicts the grade too early. The error can persist through arbitrarily many successive reductions at \(7\), although deleting any one edge removes it altogether.

## 1. The original charts and the return family

Use the three independently rebuilt charts \(A,B,C\) with poles \(8,1,2\), in the respective frames \((8,9,4,2),(1,9,2,4),(2,3,4,8)\). The physical edge maps in the orientation \(AB,BC,CA\) are \((8,4,2,1),(2,4,8,1),(1,8,4,2)\). These are the maps of [the three-pole comparison](a-three-pole-labelled-or3-k-loop.md) and its [exact replay](rebuild-labelled-three-pole-loop38.js), at [commit 2a3e1940](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/2a3e19400c5a142687eda4096cf9e1ad0f1c2d95). The proof and replay blobs begin with 52a4490 and 11c7115, respectively. We use [the literal raw cycle criterion](raw-receiver-gluing-around-three-poles-at-unequal-depths.md), §§1–3, blob be98b121ed3471041c5290882b62f8e7ecf34486, built from [the native four-copy repair](../intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.js) pinned at c0f393b98f966e9a48aa042d21852684ad008264, blob 984bad3db25c0fa9158bcd861f72a9f73ff74a09.

Read receiver \(1\) on \(AB\), receiver \(2\) on \(BC\), and receiver \(4\) on \(CA\). Their gauge coefficients, in this order, are
\[
  (w_1,w_2,w_3)=(126,-518,-98).
\]
In each chart use the stable reader with signed row
\[
  -e_{37}-e_{21}+e_{44}+e_{42}+e_{43}+e_{28}+e_{30}+e_{31}
\]
in chart \(A\), transported to the other charts by the stated physical maps. Its marked \(f\)-value is \(1\); its two probes vanish. Use the transported \(f\), not the numerical coordinates of the covector in chart \(A\).

For each oriented edge \(i\), let \(X_i\) be the return triple constructed as follows: in the target chart of edge \(i\), put \(w_i\) times that reader on the receiver used by the edge and put one copy of the reader on the unused receiver \(5\). Set the other inputs to zero. Then \(Y=\bigoplus_i\mathbf Z X_i\) is primitive in the product of the three integral return lattices. Indeed, \(f_5-2y_5 a\) in each target chart, where \(y_5=83\) and \(a=A_{83}/2\) is read on the integral stable lattice, annihilates both generators of the projected return kernel. It is consequently an integral functional of the return, and the three such functionals give a left inverse to the inclusion of \(Y\). The extra readings on receiver \(5\) witness primitivity but are not shared across any edge. With the convention target minus source, the three shared differences for a tuple \(\sum_i x_i X_i\) are exactly \(w_i x_i\). All original probes are fixed to zero.

## 2. Simultaneous matching and the stages of the flag

Fix \(p=2\) or \(7\), and write \(R_d=\mathbf Z/p^d\mathbf Z\). Give each chart depth \(d\ge1\) and give the edges \(AB,BC,CA\) the literal observed depths
\[
  (\ell_1,\ell_2,\ell_3)=(d,(d-1)_+,(d-1)_+).
\]
At \(d=1\) the last two edges are absent. An edge of effective length \(L_i=(\ell_i-v_p(w_i))_+\) asks that the difference of the two kernel parameters, source minus target, equal \(x_i\bmod p^{L_i}\); if \(L_i=0\) it imposes no condition. The local divisibility tests hold because each marked difference is \(w_i x_i\). On a forest the parameters can be chosen along the edges. On the triangle they exist exactly when \(\sum_i x_i=0\bmod p^{\min_i L_i}\): solve the two edges other than a shortest one and check the remaining congruence. The published raw criterion applies with these parameters, using the integral kernel lifts and the supported adjustments that change neither the returns nor the probes. The physical maps transport the chosen marked sections and compose to the identity, so this gives literal sharing of all raw receiver coordinates at the prescribed depths, not just equality of their \(f\)-readings.

Thus the subgroup of simultaneously matchable return triples in \(Y_d=Y\otimes R_d\) is
\[
 G_d=\{x\in R_d^3:\;x_1+x_2+x_3=0\bmod p^{L_d}\},\qquad
 L_d=(d-\lambda)_+,\qquad
 \lambda=\begin{cases}2&p=2,\\3&p=7.\end{cases}
\]
Its order is \(p^{3d-L_d}\). Integral simultaneous matching is the equation \(\sum_i x_i=0\) over \(\mathbf Z\); denote its kernel by \(G_{\mathbf Z}\).

For \(n\ge1\), put \(v_n=(1,1,7^n-2)\) in the \(X_i\)-coordinates. The preceding raw stage is \(14H\), with primitive saturation \(H=\mathbf Z v_n\); the current raw stage is \(T=14\mathbf Z X_1\oplus\mathbf Z X_2\oplus\mathbf Z X_3\), with primitive saturation \(Y\). The previous raw stage is contained in the current one. These are restrictions on prescribed **return coefficients**: the current stage has \(x_1=14u\), and the previous stage further sets \(x_2=x_1\) and \(x_3=(7^n-2)x_1\). They do not restrict the kernel adjustments of raw witnesses with a given return. Write \(T_d,H_d\) for the images of \(T,H\) in \(Y_d\).

## 3. Exact reductions and the grade

Put \(k=\lambda+v_p(7^n)\). The intersection \(G_{\mathbf Z}\cap H\) is zero, since the coordinate sum of \(v_n\) is \(7^n\). In contrast, the finite intersection and its reduction from an arbitrary higher depth \(d+s\) are
\[
 \begin{split}
  G_d\cap H_d&=p^{(d-k)_+}R_d v_n,\\
  \operatorname{im}\bigl(G_{d+s}\cap H_{d+s}\longrightarrow H_d\bigr)
     &=p^{\min(d,(d+s-k)_+)}R_d v_n .
 \end{split}
\]
Indeed \(t v_n\) at depth \(d\) satisfies the cycle exactly when \(p^{L_d}\mid 7^n t\), and reduction of the resulting parameter ideal gives the second line. The image has order \(p^{\min(d,(k-s)_+)}\); the domain has order \(p^{\min(d+s,k)}\), so the kernel of this reduction has order \(p^{\min(s,k)}\). In particular \(k\) is exactly the smallest depth drop that kills these predecessor images for every \(d\ge1\).

The map \(x_1\bmod p\) identifies \(G_d/(G_d\cap T_d)\) with \(\mathbb F_p\): its kernel is the raw stage, and the integral cyclic tuple \((1,-1,0)\) maps to \(1\). This would be the grade if one used the reduction of the **integral** glued predecessor, since that reduction is zero. The literal finite grade is
\[
   \frac{G_d}{(G_d\cap T_d)+(G_d\cap H_d)} .
\]
It is zero if \(d\le k\), because the fresh predecessor then maps onto \(\mathbb F_p\); it is \(\mathbb F_p\) if \(d>k\), because the fresh predecessor then maps to zero. The kernel of the comparison from the first quotient to the literal grade has identity reductions under \(x_1\bmod p\) for \(1\le d\le d+s\le k\), and is zero at all depths above \(k\). For example, when \(n=2\) the literal grade first appears modulo \(7^6\), whereas at \(2\) it first appears modulo \(8\). The storage of a probe bit at a fresh depth plays no role: all probe values used here are zero.

If any edge is removed, arbitrary integer normalized differences on the remaining forest lift to integer parameters. Thus the whole of \(Y\), including \(H\), matches both integrally and at each finite depth. In that case the reduction of the integral glued predecessor and the fresh finite glued predecessor both fill the remaining \(\mathbb F_p\) quotient, and both grades are zero. The discrepancy therefore requires the full cycle. The [earlier cycle count](raw-receiver-gluing-around-three-poles-at-unequal-depths.md#3-count-and-a-one-digit-obstruction) counts unfiltered outputs of the entire return product and detects a change on raising one clock. Here the return maps and raw stages are fixed, and the result measures the successive grade and its reduction maps on the stated primitive family, not a general transition theorem for all cyclic flags.

As a check, enumeration of the weighted edge differences and their literal closing congruence covered 120 depth-and-slope cases, 722,945 predecessor membership trials and 345 comparisons of the full reduced images. The formulas above follow from the exact published matching criterion, rather than extrapolation from that enumeration.
