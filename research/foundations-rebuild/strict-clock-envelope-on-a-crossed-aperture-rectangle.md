# Strict clock envelope on a crossed aperture rectangle

The [crossed strict aperture chart](strict-crossed-apertures.md) gives simultaneous ordinary coordinates for separated upper and central levels. Apply it here to the entire pairwise-compensated rectangle of the [two-window comparison](supporting-windows-for-compensated-crossed-apertures.md). The strict ordinary meet pays only \(O(6^N\sqrt N)\) above its strict marginals at 2 and 7, uniformly over the number of readings. The four corners do not determine the strict tensor-product meet. The [companion on growing crossed windows](growing-compensated-crossed-windows.md) treats the additional deletion needed on actual separately generated windows.

## 1. Common parameter grid and original left sources

Keep the original cyclic right columns, right masses \((2/3,3/4,5/6)\), and \(q=(2,7,7,2,2,7)\) in pairwise plus/minus order. Write \(a_X=\Phi(X/\sigma)\) for a left quantile. The parameters are \(a=a_{A_2}\in[404/480,406/480]\) and \(\nu\in[0,1/4800]\), with
\[
 a_{A_1}=408/480,\qquad a_{A_3}=400/480,\qquad
 (a_{V_1},a_{V_2},a_{V_3})=(2/3,2/3,2/3)+\nu(7,-2,-5).
\]
Both names of each pair use the same apertures of that pair. Let \(\mathcal F\) be a nonempty finite set in this rectangle. In parameter space, form the two sorted lists of coordinates of \(\mathcal F\), adjoining both endpoints of each interval. For the physical left chart, use the union of the upper levels and the union of the central levels from these lists for all three pairs, sorting and removing repetitions. All central levels are strictly below all upper levels. The extra grid readings are used only to describe and bound the clock; they need not belong to \(\mathcal F\).

Write the physical levels as \(V^0<\cdots<V^m<A^0<\cdots<A^k\). Use the original cuts \(P_x=\{S_1\ge-x\}\), \(Q_x=\{S_2\ge x\}\), \(R_x=\{S_3\ge x\}\). For each right name, the original strict left list is
\[
 e_1P_A,\qquad e_2Q_A,\qquad (e_1+e_2)R_V,\qquad (e_1+qe_2)P_V.
\]
Write \(P=P_{V^0}\), \(H_\beta=P_{V^\beta}\cap R_{V^{\beta-1}}\), and \(D_i=P_{A^i}\cap R_{A^{i-1}}\). The actual complementary upper leaf \(E_i=P_{A^i}\cap Q_{A^{i-1}}\) is a graph over \(D_i\) along \(P_{A^{i-1}}\). It is not replaced as a scored source by \(D_i\).

For clarity, the following are the ingredients of the common chart used in the clock computation. Let \(Q_x^P\) project to \(Q_x\) along \(P_x\), and \(\Pi_x\) to \(P_x\) along \(R_x\). For standard coefficient coordinates \((x,y)\), put \(b=y-x\) and \(y_0=y-Q_{A^k}^P b\). The exact ordinary membership condition at \((A,V)\) is
\[
                 \Pi_V(y-Q_A^P b)\in qP_V.
\]
Indeed an original lift has \(x=a+r+v,\ y=d+r+qv\) with \(a\in P_A,d\in Q_A,r\in R_V,v\in P_V\), which gives the displayed residue \(qv\). Conversely, after reading the \(qv\) coordinate, lift \(Q_A^P x\) using the original \(R_A\) graph over \(Q_A\); the remaining \(P_A\) component of \(y-r-qv\) is in \(P_A\cap R_V\) and can be added to \(r\). The remaining first and second coordinates are then precisely on \(P_A\) and \(Q_A\).

Let \(e_i:D_i\to E_i\) be the actual graph lift and \(e_i(\lambda_i)\) the \(E_i\) coordinate of \(b\). Then \(Q_{A^j}^P b=Q_{A^k}^P b+\sum_{i>j} e_i(\lambda_i)\). The lift \(e_i\) projects to \(\kappa_i:D_i\to P\) and \(K_{\beta i}:D_i\to H_\beta\). The \(\kappa_i\) are jointly primitive: the original \(E_i\) form a primitive direct sum inside \(Q_{A^0}\), and \(Q_{A^0}\oplus R_{V^0}\) is a primitive opposite-tail sum. Projection along \(R_{V^0}\) therefore identifies their sum with a primitive summand of \(P\). This keeps the spill into the old paid band. If the central baseline \(2/3\) is above the true minimum, its other original pieces remain in the \(H_\beta\), with their actual spill.

Write the \(P\) coefficient of \(y_0\) as \(\sum_i\kappa_i z_i+f\) in that primitive splitting, and its \(H_\beta\) coefficient as \(\eta_\beta\). Set
\[
        t_i=z_i-\lambda_i,\qquad
        \widetilde\eta_\beta=\eta_\beta-\sum_iK_{\beta i}z_i .
\]
This change is integral, with inverse \(\lambda_i=z_i-t_i\) and \(\eta_\beta=\widetilde\eta_\beta+\sum_iK_{\beta i}z_i\). All original strict images are diagonal in these coordinates. At \((A^j,V^\ell)\), \(f\) lies in \(qF\); impose \(z_i\in qD_i\) for \(i\le j\), \(t_i\in qD_i\) for \(i>j\), and \(\widetilde\eta_\beta\in qH_\beta\) exactly for \(\beta\le\ell\). In fact the original residue on such an \(H_\beta\) is
\[
 \eta_\beta-\sum_{i>j}K_{\beta i}\lambda_i
 =\widetilde\eta_\beta+\sum_{i\le j}K_{\beta i}z_i+\sum_{i>j}K_{\beta i}t_i ,
\]
so the remaining terms are \(q\)-multiples by the old paid-band conditions. The chart transports the original coefficient maps; it does not identify their physical projections or reset their metrics.

Use this same left chart in the sum of the original right-name source domains, before applying the common cyclic right map. The right map is integrally invertible at 2 and 7 by the determinants \((-1,3,3,1)\) of the four original right triples and their primitive terminal graph. At 3 the left images are full and the common right raw image is unchanged across the rectangle. All other primes have zero strict loss.

## 2. Fair signed clocks and a uniform bound

At either \(p=2\) or \(7\), normalize the ranks of the common coordinate pieces by six. A slot in a tensor coordinate then has 0/1 exponent at each grid reading, and disjoint slots give independent samples of these pieces. Let \(S_N(a,\nu)\) be the total exponent in \(N\) slots. The common one-slot means are \(\mu_2=7/36\) and \(\mu_7=5/36\), since the respective right weights by pair
\[
       (2/3,1/4,5/6),\qquad (1/3,3/4,1/6)
\]
both annihilate \((7,-2,-5)\).

Relative to the lower rectangle corner \((a_-,0)\), an axis can change along at most one parameter:
- On the upper strip of pair 2, the \(z_i\) axis can turn on and its \(t_i\) partner can turn off. They have equal rank on each upper coordinate interval.
- On the central strips, the sign is positive for pair 1 and negative for pairs 2 and 3. On each interval of the **common central parameter list**, the positive and negative ranks balance by the two weighted identities above. If the larger physical refinement subdivides a strip, add the ranks of all subpieces whose transitions are in that parameter interval.

Consequently, conditional on the unsigned transition type and parameter-interval index in each slot, the nonzero signs are independent fair signs. **Do not condition on the original right name**: it determines the sign of a central transition. Ordering the transition intervals gives a symmetric random walk for each of the two types. Tied intervals can be ordered by slot index, independently of signs; the required walk is read only after each tied block, so inserting the intermediate steps only raises the upper bound. Let \(K_A,K_V\) be the numbers of upper and central changing axes. The absolute maximum of each walk has conditional expected value at most \(2\sqrt{K_A}\) or \(2\sqrt{K_V}\) by the \(L^2\) maximal inequality. Thus
\[
 \mathbb E\max_{(a,\nu)\in\mathcal F}
      [S_N(a,\nu)-S_N(a_-,0)]
 \le 2\sqrt N\,(\sqrt{\pi_{A,p}}+\sqrt{\pi_{V,p}}),
\]
where the total changing-axis masses in the full rectangle are
\[
 (\pi_{A,2},\pi_{V,2})=(1/2880,7/21600),\qquad
 (\pi_{A,7},\pi_{V,7})=(1/960,7/43200).
\]
For example, the positive upper mass at 2 is \((1/4)(1/240)/6=1/5760\), and the positive central mass is \((2/3)(7/4800)/6=7/43200\); the negative masses agree. The reference corner can be adjoined for the upper bound even when it is not an allowed reading.

The ordinary strict meet of the tensor products takes the coordinatewise maximum exponent on the common axes. At depth \(h\) its surcharge over one strict marginal is at most
\[
         2\cdot 6^N\sqrt N(\sqrt{\pi_{A,p}}+\sqrt{\pi_{V,p}}).
\]
Indeed the reference has the same marginal law as every reading, and monotone \(1\)-Lipschitz clipping bounds the difference by the positive maximum above the reference. At \(h\ge N\) no exponent is clipped. There is no strict surcharge at 3 or the other primes. None of these bounds depends on the number of readings. They concern the full strict carrier; they are not bounds for actual projected row groups or for arbitrary lists after score deletion.

## 3. The four corners fail in two slots

In one slot every elementary axis changes monotonically in just one coordinate, so its maximum is covered by endpoint-extreme readings. For the tensor sum this fails already in two slots, even if *all four* corners are used.

Set \(b=1/4800\). In slot one choose a central \(H_\beta\)-axis on original pair 1 whose positive transition is in \((0,b/2)\). In slot two choose a central axis on original pair 2 whose negative transition is in \((b/2,b)\). Use \(1+,2-\) at 2 and \(1-,2+\) at 7. Both chosen axes are independent of \(A_2\). Their normalized one-slot rank masses are
\[
\begin{array}{c|cc}
p & \text{early positive} & \text{late negative}\\ \hline
2&7/86400&1/115200\\
7&7/172800&1/38400
\end{array}
\]
and hence their product has positive primitive rank. Its two-slot exponent is 1 at \(\nu=0\) (only the late axis is active) and at \(\nu=b\) (only the early axis is active). At \(\nu=b/2\) both are active and the exponent is 2. Thus this same coordinate has exponent 1 at every corner, but contributes an additional ordinary digit when the central reading is included, at any ambient depth \(h\ge2\). This is a central-parameter example; it does not rely on an upper-aperture interior reading.

## 4. Replay

Run [the standalone exact verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/strict-crossed-clocks) from the repository root with Python 3 and SymPy:

~~~sh
python3 computations/strict-crossed-clocks/verify.py
~~~

It checks 27 full-image Hermite normal forms and 324 original second-row caps in an 18-coordinate model with nonzero earlier-upper and crossed spill, plus the exact clock masses and corner exponents. The finite projected checks are checks of that model, not claims about projected supporting-window losses. The physical primitive graph identities and the signed-walk estimate above are proved analytically.
