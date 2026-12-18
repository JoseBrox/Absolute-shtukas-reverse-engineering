# A triangle on the fixed parity sheet realizes faster normalized escaping torsion

**Result.** With only the three physical edges of a triangle and graphically totally unimodular scalar columns on the binary parity sheet, one can concentrate mixed torsion at arbitrarily fresh primes or at growing dyadic depth and retain normalized escaping charge at least $\log2/24$ (before Gaussian cell mass). A different sparse recurrence improves the tail outside every fixed **finite set of prime-depth pairs** to $\log\lambda/8$, where $\lambda>1$ is the positive root of $\lambda^5=\lambda^4+1$ (the plastic constant, about $1.3247$). These are lower bounds, not asserted global maxima. They use the actual three-particle sector, which therefore cannot be assumed free of odd torsion or omitted from a general upper bound. An isolated fourth site amplifies all triangle occupancy results by a factor two.

## Exact triangle row presentation by coefficient tags

Use three slots of abstract tags, each with a distinguished zero, and a finite list of coefficient labels given by three-slot tuples, including the zero tuple. Work in the root lattice $K$ on the coefficient labels. On physical edge $01$ assign the root partition by **slot 2** of the coefficient tuple; on edges $02,12$ assign the partitions by slots $1,0$, respectively. Equivalently, two scalar labels can be joined by an available root difference on an edge when they agree at the complementary slot. Any chosen tree inside every block provides actual columns of a reduced oriented incidence matrix, which is totally unimodular. If the union of the three coordinate equivalence relations connects all records, the scalar row rank is the number of records minus one.

With **two particles on the triangle**, identify a word by its one vacant site. At vacancy $i$ the other two occupied sites give exactly the pin by the root partition $P_i$ on slot $i$. The move on edge $(i,j)$ assigns a common scalar vector in the two vacancy coordinates $i,j$; that scalar vector is already pinned at the third vacancy. Since the scalar edge columns span $K$ in our connected cases, modulo the pins all moves together are exactly the diagonal image
$$
                             K \longrightarrow \bigoplus_i K/P_i .
$$
Each $K/P_i$ is the root lattice on its distinct tags (sum over each block); write its basis as $v^i_a$ for nonzero tags, anchored at zero. The actual cokernel of this sector therefore has the presentation
$$
                  v^0_{a_0}+v^1_{a_1}+v^2_{a_2}=0
                  \quad\text{for every record }(a_0,a_1,a_2),
$$
with $v^i_0=0$. This proof uses genuine lattice moves and pins. It does not merely give a quotient of the presentation, and it does not invert two. Arbitrary finite abelian groups can already be produced by recording modular-sum-zero tuples for a finite group $G$: two nonzero entries $a,-a$ identify the signed copies across slots, and triples $a,b,-a-b$ impose addition. The diagonal is full-rank on its target over $\mathbb Q$ for this example and its cokernel is exactly $G$. The sparse constructions below avoid this large coefficient alphabet.

With **one particle on the triangle** the three physical lines are the signless incidence columns $f_{01}=u_0+u_1,f_{02}=u_0+u_2,f_{12}=u_1+u_2$, a basis of an index-two sublattice $L$ of the physical word lattice. Within $K\otimes L$ the relation sublattice is the direct sum of the three saturated $A_e f_e$, where $A_{jk}=P_i$ at the complementary slot. Its quotient is free. Consequently the only torsion of the full triangle one-particle cokernel injects into the elementary quotient $(K/2K)$ from the physical index two. More precisely, for $b$ representing a class modulo two, a lift differs from $b\otimes u_0$ by $\sum_e c_e f_e$. Twice that lift is killed precisely if all three coefficients $\pm b+2c_e$ lie in $A_e$, by
$2u_0=f_{01}+f_{02}-f_{12}$. Such lifts exist exactly for
$$
                           \bar b\in\bar P_0\cap\bar P_1\cap\bar P_2\subset K/2K .
$$
That dimension is the nullity modulo two of the exact two-particle diagonal map. In particular if the latter map is square with finite cyclic cokernel $\mathbb Z/q$, it is zero for odd $q$ and one for even $q$. Occupancies zero and three on the triangle are torsion-free (only pins or none). The spectator bit gives two independent copies of every triangle calculation. Thus in the square cyclic case the full four-site torsion is **exactly** $(\mathbb Z/q)^2$ for odd $q$, or $(\mathbb Z/q)^2\oplus(\mathbb Z/2)^2$ for even $q$.

## Separate prime escape and depth escape with doubling

Use tags $X_i$ at slot zero, $Y_i$ at slot one and $Z_i$ at slot two, for $0\le i<m$, distinct within each slot. In addition to the zero tuple, record
$$
              (X_i,0,Z_i),\qquad (0,Y_i,Z_i),\qquad
              (X_i,Y_i,Z_{i+1})\quad(0\le i<m).
$$
In the cyclic version indices for $Z_{i+1}$ are read modulo $m$; in the open version use zero instead of the terminal $Z_m$. Each pair record connects to the zero tuple by a common zero slot, and each triple shares a nonzero tag with a pair. The coefficient graph is thus connected, with $3m+1$ records and scalar rank $3m$. The recipient root spaces have three sets of $m$ nonzero tags. The first two relations identify $X_i,Y_i$ and their negatives at slot two. The third gives $2X_i=X_{i+1}$ (or $2X_{m-1}=0$ at the open terminal). The square presentation has cokernel $G=\mathbb Z/(2^m-1)$ cyclically and $G=\mathbb Z/2^m$ at the open terminal. This uses formal distinct tags, so it remains exact without identifying two abstract values that happen to be equal in the quotient.

For cyclic $m\to\infty$ through primes, each fixed odd prime eventually fails to divide $2^m-1$, by the multiplicative-order argument. The full torsion is odd and its normalized prime-tail cost tends to $2m\log2/(16\cdot3m)=\log2/24$. In the open terminal the corresponding rate at prime two above every fixed depth is the same; the extra two elementary factors have depth one and do not enter that tail. In the fixed sheet with Gaussian scalar grids the all-high-only cell multiplies these lower bounds by its strictly positive scalar probability. No other cell's charge can cancel it.

## A faster finite-layer escape by an alternating sparse recurrence

Choose tags $x_0,\ldots,x_N$, each placed in slot $j\bmod3$ for $x_j$. Include the zero record, one record for each of $N-4$ relations
$$
                         x_j+x_{j-1}+x_{j-5}=0\qquad(5\le j\le N),
$$
and five one-tag records setting $x_1,x_2,x_3,x_4,x_N$ to zero. The three tags of every recurrence have pairwise different slots because the shifts are $0,1,5$ modulo three. Consecutive recurrence records share the tag $x_j$, and the first joins the pin for $x_4$, which in turn connects to the zero record. Thus the union graph is connected, and there are exactly $N+2$ records and scalar rank $N+1$ (take $N\ge5$). The triangle two-particle quotient is the square presentation on these $N+1$ variables, because each tag is nonzero and formal in its given slot. Sign-normalize $y_j=(-1)^j x_j$. The recurrence becomes $y_j=y_{j-1}+y_{j-5}$. Unit elimination on the four initial pins and the recurrence gives $y_j=c_j y_0$, where
$$
     c_0=1,\quad c_1=\cdots=c_4=0,\quad c_j=c_{j-1}+c_{j-5}.
$$
The final pin gives exactly the cyclic group $\mathbb Z/c_N$. For $j=5,\ldots,9$ the $c_j$ are positive. Choose positive constants bounding their ratios to $\lambda^j$ above and below on this first positive window and induct using the same recurrence for $\lambda^j$. This proves $c_N=\Theta(\lambda^N)$, without an unproved limit about prime factors of the recurrence.

The entire triangle spectrum with spectator is $G^2$ plus at most two elementary dyadic factors, by the one-particle calculation above. In any fixed **finite** set of prime-depth layers the charge is bounded independently of $N$ since the number of cyclic summands is bounded. But the normalized total tends to
$$
            \lim_N\frac{2\log c_N}{16(N+1)}=\frac{\log\lambda}{8}.
$$
Thus the same lower rate escapes every fixed finite union of prime-depth pairs. This argument makes **no** assertion that all the escaping mass is from new primes or from depth at one chosen prime in this recurrence. The separate doubling examples establish those stronger single-mode statements with their stated smaller rate.

**Reproduction.** The [exact occupancy test](../../computations/triangle_particle_torsion.py) builds the scalar columns from the tuple partitions, uses the actual parity generators, and independently computes every occupancy's integer Smith form by two algorithms. It checks both the separately escaping families and the faster recurrence (using its exact integer recurrence value rather than a numerical exponential approximation). This fixed-atlas result is a scoped obstruction to uniform prime-depth tail control over increasing TU row count, not a result about unrestricted Gaussian packets under changes of alphabet.
