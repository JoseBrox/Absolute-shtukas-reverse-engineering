# The Gram cost of the selected column subsets

One marked determinant supplies all row-block minors at the inherited column profile. Its aggregate price can be sublinear even when an individual subset exceeds its budget. The example uses original power cuts with nonrectangular marked sections.

## 1. One selection and its weighted determinant

Work in a physical space of dimension \(D\) with a fixed positive definite metric \(H\) of determinant one. Suppose an actual integral section is given by a square nonsingular matrix in \(mD\) rows. Its selected columns have the form \(b_i\otimes u\), where \(b_i\) is the original coefficient column of label \(i\), and \(u\) belongs to an integral reference frame of rank \(r_i\) with physical Gram matrix \(K_i\). Write \(q_i\le r_i\) for the number selected at label \(i\).

Partition the unchanged coefficient coordinates into blocks \(t\), of sizes \(m_t\), each retaining every physical coordinate. A nonzero block Laplace term allocates the selected columns to nonsingular minors \(L_t\). Write \(A_{ti}\) for the subset assigned to block \(t\) from label \(i\), and \(k_{ti}=|A_{ti}|\). Thus \(\sum_t k_{ti}=q_i\) and \(\sum_i k_{ti}=m_tD\).

At positive column prices \(z_i\), put \(G_t=\sum_i z_i b_{ti}b_{ti}^{\,t}\), where \(b_{ti}\) is the projection onto block \(t\). Then
\[
 \frac2D\sum_t\log|\det L_t|
 \le \sum_t\log\det G_t-\frac1D\sum_i q_i\log z_i+\frac{\mathcal E}{D},
 \tag{1}
\]
where
\[
 \mathcal E=\sum_{t,i}
 \left(\log\det K_i[A_{ti}]-k_{ti}\log\frac{D}{k_{ti}}\right).
\]
Empty subsets contribute zero. To prove this, whiten the coefficient factor by \(G_t^{-1/2}\) and put \(\ell_{ti}=z_i b_{ti}^{\,t}G_t^{-1}b_{ti}\). The Gram block of one label in the whitened matrix is \((\ell_{ti}/z_i)K_i[A_{ti}]\). Hadamard–Fischer bounds the full Gram determinant by the product of those block determinants. Since \(\sum_i\ell_{ti}=m_t\), Jensen's inequality gives
\[
 \sum_{i:k_{ti}>0}\frac{k_{ti}}D
       \log\frac{\ell_{ti}}{k_{ti}/D}\le 0.
\]
Undoing the whitening gives (1). In the marked integral chart, the actual image of the selected block has clipped Smith loss bounded by \(D^{-1}v_p(\det L_t)\) at every depth. The same determinant pays at all primes, without saturating the image.

## 2. Pay for the subsets that were selected

Write \(\mu_i=r_i^{-1}\log\det K_i\). For any subset \(A\) of size \(k>0\) and any \(s>0\), interlacing and the arithmetic-geometric mean inequality give
\[
 \frac1k\log\det K_i[A]
 \le \mu_i+\frac{\log(r_i/k)+
             \log\mathbf E\exp(s(\log\lambda_i-\mu_i))}{s},
 \tag{2}
\]
Here \(\lambda_i\) is a uniform eigenvalue of \(K_i\), and interlacing gives \(\operatorname{tr}(K_i[A]^s)\le\operatorname{tr}(K_i^s)\). For a product of \(N\) frames with log-spectrum range at most \(R\) per factor, the centered log moment is at most \(NR^2s^2/8\): the factor log moments add and each has second derivative at most \(R^2/4\) by the tilted variance bound.

Put \(W=\sum_i q_i=mD\), \(\delta_i=\log(D/r_i)-\mu_i\), and
\[
 E=\frac1W\sum_{i:q_i>0}q_i\left(
            \log\frac{r_i}{q_i}+H_{\rm Sh}((k_{ti}/q_i)_t)\right).
\]
Here \(H_{\rm Sh}((a_t)_t)=-\sum_t a_t\log a_t\). The two terms in \(E\) measure thinning of the reference frame and division of a label's selected columns among blocks. Subtract the label budget in (1) from (2) and sum:
\[
 \frac{\mathcal E}{W}\le (s^{-1}-1)E+\frac{NR^2s}{8}
                             -\frac1W\sum_i q_i\delta_i.
 \tag{3}
\]
If \(\delta_i\ge0\) and \(E=o(N)\), minimize in \(s\) to get \(o(N)\) excess per selected column. Jensen bounds the average thinning by \(\log(\sum_i r_i/W)\). Full frames divided among subexponentially many blocks therefore suffice; no termwise bound is required.

## 3. Compare with the original power cut

Suppose the full base section has profile \(d\) and a uniformly chosen typed atom has the original-label conditional score law. Require disjoint product laws, finite variances, mean combined score \(J/m\), and endpoint means equal to the supporting derivatives in [the rectangular test](rectangular-cuts-at-one-supporting-direction.md).

In the power, take the full tensor section and make one block allocation. Intersect each allocated atom with the actual cut on its original label before applying the coefficient map. A uniformly chosen original section atom in the power has sums of \(N\) independent scores and label counts. The omitted rank is \(O(MN^{-1/2})\) for [the one-cut window](one-cut-formula-for-the-full-mixed-determinant.md), and \(O(MN^{-3/4})\) for the rectangular windows with tolerance at least \(2N^{-1/8}\), including the frequency tests when used. Here \(M=m^N\). At depth \(h_N=\lceil N^{5/4}\rceil\), omission of primitive rank \(a\) costs at most \(h_Na\) in image length, since the image quotient is a quotient of the domain quotient. Sum over the one allocation: the retained pieces lie in the raw input and the accumulated error is \(o(NM)\) at each fixed prime. The full-ambient deficiency upper bounds the rank-corrected charge.

Product prices give the exact aggregate profile \(Nm^{N-1}d\). For subexponentially many blocks use (3), [real pinching](two-filtrations-and-block-determinants.md), and [raw assembly](assembling-the-blocks-of-an-actual-power-cut.md). Approximation errors are for fixed finite prime sets.

For the padded orbit use one block. Choose one completion per extendible prefix and restrict to the common primitive tail event, losing at most \(M\exp(-cL)\) more rank. Nonextendible prefixes already fail frequency. In the **real majorant only**, give them price \(e^{-c'N}\), for \(c'\) making their Gram contribution at most \(e^{-N}I\). Price chosen completions at one. The majorant is at most \((\|C'\|_{\mathrm{op}}^2+e^{-N})I\), and the extra price term is \(O(N)\) times \(o(M)\) mass. No fictitious column enters the raw image.

## 4. A nonrectangular section on the actual marks

Let \(X,Y\) be independent right and left contrasts, with sign cuts the named axes of [the triple chart](rational-projective-heights-inside-one-row.md). For \(q\ge2\) take columns and scores
\[
 (e_1,e_2,e_3,e_2,e_1+e_2+q e_3),\qquad
 (-X,0,-X-Y,X,-Y)
\]
In cells \((--),(-+),(+-),(++)\) the unique maximizing bases \(135,123,345,145\) simultaneously maximize both signed coordinates. Their absolute determinants are \(1,1,1,q\). The corresponding square section has profile
\[
 d_{\mathrm{a}}=(3/4,1/4,3/4,1/2,3/4),
\]
and its right and left means are \(2\mathbf E X_+/3,\mathbf E Y_+/3\). Labels \(1,3,5\) each select **three quadrants**, not a product rectangle. Labels \(2,4\) select one quadrant and one half, respectively.

Set \(Q=3^{-1/2}\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\) and \(c=2/\sqrt3\). In the determinant-one metric \(Q\otimes Q\), every three-axis Gram minor is \(c^2\) by the complementary principal minor identity. The mean log eigenvalue is therefore \(\log(c^2)/3\le\log(4/3)\). The single quadrant and half have the same calibration \(\mu_i\le\log(4/r_i)\) by tensoring the named axes. Scalar evaluation with the unique top basis gives \(\Delta_{p,\mathrm{a}}=v_p(q)/4\).

Tensor this array with the [four-column half-section](how-much-of-a-mixed-index-survives-row-projection.md) \(C(q')=(e_1,e_2,e_1+e_2,e_1+q'e_2)\), \(q'\ge2\), using its three complementary **one-sided** contrasts on a separate left factor and repetitions \(D_1,D_2,D_3,D_1\). The resulting array has sixteen letters on the left, four on the right, six rows and twenty columns. The three extra half-cuts cannot share a scalar grid. Their square positive section has determinant \(q'\), and its Gram calibration multiplies with that of the three-quadrant sections.

The full product profile is a genuine supporting profile, including individual shifts. For the half-section alone, let \(\epsilon\) bound the shifts. Its restricted output flag \(F_\beta(t)\) and full flag \(A_\beta(t)\) agree at zero shifts: above zero the actual cuts lie in the positive section, and below zero that section fills the output. With shifts, all additional terms have scores in a fixed band \([-2\epsilon,0)\), whose output join \(K\) has rank \(O(\epsilon)\). Thus
\[
 F_\beta(t)\subset A_\beta(t)\subset
 F_\beta(t-2\epsilon)\cap(F_\beta(t)+K).
\]
Modularity bounds the rank excess by
\(r(F_\beta(t-2\epsilon)\cap K)-r(F_\beta(t)\cap K)\). Its integral is at most \(2\epsilon r(K)=O(\epsilon^2)\); hence the individual gradient is \((1/2,1/2,1/2,1/2)\). The bound is uniform for endpoint scales near one.

For the product, condition only on \(X,Y\). Outside an event of probability \(O(\epsilon)\), distinct scores of the five-column array differ by more than \(2\epsilon\); each difference is a nondegenerate Gaussian linear form. A column omitted by its greedy basis expands in selected columns of strictly higher score, so it remains redundant after any individual shifts of size \(\epsilon\), replacing its first label but leaving its original \(C(q')\) label unchanged. The conditional shifted volume is then a sum of the half-section volumes at the selected first labels, with their score translations. The exceptional event contributes \(O(\epsilon^2)\) to the shift error by Lipschitz continuity. Thus the joint shift gradient is \(d_{\mathrm{a}}\otimes(1/2,1/2,1/2,1/2)\). At zero shifts the endpoint derivatives per row add by the product law.

Each atom uses its own original sign cell and half-cut on independent factors. These conditional laws have the supporting means and finite variances, so §3 applies to the actual windows. The [basis-of-cuts formula](the-entire-prime-loss-of-a-basis-of-cuts.md) gives \(\Delta_{p,C}=v_p(q')/2\), hence the full base loss is \((v_p(q)+3v_p(q'))/2\) by the product volume law. In particular \(q=2,q'=7\) gives distinct losses at two and seven on the same marked section.

For arbitrary original cuts, the remaining problem is to find reference frames with controlled redundancy and calibrated Gram means, without assuming joint scalar disintegration.
