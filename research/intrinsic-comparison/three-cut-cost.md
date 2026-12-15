# CP113-T. The exact extra cost of three cuts

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-113-crossed-geometry.md) · [Moving chains](moving-arms.md) · [Earlier modulus estimate](modulus-stability.md)

Use one Gaussian threshold per direction on a common packet of [CP113-G](moving-arms.md). The thresholds are **unrestricted**, with the same amplitude vector on the three arms. Use any number of rows by repeating these marks, in any order, and any successive integral scalar columns. The statements below concern this one packet, with the same common split conditioning as before. They apply pointwise before averaging unless stated otherwise.

* Outside the range already split in CP113-G there is only one possible extra group $T$, independent of the columns. For full finite-stage indices we compute its **exact multiplicity** $k$ from the scalar column flag. In particular $k=0$ gives the all-prime inequality without any starting entropy charge. This includes arbitrary repetition counts.
* With no repetitions the ordinary price test [CP111-R (3)](replicated-degree.md) holds for every $M\le307$, **with no size bound on the coefficients or on the displacements**. On the high side this conclusion holds with arbitrary repetitions too. A larger entropy-dependent range is given below.
* One all-prime entropy estimate for $T$ would suffice for all repetitions. It is still open. This reduction and the finite-modulus result do not use any uniform tail assertion.

## 1. Low and high cases

Sort the three cutoffs as $a\le b\le c$. If $a+b\le0\le b+c$ use CP113-G. In the **low** case $a+b>0$, any pair of the three marks $U_1,U_2,U_3$ on the lattice $L$ forms a primitive direct sum. This follows by the opposite word splitting. In the **high** case $b+c<0$, every pair sums integrally to $L$. Take the three annihilators in $L^\vee$ to get the low case. All Gaussian slope ties at a cutoff have conditional probability zero as in CP113-G.

In the low case put
$$
      T=\operatorname{sat}(U_1+U_2+U_3)/(U_1+U_2+U_3).
$$
Use the same definition on the annihilators in the high case. Write $b_0=\operatorname{rank}L$.

In the low case choose a complement to the saturation in $L$, and let $L_0$ be its direct sum with $U_1+U_2+U_3$. Thus $L/L_0=T$. On $L_0$ the three marks split into planes with the three primitive lines, single-color lines on which only one mark is full, and empty lines. Indeed project the kernel of $\bigoplus_j U_j\to L$ to each of the three terms. Each projection is injective with primitive image, by primitivity and directness of the other pair. Extend the three images of a common basis. Quotienting by the diagonal relations gives exactly the planes and the remaining single-color lines. This is a calculation in $L_0$, without replacing the actual arithmetic in $L$.

Inside $(L_0\otimes\mathbf Q)/L_0$, $T$ projects injectively onto its image in **each** single-color part modulo its lattice. If one such component is integral, remove it and the integral empty component. All remaining coordinates are in the rational span of the other pair, including the planes. That pair is primitive in $L$, so the class vanishes.

In the high case the dual of the split low lattice gives an enlargement $L_1\supset L$ with quotient $F=T^\ast=\operatorname{Hom}(T,\mathbf Q/\mathbf Z)$ by Smith form. The marked subspaces are always taken with their primitive lattices in the respective ambient lattices. In $L_1$ a dual single-color coordinate of color $j$ is present on every mark **except** $j$. Its whole coordinate block surjects onto $F$. Indeed the corresponding injection of $T$ above dualizes to a surjection, as can be seen by extending characters in Smith coordinates on a common finite denominator grid. Hence every high mark in $L_1$ surjects onto $F$.

## 2. A scalar count and a full index identity

Use $n$ rows with color spaces $W_j\subset\mathbf Q^n$ spanned by the coordinate vectors of color $j$, of dimensions $n_j$. Complete the columns to full scalar span with coordinate columns, and discard dependent scalar columns at their time of occurrence. A dependent column adds nothing even to the primitive state. An appended column has zero charge and increment if already full. When termination holds only in the rank limit use CP111-R §3. Write $v_1,\dots,v_n$ for the resulting ordered scalar basis and $V_i$ for its first $i$ rational span. Let $S_i$ be the sum of the initial marked rows and $V_i\otimes L_{\mathbf Q}$. Write $Q_i$ for the successive index of [CP111-D §1](column-degree.md).

Count the following positions to obtain $k$.

| Case | Condition counted at $i$ |
| --- | --- |
| Low | $v_i\in V_{i-1}+W_j$ for **every** $j$ |
| High | $v_i\notin V_{i-1}+\sum_{a\ne j}W_a$ for **every** $j$ |

In both cases $k\le\min_j n_j$. For each $j$ there are exactly $n_j$ positions redundant modulo $W_j$, or exactly $n_j$ independent modulo the sum of the other colors, respectively.

Let $X=\sum_i\log|Q_i|$ in the actual lattice, and $X_{\rm sp}$ the corresponding quantity in $L_0$ or $L_1$ with the same rational subspaces. Then
$$
                 X=X_{\rm sp}+k\log|T|.                       \tag{1}
$$
In particular all scalar arithmetic already present in the split problem is kept. CP113-G §2 applies to the split templates after an integral basis change on each plane, also for the dual triple.

**Proof.** Write $N\subset N'$ for the smaller and larger lattices and $F=N'/N$ in either case. Let
$$
 Y_i=\Lambda_{N'}(S_i)/\Lambda_N(S_i)\subset F^n,\qquad
 K_i=\{x:v_i\otimes x\in S_{i-1}\},\qquad
 J_i=\operatorname{im}(\Lambda_{N'}(K_i)\to F).
$$
The change $B_i$ of the denominator $\Lambda(S_{i-1})+v_i\otimes N$ on enlarging the lattice fits in
$$
 0\longrightarrow J_i\longrightarrow Y_{i-1}\oplus F
                  \longrightarrow B_i\longrightarrow0 .
$$
Indeed a kernel element can be represented after subtracting the smaller denominator by $(-v_i\otimes x,x)$ with $x\in\Lambda_{N'}(K_i)$. Its second coordinate determines the class. Comparing numerator and denominator indices gives
$$
  \log |Q_i^{N'}|-\log |Q_i^N|
    =\log|Y_i|-\log|Y_{i-1}|-\log|F|+\log|J_i|.               \tag{2}
$$

In the low case $Y_0=0$ and $Y_n=F^n$. If a color fails its membership test, the single-color component of every $x\in K_i$ there vanishes. The injection in §1 gives $J_i=0$. If all tests hold, $K_i$ contains every marked subspace since $v_i\in V_{i-1}+W_j$ for each $j$. This includes the planes in their sum. Every class has a representative in that rational sum, so $J_i=F$.

In the high case $Y_i=F^n$ throughout by §1. If any one membership holds, the whole corresponding dual single-color block is in $K_i$, giving $J_i=F$. If none holds, quotient the coefficient space by the $j$-th mark. In the quotient only the other row colors can contribute besides $V_{i-1}$, so $x$ must belong to that mark, for each $j$. Their common intersection is the dual of the empty summand in the split description and has zero image in $F$. Thus $J_i=0$. Summing (2) proves (1).

For three differently colored rows, low $k=1$ exactly when the normal to $V_2$ has all coordinates nonzero. Only the last position can count, since earlier membership would force the three coordinate axes into a space of dimension at most two. High $k=1$ exactly when $v_1$ has all entries nonzero. A later position cannot count since the first column already meets some color. For example $(1,0,1)^t,(0,1,1)^t$ give the low obstruction of [CP112-M §4](modulus-stability.md) after completion. The first charge is zero and the second is precisely $T$ by quotienting out the two columns using $z-x-y$. Dually $(1,1,1)^t$ as the first high column has torsion $T$ up to isomorphism by transposing the map to the three free row quotients. Thus a large $T$ can be read by actual short lists.

## 3. What (1) means after truncation

For a fixed $M$ put $\ell_M(G)=\log|G/MG|$, $X_M=\sum_i\ell_M(Q_i)$. The following pointwise bound holds in the **high case for any repetitions**, in the **low case for three differently colored rows**, and in either case when $k=0$:
$$
                 X_M\le X_{\rm sp}+ k\,\ell_M(T).               \tag{3}
$$
One cannot simply truncate the equality of orders in (1). When $k=0$ the full equality suffices. For the high case the map $Q_i^N\to Q_i^{N'}$ is surjective, since the preceding state already maps onto $F^n$. Its kernel is $F/J_i$ by the denominator sequence. Right exactness after reduction proves (3), even with the split cost truncated.

For low three-row lists it remains to consider $k=1$. The first charge is the same in both lattices. Here are details over $\mathbf Z_p$ for any prime. The first column maps $L$ into the three quotients by the marks, with the respective scalar coefficients. Order nonzero entries by increasing valuation. For two entries the unweighted pair map is a split injection, since the two marks form a primitive direct sum. In a basis splitting them the weighted pair map has Smith orders determined by their ranks and the two valuations, with the smaller order on the complement of the first kernel and the larger on that kernel. Any third component factors integrally through the weighted pair map, using the left inverse of the unweighted map and divisibility by both entries. Remove it by a row operation. One entry alone is immediate. The third charge is also the same. Quotienting out the saturated scalar plane $V_2$ leaves one free copy of the coefficient lattice. Further quotient by the saturated projected marks leaves a free module of the same rank for both lattices. The last column acts by the same scalar followed by that surjective quotient.

For the second charge choose a unimodular scalar basis adapted to $V_1\subset V_2$. Modulo the preceding saturated state the second column is a nonzero integer multiple $g$ of the second basis vector. This multiplies the full image index by $|g|$ to the rank increment in either lattice, and adds at most that log cost to the truncated index by right exactness. For the primitive second basis vector the cokernel of $Q_2^{L_0}\to Q_2^L$ is
$$
          Y_2/(Y_1+e'_2\otimes T)
$$
in these coordinates. It is a subquotient of one $T$, since $Y_1$ contains the first basis vector tensored with $T$ and $Y_2\subset T^3$. Subquotients have no larger $\ell_M$ by Smith form. This proves (3).

For the cost $D$ of CP111-D, with truncation **before** the common limit, (2) also works by its exact-sequence additivity whenever $D(T)<\infty$. More precisely apply the calculation separately on each of the finitely many conditional regions with fixed roles and count, inserting their indicators in the averages. Split costs are finite by CP113-G §2. All the intermediate changes are subquotients of bounded powers of $F$. After division by $b_0$ we obtain exactly the split cost plus $kD(T)$ on each such region, using $D$ with that indicator. In a region where $k=0$ the full stage bound suffices even without finiteness of $D(T)$. No cancellation of infinite costs is used. Nor is (3) asserted on arbitrary repeated low lists with positive $k$.

## 4. Entropy budget

On either side write $u_j$ for the three low ranks divided by $b_0$, using annihilators on the high side. Let
$$
          t=\min\left(\min_j u_j,\ \min_{j<l}(1-u_j-u_l)\right).
$$
By injection into each single-color part, $T$ needs at most $b_0t$ generators. Indeed each such part has dimension at most the corresponding low rank and at most the codimension of the other two marks. Thus $\ell_M(T)\le b_0t\log M$. We have $0\le t\le1/3$ and $t\le u_j\le1-2t$. Binary entropy $H$ satisfies
$$
    \sum_{j=1}^3 H(u_j)\ \ge\ 3H(t)
         \ \ge\ 9H(1/3)t=\log(19683/64)\,t.                   \tag{4}
$$
The second step is the chord bound from concavity. Since $19683/64>307$, (3) gives the full ordinary CP111-R (3) at **every $M\le307$**, with no restriction on the magnitudes of any integer entries. Indeed multiply (4) by $k\le\min n_j$, and pay for the split part by CP113-G (2), where ranks and increments are unchanged. Complementation preserves entropy. Average and use concavity again for global ranks. More generally one can use any modulus satisfying $t\log M\le\sum_j H(u_j)$ pointwise on the contributing regions, or the corresponding averaged budget with $k$ inside. This includes larger moduli when $t$ is small and the entropy is appreciable. If $t=0$ there is no torsion.

For all-prime comparison with repetitions, it suffices to prove on the low and dual-low regions together
$$
                D(T)\le \sum_{j=1}^3 H(r(U_j)),               \tag{5}
$$
where $T=0$ on split regions, the three ranks on the right are the actual averaged ranks before repetition, and $D$ uses (1) of CP111-D. Indeed $k\le\min n_j$ even when roles change and split regions have zero initial cost. This is a sufficient target. The two witnesses in §2 do not prove necessity of this precise constant, since a price test can have additional residual slack. To see the concrete matrix in the low case, split the first two arms by opposite word bases, remove their selected rows, and restrict the third arm's word columns to the remaining rows. Its nonzero Smith entries give $T$. In the axes and diagonal convention one may take these entries of the matrix to be $\mathbf1_{J\subseteq I}$, where $J$ records the positions using the **low complement** in a selected diagonal word and $I$ the positions using that same axis in a remaining row word. Indeed use one axis as the low complement to the diagonal in every factor and expand the high words. This also applies after dualizing, with oriented bases. The unresolved issue is the simultaneous depth and prime bound for these interval incidence matrices in the harmonic limit. General lists with several cuts on each arm outside (1) of CP113-G require a further argument.
