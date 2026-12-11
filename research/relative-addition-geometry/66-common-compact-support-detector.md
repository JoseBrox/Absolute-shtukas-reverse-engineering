# RA177 — Common compact-support indexed readout, with its exact finite comparison

## 1. Actual global mixed extension

Use AP70's two-top extension Tcal_l of the actual pure integral coefficient T_l by two trivial top directions. Its connecting classes are D_k eta and D_k x_K. The common rational line is Q=(U_indexed)/(Q eta+Q x_K), equivalently B/K of CB38. The map Q tensor Q_l -> H^1(Tcal_l[1/l]) is the actual global class map (70.2). The map is defined by the same rational indexed quotient at every coefficient prime, not by comparing the ambient Galois cohomologies as rational vector spaces. Its integral-image lattice is Q_l^0 by (70.3).

For the cohomology in this note take a finite S containing l, the actual bad places, and the ramification of the chosen integral marked extensions and representatives. We use the usual modified real term in compact support at 2. Enlarging S if needed for a chosen integral representative does not require the other indexed classes to be changed. One can choose S containing their ramification too. The fixed-S integral-image statement of AP70 follows by the same exact sequence argument there. At an auxiliary unramified prime outside S, an integral cohomology class of an unramified free coefficient with rationally unramified image has zero integral restriction to inertia, since the inertia action is trivial and its group of homomorphisms into a free Z_l-module is torsion-free. This is also why rational unramified class identities cannot create an invisible integral inertia restriction at such a prime. We make no assertion about removing a prime where the actual integral coefficient ramifies.

## 2. A genuine common indexed evaluation quotient in degree two

Integral global Poitou–Tate duality, including the modified real term, gives the pairing into Z_l of H_c^2(G_S,Tcal_l^D) with H^1(G_S,Tcal_l), with Tate dual D. The induced map to the Z_l-linear dual of the free degree-one cohomology is surjective. One way to see the integral surjectivity is the derived duality statement with shift -3, followed by the universal coefficient exact sequence over the DVR Z_l; the Ext term coming from torsion is in the kernel. These are the usual fixed-S finite-coefficient duality and its inverse limit, not a duality statement for all unrestricted arithmetic series rings.

The indexed integral-image lattice Q_l^0 is saturated as a submodule of H^1(G_S,Tcal_l)/torsion: it is its intersection with the actual one-dimensional rational subspace. Hence every integral functional on it extends to the free cohomology lattice. It follows that the image of the compact-support evaluation
\[
 H_c^2(G_S,Tcal_\ell^D)\longrightarrow Q^*\otimes\mathbf Q_\ell
\]
is **exactly** (Q_l^0)^*. This is an evaluation quotient, not a choice of one compact-support representative. Its definition and surjectivity are independent of choices of extensions of functionals; the kernel is the annihilator of the indexed line. The two original global marked classes vanish in this evaluation because of the actual connecting sequence defining Tcal_l. Their nullhomotopies/connecting data are retained in that sequence, not replaced by zero classes in the pure coefficient.

By CB41.1 these lattices agree with a common rational lattice outside finitely many primes and glue by rational intersection. Thus RA172 has a common arithmetic **indexed evaluation quotient** at all coefficient primes in degree two. This statement does not assert that all H_c^2 groups have a common rational motivic realization, nor that there is a simultaneous global integral degree-one class lifting prescribed functionals.

## 3. Exact boundary-origin comparison

At an active matching prime p where the actual indexed local quotient map AP70c is nonzero, denote by Q_p^loc its inverse image of the full mixed integral-image lattice (70.4). The image of Q_p^0 is contained in this lattice. The boundary-origin functional on the indexed global line is obtained by the actual compact-support connecting map from H^1(G_p,Tcal_p^D). By local Tate duality on the free integral-image lattices, and saturation of the one-dimensional local indexed intersection, its evaluation image is exactly (Q_p^loc)^*. In this assertion the map to compact support precedes evaluation; the equality follows from functoriality of the local/global pairing. Thus the exact index of the boundary-origin evaluation lattice in the full compact-support evaluation lattice is
\[
 [(Q_p^0)^*:(Q_p^{loc})^*]=[Q_p^{loc}:Q_p^0].
\]
This is the actual mixed global-to-local comparison cost, not a new scalar-clearing estimate. If the indexed local map is zero there is no corresponding nonzero boundary-origin detector, and the index formula does not apply. This distinction matters at exceptional primes.

At off-coefficient Tate places on the fixed fiber, the original rational pure degree-one cohomology is the valuation direction; it is killed in the mixed indexed image by the original eta row. At good/potentially good off-coefficient places the rational original indexed image vanishes by the previously established local calculation (CB51). Thus those places give no additional rational indexed evaluation by this boundary mechanism on that fiber. This observation is not permission to remove their integral terms or their ramification from global compact support. RA172's individual degree-two detector is the boundary construction at the matching prime, with its actual local pairing and the original marked conditions, in precisely this sense.

For the full local coefficient enlargement of RA176 the finite comparison is for entire integral H^1, so it can also carry specified boundary-origin data after its certified factor. Its rank-22 extra directions and their duals must still be included in any determinant comparison. No assertion is made that degree-one global cup kernels automatically surject through this construction.

## 4. Real metric and independent lower-bound test

The one-layer modification of CB41 is M_l=l^{1_{active}} Q_l^0. The dual lattice is l^{-1_{active}}(Q_l^0)^*. This reduced-radical factor is not zero merely because the evaluation quotient has degree two.

At weight four the actual real class quotient and positive norm are those of AP70d/CB41 (quotient after multiplying by the eta exterior norm). Its real dual gives the ordinary dual metric on the new common indexed line. In this metric dualizing the entire arithmetic line gives exactly minus its log covolume. In particular it reproduces, with opposite sign, log R_* - h + O(log(2+h)); it supplies no new independent positivity theorem.

There is also a direct test of the tempting independent metric on the new line. Give Q^* the unit real norm in the rational f-dual basis of CB41 and use its actual unreduced compact-support evaluation lattices. Their log covolume is O(log(2+h)) at weight four by (41.1). For any nonzero rational comparison from M with its actual metric to that independently unit-metrized line, the sum of positive log operator costs, in the forward direction, is at least
\[
 h-\log R_* - O(\log(2+h)).
\]
Indeed the total signed log operator norm of a rational map between metrized rational lines is the target log covolume minus the source log covolume, by the product formula. Positive parts dominate this signed sum. No choice of a rational scalar, including a scalar chosen from a compact-support evaluation, evades that inequality. Adding the inverse radical factor would require a separate metric and finite comparison rather than silently deleting it. This is an obstruction to the specified naive unit-norm construction, not a theorem that every possible independent real realization fails.

## 5. Arithmetic status

Main CP075/CB97 proves the first canonical digit is zero. It does not settle exact b=0 or the next digit/parity d. We do not obtain a new genuine degree-one solution of CB95/A214 by dualizing degree one into compact-support degree two: that comparison has a different domain. The common quotient above extends the arithmetic readout, not the independent degree theorem. The remaining problem is a finite-real construction, on the same supported object, with a genuine independent lower bound and a uniform affordable one-sided comparison. The determinant cancellations of RA170/175 and the integral lifting improvement RA176 are real finite statements, but none proves that remaining comparison.

Dependencies: AP70, CB38–41, RA172, RA176, the usual integral fixed-S global and local Tate/Poitou–Tate duality with the modified real cochains. No numerical evaluation of a new canonical global digit is claimed.
