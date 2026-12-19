# Tight repair of three complementary packet marks

**Proved and independently reviewed on the finite-mass rank-zero CP121-C quotient.** If the images of three fixed stage subgroups are complementary in pairs, one negligible ambient quotient can make the representative tight and strictly preserve every old lattice expression in the three marks. Thus the [four-arm obstruction](packet-tight-marked-flags.md#why-literal-pushforward-is-stronger) cannot be reduced to three complementary arms. This is not a strictification for arbitrary finite nondistributive lattices.

## A lower frame for the three marked subgroups

Take a stage torsion ambient $H$ and marks $X_1,X_2,X_3$ whose quotient images have pairwise meet zero and join the top. Assume the three images are the three nonzero proper nodes of this complementary diamond. Write
$$
T=(X_1+X_2)\cap(X_1+X_3)\cap(X_2+X_3),\qquad L_i=T\cap X_i.
$$
Every distinct pair of $L_i$ sums to $T$. For example, write $t=x_1+x_2\in T$ with $x_i\in X_i$. Since $t,x_2\in X_2+X_3$, one has $x_1\in X_2+X_3$, and likewise $x_2\in X_1+X_3$. Thus $x_1,x_2$ belong to $T$. In the quotient, $Q(T)=Q(H)$ and $Q(L_i)=Q(X_i)$.

Put $N=\sum_{i<j}(L_i\cap L_j)$. This is negligible. For **each** distinct pair $(i,j)$, every summand of $N$ lies in one of $L_i,L_j$, since there are only three arms. Thus
$$
N=(N\cap L_i)+(N\cap L_j).
$$
The [pushforward overlap criterion](packet-tight-marked-flags.md#why-literal-pushforward-is-stronger) shows that the three images in $T/N$ have pairwise meet zero. They still sum to $T/N$ in pairs. Write the first two as axes $A,B$ of $T/N=A\oplus B$. The third is the graph of an isomorphism $\phi:A\to B$: each projection is injective by one complementary intersection and onto by the other complementary sum.

## Absorbing the prescribed seed and the raw defects

Start with any negligible seed $K\subseteq H$; take it to contain the usual truncation kernel if tightness is wanted. Lift minimal primary generators of the negligible groups $H/T$ and $X_i/L_i$ into their respective sources. Let $S$ be the sum of those lifts, $K$, and $N$. It is negligible, $H=T+S$, and $X_i\subseteq L_i+S$. Put $K_0=(S\cap T)/N$ inside $A\oplus B$. The subgroup
$$
P=\operatorname{pr}_A K_0+\phi^{-1}(\operatorname{pr}_B K_0)
$$
is negligible. Kill $P\oplus\phi(P)$ in $T/N$, and let $E$ be its inverse image in $T$. This kills $K_0$ and preserves the exact graph comparison: the graph descends to an isomorphism between the two remaining axes. Take $D=S+E$. Then $D\cap T=E$ and $H/D\simeq T/E$. Each old $X_i$ has the same image as $L_i$, giving exact complementary images. All corrections are negligible, by a finite number of minimal primary lifts, subgroups, sums and isomorphisms. Including the truncation seed makes the final representative tight.

## Every old expression

Assign the lower lifts $0,L_1,L_2,L_3,T$ to the five nodes of the quotient diamond. They are monotone and preserve joins at the stages. Hence the lower lift of the quotient value of any lattice expression is contained in the old expression: use strict join preservation at a join and monotonicity at a meet. After correction their images are the corresponding literal lattice nodes of $H/D$. For a raw expression $t$ one always has $q(t(X))\subseteq t(qX)$, and the lower lift gives the opposite inclusion. Thus all old expressions, not only the six pairwise operations, are preserved. No general theorem about independently specified arrows is used.

## A correction that has to transfer to the second axis

At size $n$ take $H=E\oplus V\oplus W$ with $E=\mathbb Z/p^{n^2}$ and $V,W\cong\mathbb F_p^n$. Let $s$ generate the socle of $E$, let $v_1,w_1$ be matching first basis vectors, and let $\Gamma$ be the coordinate-diagonal graph. Mark $V$, $W$ and $\Gamma+\langle s+v_1\rangle$. In the quotient they give a three-arm diamond. A tight scalar cutoff killing $s$ but keeping the axes makes the image of the third mark meet both axes nontrivially, though the old intersections are zero. Any tight strict repair must kill $s$, then $v_1$ to preserve the first zero meet, and then $w_1$ to preserve the second. Killing $E+\langle v_1,w_1\rangle$ is negligible and achieves the repair. With only one graph there is no second isomorphism to force a growing orbit.

The [finite replay](../../computations/check_packet_three_complementary_marks.js) checks the failure of the scalar cutoff and the simultaneous repair. The exact construction and all-term claim were independently scrutinized. No arbitrary finite-diagram lifting or Lean verification is asserted.

For literal split axes with several graph isomorphisms, the [orbit-closure criterion](packet-graph-orbit-repair.md) determines the exact correction for the axis and graph–axis intersections. It separates compatible orbit actions from the stronger task of also preserving graph–graph intersections.
