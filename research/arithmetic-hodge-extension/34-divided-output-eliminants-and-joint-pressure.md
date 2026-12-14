# AHE51 — Actual divided-output eliminants, nondegeneracy and the joint weight obstruction

CP-H11 / H-009 / G-Amp / F0.7b-T. Dependencies AHE35/41–48/50, Main [CP088-T](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/892a78a4d96190986512de07efebb37f242a85eb/research/intrinsic-comparison/joint-lattice-pressure.md). The output here is exactly AHE46's typed even/odd map for the actual neighboring Hodge retractions, not a pair of independently metrized equal lines. New proofs on stated domains; no target height inequality or external general tensor theorem.

## 1. Metric and actual output lattice

Work on a low-dyadic rational Frey family over a fixed stable K, with \(S\to0\) as in AHE50. All estimates below hold for sufficiently small positive S on this fixed-field family. Retain the actual minimal section s_0 of U→B, the line \(P=\operatorname{Hom}(B,W)\) of degree \(H_P=2h+\log\pi\), and \(\tau=A_{\rm raw}/\pi\). Choose the actual neighboring difference a with raw rational coefficient \(8M R_{\rm odd}\), where M is a sufficiently large fixed integer. This belongs to IP including the dyadic good-frame scale; by AHE35, \(S\asymp_K\tau R_{\rm odd}\). Thus the physical scalar x of a at every embedding is positive, comparable to S, and can be chosen to satisfy \(x\ge2\sqrt{[K:\mathbf Q]}S\). In true Hodge units let z denote the orthogonal section minus s_0, so its normalized RMS is S and \(|z|\le x/2\) at every embedding. No lower bound on each individual |z| is presumed.

After untwisting the quotient B^k, AHE46's divided outputs of an actual primitive degree-k section are
\[
 (E,O)\in I_k P^k\oplus I_{k-1}P^{k-1},
\]
with precisely the product line metrics, where \(c_{i,v}=\lceil i\theta_v\rceil\) at bad places and \(I_i=\prod\mathfrak p_v^{c_{i,v}}\). For k≥2 the integral split section of the output map lands in the kernel of the primitive quotient (its two last Hodge monomials have positive Hodge degree). Hence every pair in these lines occurs on some actual primitive section by adding an integral correction to \(s_0^{[k]}\). We measure the actual normalized RMS output defect from \(\Psi(s_\perp^{[k]})\), denoted epsilon; its minimum over primitive sections is also the distance from that reference pair to the actual product lattice. No free saturation or change of metric. In local line frames the polynomials of x,z below denote the true metric coordinates at infinity; their algebraic versions are polynomials in a and the corresponding P-line section.

## 2. Cubic output: exact eliminant and field-free reconstruction

The divided map on a pure cube with shift r from s_0 has output
\[
 E(r)=r^3+3a^2r,\qquad O(r)=3r^2+a^2.
\]
This is the AHE46 even/odd formula, with no division by a or two. In true units the reference pair is given by the same formulas in x,z. For an actual integral output pair define the algebraic section
\[
 \Delta_3=27E^2-(O-a^2)(O+8a^2)^2\in P^6 .
\]
It vanishes identically on the pure powers. Its finite divisor at each bad v has order at least \(d_{3,v}=\min(2c_{3,v},3c_{2,v})\), since \(a^2\) is in \(I^2P^2\subset I_2P^2\); at good places it is integral. Write \(\bar d_3=[K:\mathbf Q]^{-1}\sum_{v\ {\rm bad}}d_{3,v}\log Nv\).

If epsilon≥a fixed small constant times \(S^3\), the asserted bound below is already true. Otherwise at every embedding the output differences from the reference are \(O_K(S^3)\); \(E=O_K(S^3),\ O=O_K(S^2)\). The reference denominator \(O_*+8x^2=3(z^2+3x^2)\) has absolute value bounded below by a positive constant times \(S^2\), since \(|z|\le x/2,\ x\asymp_K S\). The actual denominator has the same lower order for sufficiently small S.

If \(\Delta_3\ne0\), the scalar product formula on its true line gives \(\|\Delta_3\|_{\rm RMS}\ge \exp(\bar d_3-6H_P)\) (RMS dominates the geometric mean). At each embedding the difference of the eliminant from its zero reference is bounded by
\[
 C_K(S^3|\delta E|+S^4|\delta O|).
\]
This follows by factoring the difference of the squares and the difference of the cubics in O; all intermediate values are in the indicated bounded disks. Hence epsilon ≥ \(c_K \exp(\bar d_3-6H_P)/S^3\).

If \(\Delta_3=0\), set \(r=3E/(O+8a^2)\in P_K\), the actual rational section of the P line over K. The identity gives \(r^2=(O-a^2)/3\), and \(\Psi((s_0+r)^3)=(E,O)\). At finite places \((3r)^2=3(O-a^2)\) is integral in \(P^2\) and belongs to the reduced prime times \(P^2\) at bad places. Since valuations in local frames are integers, \(3r\in IP\), including at 2 or 3 (the factor three is **not** erased). Thus \(3s_0+3r\) is an actual section with quotient three. On this low-dyadic family its raw coefficient is in \(3m_0+J\) and is nonrational by the dyadic unit test of AHE48. The actual odd-residue dispersion AHE30.2 gives \(\|r-(s_\perp-s_0)\|_{\rm RMS}\ge\tau R_{\rm odd}/(6\operatorname{rd}(K)^2)\gg_K S\). On the other hand
\[
 r-z=\frac{3\delta E-z\,\delta O}{O+8a^2}
\]
in true units, so its RMS is at most \(C_K\epsilon/S^2\). Therefore epsilon ≥ \(c_K S^3\) in this branch. Combining the branches proves for the actual minimum divided-output defect
\[
 \boxed{\mathcal R_3\gg_K
   \min\{S^3,\exp(\bar d_3-6H_P)/S^3\}.}\tag{51.1}
\]
This is an independently proved comparison on the smaller output itself; the exact nonzero section used for product formula is its own eliminant. It needs no extracted root field. No lower bound for S has been substituted.

## 3. Quartic output: reconstruction without even the cubic scalar charge

For the actual weight-four divided map the pure-shift formulas are
\[
 E(r)=r^4+6a^2r^2+a^4,\qquad O(r)=4r(r^2+a^2).
\]
Put
\[
 C=E+24a^4,\qquad A=O^2+64a^2(E-a^4),
 \qquad
 \Delta_4=A^2+96a^2CA-256C^2(E-a^4)\in P^{12}.
\]
These are genuine polynomials on the two typed outputs, with a the actual integral neighboring difference. On a pure power \(A=16Cr^2\) and \(\Delta_4=0\), by substitution. At a bad place C has local order at least c4, A has order at least \(\mu_v=\min(2c_{3,v},2+c_{4,v})\), and \(a^2\) has order at least two in its integral P-line frame. Hence \(\Delta_4\) has order at least
\[
 d_{4,v}=\min(2\mu_v,3c_{4,v}),
\]
since \(2+c_{4,v}+\mu_v\ge2\mu_v\). Put \(\bar d_4=[K:\mathbf Q]^{-1}\sum_v d_{4,v}\log Nv\), over bad places only. No division at finite places in these polynomial definitions.

We may assume epsilon≤a sufficiently small fixed constant times \(S^4\), else the lower bound is automatic. At infinity the actual \(E=O_K(S^4), O=O_K(S^3)\). The reference C is \(z^4+6x^2z^2+25x^4\), with modulus bounded below by a positive constant times \(S^4\) using \(|z|\le x/2\). The actual C has the same lower order. If \(\Delta_4\ne0\), its RMS is at least \(\exp(\bar d_4-12H_P)\). The differences of A,C from their reference values are bounded by \(C_K(S^2|\delta E|+S^3|\delta O|)\) and \(|\delta E|\), respectively, while \(|A|\ll S^6,\ |C|\ll S^4\). Expanding the differences of the three terms of the eliminant gives
\[
 |\Delta_4|\le C_K(S^8|\delta E|+S^9|\delta O|).
\]
Thus epsilon ≥ \(c_K\exp(\bar d_4-12H_P)/S^8\).

If \(\Delta_4=0\), define \(w=A/(16C)\in P_K^2\). Its monic equation is \(w^2+6a^2w=E-a^4\). In true units,
\[
 |w-z^2| \le C_K(S^{-2}|\delta E|+S^{-1}|\delta O|),
\]
by the preceding difference bounds and the lower bound on C. Hence for sufficiently small chosen threshold on epsilon, \(w+x^2\) has modulus at least a constant times \(S^2\), since \(|z|\le x/2\). Set \(r=O/(4(w+a^2))\in P_K\). The identity \(A=16Cw\) and the monic equation for w give \(O^2=16w(w+a^2)^2\), hence \(r^2=w\), and the original pair equals the divided pure-power outputs at r.

The integrality here is stronger than merely dividing a trace by four. In any local integral P-line frame w is integral by its monic equation; at every bad v its reduction satisfies \(w^2=0\) in the residue field, since both E and a are in the appropriate reduced ideals. Thus \(v(w)\ge1\). Since \(r^2=w\) and r is over K, integer valuation gives \(r\in IP\) at every finite place. This argument works even in residue two: the divisions in the rational inverse are justified afterwards by the monic equations. The actual section \(s_0+r\) is primitive integral in U. Its true error has RMS at least S by minimality. But in true units
\[
 r-z=\frac{\delta O-4z(w-z^2)}{4(w+x^2)},
\]
so the preceding estimates give RMS at most \(C_K\epsilon/S^3\). Therefore epsilon ≥ \(c_K S^4\). Together the branches prove
\[
 \boxed{\mathcal R_4\gg_K
   \min\{S^4,\exp(\bar d_4-12H_P)/S^8\}.}\tag{51.2}
\]
No root field, transcendence assertion or scalar clearing is used in the quartic reconstruction. These are comparisons on AHE46's actual smaller output, not on two independent copies of its larger output line.

The finite factors satisfy \(d_{3,v}\ge2,\ d_{4,v}\ge3\), so (51.1–2) have weight-independent versions with \(\bar d_3\) replaced by \(2\bar n\) and \(\bar d_4\) by \(3\bar n\). If the chosen jumps satisfy \(\theta_v>1-1/k\) at every bad place for k=3 or 4, then \(c_{i,v}=i\) for i≤k, giving respectively \(\bar d_3=6\bar n\) and \(\bar d_4=12\bar n\). The actual upper size inequality on the fixed stable field then gives the simpler \(\mathcal R_k\gg_K S^k\). This is a **conditional choice-of-lattice comparison**, not a selection of a canonical weight or an improvement of the actual S by changing it. The weight-independent bounds are weaker, and none supplies the missing independent strict-exponent lower bound for S.

## 4. A precise limitation to linear amplification on the divided outputs

For the actual selected pure cube \(s_0^3\), its divided output has \(E=0,\ O=a^2\). The output defect has squared RMS equal to the mean of \(|z^3+3x^2z|^2+9|z|^4\). Thus it is bounded below by \(3S^2\) by Jensen and above by \(C_K S^2\). Its full tensor defect is comparable to S, and by AHE48.4 the pure cube is within bounded factor of its true minimum. In particular on the actual families AHE50 the ratio of this output defect to its full tensor defect tends to zero. For the selected pure quartic \(s_0^4\), the output is \(E=a^4,O=0\), and the odd reference defect \(4z(z^2+x^2)\) has RMS at least \(3x^2 S\) and at most \(C_K S^3\), since \(|z|\le x/2\). The even error is \(O_K(S^4)\). Thus its output defect is of order \(S^3\), while its full specified tensor defect is of order S. We do not assert this quartic is near-minimal. These are actual nonzero pure-output comparisons, not a free inverse on all primitive sections. Even a cheap split quotient does not preserve a linear norm lower bound for the orthogonal **defect**, and its kernel cannot be ignored in a same-observable amplification argument. The polynomial eliminants above give a substitute independent nonlinear restriction.

## 5. CP088-T on an actual aligned ordinary Hodge diagram

At a fixed bad-place DVR, in the actual s_0 frame use anchor \(\operatorname{Sym}^k U\) and two labelled full output lattices \(M_k(\theta),\operatorname{Sym}^k L\), on the same generic symmetric space, with the actual inclusion maps. In the anchor basis \(\pi^i w^i f^{k-i}\) their CP088-T profile is
\[
 x_i(\theta)=(i-\lceil i\theta\rceil,\ i),\quad 0\le i\le k.
\]
This is simultaneous alignment of actual ordinary lattices, not an array of arbitrary marginal Smith numbers. For \(\theta_1<\theta_2\) the identity implements the common return from the more restrictive lattices to the less restrictive ones, preserving the common generic Hodge quotient and contraction. In CP088-T's ordinary one-sided order, the reverse rank-preserving comparison with common scalar clearing C has exact least exponent
\[
 C_*=\max_i(\lceil i\theta_2\rceil-\lceil i\theta_1\rceil).
\]
Indeed both first-coordinate lists are nondecreasing (they are \(\lfloor i(1-\theta)\rfloor\)); a bijective dominance matching with clearing requires dominance of the sorted first coordinates, and the identity matching attains that bound with the second coordinates unchanged. This lower bound holds even without further marks; no claim that every ordinary permissible map respects a differing native group action. If any of the exponents differ, the mixed pressure with positive first parameter and second parameter zero is strictly larger for the more restrictive lattice. Thus the reverse CP088-T comparison cannot hold even asymptotically on tensor powers of these **fixed-degree ordinary tuples** with sublinear common clearing and subexponential multiplicity, by the necessary moment condition. These tensor powers are not the newly computed \(\operatorname{Sym}^{kn}\) coefficient. The coherent determinant cancellation in AHE45 does not make their free image lattices interchangeable. This is a genuine restricted pressure test, not a construction of either original higher marked map or an external placed tensor equivalence.

## Scope

All estimates above use the actual AHE46 outputs, their original line metric/ideal, nonzero algebraic eliminants and the true section lattice. The independent lower-size estimate for the original S is still the fundamental missing input, particularly the low-dyadic radical-growth barrier. The original C/E higher coefficient and both supported endpoint maps, conormal/phase, full Tor/Ext and both marked homotopies have not been identified with these pure outputs. Do not equate this output-specific reconstruction with an actual trace-specific higher cup or assume G-Pos positivity. The exact companion checker verifies both polynomial identities, all stated conductor exponent inequalities in bounded ranges, and the aligned common-clearing tests. The general proofs are independent of these finite checks.
