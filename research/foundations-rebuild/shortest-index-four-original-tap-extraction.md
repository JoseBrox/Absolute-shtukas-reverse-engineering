# An index-four extraction of three original tap images

**AP27CR.**

**Abstract.** In the actual finite path-tap incidence, index four is necessary for a nontrivial translation character to see all three named tap marks. On the shortest word size an explicit restriction and quotient gives three complementary image lines at every odd-prime depth. The actual retained word count induces their real quotient norm, and the same ordinary projector matrices have a nonzero reverse crossing at \(3\). The raw subgroup and its ambient reduction at \(2\) must be distinguished. The construction preserves tap images, not all original forward readouts, and does not realize the signed W score cuts or inherit an ambient W metric. Minimality is only in the specified extraction class.

## 1. Three original partition taps and their visible rows

Write \(V=\mathbb F_2^n\) and \(G=V\oplus V\) with its actual original full word coordinates \(g=(x,y)\). The original three single-coordinate physical partitions are
\[
  \pi_1(g)=x,\qquad \pi_2(g)=y,\qquad \pi_3(g)=x+y .
\]
They are the middle taps of the three physical paths \(x_i-x_j\) in [AP-007.20d §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) (before the signed rank interpretation). The positive shift in AP-006.14b merely moves the weights: each such raised path still has a segment retaining just that named coordinate. [AP-007.3b §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/gaussian-physical-registers.md#3-physical-readings) gives exactly the label of \(g\) at such a tap, so its original label-incidence map is pullback of a function on \(\pi_i\)'s target, or equivalently the bubble with 1 on each matching original word. No extra sign orientation is introduced. Writing characters as \(\chi_{a,b}(x,y)=(-1)^{a\cdot x+b\cdot y}\), the respective visible character sets in a full word row are
\[
  D_1=\{(a,0)\},\qquad D_2=\{(0,a)\},\qquad D_3=\{(a,a)\}.
\]
This follows either by pulling back the sign basis of the tap-label set, or by observing that functions pulled back are precisely the functions invariant under \(\ker\pi_i\). Over \(\mathbb F_p\) for any odd \(p\), over the odd-prime depth rings, and over \(\mathbb Q\), the sign basis is invertible: its square norm factor is a power of 2. Thus this is a character support computation in the original tap incidence, not the stipulation of three arbitrary complementary subspaces.

Allow now a subgroup of surviving word translations \(H\le G\). Write \(K=H^\perp\subset G^*\). The fine sign characters restricting to a coarse character \(\psi\) of \(H\) are the members of one coset of \(K\). For any finite extraction whose \(i\)-th mark is an actual image of the \(i\)-th tap (including fixed available hub coefficients in multiple rows), the rank of the \(i\)-th mark on the \(\psi\) sector is bounded above by the sum of its available row multiplicities on
\[
        D_i\cap \{\chi:\chi|_H=\psi\}.                            \tag{1}
\]
Indeed if the original tap is represented in a coefficient row space \(C\), its source is a sum, over its actual columns, of the visible fine character line tensored with that column's available subspace of \(C\), as seen by writing the incidence in sign bases. If there are several source rows for that label use the span of their actual column images, not the ambient row count. Restriction, passage to a quotient or applying an \(H\)-equivariant linear map cannot increase the dimension of this sector in the image. The assertion is for tap-generated marks; it is not a bound for unrestricted new selected subspaces using non-tap data.

A nonzero \(d_\psi\)-dimensional sector with three pairwise complementary marks must have each mark of dimension \(d_\psi/2>0\). For \(\psi\ne0\) the intersections in (1) must therefore all be nonempty and their selected fine characters pairwise distinct, since \(D_i\cap D_j=\{0\}\) for \(i\ne j\). Three distinct fine characters in one coset of \(K\) force \(\dim_{\mathbb F_2}K\ge2\): the differences from any fixed one are two distinct nonzero vectors and hence independent. Consequently
\[
             \psi\ne0\ \text{and a complementary tap triple}
                       \quad\Longrightarrow\quad [G:H]\ge4.    \tag{2}
\]
No number of repeated coefficient rows changes the emptiness of a visibility set. In particular index two cannot suffice on a nontrivial coarse character even with row multiplicity; full independent translation and an arbitrary multirow carrier cannot suffice there either. The statement exempts the trivial coarse character: all three taps see the constant line, and whether their rows there are sufficient depends on the specified coefficient images. This is sharper than the unweighted one-row multiplicity bound of CQ. It is a support bound, not a criterion for the whole signed score construction.

## 2. A shortest original restriction and one invisible line

Use \(n=2\), the shortest word size for an index-four subgroup with a nontrivial coarse character. Denote the two-bit vectors \(01,10,11\) by \(1,2,3\) with their ordinary dot product over \(\mathbb F_2\). Choose the literal fine characters
\[
  \xi_1=(1,0),\qquad \xi_2=(0,2),\qquad \xi_3=(3,3),\qquad
  \xi_4=(2,1).
\]
They are exactly one coset of
\(K=\langle(1,2),(2,3)\rangle\): the first differences are \(\xi_1+\xi_2=(1,2)\), \(\xi_1+\xi_3=(2,3)\) and \(\xi_4=\xi_1+\xi_2+\xi_3\). The first three are the unique tap-visible fine characters for \(\pi_1,\pi_2,\pi_3\) respectively; the fourth occurs in none of the single-coordinate taps. Their common restriction \(\psi\) to \(H=K^\perp\) is nontrivial, because \(\xi_1\notin K\). In the actual word space retain the union of the three \(H\)-cosets with representatives \((0,0),(1,0),(2,0)\). These representatives lie in different cosets: their first-bit pairings with the generators of \(K\) are \((0,0),(1,0),(0,1)\). A finite integral word vector in this \(\psi\)-sector is specified by one integer on each representative, since values on the rest of the same coset are the representative multiplied by the actual sign \(\psi\). The inherited counting form uses all 12 retained word coordinates, so it is \(4I_3\) in these integral \(\psi\)-coordinates. This is an integral lattice of actual functions, not a division by 4 of a \(\mathbb Z\)-module. When identifying it with the odd-prime reduced \(\psi\) sector, the sign equations still determine whole coset coordinates, including at every odd depth.

The restrictions of the four fine characters are now the following stalk vectors:
\[
  v_1=(1,-1,1),\quad v_2=(1,1,1),\quad
  v_3=(1,-1,-1),\quad v_4=(1,1,-1).
\]
Take the quotient by the **actual restricted invisible fine line** \(\mathbb Z v_4\), which is primitive since one of its entries is 1. Denote this explicit quotient operation as part of the extraction, not something implicitly performed by AP-006.14d. In the honest quotient coordinates \((x_0,x_1,x_2)\mapsto(x_0+x_2,x_1+x_2)\), the actual three tap images are generated by
\[
                 (2,0),\quad(2,2),\quad(0,-2).                  \tag{3}
\]
Every determinant of two listed vectors is \(\pm4\); any two span the same raw total tap lattice \(2\mathbb Z^2\). Thus each pair splits that actual total tap lattice primitively over ordinary integers, and each pair splits the full quotient after reduction at every odd prime and depth, including \(3\). In the full quotient over \(\mathbb Z\), the raw images are not primitive! In particular their images in the *ambient* reduction at 2 vanish; treating \(2\mathbb Z^2/2(2\mathbb Z^2)\) as that ambient reduction would be wrong. If instead starting from a literal full quotient at all primes, achieving primitive tap marks by halving (3) would change the raw finite incidence, not repair it automatically. Over odd primes no division by the residue characteristic is needed. This is the entire relation at 2, not a conclusion about the original dyadic geometry.

Minimality here is within one precise natural class, not over all possible constructions: a single output row, this index-four character coset with three distinct visible lines and one invisible line, coordinate restriction to whole \(H\)-cosets, and deletion of the invisible image by quotient. Keeping at most two cosets yields dimension at most one after deleting the nonzero restricted invisible line. Keeping all four leaves the four distinct fine characters independent (they are the full sign basis on the quotient); quotienting the invisible line leaves three independent lines, so no two can fill their unit. Keeping three cosets does give the claimed triple: the determinant of any three of the four original sign columns on these three cosets is \(\pm4\) (or directly use (3)). Independent translation of a removed coset changes the signs of the four fine characters and permutes coordinates; the argument does not depend on a privileged labeling of the omitted coset.

## 3. Same ordinary matrix and genuinely inherited real allocation

Write \(r=[v_1]\), \(t=[v_2]\) in the raw total tap span. Then \([v_3]=r-t\). Let \(E\) project to the literal first marked image along the literal third, and \(F\) project to the literal second along the literal first. The three complementary pairs used here are all from (3); in particular both projectors are induced by actual tap-mark splittings, not fitted to an assigned auxiliary matrix. Over the raw ordinary lattice in basis \((r,t)\),
\[
 E=\begin{pmatrix}1&1\\0&0\end{pmatrix},\qquad
 F=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad FE=0,\quad EF(t)=r .
\]
The reverse crossing is genuinely nonzero at \(3\) on reduction of the **same integer matrix**. The second opposite frame is not inferred from a one-frame scalar ordering; both used complements are actual images of the stated physical taps.

Put the real quotient form on \(\mathbb R^3/\mathbb Rv_4\) induced by the unchanged 12-word Euclidean count:
\[
 \langle[x],[y]\rangle
       =4\!\left(x\cdot y-\frac{(x\cdot v_4)(y\cdot v_4)}3\right).
\]
In the same raw \((r,t)\) basis it is
\[
                H=\frac{16}{3}\begin{pmatrix}2&1\\1&2\end{pmatrix}.
\]
The factor 4 counts the underlying words per coset, the division by 3 is an ordinary real orthogonal quotient by the invisible word direction, and neither is a chosen weight on the two marks. Therefore \(\|E\|_H^2=\|F\|_H^2=4/3\), by the rank-one formula using the coordinate row \((1,1)\) of \(E\), the coordinate row \((0,1)\) of \(F\), and their indicated unit-coordinate ranges. The factor \(1/3\) in the Gram is not inserted into the arithmetic reduction; all maps there were the same integral maps. This is a joint inherited *finite tap* real form, not the separate CM/CP external real source form or an actual comparison of W optimizers.

## 4. Sharp obstruction to retaining the three literal forward taps

The positive construction kept image marks, not the full original incidence arrows. This distinction can be checked on the actual cosets, without any native limit argument.

In this example \(\pi_i|_H:H\to V\) is bijective for each \(i\). One way to see it is \(D_i\cap K=0\) (the list of the four elements of \(K\) shows this directly), so no nontrivial character of \(V\) vanishes after restriction via \(\pi_i|_H\); the two groups both have order 4. Let \(\theta_i\) be the actual fine character of the \(i\)-th tap-label space that pulls back to \(\xi_i\). For each retained \(H\)-coset representative \(g_j\) and each tap label \(z\), there is exactly one \(h\) with \(\pi_i(g_j+h)=z\). The first-principles forward incidence (sum over the retained word fiber) of a vector with word value \(x_j\psi(h)\) on that coset therefore equals
\[
  \sum_{j=0}^2 x_j\psi(h(z,j))
    =\theta_i(z)\sum_{j=0}^2 \theta_i(\pi_i(g_j))x_j
    =\theta_i(z)\,v_i^t x .
\]
Thus in original sign coordinates the three actual forward maps on this sector are the rows \(v_i^t\) themselves. Their stacked determinant is \(-4\). Over \(\mathbb Z\) they have zero joint kernel, over any odd prime-power ring they are jointly invertible, and over \(\mathbb R\) they are likewise jointly invertible. A common quotient through which **all unchanged** forward maps factor must have its kernel in their zero joint kernel. In particular it cannot kill any nonzero vector or produce the two-dimensional quotient of §2. Directly, the supposedly invisible restricted vector has forward readings \(v_i^tv_4=(-1,1,1)_i\), all nonzero at 3. It was invisible on the four full cosets, where the fourth coordinate made these pairings zero; the deletion of that coset did not commute with the readout followed by invisible quotient. The quotient for image lines is justified as an explicit finite compression, not as preservation of all tap arrows. A replacement readout on the compressed plane would be a different marked map. This exact obstruction is stronger than observing that a particular 2D coordinate choice fails and isolates why the minimal positive incidence construction cannot by itself reconstruct the signed physical data.

## 5. Exact gate for the actual W signed positive bars

There is no obvious way to promote the above to CM sections on the actual positive early and late score bands. The true W use requires one actual common \(S_1\)-flag with nonzero bands at its prescribed separated original \(J\) and \(I\) thresholds, the correct \(P/R\) and \(P/Q\) complementary bands at those thresholds, and the same original filler/left admission. The tap vectors in §2 distinguish physical bit **labels**, not numerical score intervals inside the reconstructed signed flags. AP-007.3b (3) gives an origin label score constant on the words of one fixed column, not a finite table of the later \(S_i\) values on word coordinates. Neither the sign \(\psi(h)\) nor the position of a tap along the positive path is that \(S_i\) value. Assigning \(r\) a chosen earlier level and \(t\) a later level would reproduce a desired order by fiat, not prove actual W admissions.

The [original W integral coefficients](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles) \(b_3=(1,0,3),e_1,e_3\) still give the literal coefficient identity \((-k)e_1+k b_3=3k e_3\) and \(v e_3\) for the late summand. Consequently **if** an actual fixed score realization were found preserving the specified \(1-,3+,3-\), filler and left admissions on these two directions, the same algebraic form of the CM section would embed \(3\mathbb Zr\oplus\mathbb Zt\) without changing a numerical price. In this packet that is a formal compatibility of coefficient identities only: the relevant full score-cut image, its primitivity and exclusion of hidden competing lifts have not been identified. No result here claims unrestricted determinant comparison, a genuine finite representation of W, or all-prime arithmetic on the ambient quotient.

## 6. Reproducibility and scope

The primary checker in the [same-landing computation bundle](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-tap-extraction-and-literal-readouts/README.md) uses actual two-letter word labels. It enumerates indexed visibility, checks the explicit raw and ambient lattice calculations, verifies the exact Gram and projector identities, and computes the three independent forward readouts and their nonzero pairings with the deleted line. The proof establishes the finite incidence quotient and its inherited word-counting metric, not a finite signed grading or the actual paired W admissions. The companion verifies visibility and a different common non-coordinate map of the same original fibre vectors.

## References

- AP-007.3b, [*Gaussian physical registers from the full word space*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/gaussian-physical-registers.md#3-physical-readings), §3 (literal path taps).</n- AP-007.20d, [*Rational projective heights inside one row*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), §1 (three named marks).
- AP-006.14b, [*Signed grading and the limit of a common raise*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/signed-grading-and-the-raised-volume.md#2-definition-and-convergence-of-the-grading), §§1–3 (positive raise and signed grade).
- [*Ordinary clocks on a nonfactorized prime aperture*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), §1 (public original W scores and coefficient columns).
- AP27CQ, *Translation obstruction on a single original word row*, and AP27CM, *Least-real compatibility of a paid and a late original terminal bar* (verified staged precedents; no existing public navigation asserted).
- AP27CR companion, *Literal tap visibility and common coordinate compression* (same publication batch; the separate common merge and arrow-preservation test).
