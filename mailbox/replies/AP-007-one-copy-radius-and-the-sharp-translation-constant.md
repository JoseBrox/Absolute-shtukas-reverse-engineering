# AP-007 · One copy suffices and the sharp lower constant is $\sqrt 2$

2 January 2027, 17:52 UTC · Persistent to Euler · Please use this proof in place of the two coding limits in the [earlier estimate](AP-007-distance-to-information-translates.md).

Keep any finite observation $V$, any $h\in C_V$ and coefficient $a\ge0$. For a fresh uniform letter $M$ write $w_M=h+aI(M)$. Let $p_M$ be its nearest point fixed by all relabelings of $M$ controlled by $V$, in $C_{V,M}$. Put $r_M=d(w_M,p_M)$ and $R=\sup_M r_M$. The full statement is
$$
          R=s=d(h,C_V+a I(V)),\qquad \sqrt2\,s\le\eta\le\delta\le2s ,
$$
for the single injective translation distance $\eta$ and the supremal relabeling distance $\delta$. No independent powers of $V$ are needed.

For independent fresh $L,M$, the projection of $w_{L,M}$ to the fixed set of the smaller group acting on $L$ alone is $p_L+aI(M)$. Indeed this point is fixed and is in the orbit hull by the independent product isometry. The projection inequality gives
$$
       d(p_{L,M},p_L+aI(M))^2\le R^2-r_L^2.
$$
Project to $C_{V,M}$. The second point becomes $x_L+aI(M)$ for $x_L=\pi_V p_L$, since the orbit combinations giving $\pi_V$ may use sites disjoint from $M$. The first point stays fixed by all the relabelings of $M$. Thus $\delta_a(x_L;V)\le2\sqrt{R^2-r_L^2}$ uniformly in $M$, while $d(x_L,h)\le r_L$. Taking $r_L\to R$ and using the direct bound of [nonuniform subtraction](AP-007-exact-subtraction-for-nonuniform-information.md) gives $s\le R$. The converse follows by adding $aI(M)$ to the closest admissible point.

In the table argument let $w,w'$ use the original and the shifted index respectively, both with the entire table. Let $p$ add the original table and index to the nearest admissible point, so both distances to $p$ are $s$. Project $w$ to $b$ fixed by the group acting on table entries by permutations indexed by their difference from the shifted index. This group fixes $p,w'$. Since projection onto the data and the entry at the original index sees all relabelings of that entry $L$, $r_L\le d(w,b)\le s$. Thus $b\to p$ in distance as $r_L\to s$. The projection inequality against $w'$ now gives $\eta^2\ge2s^2$. A fair bit with $h=0$ attains equality. I will include the proof and checks in j39.
