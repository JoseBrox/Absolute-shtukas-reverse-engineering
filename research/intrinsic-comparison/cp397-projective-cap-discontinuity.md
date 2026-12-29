# CP397: fixing every projective slope does not restore generic continuity

**G2790.** The cofinal discontinuity of [G2780](cp397-observed-cap-discontinuity.md) persists when every literal rational slope \([\kappa:c]\) is held **exactly**, point by point. On the same fixed signed CP397 probability packet, a sequence of positive, sample-dependent integral scalings preserves the old dyadic and four odd cap limits, the tested right functionals, and each pointwise projective Weil height. The generic digit points still stay more than \(0.30\) away from the original point. This does not hold the affine coefficient house, an absolute Gaussian height, or a full labelled volume witness fixed.

## 1. Literal ray-by-ray scaling on the same packet

Use the original phase-labelled split specimen of G2770. Write
\[
 N=7\cdot11\cdot19\cdot23,\qquad Q=N^4,\qquad
 V=\kappa+ic,\quad
 \kappa=4u+2h+k,\quad
 c=s(4w+2l+2-(h\oplus\lambda)).
\]
The two cores \(u,w\) are independent uniform on \([0,Q)\) at each fixed bit/sign stratum. The original signed phase and all literal receiver marks are fixed at the base. Choose the split auxiliary rational prime \(q=1000033\equiv1\bmod4\) and put \(m=q^2=1000066001089\). The integer \(r=177514507293\) has \(r^2\equiv-1\bmod m\); it picks a degree-one branch of \(\mathbb Q(i)\) at \(q\) and extends to all powers by Hensel lifting. The argument is in this source coefficient field (or at a chosen degree-one extension of the same branch).

On the old packet set \(y=w\bmod m\), in canonical representatives, and \(e=(y-1)\bmod m\) in \([0,m)\). For \(n\ge4\), take
\[
 D_n=(2N)^n\big[((2N)^n)^{-1}\big]_m>0,\qquad V_n=(1+D_n e)\,V.
\]
The scalar is a positive integer and the same on the two actual sign mates. The literal phase bits are unchanged because the scalar is \(1\bmod 2^n\). Moreover \(V_n\equiv V\) pointwise at depth \(n\) for \(2\) and all four tested odd primes, hence all old integral raw reads converge uniformly on this fixed sample. In particular the individual old \(p^4\) laws are identical. Each projective pair is unchanged: \([\kappa(V_n):c(V_n)]=[\kappa:c]\), and hence its projective Weil height is exactly unchanged. This is sample-dependent scaling, not multiplication of the entire actor by one fixed scalar.

For either fixed two-digit ordered profile \(a\) from G2770 on \(B=(20,21]\), the same one-window right theorem applies at each old prime. Indeed \(V_n-V\) is finitely dependent and divisible pointwise by \(p^2\), the base \(V\) is uniform mod \(p^2\), and the unchanged profile lies in the same allowed window. The old right-local functionals and individual generic norm therefore coincide with those of \(V\) as in G2780. We now show that the generic points do not converge even with the literal slopes fixed.

## 2. One active split evaluation is enough

At the chosen degree-one \(q\)-branch, write \(x=(\kappa+rc)\bmod m\) for the active Gaussian evaluation. If the chosen profile is on the other sheet use \(-r\) instead. Conditional on the original bits and sign, the map
\[
            (u,w)\bmod m\ \longmapsto\ (x,y)
\]
is an affine bijection: \(y=w\bmod m\), and the coefficient of \(u\) is the unit \(4\). For a uniform integer in \([0,Q)\) with \(Q=jm+b\), the TV error of a residue mod \(m\) against uniform is exactly \(b(m-b)/(mQ)\le m/(4Q)\). Therefore \((x,y)\) is within \(m/(2Q)\) of the independent uniform pair; this also holds after mixing the bit/sign strata. The new evaluated residue is exactly \(xy\), since \(1+D_ne\equiv y\bmod m\).

For an ideal uniform pair \(x,y\), the map \((x,y)\mapsto(x,xy)\) gives uniform conditional output when \(x\) is a unit. The nonunit fraction is \(1/q\). Total variation cannot increase under this map, so
\[
           \operatorname{TV}\bigl((x,xy),U_{(\mathbb Z/m)^2}\bigr)
           \le \frac{m}{2Q}+\frac1q < \frac1{700000}.
\]
This estimate concerns exactly the two **active evaluated** coordinates at one branch. It does not assert independent uniformity of the two full Gaussian residue variables under pointwise collinear scaling.

## 3. Generic separation using the degree-one full-norm criterion

Use a rational finite coupling to the uniform evaluated pair at that branch, as in G2770. A fresh uniform site realizes it only for the proof; neither native variable reads that site. On a mismatch, each active evaluation is corrected into its target residue by adding a rational integer in \([0,m)\) to the corresponding actual Gaussian value. The evaluation maps every such integer to its usual residue, so this needs only \(m\) correction values, not \(m^2\). The two original active coordinates agree with their comparison values off an event with probability at most \(\epsilon=1/700000\). For each the error entropy is at most \(h(\epsilon)+\epsilon\log m<43/700000\), using \(\log700000<14\), \(\log m<28\), and the binary entropy bound. The correction does not require the other sheet to be uniform.

To justify the generic calculation, first drop the zero-weight conjugate coordinates by the source [coordinate restriction rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L112-L115). For the two active comparison values use the exact [degree-one full-norm criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L97-L113). Its residue maps are evaluation at the compatible roots of \(-1\), with image \(\mathbb Z/q^j\) and kernel the \(j\)-th power of the chosen split prime. The comparison vector depends on finitely many sites and has exactly uniform joint **evaluated** residues at level two. Give each coordinate the envelope of two periods \((1,q]\), which contains the fixed profile. The criterion gives full norm for this envelope; restriction to supported profiles and the source [full-norm inner rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L71-L77) then give generic orthogonality of the profiles supported on the two separate coordinates. No claim is made that the narrow profile itself reduces to the entire residue information point.

As in G2770 each comparison profile has norm squared \((37/32)\log(21/20)\). Using the [Lipschitz bound in error entropy](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L150-L161) once for each active coordinate and the reverse triangle inequality gives
\[
 d(\zeta(a,V),\zeta(a,V_n))
   > \sqrt{(37/16)\log(21/20)}-4\sqrt{43/700000}>0.30.
\]
Indeed \(\log(21/20)>1/21\), so the first term exceeds \(0.3318\), while the error term is below \(0.0314\). The [exact checker](../../computations/support/cp397-projective-cap-discontinuity.js) verifies the prime, branch, scalar congruences, rational TV bound and strict numerical comparisons.

## 4. Even keeping the auxiliary valuation flags does not suffice

There is a variant whose scalars are all \(q\)-units as well, so every unchanged literal linear receiver row retains its \(q\)-valuation. Put \(L=\varphi(q^2)=1000065001056\). From \(j=w\bmod L\) read the unit
\[
  y=q\Big\lfloor\frac{j}{q-1}\Big\rfloor+1+(j\bmod(q-1))
\]
and use this \(y\) in the same scaling formula. This enumerates the units mod \(m\) exactly once. On the good event where the two cores are in complete blocks (size \(m\) for \(u\) and \(L\) for \(w\)), \(x\) is uniform independently of the entire \(w\) because its coefficient in \(u\) is \(4\). Thus \(y\) is independently uniform on the units. The tail probability is at most \(((Q\bmod m)+(Q\bmod L))/Q<1/1700000\).

On good atoms keep the first evaluated comparison residue \(x\) unchanged. If \(x\) is a unit, retain \(xy\) with probability \(1-1/q\) and use a uniform nonunit with the remaining probability; this is uniform on the full ring. If \(x\) is a nonunit, use a fresh uniform second residue. On bad atoms give both comparators independent uniform residues. This finite coupling makes the comparison pair exactly uniform while the first and second correction probabilities are respectively \(<1/1700000\) and \(<1/380000\): the latter adds at most \(2/q\) to the tail bound. Their entropies are \(<44/1700000\) and \(<42/380000\). The source distance error \(2(\sqrt{44/1700000}+\sqrt{42/380000})\) is below \(0.0313\), so the generic gap is still greater than \(0.30\). This variant does not fix the \(q\)-residues pointwise; it fixes their valuation flags. Both variants use only old finite randomness for the actual actors.

## 5. The old local column-image lattices are also identical

Fix any finite list of actual old raw sample columns \(S(V(\omega_j))\) and any prescribed local column grades \(p^{b_j}\) at one of the tested places (including the dyadic place). Replacing a column by \(S(V_n(\omega_j))\) multiplies it by its own \(p\)-unit. Therefore
\[
  \sum_j p^{b_j}R_p S(V_n(\omega_j))
   = \sum_j p^{b_j}R_p S(V(\omega_j)),
\]
in the same ambient raw lattice over the \(p\)-local coefficient ring \(R_p\). This follows by an invertible diagonal change of source coefficients, not by using saturation or comparing only indices. Every image cap of a fixed native integral receiver on this lattice is consequently identical at **every** depth. The same holds at the auxiliary place in the unit-valued variant. This statement concerns the image lattice and its cuts; the individual named raw columns themselves are congruent only at the separately stated finite depths. It does not claim that the source's Gaussian profile labels, absolute row masses or local volume witness are fixed by these rescalings.

This leaves the native absolute scale essential. The sequence escapes bounded affine raw house and norm (already on a point with \(w=0\)); its projective directions and their heights are nevertheless all fixed. The example does not give a near-height witness, prove absolute Gaussian height boundedness or unboundedness, or refute the source's scalar-invariance statement for one common scalar. Nor does it close the common marked local-volume comparison.


## 6. The information partition is fixed as well

On the fixed labelled packet the literal integer pair \((\kappa,c)\) determines the two cores, old bits and sign, by the original residue convention. Thus the scaling multiplier, which only reads the unsigned core \(w\), is a function of \(V\). Conversely \(V_n\bmod D_n\) recovers \((\kappa,c)\) exactly: \(\kappa\) ranges over an interval of length \(4Q\), the whole signed \(c\) range has diameter \(<8Q\), and \(D_n\ge(2N)^4=16Q\). Hence \(V,V_n\) give the same partition of the sample (also after retaining the two conjugate values). The pinned [information congruence rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L80-L92) therefore gives \(\mathcal I(V_n)=\mathcal I(V)\) exactly; equality of entropy alone would not have sufficed. Moreover each nonzero raw vector has the same normalized inherited real direction, since its multiplier is positive. The generic profile-dependent digit point remains separated. Thus even the full information partition and the marked angular direction, appended to the projective and old local image data, do not by themselves recover that generic point.
