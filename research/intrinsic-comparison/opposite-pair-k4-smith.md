# Exact K4 parity torsion under two opposite-edge hypotheses

Work with actual positive binary parity cuts on the six edges of the four-site sheet, with no added coordinate pins. Let the coefficient lattice be $K$, and let $A_{ij}$ be the coefficient sublattice on each edge. Assume the scalar columns form a totally unimodular array of full effective rank, so all sums of edge sublattices are primitive and their total is $K$. Two hypotheses traditionally thought to simplify a genuinely four-edge transfer in fact sharply limit its arithmetic. The first converts the whole six-edge diagram to **one** copy of the triangle vacancy group, not two. The second removes all odd and higher-depth torsion.

## Equal coefficient lattices on opposite edges

Assign $A,B,C$ to pairs $(01,23),(02,13),(03,12)$ respectively, and write
$$
      \Phi:K\longrightarrow K/A\oplus K/B\oplus K/C
$$
for the diagonal map. In occupancy one the torsion is $(\mathbb Z/2)^k$, where $k=\dim_{\mathbb F_2}\ker(\Phi\bmod2)$. In occupancy two the **entire** cokernel is $\operatorname{coker}\Phi$. Occupancies three and four are fully pinned; occupancy zero is free.

For occupancy two, form pairs of opposite two-particle words. For pair $i$ use the integral basis consisting of one representative $X_i$ and the difference $Y_i$ between its other word and $X_i$. Its ordinary pins pin both $X_i,Y_i$ by $A_i$, where $(A_1,A_2,A_3)=(A,B,C)$. The two physical edges in opposite pair $i$ give, together, all four plus joins between the two remaining word pairs $j,k$, with coefficients $A_i$. Subtracting these relations gives exactly the independent conditions $A_iY_j=A_iY_k=0$ and $A_i(X_j+X_k)=0$. Every $Y_j$ is therefore pinned by $A+B+C=K$. After this elimination the target is $\bigoplus_i K/A_i$, and $X_j+X_k$ with a coefficient in $A_i$ is exactly its diagonal move (the missing $i$ coordinate is already pinned for that coefficient). Those coefficient spaces span $K$, proving the cokernel assertion integrally.

For occupancy one use the actual integral basis $u_0$ and $P_i=u_0+u_i$, $1\le i\le3$, of the physical word lattice. Their opposite lines are $H-P_i$, with $H=u_0+u_1+u_2+u_3=\sum_i P_i-2u_0$. Thus the relations from opposite pair $i$ become $A_iP_i$ and $A_iH$. As the $A_i$ span $K$, all of $KH$ is killed. Equivalently the quotient is
$$
          \left(K\oplus\bigoplus_i K/A_i\right)/
                       \operatorname{im}(-2I,\Phi).
$$
Projection to $K/2K$ has free kernel $\bigoplus K/A_i$, so any torsion is killed by two. A class $b\bmod2$ has a lift killed by two precisely when $\Phi(b)$ is twice an element in the indicated free sum. This proves the claimed torsion rank. Finally the triangle of edges avoiding any vacancy meets one edge of each of the three opposite classes, so its pin kills $A+B+C=K$ in every vacancy coordinate. This proves the remaining sectors.

For graphic root-lattice scalar columns, $\operatorname{coker}\Phi$ is precisely the three-slot triangle vacancy presentation and can have arbitrary finite torsion. For a finite square cyclic vacancy presentation it gives one $\mathbb Z/q$ if $q$ is odd, or $\mathbb Z/q\oplus\mathbb Z/2$ if $q$ is even. Thus every repeated transfer block or Mahler recurrence on the triangle has a **six-edge** K4 counterpart with an exact Smith description, but with **half** the row-normalized charge of the original triangle plus spectator. Adding opposite copies of the edges is not a route to improve the escaping rate in this family.

## One opposite pair is full, without equality elsewhere

Assume only $A_{01}=A_{23}=K$. Set $B=A_{02}+A_{13}$ and $C=A_{03}+A_{12}$. Then the only torsion, in any occupancy, is
$$
                    (\mathbb Z/2)^{\dim(\bar B\cap\bar C)}
$$
in occupancy one, where bars denote images in $K/2K$.

In occupancy one the full relations identify $u_1=-u_0$ and $u_3=-u_2$. The remaining relations on the two physical coordinates $X=u_0,Y=u_2$ are exactly $B(X+Y)$ and $C(X-Y)$. The signless pair is an index-two physical basis; its quotient inside that sublattice is free because $B,C$ are primitive. A class represented by $b$ in the index-two quotient lifts to a class killed by two if and only if $b\bmod2$ belongs to both coefficient sublattice images, by the two signs of the same $b$ on this pair. Thus this is exactly the claimed elementary group. In occupancy two the ordinary pins of the full edges kill the words $01,23$, and their four mixed joins identify the remaining two pairs of words with opposite signs in a single copy of $K$. The other edge cuts then impose precisely $B+C$ there (each provides its coordinate pin and any remaining move also has that coefficient). Its quotient is free since $B+C$ is primitive. Occupancies three and four are wholly pinned: every triangle avoiding one vacancy contains one of the two full edges. So neither a genuinely odd prime nor arbitrarily long dyadic depth can survive this full-opposite-edge augmentation.

**Controls.** The [exact checker](../../computations/k4_pinned_transfer.py) checks actual nonzero Smith forms by occupancy, using graphic TU coefficient partitions. It includes periodic triangle transport records replicated across all six edges, several 2-primary transfers, and independent random full-opposite-pair choices. The two exact formulas above are proved for any coefficient system satisfying the stated saturation hypotheses, not just for those graphic tests.
