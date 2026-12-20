# Overlapping pairs and their common endomorphisms

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/af582996ff5fe024c84ec25a70e92b802ae9389d/research/foundations-rebuild/overlapping-pairs-and-their-common-endomorphisms.md).*

**AP-007.12h.** Put the two-word OR marks on overlapping pairs of word slots. On a connected graph of at least three slots the common endomorphisms over the integers are scalars. At 2 all extra directions are indexed by binary planes and proper three-colourings of the graph. They die on lifting by one level. In particular all three pairings of four word slots together have **only scalar endomorphisms over every commutative ring**.

There is also a local-to-global consequence. If the simultaneous marked module on a connected graph of at least three slots is the standard one at every prime-power depth, the integral comparison exists and is unique up to sign. This assertion requires one comparison of all marks at each depth. Existence from separate comparisons is a different test.

## 1. Operations on an edge

Use $V=L[D]$ for $D=\mathbf F_2^d$, $d\ge2$ and $L$ a commutative ring. Take a finite simple graph on the ordered slots. On $V^{\otimes k}$ put the full family of [AP-007.12f §1](recovering-the-word-metric-from-the-marks.md#1-the-two-word-marks) on each edge, leaving the other slots unrestricted. Each edge and each mark are named. In particular the low marks require at least one of the two letters on that edge to have $x(i)=1$ for a specified nonzero linear form $x$. The other marks are sums with $q_a$ in either position.

For a binary plane $P\le D$ write $P^\times=P\setminus\{0\}$, and $f_P$ for the sum of its three nonzero coordinate functionals. Use $e_w$ for the word basis element indexed by a tuple $w$. Call $w$ a proper colouring by $P^\times$ if its entries are in that three-element set and adjacent entries differ.

**Theorem.** For a connected graph $\Gamma$ with $k\ge3$ the endomorphisms preserving all the marks are uniquely
$$
      bI+\sum_{P}\sum_{w\text{ proper by }P^\times}
                  z_{P,w}\,e_w f_P^{\otimes k},\qquad 2z_{P,w}=0.    \tag{1}
$$
In an isolated edge one has the same formula with the additional free generator given by the flip. A single isolated vertex has its full matrix ring.

To see sufficiency, any proper colouring uses two distinct nonzero letters of $P$ on each edge, so the extra term on that edge is one of the terms allowed in AP-007.12f. Equivalently a low mark either contains the output or is killed by the input functional, and $f_P(q_a)$ is zero or $-2$.

## 2. Necessity

In the two-word theorem the coefficient of an extra term is read from the matrix entry $ii\to ij$ for distinct nonzero $i,j$, after choosing $P=\langle i,j\rangle$. These entries vanish on the identity and flip, whose two coefficients are read separately using $0i$. In (1) every proper output uses at least one edge so its plane is determined, and its coefficient is read on a constant input of one of the three letters. Such an input cannot equal that output. The identity can be read on the zero word. Thus all the indicated operators, before imposing $2z=0$, extend to a basis of the ambient integral matrix module. In particular with unrestricted spectator slots we can use arbitrary matrix coefficients on those slots, the extra coefficients killed by 2. This also follows by fixing each spectator input and output separately.

First take the path $12,23$ on three slots. By the edge formula for $12$ the input $(i,0,k)$ has output
$$
             e_i\otimes e_0\otimes A e_k
                + e_0\otimes e_i\otimes B e_k .
$$
By the formula for $23$ the same output is
$$
             C e_i\otimes e_0\otimes e_k
                + D' e_i\otimes e_k\otimes e_0 .
$$
For each $k$ choose $i$ nonzero and different from $k$. Comparing the middle letter $i$ gives $B e_k=0$. Reversing the argument gives $D'=0$. The remaining equality for all $i,k$ forces $A,C$ to be the same scalar identity.

Subtract that scalar. A nonzero output row $(i,j,k)$ must use two ordered pairs of distinct nonzero letters. By the two edge formulas the row belongs simultaneously to
$$
      f_P\otimes f_P\otimes V^\vee,\qquad
      V^\vee\otimes f_Q\otimes f_Q,\qquad
      P=\langle i,j\rangle,\quad Q=\langle j,k\rangle .
$$
If the planes differ, choose a middle input belonging to $P^\times$ outside $Q$ and conclude that the first row is zero. Otherwise the intersection consists exactly of multiples of $f_P^{\otimes3}$, by fixing one input on each side inside $P^\times$. These multiples are killed by 2. This proves the path formula.

Now cover the connected graph by its paths of two edges, imposing the conditions of each path separately. On any such path with spectators, the part with the identity on the path is seen by fixing the path input to be all zero. In particular every zero on any input slot forces a zero **letter** in the corresponding output position, because that slot lies on a path and all extra terms for that path kill the input. This last assertion alone does not determine the identity part with spectators. We give the gluing argument explicitly.

Suppose (1) holds on a connected set of slots $S$ of size at least three, and add an edge from a slot $i$ there to one new slot $l$. Use the formula on $S$ with spectator $l$, and the path formula on $j,i,l$ for a neighbour $j$ of $i$ in $S$. On the input with all $S$ letters zero and arbitrary letter at $l$, the former gives zero letters on $S$ and a matrix $A$ on $l$. The latter gives the unchanged letter on $l$ and an output independent of that letter on the other slots. Hence $A$ is a scalar identity. Subtract this scalar. On setting the three path inputs to zero, every remaining term from $S$ vanishes because $i$ is zero. This removes the path identity part too.

The two remaining descriptions force each output to be proper on $S$ and on the path, and their planes to coincide, by the shared distinct letters at $j,i$. Their input factors then intersect in multiples of the product on the union of the slots. This follows by fixing input letters in $P^\times$ as for the path. Induction gives (1) on a spanning tree. To add any other edge use a two-edge path containing it. The residual terms again vanish with zero path inputs, so its path identity part is zero. The same row argument enforces the additional properness condition, proving (1) for the full graph.

For disjoint components take the tensor products of the indicated operator lists. A coefficient is arbitrary on products of free terms, and is killed by 2 as soon as a single extra term occurs. Indeed the lists extend to integral bases as above, so each component imposes precisely its own coefficient constraints in the joint basis. In particular for a matching of $q$ named edges covering its slots, with flip group $G=(C_2)^q$, the free part is $L[G]$. At a single edge we use all the terms of AP-007.12f, including the flip.

## 3. Reduction, units and integral recognition

Let $P_\Gamma(3)$ denote the number of proper colourings by three named colours. There are $(2^d-1)(2^d-2)/6$ binary planes, by counting their ordered bases. Thus for connected $k\ge3$ in characteristic two the number of extra basis terms is
$$
                  \frac{(2^d-1)(2^d-2)}6\,P_\Gamma(3).
$$
Two distinct pairings of four slots give a square with 18 proper three-colourings. All three pairings give the complete graph, with none. For the native $d=3$ the square has 126 extra directions, the complete graph zero. This statement concerns the four slots of the two-word presentation with all its labels.

In the connected case $k\ge3$, (1) on reduction from $2^{a+1}$ to $2^a$ has only the scalar part left. For $a>1$ an element at level $a$ is invertible exactly when its scalar is a unit. Over $\mathbf F_2$ an invertible endomorphism must have scalar 1 by the zero input word. Group each remaining term as $w_P f_P^{\otimes k}$ for a linear combination $w_P$ of proper colourings. Different planes give zero cross products, since a proper output contains two letters spanning its plane. Thus the unit condition is
$$
                          f_P^{\otimes k}(w_P)=0
                                      \quad\text{for every }P.      \tag{2}
$$
Indeed a value one kills $w_P$ under the full endomorphism, and when all are zero the extra part squares to zero. These invertible matrices have mark-preserving inverses by the same formulas. At odd depths only the scalar rule is needed.

Now suppose an integral module with labelled sublattices is simultaneously isomorphic to the connected model at every finite prime-power depth. As in [AP-007.12f §3](recovering-the-word-metric-from-the-marks.md#3-from-local-marked-modules-to-one-global-metric), compactness gives local integral isomorphisms, and the linear carry equations give a common rational comparison. Relative to the latter every local change is scalar by (1). Multiply by the positive rational number with the required finite valuations to make the single rational comparison integral and invertible everywhere. This produces the common integral chart, unique up to sign. It recovers a single word metric shared by the edge descriptions.

One can also recognize the chart by solving for the rational line of simultaneous comparison maps. In fixed integral bases take a primitive integral vector of that line. It is an integral isomorphism as soon as the stated local hypothesis holds, since any integral isomorphism has primitive entries and the only primitive vectors of the line differ by sign. No search over metrics enters this procedure.
