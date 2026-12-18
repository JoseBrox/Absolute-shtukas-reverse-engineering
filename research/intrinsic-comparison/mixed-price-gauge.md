# A mixed row with prescribed primary costs on the shared-bit atlas

F0.7a / F0.7b · Sixteen letters · Technical companion to the shared-bit construction

**Statement.** Within-frame arithmetic, exact agreement on all four bit flags, their cycle and even the split law on each single comparable mixed chain do not imply finite total arithmetic cost on incomparable mixed rows. This already occurs for two actual CP121-X singleton-versus-triple marks, on the incident pairs 12 and 13. It is an obstruction to deducing the price from these tests, **not** to the existence of a better choice of the joint geometry. The example makes no claim to satisfy arbitrary physical crossing identities.

We use the integral core of the [shared-bit atlas](common-bit-atlas.md) and the score formulas in [CP121-X §2](alphabet-descent.md). In that core the two distinguished colors of each edge are straightened on a common integral basis. The scalar discrete coordinate of the edge remains diagonal in the identified bit-pair basis: it was diagonal on the independent scalar summands, within each of which one first chose the straightening basis, and the final histogram match permutes the resulting basis vectors. Equivalently, for the scalar singleton marks one can use the actual replacement by the common bit sum as in the atlas. Noncommuting third colors are **not** assumed diagonal.

## A residual invisible when bit 1 is already known

Put $h=\log 2$, $s=H_{\rm bin}(1/4)$, $R=s-s^2/(2h)>0$, $a=s/(2h)$ and $c=\sqrt{R/2}$. Label the four singletons on either pair $1j$ by $00,01,10,11$, in that order of coordinates. Replace the first two independent standard normals of CP121-X by
$$
 G_{00}=(V+W)/\sqrt2,\qquad G_{01}=(V-W)/\sqrt2 .
$$
This is an orthogonal change of the four scalar normals, so it leaves the whole local square law unchanged. For example $U_{00}$, the mark isolating $00$, now has score $a(b_1+b_j)+cV+cW$, where $b_i$ are the centered bit scores of variance $h$. In **every** local mark refining the bit-1 partition, $W$ has zero coefficient. For the only nontrivial cases, the two three-class marks, the singleton residuals enter as $G_{00}+G_{01}$ or $G_{10}+G_{11}$. Their additional independent residual and their line component do not use $W$. Every mark ignoring bit 1 also avoids $W$.

Make this substitution only on edges 12 and 13. Give them separate $V$'s and other private registers but the **same underlying free register** for $W$; it can be placed on site 1. Within each matching at most one of these two edges occurs. Hence this assignment respects tensor independence of its two edge packets. The remaining edges never use this register.

At a finite stage, discretize the magnitude $z=|W|$ by positive equal-mass half-normal quantiles and realize the two signs by an integral basis $e_+,e_-$ in each magnitude bin. Repeat each sign pair with tags of asymptotic proportions $t_j$ independent of all scores ($t_j\ge0$, $\sum_j t_j=1$). The original tags below can be dyadic, with a final residual tag at each stage. On the 13 edge alone transport its *entire* system by the unimodular automorphism
$$
 S_j(e_+)=e_++m_j e_-,\qquad S_j(e_-)=e_-,
$$
where $m_j$ is a positive integer; the notation $j$ in this display indexes the tag. This changes neither the score distribution nor any of that frame's integral maps or prices, because it is simultaneous integral conjugation of the chart, identity on the other edge of the matching. It is the identity on the core bit coordinates, in the sense that it fixes every associated lattice step: the steps have the entire $W$ register as a tensor factor. Thus every bit mask, restriction on that subdiagram and its cycle remains unchanged.

In the Boolean-separator argument for a single mixed chain, insert intermediate masks and subdivide into single-matching segments between nested masks $I\subseteq J$. If $1\notin J$, all marks there ignore bit 1. If $1\in I$, all marks there refine bit 1. Thus the special register can be active only in the unique segment where bit 1 enters. This segment uses at most one of the two indicated edges. Elsewhere the local steps involve the full register whenever nonzero, so conjugation is immaterial. The other scalar registers retain the independent-shell allocation of the atlas. Consequently the original single-chain proof (including its finite-grid and fixed-depth statements) is unchanged. No joint comparison for two arbitrary mixed chains is used here.

## Exact Smith calculation

Take the upper zero cuts $A$ and $B$ of $U_{00}$ on edges 12 and 13. Their two offsets excluding $cW$ are
$$
 T_A=a(b_1+b_2)+cV_{12},\qquad T_B=a(b_1+b_3)+cV_{13}.
$$
The core bit registers and the remaining residual scalars are all diagonal for these **two** marks. In a block with fixed offsets, tag and magnitude $z>0$, the cut on each sign pair selects zero, the plus line, or both lines, according as its offset is below $-cz$, between $-cz$ and $cz$, or above $cz$, up to endpoint convention. The second plus line is the transported line. If both select a single line, their sum has column matrix
$$
 \begin{pmatrix}1&1\\0&m_j\end{pmatrix}.
$$
Its column span has full rational rank and cyclic cokernel $\mathbf Z/m_j$. In every other case the sum is zero, a primitive line or the entire plane; it contributes no torsion. This is a calculation of the **unsaturated** sum map into the ambient lattice, not torsion of its saturation. All conclusions follow from these exact Smith invariants; no finite numerical test is used.

On the limit law the variables $b_i$ are independent $N(0,h)$, the two $V$'s are independent standard normals, and the independent half-normal $z$ is independent of every offset. In particular
$$
 \eta=\tfrac12\Pr\{|T_A|<cz,\ |T_B|<cz\}>0 .
$$
Indeed, the two offsets have a joint nondegenerate Gaussian law, and the event contains a product of an open neighborhood of zero in the offset plane and a positive-measure interval of magnitudes away from zero. The boundary has zero mass. The factor $1/2$ normalizes the one nonunit Smith entry by its two-dimensional sign block.

Let $D_{p,k}$ be the number of nonzero Smith entries divisible by $p^k$, divided by ambient rank and taken in the stage limit. For every fixed prime and $k\ge1$,
$$
 D_{p,k}=\eta\sum_{j:p^k\mid m_j}t_j.
$$
This follows by factorization of tag counts and sign-block counts; the finite tail of omitted tags contributes at most its mass. In particular $D_{p,1}$ equals the normalized rational-minus-residue rank gap, and the normalized truncated torsion length at depth $k$ equals $\sum_{l=1}^k D_{p,l}$. With the usual log-prime weighting, nonnegativity gives
$$
 \sum_p\log p\sum_{k\ge1}D_{p,k}=\eta\sum_jt_j\log m_j,
$$
allowing $+\infty$. This quantity is also detected by the two-cut ordered price: for one scalar row with the two upper cuts as inputs, adjoin the full identity at reward zero, and give both cuts reward $k$. The generic maximum is $k$ times their rational span rank and the local maximum is their image length at $p^k$ ([CP121-U §1](product-universality.md)); their difference divided by ambient rank is exactly the truncated torsion length above. Higher fixed depths in the primewise sup recover the full length.

Take $t_j=2^{-j}$ for $j\ge1$ and distinct primes $m_j$ with $\log m_j\ge2^j$. The sum of **first-layer** costs already diverges although $D_{p,k}$ tends to zero off finite sets and vanishes for $k\ge2$. Taking all $m_j=1$ makes the very same mixed test free of primary defects without changing its rational block ranks, any of the within-frame tests, or any of the specified mixed-chain tests. The letter permutations preserving the decorated bit atlas form $(C_2)^4\rtimes S_4$. If an equivariant direct-sum system is desired, sum one relabeled copy over that finite group and let it permute summands. Within-frame and single-chain identities persist under this normalized sum; all rational-minus-residue ranks are nonnegative, so the identity copy alone forces at least a $1/384$ fraction of the exhibited divergence. This last assertion is about a direct-sum system, not a pure tensor decomposition without a scalar register.

**Implication.** Controlling every fixed prime and depth, even with compatible bit chains and no price at all for the comparison with $m_j=1$, is not enough. A positive solution needs a choice of cross-frame identifications together with an actual simultaneous height or summability estimate. This example does not inhibit such a choice.
