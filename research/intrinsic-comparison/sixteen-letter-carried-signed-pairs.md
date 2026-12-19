# Signed projections for a carried complementary partition

The [balanced integral product](sixteen-letter-balanced-product.md) supplies positive cuts and the primitive discrete quotient refinements. The actual signed projection depends also on the complementary partition, as in the [native leakage test](sixteen-letter-parity-relabeling.md#a-complementary-projection-must-carry-its-complementary-partition). We obtain the native signed projections for a chosen pairing, and a common integral complement preserving all seven positive observations of one actual carried complementary partition. This does not identify the signed complements of every pairing with one literal word-cell decomposition, or prove the full signed score laws.

## A primitive signed decomposition on a chosen pairing

Fix the two bit cuts $X,B$ of a triangle and its parity cut $P$. Split by the intrinsic discrete flag, including the boundary $v=1/2$ in the grid. In a low bin the three types consisting of exactly one positive cut have equal multiplicity. On their coordinate generators $x,b,p$, replace $p$ by $p-x-b$, leaving the other two fixed. In a high bin the three types consisting of two positive cuts have equal multiplicity. Write $u,v,w$ for the $XB,XP,BP$ generators, respectively. Replace $v,w$ by $v-u,w-u$, and keep $u$. In each case this is a unit triangular basis change preserving both positive bit cuts and the same discrete bin. On the empty and full coordinates do nothing, and on a plane with three lines use $X,B$ as the two primitive axes.

The two literal bit projections of the resulting decomposition commute. On the parity cut, the projection onto $X$ is injective on the relevant rank block and is onto $X$ on that block; its image in the quotient by $P$ has kernel $X\cap P$ after projection. This is immediate from the low-bin calculation $p\mapsto x$, the high-bin projections $v\mapsto v,\ w\mapsto u$, and the plane calculation $x+b\mapsto x$. The complementary cut $Y$ to $X$ contains $B$ in the low bins and is contained in $B$ in the high bins. It is also complementary to $P$. Thus the native leakage at quantile $v$ is $v-(2v-1)_+$; integrating gives $1/4$. The image lattice on each bin is primitive, so its length modulo $p^a$ is $a$ times the same rank.

For a chosen triangle and both spectators perform this construction in an actual integral product decomposition. For a chosen pair of complementary triangles apply it separately to the two factors, with their two discrete-grid parameters. The exact product multiplicities guarantee the indicated equal-type pairings in every relevant cell. The modifications give the signed leakage on those chosen diagrams; the actual linear relabeling carries the resulting signed cuts along as subspaces. There is no step that resets a carried complement to a literal complement in the target chart.

## One complementary partition with all its positive cuts retained

Fix a physical hyperplane $K$ of form labels and a form $x\notin K$. Let $X$ be its upper cut. An integral retraction $e:L\to X$ preserving every positive mark in $K$ exists on every template of the balanced product.

- In the character-basis block, if $x$ is outside the base hyperplane $H$ and $K=H$, project onto the line of $q_x$ by its $v$-coordinate. If $x$ is outside and $K\ne H$, let $y_0$ annihilate $H\cap K$. All outside labels $q_z$ of $K$ have the same value of $y_0(z)$, opposite to that of $y_0(x)$. A unit linear functional using only $v$ and $f_{y_0}$ kills those $q_z$, is one on $q_x$, and kills the inside marks of $K$.
- If $x$ is inside $H$ but not in $K$, pair the characters $y,y+y_0$ with the same restriction to $H\cap K$. Keep the coordinate with $y(x)=1$, and send the other to its signed copy with coefficient $-1$ if the outside $K$ labels have $y_0(z)=0$, and $+1$ otherwise. Send $v$ to zero in the first case and to $\sum_{y(x)=1} f_y$ in the second. These formulas give a retraction onto the cut of $x$, kill the outside $K$ lines, and preserve the inside $K$ cuts.
- In the five-vertex root block, the functional $e_v-e_u\mapsto k(v)-k(u)$, using the defining binary form of $K$ with integer values zero and one, kills all edges in $K$ and takes value $\pm1$ on an active edge with label $x$. If $x$ is inactive its scalar cut is zero or full. Exterior powers, exterior thresholds, and the tensor-square upper-sum operation inherit the retraction by the integral split into $X$ and its kernel; the $K$ marks split in that decomposition. On the annihilator dual use the complementary transpose projector. Coordinate blocks are immediate.

The retraction also preserves the intrinsic discrete steps for the triangle with labels $x,b,x+b$, where $b\in K$. To see this, write $B,P$ for the other two cuts. The retraction fixes $X$ and preserves $B$. For $w\in P\cap(X+B)$, write $w=x_0+b_0$; then $e(w)=w-b_0+e(b_0)\in X\cap(P+B)$. This checks the only nontrivial cyclic term in the middle step; the pair intersections map into themselves or into $X\cap B$. The other steps follow from the same inclusions.

## A common integral complement without choosing a simultaneous basis

Now let $\tau$ be the actual involution carrying $x$ to $x+b$ and fixing $K$ pointwise as form labels. The regular copies of the balanced model realize this transport integrally. It exchanges $X,P$ and preserves every $K$ mark and the triangle's intrinsic discrete flag. Write $A=e\tau|_X$, acting diagonally on two equal copies of $X$. On these copies set
\[
 V=\begin{pmatrix}0&-I\\ I&A\end{pmatrix},\qquad U=I-AV,\qquad
 f=U(e\oplus e)+V((e\tau)\oplus(e\tau)).
\]
Then $f|_{X\oplus X}=I$. Identifying $P\oplus P$ via $\tau$, its other restriction is the block matrix
\[
 UA+V=\begin{pmatrix}A&-(1-A^2)\\1-A^2&2A-A^3\end{pmatrix}.
\]
The entries commute and its determinant polynomial is $A(2A-A^3)+(1-A^2)^2=I$. The adjugate gives an integral inverse, with entries still polynomials in $A$. Thus $Y=\ker f$ is a common integral complement to $X\oplus X$ and $P\oplus P$. Both projections preserve every $K$ mark and the named discrete flag. The statements remain true over all residue fields and at every finite depth. In particular for any preserved subspace $Q$, retraction along $Y$ gives
\[
  r(Q\cap Y)=r(Q)-r(Q\cap X).
\]
On each discrete grade preservation of $B$ and the calibrated positive ranks give $B\subseteq Y$ below the median and $Y\subseteq B$ above it. For the actual spectator restrictions in $K$, the same splitting gives the native graded leakage and its fixed-depth lengths on the same integral maps. This construction is made for the specified triangle and carried partition, not by assigning a universal complementary projector to an upper cut alone.

The remaining step is to identify signed complements coherently across all three original chart pairings and their finer score flags. The chosen-pair tensor construction and the carried-partition retractions solve restricted signed comparisons, but do not by themselves establish that identifications taken from different pairings agree on a single native signed atlas.
