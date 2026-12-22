# An original vertex mark can detect a joint receiver obstruction

**AP-007.25y.3.** On the original OR3/K triangle, retaining the actual return mark \(a_B\bmod7\) after two receiver deletions removes one false matching digit, but not the other. The extra condition is invisible in either retained receiver alone, no matter how precisely that receiver is observed. In general its effect can be computed without introducing new physical edges: original receiver-0 paths determine which fixed vertex marks impose conditions on fractional potentials.

## 1. Fixed native marks, not additional gauges

Use the original transported split charts of [the four-pole comparison](a-common-marked-or3-k-comparison-on-all-four-poles.md), §§1–2 (blob 6976924c), and [its coordinate replay](rebuild-labelled-four-pole-diagram39.js) (blob fcf70503). In particular the \(A,B,C\) frames are \((8,9,4,2),(1,9,2,4),(2,3,4,8)\), and \(AB,BC,AC\) have axis images \((8,4,2,1),(2,4,8,1),(1,8,4,2)\); \(CA\) uses the inverse of \(AC\). The named original covectors \(f_3,A_{83},A_{91}\) and probes transport. Use [the exact native gauge and split sections](gluing-overlapping-marked-receivers.md), §§1–3 (blob 44492ef8), with \(\eta=f_0-4a=0\) and both probes at every receiver zero. The reader \(b=A_{91}/2\) is free and can be set to zero in the representatives; \(a=A_{83}/2\) is an integral stable-lattice reading. Both are defined before any reduction. At receiver \(0\) use the stable mark \(a\); at receiver \(j>0\) use \(f_j\). Write \(w_e=7\) at receiver 0 and \(w_e=14y_j\) otherwise, with \(y=(2,9,-37,17,-7,83)\).

The permitted gauge on an integral chart changes \(a\) by \(7t_v\), and \(f_j\) by \(14y_jt_v\); the independent change of \(b\) has no effect on these differences. Thus
\[
                  \theta_v=a_v\bmod7
\]
is an original **return** reading, not a choice of gauge. An edge readout is the target-minus-source difference of the stated stable mark, under the actual transport. The exact native zero-return gauge lattice of a set \(G\) of such edges is \(\Gamma_G=\{(w_e\Delta_e t):t_v\in\mathbf{Z}\}\). Whenever the other fixed readings agree, an integral gauge making these differences zero gives literal shared original raw rows: use the transported split sections and change supported mark-zero radical remainders without changing the return or probes. The same applies to reductions at the stated clocks. This is the gauge-lattice setting of AP25X. Passing to the saturation of \(\Gamma_G\) only supplies integral lists of edge differences from rational potentials. It does not create new native zero-return witnesses.

## 2. Exactly what prescribed original marks remove

Start with one fixed graph of retained original edges \(G\) on the installed charts, and project again to \(F\subseteq G\). Fix \(\theta_s=0\) at a subset \(S\) of the vertices **before** projecting to \(F\). Let \(G^{(0)}\) denote just the receiver-0 subgraph of this intermediate graph \(G\); the notation does not include any already discarded receiver-0 tests. All separately named return coordinates not constrained above are free when forming the projected marked-data relation.

For each component \(C\) of \(G^{(0)}\), fix \(r_C\in C\). If the edge data \((w_e\Delta_e t)\) of a rational potential \(t\) are integral, then
\[
               a_v=A_C+7(t_v-t_{r_C})\qquad (v\in C)                 \tag{1}
\]
is exactly the set of allowable original receiver-0 marks, with an independent integral constant \(A_C\) for each component. This follows by integrating the receiver-0 differences along its paths. An isolated vertex is an independent component. The extra mark \(\eta\) vanishes by taking \(f_0=4a\), and \(b=0\) is allowed. At each other receiver, every edge label \(w_e\Delta_e t\) is integral and sums to zero around a same-receiver cycle, since that receiver has a single \(w_e\). One may therefore independently integrate those differences along its own spanning forests. The primitive supported stable sections realize the resulting integral marks simultaneously with the fixed zero probes. This proves sufficiency as well as necessity, without requiring that a rational \(t\) be a true native kernel element.

The marks \(\theta_s=0\) can be realized if and only if
\[
              t_s-t_{s'}\in\mathbf{Z}
              \quad(s,s'\in S\cap C,\ C\text{ a receiver-0 component}).     \tag{2}
\]
Indeed, each \(S\cap C\) requires a common choice of \(A_C\bmod7\) in (1). Dependencies on other receiver edges do not join the constants \(A_C\). In particular one frozen vertex in a component imposes no extra edge condition. At \(7\), (2) is the corresponding integral-potential condition over \(R=\mathbf Z_7\). At every other prime, it is automatic since \(7\) is a unit.

Let \(a_e=v_7(w_e)\). Form a weighted graph \(G^S\) by adjoining a zero-budget star joining the vertices of \(S\cap C\) for each receiver-0 component \(C\) meeting \(S\); no edge is added for a singleton. These are **derived equations on potentials**, not extra physical overlaps or observations. Denote by \(W\) the minimum spanning forest weight. For actual retained edge clocks \((\ell_e)_{e\in F}\), write \(G^S[\ell]\) for the graph with each original retained budget replaced by \((a_e-\ell_e)_+\), leaving all other original budgets and all the derived edges alone. The extra image accepted by the marked intermediate saturation has exact base-\(7\) length
\[
                      W(G^S)-W(G^S[\ell]).                         \tag{3}
\]
In particular a pinned readout is useless for this defect when its component has no previously pinned vertex in \(G^{(0)}\). The length at the other primes is unchanged from the unmarked AP25X test.

For completeness, write \(P(H)\) for rooted rational \(7\)-adic potentials obeying \(\Delta_e t\in7^{-a_e}R\) on the weighted graph \(H\), and \(P_0\) for the integral potentials. Equation (2) says the allowed rational variations are exactly \(P(G^S)\). Every integral potential is still possible with all the frozen zero marks, by (1). For a minimum spanning forest, its independent edge gradients describe \(P(H)\) exactly: on the forest path to an omitted edge the maximum budget is at most that of the edge, by the minimum exchange rule. Consequently \(\ell(P(H)/P_0)=W(H)\). An allowed rational variation has raw image at the retained clocks precisely if an integral \(s\) satisfies \(w_e\Delta_e(t-s)\in7^{\ell_e}R\) for all \(e\in F\). Necessarily \(t\in P(G^S[\ell])\). Conversely, on the subgraph of retained edges with \(\ell_e>a_e\), its differences are integral; subtracting the differences of one integral potential rooted separately on each component cancels them all. On the other retained edges the required difference subgroup contains \(R\), so this same subtraction does not spoil them. Subtracting an integral \(s\) preserves the added zero-budget conditions too. This proves (3), including heterogeneous clocks. These are actual reductions of integral marked data and a comparison with their specified saturated substitute, not fresh solutions at shallower charts.

For prescribed, possibly nonzero, marks \(\theta_s=\tau_s\), the exact fiber condition replacing (2) is
\[
             \tau_s-\tau_{s'}=7(t_s-t_{s'})\bmod 7 \quad(s,s'\in S\cap C).   \tag{4}
\]
The right side is the sum of the **original integral** \(a\)-differences along a receiver-0 path, not division in a finite residue ring. Compatible saturated fibers are affine translates of the zero-pinned case. Before projection an actual raw matching baseline in the same fixed-mark fiber exists exactly when the prescribed values in each receiver-0 component are all equal. If they differ, the raw source is empty; it is not appropriate to compare the affine fiber by an additive lattice quotient.

A useful special case: suppose the receiver-0 graph of \(G\) connects all its vertices and \(S\) contains one anchored vertex. All original budgets are at least one, and that receiver-0 graph makes \(P(G)=7^{-1}P_0\). The extra class is then a vector of vertex residues, with the frozen vertices given zero. A retained edge reveals their difference precisely when \(\ell_e\ge a_e\); its integral leading readout is normalized by its fixed generator \(w_e/7\) before taking the residue modulo 7. Let \(D\) be the graph of these active retained edges. The joint observable classes now have dimension
\[
               |V|-|S|-\#\{C:\ C \text{ a component of } D,\ C\cap S=\varnothing\}.
                                                                    \tag{5}
\]
Indeed the kernel consists of constants on each active component, with constant zero in components that meet \(S\). Thus a new frozen mark suppresses one visible digit exactly when its active component already contains a frozen vertex. For fixed affine marks, a received class is compatible with the list precisely when sums along active paths agree with marked endpoint differences for every pair of marked vertices in one active component. One mark in a component just fixes a basepoint. To repair all the observable extra classes, one must freeze every vertex of each nontrivial active component; isolated vertices need not be frozen. This is a joint condition on a genuinely measured path, not the separate reader tests.

## 3. Two native deletions and one optional mark

Take the initial edges \(AB\#0, BC\#0, CA\#4, AB\#2\), with the original receiver number after the sign. First forget \(AB\#2\), giving the triangle \(G\); second forget \(AB\#0\), retaining \(F=(BC\#0,CA\#4)\). Keep the original \(\theta_A=0\) throughout. Let \(u,v\) be the stable \(a\)-differences on \(AB,BC\), and \(z\) the \(f_4\)-difference on \(CA\). On the fixed rational gauge plane,
\[
                     z=14(u+v),\qquad
             \delta_{AB,2}=-74u
\]
before the first deletion. At the second deletion, use coordinates \((v,z)\) and write \(k=z/14\) on this image. Direct integration on the two receiver-0 edges gives the exact raw and saturated images
\[
 L=7\mathbf{Z}\times98\mathbf{Z},\qquad J=\mathbf{Z}\times14\mathbf{Z}.
\]
Now optionally retain the **single original mark** \(\theta_B=0\) on the same returns before the second projection. Since \(\theta_A=0\), this means \(u=k-v=0\bmod7\). Thus the intermediate-saturated image that passes the extra mark is
\[
            J_B=\{(v,z)\in J:k-v\in7\mathbf{Z}\}
                =\mathbf{Z}(1,14)+\mathbf{Z}(0,98).
\]
Both one-coordinate projections of \(J_B\) are the same as those of \(J\). But at simultaneous observed clocks \(\ell_v,\ell_z\) at \(7\), the respective excess dimensions over the reduced raw image are exactly
\[
 \begin{split}
  \log_7|J_{\rm obs}/L_{\rm obs}|
      &=\mathbf1_{\ell_v\ge1}+\mathbf1_{\ell_z\ge2},\\
  \log_7|(J_B)_{\rm obs}/L_{\rm obs}|
      &=\mathbf1_{\ell_v\ge1}+\mathbf1_{\ell_z\ge2}
           -\mathbf1_{\ell_v\ge1,\ \ell_z\ge2}.
 \end{split}                                                       \tag{6}
\]
The \(CA\) clock is an observation of the original \(z\), not of \(k\); its leading \(k\) digit becomes visible only after the second \(7\)-adic digit of \(z\). Formula (5) explains the joint threshold: exactly then are the frozen vertices \(A,B\) connected through \(C\), even though the direct \(AB\) observation was removed. Adding the actual \(\theta_C=0\) removes the remaining excess. At primes other than 7 there is no saturation excess in this triangle, since the receiver-0 path is a unit path there.

Here are explicit actual integer marked tuples. On chart \(i\) at receiver \(0\), use \(a_i\) times the transport of \(T_0=D_2-D_6+4(D_4-D_2)\), with \((f_0,a,b)=(4,1,0)\), and use \(zD_4\) on \(A\)'s receiver \(4\) and \(-74uD_4\) on \(B\)'s receiver \(2\). The latter rows use the original unit \(f_3\) section transported to the specified raw slot. All probes remain zero. Set \(a_A=0,a_B=u,a_C=u+v\). Thus all tuples extend to the same original four-edge rational stage, not just a fresh solve after dropping \(AB\#2\). The input \((u,v)=(1,0)\) has retained \((0,14)\) and fails \(\theta_B=0\); either retained edge alone agrees with a tuple satisfying the mark, using respectively \((0,0)\) or \((0,1)\) for \((u,v)\). The latter tuple gives retained \((1,14)\) and passes the new mark but is still not actual raw matching: both recorded leading residues are nonzero once visible, and the original \(\theta_C=1\) detects the leftover. These examples separate the two digits and show the joint threshold of (6) is sharp.

Disconnected hostile control: in the same installed atlas attach \(D\) to the triangle only by the genuine \(BD\#4\) comparison. Take all \(\theta\)'s zero. The actual stable unit \(D_4\) at \(D\)'s receiver \(4\) has difference \(1\) there and zero on the triangle, passing the rational substitute by \(t_D=-1/98\) and other potentials zero. It is not a raw match. Even freezing **all** original \(\theta\)'s does not remove this defect: the sole \(D\) marker lies in its own receiver-0 component and imposes no virtual equation. The retained \(BD\) observation has both native \(7\)-adic digits of excess still available, and at \(2\) its separate one-digit excess is also unchanged. This control is why one cannot replace the receiver-0 graph in (2) by the whole physical comparison graph.

## 4. One fixed real metric and checks

Use the original counting word metric on the stable raw source with \(\eta=0\) and \(b\) free. Restrict it to the first real slice, **including** the real relation at the subsequently discarded \(\delta_{AB,2}=-74u\), then take its quotient on the final real observations. This is not a quotient first by the signed return kernel, since \(a\) need not vanish there. The exact constants for the half-port follow from [the original word metric calculation](word-metric-reverses-the-fixed-short-orientation43.md), §2 (blob 54b7e1bd). It gives \(\|f_3\|^2=s=124/315\), \(\langle f_3,2a\rangle=s\), and \(\|2a\|^2=509/315\). The Schur complement for \(\eta=f_0-4a\) gives \(A_0=\|a|_{\ker\eta}\|^2=2387/104832\). Distinct physical slots are orthogonal. The cotangent Gram of \((u,v)\) is \(A_0\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\), and both ordinary difference forms are orthogonal to these and to each other, with squared norm \(2s\). Hence on the final coordinates, with \(u=z/14-v\), the actual first-stage quotient metric is
\[
               Q(v,z)
          =\frac{2(u^2+uv+v^2)}{3A_0}+\frac{z^2+74^2u^2}{2s}.
\]
It is the same metric for \(J,J_B,L\), since the extra \(\theta\)-conditions cut finite index and do not change any real span or real map. The covolume ratios in this one metric are \(7\) from \(J\) to \(J_B\) and \(7\) from \(J_B\) to \(L\). In particular the result is not due to replacing the inherited metric by a separate counting metric at the last observation.

Independent exact controls enumerated 16 mixed native clock profiles and 485,296 integer representatives of \(u,v\) modulo the requisite powers; six profiles saw the joint obstruction, and each individual \(J_B\) marginal was unchanged. A component replay checked 625 clock and original-mark profiles and 35,113 admissible zero-frozen and 35,113 affine assignments, including 297 nonzero affine profiles. A separate direct check sampled 256 weighted native receiver-graph profiles (98 with disconnected receiver-0 graph). It chose allowable base residues for the actual \(a\)-marks rather than assuming the added-star condition: of 51,646 allowed original fractional potentials, 25,486 permitted the pinned zero markers, and 6,520 of those reduced to an original raw image. It agreed with (3) in every case. The finite procedure is to root potential numerators modulo \(7^{\max a_e}\), reject any with a nonintegral original \(w_e\Delta_e t\), and for each receiver-0 component enumerate the seven actual base residues in (1). Independently generate the raw modular observations from integral potentials and compare their inclusion.

This is a calculation with projected stable marked data on the installed relative charts, not a construction of fractional raw witnesses, a claim about unrelated coordinates of a fixed full return tuple, or a new estimate for unrestricted mixing.
