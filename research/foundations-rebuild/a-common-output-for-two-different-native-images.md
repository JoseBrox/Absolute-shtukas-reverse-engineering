# Two different marked raw images in one primitive comparison

**AP-007.25y.1.** Centered prime spectra transfer through a common primitive source diagram even when the two presentations have **different** actual images. On original true affine finite windows one obtains a sharp square-root cost for the common named output. An independent native nonproduct example retains that cost when the two whole real determinants agree exactly.

## 1. The common output is an image, not a fresh solution

Take one free integral target \(V\), and two actual integral maps \(A:E_A\to V\), \(B:E_B\to V\) with images \(L_A,L_B\) of full rank. The source summands remain separately named: the comparison does not match labels by a prime-dependent permutation. Form the equality relation
\[
 R=\ker\big[(x,y)\mapsto Ax-By\big]\subset E_A\oplus E_B,\qquad
 K=\{Ax:(x,y)\in R\}.
\]
It is primitive because the image of the difference map is torsion-free; its common output is exactly \(K=L_A\cap L_B\) before reduction. At each prime and depth, the comparison output is the image \(K_h\) of this literal integral lattice in \(V_h=V/p^hV\). In general it is **not** the fresh intersection \(L_{A,h}\cap L_{B,h}\). For example their surplus is exactly
\[
 \frac{L_{A,h}\cap L_{B,h}}{K_h}\ \simeq\
 \frac{(L_A+L_B)\cap p^hV}{(L_A\cap p^hV)+(L_B\cap p^hV)}.       \tag{1}
\]
Send a pair of lifts of the same capped element to their difference in the quotient on the right. Changing lifts adds an element of the denominator; kernel membership means both lifts can be changed to one element of K. Surjectivity follows by writing any element of the numerator as such a difference.

For full lattices I,J write
\[
 d_p(I,J)=\ell_p(I/(I\cap J))+\ell_p(J/(I\cap J)),
\]
using local p-length. This is a triangle distance: for example \(I/(I\cap K')\) is a quotient of \(I/(I\cap J\cap K')\), whose first factor is \(I/(I\cap J)\) and whose second embeds into \(J/(J\cap K')\); reverse I and \(K'\) for the other half. The total comparison debit of the actual equality graph is \(d_p(L_A,L_B)\). Bounded-depth debit is the sum of the analogous lengths \(L_{A,h}/K_h\), \(L_{B,h}/K_h\), each bounded by its uncapped term. In particular any comparison required to make the named outputs agree integrally before reduction has a common image contained in K, so cannot have smaller index debit. This lower claim is for equal-output comparisons, not for relations allowed to move the marked target.

For a center \(S_p=p^bV_p\), if a lattice L has Smith exponents \(a_i\), then
\[
 d_p(L,S_p)=\sum_i |a_i-b|.
\]
Thus two different actual images with a common center and concentrated exponents are close through their **actual** K. This statement does not postulate independence of the two Smith lists. For any primitive two-band projector P on V use the AP25X overlap
\(\mathcal O_{p,h}(P,L)=\ell_p((L_h+PL_h)/L_h)\).
When \(K\subset L\), the two envelopes from \(K_h,L_h\) differ by at most \(2\ell_p(L_h/K_h)\): add \(L_h\) and its projected copy to the former envelope. Subtracting the change of source length gives
\[
 |\mathcal O_{p,h}(P,L)-\mathcal O_{p,h}(P,K)|\le \ell_p(L_h/K_h).
                                                                    \tag{2}
\]
This transfers two different projected comparisons by inserting the actual K and applying AP25X's centered Smith comparison there. K has the same centered bound up to the distance to either side. Alternatively, the scalar image \(S_{p,h}\) splits for every P, and the same envelope argument gives \(\mathcal O_{p,h}(P,L)\le d_p(L,S_p)\).

Fix one physical real metric H on V. For a finite modulus M, use the actual floors \(K+MV,\ L_A+MV,\ L_B+MV\) with this metric. Their full-rank log covolume differences are exactly the sums of their index lengths weighted by \(\log p\). The AP25U band-angle term must also be retained when turning (2) into an overlap comparison of corrected real determinants. No exact equality of independently reset references, source Jacobians, or an incumbent abstract absolute degree is being asserted.

## 2. Two genuinely different original affine windows

Use the original marked plane \(e_1,e_2,\Delta=e_1+e_2\) of [AP-007.20d](rational-projective-heights-inside-one-row.md) and its literal four-letter finite realization [CP105-R §§1–2](../intrinsic-comparison/four-letter-filtrations.md#1-the-coefficient-and-the-readings). The original three high lines come from the three balanced signed readings. Any distinct pair is primitive, so below the low direction on each source label is any chosen original complementary member of the pair. Group independent four-letter supports in pairs if they are to be displayed as original sixteen-letter supports. The following finite coefficient argument also gives actual primitive sign-word comparisons in the AP20d chart; it does not identify those words with the rebuilt arbitrary continuous magnitude cuts.

On each of N disjoint sites use coefficient row rank three and the six labelled columns
\[
 (e_2,e_3),\quad(e_1,e_3),\quad(e_1-e_2,e_3-qe_2)
\]
on the respective high lines \(e_1,e_2,\Delta\) of the physical plane; coefficient axes and physical axes are distinct. These are the six-column native strict section of [AP25V](cofinal-depth-from-an-almost-complete-section.md). Put \(M_j=\mathbb{Z}^3\otimes\mathbb{Z}^2\), and fix the primitive functional
\[
       f(z)=z_{\mathrm{row}\,1,e_1}+z_{\mathrm{row}\,2,e_2}.
\]
The six high columns span exactly \(W(q)=\ker(f\bmod q)\). Indeed their first four columns are unit pivots; the residual coordinates \((\mathrm{row}\,1,e_1),(\mathrm{row}\,2,e_2)\) see \(\bigl(\begin{smallmatrix}1&0\\-1&-q\end{smallmatrix}\bigr)\). Thus their determinant is \(\pm q\) and all columns satisfy the congruence, proving equality. This same literal primitive basis \(M_j=\ker f\oplus\mathbb Ze\), \(e=e_{\mathrm{row}\,1}\otimes e_1\), works for every q: \(W(q)=\ker f\oplus q\mathbb Ze\). The full high and low columns together span \(M_j\) integrally: three of the original coefficient directions are the row unit vectors, each with a genuinely unimodular physical pair.

Let \({\cal J}\) be the downward-closed set of actual allowed low-slot masks, containing the empty mask. For instance the original affine sum with positive amplitudes \(a_j\) and threshold z allows
\[
    \left\{J:\ \sum_{j\in J}a_j\le\tfrac12(\sum_j a_j-z)\right\}.
\]
On each actual labelled input the upper band is spanned by its adapted words with those masks, using the original high/low affine values \(a_j,-a_j\). Such bands are primitive and independent of the chosen complementary basis within their adapted description by triangularity. The exact raw image, with all admitted columns, is
\[
 L=\sum_{J\in{\cal J}}\left(\bigotimes_{j\in J} M_j\right)
                    \otimes\left(\bigotimes_{j\notin J} W(q_j)\right).
                                                               \tag{3}
\]
One inclusion is from the actual high and low columns; for the other replace each unrestricted factor by the sum of its high and low images and use downward closure. This is an integral identity before any reduction. It works also for a true pair of affine endpoint tests on disjoint supports: use the simultaneous two bounds on the low-weight sums. The common coordinate basis \(M_j=\ker f\oplus\mathbb Ze\) proves the exact exponent, on a tensor word with distinguished e-slots I,
\[
 a_{I,p}
   =\sum_{j\in I}v_p(q_j)
      -\max_{J\in{\cal J}}\sum_{j\in I\cap J}v_p(q_j).            \tag{4}
\]
The coefficient rank is \(D=6^N\), so a uniformly counted I includes each site independently with probability \(1/6\).

Take N even. Presentation A has \(q_j=14\) everywhere and admits at most \(s_A=\lfloor N^{1/4}\rfloor\) low slots. Presentation B has \(q_j=4\) on one half of the same sites and 49 on the other, and admits at most \(s_B=s_A+1\) low slots. These are actual different fixed affine score cutoffs in the finite CP105 coefficient model: for thresholds \(N-2s_i-1\), take a common original sample whose amplitudes satisfy \( |a_j-1|<1/(4N) \) at each site and whose common centers satisfy \( |\sum_j C_j|<1/4 \). The actual total score then differs from the balanced sign count by less than $1/2$, while the threshold lies one unit away from the adjacent counts. These simultaneous conditions have positive probability in the original CP105 model, in which the Gaussian centers are independent of the amplitudes. Different unequal amplitudes and independent endpoint constraints obey (4) directly.

Write \(X,Y\) for independent \(\operatorname{Bin}(N/2,1/6)\) counting the distinguished e-slots on the two halves. From (4) the simultaneous exponent table in the **same** integral coordinates is
\[
 \begin{array}{c|cc}
     &A&B\\ \hline
 p=2 &(X+Y-s_A)_+&2(X-s_B)_+\\
 p=7 &(X+Y-s_A)_+&2(Y-s_B)_+
 \end{array}                                                    \tag{5}
\]
and there are no other primes. Thus for \(\bar a=\min(h,a)\), \(\bar b=\min(h,b)\), the actual common graph and the two presentations satisfy
\[
 \begin{split}
 e_{p,h}(L_A)/D &=\mathbb{E}\bar a,\qquad e_{p,h}(L_B)/D=\mathbb{E}\bar b,\\
 e_{p,h}(K)/D &=\mathbb{E}\max(\bar a,\bar b),\\
 \ell_p(L_{A,h}/K_h)/D &=\mathbb{E}(\bar b-\bar a)_+,\qquad
 \ell_p(L_{B,h}/K_h)/D=\mathbb{E}(\bar a-\bar b)_+ .
 \end{split}                                                    \tag{6}
\]
Coordinatewise lcm is the *literal* primal intersection in this fixture, and implies \(K_h=L_{A,h}\cap L_{B,h}\) here. No fresh solution was used to derive this.

At the uncapped depth, \((a-b)-(Y-X)=O(s_A+s_B)\) uniformly for \(p=2\); reverse X,Y at 7. The centered CLT and the bounded second moments of \((Y-X)/\sqrt N\) prove
\[
 \frac{d_p(L_A,L_B)}{D\sqrt N}\ \longrightarrow\
          \frac{\sqrt5}{6}\sqrt{\frac2\pi}\qquad(p=2,7).
                                                               \tag{7}
\]
The two one-sided debit limits are half of this constant. All finite depths have \(d_{p,h}\le d_p\), so this is a uniform \(O(D\sqrt N)\) bound and a sharp lower bound once the depth is at least $N$ in this first example. Center both spectra at the nearest integer to \(N/6\): their respective squared deviations at the unmodified chassis have variance \(5N/36\) and \(5N/18\), and the admitted low choices perturb by \(O(s_A+s_B)\). Section 1 with AP25X thus compares the overlap corrections of any two actual primitive band projectors in \(O(D\sqrt N)\), at all depths and primes. The order \(D\sqrt N\) cannot be improved in general for the cost of the same named common output.

There is also a genuine depth-dependent gap between the individual charges. At \(h_N=\lfloor N/6\rfloor\), use \(\mathbb{E}\min(h,Z)=h-\mathbb{E}(h-Z)_+\) and the two CLT variances to obtain
\[
 \frac{e_{p,h_N}(L_A)-e_{p,h_N}(L_B)}{D\sqrt N}
       \longrightarrow
           \frac{(\sqrt2-1)\sqrt5}{6\sqrt{2\pi}}\qquad(p=2,7).
                                                               \tag{8}
\]
The uniform \(O(s_A+s_B)=o(\sqrt N)\) perturbation from the admitted low slots does not change this limit. Hence the images are not even integrally isomorphic as embedded lattices through an automorphism of V for large N. This is stronger than simply detecting different labels or separate fixed-depth witnesses.

For concreteness, use the two original primitive controllers with high \(e_1\) in each physical plane and low \(e_2\) or \(\Delta\), counting at least \(t=\lceil N/2\rceil\) high letters. The sign of \(\Delta\) is irrelevant to the projector; the signed change \(e_2\mapsto-\Delta\) is an isometry of the fixed local reference \(Q=3^{-1/2}\bigl(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\bigr)\). Use \(H=(I_3\otimes Q)^{\otimes N}\) everywhere. **For sufficiently large even $N$, both controllers actually fail to split both raw images** at p=2,7. In presentation i choose \(s_i+1\) slots active at that p. In \(s_i\) use the pure low vector in row 2 (its f-value is 1), and in the remaining active slot use \(\mathrm{row}\,1\otimes e_1-\mathrm{row}\,2\otimes(\text{low})\), whose f-value is zero. On the other slots take \(t-1\) pure high row-3 vectors and the rest pure low row-3 vectors. This whole tensor belongs to (3). Its high-band projection retains only the high branch on the distinguished slot. Tensor f across all \(s_i+1\) active slots, and take unit coordinate functionals on the other factors. This detects 1 modulo p after projection, while it annihilates (3) modulo p because every allowed summand has at least one of those active slots constrained to \(W(q_j)\). The comparison of overlap terms is therefore not a disguised split case.

## 3. Companion: an exact equal-real-determinant nonproduct wedge

Here is a second check of the same mechanism, with the whole real determinants exactly equal. Use the original [AP23d](a-mixed-prime-invisible-to-every-scalar-minor.md) three physical left lines \(e_1,e_2,\Delta\) and coefficient menus
\[
 (e_1,e_2),\quad(e_3,(1,2,-1)),\quad((-1,2,2),(-2,-1,-2)).
\]
Write the actual two physical coefficient copies as \(x,y\in\mathbb{Z}^3\). Projection onto \(x_3\) and \((-2,1,0)\cdot y\) kills the first four unit-pivot directions and sends the common two diagonal inputs to the matrix \(\bigl(\begin{smallmatrix}2&-2\\4&3\end{smallmatrix}\bigr)\). Thus the raw image has index 14, with congruences \(x_3=0\bmod2\) and \(y_2-2y_1-2x_3=0\bmod7\). Clip the original inputs at the same independent primitive right mark \(\{Y\ge0,\ X\ge\theta Y\}\), \(\theta>0\), on two original independent scalar readings. This is a true affine nonproduct wedge; the original left marked system and its raw maps are unchanged. The [primitive product theorem AP-007.5c](primitive-products-at-every-depth.md) makes the following local indices multiply by the rank of the wedge factor at every depth.

In A scale the three coefficient rows on both physical copies by \((1,1,2)\); in B by \((2,1,1)\). These are actual different row maps, not a renaming. Both raw determinants have absolute value 56 in the same fixed metric. At 2, the simultaneous coordinate conditions are
\[
 A:4\mid x_3,\ 2\mid y_3;\qquad
 B:2\mid x_1,\ 2\mid y_1,\ 2\mid x_3 .
\]
At 7, the two forms in the fixed physical coordinate names are
\[
 A:\ -x_3-2y_1+y_2=0;\qquad B:\ -2x_3-y_1+y_2=0\pmod7 .
\]
They are independent modulo 7 (the x3,y1 minor is \(-3\)). Complete the forms to one local unimodular basis at 7 for the Smith calculation; no use of that basis to reset the real metric is needed. There are no other primes. In tensor powers, the joint exponent pair at 2 is a sum of independent site increments read from the same coordinate basis; each marginal has one-site mean \(1/2\), with variances \(7/12\) and \(1/4\). The relative site increment is +1 on x3,y3, −1 on x1,y1, and zero on the two other axes, of variance \(2/3\). At 7 its variance is \(1/3\), from +1 and −1 each on one of the six axes. Hence the scaled N-fold diagrams have exact capped line debit of the form (6) at every depth, and the full uncapped relative metric-weighted debit per actual retained coefficient rank, divided by \(\sqrt N\), tends to
\[
       \frac{2\log2}{\sqrt{3\pi}}+\frac{2\log7}{\sqrt{6\pi}} .
\]
The two one-sided limits are half. This calculation retains the same literal equal-output relation on both original labelled witness families. Local diagonalization only calculates lengths; it does not give a new raw relation or a new metric.

**Scope and verification.** Both examples use the actual primitive common output and the same transported real metric, with exact finite prime caps. The first has genuinely different true affine admitting windows; the second has a fixed independent nonproduct right gate and identical whole real determinants. Neither constructs arbitrary comparison charts for rebuilt incompatible continuous cuts or claims a universal absolute product degree. Independently checked 360 assertions by modular Smith elimination directly on the original affine-window matrices (both images, their sum and their common image cap), and 72 direct cap checks on the companion wedge coefficient matrices. The structural equalities and square-root coefficients follow from the formulas above, not from numerical extrapolation.
