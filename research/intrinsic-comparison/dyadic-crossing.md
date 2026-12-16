# CP118-X. A barrier modulo four and a residue test for crossings

Main/D · F0.7b · [Checkpoint](../../checkpoints/CP-118-small-primes-and-crossings.md) · [Serious Integers source](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/crossed_wires/audit.md) · [Support's integral construction](serious-integral-jets.md)

## 1. Fixed four sites

Write $C=\sum_{x,y=0}^1(-1)^{xy}e_xe_ye_xe_y$. The seven-class construction of Serious Integers gives a Laurent degeneration from four copies to crossing sizes $10,7$ over $\mathbf Q(i)$. Support's [CP-S18-X](serious-quadratic-descent.md) and [CP-S18-J](serious-integral-jets.md) give the stated two-extra-copy descent over $\mathbf Z[1/2]$. Here is an obstruction on the target itself, independent of the catalyst used in descent.

**Theorem.** Over $\mathbf Z/4$, four copies of $C$ have **no exact four-site restriction** to $I_A^{ac}\otimes I_B^{bd}$ when $A\ge9$ and $B\ge7$, or with these roles exchanged. This includes $10,7$. A unit multiple is likewise impossible. In particular any exact rational four-copy restriction of these sizes would have to involve a dyadic denominator. This concerns constant maps only. It does not exclude Laurent degenerations, even integral ones with poles in the parameter.

**General first-order test.** Put $N=2^n$. For an exact restriction from $n$ copies with $A>N/2$ we derive the following necessary condition. There must be column families $u_y,v_y\in\mathbf F_2^B$ on $y\in\mathbf F_2^n$ satisfying
$$
     \sum_y u_yv_y^t=I_B,\qquad
     \sum_{y:\ell(y)=1}u_yv_y^t=0
                \quad(0\ne\ell\in(\mathbf F_2^n)^*).            \tag{1}
$$
This is also sufficient **modulo four** for every $A\le N$. Thus at fixed sites the question has an exact reduction to characteristic two in this range.

Indeed group opposite output legs and call their rank-at-most-one column products $X_x,Y_y$ over $\mathbf Z/4$. Put $X=\sum X_x$, $X_i=\sum x_i X_x$ using bit representatives, and likewise $Y,Y_i$. Since $(-1)^{x\cdot y}\equiv1-2\sum x_i y_i\bmod 4$, the output reads
$$
                 X\otimes Y-2\sum_i X_i\otimes Y_i=I_A\otimes I_B .
$$
Modulo two the two sums reduce to identities. Subtract the constant, divide by two into $\mathbf F_2$, then project each matrix space modulo scalars. The resulting relation is $\sum_i[\bar X_i]\otimes[\bar Y_i]=0$. The first classes are linearly independent. Otherwise summing $\bar X_x$ over a nonzero binary half-space gives zero or the identity. Either it or its complementary sum then represents $I_A$ with $N/2$ rank-one terms, impossible. Every $\bar Y_i$ is therefore scalar. Translating all binary $y$ by the vector of their scalars makes these sums zero, proving (1).

Conversely lift the two matrices of columns in (1) arbitrarily to $\mathbf Z/4$, then normalize the left one by the inverse of their product with the right transpose, which reduces to the identity. This gives $Y=I_B$ with every $Y_i$ even. Use ordinary coordinate columns for the first $A$ words on the other wire and zero beyond. The displayed output is exact. The same derivation works for all $n\ge1$.

## 2. Finite exclusion for four copies

Restricting further lets us take $B=7$. By Cauchy–Binet choose a common basis set $S$ of seven words for the two families in (1). Change the two bases **independently**, so $u_x=v_x=e_x$ on $S$. The total matrix need only remain invertible, while the zero identities persist.

For each of the fifteen sets $H=\{\ell=1\}$, the two matrices on $H$ have orthogonal row spaces by (1). Their ranks sum to at most eight, so $|H\cap S|\le4$. When equality holds both ranks are four. In particular both columns at any $y\in H$ are supported on the four coordinates of $H\cap S$.

For each such tight $H$ and $x\in H\cap S$, the $(x,x)$ entry in the sum on $H$ must cancel the one from $x$. Hence some $y\in H\setminus S$ must satisfy
$$
        \text{every tight }H'\text{ containing }y\text{ contains }x .
$$
Otherwise a support restriction just proved kills that entry for every possible $y$.

The [exhaustive certificate](../../computations/CP-118/check.py) inspects all $\binom{16}{7}=11440$ choices. Exactly 400 survive the rank inequalities and zero survive this last test. One implementation uses bit masks, the second tests the quantified condition directly on sets. The search ranges only over possible pivot sets. The reduction from all matrices to these sets was necessary for the certificate.

## 3. What a planar price can see at a single residue place

Here the operations change. Use the translated layouts and cold laws of [CP-S18-W](serious-crossed-wires.md), now with the height hypothesis of [CP-S18-FP](serious-finite-places.md). Suppose the reduction at one finite place of a locally integral array $T$ restricts over the residue field to a paired wire array as in W, with coefficients factoring into unary and pair functions. For any nonempty subalphabets $X_i'$ forming a box on which the coefficient never vanishes, one has
$$
                  H(T)\ge\sum_i L_i\log|X_i'|.                 \tag{2}
$$
No intersection of the segments is needed for this lower bound. Unlike the general residue system in FP §4, (2) requires **no Gaussian code theorem, no choice of another price, and no heated draw**.

To prove this perform the translated grid and short transverse type restrictions of W §2 entirely in the residue field with uniform laws on the box. Lift every site operation entrywise at the place. Include the movement identities with exactly the same costs. The resulting integral tensor reduces to a nonzero scalar times a product of long identity wires, because each edge count is constant on the fixed line-count classes. Lift the inverse scalar as a unit. By FP §3 any such lift costs at least that wire product. Divide by the number of copies and send the box side to infinity, as the explicit movement bound in W is sublinear. For one wire the type restriction alone suffices. This proves (2). The proof also works if a fixed power of the reduction admits the restriction, dividing the answer by that power. A sequence of such powers with auxiliary wire costs may be used after subtracting their normalized costs.

For the rectangle, every lift of a full paired diagonal with unit coefficients on reduction has value at least $10\log 2$. With just the four binary output legs the common center gives the matching upper bound even with off-support perturbations. The residue criterion includes the reduction of $C$ itself at two. Thus an exact planar price need not distinguish the failure modulo four of the particular fixed-site conversion in §1. The two results test different operations.

## 4. More than four sites for the descent calculation

Let $E=R[t]/(t^2-d)$ over a commutative ring. For even $m$ put
$$
      P_m(j)=\begin{cases}
           d^{(m-j)/2}& j\text{ even},\\
           0& j\text{ odd},
           \end{cases}
$$
where $j$ is the Hamming weight of a coordinate. This gives Support's tensor $P_4$ and has equal multiplication actions on all legs by the same calculation. The last coordinate is one. Contract a leg of $P_m$ and a leg of $P_n$ by the diagonal matrix $(1,d)$. The result is $dP_{m+n-2}$. Indeed the two exposed word weights must have like parity. Even weights use the two contracted zero indices and odd weights use the two contracted one indices, with the extra factor $d$.

Thus on a tree of $k$ four-leg tensors the $2k+2$ external ports carry $d^{k-1}P_{2k+2}$. Realize each vertex from two copies of $C$ by CP-S18-X, placing the connecting ports together to contract locally. One may discard one more port by taking its last coordinate. Consequently for $m\ge3$ terminals and $k=\lceil(m-2)/2\rceil$ any Laurent or exact restriction defined over $E$ between base-defined tensors descends with these $2k$ auxiliary clusters and output scalar $2^k d^{k-1}$. Apply the four-site regular-multiplication argument verbatim to all remaining ports, passing all actions to one leg and then extracting the all-ones coordinate. It is enough to do this after taking any desired power of the original restriction. This gives a genuine descent when the scalar is a unit. The identity still holds for singular $d$, but a zero scalar gives no conversion. In particular at $d=-1$ one need only invert 2. The construction permits auxiliary placements and records no uniform Archimedean norm estimate.
