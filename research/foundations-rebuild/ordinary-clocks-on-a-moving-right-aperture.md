# Ordinary clocks on a moving right aperture

The two strict cyclic images below admit a common integer coordinate chart even though the middle right triples change. Their marginal ordinary lengths are compensated at 2 and 7, and are unchanged at 3; their actual raw subgroups, nevertheless, differ at all three primes. This is a calculation for **two** strict readings. The [companion on supporting windows with a moving right aperture](supporting-windows-with-a-moving-right-aperture.md) verifies the original scores and the additional source restrictions needed on the two separately generated windows.

## 1. The original signed lists on the common physical pieces

Keep the [original cyclic right columns and graph section](three-companion-apertures-on-the-cyclic-rectangular-orbit.md): \(e_1,e_2,e_3\) for the minus labels and \(b_1=(1,2,0)^t,\ b_2=(1,1,1)^t,\ b_3=(1,0,3)^t\) for the plus labels. Let \(t_1<t_2^0<t_2^1<t_3\), where \(t_2\) is the only moving right threshold. Use \(P_i=\{S_1\ge-t_i\}\), \(R_i=\{S_3\ge t_i\}\) and \(Q_3=\{S_2\ge t_3\}\), with superscripts where \(t_2\) moves. Their common primitive right refinement, with active columns listed in each reading, is
\[
\begin{array}{c|c|c}
\text{piece}&\text{reading }0&\text{reading }1\\ \hline
P_1 & (b_1,b_2,b_3)&(b_1,b_2,b_3)\\
P_2^0\cap R_1 & (e_1,b_2,b_3)&(e_1,b_2,b_3)\\
D=P_2^1\cap R_2^0 & (e_1,e_2,b_3)&(e_1,b_2,b_3)\\
P_3\cap R_2^1 & (e_1,e_2,b_3)&(e_1,e_2,b_3)\\
Q_3 & (e_1,e_2,e_3)&(e_1,e_2,e_3)
\end{array}
\]
On the first four pieces each entry means its original marked subcut in the \(S_1,S_3\) opposite frame. At the bottom the first two source names use the actual \(R_3\) graph, and the third uses \(Q_3\). Write the graph over \(Q_3\) as \(x\mapsto x+g_R(x)\), with \(g_R(x)\in P_3\). One integral change of target coordinates subtracts \(g_R\) of each of the first two right \(Q_3\) coordinates from its own earlier component. This is the identity on the earlier pieces, inverse to adding the same spill, and applies in both readings. It records the actual graph rather than replacing the original source cuts by their target coordinates.

Use the [common crossed left chart](strict-crossed-apertures.md) for the union of the left aperture levels, keeping the fixed original \(q=(2,7,7,2,2,7)\) in pairwise plus/minus order. The left-coordinate change is the same for every right name and commutes with the right-coordinate change. On each left primitive coordinate piece a name contributes either its full axis or \(q_r\) times that axis, according to its original strict list. The corresponding right block on each common physical piece above is therefore the **literal** signed triple with precisely those column scalings. These coordinate changes transport the original named projections; they do not fix every projected coordinate, and do not reset any Euclidean metric.

## 2. Simultaneous ordinary lattices from the signed columns

Every three-column coefficient image in either reading contains \(42\mathbb Z^3\). At 2 or 7 the unscaled right triple is a unit and a left scalar has exponent zero or one. At 3 all left scalars are units, and each right middle triple has determinant 3 and only one nonunit Smith entry. There are no other primes in the block determinant. Thus ordinary membership is specified by the three reductions \(W_{s,p}\subset\mathbb F_p^3\) of the scaled signed columns, for \(p=2,3,7\) and reading \(s\). These reductions are used with the known ordinary conductor, not in place of it.

At 3, on \(D\) the two original subspaces in coordinates \((x_1,x_2,x_3)\) are \(x_3=0\) and \(x_2=x_3\), respectively. The basis \((e_1,e_2,e_2+e_3)\) makes them the first two axes and the first and third axes. Off \(D\) the two 3-images are equal. At 2 or 7, \(W_{s,p}\) is the span of the active original columns with unit left scalar. This also produces genuine changes. For example, with unchanged left apertures, if the pair-3 axis is paid and pair 2 is not, the dyadic planes on \(D\) are \(\langle e_1,e_2\rangle\) and \(\langle e_1,b_2\rangle\). If at 7 the pair-1 axis is paid and pair 2 is not, they are \(\langle e_2,b_3\rangle\) and \(\langle b_2,b_3\rangle\), distinct because \(\det(e_2,b_2,b_3)=-2\). The two right triples being units at 2 and 7 does not make their scaled raw images equal.

For each pair \(W_{0,p},W_{1,p}\), choose a basis for their intersection, extend in each, and complete to the three-space. Both subspaces are then coordinate. Scale one basis vector by a unit to make the frame determinant one modulo \(p\); the subspace descriptions do not change. These three frames lift to **one** frame in \(\mathrm{SL}_3(\mathbb Z)\) for the block. Indeed factor each frame into elementary transvections over \(\mathbb F_p\); each transvection lifts integrally by the Chinese remainder theorem with coefficient zero modulo the other two primes. Their product is integral with determinant \(+1\) and has the prescribed three reductions. Since both actual block images contain \(42\mathbb Z^3\), the coordinate description then holds for the **ordinary** lattices themselves. Each coordinate has a positive generator from \(\{1,2,3,6,7,14,21,42\}\).

This blockwise construction describes a common chart for the pair; it does not assert simultaneous adaptation of an arbitrary family of subspaces. Nor does it use either reading's right inverse as an identification of their original row maps.

## 3. Exact masses for a compensated pair

Normalize Gaussian ranks by \(a_x=\Phi(x/\sigma)\) at the common scale. Fix \(a_{t_1}=2/3,\ a_{t_3}=5/6\) and move \(a_{t_2}\) from \(3/4\) to \(3/4+d\), with \(d=1/4800\). The upper left ranks by pair are \((408,404,400)/480\), unchanged. Initially all three central left ranks are \(v=2/3\); in reading 1 their differences by pair are \((-\ell,0,+\ell)\), with \(\ell=4d\). Both original signs of each pair use its pair's apertures. Indeed compensation at 2 and 7 requires, in quantile-rank coordinates,
\[
 (2/3)\Delta a_{V_1}+(5/6)\Delta a_{V_3}=dv,\qquad
 (1/3)\Delta a_{V_1}+(1/6)\Delta a_{V_3}=-dv ,
\]
which the stated differences satisfy. The marginal normalized means per coefficient row are
\[
             \mu_2=7/36,\qquad \mu_3=1/18,\qquad \mu_7=5/36
\]
in both readings. The 3-mean depends on total middle rank \(a_{t_3}-a_{t_1}\), not its division by \(t_2\).

Let \(g_{23}=a_{A_2}-a_{A_3}\), \(g_{12}=a_{A_1}-a_{A_2}\), both \(1/120\). If the two modulo-\(p\) subspaces have dimensions \(x,y\) and their sum has dimension \(z\), put \(u=x+y-z\). The joint exponent multiplicities \((00,01,10,11)\) on that block are \((u,x-u,y-u,3-z)\). In particular the unnormalized masses of \(+1\) and \(-1\) in the exponent change from reading 0 to reading 1 are
\[
\begin{array}{c|cc|cc}
 &\multicolumn{2}{c|}{\text{off }D}&\multicolumn{2}{c}{\text{on }D}\\
p&+&-&+&-\\\hline
2&(5/6-d)\ell&(2/3)\ell&d(\ell+g_{23})&d(v+g_{23})\\
3&0&0&2d&2d\\
7&\ell/6&(1/3-d)\ell&d(v+g_{12})&d(\ell+g_{12})
\end{array}
\]
Off \(D\) the basis of the right triple stays the same: the lost \(V_1\) strip turns off the pair-1 charge and the gained \(V_3\) strip turns on the pair-3 charge. On \(D\) away from these strips, a paid pair-2 axis unpays at 2 and becomes paid at 7; a unit pair-2 axis gives the unequal planes of §2 on the indicated \(g\)-gaps. On the lost \(V_1\) strip the dyadic exponent drops on one axis; at 7 the same-codimension planes change from \(\langle e_2,b_3\rangle\) to \(\langle e_1,b_3\rangle\), yielding a change of each sign. On the gained \(V_3\) strip the dyadic exponent rises on one axis and at 7 neither reading acquires an exponent on \(D\). At 3 every left axis makes the right-plane swap, giving the factor of two in its mass.

The two nonzero signs have equal normalized masses, obtained by dividing the totals by six:
\[
        \epsilon_2=\frac{401}{3456000},\qquad
        \epsilon_3=\frac{1}{14400},\qquad
        \epsilon_7=\frac{161}{3456000}.
\]
Thus for each listed prime the one-slot joint law of \((00,01,10,11)\) has weights \((1-\mu_p-\epsilon_p,\epsilon_p,\epsilon_p,\mu_p-\epsilon_p)\); elsewhere there are no exponents. Disjoint slots give independent samples of these weighted axes. In their common tensor coordinates the ordinary strict meet takes the coordinatewise maximum of the two product exponents. With \(M_N=6^N\), at depth \(h\ge N\) its surcharge over either strict marginal is exactly
\[
 \frac{M_N}{2}\mathbb E\left|\sum_{i=1}^{N}\xi_i\right|
 \le M_N\sqrt{N\epsilon_p/2},
\]
where \(\xi_i\) has masses \(\epsilon_p\) at each of \(+1,-1\). Monotone \(1\)-Lipschitz clipping gives the same upper bound at any depth. The strict comparison is in the full carrier, not a projected-window rate.

## 4. Replay and scope of the actual transfer

Run [the standalone exact verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/moving-right-ordinary-clocks) with Python 3 and SymPy from the repository root:

~~~sh
python3 computations/moving-right-ordinary-clocks/verify.py
~~~

It verifies 40 signed right-atom/left-axis block pairs, constructs the common determinant-one CRT frames, and checks both original Hermite normal forms and the ordinary intersection against an independent scaled-dual computation. It also checks eight complete 48-row original right graph matrices against their common-shear Hermite forms, with nonzero bottom spill. These are exact checks of the signed matrices and rank weights, not a substitute for the physical score proof.

In the actual application, use the integer least common multiple of the two strict diagonal products and pull the two retained primitive cut conditions back to its original sources before reduction, as in the [integer paired-lift calculation](integer-paired-lifts-on-two-aperture-windows.md). The [moving-right supporting comparison](supporting-windows-with-a-moving-right-aperture.md) supplies the original profiles, actual score deletions, and the inherited coefficient-price estimate. The strict arithmetic chart alone does not assert a physical lift norm, equality with a fresh modular intersection of actual images, or an arbitrary-family theorem.
