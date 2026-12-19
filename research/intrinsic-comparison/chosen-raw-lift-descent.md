# Chosen raw lifts on the marked higher width square

The existence of a descended linked raw lift does not certify the raw lifts that were actually chosen. On the primitive-27 split chart the four horizontal raw comparisons and one common sign comparison give the exact chosen-lift obstruction. The cubic part transports through the actual coordinate refinements without a shear on these differences, but the vertical sign comparison still has no equivariant choice of lift.

## 1. The chosen-lift obstruction

Use the actual signs \(S_s\) modulo \(4\) and their full common mod-\(2\) ring \(S_0\) in [CP-375](split-linked-unit-width-descent.md). On either primitive-27 branch write \(E_s=S_s\otimes_{O_2}D_a\) and \(E_0=S_0\otimes_{O_2}D_a\), where \(D_a=O_2[\xi_a]\), \(\xi_a^9=\zeta^a\). Over the marked \(O_6\) enlargement use the three named children of [CP-370](higher-orbit-norm-descent-marks.md), written in their common coordinate model with their labels intact. The pure coefficient generators are \(\tau(\xi_a)=\xi_a^4\), \(\sigma=\tau^3\), and the cross-deck is \(\mathcal T(v)=(v_1,v_2,\sigma v_0)\). Componentwise \(\tau\) is \(D_\tau\); actual descent says \(\mathcal Tv=D_\tau v\). These maps fix the signed geometry and the formal raw variables.

Keep the mod-\(4\) raw models \(L_{22}=E[U]/U^4,L_{21}=E[U]/U^3\), with inherited repaired maps \(U\mapsto C+N\), \(U^2\mapsto2D\) upstairs and \(0\) downstairs, \(U^3\mapsto0\), \(D=CN\). Fix a **truly descended repaired tuple coming from linked raw units**. Choose independently one raw unit preimage \(u_{s,i}\) on each sign \(s\) and each child \(i=0,1,2\). The raw kernel for a single child is
\[
  K_{s,22}=1+2E_s U^2+E_s U^3,\qquad K_{s,21}=1+E_sU^2 .
\]
They are additive on the displayed coordinates, whose ideals are square-zero. Define the four aligned horizontal ratios
\[
            k_{s,i}=\tau^{-i}(u_{s,i})/u_{s,0}\in K_{s,v},
                  \qquad s=\pm,\ i=1,2 ,
\]
and the anchor common raw ratio
\[
  \overline u_{+,0}/\overline u_{-,0}
     =\begin{cases}
           1+\lambda U^3,&v=22,\\
           1+\lambda U^2,&v=21 ,
       \end{cases}
       \qquad \lambda\in E_0 .                                      \tag{1}
\]
Bars refer to the full common ring, not its closed field. Upstairs linked *repaired image* means the given divided \(D\) halves already prescribe the same \(U^2\) residue on both anchors. Constants and linear coefficients agree at either width. This is why the possible ratio in (1) is cubic upstairs and quadratic downstairs. The ratios are evaluated on raw units, not on the additive width charge.

The exact obstruction of the chosen array is
\[
         (k_{+,1},k_{+,2},k_{-,1},k_{-,2},\lambda)
              \ \in\ K_{+,v}^{\,2}\times K_{-,v}^{\,2}\times E_0 .   \tag{2}
\]
It vanishes exactly for a descended **and** linked chosen array: the first four comparisons impose descent on each sign, and then one anchor suffices for linkage on all three marked children. Every displayed obstruction is attainable within the fixed repaired fibre. Start with one descended linked raw lift (its existence is CP-375), set the anchor discrepancy by changing one sign's cubic coefficient upstairs or quadratic coefficient downstairs, and assign independent raw-kernel ratios at the other children. Without choosing an initial lift, the fibre is a torsor and (2) is its exact affine difference quotient by descended linked corrections.

Writing \(q=|E_0|\), freeness on each mod-\(4\) sign gives \(|E_s|=q^2\), \(|2E_s|=q\). Thus the chosen-lift defect has sizes \(q^{13}\) upstairs and \(q^9\) downstairs. The lower exponent is **nine**, not the exponent eight for CP-375's different repaired-existence problem. If using the canonical cubic guard \(\gamma_3=d-bc+b^3/3\), its difference between two lifts with the same first coefficient equals the cubic coordinate of their normalized raw ratio.

## 2. Width, common reduction, and the fixed upper fibre

For (2), width lowering sends each upper horizontal \((c,d)\) to the lower \(c\in2E_s\), and kills the vertical cubic \(\lambda\). This has image of size \(q^4\), kernel of size \(q^9\), and cokernel \(E_0^5\): four lower quadratic differences modulo \(2\) and the anchor sign difference. It is not onto even though the raw coefficient width map itself is onto.

There is one more condition if the given lower choices are to lift to the **fixed** upper repaired tuple. The lower normalized quadratic coefficient at each sign and child must reduce to the prescribed divided upper \(D\) half at that site. Equivalently, all five cokernel coordinates vanish and the common aligned anchor value equals the *given* upper divided half. The latter is not an equality of differences: a descended linked lower choice \(1+\xi_aU^2\) with its conjugates cannot lift into the upper repaired identity because any cubic term still leaves \(2\xi_a D\ne0\).

When the six prescribed quadratic residues agree, independent upper lifts exist with six arbitrary cubic coefficients, hence \(q^{12}\) choices. A **descended linked** upper choice over that lower array exists if and only if the lower array already descends and links, not merely when its cokernel tests vanish. In that case the cubic anchors are any linked pair in \(E_+\times_{E_0}E_-\), the other cubic coordinates their conjugates, giving \(q^3\) choices. This realizes the width kernel of size \(q^9\) on the obstruction within that fixed fibre.

Separately, reduce the original raw arrays to \(E_0\), retaining both sign slots. Recompute the chosen defect over this common coefficient ring rather than reducing the old kernel. Upstairs the recomputed raw kernel now contains both \(U^2\) and \(U^3\) independently, and there are two possible anchor discrepancies, giving \(E_0^{10}\). Reduction of the original upstairs defect hits only the five cubic lanes. Downstairs the recomputed defect is \(E_0^5\), all reached by reduction of the original lower defect. Width cuts the recomputed upper defect onto the five common quadratic lanes, but kills the entire cubic image of the old upstairs defect. None of these statements permits replacing a full common raw comparison by a closed residue or an inherited repair.

## 3. Actual coordinate refinement, not the relative return

Use the two [centered cube pullbacks of CP-372](refined-raw-width-guard-transport.md) at the named \(3,9,27\) orders, at the same actual sign precision. After the appropriate coefficient inclusion each is \(U\mapsto3U'+U'^2+U'^3\) modulo \(4\) and their direct centered ninth composite is the identity on the truncated variable. On a square-zero ratio the upper formula is
\[
           (c,d)\longmapsto(c,2c-d)=(c,-d),\qquad c\in 2E_s ,
\]
while the lower coefficient \(c\) is unchanged. The anchor \(\lambda\) transports in the corresponding raw degree. Thus on the **differences** in (2) there is no shear. The extra affine term of the cubic guard on full raw units cancels between lifts; one must not assume \(\gamma_3\) itself is unconditionally a transported scalar. The two steps cancel on the hidden coordinates, with their typed coefficient inclusions still in place.

This comparison only runs on actual typed arrows. After fixing \(O_6\), the order-\(3\) factor maps diagonally to the three order-\(9\) linear factors. Each named order-\(9\) child then maps to its matched order-\(27\) cubic child. In one such child the centered substitution over the parent coefficients is invertible. Therefore a higher raw choice lies in the actual middle child's pullback exactly when its coefficients lie in the matched \(\sigma\)-fixed coefficient subring, in either centered coordinate. Genuine descent does not give that: the upper guard \(1+\xi_a U^3\), or lower \(1+\xi_a U^2\), with its prescribed conjugates and the same common values on both signs, is descended and linked but not in the parent cubic-coefficient image. To pull a middle triple back further to the single fixed-\(O_6\) order-\(3\) factor requires diagonal compatibility as well; the three distinct middle \(\mu\)-conjugates do not satisfy it. The direct ninth composition does not give an inverse map for arbitrary independently chosen higher lifts.

On hidden ratios the correctly typed backwards norm takes coefficient trace and then the inverse centered cube: \((c,d)\mapsto(\operatorname{Tr}c,-\operatorname{Tr}d)\) upstairs and \(c\mapsto\operatorname{Tr}c\) downstairs on one matched edge. It uses each edge's degree (one for the named first \(O_6\) child, three for the second), not a norm along width. For the independent split comparisons, the total coefficient norm linearizes to the three-child trace and the pure cross-cocycle to \(\mathcal T-1\); the odd cyclic projector of CP-375 inverts this pair on these additive lanes at the actual precision. Separate child decks and the total trace can miss the hidden array with two equal order-two coordinates and the third zero: on one sign take the chosen lifts \((1,1+2U^2,1)\). Conversely a diagonal choice with even \(\mu\) in the upper cubic (lower quadratic) yields a nonzero descent difference invisible to the pure cross-cocycle alone, detected by the total norm. No relative return substituting \(4N\) or \(64N\) is used for these tests.

## 4. A natural horizontal mean and no vertical equivariant section

Each sign's horizontal defect has a choice-free correction inside the fixed repaired fibre. Align the three raw lifts by \(\tau^{-i}\) and write them \(x_0,x_1,x_2\). The mean
\[
       m=x_0\bigl((x_1/x_0)(x_2/x_0)\bigr)^{1/3}
\]
is defined using the unique cube root in the raw square-zero kernel (3 is a unit; its exponent divides four). Changing the starting aligned entry multiplies the product in parentheses by the inverse cube of that change, so the mean is unchanged. It is natural for the literal width, the typed coordinate refinements, the pure deck and the physical sign maps. Replacing the aligned lifts by this common value descends each sign without choosing a lift origin. The two means need not link; their remaining vertical defect is (1) recentered by the common reductions of the horizontal ratios.

There is no additive section of this vertical obstruction even over the repaired identity: a section on a source class killed by \(2\) would have to select corrections killed by \(2\), hence even cubic coefficients upstairs or even quadratic coefficients downstairs on both mod-\(4\) signs. Their common difference is zero. There is also no physically equivariant **set** section of the full exact obstruction display. Use the actual opposite-hand sign involution of [CP-368](physical-sign-swap-and-coefficient-norm.md), and take zero horizontal defect with \(\lambda=1\). This target is fixed by the sign exchange (the common sign is characteristic two). A fixed raw pair would have its two hidden coefficients related by the physical exchange, which is the identity on the **closed** field, so its vertical defect would have closed reduction zero. Thus this fixed target has no fixed lift. The same-hand square \(t_X\mapsto-t_X\) gives a separate fixed-target test using \(\lambda=\bar t_X\): a fixed coefficient has even \(t_X\)-slope in the monic sign basis, and such slopes cannot lift that common difference. These obstructions concern equivariant choices of representatives, not the equivariance of reporting the obstruction itself.

For a genuine initially linked physical control on either width, use \(1+t_s\xi_a U^3\) upstairs, \(1+t_s\xi_a U^2\) downstairs, and transport one sign only while keeping the pure coefficient conjugates. All repaired images remain unchanged and each sign still descends, but the common vertical defect is \((1-\bar i)t_X\xi_a\ne0\) up to order. The upper control is erased by lowering, exactly as (2) predicts. This does not conflate a physical sign hand with the coefficient deck or an internal relative return.

**Reproduction.** Run [check_chosen_raw_lift_descent.py](../../computations/check_chosen_raw_lift_descent.py) beside the CP-372/371/370/368 checkers. It checks both actual branches and widths, chosen lifts over nonidentity repaired data, the affine mean, fixed-upper and actual coefficient-preimage failures, the pure norm/cross controls, and the physical full-common witnesses.

