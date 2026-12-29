# CP397: the held fourth Witt digit does not certify the global volume row

The two original common-held CP397 directions give a split integral chart, but the marked pair \((\kappa,d)\) is not that chart at the dyadic prime. Keeping the original \(\kappa=1\) and the original fourth Witt test at \(7\) does not make the affine Teichmüller actor a globally integral endomorphism. The discrepancy survives an actual eligible local-volume test on the very same row. The matched primitive row supplies an exact local-volume component; it does not recover the prime-sum inequality.

## 1. The literal image and the global actor

Write \(U=B_y,V=B_k\) for the [original held directions][slope], and use \(c=Y_{01}\). They have \((\kappa,c,d)=(1,0,-7),(0,1,4)\), respectively. The held aggregate equations with \(A=0\) give \((X_0,X_1,X_2,X_3)=(k,l,-2l,4l)\), hence \(\kappa=k,\ d=k+4l\); in particular every original raw integral tuple with these holds satisfies \(d\equiv\kappa\bmod4\). Conversely \(U,V\) lift every pair satisfying this congruence, by taking \(\kappa U+(d+7\kappa)V/4\). Thus the exact image is
\[
  \mathcal L=\{(\kappa,d): d\equiv\kappa\bmod4\},\qquad
  F=\begin{pmatrix}1&0\\-7&4\end{pmatrix}.
\]
It has Smith factors \(1,4\), also after extending scalars to a ring of integers. Both single rows are onto, but the marked joint map is not. For example \((1,0)\) is not a joint cap image modulo \(4\). At \(7\), \(4\) is a unit and the actual chosen fourth-digit test remains valid.

To try to globalize the actor, take \(K=\mathbf Q(i)\) with \(i^2=-1\). The prime \(7\) is inert, and \(i^{49}=i\) gives the same Teichmüller lift of its residue. The dyadic prime \(\mathfrak q=(1+i)\) has \(\operatorname{ord}_{\mathfrak q}2=2\) and \(\operatorname{ord}_{\mathfrak q}(1-i)=1\). The old \(7\)-adic actor
\[
 d'=7\kappa+i(d-7\kappa)
 \quad\text{gives}\quad
 d'-\kappa=i(d-\kappa)+6(1-i)\kappa .
\]
For \(\kappa=1\), the second term has order \(3\) and the first has order at least \(4\); the image is not in \(\mathcal L\). In the split chart this is
\[
 c'=ic+\tfrac72(1-i)\kappa,
\]
with a pole of order one at \(\mathfrak q\) on the primitive slice. For the input \(U\) the proposed output \(d'=7-14i\) admits no original raw integral lift with unchanged holds and \(\kappa=1\). Scalar extension does not repair it. The normalized prime weights are \(\log7\) at the inert prime above \(7\) and \((\log2)/2\) at \(\mathfrak q\), not the same units. Restricting \(\kappa\) to \(\mathfrak q\) removes this pole but changes the original primitive slice. On the difference submodule \(\kappa=0\), the original actor is just multiplication by the global unit \(i\) and the volume comparison is exact there. The obstruction is the affine term at the nonzero held mark.

For a rational integral centre \(z\), the corresponding actor preserves \(\mathcal L\) exactly when \(z\equiv1\bmod4\), because the extra term is \((z-1)(1-i)\kappa\). The centres \(7+2\cdot7^h\) give integral approximants that agree with the original \(7\)-adic actor through depth \(h\), but no single fixed integral centre satisfies both conditions at all depths: \(7\)-adic agreement at every depth forces \(z=7\). The graphs of the finite approximants must not be identified with one global endomorphism of the original held carrier.

At the actual tested depth four, the repair is explicit: \(z_*=4809\), \(b=(z_*+7)/4=1204\), and the raw map
\[
  x\longmapsto x+V(i-1)(c-b\kappa)
\]
is an integral automorphism, with \(i^{-1}\) in the inverse, on the same held carrier over \(\mathbf Z[i]\). It fixes \(\kappa,\rho,A\) and both holds and agrees with \(H_7\) on the \(7^4\) cap. The exact primitive charged output is the relative row \(c'-b(1-i)\kappa=ic\), not the absolute \(c'\) row. Multiplication by the global unit \(i\) preserves the source balls in this fixed \(K\)-family by integrality in both directions. The repair compares the actual finite cap and relative row in a new \(K\)-family; it does not identify that family with a previously chosen \(\mathbf Q\)-family or preserve the inherited native metric.

## 2. Compare the same eligible projected row at two primes

The split chart has a genuine integral lift \(aU+bV\). On the columns \(U+xV,V\), the chart \((\kappa,c)\) is \(\left(\begin{smallmatrix}1&0\\x&1\end{smallmatrix}\right)\), so the literal projected row \((x,1)\) is eligible for the [source's surjective volume inequality][volume]. Put labels \((0,0)\), \((0,-h)\) on that row, where the first entry in each label denotes the zero Gaussian profile. Over \(\mathbf Q\) the real log-volume is \(J=0\); the local scalar volume is
\[
 \Delta_p=-\min(h,\operatorname{ord}_p x).
\]
The [bounded scalar calibration][calibration] proves this in one fixed source family: for positive rational \(x\) of order \(e\), \(x B_0+B_h=B_{\min(e,h)}\). Its proof uses the global bound on a single bordered row for \(x^N\), so an extra loss would force \(N\log x+\varepsilon\le\log(x^N+1)\) for all \(N\). This is a bordered identity, not a general assertion about the unbordered lattice \(xB_0\) or arbitrary additional Gaussian profiles. In the actual split primitive representation the same integer length is the depth-\(h\) loss of the ideal \(x\mathbf Z_p+p^h\mathbf Z_p\); the colength is attained on the original \(c\) row. To use the unsplit joint map \(F\) without dropping the actual defect, add identity border columns with label \((0,-h)\). Integral elimination leaves primitive \((1,0)\) and the scalar pair \((4,1)\) in the second row, with the second column shifted. This yields loss \(\min(h,2)\) at \(2\) over \(\mathbf Q\), zero at \(7\), and total \(2\log2\) for \(h\ge2\). The unbordered \(F\) is not a legitimate globally onto instance.

There is an independent held-out test on the same split projected row. Take
\[
 x_0=44\cdot343,\qquad x_1=16\cdot343 .
\]
Their difference is \(4\cdot2401\); \(U+x_jV\) agrees in every marked raw reduction at \(7\) through depth four, and the two inputs also agree modulo \(4\). Both have \(\kappa=1,\rho=7\) and the same exact holds and \(A\). Their \(d\) readings depart from \(-7\) by \(343\) modulo \(2401\); applying the same local actor multiplies that difference by the actual \(i\), giving the held fourth-digit comparison. Both values have \(\operatorname{ord}_7 x_j=3\). But at the held-out dyadic depth \(h=3\), the same eligible \(c\)-row gives \(\Delta_2=-2\) versus \(-3\), since the dyadic orders of \(x_0,x_1\) are \(2,4\). This did not fit any spectral curve to the dyadic result. The source's actual row masses and the deeper dyadic data are allowed to distinguish the two rows; the point is that the chosen \(7\)-adic band and its fourth cap do not remember that information.

## 3. Same row mass and full local values at 2 and 7, different at a new prime

One can hold the ordinary real row mass fixed as well. Choose \(s\ge2\), \(M=2^s7^4\), and a new prime \(\ell>\max(Q,7)\). Put \(x_0=2\cdot7^3\); choose \(1\le j<\ell\) so \(x_1=x_0+jM\equiv0\bmod\ell\), and put \(C=M\ell(\ell+1)>x_1\). For each \(r=0,1\), use the actual columns \(U+x_rV,\ U+(C-x_r)V\), with a primitive border \(V\). Each of the two unbordered columns has \(\kappa=1,\rho=7\) and unchanged \(A\) and holds. The two configurations agree mod \(M\) on their literal raw reads. The first column furnishes the same fourth-digit comparison as above.

The single original \(c\) row is \((x_r,C-x_r,1)\); the border makes it literally onto. Keep the two original zero profiles and shift only the border by \(-h\). Its real value is \(J=0\) and its house mass is **exactly the same**, \(C+1\), on both configurations. The bordered scalar joins give
\[
  \Delta_p=-\min(h,\operatorname{ord}_p x_r,\operatorname{ord}_p(C-x_r))
          =-\min(h,\operatorname{ord}_p\gcd(x_r,C)).
\]
At \(2\) and \(7\) the orders of this gcd are \(1\) and \(3\) for both configurations, so their local values agree at all depths there. At \(\ell\) the orders are \(0\) and \(1\), respectively. Thus for every \(h\ge1\) there is a new \(\log\ell\) loss in the second configuration at the chosen prime. The first gcd equals \(x_0\), so it has no other prime charges beyond \(2,7\). This proves that the finite marked caps, full local values at the original two primes, and equal zero-profile real charge and row mass cannot determine the all-prime data. The configurations are not the same physical columns, and nothing here asserts equality of their inherited real metrics or of unrestricted Gaussian profiles. It is not a failure of the product bound for a fixed matrix.

The [exact replay][replay] checks the raw congruences, the dyadic obstruction in \(\mathbf Z[i]\), and these held-out prime arithmetic tests. It does not formalize the source volume laws in Lean.

## 4. What the prime-sum proof still needs

The [fixed-prime index lemma][fixed] does not take this local scalar volume as a substitute for its pairing. It needs one genuinely uniform input modulo \(p^{2N}\), the actual Frobenius permutation on splitting homomorphisms, and the **same** arity-one digit-point lift in both entries of its pairing, with the specified period and profile-sum identities. The held slice \(\kappa=1\) is not even uniform modulo \(7\). The exact image \(\mathcal L\) over \(\mathbf Z[i]\) is itself an order (a fibre product along reduction modulo \(4\)), so a uniform sample modulo \(7^{2N}\) and its four distinct splitting coordinates can be supplied on the original raw chart: the two projections and their conjugates, with inert Frobenius swapping the conjugates. This supplies typed input for a separate source construction. It neither identifies the prior measured stack with the output of the arity-one source lift nor globalizes the old actor. Also \(7\) is below the cutoff in the [global rough-part result][prime], which requires \(Q\ge (2q)^2\) and \(q\ge2\). The \(p=7\) example tests a fixed-prime mechanism only.

The useful remaining gate is a mark-preserving comparison on a single uniform input, carrying its actual Gaussian labels and inherited real comparison into the source local gain. For one required row this has a concrete formulation: on one labelled input box \(Y\), compare \(\operatorname{val}(Y)-\operatorname{val}(Y\cap v^{-1}B_h)\) for the *same* literal matrix \(v\) at matching cofinal depths, together with the output marks that the comparison claims to preserve. To transfer the source pairing one would need those diagrams for both actual digit-point rays in the same cone, plus the prime proof's norm and near-height witnesses. This demands less than identifying every ambient point, but more than matching the response of a chosen cyclic line. Neither the split scalar row, an onto saturated replacement, nor choosing independent witnesses for the two proofs supplies that. A Witt graph at a chosen finite depth also does not by itself produce the Witt vanishing construction.

[slope]: cp397-marked-spectral-slope.md
[fixed]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Main.lean#L89-L125
[prime]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/CastelnuovoSeveri.lean#L92-L130
[volume]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/Defs.lean#L119-L158
[calibration]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/761f57e4/research/intrinsic-comparison/cp397-literal-image-divisor-correction.md
[replay]: ../../computations/support/cp397-held-volume-row.js

## 5. A nonzero fixed-prime test on the original raw sampling chart

There is a concrete positive instance of the source fixed-prime theorem on that chart, without using the previous held sample as if it were uniform. Still over \(K=\mathbf Q(i)\), take \(\kappa,c\) independently uniform modulo \(7^4\) and lift their integer representatives to \(\kappa U+cV\) on the original held chart. The sample \(V_0=\kappa+ic\) is then genuinely uniform in \(\mathbf Z[i]/(7)^4\). The identity and conjugation sheets read the literal \(\kappa+ic,\kappa-ic\); inert Frobenius swaps them. For the [separation requirement][frobenius] in \(\mathrm{IsFrobenius}\), \(i\) has distinct residues \(i,-i\), and \((a+bi)^7=a-bi\) on the residue field. On the raw chart sheet swap is \(\kappa U+cV\mapsto\kappa U-cV\).

Set \(n=1,\ \mathrm{top}=8,\ N=2\). Use one unit count on \((1,8/7]\) on the conjugate sheet, and one on \((7,8]\) on the identity sheet. Their count profiles are admissible on periods with lower endpoints \(1\) and \(7\), respectively. The one nonzero prime correlation at \(p=7\) is the identity-sheet term, with interval length \(1/7\) in the integration variable. The two lower points of each participating orbit are \(\mu,7\mu\) with \(1<\mu\le8/7\); its point above top in the target period is \(x=49\mu\), on the conjugate sheet. The two [polygon slopes][polygon] there are \(x/7,x/49\). Thus the first two weights of \(u\) are \(8x/49,x/49\) on \((49,56]\), and the profile mass is \(9/7\) using \(dx/x\). The lower source-profile inner products on the selected two pieces are \(2/7\) and \(8/7\), respectively. The actual fixed-prime lemma supplies, for this same \(V_0\),
\[
  \frac17+\frac97=\frac{10}{7}
    \ \le\ \sum_i\beta\big(\zeta(a_i,V_0),\zeta(u,V_0)\big).
\]
These are unweighted fixed-prime quantities. This is a genuine positive test of the source theorem on a uniform sample drawn from the original marked raw chart. It is not an evaluation of \(\beta\) by the charged scalar row in §2: the operands are the source's centered arity-one lifts of that sample. No source-to-native map of their generic labelled filtration rays has been established. Nor is the held \(\kappa=1\) actor test the uniform ensemble. The rational coordinate pair used here remembers both coordinates of \(V_0\) but is not closed under the non-base Witt actor. Replacing it by two independently \(\mathbf Z[i]/(7)^4\)-uniform coordinates would keep \(V_0\) uniform but the map to \(V_0\) would forget a nonzero kernel. Neither substitution identifies the two ensembles. The global cutoff remains unchanged.

[polygon]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Polygon.lean#L38-L112
[frobenius]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Frobenius.lean#L36-L55

### An obstruction to using only the old binary labels

For this chosen test there is a stronger gate than equality of finite caps. Let \(B\) be the complete pattern of the original finite binary Gaussian label sites (168 in the current construction), and let \(V_0\) be the canonical sample used above, with exactly \(7^8\) equiprobable values. Allow any coupling expressible on a finite collection of specimen sites, not just independent coupling. A centered source point cannot be nonzero and depend **separately** on \(B\) and on \(V_0\) in the source's [stabilizer sense][dependence].

To see this, enlarge the finite pattern to contain the supports of both variables and of any tested local permutation. Join a \(B\)-value to a \(V_0\)-value when their fibres meet in that pattern. A component containing \(a\) binary values and \(b\) sample values has probability \(a/2^{168}=b/7^8\), because the two descriptions are unions of the same pattern atoms. Coprimality forces each nonempty component to be the whole probability space. Thus the pattern atoms are connected by steps staying within one or the other fibre. Transpositions along those edges are legitimate local permutations and generate all permutations of this finite pattern. A point fixed by both stabilizers is therefore fixed by every local permutation. Treat it as a point on a constant variable; [centered orthogonality][centered] on two constant variables implies it has zero norm.

The chosen source digit points are nonzero and [depend on \(V_0\)][depends-digit]. Thus a reconstruction whose generic outputs depend only on the old binary labels cannot realize these same operands, even if it matches the finite caps and their scalar charges. This does not rule out dependence on the **joint** pair \((B,V_0)\), introducing genuine odd-alphabet specimen support, or a construction with no fixed finite binary support. Nor does it apply merely because a real-valued summary happens to admit a binary approximation.

[dependence]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/ConditionalProjection.lean#L39-L47
[centered]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/EntropyCone.lean#L184-L195
[depends-digit]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L100-L110
