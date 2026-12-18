# One literal physical-bit chart for all six edges and both split orientations

This gives one actual finite integral chart on **all six edges** of the four-bit alphabet. On each edge it contains both orientations of the split, both biases of each orientation, all four quarter singletons, and each of these marks carried by any subset of its two physically unused coordinate bits. The fifteen bit joints are literal as well. Contrasting with the two-adjacent and three-star constructions, a cyclotomic multiplicity makes six distinguishable shear statuses available **without a bad prime**. The result verifies a specified set of physical covariance, comparability, independence and all-prime rank tests. It does not claim arbitrary parity carries, descent through arbitrary changed alphabets, or uniform all-prime/depth price closure.

## 1. Exact parameters and literal row ledger

Normalize covariances by \(\log 2\). Let
\[
 p=1-\tfrac38\log _2 3,\quad \Delta=p(5p-2),\qquad
 s=.0192,\quad t=.0042
\]
with exact rational population masses. Here \(p\) is an entropy parameter, not a prime. For positive \(a,b\), put
\[
 q=sa+tb,\qquad G=6(sa^2+tb^2)-16q^2,\qquad
 A=2p+3a-8q,\quad B=2p+3b-8q .
\]
Choose \((a,b)\) in the sup-norm box of radius \(10^{-6}\) about the rational point \((.11070236,.22344843)\) satisfying
\[
         sA^2=\Delta+5G,\qquad tB^2=\Delta-G .
\]
The [exact checker](../../computations/check_two_orientations_literal_all_six.py) proves existence by a contraction on that box: use the rational inverse Jacobian at the rational box center and midpoint of the certified entropy interval. Rational interval arithmetic gives derivative sup-norm \(<1/100\) and movement of the center \(<10^{-7}\). It also certifies \(0<A,B<8p\) and \(f^2=2p-4p^2-2G>0\). No decimal approximation is an identity in the proof.

Let \(n=20{,}000\) and put exactly \(n/16\) rows on each word of \(\{0,1\}^4\). Each original bit \(B_i\) is its literal sign \(2w_i-1\) on every row. For \(i=1,\ldots,4\) reserve two populations of rank-three packets supported on a directed physical arc changing only coordinate \(i\) from \(0\) to \(1\). Use the four vertex-disjoint arcs
\[
       0000\to1000,\quad1001\to1101,\quad0100\to0110,\quad1010\to1011 .
\]
Here “vertex-disjoint” refers to endpoints as physical word cells. Each packet has one source row \(j\) in the lower state and two rows \(i_-,i_+\) in the upper state. At each site there are \(sn=384\) ordinary and \(tn=84\) rich packets.

Attach twelve incidence scores \(D_{ij}\) for \(i\ne j\). In a packet at \(i\), only the three \(D_{ij}\)'s with first index \(i\) are nonzero. On its targets give these the two opposite vectors \(\pm 2r\), with \(r\) of signs \((+,+,+)\) except one uniformly rotated minority \(-\). Use zero at source. The diagonal contribution per incidence is \(8(s+t)\) and each same-first-index cross contribution is \(-8(s+t)/3\). On unused rows insert the literal opposite pairs of the vector that is \(+1\) on all three incidences of the site and zero elsewhere (use \(8(s+t)n/3\) total rows per site). Then add \(n(1/4-32(s+t)/3)\) single-axis \(\pm1\) rows per incidence. Each of these row counts is even and nonnegative; allocate opposite pairs within each physical word before moving to the next one, then use remaining zeros. All capacities, conditional means zero on each word, and full covariance \(I_{12}/4\) are verified in the checker.

For edge \(e=\{i,j\}\), form \(E_e\) as follows. Use raw scores \(2a,-a,-a\) on each ordinary packet and \(2b,-b,-b\) on each rich packet at either \(i\) or \(j\), listed with source first; elsewhere the raw score is zero. Add \(4q(B_i+B_j)\). The resulting \(E_e\) has mean zero, is orthogonal to all bits and \(D\)'s, and has variance \(W=2G\). Two edges sharing one site have \(E_e,E_{e'}\) covariance \(G\); two disjoint edges have covariance zero. Indeed the one-site raw variance is \(6(sa^2+tb^2)\), and projection to the moved bit subtracts \(16q^2\) from the corresponding one-site comparison. The six \(F_e\)'s are independent scalar unit sign fills, independent also of the word ledger.

Use both literal diagonal split orientations and the following raw singleton scores:
\[
\begin{split}
 C_{e,i}^{\sigma}&=B_i+\tfrac12 B_j+\sigma D_{ij},\qquad
 C_{e,j}^{\tau}=B_j+\tfrac12 B_i+\tau D_{ji},\\
 U_{e}^{\sigma,\tau,\mathrm{raw}}
     &=p(B_i+B_j)+2p(\sigma D_{ij}+\tau D_{ji})+E_e+\sigma\tau f F_e .
\end{split}
\]
The labels \((\sigma,\tau)\) are the physical values at \(i,j\). If examining the packet at the other endpoint, first refer to the label by its sign at the moved coordinate. Each base row is understood as a block with the same free rank-eight cyclotomic multiplicity and the same six independent sign registers; real scores are constant on the appropriate multiplicity slots. Thus the full integer rank is \(20{,}000\cdot8\cdot64\), with the same normalized physical weights as the displayed ledger.

## 2. Six primitive statuses over every prime

Let \(\mathcal O=\mathbf Z[\zeta_{30}]\), free of rank eight. On a packet at a site belonging to the singleton edge, its target orientation is the physical label of the moved bit times the packet's incidence sign \(r\). Choose the resulting high and low targets \(h,\ell\). The fixed order of the raw scores is high target, source, low target. Its width is \(8p\) and its source-minus-low gap is \(A\) on ordinary packets or \(B\) on rich ones. On each chosen score block use a singleton change of basis
\[
       j\otimes x\longmapsto j\otimes x+\ell\otimes(u x),
       \qquad u\in\{0,1,\zeta_{30},\zeta_{30}^{\,2},
                         \zeta_{30}^{\,3},\zeta_{30}^{\,4}\}.
\]
This is an integral unipotent map. Differences of distinct status entries are units: differences with zero are roots of unity; for differences of other entries the nontrivial order is one of \(30,15,10\), and \(\Phi_m(1)=1\) for these orders. Alternatively, the checker verifies multiplication by every pairwise difference has integer determinant \(\pm1\).

To compare two same-orientation flags with identical statuses, use their common basis. With distinct statuses \(u,v\), the two source graphs in the source-plus-low quotient are complementary \(\mathcal O\)-summands since \(u-v\) is a unit. Thus their relative grade match exchanges the two entire source/low blocks, losing the product of the source-minus-low gaps per multiplicity row. For opposite orientations the common basis is the two target blocks and the source shifted by **both** indicated target maps. It gives the raw matching in both flags, regardless of the two statuses. Every pivot here is an integral automorphism and works after arbitrary coefficient base change, in particular every prime and finite precision for the displayed rank modules.

On **ordinary** packets set the status to \(0\) or \(1\); for each of the three incidence edges choose which outer sign gets \(1\), regardless of the moved-bit label. Take each of the eight selector tuples equally often at each minority index, so each joint type has \(384/24=16\) packets. On **rich** packets assign each incidence edge its own disjoint pair from the six-status palette, one for each outer sign (again independent of moved-bit sign). Rotate minority indices uniformly, \(84/3=28\) packets per type.

Every sheared singleton keeps the original upper bit filtrations: when the source changes, the moved bit increases and all others are fixed. It also preserves both orientations of every split. On an incident split oriented at the moved site, its center increases by 2 and its residual changes by at most 2. In the opposite orientation its center increases by 1 with constant residual. A nonincident split is constant on the packet. If such another mark carries the moved bit, its target-minus-source gap only increases. In particular all actually unused spectator bits are constant on a singleton's own packets. Their two complementary cuts are respected, so carrying any subset literally adds those bit scores without changing these relative matchings. The physical bit flags themselves have never moved.

## 3. Pair identities, including disjoint-edge and exact word tests

The squared norm of every singleton remains \(2p\). On the same edge, labels differing in just one sign lose \(X=sA^2+tB^2\) at the other vertex, precisely where they have the same moved-bit sign and distinct statuses. Labels differing in both signs lose nothing. Their raw covariances are \(6p^2-2p+2W\) and \(K=2p-4p^2\) respectively. The equations give \(X=2\Delta+4G=2\Delta+2W\), so all distinct same-edge comparisons are exactly \(K\).

On adjacent edges, consider their common site's packets. At opposite physical common-bit signs their target orientations agree for two thirds of the minority choices; statuses differ on half of the ordinary selector tuples and on all rich packets. Thus they lose \(P=(sA^2+2tB^2)/3=\Delta+G\). At equal common-bit sign the same-orientation proportion is one third, hence the loss is \(P/2\). The raw adjacent covariance \(p^2+G\) becomes \(K\) for disjoint quarter events and the uniform value \(M=p^2+G-P/2\) for intersecting quarter events. On all other packets only one bare singleton can be sheared, and the other is constant across those rows. It remains grade-preserved even after adding any allowed carried spectators, because any moving bit it carries has a nonnegative target-minus-source gap. Two edges with disjoint sites therefore have independent bare scores in this rank-comparison sense, with zero comparison, and their carried interactions are exactly the original bit-carry terms. The same monotone packet argument prevents any new corrections for splits and pure bit joints. Own fine/merged comparisons against either orientation are \(2p,p\); all other bit and split comparisons are their raw coefficients plus the diagonal residual covariance determined by the ledger.

The checker verifies the exact rank pair block pivots, all 144 selector/target-frequency cases per site, and then enumerates the actual physical word tables on all **207** named marks: 21,528 unordered pairs including diagonals, 257 canonical contingency classes, no conflicting covariance, 3,545 comparable and 457 independent tests. The covariance comparison is symbolic in \(p,K,M\); the exact equations above realize the symbols. Unlike a formal covariance census alone, the construction realizes physically disjoint and adjacent edges in the same common integral rank space. Independent tensor repeats give the corresponding Gaussian pair limits, without proving additional identities for unlisted observations.

## 4. Native scope and remaining restrictions

In the unshifted homogeneous root lift of CP-222, the one-bit slope detection of the adjacent chart now tests every site. A distinct-status pair at the ordinary packets loses its transposition if that site's slope is positive: all source graphs reduce to the source plane. A negative slope and a nonzero unit status instead make its graph reduce into the low-target plane, changing its comparison with the actual moved-bit cut. All packet changes have the same respective signs, and each site has positive ordinary mass. Thus preserving these named residue ranks in that **fixed saturated homogeneous model** forces \(t_i=0\) at all four sites, rather than only equality of slopes. Unit differences equally let one use rich packet comparisons: the sign-sensitive source or target comparison has eight copies of \(R_N/(z^{|t_i|})\) on its nonzero side. This does not show that every native model must have zero slopes or identify chart prices after arbitrary re-presentation.

The finite atlas accepts exactly the listed coordinate-bit carry tests. It neither makes arbitrary parity maps commute with the singleton shears, nor identifies raw or primitive score kernels after changing the alphabet. In particular the all-prime block pivots are not a proof of arbitrary marked conormal restriction or precision-price continuity.

[Exact checker](../../computations/check_two_orientations_literal_all_six.py).
