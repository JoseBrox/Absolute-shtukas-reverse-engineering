# The ordinary raw image of three adjacent cuts on four original sites

**AP-007.26p.1.** On the stated good masks of the original two-balance window, three adjacent equal-name restrictions on four physical sites give separate images whose common meet has index \(d^{74}\) on the marked rank-625 factor, not \(d^{75}\). The two outer receivers share an actual square row. The jointly restricted image has rank 541; its quotient in the meet is \(\mathbb Z^{84}\oplus(\mathbb Z/d)^{16}\). A single integral frame describes all three separate images, their meet and the true joint image for \(d=2,14\). The true joint image for just the two disjoint outer predicates has one \(d^2\) axis where their separate-image meet has a \(d\) axis.

## 1. The actual four-site restriction

Use the [original two-balance chamber](rare-class-raw-loss-in-two-score-windows.md) and the [integral padding construction](exact-index-for-a-two-level-original-price.md). There are two rare singleton sites and \(n\) shared sites. In the fixed original all-high chamber the two rare names agree, say with shift \(a_i\in\{-1,0,1\}\), and the sum of the shared shifts equals \(-a_i\). The two original endpoint pairs use the same physical names. The other original control factors and common spectators are retained, with their inherited metrics. Common free factors may be carried throughout the calculation below.

Choose four designated shared sites, numbered \(1,2,3,4\). Predicate \(j\) requires the same original name at sites \(j,j+1\). On a fixed \(C/A\) mask of the other \(n-4\) shared sites, assume there are at least six genuine \(C\) slots and denote its free target by \(M_f\). Once the common rare name and the four designated names are fixed, the required free shared score lies in \([-5,5]\). The original running-score tensor basis gives a free \(A\)-core of score in \([-1,1]\). At a nonnegative running score, use the actual basis \((u,x,y)\) with labels \((-,-,0)\); at a negative score use \((u,y,z)\) with labels \((0,0,+)\), where \(z=x+y\). At each prefix these are unimodular bases of the next native factor, and the score stays in \([-1,1]\). Fill the remaining shift by the six genuine \(C\) slots. Their common output vectors have actual preimages at each chosen name. This padding works for each actual tensor term separately, including under any imposed subset of the three name predicates. It does not change any original score test.

In the native rank-five local target \(V=C\oplus A\), the original arms are
\[
 U_-=C\oplus\langle u,x\rangle,\qquad
 U_0=C\oplus\langle u,y\rangle,\qquad
 U_+=C\oplus\langle u+d y,z\rangle,
 \qquad z=x+y.
\]
Here \(C\) has the two genuine shared coordinates and \(d=2\) or \(14\), as in the two-balance comparison. Write \(R=\sum_i U_i^{\otimes2}\) and \(P=V^{\otimes4}\) on the designated sites. The retained raw target and original ambient target are
\[
 L=R\otimes P\otimes M_f,qquad
 M=V^{\otimes2}\otimes P\otimes M_f.
\]
On the factor \(P\), write \(J_{j,0}\) for \(R\) on sites \(j,j+1\) tensored with \(V\) on the others, and let
\[
 I_0=J_{1,0}\cap J_{2,0}\cap J_{3,0},
 \qquad H_0=\sum_i U_i^{\otimes4}.
\]
The actual separate images are \(J_j=R\otimes J_{j,0}\otimes M_f\); their lattice meet is \(I=R\otimes I_0\otimes M_f\), since the common outside factors are free. The actual joint image is \(H=R\otimes H_0\otimes M_f\), because all four designated names agree. The image descriptions follow in both directions from the literal labels and the original padding. In particular \(H\) is the image of the intersection of the original word restrictions, not a notation for \(I\).

## 2. A shared square row in the separate-image meet

Put \(c=u-dx\). In the basis \(c,x,z\) of \(A\), the three arms are
\[
 X=\langle c,x\rangle,\qquad Y=\langle h,w\rangle,
 \qquad Z=\langle c,z\rangle,
 \qquad h=c+dx,quad w=z-x.
\]
Define an alternating form \(\ell\) on the basis consisting of the two \(C\) coordinates and \(c,x,z\) by \(\ell(x,z)=1\), \(\ell(z,x)=-1\), and zero on all other ordered pairs. The ordinary pair image \(R\) is the kernel of \(\ell\) modulo \(d\). Indeed the extreme-arm squares generate all the pure \(A\) axes except \(x\otimes z,z\otimes x\), and \(w^{\otimes2}\) and \(h\otimes w\) supply \(x\otimes z+z\otimes x\) and \(d(x\otimes z)\) up to sign and the existing axes. The \(C\)-containing axes are full because the local arm sum is \(V\). This is an ordinary integral description, including composite \(d\).

The separate image on a designated pair thus requires coefficient equality modulo \(d\) for two coordinate words that exchange \(x,z\) on exactly that pair. The other physical positions and their coordinates stay fixed. For a finite graph \(G\) on \(r\) designated sites, whenever its individual actual images are these pair placements, the corresponding separate-image meet is obtained by requiring equal coefficients modulo \(d\) within each connected component of the coordinate-word swap graph. In each component, take the sum of its coordinate basis vectors and then every individual basis vector but one. This is a unimodular basis; the meet uses the first at unit scale and the others at scale \(d\). This establishes an ordinary integer congruence calculation, not just ranks over fields.

More explicitly, fix the support \(S\subseteq\{1,\ldots,r\}\) carrying \(x,z\). On the other sites the three other basis symbols do not move. In each connected component of \(G[S]\), the number of \(z\) symbols determines a swap component: transpositions on the edges of a connected graph generate the vertex permutations, and swaps of equal symbols make no change. The number of unit axes in the meet is therefore
\[
 \sum_{S\subseteq\{1,\ldots,r\}}3^{r-|S|}
       \prod_{K\in\pi_0(G[S])}(|K|+1).
\]
This lemma determines the **meet of separate images** only. It does not give the true joint image for a general graph.

For the four-vertex path the five terms grouped by \(|S|\) are \(81,216,189,60,5\), totalling 551. Thus \(P/I_0\simeq(\mathbb Z/d)^{74}\). Each receiver has 25 congruence rows. Their one redundancy is explicit: when all four sites are supported on \(x,z\), the words of two \(z\) letters form a graph with one square and two pendant edges. The square uses the disjoint swaps on \(12\) and \(34\); its two parallel sides for each outer receiver fix the other pair respectively at \(xz\) and \(zx\). If these rows are \(a,b\) and \(a',b'\), in consistent orientations, their common difference is
\[
 \theta=a-b=a'-b'=\ell_{12}\otimes\ell_{34}.
\]
For smaller supports, a nontrivial component is a single swap or a one-letter walk on a path. With four supported sites, zero or four \(z\) letters give a singleton, while one or three give a path. Thus the square is the only cycle. Replace its four rows by \(a,a',\theta\); together with the other 71 rows these generate the same primitive difference-row lattice and form a basis. There are 24 rows used by the first receiver only, 25 by the middle receiver only, 24 by the last receiver only, and the one shared row of the two outer receivers.

The square has a different effect for the **true joint restriction of the two outer pairs**. Its designated-site image is \(R\otimes R\): the two common pair labels are independent, and genuine free padding works for every literal term. In two primitive pair frames with one scaled axis each, its Smith exponents are
\[
 1^{576},\quad d^{48},\quad d^2.
\]
The separate-image meet \(J_{1,0}\cap J_{3,0}\) instead has \(1^{576},d^{49}\). On the single shared axis the two ordinary congruences require divisibility by \(d\) only once, whereas the actual tensor of the two pair images requires \(d^2\). The quotient of that meet by the true outer joint image is exactly \(\mathbb Z/d\). This also separates the index of the true outer joint image, \(d^{50}\), from \(d^{49}\) for their meet, even though both have full rank.

## 3. The four-name joint image and its ordinary quotient in the meet

Fix a physical \(C/A\) mask among the four designated sites, and fix a basis coordinate at each \(C\) site. Let \(k\) be the number of remaining \(A\) sites. The true joint image on this summand is
\[
 H_k=X^{\otimes k}+Y^{\otimes k}+Z^{\otimes k}.
\]
There are \(2^{4-k}\) copies for the same set of \(A\) sites. The image is full for \(k=0,1\). We prove its Smith form for \(k=2,3,4\).

The extremes generate the \(2^{k+1}-1\) ordinary coordinate axes omitting \(x\) or omitting \(z\). Quotient out those actual axes. For a set \(S\) of the \(A\) sites, let \(\overline W_S\) be the mixed projection of the product with \(w\) on \(S\) and \(h\) elsewhere. The empty set gives zero; for a singleton \(i\) write \(\overline W_{\{i\}}=dB_i\). Every surviving mixed term then uses \(z\) at \(i\) and at least one \(x\) from an \(h\). The identity
\[
 \sum_i B_i+
   \sum_{|S|\ge2}d^{|S|-2}\overline W_S=0
\]
comes from expanding \((h+dw)^{\otimes k}=(c+dz)^{\otimes k}\) and cancelling a common factor \(d^2\) in the free mixed lattice. Hence the mixed part of \(H_k\) is generated by \(dB_1,\ldots,dB_{k-1}\) and all \(\overline W_S\) for \(|S|\ge2\).

After removing the indicated \(d\) factors these columns are primitive independent. Grade the coordinates by the number of positions occupied by \(x,z\). In grade two let \(e_{ij}\) be \(z\) at \(i\), \(x\) at \(j\), and \(c\) elsewhere. The initial parts of \(B_i,\overline W_{\{i,j\}}\) are respectively \(\sum_{j\ne i}e_{ij}\) and \(-e_{ij}-e_{ji}\). This is the oriented incidence-column matrix for the connected subdivision graph of the complete graph on \(k\) vertices: row \(e_{ij}\) has entries \(+1\) at vertex \(i\) and \(-1\) at pair vertex \(\{i,j\}\). Delete vertex \(k\) and restrict to the rows of a spanning tree; removing leaves gives a determinant \(\pm1\). Thus the leading grade-two columns extend to an integral basis. The remaining \(\overline W_S\) begin at grade \(|S|\), have a coefficient \(\pm1\) there, and at that grade distinct sets have disjoint support. Successively completing these bases and removing higher parts of earlier columns proves integral primitivity of the full list.

Consequently
\[
 \operatorname{rk}H_k=3\cdot2^k-3,\qquad
 \operatorname{Sat}(H_k)/H_k\simeq(\mathbb Z/d)^{k-1}.
\]
In particular on all four \(A\) sites the extreme and mixed ranks are 31 and 14, and the ambient factors of \(H_4\) are \(1^{42},d^3\), with 36 missing rational directions.

Determine which saturation classes lie in the separate-image meet. In the \(B_i\) directions, represent a class by \((\lambda_i)_i\) modulo \(d\) and modulo a common constant, using the displayed integral relation. The only receiver rows which can see such a class modulo \(d\) are adjacent swaps in grade two, with \(c\) at each other \(A\) site. For an actual adjacent edge between \(A\) sites \(i,j\), this row is \(\lambda_j-\lambda_i\) up to orientation. Higher parts of the \(B_i\) are multiples of \(d\). Hence the class lies in the meet exactly when \(\lambda\) is constant on each of the \(b\) connected components of the induced physical \(A\)-site path. The torsion in the quotient of that meet by \(H_k\) is therefore \((\mathbb Z/d)^{b-1}\). This calculation is over \(\mathbb Z/d\) using literal coefficient differences and holds at composite \(d=14\); it is not reconstructed from separate first-depth ranks.

Summing the mask contributions gives
\[
 \operatorname{rk} H_0=16+96+216+168+45=541,qquad
 \operatorname{Sat}(H_0)/H_0\simeq(\mathbb Z/d)^{43}.
\]
There are twelve torsion factors relative to the meet from nonadjacent two-\(A\) masks (four copies of each of three choices) and four from noncontiguous three-\(A\) masks (two copies of each of two choices). The connected four-\(A\) summand contributes none to this relative torsion. Thus
\[
 I_0/H_0\simeq \mathbb Z^{84}\oplus(\mathbb Z/d)^{16}.
\]
The free summand means the true joint image is not even rationally full in the meet; the torsion is an additional obstruction within its ordinary rational span.

## 4. A single integral frame and exact cap formulas

The receiver row basis in Section 2 can be used simultaneously with the saturation basis in Section 3. On each \(A\) mask set one \(\lambda_i\) to zero. Replace the other \(\lambda\) coordinates by edge differences on the induced \(A\)-site forest and one component constant for each component not containing that site. Following paths from a root in each component shows that this change is unimodular. Among the resulting scaled saturation axes, one for each induced edge maps to its own grade-two adjacent swap row modulo \(d\); the remaining component-constant axes map to zero. These detected rows lie outside the square, since they have two \(x/z\) positions, not four. The unit axes of \(H_0\) are killed by all congruence rows.

Extend the primitive saturation basis to an ordinary basis of \(P\). On its complement the map modulo \(d\) to the remaining receiver coordinates is onto: the entire receiver row basis is primitive and the saturated image is already confined modulo \(d\) to its detected grade-two coordinates. For \(d=2,14\), choose a complement basis modulo each prime divisor with these remaining coordinates as distinct basis readings, and use the Chinese remainder theorem. The 37 spare complement directions allow correction of the determinant modulo \(d\) without changing the readings. The determinant-one change lifts to an integral unimodular change: elementary matrices generate the special linear group over each of the prime fields, and their coefficients lift independently by the Chinese remainder theorem. Subtract the required saturated detection axes from the complement to remove its readings on the previously isolated grade-two rows, modulo \(d\). This gives a genuine ordinary common basis, not incompatible prime-dependent choices of target witnesses.

In that basis the complete list is:

| Joint axis in \(H_0\) | Separate congruences on that axis | Number |
| --- | --- | ---: |
| Unit | None | 498 |
| Scaled by \(d\) | None | 16 |
| Scaled by \(d\) | First only, middle only, or last only | 9 each |
| Absent | None | 37 |
| Absent | First only | 15 |
| Absent | Middle only | 16 |
| Absent | Last only | 15 |
| Absent | Both outer receivers, not the middle | 1 |

The count nine for each of the three single-receiver scaled types is \(4+2+2+1\): one physical edge, with the two remaining sites in all their \(C/A\) choices and the two genuine \(C\) coordinates per \(C\) slot. The last line is the shared square row. The basis makes no claim that a source section of the meet can satisfy all the original name restrictions.

Set \(m_0=24\operatorname{rk}M_f\), \(m_1=\operatorname{rk}M_f\), and \(m=m_0+m_1\), allowing sums over good masks. The two values of \(\rho=0,1\) describe the genuine rare-pair scale \(d^\rho\) in the original ambient target. For a prime \(p\) and ordinary depth \(h\) write
\[
 v=v_p(d),\qquad E_j=\min(h,jv),\qquad
 C_h(S,A')=\log_p\bigl|S/(A'+p^hS)\bigr|.
\]
In the unrestricted raw lattice \(L\) the two separate and joint calculations give
\[
 C_h(L,J_i)=25m E_1,\quad C_h(L,I)=74m E_1,\quad
 C_h(L,H)=m(84h+43E_1),\quad C_h(I,H)=m(84h+16E_1).
\]
In the original ambient \(M\), sum the following rows with multiplier \(m_\rho\):
\[
\begin{array}{c|l}
 J_i&600E_\rho+25E_{\rho+1}\\
 I&551E_\rho+74E_{\rho+1}\\
 H&84h+498E_\rho+43E_{\rho+1}.
\end{array}
\]
The raw cap of \(L\) in \(M\) is \(625m_1E_1\). For the two outer restrictions, the one shared axis in each marked copy contributes an additional cap \(E_{\rho+2}-E_{\rho+1}\) to the true joint image relative to the separate-image meet in \(M\). These formulas measure ordinary fixed images, not fresh solutions modulo a prime power. For equal-rank nested lattices the corresponding real covolume ratio is their exact ordinary index in the inherited metric; the rank-deficient joint image has no full ambient covolume substituted for it.

**Exact replay.** The integer verifier (`computations/four-site-original-overlap/verify.py`) reconstructs the native word columns on every physical \(C/A\) mask, uses a primitive component-root frame for the meet, and checks Smith forms both in the ambient and in the meet for \(d=2,14\). A separate \(d=4\) algebra fixture tests a nonsquarefree modulus without asserting an additional native chart. It verifies all 64 simple physical graphs on four vertices against the independent forest count, the ordinary Smith form of the reduced 74 receiver rows, the disjoint outer-pair \(d^2\) axis, and actual residual padding for the retained name tests. The proofs above specify the native scope and the ordinary invariant factors independently of these finite checks.
