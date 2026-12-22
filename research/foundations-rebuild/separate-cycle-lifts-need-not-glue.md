# Separate lifts of every cycle need not have a common raw lift

On four original OR3/K charts, take two triangles that share one physical edge. For one fixed raw stage, a lower return tuple can lift on each of the three simple cycles separately while having no simultaneous upper lift. The discrepancy is exactly one digit at \(2\) and at \(7\). The shared edge makes an actual contribution to the joint lift condition.

## 1. The original diamond and its primitive return family

Use [the four independently rebuilt pole charts](a-common-marked-or3-k-comparison-on-all-four-poles.md), §§1–2 (blob `6976924c`), and [their exact replay](rebuild-labelled-four-pole-diagram39.js) (blob `fcf70503`). The poles of \(A,B,C,D\) are \(8,1,2,4\), respectively. The physical frames and maps are as follows:
\[
\begin{array}{c|c@{\qquad}c|c}
\text{chart}&\text{frame}&\text{edge}&\text{axis images}\\ \hline
A&(8,9,4,2)& AB&(8,4,2,1)\\
B&(1,9,2,4)& BC&(2,4,8,1)\\
C&(2,3,4,8)& CA&(1,8,4,2)\\
D&(4,6,8,1)& BD&(4,8,1,2)
\end{array}
\]
For \(DA\) use the inverse of the installed \(AD\) map with axis images \((2,1,8,4)\). These maps are verified on the original raw equation spans and probe rows; their compositions around the installed triangles agree. The two triangles \(ABC\) and \(ABD\) share \(AB\). The third simple cycle is the outer quadrilateral; there are no parallel edges.

Use the indicated receiver and gauge coefficient on each edge:
\[
 \begin{array}{c|ccccc}
 \text{edge}&AB&BC&CA&BD&DA\\ \hline
 \text{receiver}&4&1&2&3&5\\
 w&-98&126&-518&238&1162 .
 \end{array}
\]
As in [the three-pole grade example](consecutive-grades-on-a-three-pole-cycle.md), take at each target the transported stable unit \(f\)-reader with coefficient \(w\) on the shared receiver and a separate unit reading on a locally unused receiver. In the edge order above the target charts are \(B,C,A,D,A\) and the unused receiver numbers are \(2,3,1,1,3\), respectively. Both unused positions at \(A\) are distinct and neither is read on any edge incident to \(A\). The other three fillers are also unshared at their respective charts. The supported stable unit row in \(A\) and its physical transports have \(f=1\) and both probes zero. The integral functionals \(f_j-2y_j a_0\) on the full return, where \(a_0\) is the original receiver-0 half-reading on the stable integral lattice, annihilate the projected return kernel and read these unused supported directions as units. This gives five independent split return axes with coordinates \((a,b,c,d,e)\) in edge order. The marked differences, target minus source, are exactly \(w\) times the corresponding coordinates. This uses the named transported marks, not the numerical coordinates of a fixed chart in the other charts.

The zero-probe restriction is literal. In every checked four-pole chart the local unstable dyadic directions are detected independently by the two original probe rows; prescribing both readings zero leaves just the reductions of the integral stable rows. At odd primes the raw solutions already reduce from those rows. The supported zero-mark adjustment and split mark section in [the raw cycle criterion](raw-receiver-gluing-around-three-poles-at-unequal-depths.md), §§1–2, therefore apply on the four charts: use a section in \(A\) and transport it by the directly verified raw word maps. They compose on all triangles, hence also around the quadrilateral. This supplies literal raw agreement at each stated clock whenever the marked gauge congruences are solvable. It does not impose equality on differently named or unused receivers.

## 2. A joint criterion for mixed upper lifts

Fix \(p=2\) or \(7\). Use one fixed raw stage \(T\) given by
\[
             d-3b\in14^4\mathbf Z .
\]
Equivalently this is the integer return equation \(d-3b=14^4 z\) with auxiliary integer \(z\). It restricts only return coefficients and does not change the raw witnesses at a prescribed return. We can calculate over \(\mathbf Z_p\), where the condition is \(d-3b\in p^4\mathbf Z_p\). Its finite observed values are its actual reductions at the individually stated endpoint depths.

Give an edge literal clock \(\ell_i\), and set \(L_i=(\ell_i-v_p(w_i))_+\). All weighted divisibility conditions already hold on the five-axis family. Thus each edge asks for a source-minus-target vertex parameter difference equal to the corresponding coordinate at effective depth \(L_i\). The three paths \(A\to B\) have readings \(a,-(b+c),-(d+e)\) and effective depths
\[
 m_0=L_{AB},\qquad m_1=\min(L_{BC},L_{CA}),\qquad m_2=\min(L_{BD},L_{DA}).
\]
Choose a single terminal parameter difference for \(A,B\). On either two-edge path, the internal vertex parameter exists if and only if the terminal difference agrees with the path reading at its effective depth; this follows by solving the longer congruence and checking the shorter. Hence all raw edge conditions at the upper profile are equivalent to the closing vector
\[
  C(x)=(a+b+c,\ a+d+e)
\]
belonging to \(W\subseteq\mathbf Z_p^2\), defined by the three conditions
\[
 C_1\in p^{\min(m_0,m_1)}\mathbf Z_p,\quad
 C_2\in p^{\min(m_0,m_2)}\mathbf Z_p,\quad
 C_1-C_2\in p^{\min(m_1,m_2)}\mathbf Z_p .
\]

Now fix a lower raw tuple at lower endpoint depths \(h_A,h_B,h_C,h_D\), and choose any representative \(x\) of it in \(T\). The possible changes of its upper closing vector form exactly the image of the raw lift differences:
\[
 J=p^{h_B}\mathbf Z_p(1,1)+p^{h_A}\mathbf Z_p^2+
 \{(u,v):u\in p^{h_C}\mathbf Z_p,\ v\in p^{h_D}\mathbf Z_p,\
                       v-3u\in p^4\mathbf Z_p\}.
\]
Indeed \(a\) is observed at \(B\), where its change contributes **the same** number to both closings, not two independent numbers. The two coordinates \(c,e\) are observed at \(A\); the changes of \(b,d\) at \(C,D\) satisfy the fixed raw congruence. These give the three summands, with no other restrictions on upper representatives. If \(h_D\le4\), the last summand is generated by \((p^g,3p^g),(0,p^4)\) for \(g=\max(h_C,h_D)\). If \(h_D>4\), it is generated by \((p^{\max(h_C,4)},0),(0,p^{h_D})\). Both descriptions follow by solving the raw congruence for the allowed first coordinate.

Consequently there is a simultaneous upper lift if and only if
\[
                              C(x)\in W+J .
\]
The condition is independent of the chosen representative. The derivation allows arbitrary nested endpoint depths and literal edge clocks on this fixed raw family. In particular it does not replace the images from one upper raw stage by the intersection of several separately lifted images.

## 3. The exact false-positive quotient at \(2\) and \(7\)

Take lower chart depths \((h_A,h_B,h_C,h_D)=(4,3,2,2)\), with literal clock \(3\) on \(AB\) and \(2\) on each other edge. Take upper chart depth \(6\) in each chart and upper literal clock \(4+v_p(w_i)\) on each edge. At \(7\), \(v_7(w_{AB})=2\) and the other four valuations are \(1\), so the upper clocks are \(6,5,5,5,5\). At \(2\), all valuations are \(1\), so all five upper clocks are \(5\). Thus every upper effective depth is \(4\), while each lower cycle has effective depth \(1\). These inequalities are within the actual endpoint horizons. The lower raw condition is \(d=3b\bmod p^2\), and such tuples have representatives in \(T\).

Write \(R_j=\mathbf Z/p^j\mathbf Z\). Working in \(R_4^2\), the upper closing conditions require both entries zero, and
\[
                J=p^2R_4(1,3)+p^3R_4(1,1).
\]
Fresh lower matching requires the residual to lie in \(pR_4^2\). Every such residual is realized on the actual lower raw stage by taking \(a=b=d=0\) and using the two independent \(A\)-coordinates \(c,e\) at depth \(4\). Thus the exact fresh-over-joint obstruction is \(pR_4^2/J\). Its invariant factors are \(R_1\oplus R_2\) at \(7\) and \(R_1\oplus R_3\) at \(2\): after scaling by \(p\), the two generators have determinant of valuation \(3\) at \(7\) and content \(p\); at \(2\), the second generator of \(J\) is already in the cyclic first summand.

Testing each upper simple cycle separately keeps only the three scalar projections of \(J\). On the two triangles these images are \(p^2R_4\); on the outer quadrilateral the difference image is \(2p^2R_4\), since the common change of \(a\) cancels. Denote by \(K\) the resulting allowable residuals. At \(7\) this gives \(K=p^2R_4^2\). At \(2\) it gives \(K=p^2R_4^2\cap\{C_1-C_2\in p^3R_4\}\). The quotient \(K/J\) has order \(p\) at both primes. At \(7\) this is the determinant of the scaled generators \((1,3),p(1,1)\) up to a unit. At \(2\) the scaled \(K\) has eight pairs agreeing modulo two, and the scaled \(J\) is the four-element line generated by \((1,3)\).

Concretely the lower tuple \((0,0,p^2,0,p^2)\) has residual \((p^2,p^2)\), in \(K\) but not in \(J\) at either prime. It lifts on \(ABC\) by choosing \(b=-p^2,\ d=-3p^2\), and on \(ABD\) by choosing \(d=3b=-p^2\bmod p^4\); it lifts on the outer quadrilateral by leaving the displayed tuple unchanged. These are lifts in the same fixed raw \(T\), and each is literally matchable on the indicated cycle by the supported gauge criterion. Any proper edge subset is contained in one of these cycle systems with at most a tree appended, and the unprescribed tree potentials can be chosen without changing the tuple. Thus the failure requires imposing both triangles together, and is not the previously detected failure of the outer cycle by itself.

The shared edge actively affects the quotient. At \(7\) the residual \((0,p^3)\) has a joint lift: after scaling by \(p^2\), choose a common adjustment \(p(1,1)/2\) with the appropriate sign and the compensating multiple of \((1,3)\). It has no joint lift if the upper reading of \(a\) is held fixed, because vanishing of the first component would then force the branch adjustment to vanish. At \(2\) the same common generator is absorbed in the branch line; this is the reason for the different invariant factors above.

For a finite check, enumerate the actual permitted corrections \(a\bmod p^4\) in \(p^3R_4\) and \(b,d\bmod p^4\) in \(p^2R_4\) with \(d=3b\), and record their two closings and the three scalar projections. Over all \(64\) fresh residuals at \(2\) this gives \(4\) jointly liftable and \(8\) passing all separate tests. Over all \(117649\) fresh residuals at \(7\) it gives \(343\) jointly liftable and \(2401\) passing all separate tests. An independent bounded replay enumerated native weighted potentials and raw branch corrections for \(72\) mixed profile cases and \(30276\) closing pairs. This is a result on the installed four-pole relative object and the specified raw stage, not a reconstruction of other chart maps or a conclusion about arbitrary overlapping geometries.

