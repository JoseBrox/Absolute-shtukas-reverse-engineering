# CP397: finite re-completion of the two-record cross Gram

**G2720.** The two unchanged [old Walsh records](cp397-phase-conditioned-walsh-gram.md) cannot have zero conditioned cross with the fixed phase \(\ell=k\oplus l\). On the *same finite signed packet*, the inactive record can be re-completed to obtain zero in all four entries of the conditional cross, while retaining both literal odd tuples on each point and the original phase on both records. The re-completion is not a map of the old depth-one dyadic cap. In fact no re-completion satisfying the same conditions can be such a map. These two statements distinguish a finite rearrangement from a same-depth marked geometric comparison.

## 1. Packet and assertions

Put \(Q=7^4 11^4 19^4 23^4\), and let \(\sigma\) be the CRT involution swapping the two base-\(p^2\) blocks in each \(\mathbb Z/p^4\) coordinate. The notation, old marked embedding \(S\), and the unchanged original \(A,B\) records are those of G2700:
\[
 A=(4u+2h+k,\ s(4w+2l+2-(h\oplus\lambda))),\qquad
 B=(4\sigma(w)+2l+(k\oplus h\oplus l),\
 (-1)^{h+k}s(4\sigma(u)+2h+2-(l\oplus\lambda))).
\]
Here \(u,w\) run over the \(Q\) canonical odd representatives, \(h,k,l\) are independent bits, \(s=\pm1\), and \(\lambda\) is fixed. The sign action \(J\) changes \(s\) and thus both signed second coordinates. Set \(\ell=k\oplus l\), fixing it whenever a covariance is taken.

We construct \(B^*\) as a permutation of the inactive \((\kappa,c)\) records in each \((\lambda,\ell)\) stratum. It commutes with the actual sign action, has \(B^*\equiv B\bmod Q\) pointwise including the sign of the represented odd residue, has high \(\kappa\)-bit equal to the old active \(h\), and has output phase \(\ell\). Thus the *whole inactive pair law in the stratum* is unchanged, as are the active record and both labelled odd residues. There is no requirement that the old inactive orientation agree pointwise. With means taken in the stratum, the cross between \(A\) and \(B^*\) vanishes in the original centered scalar coordinates, and hence in the corresponding two-record inherited cross obtained by fixed linear embeddings of these coordinates. This says nothing about crosses relative to additional views.

In constructing the permutation, we may write an output record with bit data \((H,K,L)\), \(L=K\oplus\ell\), as
\[
  \bigl(4x+2H+K,\ t(4y+2L+2-(H\oplus\lambda))\bigr).
\]
Here \(t\) is its actual orientation. The CRT conditions \((a,b)=B\bmod Q\) determine \(x,y\) uniquely once the bits and \(t\) are given. For each fixed old odd pair and phase the four bit pairs and two orientations are available: in the old \(B\), these bit pairs are \((l,k\oplus h\oplus l)\), and \(k=\ell\oplus l\). This is an invertible bit change on the four cells, and the old orientation is \(t=(-1)^{h+k}s\).

## 2. Baseline and corrections

Start with \((H,K,L,t)=(h,1-k,1-l,(-1)^{h+k}s)\), choosing \(x,y\) by those same odd residues. This is a true permutation inside each \((a,b)\) fibre, with conjugate fibres corresponding under \(J\). Conditionally on the bit cell, the re-completed \(\kappa\) core is a translate of \(\sigma(w)\) modulo \(Q\), whereas its unsigned \(c\) core is a translate of \(\sigma(u)\); these cores are independent and uniform. The \(\kappa\) cross is \(1-1/4=3/4\). For the \(c\) cross the two unsigned means have offsets \(2l+2-(h\oplus\lambda)\) and \(2(1-l)+2-(h\oplus\lambda)\). Their product is independent of \(l\) for fixed \(h\), and the relative sign \((-1)^{h+k}\) cancels it. Mixed entries are zero by \(J\).

Count changes on the sign quotient (size \(4Q^2\) per stratum) and divide the product numerators by \(Q\). The \(\kappa\) numerator starts at \(3Q\), the \(c\) numerator at zero. In a swap of two outputs, the change in one of these numerators is \(-\Delta A\,\Delta B^*/Q\). Every swap used below is accompanied by its conjugate, so it acts once on the quotient and preserves equivariance. Use only nonself pairs \(b,-b\).

**Correct \(\kappa\) first.** Hold \(h=0\) and take the two input \(k\)'s with old inactive orientation \(t=+1\) and the same odd tuple \((a,b)\). For \(\chi=\lambda\oplus\ell\), the difference in active \(\kappa\) is
\[
 D(b)=4\left[\sigma\!\left(\frac{b-(1+\chi)}4\right)
             -\sigma\!\left(\frac{b-(2-\chi)}4\right)\right]+1,
\]
where division takes place in the odd ring and \(\sigma\)'s values are canonical integers. The corresponding output \(\kappa\) difference from \(k=0\) to \(k=1\) is \(-Q\) unless \(a\equiv1\bmod4\), when it is \(3Q\); this follows by lifting \(a\) to residues \(1\) and \(0\) mod 4 in \([0,4Q)\). So one swap can give \(D(b)\), or \(-3D(b)\); give \(-D(b)\) with one of the latter and two of the former, in distinct \(a\) fibres. The change to the \(c\) numerator is a multiple of \(4\) and has magnitude at most \(16Q\): the active \(c\) difference is even because \(h\) is fixed, and the positive output \(c\) difference is \(\pm2Q\).

The attached certificate provides, in each \(\chi\), a nonzero base witness \(b_0\), two gross witnesses giving \(D(b_+)-D(b_-)=4Q\), and one pair per prime \(p\) giving a difference \(4F_p\) with \(F_p\equiv1\bmod p^4\), \(F_p\equiv0\bmod r^4\) at the other primes. All eleven \(b\)'s are in distinct nonzero conjugacy classes. Because \(Q\equiv1\bmod4\) and \(D(b_0)\equiv1\bmod4\), put \(T=(-3Q-D(b_0))/4\), \(r_p=T\bmod p^4\), and \(n=(T-\sum_pr_pF_p)/Q\); the last quotient is integral. Taking the displayed difference pulses gives exactly \(-3Q\). One pulse uses at most four swap pairs. The certificate gives
\[
 (r_7,r_{11},r_{19},r_{23};n)=
 \begin{cases}
 (1200,7321,65160,139391;-96564),&\chi=0,\\
 (0,0,0,529;-278),&\chi=1.
 \end{cases}
\]
The bound \(1+4(\sum_p r_p+|n|)\le1{,}238{,}545\) follows. For each \(b\) select unused \(a\)'s of the relevant congruence class in increasing order; each required class has at least \((Q-1)/4\) choices. This central correction leaves \(H=h\) for every affected point.

**Then correct the signed \(c\) cross.** Use only fresh conjugacy classes at a chosen \(a\). Hold \(h=1\oplus\lambda\) and \(k\), hence \(l,H,K,L\), and exchange the two output orientations at one \((a,b)\). The output \(\kappa\) is the same. The source signed amplitudes are opposite and have common magnitude \(C=4w+2l+1\), with \(w\) fixed by \(a\); every \(w\) is possible. Exactly two of the four congruence classes of nonzero \(b\bmod Q\), taken in canonical representatives modulo \(4\), make the positive output minus the negative output equal to \(2Q\): the classes are \(\{0,1\}\) when its positive offset is \(1\bmod4\), and \(\{2,3\}\) when it is \(3\bmod4\). This follows by lifting \(b\) in the positive and negative integer intervals at the prescribed signed mod-4 residues. The set is stable under \(b\mapsto Q-b\), giving \((Q-1)/4\) available pairs. The change is \(-4(-1)^{h+k}C\) in the normalized \(c\) numerator.

Use units of \(4\) for this last correction. Each required sign has an arithmetic progression of step \(4\), with maximum at least \(4Q-3\) and initial value \(1\) or \(3\); the opposite sign has the other initial value. The residual has absolute value at most \(4Q N_\kappa\), with \(N_\kappa\) the first-stage bound. Use at most \(N_\kappa\) maximal steps, then at most one progression step and at most nine unit/three steps (for example \(1=3-1-1\) when the positive progression begins at \(3\)). Choose the first eligible \(b\) conjugacy pair not already used with that \(a\), avoiding the eleven first-stage classes altogether. The bound is below \(2.5\) million swap pairs total, much smaller than the available pairs in any one fibre. There is no overlap or extra copy. This makes the \(c\) numerator zero without changing \(\kappa\); sign equivariance keeps both off-diagonal entries zero. The [exact certificate](../../computations/support/cp397-finite-cross-recompletion.js) checks the literal CRT witnesses, signs, local swap identities, and resource bounds without enumerating the full packet.

## 3. Why it cannot respect the old dyadic depth-one cap

Suppose instead the output parity is a function of the old joint depth-one cap in a fixed \((\lambda,\ell)\). The old joint parity has four cells, distinguished by \((h,k)\); on the sign quotient each has \(Q^2\) points. Output parity and fixed \(\lambda\) determine \((H,K)\) because \(c^*\bmod2=H\oplus\lambda\). Retention of the whole conditional \(\kappa\) marginal forces a permutation of the four cells. Since the old inactive odd \(\kappa\bmod Q\) is fixed pointwise, the new core is a translate of \(\sigma(w)\) conditional on bits and is independent of the active \(u\). This premise matters.

If the signed \(c\) cross is zero, the number of cells where both signed readings are odd must be even; otherwise the integer numerator is odd, since \(Q^2\) is odd. Each reading is odd on two cells, so the two sets are equal or complementary: \(H=h\) or \(1-h\). Write \(U=(-1)^h,V=(-1)^k\). Then the centered \(\kappa\) cross is the dot product of \(U+V/2\) and \(U'+V'/2\) on the four cells. With \(U'=\pm U\), \(V'\) is one of \(\pm V,\pm UV\), so its magnitude is at least \(3/4\). Conversely, the only way to make this dot product zero over a permutation is the signed exchange \((U',V')=(\pm V,\mp U)\), giving an odd signed-\(c\) numerator and lower bound \(1/(4Q^2)\). The construction above accordingly uses finer residue information, rather than a dyadic depth-one map. It also cannot keep the old odd outputs pointwise at *unbounded* depths: over the integers that would force \(B^*=B\).

There is a weaker, labelled-refinement extension: with \(D=16Q\) the finite points are distinct modulo \(D\) in the split raw coordinates. In each already recorded class use the half-ray coordinates \(S(z+D(x_1,s_z x_2))\) with \(x_1,x_2\ge0\), and map to \(S(F(z)+D(x_1,s_{F(z)}x_2))\), where \(F\) is the finite permutation on the inactive carriers and \(s_z\) its signed coordinate's orientation. These half-rays retain the literal sign and labelled absolute magnitude residues. This is a piecewise integral-affine bijection, sign-equivariant, and compatible with refinements of each labelled composite class. It does not commute with the old cap reductions between different classes. The finite covariance conclusion is for the finite packet, not for arbitrary probability laws on the refinement fibres.

## 4. A separate odd joint-conditioning boundary

Preserving both old odd tuples pointwise, as above, does not make the phase independent of their joint tuple. The old joint disjoint-block chart at depths \((2,2)\) survives. At any of the four primes, the first asymmetric overlap \((3,1)\) already determines the bit triple in the *literal* zero fibre, and the reverse \((1,3)\) does so by the old involution.

Indeed \(p\equiv3\bmod4\). If a core has residue \(-a/4\) modulo \(p^3\) with offset \(0\le a\le4\), write its canonical residue as \((j p^3-a)/4\), using \(j=0,3,2,1,4\) respectively. The old block swap reads \(4\lfloor x/p^2\rfloor\equiv-a\bmod p\) from this core (adding a multiple of \(p^3\) has no effect). Thus the zero conditions force the original offsets to agree across the swap:
\[
 2h+k=2h+2-(l\oplus\lambda),\qquad
 2l+(k\oplus h\oplus l)=2l+2-(h\oplus\lambda).
\]
The only solution is \(h=l=1\oplus\lambda,\ k=1\). There are \(p^2(Q/p^4)^2=Q^2/p^6\) sign orbits, an odd number. A deterministic sign-invariant phase independent of the *combined* full active odd cap has phase masses in eighths by the full active self-residue control. Independence from this joint zero fibre would force those masses to be integers. Accordingly no such nontrivial phase can also be independent of the overlapping joint cap. At 7 the ordinary receiver \(\rho=7\kappa\) needs one more \(\rho\) digit in each needed slot to recover this literal statement; the unadjusted \((3,1)\) receiver test does not have the same fibre.

This is finite marked CP397 geometry and an explicit compatibility obstruction. It supplies neither an unchanged-cap lift, a common source mechanism for prime sums and Witt vanishing, nor a mesh-uniform result.
