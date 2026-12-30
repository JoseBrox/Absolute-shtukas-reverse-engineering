# The primitive digit missing from the actual mixed seed

Use the same mixed seed \(K\bmod25,C_0\bmod5\) and the literal operation in the [remaining contact test](native-or3-i0-contact-diagnostic.md). Let \(C_0\in\{0,\ldots,4\}\) denote its old least integer representative. Let \(q=b_s\mathbf1_{\mu\le (3\sqrt{10}/4)s}\) be the proposed two-grade scalar prefix. This note distinguishes three tests: uniform primitive digits, actual norm saturation, and a conditional entropy test. They do not have the same verdict.

## A sharp primitive deficit in the literal seed

At either split place over 5, use \(i=\pm7\bmod25\). Write \(R=\mathbf Z/25\). The actual image is
\[
  (K\pm7C_0,C_0)\in R^2,\qquad K\in R,\quad 0\le C_0\le4 .
\]
This is a uniform measure on 125 atoms, and its image modulo 5 has rank two. It is not an additive subgroup: in a wrap of \(C_0+C'_0\), the displayed section subtracts \(5(\pm7,1)\) from the ambient sum. Compensating in \(K\) cannot remove the second component. More generally, an additive lift from \(R\oplus R/(5)\) to \(R^2\) must send the \(R/(5)\) summand into \(R^2[5]=5R^2\). Its reduction modulo 5 has rank at most one, even after an invertible linear change in the target. This is sharp as a rank bound: \((K,C_0)\mapsto(K,5C_0)\) embeds all 125 atoms but loses the literal low \(C_0\) read. The obstruction is one primitive reduction direction, not loss of the 125-atom sample itself.

A literal uniform completion in both depth-two slots requires exactly \(\log5\) extra conditional entropy above the original pair \((K,C_0)\). That pair can be read back from the full residues, so the claim follows from the chain rule, and a five-label auxiliary must map bijectively to the missing \(C\)-high digit on each actual \((K,C_0)\)-fibre. The old high digit \(H\) supplies it once, but \(H\) is the held read in the compensating record; moving it into the seed would change that comparison.

Ramification does not produce a missing literal digit from \(C_0\). In a finite local extension with \(5=\pi^e u\), \(e\ge2\), the integer representatives still give only the five constants modulo \(\pi^2\); a full depth-two residue module of residue degree \(f\) has \(5^{2f}\) elements. Also the split criterion uses a chosen place map to \(\mathbf Z_5\), which is not a map representing this ramified place: it would make the uniformizer have \(5\)-adic valuation \(1/e\). These obstructions apply to uniform primitive-cap proofs. They do not assert that a short two-grade profile cannot attain its norm.

## Exact norm criterion, distinct from the raw cap

The joint profile \((b_s,q)\) on \((K\pm iC_0,C_0)\) is full norm if and only if the scalar \(q\) on \(C_0\) is full norm. Restriction proves necessity. For sufficiency, let \(y=\zeta_{b_s}(K\pm iC_0)\), \(z=\zeta_q(C_0)\). The first is full norm from the actual independent complete \(K\bmod25\) seed and the tagged split evaluation. If the second is full norm, independent-noise acuteness gives \(\langle y,z\rangle=0\). The two coordinate restrictions pair with the joint point by at least their squared norms. Cone superadditivity, the norm formula for \(y\dotplus z\), and the [joint norm upper bound and restriction identities][basic] then force equality and joint full norm.

The scalar prefix is an indicator profile with mass and squared profile norm both \(\log5=H(C_0)\). The [information pairing identity][rules] therefore makes scalar fullness equivalent to the literal generic equality \(\zeta_q(C_0)=\operatorname{Info}(C_0)\): the pairing and both squared norms agree. It is also equivalent to equality of those two reductions at **one** chosen split place over 5, because reduction preserves each point's norm; equality of the reductions forces saturation of the scalar profile norm. This is an equation in a reduced filtration cone, not an equality of raw residue images. No such reduced equation or counterexample for the literal five-point sample is established here.

## A test at 2, and its exact limitation

The scalar prefix contains both complete ratio-two windows on \((9s/8,9s/4]\). Fullness would make the corresponding subprofile \(\theta\) have squared norm \(\log4\) and pair \(\log4\) with \(\operatorname{Info}(C_0)\). The actual law of \(R_2=C_0\bmod4\) is \((2,1,1,1)/5\), of entropy \(\log5-(2/5)\log2<\log4\). **If** the 2-reduction of \(\zeta_\theta(C_0)\) factored through this actual four-residue record, conditional projection and Cauchy would bound the reduced pairing by \(\sqrt{\log4\,H(R_2)}<\log4\). Reduction can only increase the stated generic pairing, so this would refute fullness.

That extra factorization cannot be imported as a general law, not even for least consecutive representatives with the same two grades. Take uniform \(U\in\{0,\ldots,24\}\). The two complete ratio-five windows on the same initial band are full by the [split norm criterion][criterion]; their two ratio-two subwindows are full by restriction. Yet \(U\bmod4\) has weights \((7,6,6,6)/25\) and entropy strictly less than \(\log4\), so the same projection argument proves that the reduced ratio-two point does **not** factor through \(U\bmod4\). Even scaling a scalar input by 4 can collapse a raw cap without changing its digit point by the [nonzero scalar rule][basic]. The literal five-point case must use information beyond either of those generic intuitions. The [available residue proof][residue] assumes uniformity on the top cap, and its successor step uses this hypothesis in both the entropy equality and the uniform enlarged pair with the original marginal. Neither holds for the actual four-residue law above; it is not a one-sided theorem for this nonuniform sample.

Both the primitive obstruction and the reduced test were independently checked. No first-candidate verdict or charged estimate follows. No Lean compilation claimed.

[basic]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/DigitPoint/Basic.lean
[rules]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L105-L156
[criterion]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Criterion.lean#L52-L83

[residue]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/Residue/Main.lean#L197-L277
