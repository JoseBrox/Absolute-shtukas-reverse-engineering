# A two-word section across two different tied bands

**AP-007.25x.2, companion.** This is the auxiliary-switch instance of the single AP25X result family. It uses two literal tied band quotients in an auxiliary variant of the AP25V setup, not a basis change identifying the quotients. The common raw section attains the forced arithmetic minimum at every prime, keeps each isolated band projection’s expected Smith charges, and preserves both aggregate endpoint score distributions with the sitewise original-label profile. It is not a theorem about the original unrestricted determinant inequality or arbitrary local restrictions of this section.

## 1. The original bands and their simultaneous score

In this auxiliary-switch variant, take \(s<u<t\), right switch times \((s,s,t,t,u)\), ordinary right plus and minus scores \(\pm(X+t_j)\), and let \(X\) be the actual scalar score in one signed frame. The five minus coefficient columns are the standard coordinate vectors. Write the two low plus columns as
\[
 b_L=e_3+e_1,\qquad b_M=e_4+e_2,
\]
the two high offers as
\[
 b_H=e_1+7b_L+2b_M,\qquad b_K=e_2+2b_L-7b_M+e_5,
\]
and the auxiliary plus column as \(b_*=e_5-14b_M\). The right band \(A\) lies in \(-u<X<-s\), and \(B\) lies in \(-t<X<-u\). Restrict to actual interior scalar bands if strict positive margins are desired, and on the left use the same positive \(Y\)-band in each. The two delays are attached to the original names: \(t_L=t_M=t\), \(t_H=t_K=s\).

Here we use the marked second-coordinate tie of this AP25V chart. The first-coordinate lanes are already pure at the previous score cut and are removed by their actual unit witnesses. The contributing left score on a plus row is \(Y+t-t_j\); its raw coefficient in the second coordinate is \(q=14\) on the low rows and \(1\) on high and auxiliary rows. The common sum score is \(X+Y+t\). The two high minus witnesses in the second coordinate enter strictly earlier on both bands, since their gain is \(-2(X+s)>0\); these are the unit \(e_1,e_2\) lanes. In band \(A\), the actual retained same-score auxiliary plus mark is \(e_5-qb_M\). In band \(B\), the auxiliary minus mark \(e_5\) enters strictly earlier, while the possible auxiliary plus remainder \(-qb_M\) duplicates the actual low witness up to sign. Thus the relevant pure quotients have row coordinates \(b_L,b_M\) and actual marked columns
\[
\begin{array}{c|cccc}
 &L&M&H&K\\ \hline
 A&q e_1&q e_2&(7,2)&(2,7)\\
 B&q e_1&q e_2&(7,2)&(2,-7).
\end{array}
\]
Indeed in \(A\), the unit auxiliary lane replaces \(e_5\) by \(qb_M\), and in \(B\) it replaces \(e_5\) by zero. The active right bases \((e_1,e_2,b_L,b_M,e_5-qb_M)\) and \((e_1,e_2,b_L,b_M,e_5)\) are unimodular. No nonunit division enters these eliminations. These are quotients by the existing pure earlier lanes and, on \(A\), the fixed same-score auxiliary lane. They are not quotients by saturated proxies for a new raw image. Use the actual AP25V primitive scalar support and the disjoint-product laws of [AP5c](primitive-products-at-every-depth.md) and [AP11e](scalar-disintegration-from-residue-ranks.md).

## 2. Literal word graph and both endpoint cuts

Take two disjoint identical copies of the original physical system. Use product bands \(A\boxtimes B\) and \(B\boxtimes A\), and identify their physical scalar domains by the literal permutation \(\sigma\) of the two sites. After transporting the second band to the first scalar domain \(E=A\boxtimes B\), keep the original ordered source name \(ij\). In its two copies take the primitive source graph
\[
 w\longmapsto(a_{ij}w,\ b_{ij}\sigma w).
\]
Here the pairs are explicitly listed below and each pair is coprime. A Bézout retraction makes each graph a direct summand on the same integral equations and at every ordinary prime-power reduction, without a division by either entry. The right and left endpoint sums for each such named word are, respectively,
\[
 X_1+X_2+t_i+t_j,\qquad Y_1+Y_2+2t-t_i-t_j.
\]
Both are preserved identically by the site permutation used on the physical scalar inputs; the original ordered name \(ij\) has not been permuted. In particular any joint rectangle in these two totals restricts the graph to the actual primitive scalar cut on \(E\). Their sum has no label-dependent shift. The tensor of the split original earlier-lane quotients is the paired **product** tie quotient: all eliminated rows are from the named pure common summands, with ordinary reductions of the same split charts. This keeps both original local cuts; it does not identify this quotient with a grade computed from every possible global two-site offer using only their summed score. No fresh solution, saturation of a projected offer, or change of source label is needed.

After writing \(v_i^A,v_i^B\) for the normalized columns in the above table (divide the displayed low columns by \(q\) **only for computing the matrix**, not as a lattice operation), the output columns on the transported pair of raw quotients are
\[
 \bigl(a_{ij}q^{k_{ij}}v_i^A\otimes v_j^B,\quad
 b_{ij}q^{k_{ij}}v_j^A\otimes v_i^B\bigr),
 \qquad k_{ij}=\mathbf1_{i\in\{L,M\}}+\mathbf1_{j\in\{L,M\}}.
\]
The reversal of the coefficient factors in the second summand is essential; it is the effect of transporting the output axes into the first site order, not a relabeling of the source.

In the order \(LL,LK,MM,MH,HL,HK,KM,KH\), take
\[
(a,b)=(3,-1),(13,8813),(5,-9),(0,1),(1,0),(0,1),(0,1),(1,0).
\]
Each name occurs exactly twice at each site and exactly once paired with each of the two delays at the other site. Thus each delay pair occurs twice. At each site this retains the sitewise originally labelled profile and both entire **two-site aggregate endpoint** rank curves with that label (even jointly as two endpoint totals), relative to the symmetric profile in which all 16 words are given equal rank: word counts grouped by that label and the other delay agree, and the unshifted joint law on the two physical bands is the same under \(\sigma\). It does not assert preservation of the 16 individual ordered word multiplicities, or of each physical site's separate unmixed score law. It preserves any tested joint rectangle for each particular graph used.

## 3. Exact raw arithmetic, including both projected band charges

With output axes in lexicographic tensor order, the normalized matrix is the following array of columns written as rows:
\[
N=\begin{pmatrix}
3&0&0&0&-1&0&0&0\\
26&-91&0&0&17626&0&61691&0\\
0&0&0&5&0&0&0&-9\\
0&0&0&0&0&7&0&2\\
7&0&2&0&0&0&0&0\\
0&0&0&0&14&4&49&14\\
0&0&0&0&0&2&-7\\
14&4&49&14&0&0&0&0
\end{pmatrix}.
\]
Writing \((a_i,b_i)\) for the three mixed entries in order, the determinant is
\[
 -5649809\,b_1a_2a_3-2880\,a_1b_2a_3-38416\,a_1a_2b_3.
\]
Indeed exactly one mixed word must supply a second-summand coefficient because the fixed second summand has three columns and dimension four; expansion on each complementary pair of \(4\times4\) minors gives the three displayed integers. The selected primitive pairs give determinant \(1\). The true integral matrix multiplies each row by \(14^{k_{ij}}\), with \(k_{ij}=(2,1,2,1,1,0,1,0)\). Hence its Smith list is \(1,1,14,14,14,14,196,196\). The forced low-column divisor is attained with no new prime.

The **literal** isolated raw projection lattices of this selected image can be read off without Smith software. Put \(u=(14,4,49,14)\) and \(q=14\). Define the two named-coordinate lattices
\[
 P_A=\mathbb Zu+(q\mathbb{Z}\oplus q\mathbb{Z}\oplus q\mathbb{Z}\oplus q^2\mathbb{Z}),\qquad
 P_B=\mathbb Zu+(q^2\mathbb{Z}\oplus q\mathbb{Z}\oplus q\mathbb{Z}\oplus q\mathbb{Z}).
\]
In each half of the same matrix the only unscaled nonzero high–high column is \(u\). Every other true scaled row has its last coordinate in \(q^2\mathbb{Z}\) on the first half, or its first coordinate in \(q^2\mathbb{Z}\) on the second half (here use \(2\cdot8813=14\cdot1259\)); its other coordinates are in \(q\mathbb{Z}\). Thus the raw coupled image is contained in \(P_A\oplus P_B\). Each displayed diagonal subgroup has index \(q^5\), and the class of \(u\) there has exact order \(q\), as its distinguished coordinate is \(q\bmod q^2\) and its other coordinates are measured modulo \(q\). Therefore the index of \(P_A\oplus P_B\) is \(q^8\). The computed determinant is already \(q^8\), giving equality of these **literal** raw lattices, not equality after saturation. These integer-span identities give the same image identities on ordinary reductions.

Each \(P_A,P_B\) contains \(q^2\mathbb{Z}^4\), and its image modulo either \(2\) or \(7\) has exactly rank one, the nonzero line of \(u\). Its index at either prime has valuation four, so the four Smith exponents are \(0,1,1,2\); other primes are units. Thus each named band charge is \(2\min(h,v_p(q))+\min(h,2v_p(q))\) per unit scalar rank, and the joint charge is twice this. This refers to the whole paired cell or a common restriction, including any common summed score cut. Clipping the two endpoints can restrict the *individual* word domains differently; the same graph witnesses remain correct there, and the integral inverse of \(N\) gives the exact raw charge in the selected primitive rational image, \(\sum_{ij}r(E_{ij})\min(h,k_{ij}v_p(q))\). It does not identify the two isolated projections under arbitrary different clips with their whole-cell images.

The selected source map itself is not block triangular in either ordering of the \(4+4\) bands while preserving its original ordered word names: only two columns are purely \(A\boxtimes B\), only three are purely \(B\boxtimes A\), and each of the other three has both nonzero components. Every original selected name occurs in exactly one graph rank, so cancelling a cross component would require mixing distinct names. The split raw image at the target is therefore compatible with a genuinely nontriangular named witness, rather than a contradiction.

## 4. One common real determinant budget, with arbitrary word prices

Use Euclidean volume on the two score-equivariant copies of the scalar residual domain in their common transported normalization. The squared product of the selected source graph covolumes is
\[
 (3^2+(-1)^2)(13^2+8813^2)(5^2+(-9)^2)=82329286280.
\]
There is one metric here, not separately optimized metrics for the two bands.

Give every ordered word \(ij\) an arbitrary positive price \(z_{ij}\), the same for its actual offers in the two paired patterns. The Gram determinant of all true offers is the determinant of their block diagonal Gram operator \(G_A(z)\oplus G_B(z)\) on the paired output. Take the Cauchy–Binet term assigning \(LL\) to \(BA\), the other two mixed words to \(AB\), and each of the five remaining selected names to its specified pure band. Its coefficient, after the true low-column scales, is \(5649809^2q^{16}\): this is exactly the first of the three complementary minor products in the determinant calculation, squared. The term's price monomial is the product of the eight selected original word prices, and every other term is nonnegative. It follows that
\[
 \frac{\det(G_A(z)\oplus G_B(z))}{\prod_{ij\text{ selected}}z_{ij}}
 \ \ge\ 31920341736481\,q^{16}
 \ >\ 82329286280\,q^{16}.
\]
The rightmost expression pays the square \(q^{16}\) of the real absolute integral determinant **and** the entire Euclidean source-volume factor. This is a common real budget for the actual paired patch with arbitrary word prices, not just prices factored over the two sites. It is not the unrestricted mixed-list estimate and does not claim that the metric realizes both independent one-band optima.

The equal-score physical swap is the decisive additional ingredient beyond the one-slot obstruction: it lets original word labels use both bands while keeping both whole endpoint sums, and the exact fixed integral determinant certifies one shared witness at all primes. The result is only on this actual paired opposite-band patch, not a proof of a global transfer across other AP25V bands or different row allocations.
