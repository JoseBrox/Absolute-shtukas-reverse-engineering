# Control of all occupancy sectors in the four-cycle torsion construction

This supplements the [integral four-edge construction](four-edge-parity-torsion.md), with opposite edge coefficient sublattices $A,B$ and the other pair **equal**, $C=D=M$. Each is a root partition lattice in the same coefficient lattice $K$. Let $\bar K=K/M$, $\bar A=(A+M)/M$, $\bar B=(B+M)/M$, $S=\bar A\cap\bar B$, and let $I$ be the image of $A\cap B$ in $\bar K$. The additional torsion beyond the one-particle cokernel is **exactly**
$$
                            S/(I+2S)
$$
in the two-particle sector; the other three sectors are torsion-free. In particular for the occurrence construction of a **finite** abelian group $G$, the entire torsion subgroup of the raw four-edge image cokernel is
$$
                                    G\oplus G/2G .                     \tag{1}
$$
This statement concerns the base lattice before the common multiplicity factor; that factor repeats the result. It computes not just the existence of a summand but the full torsion of this specified input family. For an arbitrary finitely generated $G$ the correction is still the stated elementary two-group, hence the odd-primary torsion is always exactly that prescribed by $G$.

## Two occupied sites

The two unpinned word locations initially are the two opposite-site configurations $X=03$ and $Y=12$. The other four locations are the adjacent configurations $01,23,02,13$, respectively named by their edge classes $A,B,C,D$. The token move graph is bipartite between the two locations $X,Y$ and the four adjacent locations, so changing all adjacent basis signs makes every move relation an ordinary difference. The entire table of local relations is
```
location   pin coefficient   move to X   move to Y
01 = A            A              M           M
23 = B            B              M           M
02 = C            M              B           A
13 = D            M              A           B
```
Indeed a move exchanges the occupied endpoint of a physical edge with its free endpoint, and the other particle stays put. A selected edge pins the configuration occupying both endpoints, so the pin column has exactly the displayed coefficient lattice. The projection of the relation lattice to the four adjacent coordinates has image the independent direct sum of the indicated row sums $A+M$, $B+M$ and two copies of $A+B+M$. All of these are saturated in $K$: they are again root partition spaces, from the connected components of the union of spanning trees. Hence the cokernel on these four coordinates is free, and taking the kernel on $X,Y$ loses no torsion.

The first row already supplies $(m,-m)$ for all $m\in M$ in this kernel. Quotient $K\oplus K$ by these vectors and use coordinates $(x+y,\bar y)\in K\oplus\bar K$. The residual relations from the first two rows now have second coordinate zero and first coordinate in
$$
                             N=(A\cap M)+(B\cap M);
$$
every element of $N$ occurs. The last two rows supply $(a+b,t)$ and $(a+b,-t)$ for $a\in A$, $b\in B$, $a+b\in M$, $t=\bar a=-\bar b$. These two sets project onto $S$ in the second coordinate. It is saturated in $\bar K$, since both $\bar A$ and $\bar B$ are saturated (their preimages are $A+M$ and $B+M$). So the cokernel of this second projection is also free.

Put $L=(A+B)\cap M$. For a fixed $t$ the choice of $a+b$ in the last paragraph is unique modulo $N$. Adding the relations with opposite second coordinate therefore yields exactly $N+2L$ in the first coordinate: any cancellation is a sum of such opposite pairs, since each of the two families is itself an additive subgroup. Its torsion equals $L/(N+2L)$ because $L$ is saturated in $K$. To identify this with the asserted answer, send $t$ to $a+b\bmod N$. This is surjective $S\to L/N$. Its kernel is precisely $I$: if $a+b$ lies in $N$, subtract its $A\cap M$ and $B\cap M$ parts to make the two representatives negatives of each other, with the same class $t$; conversely an actual intersection representative gives sum zero. Passing modulo two gives $S/(I+2S)$.

## Other occupancies and the full torsion

With no particles there are no relations. With four particles there are only pins, contributing $K/(A+B+M)$, which is free. With three particles use the vacant site rather than the occupied triple as the word label. The two opposite $M$ edges pin every vacancy site on $M$ (each edge pins the two vacancies outside itself), so first quotient by $M$ at all four sites. Those two edges now make no further relations. The remaining edges $A,B$ are disjoint. On the two endpoints of $A$, the $B$ pins give two copies of $\bar K/\bar B$; its move then identifies along the image of $\bar A$. This image is saturated because $A+B+M$ is saturated in $K$. Changing a sign on one endpoint makes the relation a difference, giving a free quotient. The other two endpoints are symmetric. Thus no extra torsion arises in the three-particle sector either.

The one-particle computation in the four-edge theorem gives the torsion of $\bar K/I$. In the occurrence construction $\bar K/I=G$. If $G$ is finite, $I$ has full rank, and the saturated module $S$ containing it is all of $\bar K$. Hence the elementary correction is exactly $G/2G$ and (1) follows. In the general case $\bar K/S$ is free, so the same formula on $S/I$ gives the elementary correction described above without assuming $G$ finite. In particular the full torsion for a cyclic prescribed group is $\mathbb Z/m\oplus\mathbb Z/\gcd(m,2)$, including a trivial second summand when $m$ is odd.

**Independent finite checks.** The [occupancy test](../../computations/four_cycle_controlled_torsion.py) translates the actual columns for every occupancy into exact integer Smith problems. It computes the predicted correction for presentations that may have free rank by forming the two quotient partition spans independently and reducing the original relation matrix at two. It compares with two different exact Smith routines, including many cyclic examples and signed multi-relation presentations. Only the analytic proof above generalizes this to all presentation sizes.
