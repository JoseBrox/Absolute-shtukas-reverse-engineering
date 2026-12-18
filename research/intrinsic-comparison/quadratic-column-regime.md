# A quadratic price on mixed columns from their actual masses

Main/D · F0.7a / F0.7b · [Dyadic price function](dyadic-two-packet-price.md) · [CP121-T](product-prices.md)

On CP121-T's two unrestricted packets, the common all-prime ordered transport has the quadratic row-entropy allowance $C_2$ whenever
$$
     \sum_j D(s_j)\le 2\max\!\left\{\sum_j h(s_j),\ \sum_j h(1-s_j)\right\}.                 \tag{1}
$$
Here $h(s)=-s\log s$, the $s_j$ are the actual column masses of the allocation, and $D(s)$ is the symmetric, piecewise-linear function computed in [the dyadic estimate](dyadic-two-packet-price.md). Both coordinates may be active on **every** column. This includes every feasible allocation whose nontrivial masses all lie in $[0,\beta]$, or all in $[1-\beta,1]$, where $\beta=0.449596\ldots$ is the unique root
$$
                  2h(\beta)=(28/27)\log 2,\qquad 11/27<\beta<1/2.
$$
This is a sufficient criterion for the arithmetic bound, not a necessary one.

## Why mean column masses suffice

For a path with column masses $t$, CP121-T (3) and the two dyadic simulations, with **arbitrary common** positive definite scalar row metric $M$, give
$$
 L_B(\text{path})\le \sum_j t_j\log\|v_j\|_M-\tfrac12\log\det M+\tfrac14\sum_jD(t_j).
$$
Zero input columns can be discarded. For a general allocation use a dominating mixture of paths as in CP121-T §6. Domination is on all ordered rewards; hence each prime's supremum for the allocation is bounded by the mixture of its pathwise suprema, and then one sums over primes. The mean $t_j$ equals $s_j$ because column constants are allowed with either sign. Keep $M$ fixed while mixing, and use concavity of $D$. This proves the same bound at $s$. Separately, bound each path by its reversed complementary path in CP121-T §6 (the fixed total shift is $\log c$ there), then take the same mixture with an arbitrary common metric for the dual scalar array. This yields the dual expression at $1-s$, with the same extra because $D(1-s)=D(s)$. Square full-rank arrays need no dual argument, since all their masses are one. This argument does not assume the path summands satisfy (1).

Only now take $M=(B\operatorname{diag}(x)B^t)^{-1}$ and the corresponding dual metric with weights $x^{-1}$. The leverage bound and complementary Cauchy–Binet identity of CP121-T §6 give
$$
 L_B(d)\le\inf_{x>0}K_B(x;s)+\tfrac14\sum_jD(s_j)
       -\tfrac12\max\!\left\{\sum_j h(s_j),\sum_jh(1-s_j)\right\}.
$$
The shift cancels. Under (1) the last two terms sum to a nonpositive number. Hadamard and transport duality give one $w$ with $L_B(d)\le C_2(B,w)$, including boundary totals by compactness.

## The interval criterion

Write $s_n=2^{-n}(6n+16)/27$, $n\ge1$. At every such vertex $D(s_n)\le 2h(s_n)$. Indeed this is equivalent to nonnegativity at $x=n$ of
$$
 x\log 2-2\log((6x+16)/27)-\big(1+12/(6x+16)\big)\log 2.
$$
Its value at $1$ is positive since $27^{11}>8\cdot22^{11}$, and for $x\ge1$ its derivative is at least $\log2-12/22>0$. By concavity of $h$ the inequality extends between vertices and to zero. On $[s_1,1/2]=[11/27,1/2]$, $D$ is constant with value $28\log2/27$, while $2h$ strictly decreases past it. This proves the stated interval and, by reflection, its dual.

## What failure of the criterion means

Even simultaneous sharpness for the scalar intermediate estimates is not a lower bound for $L_B$. For a concrete control take the row $B=(1,1)$, with the two columns using opposite coordinate flags on both factors. Opposite pairs realize the generic two-color ranks: on any finite grid the opposite pair is the open dense relative-position orbit, and its coordinate representative exists over the integers. Thus all path prefix ranks can be computed in that representative; the fixed-precision determinant maximum of CP121-U dominates the same witness. In the first column select the down-set $K(x)+K(y)\ge9$, then process the second column in full, then the rest of the first column. In the reversed coordinates of the second column the selected complement is $K(x')+K(y')\ge-8$. These sets can first be approximated in mass on finite dyadic grids. The column fractions tend to $s_9$ and $1-s_9$, and both integrals against the limiting scalar envelope attain their respective maxima. Yet every coordinate has a copy in either column with coefficient one: choose the better of its two rewards at that coordinate to obtain a unit determinant. This dominates the path allocation at every prime, for every ordered reward. Taking zero rewards for the reverse bound gives $L_B=0$. The control distinguishes the optimal scalar dilation from the open full quadratic comparison.
