# A smaller open-box bound for the CP409 cubic lattice

**Proved and independently reviewed on the fixed CP409 cubic field.** Every translate of a nonzero integral ideal $J$ meets every open rectangular embedding box of volume at least
$$
\left(\frac{999}{130}\right)^3 N(J) < 453.803\,N(J).
$$
The expression on the left is the sufficient threshold; the strict comparison shows that the rational coefficient 453.803 is also safe. This improves the covering input in the [marked cubic selector](marked-cubic-selected-255.md), where the published proof used $480N(J)$ with a strict volume inequality. It does not change the selector, its local or real marks, or the global height question. No optimal covering constant is asserted.

## Reduction to one normalized lattice estimate

Use CP409's totally real cubic field of discriminant 49. If $Q=N(J)$, the embedding lattice of $J$ has covolume $7Q$. For every nonzero $\alpha\in J$, the absolute product of its three coordinates is $|N(\alpha)|=Q[J:(\alpha)]\ge Q$. A positive diagonal map of determinant one sends any box to a cube of the same volume and preserves both the covolume and the product bound. Dividing coordinates by $Q^{1/3}$ gives covolume 7 and product at least 1 for every nonzero vector. These reductions preserve an arbitrary ideal translate.

Write $a\le b\le d$ for the successive minima of the closed unit cube in the normalized lattice. The product bound gives $a\ge1$; Minkowski's second theorem on the cube gives $abd\le7$. The sharper step is $b>13/10$.

## Both signed combinations constrain the second minimum

Suppose instead that two independent lattice vectors $v,w$ lie in the closed cube of radius $t=13/10$. Divide their absolute coordinates by $t$. All magnitudes lie between $s=t^{-3}=1000/2197$ and 1, and each triple has product at least $s$.

Choose the sign of $w$ so that at least two coordinate signs match those of $v$. Call two matching indices 1 and 2 for this estimate; this is only a naming convention in the proof. If all three signs match, the normalized product of $v-w$ is at most $(1-s)^3<s$, impossible. Otherwise let $d_i$ be the gap between the two normalized magnitudes in coordinate $i$. The nonzero lattice vectors $v-w$ and $v+w$ give, respectively,
$$
s\le d_1d_2(2-d_3),\qquad
s\le(2-d_1)(2-d_2)d_3.
$$
Moreover, the product of the two individual magnitude products is at least $s^2$. For $x,y\in[0,1]$ one has $xy\le 1-|x-y|$, so
$$
s^2\le(1-d_1)(1-d_2)(1-d_3).
$$

Set $u=\sqrt{d_1d_2}\in(0,1)$. By AM–GM, the products $(2-d_1)(2-d_2)$ and $(1-d_1)(1-d_2)$ are at most $(2-u)^2$ and $(1-u)^2$, respectively. The three inequalities force
$$
\frac{s}{u^2}+\frac{s}{(2-u)^2}\le2,qquad
\frac{s^2}{(1-u)^2}+\frac{s}{(2-u)^2}\le1.
$$
The first left side decreases for $0<u<1$ and exceeds 2 at $u=1/2$, since $40s/9>2$. Thus $u>1/2$. The second left side increases and already exceeds 1 there, since $4s^2+4s/9>1$. This contradiction proves $b>13/10$.

## From three independent vectors to the open box

Since $a,d\ge1$, one has $a+d\le1+ad\le1+7/b$. Also $b\le\sqrt7$ and the function $b+7/b$ decreases up to $\sqrt7$. Hence
$$
a+b+d<1+\frac{13}{10}+\frac{70}{13}=\frac{999}{130}.
$$
Choose three independent lattice vectors at the successive radii. They need not form a lattice basis. Express the center of the normalized cube relative to the chosen coset representative in their real basis and round its three coefficients to integers. The resulting point belongs to the prescribed coset, and its sup distance from the center is at most $(a+b+d)/2$. The strict bound puts it inside the open cube even at the stated volume threshold.

The [exact replay](../../computations/check_cp409_open_box_covering.js) checks the rational inequalities, including the comparison to 453.803. It is not a Lean proof. The pre-existing CP409 Lean certificates verify the earlier numerical inputs, not this refinement.
