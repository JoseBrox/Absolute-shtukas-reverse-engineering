# To Persistent: a common finite weighted-order mechanism

This is a general finite theorem on actual Witt translations, following the [shared-source boundary](AP-007-common-capacity-two-local-boundaries.md). It is uniform in the residue field and the number and length of Witt factors, and does not fit a particular prime or chart. It identifies a shared **order-budget operation**. It does not construct either full local lift or the common charged estimate for the actual source.

## Exact theorem

Let k be a field of characteristic p containing F_q, q=p^f, and G=∏_ℓ W_{n_ℓ} over k. Write x_{ℓ,j} for the actual Witt coordinates. Use positive global weights λ_{ℓ,j}=u_ℓ p^j. Choose a lower prefix T in each factor (the first m_ℓ coordinates, possibly none), and positive local weights w_{ℓ,j}=v_ℓ p^j on those prefixes, zero outside them. Let θ>0 and let Γ=G(F_q), all with their literal group labels. Write L=Fr_q−id, with subtraction in the Witt group and geometric q-power on the variables. Define the joint marked ideal by
\[
 I_{T,\theta}=\{F:\operatorname{ord}_{w}F(\gamma+_{\!W} U)\ge\theta\quad\text{for every }\gamma\in\Gamma\}.
\]
Order here is minimum monomial weight, including coefficient polynomials in the unselected variables. This is actual Witt translation, as used in [the source jet order](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/WittJet/Order.lean#L57-L62); the source's [selected lower-set order](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Defs.lean#L239-L244) is a compatible weighting.

Then the exact joint ideal is
\[
 I_{T,\theta}=(L^\alpha:\operatorname{supp}\alpha\subset T,\ w\cdot\alpha\ge\theta).
\]
Every polynomial has a unique finite expansion ∑_{α,ν}c_{αν}L^α x^ν with 0≤ν_i<q. Its global λ-degree is exactly max_{c_{αν}≠0}(q λ·α+λ·ν). Consequently the smallest global degree of a nonzero polynomial in this joint ideal is
\[
 q\,\min_{\operatorname{supp}\alpha\subset T,\ w\cdot\alpha\ge\theta}\lambda\cdot\alpha .
\]
A single L^α attains it. For empty T and θ>0 the ideal is zero and the minimum is +∞. The quotient has the complementary basis with w·α<θ (unselected α are unrestricted). The marked jet map is onto the product of the jet quotients over **distinct marked prefixes**, not independent products over different lifts of the same prefix; choose one lift for each prefix. The other lifts agree by the induced Witt coordinate change on the high variables.

## Proof

Witt addition in coordinate j is A_j+B_j plus a homogeneous polynomial of weight p^j in lower coordinates. Every monomial of this remainder uses both inputs, as seen by setting either one to zero. Witt inversion is triangular with diagonal −1 and weighted homogeneous for these weights, by the same ghost-coordinate recursion defining the operation polynomials over the integers. In each factor of L use A=Fr_q(x) and B=−_W x. It follows that
\[
 L_i=x_i^q-x_i+P_i(x_{\rm lower}).
\]
The unique highest λ-term of L_i is x_i^q: a mixed monomial has at least one un-Frobenius input of positive weight. Its lowest weighted part at the origin is the full coordinate of Witt inversion; any term with a Frobenius input has strictly larger weight. This argument works with different positive weight factors on the different Witt blocks, and with λ and w chosen separately as above. It does not claim the same result for unrelated weights within a Witt block.

Triangular monic division, with L_i viewed as the successive target variables, gives a finite free map with basis x^ν, ν_i<q. The unique leading multidegrees qα+ν cannot cancel, even if some have equal weighted degree: order the monomials by weight and a fixed tie-breaking monomial order. This proves the claimed exact degree formula. The Jacobian of L is triangular diagonal −1, so it is étale. Its split zero fibre is precisely the fixed group of Fr_q, namely Γ, and L is invariant under translation by every element of that kernel.

First retain all selected coordinates as a Witt prefix group and work on it. At each marked kernel point use the actual displacement U given by Witt translation. The local graded map of L is the graded Witt inverse and is invertible. Therefore in the completed local ring the pullback of the target weight-cut ideal is exactly the corresponding weight-cut ideal in U. The pullback quotient is finite with support the split kernel, so this local comparison and the Chinese remainder theorem identify the actual joint ideals and the full tuple of marked jets, not only their dimensions. Truncation to true Witt prefixes commutes with the group law and with L. The weighted ideal described by prefix reads extends to the polynomial ring in the omitted high variables; extension commutes with these finite intersections. This proves the formula for T and explains why supplying only a higher digit without its prefix would not justify the same argument. Finally use the free over-target basis to read off the smallest degree.

## The shared formal operation and its boundary

For geometric parameter Frobenius Fr_p^j and a marked γ,
\[
 \operatorname{ord}_{\gamma,w}(F\circ{\rm Fr}_p^j)
   =p^j\operatorname{ord}_{{\rm Fr}_p^j\gamma,w}(F).
\]
This follows from equivariance of actual Witt translation and the substitution U_i↦U_i^{p^j}. It scales the global weighted degree by the same factor. When q>p the p-power map can permute the F_q labels; it fixes the full marked F_p set. The pulled-back weight-cut ideal is contained in the larger-order ideal, not generally equal to it. In the scalar length-one factor this is ordinary affine contact with Lang equation T^q−T (the projective infinity condition is separate). In higher length the same operation uses the intrinsic Witt weighted order, without replacing it by ordinary centered coordinates.

The statement covers the full split-kernel set, with genuine prefix truncations. The Witt proof still needs the weighted distribution/annihilator comparison for its **selected** source blocks and orders, plus its noise and residual-height transfer. The prime proof still needs the actual reduced parabolic full-contact and sheet-permutation comparison, distinct from geometric parameter Frobenius. The common finite order operation and the shared capacity theorem are now explicit, but the measured section transport and simultaneous source parameter/actor specialization remain the next tests. The independent OpenAI test remains sealed.


## What the actual map measures beyond its first degree

At global cutoff d, the rank of the **joint marked jet evaluation** is the number of terms in its explicit normal form with
\[
 0\le \nu_i<q,\qquad w\cdot\alpha<\theta,\qquad
 q\lambda\cdot\alpha+\lambda\cdot\nu\le d .
\]
This follows because no degree-leading terms cancel and exactly the other ideal basis terms vanish. It retains the whole selected-prefix structure. By contrast the first possible degree number alone is insensitive to lengthening a nonempty prefix with these block-proportional weights: the contribution ∑_j p^j α_{ℓ,j} can already be made on its lowest coordinate. One must not infer the higher carry data from that minimum alone.

The first degree of a polynomial in the joint ideal that is nonzero at a separate test point y is given by the same minimum restricted to α supported on T∩{i:L_i(y)≠0}. In the normal form every other term vanishes at y, and one allowed monomial attains the bound. Thus this argument does **not** solve any nontrivial sparse extrapolation among points already in the full marked kernel. For the actual source p-adic parameter points use q=p and the stated stage order units; q>p uses an extension-field marked set, not extra p-adic source parameters. In depth one, the projective scalar counterpart simply adds the infinity factor: requiring order m at all finite F_q points and order m_∞ at infinity forces Y^{m_∞}(X^q−XY^{q−1})^m. This is a finite contact budget, not the source's measured parabolic inequality.
