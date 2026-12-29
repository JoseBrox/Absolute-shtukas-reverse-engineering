# CP397: matched conditional magnitude laws still leave a generic separation

**G2800.** The two cofinal lifts below share the same fixed labelled base actor. At each level they have the same **whole native real law conditional on the base**, every literal projective direction pointwise, identical tested local column-image lattices, and the same original information partition. Their fixed-profile right pairings agree at all four observed primes. Nevertheless the two generic source points remain at distance greater than \(0.331\). This combines the matched-law condition of [G2780](cp397-observed-cap-discontinuity.md) and the projective/local-lattice condition of [G2790](cp397-projective-cap-discontinuity.md) in one pair. A law of the absolute magnitudes, even conditional on the low actor, is not their pointwise assignment to old sample labels.

## 1. One fixed base actor and one literal permutation

Use the original finite phase-labelled CP397 packet, with \(N=33649\), \(Q=N^4\), independent uniform cores \(u,w\in[0,Q)\), old bits \(h,k,l\), old sign \(s\), and fixed labels \(\lambda,\ell=k\oplus l\). For each old prime \(p\) let
\[
  \beta_p(u)=\left\lfloor p^4u/Q\right\rfloor,\qquad
  \beta(u)\equiv\beta_p(u)\pmod{p^4},\quad 0\le \beta(u)<Q ,
\]
using CRT, and likewise for \(w\). Each quantizer is individually uniform at its prime. The common cut intervals within which all four quantizers are fixed have exactly \(427201\) cells: their internal cut positions \(jQ/p^4\) are disjoint between different primes. No joint four-prime uniformity is claimed for \(\beta\).

Set \(q=29\), \(m=q^2=841\), a unit modulus for all the old places. Start with \(\kappa_0=4\beta(u)+2h+k\) and \(c_0^+=4\beta(w)+2l+2-(h\oplus\lambda)>0\). Independently add the least nonnegative multiple of \(4Q\) needed to make
\[
 \kappa_B\equiv1\pmod m,\qquad c_B^+\equiv0\pmod m .
\]
This is possible since \(4Q\) is a unit mod \(m\). Define the fixed actual actor \(B=\kappa_B+i s c_B^+\). It has the original signed phase, each individual old \(p^4\) uniformity, and \(B\equiv1\bmod m\) in \(\mathbb Z[i]\) itself. The magnitude correction is a deterministic function of the common low cells and the fixed bits.

Within each low quantizer cell split the \(u\)-interval into successive complete blocks of \(m\) points and one possible remainder; do the same for \(w\). Let \(r_u,r_w\in[0,m)\) be the relative remainders in their blocks, also on the final tail. When both points are in complete blocks, interchange these two internal remainders while keeping their block locations and all original labelled bits and sign. Otherwise do nothing. This defines a sign-equivariant involution \(\pi\) of the actual old packet, and \(B\circ\pi=B\) pointwise. On complete block pairs, \(r_u,r_w\) are independent uniform mod \(m\), including conditional on the fixed location of the two blocks and the fixed bit/sign labels. The total bad mass from incomplete pairs is at most
\[
            \epsilon_0=\frac{2\cdot427201\cdot840}{Q}<10^{-9}.
\]
The checker finds exact scalar tail length \(201334392\). It is useful that the exact base actor is fixed by the permutation, not just its distribution.

## 2. Positive scalings with the same conditional real law

Let \(n\ge4\), and define
\[
  D_n=(2N)^n\bigl(m+[((2N)^n)^{-1}]_m\bigr)>16mQ,\qquad
  K=u+Qw+Q^2(2h+k).
\]
Here \([\cdot]_m\) denotes the least nonnegative residue. Thus \(D_n\equiv1\bmod m\), and \(2^n\) and each old \(p^n\) divide it. The integer \(K\) is an encoding of the old point up to its sign, with the two old labels fixed. Take the positive sign-invariant scalar
\[
  A_n=1+D_n\left(mK+[(r_u-1)]_m\right),\qquad
  Y_n=A_n B,\qquad Y'_n=Y_n\circ\pi .
\]
The term \(mK\) is optional for the residue estimate; it gives an exact information-partition assertion without changing the branch residue. Both actors are integral, retain the literal projective direction of \(B\) at each individual sample point, and agree with \(B\) through all old caps of depth \(n\) and the dyadic cap of depth \(n\), pointwise. At each old prime, \(A_n\) is a unit, so any fixed locally graded list of old literal columns of \(B\) spans exactly the same local column-image lattice under either rescaling. Moreover the pointwise differences from \(B\) lie in \(p^n\) of the actual integral split image, not just in the ambient saturation; this is the literal congruence input for its homogeneous read caps. No saturation or unidentified rank comparison is used.

The involution permutes the actual raw columns of \(Y_n\) to those of \(Y'_n\) **inside each exact fibre of \(B\)**. In particular \((B,Y_n)\) and \((B,Y'_n)\) have the same distribution, including any inherited real norm or integer coefficient house computed from the actual old section. More strongly, for any union of complete \(B\)-fibres and any column weights depending only on \(B\), the two lists of graded raw columns differ by a permutation. Their aggregate integral and local image lattices therefore agree at every place for these selections. This all-place statement is about whole \(B\)-fibres, not arbitrary independently named subsets of their points. Nor is the magnitude or house fixed pointwise at a given old sample label.

Both actors induce the same full information partition as the old labelled sample. Indeed the coordinates of \(B\) have signed diameter \(\le8mQ<D_n\), so either output recovers \(B\) through reduction mod \(D_n\). The nonzero \(B\) then recovers its positive multiplier. For \(Y_n\), this gives \(K\), and its sign is visible on the raw \(c\) coordinate; for \(Y'_n\) the same procedure recovers the permuted sample, which is inverted by \(\pi\). Thus the equality of source information points follows from the [information congruence rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L80-L92), not merely equality of their entropies.

## 3. Generic separation despite the matched observations

At either degree-one branch of \(\mathbb Q(i)\) above \(29\) the eigenvalue \(i\) reduces to \(\pm41\bmod841\), since \(41^2+1=2\cdot841\). The active evaluated residues of \((Y_n,Y'_n)\) are simply the pair of selected internal remainders by \(B\equiv1\bmod m\). On complete block pairs these are exactly jointly uniform on \((\mathbb Z/m)^2\); on bad atoms correct them to an independent uniform pair by integer offsets in \([0,m)\), using a fresh finite site **only in the proof**. The resulting comparison pair is exactly product-uniform on that active branch even when conditioned on the old base. For each variable its error entropy is at most \(h(\epsilon_0)+\epsilon_0\log m<3\cdot10^{-8}\), since \(\log(10^9)<21\) and \(\log841<7\). The original pair is not asserted to be exactly independent, nor are the two simultaneous Gaussian sheets jointly uniform.

Use either fixed original right profile \(a\) of G2770 on \((20,21]\), supported on its one chosen sheet. Drop the zero-weight sheets and apply the [degree-one full-norm criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L97-L113) to the two active comparison values with envelopes of two copies of \((1,29]\). Restriction to the supported profiles in the separate slots gives orthogonal generic comparison points, each with norm squared \((37/32)\log(21/20)\). The [entropy perturbation estimate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L150-L161) now gives
\[
 d(\zeta(a,Y_n),\zeta(a,Y'_n))>
    \sqrt{(37/16)\log(21/20)}-4\sqrt{3\cdot10^{-8}}>0.331 .
\]
The original points have the same individual exact generic norm by old \(23\)-uniformity and its two-digit window. This generic separation is a comparison over the fixed original sample, not a claim about a new source cone for every conditional fibre. Moreover \(\pi\) fixes \(B\) as a variable and acts isometrically by the [source equivariance](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L77-L88), so both distances to \(\zeta(a,B)\) are equal and each exceeds \(0.1655\).

On the observed side \(Y_n,Y'_n\equiv B\bmod p^n\) pointwise, with exact individual \(p^4\) uniformity at \(n\ge4\). The same old right-period theorem applies to each fixed profile separately, with the same one-window bounds as G2770. Thus the original local right functionals equal those of \(B\) at all four primes. No such functional equality is claimed at \(29\). The two moving generic points are translates by the very same \(B\)-fixed sample permutation. They are distinct in the **common labelled source metric**, not in a quotient that deliberately identifies this permutation orbit. The [exact checker](../../computations/support/cp397-matched-conditional-magnitudes.js) verifies the cut and tail counts, the branch, integer scale guards, and strict numerical bounds.

The two movers have the same conditional physical magnitude law at each level, not a uniform affine bound across levels or a common source Gaussian near-height witness. The construction also does not preserve independently named pointwise absolute row houses under the permutation. It makes the missing datum more precise: a common distribution of absolute magnitudes, even inside each exact low base fibre and with fixed projective and local image data, cannot replace a witness tying those magnitudes to the actual labelled actor.


## 4. A variant with exact joint old CRT uniformity

The quantile base was convenient, but its lack of joint old CRT uniformity is not necessary for this counterexample. There is a second fixed base, using the same sample and the same congruence, scale and higher-tag rules, for which the **entire signed odd \(Q\)-tuple is joint uniform conditional on the old phase and each sign**. It need not be uniform after also fixing the old bits.

Write \(g=2h+k\), \(I=u+Qw\in[0,Q^2)\), and \(H=(Q^2-1)/4\). For each \(g\) reserve \(I=0\) and assign it target ordinal \(J=0\). For \(I>0\) write
\[
 f=\lfloor (I-1)/4\rfloor,\quad j=(I-1)\bmod4,\quad J=1+gH+f .
\]
For \(J>0\) its bit cell \(g\) is fixed and its four preimages are exactly \(j=0,1,2,3\). For \(J=0\) there is one preimage in each \(g\). Thus every \(J\in[0,Q^2)\) occurs four times at each sign. Give the new base the literal unsigned odd residues \(J\bmod Q,\lfloor J/Q\rfloor\) for \(\kappa,|c|\) respectively, the old residues \(g,2l+2-(h\oplus\lambda)\) mod \(4\), and the same actual sign. Use \(0\le\kappa<4Q\), \(0<|c|\le4Q\) before the same CRT correction by \(4Q\) multiples to \((1,0)\bmod m\). This gives an integral fixed base with exactly joint uniform signed residues modulo \(Q\), and with the same bound on its real coordinate range. The primewise and cross-prime uniformity here is at depth four, not at unbounded depths or at fixed individual \(g\).

Now let \(\pi\) flip \(j\) by XOR with one on \(J>0\) and fix the four reserved signed points. It fixes this base pointwise. At each \(g\) cut the \(f\)-range into complete consecutive blocks of \(m^2\) fibres and a tail. For the scalar selector in §2 replace \(r_u\) by the low base-\(m\) digit of \(f\bmod m^2\) if \(j\) is even and the high one if \(j\) is odd. The good active pair before and after the flip then has exactly uniform joint residues, since each complete block has all ordered pairs and the flip only reverses them. The bad mass is at most \((4m^2+1)/Q^2\), smaller than the preceding bound. Keep the higher sample-key term \(mK\) and all actual congruence and norm conventions unchanged. The CRT and key-recovery checks and the source comparison now give the same conditional-law and generic-separation conclusions, with exact joint old CRT depth-four uniformity in both movers.


## 5. Conditional joint uniformity on every proper set of the old primes

One can also keep the exact joint old depth-four law on **every proper subset** of the four observed primes even after every old bit and sign is fixed. Here is the boundary of that stronger requirement.

Number the unsigned local residue pairs at \(p\) by \(j_p\in[0,p^8)\). A combined tuple with any \(j_p=0\) is reserved: give it one preimage in every \(g\). If all entries are nonzero, give it four preimages in the single bit colour
\[
           g=\sum_p (j_p-1)\bmod4 .
\]
This construction is done separately at each sign. For any prescribed local tuple on a proper subset, either it already has a zero entry and every extension is reserved, or the nonreserved extensions are exactly balanced among the four colours. In the latter case one free nonzero coordinate ranges over \(1,\ldots,p^8-1\), an exact number of four-blocks. The reserved extensions each contribute one in every colour, and a nonreserved extension contributes four in its colour. Hence in every fixed colour the count of extensions is exactly the number of unconditioned extensions. Each \(g\) has \(Q^2\) preimages, so this is realizable by an enumeration of its actual \(Q^2\) original core pairs. The global joint signed law, conditional on sign and phase, is still uniform at all four primes.

Lift the tuples to the positive integral base as in §4 and perform the same four-point fibre flips and alternating scalar selectors. On the reserved tuples let \(\pi\) be the identity, and take as selector the reserved enumeration index reduced modulo \(m\). On complete \(m\)-cycles of reserved atoms the first active residue is already uniform, so keep it and refill only the second comparison residue with an independent uniform value. On the complete bulk-block pairs keep both; on incomplete tails refill both. This gives independent uniform comparison residues on every component. The probability of changing the first is at most \((m+4m^2)/Q^2<10^{-20}\); for the second it is at most \(\sum_p p^{-8}+(m+4m^2)/Q^2<2\cdot10^{-7}\). The respective entropy bounds are \(55\cdot10^{-20}\) and \(24\cdot2\cdot10^{-7}\). Also \(\log(21/20)>0.05-0.05^2/2=0.04875\), so the full-norm distance term is greater than \(\sqrt{1443/12800}>0.3357\). The sum of the two entropy distance errors is \(<0.00441\). Hence this variant still gives a generic gap greater than \(0.331\), together with the same conditional-law, projective and local image comparisons.

In contrast, exact joint depth-four uniformity at **all four** observed primes conditional on the entire bit cell and sign would make the base residue map bijective on its \(Q^2\) old core pairs. A permutation fixing that base and the bit/sign cell would then be the identity. Thus the proper-subset statement reaches the combinatorial boundary for this kind of base-fixed permutation; it is not a claim about all conceivable comparisons.


## 6. The four-point fibres need no global sample key

In the exact joint-CRT version of §4, the term proportional to the whole sample key is not needed. Keep that version's literal signed base and involution. In a nonzero ordinal fibre there are exactly four old points \(j=0,1,2,3\) at the same bit cell and sign, swapped by \(j\mapsto j\mathbin{\mathrm{xor}}1\). On a complete block of \(m^2\) consecutive fibres let \(a,b\) be the two base-\(m\) digits of the fibre index. Prescribe the four auxiliary scalar residues
\[
                    (a,\ b,\ a+1,\ b+1)\pmod m.
\]
Each of the four paired ordered lists, including their reversals, is a bijection on a complete block; wraparound changes nothing. No residue occurs more than twice in one fibre. Use the same rule on incomplete nonzero fibres (with the same tail bound), and any one residue on a reserved singleton. The singleton at ordinal zero is literal for each bit cell and sign separately, because the exact dyadic \(\kappa\)-bits and sign identify the cell.

Set \(M_n=(2N)^n\) for \(n\ge5\). For a required scalar residue \(r\), take the least \(t_0\in[0,m)\) with \(1+M_n t_0\equiv r\bmod m\); give the second occurrence of a repeated residue the lift \(t_0+m\). This gives distinct nonnegative \(t\le2m-1=1681\) on each exact signed base fibre. Replace each scalar by \(1+M_n t\), and obtain the second actor by the same involution. The phase, exact joint old CRT law of §4, local unit changes, pointwise projective directions, whole conditional magnitude law, and exact product-uniform complete blocks at the auxiliary branch are unchanged. Since \(M_n>8mQ\), the actual signed base is recovered from the actor mod \(M_n\) within its old representative intervals; then the scalar and \(t\) recover the local fibre point. This gives the same full information partition without a global sample key. The same proof-only comparison gives the strict \(>0.331\) generic separation.

The uniform multiplier bound \(1+1681M_n\) is sharp for this particular nonnegative lifting mechanism with exact product-uniform complete blocks and full information recovery. Indeed a complete ordered product must include the diagonal residue \((r_*,r_*)\) for \(r_*\equiv1+M_n(m-1)\bmod m\). Its two endpoints are distinct points of an exact signed fibre, so at least one uses \(t\ge(m-1)+m\) to avoid identifying them. This is not a universal bound for larger mechanisms, approximate product laws, or different actor requirements. It shows the separation persists at the natural precision scale on this fixed base, not that pointwise affine heights or source near-height witnesses agree. The stronger conditional proper-subset construction of §5 does not require this refinement.
