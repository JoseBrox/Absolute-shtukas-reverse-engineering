# A sharp rational Hermite evaluator for the unchanged native point

Use the [same CP397 widened actor](native-or3-same-actor-rough-prime.md) \(V=\kappa+ic\), with the original \(E,Z\), both literal tags and all held prime-power reads. This is a typed evaluation construction en route to height, **not** a height witness.

Take a new independent auxiliary Gaussian box \(U=u+iv\) with both coordinates uniform modulo \(625\); \(V\) and its original probability law are not changed. The actual rational-integer cubic is
\[
 P(z)=2\kappa+2cz+(z^2+1)\bigl(u+(v+c)z\bigr).
\]
It satisfies \(P(i)=2V\) and \(P'(i)=2iU\); at \(-i\) take the literal conjugate. These two pairs separately have independent value and first derivative. At each integral rational node, all Taylor coefficients divided by their factorials are ordinary rational integers. Degree three is minimal for this independence with rational coefficients: for a quadratic \(P(z)=a+bz+dz^2\), \(\Re P'(i)=b=\Im P(i)\). The latter is not constant on the unchanged actor.

The coefficient tuple is \((2\kappa+u,3c+v,u,c+v)\). Its determinant as a linear map of the four independent residues \((\kappa,c,u,v)\) is a unit modulo \(625\) (absolute value \(4\)). It therefore has the actual full four-coordinate ordinary residue law modulo \(625\). The \(\kappa,c\) uniformity was already in the original menu, and no independence from the fully retained old record is asserted for them.

## The exact evaluation interface, one sheet at a time

Let \(b_s\) be the actual two ratio-five windows at scale \(s\). The two original points are respectively the one-active-coordinate digit point with \(s=1,\ V\), and with \(s=p/4,\ \bar V\); other slots are zero. This uses the [zero-slot rule](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/DigitPoint/Basic.lean#L54-L78). At a given \(s\) use the complete two-position envelope \(\gamma_s=\mathrm{window}\ 2\ s\ (25s)\). Its modulus requirement is \(5^4=625\). The [integer-coordinate full norm](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L320-L328) thus applies to the actual ordinary coefficient tuple into the same selected \(\mathbf Q(i)\) cone, without identifying it with a cone chosen over \(\mathbf Q\). The [Taylor full-norm rule](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/ShearSwap.lean#L26-L36) then covers profiles bounded by multiples of \(\gamma_s\) at each evaluation. This is a geometric rule for the Taylor chart, not a claim that the evaluated Taylor tuple is independently Gaussian uniform modulo \(625\).

The interlaced profile list is \((b_s,b_s.\mathrm{drop}\ 1,0,0)\), not \((b_s,0,0,0)\). The first derivative's profile pays only on the band where a second input position is active. The absence of that slot in the affine proposal violates interlacing. Scalar \(2\) is removed only by the generic digit-point rule; it neither changes the actual \(V\) nor substitutes for any named cap map. This verification evaluates the two scales **separately**; it is not one already priced mixed-scale flag.

The [Harder–Narasimhan interpolation identity](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Interpolation.lean#L124-L161) has a reversed infinity flag as well as the rational evaluation flags. The algebraic repair only produces independence of the *first* derivative. For a real-coefficient polynomial the positive-order Taylor coefficients at \(i\) determine \(\Im P(i)\): compare \(P(-i)\) with the Taylor expansion at \(i\). Thus independence of the whole coefficient record of an infinity background cannot be read off from independence of the first derivative. For the actual covered flag take \(\omega(j,\mu)=\mu b_s(j,\mu)\), so the reversed infinity term \(G\) has \(G_0=3\omega\). Its actual background \(g\) has
\[
                 \langle g,y_i(V)\rangle
                    =\langle G_0,b_s\rangle_{\rm prof}
                    =3\operatorname{LebWeight}(b_s)>0
\]
by the common full-norm pairing. Thus the whole background cannot be a cone point depending on a variable independent of the target actor. It cannot be peeled off using independent-point projection, even though the first derivative alone could be. This does not forbid a different quantitative subtraction, a small background after rescaling many nodes, or a more selective construction.

The missing upper still needs defining, numerically priced rational and infinity flags with an error at the original charged scale; no such price follows from residue uniformity and the typed evaluator. No comparison changes the original named charts, claims the anchored metric, or finishes the Witt chain. No Lean compilation.
